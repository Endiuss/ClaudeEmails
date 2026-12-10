"""Consolidation gate: builds the consolidators' input, checks each answer, and combines them.

Several consolidators (Sonnet) merge raw extraction labels into processes independently. Code
checks each answer (every label it names exists, no label is claimed twice, nearly every accepted
observation is mapped or explicitly ignored). Groupings cannot be averaged, so code keeps the most
central answer: the run whose grouping agrees most with the others. Each of its processes gets a
support score: how much of it the other runs also grouped together. The result is written to
work/consolidation.json by code; the models write only work/consolidation/run-<k>.json.
"""
from pathlib import Path

from . import config
from .aggregate import label_inventory
from .jsonio import log_event, read_json, sha256_text, write_json
from .prompts import consolidation_prompt
from .schemas import consolidation_errors
from .validate import label_key, load_validated

STATE_FILE = "consolidation_state.json"
OUTPUT_FILE = "consolidation.json"
RUNS_DIR = "consolidation"
MIN_RUNS_FOR_CONSENSUS = 2
PAGES_DIR = "consolidation_input"
MAX_LISTED = 30


def inventory_lines(inventory: list[dict]) -> list[str]:
    total = sum(r["observations"] for r in inventory)
    lines = [f"# Label inventory: {len(inventory)} distinct labels, {total} accepted observations.",
             "# Columns: label | observations | distinct messages | signals | one sample"]
    for row in inventory:
        signals = ",".join(f"{k}:{v}" for k, v in sorted(row["signals"].items()))
        sample = row["samples"][0] if row["samples"] else {"message_id": "", "quote": ""}
        quote = sample["quote"][:config.CONSOLIDATION_SAMPLE_CHARS]
        lines.append(f'{row["label_key"]} | {row["observations"]} | {row["messages"]} | {signals} | '
                     f'{sample["message_id"]}: "{quote}"')
    return lines


def _paginate(lines: list[str]) -> list[str]:
    pages, current, chars = [], [], 0
    budget = config.PAGE_MAX_TOKENS * config.CHARS_PER_TOKEN
    for line in lines:
        if current and (len(current) >= config.PAGE_MAX_LINES or chars + len(line) > budget):
            pages.append("\n".join(current) + "\n")
            current, chars = [], 0
        current.append(line)
        chars += len(line) + 1
    if current:
        pages.append("\n".join(current) + "\n")
    return pages


def check_consolidation(consolidation, inventory: list[dict]) -> tuple[list[str], dict]:
    errors = list(consolidation_errors(consolidation))
    if errors:
        return errors, {}
    counts = {r["label_key"]: r["observations"] for r in inventory}
    ignored = consolidation.get("ignored_labels", [])
    if not (isinstance(ignored, list) and all(isinstance(x, str) for x in ignored)):
        return ["ignored_labels must be a list of strings"], {}
    owner: dict[str, str] = {}
    for proc in consolidation["processes"]:
        for label in proc["labels"]:
            key = label_key(label)
            if key in owner and owner[key] != proc["process_id"]:
                errors.append(f'label "{key}" is in both {owner[key]} and {proc["process_id"]}')
            owner[key] = proc["process_id"]
    for label in ignored:
        key = label_key(label)
        if key in owner and owner[key] != "(ignored)":
            errors.append(f'label "{key}" is both ignored and in {owner[key]}')
        owner[key] = "(ignored)"
    unknown = sorted(k for k in owner if k not in counts)
    errors += [f'label "{k}" does not exist in the inventory (copy labels exactly)' for k in unknown[:MAX_LISTED]]
    total = sum(counts.values())
    covered = sum(n for k, n in counts.items() if k in owner)
    coverage = covered / total if total else 1.0
    if coverage < config.MIN_LABEL_COVERAGE:
        missing = sorted((k for k in counts if k not in owner), key=lambda k: -counts[k])
        errors.append(f"only {coverage:.0%} of observations are mapped or ignored "
                      f"(need {config.MIN_LABEL_COVERAGE:.0%}). Unaccounted labels, largest first: "
                      + "; ".join(f'"{k}" ({counts[k]})' for k in missing[:MAX_LISTED]))
    return errors, {"coverage": round(coverage, 4), "processes": len(consolidation["processes"]),
                    "ignored_labels": len(ignored)}


