"""Shape checks for what the models hand back. Hand-written so the repo needs no dependencies.

Extraction (Haiku, one file per batch, work/extract/<batch_id>.json):
  {"batch_id": str,
   "observations": [{"label": str, "message_id": str, "quote": str,
                     "signal": one of SIGNALS, "note": str (optional)}]}

Consolidation (Sonnet, one file, work/consolidation.json):
  {"processes": [{"process_id": str, "name": str, "description": str, "labels": [str],
                  "automation_idea": str, "artifact_type": one of ARTIFACT_TYPES}],
   "ignored_labels": [str]  (optional: labels judged not to be recurring work, e.g. newsletters)}

Estimates (Sonnet, ESTIMATE_RUNS independent files, work/estimates/run-<k>.json):
  {"estimates": [{"process_id": str, "minutes": one of MINUTES_SCALE,
                  "automation_share": one of SHARE_SCALE, "steps": [str], "rationale": str}]}
"""
import re
from decimal import Decimal

from . import config

SIGNALS = frozenset({"instance", "stall", "rework", "manual_step", "handoff"})
ARTIFACT_TYPES = frozenset({"sop", "email_template", "checklist", "template"})
MAX_LABEL_CHARS = 80
MAX_NOTE_CHARS = 300
_PROCESS_ID = re.compile(r"^[a-z0-9][a-z0-9-]{0,40}$")


def _nonempty_str(value, limit: int | None = None) -> bool:
    return isinstance(value, str) and value.strip() != "" and (limit is None or len(value) <= limit)


def observation_errors(obs) -> list[str]:
    if not isinstance(obs, dict):
        return ["observation_not_object"]
    errors = []
    if not _nonempty_str(obs.get("label"), MAX_LABEL_CHARS):
        errors.append("bad_label")
    if not _nonempty_str(obs.get("message_id")):
        errors.append("bad_message_id")
    if not _nonempty_str(obs.get("quote")):
        errors.append("bad_quote")
    if obs.get("signal") not in SIGNALS:
        errors.append("bad_signal")
    if "note" in obs and not (isinstance(obs["note"], str) and len(obs["note"]) <= MAX_NOTE_CHARS):
        errors.append("bad_note")
    return errors


def extraction_errors(obj, expected_batch_id: str) -> list[str]:
    """Top-level problems that make the whole file unusable."""
    if not isinstance(obj, dict):
        return ["extraction_not_object"]
    errors = []
    if obj.get("batch_id") != expected_batch_id:
        errors.append("batch_id_mismatch")
    if not isinstance(obj.get("observations"), list):
        errors.append("observations_not_list")
    return errors


def _number(value) -> bool:
    return isinstance(value, (int, float)) and not isinstance(value, bool)


def process_errors(proc) -> list[str]:
    if not isinstance(proc, dict):
        return ["process_not_object"]
    errors = []
    if not (isinstance(proc.get("process_id"), str) and _PROCESS_ID.match(proc["process_id"])):
        errors.append("bad_process_id")
    for field in ("name", "description", "automation_idea"):
        if not _nonempty_str(proc.get(field)):
            errors.append(f"bad_{field}")
    labels = proc.get("labels")
    if not (isinstance(labels, list) and labels and all(_nonempty_str(x) for x in labels)):
        errors.append("bad_labels")
    if proc.get("artifact_type") not in ARTIFACT_TYPES:
        errors.append("bad_artifact_type")
    return errors


def consolidation_errors(obj) -> list[str]:
    if not isinstance(obj, dict) or not isinstance(obj.get("processes"), list):
        return ["consolidation_not_object_with_processes"]
    errors = []
    seen = set()
    for i, proc in enumerate(obj["processes"]):
        errors += [f"process[{i}]: {e}" for e in process_errors(proc)]
        pid = proc.get("process_id") if isinstance(proc, dict) else None
        if pid in seen:
            errors.append(f"process[{i}]: duplicate_process_id")
        seen.add(pid)
    return errors


MAX_RATIONALE_CHARS = 600
MAX_STEPS = 8
MAX_STEP_CHARS = 120


def on_scale(value, scale) -> bool:
    """True if value is exactly one of the scale's values (numbers only, no strings or booleans)."""
    if not _number(value):
        return False
    return any(Decimal(str(value)) == Decimal(str(v)) for v in scale)


def estimate_errors(item) -> list[str]:
    if not isinstance(item, dict):
        return ["estimate_not_object"]
    errors = []
    if not on_scale(item.get("minutes"), config.MINUTES_SCALE):
        errors.append(f"minutes must be one of {', '.join(str(v) for v in config.MINUTES_SCALE)}")
    if not on_scale(item.get("automation_share"), config.SHARE_SCALE):
        errors.append(f"automation_share must be one of {', '.join(str(v) for v in config.SHARE_SCALE)}")
    steps = item.get("steps")
    if not (isinstance(steps, list) and 1 <= len(steps) <= MAX_STEPS
            and all(_nonempty_str(x, MAX_STEP_CHARS) for x in steps)):
        errors.append(f"steps must be 1 to {MAX_STEPS} short strings")
    if not _nonempty_str(item.get("rationale"), MAX_RATIONALE_CHARS):
        errors.append(f"rationale must be 1 to {MAX_RATIONALE_CHARS} characters")
    return errors


def estimates_errors(obj, process_ids: list[str]) -> list[str]:
    """Every process estimated exactly once, every value on its scale."""
    if not isinstance(obj, dict) or not isinstance(obj.get("estimates"), list):
        return ["estimates file must be an object with an \"estimates\" list"]
    errors, seen = [], set()
    expected = set(process_ids)
    for i, item in enumerate(obj["estimates"]):
        pid = item.get("process_id") if isinstance(item, dict) else None
        if pid not in expected:
            errors.append(f"estimates[{i}]: unknown process_id {pid!r}")
            continue
        if pid in seen:
            errors.append(f"estimates[{i}]: {pid} estimated twice")
        seen.add(pid)
        errors += [f"{pid}: {e}" for e in estimate_errors(item)]
    errors += [f"{pid}: missing estimate" for pid in process_ids if pid not in seen]
    return errors
