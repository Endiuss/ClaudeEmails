# Observation agent

Reads an Enron email archive (`corpus/`, 3,240 raw messages), finds recurring processes, ranks
automation opportunities in hours and dollars, cites every claim, drafts artifacts, and serves a dashboard.

## The one rule

**Models judge, code computes.** Anything that must be exactly right is in `pipeline/` (Python,
standard library only): parsing, dedupe, batching, citation validation, counting, the hours and
dollars arithmetic, the report. Models only label evidence and choose quotes (extractor, Haiku),
merge labels into processes (consolidator, Sonnet, 3 independent runs; code keeps the most central grouping), estimate minutes and the automatable share on
fixed scales (estimator, Sonnet, 3 independent runs; code takes the median), and write artifacts
(drafter, Sonnet). Never compute or edit a number, a count or a citation by hand or by model.

## Two ways to run it (same pipeline, same prompts, same cache)

- Method A, Claude Code orchestrates: `/observe` (or unattended: `claude -p "/observe"`).
- Method B, Python orchestrates: `python run.py` (runs `claude -p` jobs in parallel).

Both call `python -m pipeline <stage>` for every exact step. Prompts come from code
(`pipeline/prompts.py`) plus the agent definitions in `.claude/agents/`, so they never drift.
Model choice per attempt is in `pipeline/config.py` (Haiku, Haiku with feedback, then Sonnet).

## Where things live

- `work/`: cache and intermediate state, keyed by content hash. Re-running skips finished work.
  - `messages.jsonl`, `batches/`, `extract/` (model output), `validated/` (code verdicts),
    `consolidation/` (one file per consolidator run), `consolidation.json` (the consensus, written by code), `estimates/` (one file per estimator run), `draft_inputs/`, `logs/run.jsonl` (run log)
- `out/report.json`: the report. `out/artifacts/`: drafted artifacts.
- `.claude/hooks/check_output.py`: a PostToolUse gate that validates every model-written file the
  moment it is written and sends rejections back to the writer.

## Working on the code

- Tests: `python -m unittest discover -s tests -t .`. They never call a model.
- Every threshold is in `pipeline/config.py`. Bump `INGEST_VERSION` / `PROMPT_VERSION` when parsing
  or the batch rendering changes, so cached work is invalidated.
- Message ids are corpus-relative paths (`farmer-d/logistics/1001`), so any citation can be opened as a file.
