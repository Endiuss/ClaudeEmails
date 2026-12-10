"""Shape checks for what the models hand back. Hand-written so the repo needs no dependencies.

Extraction (Haiku, one file per batch, work/extract/<batch_id>.json):
  {"batch_id": str,
   "observations": [{"label": str, "message_id": str, "quote": str,
                     "signal": one of SIGNALS, "note": str (optional)}]}

Consolidation (Sonnet, one file, work/consolidation.json):
  {"processes": [{"process_id": str, "name": str, "description": str, "labels": [str],
                  "minutes_per_occurrence": number, "automation_share": number in [0, 1],
                  "automation_idea": str, "artifact_type": one of ARTIFACT_TYPES,
                  "estimate_rationale": str}],
   "ignored_labels": [str]  (optional: labels judged not to be recurring work, e.g. newsletters)}
"""
import re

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
    for field in ("name", "description", "automation_idea", "estimate_rationale"):
        if not _nonempty_str(proc.get(field)):
            errors.append(f"bad_{field}")
    labels = proc.get("labels")
    if not (isinstance(labels, list) and labels and all(_nonempty_str(x) for x in labels)):
        errors.append("bad_labels")
    minutes = proc.get("minutes_per_occurrence")
    if not (_number(minutes) and 0 < minutes <= config.MAX_MINUTES_PER_OCCURRENCE):
        errors.append("bad_minutes_per_occurrence")
    share = proc.get("automation_share")
    if not (_number(share) and 0 <= share <= 1):
        errors.append("bad_automation_share")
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
