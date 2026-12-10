"""Turn validated observations + the consolidated process list into measured processes.

The consolidator decides which raw labels belong to which process; the estimators judge minutes
and the automatable share (see estimates.py). Everything counted here (occurrences, rates, actors, stall gaps) is code.

Occurrence = one distinct thread in which the process was observed (five emails about the same
nomination change are one occurrence, not five).
Monthly rate = dated occurrences / months spanned from the first to the last dated occurrence.
"""
import math
from collections import Counter
from datetime import datetime
from decimal import Decimal

from . import config
from .ingest import Message
from .textutil import is_reply_subject
from .validate import label_key

MAX_SAMPLE_QUOTES = 3
TOP_ACTORS = 8


def label_inventory(validated: list[dict]) -> list[dict]:
    """Distinct raw labels with counts and sample quotes: the consolidator's input."""
    rows: dict[str, dict] = {}
    for record in validated:
        for obs in record["accepted"]:
            row = rows.setdefault(obs["label_key"], {
                "label_key": obs["label_key"], "variants": [], "observations": 0,
                "messages": set(), "signals": Counter(), "samples": []})
            row["observations"] += 1
            row["messages"].add(obs["message_id"])
            row["signals"][obs["signal"]] += 1
            if obs["label"] not in row["variants"]:
                row["variants"].append(obs["label"])
            if len(row["samples"]) < MAX_SAMPLE_QUOTES:
                row["samples"].append({"message_id": obs["message_id"], "quote": obs["quote"]})
    out = [{**r, "messages": len(r["messages"]), "signals": dict(r["signals"]),
            "variants": r["variants"][:5]} for r in rows.values()]
    return sorted(out, key=lambda r: (-r["observations"], r["label_key"]))


def _month_index(month: str) -> int:
    year, mon = month.split("-")
    return int(year) * 12 + int(mon) - 1


def _percentile(values: list[float], p: float) -> float:
    ordered = sorted(values)
    return ordered[max(0, math.ceil(p * len(ordered)) - 1)]


def _thread_index(messages: dict[str, Message]) -> dict[str, list[Message]]:
    index: dict[str, list[Message]] = {}
    for m in messages.values():
        if m.duplicate_of is None:
            index.setdefault(m.thread_key, []).append(m)
    return index


def _frequency(evidence: list[dict], messages: dict[str, Message]) -> dict:
    first_month_by_thread: dict[str, str | None] = {}
    for item in evidence:
        m = messages[item["message_id"]]
        current = first_month_by_thread.get(m.thread_key)
        if m.thread_key not in first_month_by_thread or (m.month and (current is None or m.month < current)):
            first_month_by_thread[m.thread_key] = m.month
    dated = sorted(month for month in first_month_by_thread.values() if month)
    span = _month_index(dated[-1]) - _month_index(dated[0]) + 1 if dated else 0
    rate = (Decimal(len(dated)) / Decimal(span)) if span else Decimal(0)
    return {
        "occurrences": len(first_month_by_thread),
        "dated_occurrences": len(dated),
        "undated_occurrences": len(first_month_by_thread) - len(dated),
        "first_month": dated[0] if dated else None,
        "last_month": dated[-1] if dated else None,
        "span_months": span,
        "monthly_rate": str(rate.quantize(Decimal("0.0001"))),
        "messages": len({item["message_id"] for item in evidence}),
        "threads": sorted(first_month_by_thread),
    }


def _reply_gaps(thread: list[Message]) -> list[tuple[Message, Message, float]]:
    """(message, the reply that followed it, hours between). A pair counts only if the later message
    is a reply from another sender, within MAX_REPLY_GAP_HOURS."""
    dated = sorted((m for m in thread if m.date), key=lambda m: (datetime.fromisoformat(m.date), m.id))
    pairs = []
    for before, after in zip(dated, dated[1:]):
        gap = (datetime.fromisoformat(after.date) - datetime.fromisoformat(before.date)).total_seconds() / 3600
        if (is_reply_subject(after.subject) and after.sender != before.sender
                and gap <= config.MAX_REPLY_GAP_HOURS):
            pairs.append((before, after, gap))
    return pairs


