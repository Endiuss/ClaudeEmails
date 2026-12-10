"""Command line for the deterministic stages. Both orchestrators (A: /observe, B: run.py) use it.

  python -m pipeline ingest         parse, dedupe, thread -> work/messages.jsonl
  python -m pipeline batch          -> work/batches/<id>.json, page files, manifest.json
  python -m pipeline pending        validate new extractions; list batches to dispatch (with prompts)
  python -m pipeline validate       [--batch ID] validate extraction file(s); exit 2 if a retry is needed
  python -m pipeline consolidation  build consolidator input, check consolidation.json, say what to do
  python -m pipeline estimates      build estimator input, check the runs' answers, say what to dispatch
  python -m pipeline report         -> out/report.json (aggregate + score + evidence re-verification)
  python -m pipeline drafts         write draft facts, check drafts, list drafts to dispatch
"""
import argparse
import json
import sys
from pathlib import Path

from . import config
from .batch import run_batching
from .consolidation import consolidation_status
from .drafts import draft_status
from .estimates import EstimatesNotReady, estimates_status
from .ingest import load_messages, run_ingest
from .jsonio import read_json
from .report import ReportError, write_report
from .validate import OriginIndex, pending_batches, validate_batch_file

EXIT_RETRY_NEEDED = 2
EXIT_FAILED = 1


def _print(obj) -> None:
    sys.stdout.write(json.dumps(obj, indent=2) + "\n")


def cmd_ingest(args) -> int:
    report = run_ingest(args.corpus, args.work)
    _print({k: report[k] for k in ("messages", "canonical", "threads", "date_status", "with_quoted_text")}
           | {"duplicates": len(report["duplicates"])})
    return 0


def cmd_batch(args) -> int:
    manifest = run_batching(list(load_messages(args.work).values()), args.work)
    _print({k: v for k, v in manifest.items() if k != "batch_ids"} | {"batches": len(manifest["batch_ids"])})
    return 0


def cmd_pending(args) -> int:
    _print(pending_batches(args.work, load_messages(args.work)))
    return 0


def cmd_validate(args) -> int:
    messages = load_messages(args.work)
    origins = OriginIndex(messages)
    ids = [args.batch] if args.batch else read_json(args.work / "batches" / "manifest.json")["batch_ids"]
    results = [r for r in (validate_batch_file(args.work, b, messages, origins) for b in ids) if r]
    _print([{"batch_id": r["batch_id"], "accepted": len(r["accepted"]), "rejected": len(r["rejected"]),
             "failure_rate": r["failure_rate"], "needs_retry": r["needs_retry"], "attempts": r["attempts"]}
            for r in results])
    if args.batch and not results:
        return EXIT_FAILED
    return EXIT_RETRY_NEEDED if any(r["needs_retry"] for r in results) else 0


def cmd_consolidation(args) -> int:
    status = consolidation_status(args.work)
    _print(status)
    return EXIT_FAILED if status["state"] == "failed" else 0


def cmd_estimates(args) -> int:
    try:
        status = estimates_status(args.work, load_messages(args.work))
    except (EstimatesNotReady, FileNotFoundError) as exc:
        sys.stderr.write(f"estimates failed: {exc}\n")
        return EXIT_FAILED
    _print(status)
    return EXIT_FAILED if status["state"] == "failed" else 0


def cmd_report(args) -> int:
    try:
        report = write_report(args.work, args.out, load_messages(args.work))
    except (ReportError, FileNotFoundError) as exc:
        sys.stderr.write(f"report failed: {exc}\n")
        return EXIT_FAILED
    _print(report["totals"] | {"opportunities": len(report["opportunities"]),
                               "artifacts": sum(1 for o in report["opportunities"] if o["artifact"])})
    return 0


def cmd_drafts(args) -> int:
    status = draft_status(args.work, args.out, load_messages(args.work))
    _print(status)
    return EXIT_FAILED if any(s["state"] == "failed" for s in status) else 0


HANDLERS = {"ingest": cmd_ingest, "batch": cmd_batch, "pending": cmd_pending, "validate": cmd_validate,
            "consolidation": cmd_consolidation, "estimates": cmd_estimates, "report": cmd_report, "drafts": cmd_drafts}


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(prog="pipeline")
    parser.add_argument("--corpus", type=Path, default=config.CORPUS_DIR)
    parser.add_argument("--work", type=Path, default=config.WORK_DIR)
    parser.add_argument("--out", type=Path, default=config.OUT_DIR)
    sub = parser.add_subparsers(dest="command", required=True)
    for name in HANDLERS:
        command = sub.add_parser(name)
        if name == "validate":
            command.add_argument("--batch")
    args = parser.parse_args(argv)
    return HANDLERS[args.command](args)


if __name__ == "__main__":
    sys.exit(main())
