"""Draft gate: writes the facts each drafter works from, and checks the drafts it returns.

Facts are generated from out/report.json, so every figure and source a draft may use was computed
or verified by code. A draft passes only if its Sources section reproduces facts sources exactly,
its inline [Sn] references all resolve, and every dollar figure in it appears in its facts.
"""
import re
from decimal import ROUND_HALF_UP, Decimal, InvalidOperation
from pathlib import Path

from . import config
from .ingest import Message
from .jsonio import log_event, read_json, sha256_text, write_json
from .prompts import draft_prompt
from .validate import verify_evidence

STATE_FILE = "drafts_state.json"
INPUT_DIR = "draft_inputs"
ARTIFACT_DIR = "artifacts"
RETIRED_DIR = "artifacts_retired"
_SIGNAL_PRIORITY = {"stall": 0, "rework": 1, "manual_step": 2, "handoff": 3, "instance": 4}
_SOURCE_LINE = re.compile(r'^\s*[-*]\s*\[S(\d+)\]\s+(\S+?):?\s+(?:\([a-z_]+\)\s+)?"(.+)"\s*$')
_INLINE_REF = re.compile(r"\[S(\d+)\]")
_DOLLARS = re.compile(r"\$\s?(\d[\d,]*(?:\.\d+)?)")


def select_evidence(evidence: list[dict]) -> list[dict]:
    """Deterministic pick: one per message first (stalls and rework before plain instances)."""
    ordered = sorted(evidence, key=lambda o: (_SIGNAL_PRIORITY.get(o["signal"], 9), o["message_id"], o["quote"]))
    chosen, seen = [], set()
    for item in ordered:
        if item["message_id"] not in seen:
            chosen.append(item)
            seen.add(item["message_id"])
    rest = [o for o in ordered if o not in chosen]
    return (chosen + rest)[:config.MAX_DRAFT_EVIDENCE]


def _rate_text(rate: str) -> str:
    """Show the stored 4-decimal rate the way the formula line does (2 decimals)."""
    return str(Decimal(rate).quantize(Decimal("0.01"), ROUND_HALF_UP))


def facts_text(proc: dict, opp: dict, scope_statement: str) -> str:
    m, s = proc["metrics"], proc["stalls"]
    people = ", ".join(f"{who} ({n})" for who, n in proc["actors"]["senders"][:5]) or "unknown"
    lines = [
        f"# Facts for: {proc['name']} (process_id: {proc['process_id']})",
        f"Artifact type to produce: {proc['artifact_type']}",
        f"Description: {proc['description']}",
        f"Automation idea: {proc['automation_idea']}",
        "",
        "## Measured by code (use these figures verbatim; do not compute new ones)",
        f"- Basis: {scope_statement} Describe figures as observed, never as the company's total cost.",
        f"- Occurrences observed: {m['occurrences']} threads ({m['messages']} messages), "
        f"{m['first_month'] or 'n/a'} to {m['last_month'] or 'n/a'}; {_rate_text(m['monthly_rate'])} per month",
        f"- Opportunity: {opp['hours_month']} hours/month, ${opp['dollars_month']}/month",
        f"- Formula: {opp['formula']}",
        f"- Reply gaps in these threads: median {s['median_gap_hours']} h, p90 {s['p90_gap_hours']} h, "
        f"{s['long_gaps']} gaps over {config.STALL_GAP_HOURS} h",
        f"- People who send most of this traffic: {people}",
        "",
        "## Sources (verbatim, verified by code; cite as [S1], [S2], ...)",
    ]
    for i, item in enumerate(select_evidence(proc["evidence"]), start=1):
        lines.append(f'- [S{i}] {item["message_id"]} ({item["signal"]}) "{item["quote"]}"')
    return "\n".join(lines) + "\n"


def _facts_sources(text: str) -> dict[int, tuple[str, str]]:
    return {int(m.group(1)): (m.group(2), m.group(3)) for m in map(_SOURCE_LINE.match, text.splitlines()) if m}


def _allowed_dollars(facts: str) -> set[Decimal]:
    return {_to_decimal(x) for x in _DOLLARS.findall(facts)} | {config.HOURLY_RATE_USD}


def _to_decimal(raw: str) -> Decimal | None:
    try:
        return Decimal(raw.replace(",", ""))
    except InvalidOperation:
        return None


def check_draft(draft: str, facts: str, messages: dict[str, Message]) -> list[str]:
    errors = []
    if not draft.lstrip().startswith("# "):
        errors.append("the artifact must start with a '# ' title line")
    body, _, sources_part = draft.partition("## Sources")
    if not sources_part:
        return errors + ["the artifact must end with a '## Sources' section"]
    known = _facts_sources(facts)
    cited = _facts_sources(sources_part)
    if len(cited) < config.MIN_DRAFT_SOURCES:
        errors.append(f"cite at least {config.MIN_DRAFT_SOURCES} sources in '## Sources' (found {len(cited)})")
    for n, (mid, quote) in sorted(cited.items()):
        if n not in known:
            errors.append(f"[S{n}] is not a source in the facts file")
        elif known[n] != (mid, quote):
            errors.append(f"[S{n}] must be copied exactly from the facts file: {known[n][0]} \"{known[n][1][:80]}\"")
    errors += verify_evidence([{"message_id": mid, "quote": q} for mid, q in cited.values()], messages)
    refs = {int(n) for n in _INLINE_REF.findall(body)}
    errors += [f"[S{n}] is referenced in the text but not listed in '## Sources'" for n in sorted(refs - set(cited))]
    if len(refs) < 2:
        errors.append("reference sources inline as [S1], [S2] where the text relies on them (at least 2)")
    allowed = _allowed_dollars(facts)
    for raw in _DOLLARS.findall(body):
        if _to_decimal(raw) not in allowed:
            errors.append(f"${raw} does not appear in the facts file; use only the dollar figures given")
    return errors


