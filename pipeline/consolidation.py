"""Consolidation gate: builds the consolidator's input and checks what it hands back.

The consolidator (Sonnet) merges raw extraction labels into processes (estimates come later, from
estimates.py). Code checks that every label it names really exists, that no label is claimed twice,
and that it accounted for (mapped or explicitly ignored) nearly every accepted observation.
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


def consolidation_status(work_dir: Path) -> dict:
    """Refresh inputs, check any new consolidation.json, and say what (if anything) to dispatch.

    state: done | pending | failed. Attempts reset whenever the inventory changes.
    """
    inventory, inventory_sha, pages = _write_inputs(work_dir)
    state_path = work_dir / STATE_FILE
    state = read_json(state_path) if state_path.exists() else {}
    if state.get("inventory_sha") != inventory_sha:
        state = {"inventory_sha": inventory_sha, "attempts": 0, "errors": [], "ok": False, "checked_sha": None}
    output = work_dir / OUTPUT_FILE
    if output.exists():
        raw = output.read_text(encoding="utf-8")
        sha = sha256_text(raw)
        if sha != state["checked_sha"]:
            try:
                errors, stats = check_consolidation(read_json(output), inventory)
            except ValueError:
                errors, stats = ["consolidation.json is not valid JSON"], {}
            state = {**state, "attempts": state["attempts"] + 1, "errors": errors, "ok": not errors,
                     "checked_sha": sha, "stats": stats}
            write_json(state_path, state)
            log_event(work_dir, "consolidation_check", attempt=state["attempts"], ok=not errors,
                      errors=errors[:5], **stats)
    write_json(state_path, state)
    if state["ok"]:
        return {"state": "done", "attempts": state["attempts"], "stats": state.get("stats", {})}
    if state["attempts"] >= config.MAX_CONSOLIDATION_ATTEMPTS:
        return {"state": "failed", "attempts": state["attempts"], "errors": state["errors"]}
    attempt = state["attempts"] + 1
    return {"state": "pending", "attempt": attempt, "model": config.CONSOLIDATION_MODEL, "pages": pages,
            "errors": state["errors"],
            "prompt": consolidation_prompt(pages, attempt, state["errors"], mode="file",
                                           work_dir=work_dir.resolve())}


def inventory_text(work_dir: Path, pages: list[str]) -> str:
    return "".join((work_dir / p).read_text(encoding="utf-8") for p in pages)
