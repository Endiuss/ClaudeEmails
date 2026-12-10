# Observation agent

Reads all 3,240 messages in `corpus/`, finds the recurring processes, ranks automation opportunities in hours and dollars per month at $85/hour, cites every claim with a verbatim quote, drafts artifacts for the top opportunities, and serves the result on a local dashboard. Design, mistakes and limits are in [NOTES.md](NOTES.md). The original brief is [further down](#build-assignment-an-observation-agent).

## Requirements

- Python 3.10 or newer (tested on 3.14), standard library only. No `pip install` needed.
- Claude Code, signed in with a subscription. The run makes no API calls and uses no API key.
- The first time, open Claude Code in this folder (`claude`) and accept the workspace trust dialog, then exit. An untrusted workspace ignores `.claude/settings.json`, so the permission rules and the validation hook don't load and an unattended run stops at its first command.

## See the shipped run

The output of one real run (method A) is already in `out/` and `work/`. To browse it:

```powershell
python -m dashboard
```

Then open http://127.0.0.1:8765. Click any row, number or quote to reach the message it came from. Use `--port` to change the port.

- `out/report.json`: the report (processes, opportunities, totals, every citation)
- `out/artifacts/`: the 5 drafted artifacts
- `work/logs/run.jsonl`: the run log (every stage, validation and gate decision)
- `run_a_extract_transcript.jsonl` and `run_a_consensus_round2_transcript.jsonl`: Claude Code transcripts of the shipped run (extraction, then 3 consolidations, 3 estimates and drafts). `run_a_consensus_transcript.jsonl` is the first consensus round and `run_a_estimates_rerun_*` an estimate stability check, kept for the comparisons in NOTES
- `work/artifacts_retired/`: drafts from earlier consolidations that the current report no longer selects
- `runs/method_a_extract_v1/`: an earlier method A run (before long messages were split into parts), with its cached re-run transcripts
- `runs/method_b/`: the same corpus run with method B, kept for comparison

## Run it yourself

The pipeline caches everything by content hash in `work/`. Running against the shipped `work/` finds the work already done and makes no model calls. To redo the whole run from scratch, move `work/` and `out/` aside first:

```powershell
Rename-Item work work_shipped; Rename-Item out out_shipped
```

**Method A: Claude Code orchestrates (the shipped run).** In a Claude Code session in this folder, type `/observe`. To run it unattended:

```powershell
claude -p "/observe"
```

A full run takes about 17 minutes: 28 Haiku extractors (up to 8 at a time), 3 independent Sonnet consolidators (code keeps the most central grouping), 3 independent Sonnet estimators (code takes the median) and 5 Sonnet drafters. From Git Bash, set `MSYS_NO_PATHCONV=1` first, or Bash rewrites `/observe` into a file path.

**Method B: Python orchestrates.** Same pipeline, prompts and cache, with `claude -p` calls run from a thread pool:

```powershell
python run.py
```

Options: `--workers N` (default 6), `--until extract|consolidate|estimate|report|drafts` to stop early, and `--max-batches 1` for a quick smoke test.

**Single stages.** Every exact step is a plain command, and none of these call a model:

```powershell
python -m pipeline ingest
```

The stages, in order: `ingest`, `batch`, `pending`, `validate`, `consolidation`, `estimates`, `report` and `drafts`. `--corpus`, `--work` and `--out` change the folders.

## Tests

The tests never call a model:

```powershell
python -m unittest discover -s tests -t .
```

## Layout

- `pipeline/`: the deterministic code (parsing, dedupe, batching, citation checks, counting, scoring, the report)
- `dashboard/`: the local server and the page
- `run.py`: method B
- `.claude/`: the `/observe` command, the extractor, consolidator, estimator and drafter agents, the settings and the validation hook
- `tests/`: unit tests

---

# Build assignment: an observation agent

You are given a company's email archive. Build a system that reads all of it, works out where that company is losing time, proves every claim it makes, and puts the result on a dashboard. It should also act on what it finds rather than only describing it.

Claude Code is the runtime here. The thing you deliver runs inside it and is driven by it. That is the exercise.

## The corpus

A subset of the Enron email archive, 3,240 messages, at `corpus/` in this repo. It is raw. Some messages have no usable date. Some are duplicated. One is enormous. The formatting is inconsistent because it came off a real mail server in 2002.

It is about thirty times larger than a single context window. Everything about this assignment follows from that.

## What it has to do

One command, and the system:

1. Reads every message in the corpus. Not a sample.

2. Identifies the recurring processes at that company: the work that happens over and over, who touches it, how often, and where it stalls.

3. Ranks the automation opportunities. Each one carries an estimate of hours per month and dollars per month at a blended $85/hour.

4. Cites everything. Every process and every opportunity traces back to specific messages, each carrying a verbatim quote. A claim that cannot name its evidence does not ship. I will pull claims at random and check them against the raw files.

5. Acts. For the opportunities above a threshold you choose, produce a drafted artifact someone could use the next morning: a written SOP, a draft email, a checklist, a template. You decide what is worth producing, and you defend that decision in your notes.

6. Serves a dashboard on localhost. Ranked opportunities, the running dollar total, and drill-through on every claim. If I cannot click a number and land on the message it came from, the dashboard is not finished. It should look like something I would put in front of a client president.

## Constraints

- No paid API keys and no API spend, yours or mine. It runs on your Claude Code subscription. Wanting to buy tokens means the design went wrong somewhere.
- A full run completes unattended in under 30 minutes.
- Re-running against an unchanged corpus does not repeat finished work.
- Anything that has to be exactly right is deterministic code rather than a model call. Parsing, deduplication, the hours and dollars arithmetic, citation validation, the server. I will check whether a model was left holding any of it.
- Tests pass without invoking a model at all.
- Python or TypeScript for the deterministic parts.
- Everything runs locally.

## What to send back

- The repo.
- Your `.claude/` directory exactly as you used it. CLAUDE.md, subagents, skills, hooks, slash commands, settings, whatever you built.
- `NOTES.md`, two pages at most. How you drove Claude Code. What you handed to subagents and why. How you budgeted their context. What you ran in parallel. Where Claude Code got it wrong and how you caught it before it reached the output. What you would build next with another week.
- In those notes, tell me where your system is most likely to be wrong, and what it took on faith because you had no way to check it.
- The output of one real run: the report, the dashboard, the run logs, and the drafted artifacts.

Push all of it to your own repo and send me the link.
