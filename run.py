"""Method B: Python orchestrates, each model step is one `claude -p` call on the subscription.

Same deterministic pipeline, same agent definitions (.claude/agents/*.md become the system
prompt), same code-generated task prompts and same work/ cache as method A (/observe). The only
difference is who dispatches: here a thread pool, there Claude Code's subagents.

  python run.py                 full run
  python run.py --until extract stop after extraction (e.g. to compare with method A)
  python run.py --max-batches 1 smoke test: extract at most one batch
"""
import argparse
import json
import shutil
import subprocess
import sys
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT))

from pipeline import config  # noqa: E402
from pipeline.batch import run_batching  # noqa: E402
from pipeline.consolidation import consolidation_status, inventory_text  # noqa: E402
from pipeline.drafts import draft_status  # noqa: E402
from pipeline.estimates import estimates_status  # noqa: E402
from pipeline.ingest import load_messages, run_ingest  # noqa: E402
from pipeline.jsonio import log_event, read_json  # noqa: E402
from pipeline.prompts import consolidation_prompt, draft_prompt, estimate_prompt, extraction_prompt  # noqa: E402
from pipeline.report import ReportError, write_report  # noqa: E402
from pipeline.textutil import strip_code_fences  # noqa: E402
from pipeline.validate import pending_batches  # noqa: E402

AGENTS_DIR = ROOT / ".claude" / "agents"
CALL_TIMEOUT_S = 900
STAGES = ("extract", "consolidate", "estimate", "report", "drafts")


class ClaudeError(RuntimeError):
    pass


def parse_agent(path: Path) -> tuple[dict, str]:
    """Split an agent definition into its frontmatter fields and its body."""
    text = path.read_text(encoding="utf-8")
    _, front, body = text.split("---", 2)
    meta = {}
    for line in front.strip().splitlines():
        key, _, value = line.partition(":")
        meta[key.strip()] = value.strip()
    return meta, body.strip() + "\n"


def system_prompt_file(work: Path, agent: str) -> Path:
    _, body = parse_agent(AGENTS_DIR / f"{agent}.md")
    path = work / "prompts" / f"{agent}.md"
    path.parent.mkdir(parents=True, exist_ok=True)
    if not path.exists() or path.read_text(encoding="utf-8") != body:
        path.write_text(body, encoding="utf-8", newline="\n")
    return path


def call_claude(prompt: str, model: str, system_file: Path) -> str:
    exe = shutil.which("claude")
    if exe is None:
        raise ClaudeError("the claude CLI is not on PATH")
    cmd = [exe, "-p", "--model", model, "--output-format", "json", "--tools", "",
           "--system-prompt-file", str(system_file)]
    try:
        proc = subprocess.run(cmd, input=prompt, capture_output=True, text=True, encoding="utf-8",
                              timeout=CALL_TIMEOUT_S, cwd=ROOT)
    except subprocess.TimeoutExpired as exc:
        raise ClaudeError(f"timed out after {CALL_TIMEOUT_S}s") from exc
    if proc.returncode != 0:
        raise ClaudeError(f"exit {proc.returncode}: {(proc.stderr or proc.stdout)[:400]}")
    try:
        data = json.loads(proc.stdout)
    except ValueError as exc:
        raise ClaudeError(f"unreadable CLI output: {proc.stdout[:200]}") from exc
    if data.get("is_error"):
        raise ClaudeError(str(data.get("result"))[:400])
    return data.get("result") or ""


def timed_call(work: Path, step: str, item: str, model: str, attempt: int, agent: str, prompt: str) -> str | None:
    """One logged model call; failures are logged and leave the item pending for the next round."""
    start = time.monotonic()
    try:
        result = call_claude(prompt, model, system_prompt_file(work, agent))
    except ClaudeError as exc:
        log_event(work, "model_call", step=step, item=item, model=model, attempt=attempt, ok=False,
                  seconds=round(time.monotonic() - start, 1), error=str(exc))
        return None
    log_event(work, "model_call", step=step, item=item, model=model, attempt=attempt, ok=True,
              seconds=round(time.monotonic() - start, 1), reply_chars=len(result))
    return result


def extract_one(work: Path, entry: dict) -> None:
    batch = read_json(work / "batches" / f"{entry['batch_id']}.json")
    validated = work / "validated" / f"{entry['batch_id']}.json"
    previous = read_json(validated) if validated.exists() else None
    prompt = extraction_prompt(batch, entry["attempt"], previous, mode="inline", batch_text=batch["text"])
    reply = timed_call(work, "extract", entry["batch_id"], entry["model"], entry["attempt"], "extractor", prompt)
    if reply is not None:
        out = work / "extract" / f"{entry['batch_id']}.json"
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(strip_code_fences(reply), encoding="utf-8", newline="\n")


def stage_extract(work: Path, workers: int, max_batches: int | None) -> list[dict]:
    messages = load_messages(work)
    allowed: set[str] | None = None  # with --max-batches, the same batches across retry rounds
    for _ in range(config.MAX_ATTEMPTS + 1):
        pending = pending_batches(work, messages)  # validates everything written so far
        if max_batches is not None:
            allowed = allowed if allowed is not None else {p["batch_id"] for p in pending[:max_batches]}
            pending = [p for p in pending if p["batch_id"] in allowed]
        if not pending:
            break
        print(f"extract: dispatching {len(pending)} batch(es)", flush=True)
        with ThreadPoolExecutor(max_workers=workers) as pool:
            list(pool.map(lambda e: extract_one(work, e), pending))
    return pending_batches(work, messages)


