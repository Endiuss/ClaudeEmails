---
description: Full observation run, method A. Claude Code orchestrates Haiku extractors and Sonnet consolidator, estimators and drafters; Python does every exact step.
---

Run the observation pipeline end to end, unattended. You are the dispatcher. You do not read
emails, write extraction files, or compute any number yourself. Every exact step is a
`python -m pipeline` command, and every model step is a subagent whose prompt the command hands you.
Keep your own context small: never Read batch pages, extraction files or the report.

Make a short running log of what you did (stage, counts, retries) to report at the end.

Run every command with the **Bash** tool, **one command per call**, exactly as written: no `cd`,
no `&&` or `;`, no pipes, no redirection. The permission rules allow `python -m pipeline <stage>`
alone and nothing chained to it.

## 1. Prepare (deterministic)

Run `python -m pipeline ingest`, then `python -m pipeline batch`.

## 2. Extract (Haiku, parallel)

Repeat at most 4 rounds:
1. Run `python -m pipeline pending`. It prints a JSON list. If it is empty, go to step 3.
2. For every entry, dispatch an `extractor` subagent with `model` set to the entry's `model` and
   the entry's `prompt` passed **verbatim** as the task. Send up to 8 Agent calls in one message so
   they run in parallel. Then send the next 8, until all are dispatched.
3. Each subagent replies with one line. Do not read its files. A write hook validates them.

## 3. Consolidate (Sonnet, parallel)

Run `python -m pipeline consolidation`.
- `"state": "done"`: go on.
- `"state": "pending"`: for every entry in `pending`, dispatch a `consolidator` subagent with its
  `model` and `prompt` verbatim, all in one message. Then run the command again. Do this at most 2 times.
- `"state": "failed"`: stop and report the errors it printed.

## 4. Estimate (Sonnet, parallel)

Run `python -m pipeline estimates`.
- `"state": "done"`: go on.
- `"state": "pending"`: for every entry in `pending`, dispatch an `estimator` subagent with its
  `model` and `prompt` verbatim, all in one message. Then run the command again. Do this at most 2 times.
- `"state": "failed"`: stop and report the errors it printed.

## 5. Report (deterministic)

Run `python -m pipeline report`. If it fails, stop and report the error.

## 6. Draft artifacts (Sonnet, parallel)

Run `python -m pipeline drafts`. For every entry with `"state": "pending"`, dispatch a `drafter`
subagent with its `model` and `prompt` verbatim, all in one message. Then run
`python -m pipeline drafts` again, and dispatch any still pending once more.

## 7. Finish

Run `python -m pipeline report` again, so the artifacts are linked in the report.

Reply with at most 8 lines: total $/month and hours/month (copy the report command's output, do
not recompute), the number of opportunities and artifacts, batches that needed retries, and any
stage that failed. Then: "Dashboard: python -m dashboard".
