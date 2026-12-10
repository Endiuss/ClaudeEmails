"""Parse every raw message, normalise it, deduplicate, assign threads. No model involved.

Message id = the file's path relative to corpus/ (e.g. 'farmer-d/logistics/1'). It is stable,
human-checkable, and survives the archive's empty or repeated Message-ID headers.
"""
import email
import hashlib
from dataclasses import asdict, dataclass, replace
from datetime import datetime, timezone
from email.utils import parsedate_to_datetime
from pathlib import Path

from . import config
from .jsonio import log_event, read_json, read_jsonl, sha256_bytes, write_json, write_jsonl
from .textutil import condense_tables, natural_key, normalize_subject, split_own_quoted


@dataclass(frozen=True)
class Message:
    id: str
    message_id: str
    date: str | None          # ISO 8601 with original offset, None when unusable
    month: str | None         # YYYY-MM in UTC, None when unusable
    date_status: str          # ok | missing | unparseable | out_of_range
    date_raw: str
    sender: str
    to: tuple[str, ...]
    cc: tuple[str, ...]
    subject: str
    thread_key: str
    encoding: str
    body: str                 # full decoded body: the text citations are checked against
    own_text: str
    quoted_text: str
    model_own_text: str       # own_text with long tables condensed (what the model reads)
    tables: tuple[dict, ...]
    duplicate_of: str | None = None

    def to_dict(self) -> dict:
        return asdict(self)

    @staticmethod
    def from_dict(row: dict) -> "Message":
        return Message(**{**row, "to": tuple(row["to"]), "cc": tuple(row["cc"]),
                          "tables": tuple(row["tables"])})


def _header(msg, name: str) -> str:
    value = msg.get(name)
    return " ".join(str(value).split()) if value is not None else ""


def _addresses(value: str) -> tuple[str, ...]:
    return tuple(a.strip().lower() for a in value.split(",") if a.strip())


def _parse_date(value: str) -> tuple[str | None, str | None, str]:
    if not value:
        return None, None, "missing"
    try:
        dt = parsedate_to_datetime(value)
    except (TypeError, ValueError, IndexError):
        return None, None, "unparseable"
    if dt is None:
        return None, None, "unparseable"
    if dt.year not in config.VALID_YEARS:
        return None, None, "out_of_range"
    utc = dt.astimezone(timezone.utc) if dt.tzinfo else dt.replace(tzinfo=timezone.utc)
    return dt.isoformat(), utc.strftime("%Y-%m"), "ok"


def _decode_body(msg) -> str:
    payload = msg.get_payload(decode=True)
    if payload is None:
        payload = str(msg.get_payload()).encode("utf-8", "replace")
    charset = msg.get_content_charset() or "us-ascii"
    try:
        text = payload.decode(charset)
    except (LookupError, UnicodeDecodeError):
        text = payload.decode("latin-1")
    return text.replace("\r\n", "\n").replace("\r", "\n")


def parse_message(raw: bytes, rel_path: str) -> Message:
    msg = email.message_from_bytes(raw)
    date_raw = _header(msg, "Date")
    date, month, date_status = _parse_date(date_raw)
    subject = _header(msg, "Subject")
    body = _decode_body(msg)
    own, quoted = split_own_quoted(body)
    model_own, tables = condense_tables(own)
    thread = normalize_subject(subject)
    return Message(
        id=rel_path,
        message_id=_header(msg, "Message-ID"),
        date=date, month=month, date_status=date_status, date_raw=date_raw,
        sender=_header(msg, "From").lower(),
        to=_addresses(_header(msg, "To")),
        cc=_addresses(_header(msg, "Cc")),
        subject=subject,
        thread_key=thread or f"msg:{rel_path}",
        encoding=_header(msg, "Content-Transfer-Encoding").lower() or "7bit",
        body=body, own_text=own, quoted_text=quoted, model_own_text=model_own,
        tables=tuple(tables),
    )


def _content_key(m: Message) -> str:
    material = "\x1f".join([m.sender, m.date_raw, normalize_subject(m.subject), " ".join(m.body.split())])
    return "content:" + hashlib.sha1(material.encode("utf-8")).hexdigest()


def _text_key(m: Message) -> str:
    material = normalize_subject(m.subject) + "\x1f" + " ".join(m.body.split())
    return hashlib.sha1(material.encode("utf-8")).hexdigest()


