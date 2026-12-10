"""Every tunable number in the deterministic layer lives here, so NOTES.md can cite one file."""
from decimal import Decimal
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CORPUS_DIR = ROOT / "corpus"
WORK_DIR = ROOT / "work"
OUT_DIR = ROOT / "out"

# Bump when parsing/splitting logic changes, so cached ingest output is invalidated.
INGEST_VERSION = "ingest-v2"
# Bump when the extractor prompt or batch rendering changes, so batch ids change.
PROMPT_VERSION = "extract-v2"  # v2: long own text is split into parts, not truncated

# --- dates -----------------------------------------------------------------
# The archive covers 1999-2002; anything outside is a corrupt header (e.g. a 2031 date).
VALID_YEARS = range(1997, 2003)

# --- dedupe -----------------------------------------------------------------
# Same subject + body within this window = one email stored twice (the archive has copies whose
# Date header is shifted by 10-11h, and broadcasts copied into several mailboxes up to ~18h
# apart). A daily recurring message is ~24h apart and must stay distinct: it is an occurrence.
NEAR_DUP_WINDOW_HOURS = 20

# --- batching (sized for Haiku: smaller windows keep recall up) ------------
BATCH_TOKEN_BUDGET = 35_000
CHARS_PER_TOKEN = 4
MAX_OWN_CHARS = 12_000        # longest part of own text in one model view; longer text is split
QUOTED_CONTEXT_CHARS = 1_500  # quoted/forwarded text shown for context, truncated
TABLE_MIN_ROWS = 20           # runs of tabular lines this long are condensed for the model
TABLE_KEEP_HEAD = 5
TABLE_KEEP_TAIL = 2
MAX_RECIPIENTS_SHOWN = 5

# --- citation rules ---------------------------------------------------------
MIN_QUOTE_WORDS = 4
MIN_QUOTE_CHARS = 20
MAX_QUOTE_CHARS = 500

# --- retry / escalation (decided by code, never by the model) ---------------
RETRY_FAILURE_RATE = 0.20     # re-run a batch when more than this share of its quotes fail
# Attempt 1: Haiku. Attempt 2: Haiku again, shown the validator's rejections. Attempt 3: Sonnet.
MODEL_BY_ATTEMPT = {1: "haiku", 2: "haiku", 3: "sonnet"}
MAX_ATTEMPTS = max(MODEL_BY_ATTEMPT)
SELF_CORRECTION_LIMIT = 2     # the write hook gives feedback in-session only while attempts < this

# --- pages (Claude Code's Read tool truncates long files) -------------------
PAGE_MAX_TOKENS = 15_000
PAGE_MAX_LINES = 1_500

# --- consolidation & drafts (Sonnet) ----------------------------------------
CONSOLIDATION_MODEL = "sonnet"
DRAFT_MODEL = "sonnet"
CONSOLIDATION_SAMPLE_CHARS = 160
MIN_LABEL_COVERAGE = 0.95     # share of observations the consolidator must map or explicitly ignore
MAX_CONSOLIDATION_ATTEMPTS = 2
CONSOLIDATION_RUNS = 3        # independent consolidators; code keeps the most central answer
MIN_SUPPORT_TO_DRAFT = 0.5    # a process is drafted only if the other runs reproduce at least half of it
MAX_DRAFT_EVIDENCE = 15
MIN_DRAFT_SOURCES = 3
MAX_DRAFT_ATTEMPTS = 2

# --- metrics & money --------------------------------------------------------
STALL_GAP_HOURS = 48
# A reply gap is measured only from a message to a later reply (a "Re:" subject from another sender)
# in the same thread, and only if it came within this many hours. Without these rules, recurring
# mail that shares a subject ("Calpine Daily Gas Nomination") looks like a thread waiting for months.
MAX_REPLY_GAP_HOURS = 30 * 24
HOURLY_RATE_USD = Decimal("85")
# Estimates. Minutes per occurrence and the automatable share are model judgment, so they are
# constrained: the estimator may only pick values on these fixed scales, ESTIMATE_RUNS independent
# estimators answer, and code takes the median of their answers (an odd count keeps it on the scale).
MINUTES_SCALE = (5, 10, 15, 20, 30, 45, 60, 90, 120)
SHARE_SCALE = (Decimal("0.1"), Decimal("0.2"), Decimal("0.3"), Decimal("0.4"), Decimal("0.5"),
               Decimal("0.6"), Decimal("0.7"), Decimal("0.8"))
ESTIMATE_RUNS = 3
ESTIMATE_MODEL = "sonnet"
MAX_ESTIMATE_ATTEMPTS = 2
ESTIMATE_SAMPLE_QUOTES = 6
# Draft rule. All dollar figures are what the archive slice directly shows (4 mailboxes), so a
# fixed dollar cutoff would be arbitrary. Instead: draft for the top MAX_DRAFTS opportunities by
# observed $/month that also rest on at least DRAFT_MIN_OCCURRENCES observed occurrences (threads),
# so every artifact is grounded in a pattern, not an anecdote.
MAX_DRAFTS = 5
DRAFT_MIN_OCCURRENCES = 30
