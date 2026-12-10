"""Read-only view model for the dashboard. Joins the report with message metadata and run logs.

No figure is computed here: every number shown comes from out/report.json (written by the
pipeline). This module only looks things up, and locates quotes for highlighting with the same
citations.locate rule the validator uses.
"""
import json
from collections import Counter
from pathlib import Path

from pipeline import config
from pipeline.citations import locate
from pipeline.ingest import Message, load_messages
from pipeline.jsonio import read_json

MAX_QUOTE_PARAM = 600


class DashboardData:
    def __init__(self, work_dir: Path = config.WORK_DIR, out_dir: Path = config.OUT_DIR,
                 corpus_dir: Path = config.CORPUS_DIR):
        self.corpus_dir = corpus_dir
        self.out_dir = out_dir
        self.report = read_json(out_dir / "report.json")
        self.messages: dict[str, Message] = load_messages(work_dir)
        self.ingest = read_json(work_dir / "ingest_report.json")
        self.run_log = _read_log(work_dir / "logs" / "run.jsonl")
        self.citations_by_message = self._index_citations()
        self.copies = self._index_copies()

    # --- indexes ------------------------------------------------------------
    def _index_citations(self) -> dict[str, list[dict]]:
        index: dict[str, list[dict]] = {}
        for proc in self.report["processes"]:
            for ev in proc["evidence"]:
                index.setdefault(ev["message_id"], []).append(
                    {"process_id": proc["process_id"], "process": proc["name"], "quote": ev["quote"],
                     "signal": ev["signal"], "section": ev["section"]})
        return index

    def _index_copies(self) -> dict[str, list[str]]:
        copies: dict[str, list[str]] = {}
        for m in self.messages.values():
            if m.duplicate_of:
                copies.setdefault(m.duplicate_of, []).append(m.id)
        return copies

    # --- payloads -----------------------------------------------------------
    def summary(self) -> dict:
        """Report without the heavy evidence lists, plus the figures for the headline tiles."""
        processes = [{k: v for k, v in p.items() if k != "evidence"} for p in self.report["processes"]]
        return {
            "scope": self.report["scope"], "totals": self.report["totals"],
            "opportunities": self.report["opportunities"], "processes": processes,
            "coverage": self.report["coverage"], "diagnostics": self.report["diagnostics"],
            "corpus": {"files": self.ingest["messages"], "unique": self.ingest["canonical"],
                       "duplicates": len(self.ingest["duplicates"]), "undated": self.ingest["undated_ids"],
                       "threads": self.ingest["threads"]},
            "run": self.run_summary(),
        }

    def process(self, process_id: str) -> dict | None:
        proc = next((p for p in self.report["processes"] if p["process_id"] == process_id), None)
        if proc is None:
            return None
        opp = next(o for o in self.report["opportunities"] if o["process_id"] == process_id)
        threads: dict[str, dict] = {}
        for ev in proc["evidence"]:
            m = self.messages[ev["message_id"]]
            group = threads.setdefault(m.thread_key, {"thread": m.subject or "(no subject)", "items": []})
            group["items"].append({**ev, "date": m.date, "month": m.month, "sender": m.sender,
                                   "subject": m.subject})
        groups = sorted(threads.values(), key=lambda g: min((i["date"] or "9999") for i in g["items"]))
        for g in groups:
            g["items"].sort(key=lambda i: (i["date"] or "9999", i["message_id"]))
        return {"process": {k: v for k, v in proc.items() if k != "evidence"}, "opportunity": opp,
                "threads": groups}

    def message(self, message_id: str, quote: str | None) -> dict | None:
        m = self.messages.get(message_id)
        if m is None:
            return None
        cited = self.citations_by_message.get(message_id, [])
        highlights = []
        for c in cited:
            span = locate(m.body, c["quote"])
            if span:
                highlights.append({"start": span[0], "end": span[1], "process": c["process"],
                                   "focus": quote is not None and c["quote"] == quote})
        if quote and not any(h["focus"] for h in highlights):
            span = locate(m.body, quote[:MAX_QUOTE_PARAM])
            if span:
                highlights.append({"start": span[0], "end": span[1], "process": "", "focus": True})
        return {
            "id": m.id, "date": m.date, "date_raw": m.date_raw, "date_status": m.date_status,
            "sender": m.sender, "to": list(m.to), "cc": list(m.cc), "subject": m.subject,
            "encoding": m.encoding, "body": m.body, "highlights": sorted(highlights, key=lambda h: h["start"]),
            "cited_by": cited, "duplicate_of": m.duplicate_of, "copies": self.copies.get(m.id, []),
            "tables": list(m.tables), "raw": self.raw_file(m.id),
        }

    def raw_file(self, message_id: str) -> str:
        """The untouched file. message_id is always a key of self.messages, never user text."""
        raw = (self.corpus_dir / message_id).read_bytes()
        return raw.decode("utf-8", errors="replace").replace("\r\n", "\n")

    def artifact(self, process_id: str) -> dict | None:
        opp = next((o for o in self.report["opportunities"]
                    if o["process_id"] == process_id and o.get("artifact")), None)
        if opp is None:
            return None
        path = self.out_dir / opp["artifact"]["path"]
        return {"process_id": process_id, "name": opp["name"], "artifact_type": opp["artifact"]["artifact_type"],
                "markdown": path.read_text(encoding="utf-8")}

    def run_summary(self) -> dict:
        calls = [e for e in self.run_log if e["stage"] == "model_call"]
        by_model = Counter(f'{e["step"]} / {e["model"]}' for e in calls)
        runs = [e for e in self.run_log if e["stage"] == "run_end"]
        return {"model_calls": len(calls), "failed_calls": sum(1 for e in calls if not e["ok"]),
                "calls_by_step_and_model": dict(sorted(by_model.items())),
                "model_seconds": round(sum(e.get("seconds", 0) for e in calls)),
                "runs": [{"ts": e["ts"], "method": e.get("method"), "seconds": e.get("seconds")} for e in runs]}


def _read_log(path: Path) -> list[dict]:
    if not path.exists():
        return []
    with open(path, encoding="utf-8") as fh:
        return [json.loads(line) for line in fh if line.strip()]