def _write_inputs(work_dir: Path) -> tuple[list[dict], str, list[str]]:
    inventory = label_inventory(load_validated(work_dir))
    write_json(work_dir / "label_inventory.json", inventory)
    pages = _paginate(inventory_lines(inventory))
    rels = []
    for i, page in enumerate(pages, start=1):
        rel = f"{PAGES_DIR}/page-{i}.txt"
        (work_dir / rel).parent.mkdir(parents=True, exist_ok=True)
        (work_dir / rel).write_text(page, encoding="utf-8", newline="\n")
        rels.append(rel)
    return inventory, sha256_text("".join(pages)), rels


def _groups(doc: dict) -> list[list[str]]:
    return [[label_key(x) for x in proc["labels"]] for proc in doc["processes"]]


def _together_weight(group_weights: list[float]) -> float:
    """Total weight of label pairs inside one group (pair weight = product of observation counts)."""
    total = sum(group_weights)
    return (total * total - sum(w * w for w in group_weights)) / 2


def grouping_similarity(a: dict, b: dict, weights: dict[str, int]) -> float:
    """Weighted share of label pairs grouped together in both answers, of those together in either."""
    w = lambda key: weights.get(key, 0)  # noqa: E731
    in_a = sum(_together_weight([w(k) for k in g]) for g in _groups(a))
    in_b = sum(_together_weight([w(k) for k in g]) for g in _groups(b))
    owner_b = {k: i for i, g in enumerate(_groups(b)) for k in g}
    both = 0.0
    for group in _groups(a):
        by_b: dict[int, list[float]] = {}
        for k in group:
            if k in owner_b:
                by_b.setdefault(owner_b[k], []).append(w(k))
        both += sum(_together_weight(ws) for ws in by_b.values())
    union = in_a + in_b - both
    return 1.0 if union == 0 else both / union


def process_support(labels: list[str], others: list[dict], weights: dict[str, int]) -> float:
    """Mean, over the other answers, of the best weighted overlap between this process and any of theirs."""
    mine = {label_key(x) for x in labels}
    scores = []
    for other in others:
        best = 0.0
        for group in _groups(other):
            theirs = set(group)
            union = sum(weights.get(k, 0) for k in mine | theirs)
            if union:
                best = max(best, sum(weights.get(k, 0) for k in mine & theirs) / union)
        scores.append(best)
    return round(sum(scores) / len(scores), 2) if scores else 1.0


def consensus(runs: dict[int, dict], weights: dict[str, int]) -> dict:
    """Keep the most central run (ties: the lowest run number) and score its processes."""
    numbers = sorted(runs)
    agreement = {f"{i}-{j}": round(grouping_similarity(runs[i], runs[j], weights), 4)
                 for i in numbers for j in numbers if i < j}
    def centrality(i: int) -> float:
        return sum(v for pair, v in agreement.items() if str(i) in pair.split("-"))
    chosen = min(numbers, key=lambda i: (-round(centrality(i), 6), i))
    others = [runs[i] for i in numbers if i != chosen]
    processes = [{**proc, "support": process_support(proc["labels"], others, weights)}
                 for proc in runs[chosen]["processes"]]
    return {"processes": processes, "ignored_labels": runs[chosen].get("ignored_labels", []),
            "consensus": {"runs_used": numbers, "chosen_run": chosen, "agreement": agreement,
                          "chosen_mean_agreement": round(centrality(chosen) / max(len(numbers) - 1, 1), 4)}}


def _run_path(work_dir: Path, run: int) -> Path:
    return work_dir / RUNS_DIR / f"run-{run}.json"