def consolidate_one(work: Path, row: dict) -> None:
    prompt = consolidation_prompt(row["pages"], row["attempt"], row["errors"], mode="inline",
                                  inventory_text=inventory_text(work, row["pages"]), run=row["run"])
    reply = timed_call(work, "consolidate", f"run-{row['run']}", row["model"], row["attempt"], "consolidator", prompt)
    if reply is not None:
        Path(row["output_path"]).write_text(strip_code_fences(reply), encoding="utf-8", newline="\n")


def stage_consolidate(work: Path, workers: int) -> dict:
    for _ in range(config.MAX_CONSOLIDATION_ATTEMPTS + 1):
        status = consolidation_status(work)
        if status["state"] != "pending":
            return status
        print(f"consolidate: dispatching {len(status['pending'])} run(s)", flush=True)
        with ThreadPoolExecutor(max_workers=workers) as pool:
            list(pool.map(lambda r: consolidate_one(work, r), status["pending"]))
    return consolidation_status(work)


def estimate_one(work: Path, row: dict) -> None:
    text = Path(row["input_path"]).read_text(encoding="utf-8")
    prompt = estimate_prompt(row["run"], row["attempt"], row["errors"], mode="inline", input_text=text)
    reply = timed_call(work, "estimate", f"run-{row['run']}", row["model"], row["attempt"], "estimator", prompt)
    if reply is not None:
        Path(row["output_path"]).write_text(strip_code_fences(reply), encoding="utf-8", newline="\n")


def stage_estimate(work: Path, workers: int) -> dict:
    messages = load_messages(work)
    for _ in range(config.MAX_ESTIMATE_ATTEMPTS + 1):
        status = estimates_status(work, messages)
        if status["state"] != "pending":
            return status
        print(f"estimate: dispatching {len(status['pending'])} run(s)", flush=True)
        with ThreadPoolExecutor(max_workers=workers) as pool:
            list(pool.map(lambda r: estimate_one(work, r), status["pending"]))
    return estimates_status(work, messages)


def draft_one(work: Path, row: dict) -> None:
    facts = Path(row["input_path"]).read_text(encoding="utf-8")
    prompt = draft_prompt(row["process_id"], row["attempt"], row["errors"], mode="inline", input_text=facts)
    reply = timed_call(work, "draft", row["process_id"], row["model"], row["attempt"], "drafter", prompt)
    if reply is not None:
        out = Path(row["output_path"])
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(strip_code_fences(reply), encoding="utf-8", newline="\n")


def stage_drafts(work: Path, out: Path, workers: int) -> list[dict]:
    messages = load_messages(work)
    for _ in range(config.MAX_DRAFT_ATTEMPTS + 1):
        pending = [r for r in draft_status(work, out, messages) if r["state"] == "pending"]
        if not pending:
            break
        print(f"drafts: dispatching {len(pending)}", flush=True)
        with ThreadPoolExecutor(max_workers=workers) as pool:
            list(pool.map(lambda r: draft_one(work, r), pending))
    return draft_status(work, out, messages)


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--workers", type=int, default=6)
    parser.add_argument("--until", choices=STAGES, default="drafts")
    parser.add_argument("--max-batches", type=int, default=None)
    args = parser.parse_args(argv)
    work, out = config.WORK_DIR, config.OUT_DIR
    started = time.monotonic()
    log_event(work, "run_start", method="B", until=args.until, workers=args.workers)

    run_ingest(config.CORPUS_DIR, work)
    run_batching(list(load_messages(work).values()), work)
    left = stage_extract(work, args.workers, args.max_batches)
    print(f"extract: {len(left)} batch(es) still pending", flush=True)
    if args.until == "extract" or args.max_batches is not None:
        return 0

    status = stage_consolidate(work, args.workers)
    if status["state"] != "done":
        sys.stderr.write(f"consolidation {status['state']}: {status.get('errors')}\n")
        return 1
    if args.until == "consolidate":
        return 0
    status = stage_estimate(work, args.workers)
    if status["state"] != "done":
        sys.stderr.write(f"estimates {status['state']}: {status.get('errors')}\n")
        return 1
    if args.until == "estimate":
        return 0
    try:
        report = write_report(work, out, load_messages(work))
        if args.until == "report":
            return 0
        drafts = stage_drafts(work, out, args.workers)
        report = write_report(work, out, load_messages(work))
    except ReportError as exc:
        sys.stderr.write(f"report failed: {exc}\n")
        return 1
    seconds = round(time.monotonic() - started)
    log_event(work, "run_end", method="B", seconds=seconds, **report["totals"])
    print(json.dumps(report["totals"] | {
        "opportunities": len(report["opportunities"]),
        "artifacts": sum(1 for d in drafts if d["state"] == "done"),
        "drafts_failed": [d["process_id"] for d in drafts if d["state"] == "failed"],
        "seconds": seconds}, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
