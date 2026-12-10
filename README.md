# Observation agent

Reads all 3,240 messages in `corpus/`, finds the recurring processes, ranks automation opportunities in hours and dollars per month at $85/hour, cites every claim with a verbatim quote, drafts artifacts for the top opportunities, and serves the result on a local dashboard. Design, mistakes and limits are in [NOTES.md](NOTES.md).

## Requirements

- Python 3.10+, standard library only.
- Claude Code, signed in with a subscription. No API key, no API calls.
- Open Claude Code in this folder once (`claude`) and accept the workspace trust dialog. Without it, `.claude/settings.json` and the validation hook don't load and an unattended run stops at its first command.

## See the shipped run

```powershell
python -m dashboard
```

Open http://127.0.0.1:8765. Every number and quote links to the message it came from. Screenshots of the shipped run: [overview](docs/dashboard-overview.png), [a process](docs/dashboard-process.png), [a cited message](docs/dashboard-message.png).

![Overview](docs/dashboard-overview.png)

- `out/report.json`: the report. `out/artifacts/`: the drafted artifacts.
- `work/`: intermediate files and `logs/run.jsonl`, the run log.
- `run_a_transcript.jsonl`: the Claude Code transcript of the run (empty cache, 14 minutes).
- `run_a_rerun_transcript.jsonl`: the same command re-run: 32 s, no model calls, identical output.
- `runs/method_b/`: the same corpus run with method B. `runs/stability_checks/`: the repeated runs behind the stability figures in NOTES.

## Run it yourself

Re-running against the shipped `work/` finds everything cached. To start from scratch, move `work/` and `out/` aside first.

Method A, Claude Code orchestrates (the shipped run):

```powershell
claude -p "/observe"
```

Method B, Python orchestrates the same pipeline:

```powershell
python run.py
```

## Tests

No model calls:

```powershell
python -m unittest discover -s tests -t .
```

## Layout

- `pipeline/`: the deterministic code (parsing, dedupe, batching, citation checks, counting, scoring, the report)
- `dashboard/`: the local server and page
- `run.py`: method B
- `.claude/`: the `/observe` command, the agents, settings and the validation hook
- `tests/`: unit tests