def _near_duplicate_pairs(messages: list[Message]) -> list[tuple[str, str]]:
    """Same subject+body, dated within NEAR_DUP_WINDOW_HOURS of the previous copy."""
    by_text: dict[str, list[Message]] = {}
    for m in messages:
        if m.date:
            by_text.setdefault(_text_key(m), []).append(m)
    window = config.NEAR_DUP_WINDOW_HOURS * 3600
    pairs = []
    for group in by_text.values():
        stamped = sorted(group, key=lambda m: (datetime.fromisoformat(m.date), natural_key(m.id)))
        for a, b in zip(stamped, stamped[1:]):
            if (datetime.fromisoformat(b.date) - datetime.fromisoformat(a.date)).total_seconds() < window:
                pairs.append((a.id, b.id))
    return pairs


def dedupe(messages: list[Message]) -> list[Message]:
    """Group duplicates and point every member at one canonical copy. Duplicates are: same
    Message-ID; same sender+date+subject+body; or same subject+body within the near-duplicate
    window. Recurring messages further apart stay distinct."""
    parent = {m.id: m.id for m in messages}

    def find(x: str) -> str:
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    def union(a: str, b: str) -> None:
        parent[find(b)] = find(a)

    first_by_key: dict[str, str] = {}
    for m in messages:
        keys = [_content_key(m)] + ([f"mid:{m.message_id}"] if m.message_id else [])
        for key in keys:
            if key in first_by_key:
                union(first_by_key[key], m.id)
            else:
                first_by_key[key] = m.id
    for a, b in _near_duplicate_pairs(messages):
        union(a, b)

    groups: dict[str, list[Message]] = {}
    for m in messages:
        groups.setdefault(find(m.id), []).append(m)
    canonical = {
        root: min(members, key=lambda m: (m.date_status != "ok", natural_key(m.id))).id
        for root, members in groups.items()
    }
    return [
        m if canonical[find(m.id)] == m.id else replace(m, duplicate_of=canonical[find(m.id)])
        for m in messages
    ]


def _corpus_files(corpus_dir: Path) -> list[Path]:
    files = [p for p in corpus_dir.rglob("*") if p.is_file()]
    return sorted(files, key=lambda p: natural_key(p.relative_to(corpus_dir).as_posix()))


def corpus_fingerprint(corpus_dir: Path) -> str:
    h = hashlib.sha256(config.INGEST_VERSION.encode())
    for path in _corpus_files(corpus_dir):
        h.update(path.relative_to(corpus_dir).as_posix().encode())
        h.update(sha256_bytes(path.read_bytes()).encode())
    return h.hexdigest()


def load_corpus(corpus_dir: Path) -> list[Message]:
    parsed = [parse_message(p.read_bytes(), p.relative_to(corpus_dir).as_posix())
              for p in _corpus_files(corpus_dir)]
    return dedupe(parsed)


def _report(messages: list[Message], fingerprint: str) -> dict:
    statuses: dict[str, int] = {}
    for m in messages:
        statuses[m.date_status] = statuses.get(m.date_status, 0) + 1
    canonical = [m for m in messages if m.duplicate_of is None]
    return {
        "fingerprint": fingerprint,
        "messages": len(messages),
        "canonical": len(canonical),
        "duplicates": [{"id": m.id, "duplicate_of": m.duplicate_of} for m in messages if m.duplicate_of],
        "date_status": statuses,
        "undated_ids": [m.id for m in messages if m.date_status != "ok"],
        "with_quoted_text": sum(1 for m in canonical if m.quoted_text),
        "condensed_tables": [{"id": m.id, "tables": list(m.tables)} for m in messages if m.tables],
        "threads": len({m.thread_key for m in canonical}),
    }


def run_ingest(corpus_dir: Path, work_dir: Path) -> dict:
    """Write work/messages.jsonl and work/ingest_report.json; skip if the corpus is unchanged."""
    fingerprint = corpus_fingerprint(corpus_dir)
    report_path = work_dir / "ingest_report.json"
    messages_path = work_dir / "messages.jsonl"
    if report_path.exists() and messages_path.exists():
        previous = read_json(report_path)
        if previous.get("fingerprint") == fingerprint:
            log_event(work_dir, "ingest", cached=True, messages=previous["messages"])
            return previous
    messages = load_corpus(corpus_dir)
    write_jsonl(messages_path, (m.to_dict() for m in messages))
    report = _report(messages, fingerprint)
    write_json(report_path, report)
    log_event(work_dir, "ingest", cached=False, messages=report["messages"],
              canonical=report["canonical"], duplicates=len(report["duplicates"]))
    return report


def load_messages(work_dir: Path) -> dict[str, Message]:
    return {row["id"]: Message.from_dict(row) for row in read_jsonl(work_dir / "messages.jsonl")}
