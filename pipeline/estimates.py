"""Estimates gate: minutes per occurrence and automatable share, made as stable as judgment allows.

These two numbers are the only model judgment inside the dollar formula, so they are constrained
three ways:
  1. Fixed scales: an estimator may only answer with values from config.MINUTES_SCALE and
     config.SHARE_SCALE, and must list the hands-on steps it is counting.
  2. Facts from code: the input shows what code measured for each process (messages per thread,
     words written per message, the signal mix) next to sample quotes, so every estimator anchors
     on the same evidence.
  3. Independent runs, median by code: config.ESTIMATE_RUNS estimators answer separately; code takes
     the median of each value (an odd count keeps it on the scale) and keeps the range, which the
     report and the dashboard show.
"""
from pathlib import Path
from statistics import median

from . import config
from .aggregate import build_processes
from .drafts import select_evidence
from .ingest import Message
from .jsonio import log_event, read_json, sha256_text, write_json
from .prompts import estimate_prompt
from .schemas import consolidation_errors, estimates_errors
from .validate import load_validated

STATE_FILE = "estimates_state.json"
INPUT_FILE = "estimates_input.md"
OUTPUT_DIR = "estimates"


class EstimatesNotReady(RuntimeError):
    pass


def _words(text: str) -> int:
    return len(text.split())


def effort_facts(proc: dict, messages: dict[str, Message]) -> dict:
    """What code can measure about the effort behind one process."""
    metrics = proc["metrics"]
    ids = sorted({e["message_id"] for e in proc["evidence"]})
    words = [_words(messages[i].own_text) for i in ids]
    total_signals = sum(proc["signals"].values()) or 1
    return {
        "occurrences": metrics["occurrences"],
        "monthly_rate": metrics["monthly_rate"],
        "messages_per_thread": round(metrics["messages"] / metrics["occurrences"], 1) if metrics["occurrences"] else 0,
        "median_words_written": int(median(words)) if words else 0,
        "signal_mix": {k: round(100 * v / total_signals) for k, v in sorted(proc["signals"].items())},
    }


def _scale_text() -> list[str]:
    return [f"- minutes: one of {', '.join(str(v) for v in config.MINUTES_SCALE)}",
            f"- automation_share: one of {', '.join(str(v) for v in config.SHARE_SCALE)}"]


def estimates_input(processes: list[dict], messages: dict[str, Message]) -> str:
    lines = [f"# Estimate input: {len(processes)} processes",
             "", "Allowed values (any other value is rejected):", *_scale_text(), ""]
    for proc in sorted(processes, key=lambda p: p["process_id"]):
        facts = effort_facts(proc, messages)
        mix = ", ".join(f"{k} {v}%" for k, v in facts["signal_mix"].items())
        lines += [
            f"## {proc['process_id']}: {proc['name']}",
            f"Description: {proc['description']}",
            f"Automation idea: {proc['automation_idea']}",
            f"Measured by code: {facts['occurrences']} threads, {facts['monthly_rate']} per month, "
            f"{facts['messages_per_thread']} messages per thread, median {facts['median_words_written']} "
            f"words written per message. Signals: {mix}.",
            "Sample quotes:",
        ]
        for item in select_evidence(proc["evidence"])[:config.ESTIMATE_SAMPLE_QUOTES]:
            lines.append(f'- ({item["signal"]}) "{item["quote"]}"')
        lines.append("")
    return "\n".join(lines)


def current_processes(work_dir: Path, messages: dict[str, Message]) -> list[dict]:
    consolidation = read_json(work_dir / "consolidation.json")
    errors = consolidation_errors(consolidation)
    if errors:
        raise EstimatesNotReady("consolidation.json invalid: " + "; ".join(errors[:5]))
    processes, _ = build_processes(consolidation, load_validated(work_dir), messages)
    return processes


def _run_path(work_dir: Path, run: int) -> Path:
    return work_dir / OUTPUT_DIR / f"run-{run}.json"


def _check_run(work_dir: Path, run: int, entry: dict, process_ids: list[str]) -> dict:
    path = _run_path(work_dir, run)
    if not path.exists():
        return {**entry, "ok": False, "checked_sha": None}
    raw = path.read_text(encoding="utf-8")
    sha = sha256_text(raw)
    if sha in (entry.get("checked_sha"), entry.get("stale_sha")):
        return entry
    try:
        errors = estimates_errors(read_json(path), process_ids)
    except ValueError:
        errors = ["the file is not valid JSON"]
    log_event(work_dir, "estimate_check", run=run, attempt=entry["attempts"] + 1, ok=not errors, errors=errors[:5])
    return {**entry, "attempts": entry["attempts"] + 1, "checked_sha": sha, "ok": not errors, "errors": errors}


