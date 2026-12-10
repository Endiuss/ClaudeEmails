"""Pack canonical messages into token-budgeted batches, keeping threads together.

Batch id = hash of (prompt version + rendered text), so an unchanged corpus and prompt yield the
same ids and finished extractions are reused on re-run.
"""
from dataclasses import dataclass
from pathlib import Path

from . import config
from .ingest import Message
from .jsonio import log_event, sha256_text, write_json
from .textutil import natural_key


@dataclass(frozen=True)
class Batch:
    batch_id: str
    message_ids: tuple[str, ...]
    views: tuple[str, ...]
    est_tokens: int

    @property
    def text(self) -> str:
        return "".join(self.views)

    def pages(self) -> list[str]:
        """Split at message boundaries so every page fits one Read call."""
        pages, current, tokens, lines = [], [], 0, 0
        for view in self.views:
            v_tokens, v_lines = estimate_tokens(view), view.count("\n")
            if current and (tokens + v_tokens > config.PAGE_MAX_TOKENS or lines + v_lines > config.PAGE_MAX_LINES):
                pages.append("".join(current))
                current, tokens, lines = [], 0, 0
            current.append(view)
            tokens += v_tokens
            lines += v_lines
        if current:
            pages.append("".join(current))
        return pages

    def page_paths(self) -> list[str]:
        """Paths relative to the work dir."""
        return [f"batches/{self.batch_id}/page-{i}.txt" for i in range(1, len(self.pages()) + 1)]

    def to_dict(self) -> dict:
        return {"batch_id": self.batch_id, "prompt_version": config.PROMPT_VERSION,
                "message_ids": list(self.message_ids), "est_tokens": self.est_tokens,
                "pages": self.page_paths(), "text": self.text}


def estimate_tokens(text: str) -> int:
    return -(-len(text) // config.CHARS_PER_TOKEN)


def _recipients(m: Message) -> str:
    people = list(m.to) + list(m.cc)
    shown = ", ".join(people[:config.MAX_RECIPIENTS_SHOWN])
    extra = len(people) - config.MAX_RECIPIENTS_SHOWN
    return shown + (f" (+{extra} more)" if extra > 0 else "")


def _truncate(text: str, limit: int, what: str) -> str:
    if len(text) <= limit:
        return text
    return text[:limit] + f"\n[... {what} truncated by ingest at {limit} characters ...]"


def split_own_text(text: str, limit: int = config.MAX_OWN_CHARS) -> list[str]:
    """Split text into consecutive parts of at most `limit` characters, at line breaks where possible.

    Nothing is dropped: joining the parts with the line breaks they were split at gives back the text.
    """
    parts, rest = [], text
    while len(rest) > limit:
        cut = rest.rfind("\n", 0, limit + 1)
        if cut > 0:
            parts.append(rest[:cut])
            rest = rest[cut + 1:]
        else:
            parts.append(rest[:limit])
            rest = rest[limit:]
    parts.append(rest)
    return parts


def model_views(m: Message) -> list[str]:
    """The exact text a model sees for one message: one view, or one per part of long own text.

    Every part repeats the header so the message id can be cited from any part. Quoted/forwarded
    text is context only (it is usually its own message in the corpus) and rides on the last part.
    """
    header = [f"=== MESSAGE id={m.id}",
              f"Date: {m.date or 'UNKNOWN'} | From: {m.sender or 'UNKNOWN'} | To: {_recipients(m) or 'UNKNOWN'}",
              f"Subject: {m.subject or '(none)'}"]
    parts = split_own_text(m.model_own_text) if m.model_own_text else ["(empty)"]
    views = []
    for i, own in enumerate(parts, start=1):
        lines = list(header)
        if len(parts) > 1:
            lines.append(f"Part: {i} of {len(parts)} (one message, split by ingest; cite it by the id above)")
        lines += ["--- own text ---", own]
        if m.quoted_text and i == len(parts):
            lines += ["--- quoted/forwarded text (earlier messages) ---",
                      _truncate(m.quoted_text, config.QUOTED_CONTEXT_CHARS, "quoted text")]
        views.append("\n".join(lines) + "\n")
    return views


def model_view(m: Message) -> str:
    """All of a message's views as one string."""
    return "".join(model_views(m))


def _sort_key(m: Message) -> tuple:
    return (m.date or "9999", natural_key(m.id))


def group_threads(messages: list[Message]) -> list[list[Message]]:
    threads: dict[str, list[Message]] = {}
    for m in messages:
        if m.duplicate_of is None:
            threads.setdefault(m.thread_key, []).append(m)
    ordered = [sorted(ms, key=_sort_key) for ms in threads.values()]
    return sorted(ordered, key=lambda ms: (_sort_key(ms[0]), ms[0].thread_key))


def _make_batch(items: list[tuple[Message, str]]) -> Batch:
    text = "".join(view for _, view in items)
    return Batch(
        batch_id=sha256_text(config.PROMPT_VERSION + "\n" + text)[:16],
        message_ids=tuple(dict.fromkeys(m.id for m, _ in items)),
        views=tuple(view for _, view in items),
        est_tokens=estimate_tokens(text),
    )


def build_batches(messages: list[Message], budget: int = config.BATCH_TOKEN_BUDGET) -> list[Batch]:
    """Greedy packing: a thread starts a new batch if it would not fit; a thread larger than the
    budget is split across consecutive batches, between messages or between parts of one message."""
    batches: list[Batch] = []
    current: list[tuple[Message, str]] = []
    used = 0
    for thread in group_threads(messages):
        views = [(m, view) for m in thread for view in model_views(m)]
        thread_tokens = sum(estimate_tokens(v) for _, v in views)
        if current and used + thread_tokens > budget:
            batches.append(_make_batch(current))
            current, used = [], 0
        for m, view in views:
            tokens = estimate_tokens(view)
            if current and used + tokens > budget:
                batches.append(_make_batch(current))
                current, used = [], 0
            current.append((m, view))
            used += tokens
    if current:
        batches.append(_make_batch(current))
    return batches


def run_batching(messages: list[Message], work_dir: Path) -> dict:
    """Write work/batches/<id>.json (only new ones) and the manifest the orchestrators read."""
    batches = build_batches(messages)
    batch_dir = work_dir / "batches"
    written = 0
    for b in batches:
        path = batch_dir / f"{b.batch_id}.json"
        if not path.exists():
            for rel, page in zip(b.page_paths(), b.pages()):
                page_path = work_dir / rel
                page_path.parent.mkdir(parents=True, exist_ok=True)
                page_path.write_text(page, encoding="utf-8", newline="\n")
            write_json(path, b.to_dict())
            written += 1
    manifest = {
        "prompt_version": config.PROMPT_VERSION,
        "token_budget": config.BATCH_TOKEN_BUDGET,
        "batch_ids": [b.batch_id for b in batches],
        "messages_covered": len({mid for b in batches for mid in b.message_ids}),
        "est_tokens_total": sum(b.est_tokens for b in batches),
        "est_tokens_max": max((b.est_tokens for b in batches), default=0),
    }
    write_json(batch_dir / "manifest.json", manifest)
    log_event(work_dir, "batch", batches=len(batches), new=written,
              est_tokens_total=manifest["est_tokens_total"])
    return manifest
