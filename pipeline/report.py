"""Assemble out/report.json from validated extractions + consolidation + the median estimates.
Refuses to ship a claim whose evidence does not re-verify against the raw message, or figures whose
estimates were not made for exactly these processes."""
from pathlib import Path

from .aggregate import build_processes
from .drafts import finished_artifacts
from .estimates import EstimatesNotReady, combined_estimates
from .ingest import Message
from .jsonio import log_event, read_json, write_json
from .schemas import consolidation_errors
from .score import rank_opportunities, totals
from .validate import load_validated, verify_evidence


class ReportError(RuntimeError):
    pass


def scope(messages: dict[str, Message]) -> dict:
    """What every figure in the report is measured over. All figures are observed, not projected."""
    canonical = [m for m in messages.values() if m.duplicate_of is None]
    mailboxes: dict[str, int] = {}
    for m in canonical:
        owner = m.id.split("/", 1)[0]
        mailboxes[owner] = mailboxes.get(owner, 0) + 1
    months = sorted(m.month for m in canonical if m.month)
    return {
        "basis": "observed",
        "mailboxes": dict(sorted(mailboxes.items())),
        "messages": len(canonical),
        "first_month": months[0] if months else None,
        "last_month": months[-1] if months else None,
        "statement": (f"All hours and dollars are what this archive directly shows: {len(mailboxes)} mailboxes, "
                      f"{len(canonical):,} unique messages, {months[0] if months else '?'} to "
                      f"{months[-1] if months else '?'}. They are not projected to the whole company, "
                      "so they are a floor, not an estimate of total cost."),
    }


def build_report(work_dir: Path, messages: dict[str, Message]) -> dict:
    consolidation = read_json(work_dir / "consolidation.json")
    errors = consolidation_errors(consolidation)
    if errors:
        raise ReportError("consolidation.json invalid: " + "; ".join(errors[:10]))
    validated = load_validated(work_dir)
    processes, diagnostics = build_processes(consolidation, validated, messages)
    try:
        estimates = combined_estimates(work_dir, processes, messages)
    except EstimatesNotReady as exc:
        raise ReportError(str(exc)) from exc
    processes = [{**p, **estimates[p["process_id"]]} for p in processes]
    evidence_errors = [e for p in processes for e in verify_evidence(p["evidence"], messages)]
    if evidence_errors:
        raise ReportError("evidence failed re-verification: " + "; ".join(evidence_errors[:10]))
    opportunities = rank_opportunities(processes)
    manifest = read_json(work_dir / "batches" / "manifest.json")
    coverage = {
        "batches": len(manifest["batch_ids"]),
        "batches_validated": len(validated),
        "messages_in_batches": manifest["messages_covered"],
        "observations_accepted": sum(len(v["accepted"]) for v in validated),
        "observations_rejected": sum(v.get("rejected_total", len(v["rejected"])) for v in validated),
        "batches_with_retries": sum(1 for v in validated if v["attempts"] > 1),
        "citations_in_report": sum(len(p["evidence"]) for p in processes),
        "messages_cited": len({e["message_id"] for p in processes for e in p["evidence"]}),
        "consolidation_runs": len(consolidation.get("consensus", {}).get("runs_used", [1])),
    }
    artifacts = {a["process_id"]: a for a in finished_artifacts(work_dir)}
    opportunities = [{**o, "artifact": artifacts.get(o["process_id"])} for o in opportunities]
    report = {
        "scope": scope(messages),
        "totals": totals(opportunities),
        "opportunities": opportunities,
        "processes": processes,
        "coverage": coverage,
        "diagnostics": {**diagnostics, "consolidation_consensus": consolidation.get("consensus")},
    }
    log_event(work_dir, "report", processes=len(processes), opportunities=len(opportunities),
              total_dollars_month=report["totals"]["dollars_month"], **coverage)
    return report


def write_report(work_dir: Path, out_dir: Path, messages: dict[str, Message]) -> dict:
    report = build_report(work_dir, messages)
    write_json(out_dir / "report.json", report)
    return report