def _fresh_entry(work_dir: Path, run: int, had_input: bool) -> dict:
    """State for a new input. An answer written for an earlier input is stale until rewritten."""
    path = _run_path(work_dir, run)
    stale = sha256_text(path.read_text(encoding="utf-8")) if had_input and path.exists() else None
    return {"attempts": 0, "ok": False, "errors": [], "checked_sha": None, "stale_sha": stale}


def estimates_status(work_dir: Path, messages: dict[str, Message]) -> dict:
    """Write the input, check any new answers, and say which estimator runs to dispatch.

    state: done | pending | failed. Runs reset whenever the input (the processes) changes.
    """
    processes = current_processes(work_dir, messages)
    process_ids = sorted(p["process_id"] for p in processes)
    text = estimates_input(processes, messages)
    input_path = work_dir / INPUT_FILE
    input_path.write_text(text, encoding="utf-8", newline="\n")
    input_sha = sha256_text(text)
    state_path = work_dir / STATE_FILE
    state = read_json(state_path) if state_path.exists() else {}
    had_input = bool(state)
    if state.get("input_sha") != input_sha:
        state = {"input_sha": input_sha,
                 "runs": {str(k): _fresh_entry(work_dir, k, had_input) for k in range(1, config.ESTIMATE_RUNS + 1)}}
    runs = {key: _check_run(work_dir, int(key), entry, process_ids) for key, entry in state["runs"].items()}
    state = {**state, "runs": runs}
    write_json(state_path, state)
    if all(e["ok"] for e in runs.values()):
        return {"state": "done", "runs": len(runs)}
    failed = {k: e["errors"] for k, e in runs.items() if not e["ok"] and e["attempts"] >= config.MAX_ESTIMATE_ATTEMPTS}
    if failed:
        return {"state": "failed", "errors": failed}
    pending = []
    for key, entry in sorted(runs.items()):
        if entry["ok"]:
            continue
        run, attempt = int(key), entry["attempts"] + 1
        output_path = _run_path(work_dir, run).resolve()
        output_path.parent.mkdir(parents=True, exist_ok=True)
        pending.append({"run": run, "attempt": attempt, "model": config.ESTIMATE_MODEL,
                        "input_path": str(input_path.resolve()), "output_path": str(output_path),
                        "errors": entry["errors"],
                        "prompt": estimate_prompt(run, attempt, entry["errors"], mode="file",
                                                  input_path=input_path.resolve(), output_path=output_path)})
    return {"state": "pending", "pending": pending}


def _middle(values: list):
    ordered = sorted(values)
    return ordered[len(ordered) // 2]


def combine(answers: list[dict]) -> dict[str, dict]:
    """answers: one {process_id: item} per run, in run order. Median of each value, plus the range.

    The rationale and steps shown are those of the first run whose answer equals both medians
    (else the first whose minutes do), so the explanation matches the numbers used.
    """
    combined = {}
    for pid in sorted(answers[0]):
        items = [a[pid] for a in answers]
        minutes = [int(i["minutes"]) for i in items]
        shares = [round(float(i["automation_share"]), 2) for i in items]
        mid_m, mid_s = _middle(minutes), _middle(shares)
        chosen = next((i for i in items if int(i["minutes"]) == mid_m and round(float(i["automation_share"]), 2) == mid_s),
                      next(i for i in items if int(i["minutes"]) == mid_m))
        combined[pid] = {
            "minutes_per_occurrence": mid_m,
            "automation_share": mid_s,
            "estimate_rationale": chosen["rationale"],
            "estimate": {"runs": len(items), "minutes_values": minutes, "share_values": shares,
                         "minutes_range": [min(minutes), max(minutes)], "share_range": [min(shares), max(shares)],
                         "steps": chosen["steps"]},
        }
    return combined


def combined_estimates(work_dir: Path, processes: list[dict], messages: dict[str, Message]) -> dict[str, dict]:
    """The median estimates for exactly these processes; raises if they are missing or stale."""
    state_path = work_dir / STATE_FILE
    state = read_json(state_path) if state_path.exists() else {}
    if state.get("input_sha") != sha256_text(estimates_input(processes, messages)):
        raise EstimatesNotReady("estimates were not made for the current processes; run `python -m pipeline estimates`")
    if not all(e["ok"] for e in state["runs"].values()):
        raise EstimatesNotReady("not every estimate run has passed its checks")
    answers = []
    for key in sorted(state["runs"], key=int):
        doc = read_json(_run_path(work_dir, int(key)))
        answers.append({item["process_id"]: item for item in doc["estimates"]})
    return combine(answers)
