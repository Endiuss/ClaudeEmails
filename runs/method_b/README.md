# Method B run

`python run.py` in a separate copy of this repo, from an empty cache: 285 s, 40 model calls
(28 Haiku extractions, 4 Sonnet consolidations including one correction, 3 Sonnet estimates,
5 Sonnet drafts), none failed. Console output: `run_b_console.txt`.

`work/messages.jsonl` and `work/batches/` are left out: they were byte-identical to the shipped
method A run's (`../../work/`), because those stages are deterministic code.
