"""PostToolUse hook (Write|Edit): runs the deterministic gate for whatever a subagent just wrote.

  work/extract/<batch>.json   -> citation validation of the extraction
  work/consolidation/run-<k>.json -> consolidation checks (labels exist, no conflicts, coverage)
  work/estimates/run-<k>.json -> estimate checks (scales, every process once)
  out/artifacts/<process>.md  -> draft checks

Exit 2 sends the gate's findings back to the model that wrote the file, so it fixes them in the
same session (one in-session correction; after that the orchestrator escalates). Exit 0 = nothing
to say. Exit 1 = the hook itself failed (shown to the user, does not block).
"""
import json
import re
import sys
import traceback
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))

from pipeline import config  # noqa: E402
from pipeline.consolidation import consolidation_status  # noqa: E402
from pipeline.drafts import draft_status  # noqa: E402
from pipeline.estimates import estimates_status  # noqa: E402
from pipeline.ingest import load_messages  # noqa: E402
from pipeline.jsonio import read_json  # noqa: E402
from pipeline.prompts import extraction_prompt  # noqa: E402
from pipeline.validate import OriginIndex, validate_batch_file  # noqa: E402

BLOCK = 2


def _relative(path_str: str, base: Path) -> str | None:
    try:
        return Path(path_str).resolve().relative_to(base.resolve()).as_posix()
    except (ValueError, OSError):
        return None


def check_extraction(batch_id: str) -> tuple[int, str]:
    work = config.WORK_DIR
    messages = load_messages(work)
    record = validate_batch_file(work, batch_id, messages, OriginIndex(messages))
    if record is None or not record["needs_retry"]:
        return 0, ""
    if record["attempts"] >= config.SELF_CORRECTION_LIMIT:
        return 0, ""  # the orchestrator re-dispatches on a stronger model
    batch = read_json(work / "batches" / f"{batch_id}.json")
    feedback = extraction_prompt(batch, record["attempts"] + 1, record, mode="file", work_dir=work.resolve())
    return BLOCK, ("The citation validator rejected part of what you wrote "
                   f"({len(record['rejected'])} of {record['total']}).\n" + feedback)


def check_consolidation(run: int) -> tuple[int, str]:
    status = consolidation_status(config.WORK_DIR)
    row = next((r for r in status.get("pending", []) if r["run"] == run), None)
    if row and row["errors"]:
        return BLOCK, row["prompt"]
    return 0, ""


def check_estimates(run: int) -> tuple[int, str]:
    status = estimates_status(config.WORK_DIR, load_messages(config.WORK_DIR))
    row = next((r for r in status.get("pending", []) if r["run"] == run), None)
    if row and row["errors"]:
        return BLOCK, row["prompt"]
    return 0, ""


def check_draft(process_id: str) -> tuple[int, str]:
    rows = draft_status(config.WORK_DIR, config.OUT_DIR, load_messages(config.WORK_DIR))
    row = next((r for r in rows if r["process_id"] == process_id), None)
    if row and row["state"] == "pending" and row["errors"]:
        return BLOCK, row["prompt"]
    return 0, ""


def route(file_path: str) -> tuple[int, str]:
    rel_work = _relative(file_path, config.WORK_DIR)
    rel_out = _relative(file_path, config.OUT_DIR)
    if rel_work and rel_work.startswith("extract/") and rel_work.count("/") == 1 and rel_work.endswith(".json"):
        return check_extraction(Path(rel_work).stem)
    if rel_work and re.fullmatch(r"consolidation/run-\d+\.json", rel_work):
        return check_consolidation(int(rel_work[len("consolidation/run-"):-len(".json")]))
    if rel_work and re.fullmatch(r"estimates/run-\d+\.json", rel_work):
        return check_estimates(int(rel_work[len("estimates/run-"):-len(".json")]))
    if rel_out and rel_out.startswith("artifacts/") and rel_out.endswith(".md"):
        return check_draft(Path(rel_out).stem)
    return 0, ""


def main() -> int:
    try:
        payload = json.load(sys.stdin)
        file_path = (payload.get("tool_input") or {}).get("file_path", "")
        code, message = route(file_path) if file_path else (0, "")
    except Exception:  # the hook must never take the session down
        sys.stderr.write("check_output hook failed:\n" + traceback.format_exc())
        return 1
    if message:
        sys.stderr.write(message + "\n")
    return code


if __name__ == "__main__":
    sys.exit(main())
