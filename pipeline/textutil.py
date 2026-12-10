"""Pure text helpers: own/quoted split, subject normalisation, table condensing, punctuation folding."""
import re

from . import config

# One-to-one character mapping only: offsets in folded text equal offsets in the original.
_PUNCT_FOLD = str.maketrans({
    "‘": "'", "’": "'", "“": '"', "”": '"',
    "–": "-", "—": "-", " ": " ",
})


def fold_punct(text: str) -> str:
    return text.translate(_PUNCT_FOLD)


# Where quoted or forwarded material starts. The earliest match wins.
_QUOTE_MARKERS = (
    re.compile(r"^[ \t>]*-{2,}\s*Original Message\s*-{2,}", re.M | re.I),
    re.compile(r"^[ \t>]*-{5,}\s*Forwarded by", re.M),
    re.compile(r"^[ \t]*From:[^\n]*\n[ \t]*Sent:", re.M),
    # Lotus Notes reply header: "Jane Doe@ENRON on 03/29/2000 04:44 PM"
    re.compile(r"^[^\n]*@[^\n]* on \d{1,2}/\d{1,2}/\d{2,4} \d{1,2}:\d{2}", re.M),
    # Lotus Notes forward block: "Vance L Taylor@ECT\n03/29/2000 04:44 PM\nTo: ..."
    re.compile(r"^[^\n]*@[A-Za-z]+[ \t]*\n[ \t]*\d{1,2}/\d{1,2}/\d{2,4} \d{1,2}:\d{2}[ \t]*[AP]M[ \t]*\n[ \t]*To:", re.M),
    re.compile(r"^>", re.M),
)


def split_own_quoted(body: str) -> tuple[str, str]:
    """Split a body into the sender's own text and the quoted/forwarded remainder."""
    starts = [m.start() for pattern in _QUOTE_MARKERS if (m := pattern.search(body))]
    if not starts:
        return body.strip(), ""
    cut = min(starts)
    return body[:cut].strip(), body[cut:].strip()


_SUBJECT_PREFIX = re.compile(r"^\s*(?:(?:re|fw|fwd)\s*(?:\[\d+\])?\s*:\s*)+", re.I)
_REPLY_PREFIX = re.compile(r"^\s*(?:(?:fw|fwd)\s*(?:\[\d+\])?\s*:\s*)*re\s*(?:\[\d+\])?\s*:", re.I)


def is_reply_subject(subject: str) -> bool:
    """True for "Re: ..." (also behind forward prefixes, e.g. "FW: RE: ..."); False for new mail and plain forwards."""
    return bool(_REPLY_PREFIX.match(subject or ""))


def normalize_subject(subject: str) -> str:
    stripped = _SUBJECT_PREFIX.sub("", subject or "")
    return " ".join(stripped.split()).lower()


_ROW = re.compile(r"\S+(?:\s+\S+){3,}")


def _is_table_row(line: str) -> bool:
    stripped = line.strip()
    return bool(_ROW.fullmatch(stripped)) and any(ch.isdigit() for ch in stripped)


def condense_tables(text: str) -> tuple[str, list[dict]]:
    """Replace long runs of tabular lines with head + tail + an elision marker.

    The full text is kept elsewhere for citation checks; this only shapes what the model reads.
    """
    lines = text.split("\n")
    out: list[str] = []
    tables: list[dict] = []
    i = 0
    while i < len(lines):
        if not _is_table_row(lines[i]):
            out.append(lines[i])
            i += 1
            continue
        j = i
        while j < len(lines) and _is_table_row(lines[j]):
            j += 1
        run = j - i
        if run >= config.TABLE_MIN_ROWS:
            elided = run - config.TABLE_KEEP_HEAD - config.TABLE_KEEP_TAIL
            out.extend(lines[i:i + config.TABLE_KEEP_HEAD])
            out.append(f"[... {elided} table rows elided by ingest; the table has {run} rows in total ...]")
            out.extend(lines[j - config.TABLE_KEEP_TAIL:j])
            tables.append({"start_line": i, "rows": run})
        else:
            out.extend(lines[i:j])
        i = j
    return "\n".join(out), tables


def strip_code_fences(text: str) -> str:
    """Tolerate a model wrapping its whole answer in ``` fences; nothing else is repaired."""
    stripped = text.strip()
    if stripped.startswith("```"):
        stripped = stripped.split("\n", 1)[1] if "\n" in stripped else ""
        stripped = stripped.rsplit("```", 1)[0]
    return stripped.strip() + "\n"


def natural_key(path: str) -> tuple:
    """Sort 'inbox/10' after 'inbox/9'."""
    return tuple(int(part) if part.isdigit() else part for part in re.split(r"(\d+)", path))
