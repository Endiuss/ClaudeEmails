"""Synthetic emails for tests. No real corpus data, no model."""
from pathlib import Path

from pipeline.ingest import Message, dedupe, parse_message


def raw_email(body: str, *, date: str | None = "Mon, 05 Mar 2001 09:00:00 -0800 (PST)",
              sender: str = "a.person@enron.com", to: str = "b.person@enron.com",
              subject: str = "Daily noms", message_id: str = "<1@thyme>", encoding: str = "7bit") -> bytes:
    headers = [f"Message-ID: {message_id}"]
    if date is not None:
        headers.append(f"Date: {date}")
    headers += [f"From: {sender}", f"To: {to}", f"Subject: {subject}", "Mime-Version: 1.0",
                "Content-Type: text/plain; charset=us-ascii", f"Content-Transfer-Encoding: {encoding}"]
    return ("\n".join(headers) + "\n\n" + body).encode("utf-8")


def make_message(rel_path: str, body: str, **kwargs) -> Message:
    return parse_message(raw_email(body, **kwargs), rel_path)


def messages_by_id(*messages: Message) -> dict[str, Message]:
    return {m.id: m for m in dedupe(list(messages))}


def write_corpus(root: Path, files: dict[str, bytes]) -> Path:
    for rel, data in files.items():
        path = root / rel
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(data)
    return root