def _fresh_entry(work_dir: Path, run: int, had_inventory: bool) -> dict:
    """State for a new inventory. An answer written for an earlier inventory is stale until rewritten."""
    path = _run_path(work_dir, run)
    stale = sha256_text(path.read_text(encoding="utf-8")) if had_inventory and path.exists() else None
    return {"attempts": 0, "ok": False, "errors": [], "checked_sha": None, "stale_sha": stale, "stats": {}}


def _check_run(work_dir: Path, run: int, entry: dict, inventory: list[dict]) -> dict:
    path = _run_path(work_dir, run)
    if not path.exists():
        return {**entry, "ok": False, "checked_sha": None}
    sha = sha256_text(path.read_text(encoding="utf-8"))
    if sha in (entry.get("checked_sha"), entry.get("stale_sha")):
        return entry
    try:
        errors, stats = check_consolidation(read_json(path), inventory)
    except ValueError:
        errors, stats = ["the file is not valid JSON"], {}
    log_event(work_dir, "consolidation_check", run=run, attempt=entry["attempts"] + 1, ok=not errors,
              errors=errors[:5], **stats)
    return {**entry, "attempts": entry["attempts"] + 1, "checked_sha": sha, "ok": not errors, "errors": errors,
            "stats": stats}


def consolidation_status(work_dir: Path) -> dict:
    """Refresh inputs, check any new answers, and either combine them or say which runs to dispatch.

    state: done | pending | failed. Runs reset whenever the inventory changes. A run that fails
    all its attempts is dropped, as long as at least MIN_RUNS_FOR_CONSENSUS runs pass.
    """
    inventory, inventory_sha, pages = _write_inputs(work_dir)
    state_path = work_dir / STATE_FILE
    state = read_json(state_path) if state_path.exists() else {}
    if state.get("inventory_sha") != inventory_sha or "runs" not in state:
        had = state.get("inventory_sha") is not None and "runs" in state
        state = {"inventory_sha": inventory_sha,
                 "runs": {str(k): _fresh_entry(work_dir, k, had) for k in range(1, config.CONSOLIDATION_RUNS + 1)}}
    runs = {key: _check_run(work_dir, int(key), entry, inventory) for key, entry in state["runs"].items()}
    state = {**state, "runs": runs}
    write_json(state_path, state)
    passed = sorted(int(k) for k, e in runs.items() if e["ok"])
    waiting = sorted(int(k) for k, e in runs.items()
                     if not e["ok"] and e["attempts"] < config.MAX_CONSOLIDATION_ATTEMPTS)
    if not waiting:
        if len(passed) < MIN_RUNS_FOR_CONSENSUS:
            return {"state": "failed", "errors": {k: e["errors"] for k, e in runs.items() if not e["ok"]}}
        weights = {r["label_key"]: r["observations"] for r in inventory}
        combined = consensus({k: read_json(_run_path(work_dir, k)) for k in passed}, weights)
        output = work_dir / OUTPUT_FILE
        if not output.exists() or read_json(output) != combined:
            write_json(output, combined)
            log_event(work_dir, "consolidation_consensus", **combined["consensus"],
                      processes=len(combined["processes"]))
        return {"state": "done", "chosen_run": combined["consensus"]["chosen_run"],
                "runs_used": passed, "agreement": combined["consensus"]["agreement"],
                "processes": len(combined["processes"])}
    pending = []
    for run in waiting:
        entry = runs[str(run)]
        attempt = entry["attempts"] + 1
        output_path = _run_path(work_dir, run).resolve()
        output_path.parent.mkdir(parents=True, exist_ok=True)
        pending.append({"run": run, "attempt": attempt, "model": config.CONSOLIDATION_MODEL, "pages": pages,
                        "output_path": str(output_path), "errors": entry["errors"],
                        "prompt": consolidation_prompt(pages, attempt, entry["errors"], mode="file",
                                                       work_dir=work_dir.resolve(), run=run,
                                                       output_path=output_path)})
    return {"state": "pending", "pending": pending}


def inventory_text(work_dir: Path, pages: list[str]) -> str:
    return "".join((work_dir / p).read_text(encoding="utf-8") for p in pages)