def _stalls(thread_keys: list[str], threads: dict[str, list[Message]]) -> dict:
    """Reply gaps inside these threads (see _reply_gaps). Every gap over STALL_GAP_HOURS is listed
    with the message that waited and the reply that ended the wait, so each counted wait can be opened."""
    gaps: list[float] = []
    long_waits: list[dict] = []
    for key in thread_keys:
        for before, after, gap in _reply_gaps(threads.get(key, [])):
            gaps.append(gap)
            if gap > config.STALL_GAP_HOURS:
                long_waits.append({"gap_hours": round(gap, 1), "subject": before.subject or "(none)",
                                   "waited_after": before.id, "answered_by": after.id})
    if not gaps:
        return {"gaps_measured": 0, "median_gap_hours": None, "p90_gap_hours": None, "long_gaps": 0,
                "long_waits": []}
    return {
        "gaps_measured": len(gaps),
        "median_gap_hours": round(_percentile(gaps, 0.5), 1),
        "p90_gap_hours": round(_percentile(gaps, 0.9), 1),
        "long_gaps": len(long_waits),
        "long_waits": sorted(long_waits, key=lambda w: (-w["gap_hours"], w["waited_after"])),
    }


def _actors(evidence: list[dict], messages: dict[str, Message]) -> dict:
    senders, recipients = Counter(), Counter()
    for mid in sorted({item["message_id"] for item in evidence}):
        m = messages[mid]
        if m.sender:
            senders[m.sender] += 1
        recipients.update(m.to + m.cc)
    return {"senders": _top(senders), "recipients": _top(recipients)}


def _top(counts: Counter) -> list[tuple[str, int]]:
    """Most frequent first; ties broken by address so the output never depends on hash order."""
    return sorted(counts.items(), key=lambda kv: (-kv[1], kv[0]))[:TOP_ACTORS]


def _label_map(processes: list[dict]) -> tuple[dict[str, str], list[str]]:
    mapping, conflicts = {}, []
    for proc in processes:
        for label in proc["labels"]:
            key = label_key(label)
            if key in mapping and mapping[key] != proc["process_id"]:
                conflicts.append(key)
            mapping.setdefault(key, proc["process_id"])
    return mapping, sorted(set(conflicts))


def build_processes(consolidation: dict, validated: list[dict],
                    messages: dict[str, Message]) -> tuple[list[dict], dict]:
    mapping, conflicts = _label_map(consolidation["processes"])
    evidence: dict[str, list[dict]] = {p["process_id"]: [] for p in consolidation["processes"]}
    unmapped: Counter = Counter()
    seen = set()
    for record in validated:
        for obs in record["accepted"]:
            pid = mapping.get(obs["label_key"])
            if pid is None:
                unmapped[obs["label_key"]] += 1
                continue
            key = (pid, obs["message_id"], obs["quote"])
            if key not in seen:
                seen.add(key)
                evidence[pid].append(obs)

    threads = _thread_index(messages)
    processes, dropped = [], []
    for proc in consolidation["processes"]:
        items = sorted(evidence[proc["process_id"]], key=lambda o: (o["message_id"], o["quote"]))
        if not items:
            dropped.append(proc["process_id"])
            continue
        freq = _frequency(items, messages)
        processes.append({
            **{k: proc[k] for k in ("process_id", "name", "description", "labels",
                                    "automation_idea", "artifact_type")},
            "support": proc.get("support", 1.0),
            "metrics": {k: v for k, v in freq.items() if k != "threads"},
            "stalls": _stalls(freq["threads"], threads),
            "signals": dict(Counter(o["signal"] for o in items)),
            "actors": _actors(items, messages),
            "evidence": items,
        })
    diagnostics = {
        "unmapped_labels": unmapped.most_common(),
        "unmapped_observations": sum(unmapped.values()),
        "conflicting_labels": conflicts,
        "dropped_processes_without_evidence": dropped,
    }
    return processes, diagnostics
