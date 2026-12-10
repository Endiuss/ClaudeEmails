"""Citation validation. Every observation a model returns is checked here before anything uses it.

An observation survives only if its message is in the batch it came from and its quote is found
verbatim (see citations.py) in that message. Quotes found only in the quoted/forwarded part are
re-attributed to the earliest corpus message whose own text contains them, when one exists.
"""
import json
from pathlib import Path

from . import config
from .citations import compile_quote, locate_compiled, quote_shape_error
from .ingest import Message
from .jsonio import log_event, read_json, sha256_text, write_json
from .prompts import extraction_prompt
from .schemas import extraction_errors, observation_errors
from .textutil import strip_code_fences


def label_key(label: str) -> str:
    return " ".join(label.lower().split())


class OriginIndex:
    """Canonical messages' own text, oldest first, for re-attributing quoted material."""

    def __init__(self, messages: dict[str, Message]):
        canonical = [m for m in messages.values() if m.duplicate_of is None and m.own_text]
        self._entries = sorted(canonical, key=lambda m: (m.date or "9999", m.id))

    def find(self, pattern, exclude_id: str) -> str | None:
        for m in self._entries:
            if m.id != exclude_id and locate_compiled(m.own_text, pattern):
                return m.id
        return None


def _check_observation(obs: dict, batch_ids: set, messages: dict[str, Message],
                       origins: OriginIndex) -> tuple[dict | None, str | None]:
    errors = observation_errors(obs)
    if errors:
        return None, errors[0]
    mid = obs["message_id"].strip()
    if mid not in batch_ids or mid not in messages:
        return None, "message_not_in_batch"
    quote = " ".join(obs["quote"].split())
    shape = quote_shape_error(quote)
    if shape:
        return None, shape
    pattern = compile_quote(quote)
    msg = messages[mid]
    if locate_compiled(msg.own_text, pattern):
        section, cited = "own", mid
    elif locate_compiled(msg.body, pattern):
        section, cited = "quoted", origins.find(pattern, exclude_id=mid) or mid
    else:
        return None, "quote_not_found"
    return {
        "label": obs["label"].strip(),
        "label_key": label_key(obs["label"]),
        "signal": obs["signal"],
        "note": obs.get("note", ""),
        "quote": quote,
        "message_id": cited,
        "seen_in_message_id": mid,
        "section": section,
    }, None


def validate_extraction(batch: dict, extraction, messages: dict[str, Message],
                        origins: OriginIndex) -> dict:
    """Pure function: batch + model output -> accepted/rejected observations and retry verdict."""
    top_errors = extraction_errors(extraction, batch["batch_id"])
    if top_errors:
        return {"batch_id": batch["batch_id"], "schema_errors": top_errors, "accepted": [],
                "rejected": [], "total": 0, "failure_rate": 1.0, "needs_retry": True}
    batch_ids = set(batch["message_ids"])
    accepted, rejected, seen = [], [], set()
    for index, obs in enumerate(extraction["observations"]):
        result, reason = _check_observation(obs, batch_ids, messages, origins)
        if reason:
            rejected.append({"index": index, "reason": reason, "item": obs})
            continue
        key = (result["label_key"], result["message_id"], result["quote"])
        if key not in seen:
            seen.add(key)
            accepted.append(result)
    total = len(extraction["observations"])
    failure_rate = round(len(rejected) / total, 4) if total else 0.0
    return {"batch_id": batch["batch_id"], "schema_errors": [], "accepted": accepted,
            "rejected": rejected, "total": total, "failure_rate": failure_rate,
            "needs_retry": failure_rate > config.RETRY_FAILURE_RATE}