def _draft_targets(out_dir: Path) -> tuple[list[tuple[dict, dict]], str]:
    report = read_json(out_dir / "report.json")
    procs = {p["process_id"]: p for p in report["processes"]}
    targets = [(procs[o["process_id"]], o) for o in report["opportunities"] if o["draft_artifact"]]
    return targets, report["scope"]["statement"]


def retire_stale_artifacts(work_dir: Path, out_dir: Path, current: set[str]) -> list[str]:
    """Move drafts for processes the report no longer selects out of out/ (into work/), so out/
    holds only what the report links. Nothing is deleted."""
    folder = out_dir / ARTIFACT_DIR
    if not folder.exists():
        return []
    retired = []
    for path in sorted(folder.glob("*.md")):
        if path.stem in current:
            continue
        target = work_dir / RETIRED_DIR / path.name
        target.parent.mkdir(parents=True, exist_ok=True)
        path.replace(target)
        retired.append(path.stem)
    if retired:
        log_event(work_dir, "artifacts_retired", process_ids=retired)
    return retired


def _fresh_entry(facts_sha: str, artifact: Path, had_facts: bool) -> dict:
    """State for new facts. A draft written against earlier facts is stale: it waits for a rewrite."""
    stale = sha256_text(artifact.read_text(encoding="utf-8")) if had_facts and artifact.exists() else None
    return {"input_sha": facts_sha, "attempts": 0, "ok": False, "errors": [], "checked_sha": None,
            "stale_sha": stale}


def _check_one(work_dir: Path, out_dir: Path, pid: str, facts: str, entry: dict,
               messages: dict[str, Message]) -> dict:
    artifact = out_dir / ARTIFACT_DIR / f"{pid}.md"
    if not artifact.exists():
        return {**entry, "ok": False, "checked_sha": None}
    text = artifact.read_text(encoding="utf-8")
    sha = sha256_text(text)
    if sha in (entry.get("checked_sha"), entry.get("stale_sha")):
        return entry
    errors = check_draft(text, facts, messages)
    log_event(work_dir, "draft_check", process_id=pid, attempt=entry["attempts"] + 1, ok=not errors,
              errors=errors[:5])
    return {**entry, "attempts": entry["attempts"] + 1, "checked_sha": sha, "ok": not errors, "errors": errors}


def draft_status(work_dir: Path, out_dir: Path, messages: dict[str, Message]) -> list[dict]:
    """Write facts files, check any new drafts, and list what to dispatch (state per process)."""
    state_path = work_dir / STATE_FILE
    state = read_json(state_path) if state_path.exists() else {}
    new_state, status = {}, []
    targets, scope_statement = _draft_targets(out_dir)
    retire_stale_artifacts(work_dir, out_dir, {proc["process_id"] for proc, _ in targets})
    for proc, opp in targets:
        pid = proc["process_id"]
        facts = facts_text(proc, opp, scope_statement)
        input_path = work_dir / INPUT_DIR / f"{pid}.md"
        input_path.parent.mkdir(parents=True, exist_ok=True)
        input_path.write_text(facts, encoding="utf-8", newline="\n")
        entry = state.get(pid, {})
        if entry.get("input_sha") != sha256_text(facts):
            entry = _fresh_entry(sha256_text(facts), out_dir / ARTIFACT_DIR / f"{pid}.md", had_facts=bool(entry))
        entry = _check_one(work_dir, out_dir, pid, facts, entry, messages)
        new_state[pid] = {**entry, "artifact_type": proc["artifact_type"]}
        status.append(_status_row(work_dir, out_dir, pid, entry, input_path))
    write_json(state_path, new_state)
    return status


def _status_row(work_dir: Path, out_dir: Path, pid: str, entry: dict, input_path: Path) -> dict:
    if entry["ok"]:
        return {"process_id": pid, "state": "done", "attempts": entry["attempts"]}
    if entry["attempts"] >= config.MAX_DRAFT_ATTEMPTS:
        return {"process_id": pid, "state": "failed", "attempts": entry["attempts"], "errors": entry["errors"]}
    attempt = entry["attempts"] + 1
    output_path = (out_dir / ARTIFACT_DIR / f"{pid}.md").resolve()
    return {"process_id": pid, "state": "pending", "attempt": attempt, "model": config.DRAFT_MODEL,
            "input_path": str(input_path.resolve()), "output_path": str(output_path), "errors": entry["errors"],
            "prompt": draft_prompt(pid, attempt, entry["errors"], mode="file", input_path=input_path.resolve(),
                                   output_path=output_path)}


def finished_artifacts(work_dir: Path) -> list[dict]:
    state_path = work_dir / STATE_FILE
    if not state_path.exists():
        return []
    return [{"process_id": pid, "artifact_type": e["artifact_type"], "path": f"{ARTIFACT_DIR}/{pid}.md"}
            for pid, e in sorted(read_json(state_path).items()) if e["ok"]]
