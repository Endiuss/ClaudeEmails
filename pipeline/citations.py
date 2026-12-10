"""Verbatim quote location. The single rule every citation check in the system uses.

A quote matches when its words appear in the text in the same order, with identical characters
(case-sensitive), allowing only these differences:
  * any run of whitespace in the text may stand where the quote has a single space
    (mail wraps lines at ~76 characters), and
  * reply markers ('>') between words are ignored, and
  * typographic quotes/dashes are folded to ASCII on both sides.
Nothing else is forgiven: no paraphrase, no elision, no case change.
"""
import re

from . import config
from .textutil import fold_punct

_SEPARATOR = r"[\s>]+"


def quote_shape_error(quote) -> str | None:
    if not isinstance(quote, str):
        return "quote_not_string"
    stripped = quote.strip()
    if len(stripped) < config.MIN_QUOTE_CHARS or len(stripped.split()) < config.MIN_QUOTE_WORDS:
        return "quote_too_short"
    if len(stripped) > config.MAX_QUOTE_CHARS:
        return "quote_too_long"
    if "..." in stripped or "…" in stripped:
        return "quote_has_elision"
    return None


def compile_quote(quote: str) -> re.Pattern:
    tokens = fold_punct(quote).split()
    return re.compile(_SEPARATOR.join(re.escape(token) for token in tokens))


def locate(text: str, quote: str) -> tuple[int, int] | None:
    """Return the (start, end) span of the quote in text, or None."""
    if quote_shape_error(quote) or not text:
        return None
    match = compile_quote(quote).search(fold_punct(text))
    return match.span() if match else None


def locate_compiled(text: str, pattern: re.Pattern) -> tuple[int, int] | None:
    match = pattern.search(fold_punct(text)) if text else None
    return match.span() if match else None