def validate_batch_file(work_dir: Path, batch_id: str, messages: dict[str, Message],
                        origins: OriginIndex) -> dict | None:
    """Validate work/extract/<id>.json into work/validated/<id>.json. Re-validates only when the
    extraction file changed; each new extraction counts as one attempt."""
    extract_path = work_dir / "extract" / f"{batch_id}.json"
    if not extract_path.exists():
        return None
    raw_text = extract_path.read_text(encoding="utf-8")
    extract_sha = sha256_text(raw_text)
    out_path = work_dir / "validated" / f"{batch_id}.json"
    previous = read_json(out_path) if out_path.exists() else None
    if previous and previous["extract_sha"] == extract_sha:
        return previous
    try:
        extraction = json.loads(strip_code_fences(raw_text))
    except ValueError:
        extraction = None
    batch = read_json(work_dir / "batches" / f"{batch_id}.json")
    result = validate_extraction(batch, extraction, messages, origins)
    attempts = (previous["attempts"] if previous else 0) + 1
    _archive(extract_path, raw_text, attempts)
    record = {**result, **_merge_with_previous(previous, result),
              "extract_sha": extract_sha, "attempts": attempts}
    write_json(out_path, record)
    log_event(work_dir, "validate", batch_id=batch_id, attempt=attempts, total=result["total"],
              accepted_this_attempt=len(result["accepted"]), accepted_kept=len(record["accepted"]),
              rejected=len(result["rejected"]), failure_rate=result["failure_rate"],
              needs_retry=result["needs_retry"], schema_errors=result["schema_errors"])
    return record


def _archive(extract_path: Path, raw_text: str, attempt: int) -> None:
    history = extract_path.parent / "history" / f"{extract_path.stem}.attempt-{attempt}.json"
    history.parent.mkdir(parents=True, exist_ok=True)
    history.write_text(raw_text, encoding="utf-8", newline="\n")


def _merge_with_previous(previous: dict | None, result: dict) -> dict:
    """A correction pass returns only fixes; observations accepted earlier are kept."""
    rejected_total = (previous.get("rejected_total", 0) if previous else 0) + len(result["rejected"])
    if not previous or previous.get("schema_errors"):
        return {"rejected_total": rejected_total}
    keys = {(o["label_key"], o["message_id"], o["quote"]) for o in previous["accepted"]}
    added = [o for o in result["accepted"] if (o["label_key"], o["message_id"], o["quote"]) not in keys]
    return {"accepted": previous["accepted"] + added, "rejected_total": rejected_total}


def pending_batches(work_dir: Path, messages: dict[str, Message]) -> list[dict]:
    """What the orchestrator (A or B) must dispatch next. Model and attempt are chosen by code;
    the prompt (method A, file mode) is generated by code too."""
    manifest = read_json(work_dir / "batches" / "manifest.json")
    origins = OriginIndex(messages)
    pending = []
    for batch_id in manifest["batch_ids"]:
        record = validate_batch_file(work_dir, batch_id, messages, origins)
        if record is not None and not (record["needs_retry"] and record["attempts"] < config.MAX_ATTEMPTS):
            continue
        attempt = 1 if record is None else record["attempts"] + 1
        batch = read_json(work_dir / "batches" / f"{batch_id}.json")
        pending.append({
            "batch_id": batch_id, "attempt": attempt, "model": config.MODEL_BY_ATTEMPT[attempt],
            "prompt": extraction_prompt(batch, attempt, record, mode="file", work_dir=work_dir.resolve()),
        })
    return pending


def load_validated(work_dir: Path) -> list[dict]:
    manifest = read_json(work_dir / "batches" / "manifest.json")
    records = []
    for batch_id in manifest["batch_ids"]:
        path = work_dir / "validated" / f"{batch_id}.json"
        if path.exists():
            records.append(read_json(path))
    return records


def verify_evidence(evidence: list[dict], messages: dict[str, Message]) -> list[str]:
    """Final gate before anything ships: re-locate every quote in the message it cites."""
    errors = []
    for item in evidence:
        msg = messages.get(item.get("message_id", ""))
        quote = item.get("quote")
        if msg is None:
            errors.append(f"unknown message {item.get('message_id')!r}")
        elif quote_shape_error(quote) or not locate_compiled(msg.body, compile_quote(quote)):
            errors.append(f"quote not found in {msg.id}: {str(quote)[:60]!r}")
    return errors
