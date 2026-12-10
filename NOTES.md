# NOTES

## The one rule: models judge, code computes

Python (stdlib only, in `pipeline/`) does everything that has to be exactly right: MIME and quoted-printable parsing, the own-text vs quoted-text split, dedupe, batching, citation matching, occurrence and stall counting, the hours and dollars arithmetic in `Decimal`, the draft gate, the report and the server. Models do four jobs: label messages and pull verbatim quotes (Haiku), merge labels into processes (Sonnet, 3 independent runs; code keeps the most central grouping), estimate minutes and automatable share on fixed scales (Sonnet, 3 independent runs, median taken by code), and draft artifacts (Sonnet). Every model output passes through a code gate before anything downstream uses it. Python decides retry policy, not the model.

## How I drove Claude Code

I built one pipeline with two orchestrators, sharing the same CLI, prompts, agent files and cache:

- **A, `/observe`** (`.claude/commands/observe.md`). Claude Code is only the dispatcher. It runs `python -m pipeline <stage>`, one command per call, and sends each `pending` entry to a subagent with the model and prompt the code chose. It never reads an email or computes a number. This is the run that ships.
- **B, `python run.py`.** The same stages, driven by `claude -p` with `--tools ""` and the agent file's body as the system prompt. I used it to prove the design doesn't depend on the dispatcher behaving well.

Enforcement lives in `.claude/`: permission rules allow only the pipeline commands, and `work/validated/`, `work/batches/`, `corpus/` and `out/report.json` can't be edited. A `PostToolUse` hook (`.claude/hooks/check_output.py`) validates every extraction, consolidation, estimate and draft file the moment a subagent writes it. If the file fails, the hook exits with code 2 and sends the rejections back to that subagent so it can fix them, once.

## Subagents, context budget, parallelism

| Agent | Model | Input | Why this model |
|---|---|---|---|
| extractor ×28 | Haiku (retry 2: Haiku with feedback; retry 3: Sonnet) | one batch | High volume, shallow judgment, and every quote is checked by code anyway |
| consolidator ×3 | Sonnet | label inventory (counts plus sample quotes) | The grouping decides what every figure is about, so three independent answers; code keeps the one that agrees most with the others and scores each process's stability |
| estimator ×3 | Sonnet | per process: facts measured by code (messages per thread, words written, signal mix) plus 6 quotes | The only judgment in the dollar formula, so three independent answers on fixed scales; code takes the median |
| drafter ×5 | Sonnet | a facts file: figures computed by code plus ≤15 numbered sources | Writing quality; it can't invent figures because the gate rejects them |

Context budget: batches are thread-grouped and capped at 35k estimated tokens, so 28 batches hold about 953k tokens. Each batch is split into pages of at most 15k tokens and 1,500 lines so the Read tool never truncates. Nothing a sender wrote is cut: own text over 12k characters is split into parts that each repeat the message header (8 messages, 2 parts each). Quoted or forwarded text is context only, capped at 1.5k, because its original is usually its own message in the corpus. Tables over 20 rows are condensed (one 3,600-row table became 7 rows plus a marker). The consolidator and the estimators never see whole emails, and the dispatcher's context holds only command output.

Parallelism: in A, up to 8 extractor agents ran at once, and the 3 consolidators, the 3 estimators and the 5 drafters each ran together. In B, 6 worker threads. Everything is cached by content hash. On an unchanged corpus a re-run makes no model calls and finishes in 19–31 s.

**Run that ships (method A), about 17 min in all, unattended, 0 permission denials:** extraction took 705 s (28 Haiku agents, `run_a_extract_*`). Consolidation (3 runs), estimates (3 runs) and drafts took 297 s (`run_a_consensus_round2_*`). 3,240 messages became 3,199 after removing 41 duplicates. 1,418 observations were accepted and 4 rejected. That produced 22 processes and **$1,281/month (15.0 h/month) observed**, with 1,416 citations across 1,328 messages. Earlier runs, kept for comparison: `runs/method_a_extract_v1/` and `runs/method_b/`.

## Draft threshold, and why

Every figure is what the 4 mailboxes show, so it's a floor, not the company's cost. The total is $1,281/month, and the top opportunity is $340. A dollar threshold either picks nothing (at $1,000 none qualified) or is arbitrary. So the rule is **the top 5 by observed $/month among processes with ≥30 observed occurrences and a grouping the other consolidation runs reproduce at least 50% of**. Every artifact rests on at least 30 real threads, and on a process that doesn't vanish when the grouping is redone.

## Where Claude Code got it wrong, and how I caught it

1. **Dedupe missed 38 of 41 duplicates.** Grepping raw files showed the same email in several mailboxes with a shifted Date header. I added a near-duplicate pass (same subject and body, under 20 h apart; a 24 h window merged real daily recurrences in a test).
2. **The first method A run died in 21 s.** The workspace was untrusted, so the allow rules were ignored, and the dispatcher chained `&&` commands. Fix: trust the workspace, and "one Bash command per call" in `observe.md`.
3. **The run wasn't reproducible.** Tied actor counts followed set order, so `report.json` changed with `PYTHONHASHSEED` and triggered redrafts. I caught it by hashing every stage's output under several seeds.
4. **Stale drafts passed the gate.** After the facts changed, the old artifact on disk was re-checked and approved, and a deleted one stayed "done". Both are fixed and tested.
5. **A 4-decimal rate leaked into prose** ("about 6.6800 per month"). No gate caught it; I did, by reading the artifacts.
6. **The dispatcher's summary misreported** "Retries: none" while the report counts 2 hook corrections. The report is the source of truth.
7. **Old drafts stayed in `out/artifacts/`** after a new consolidation renamed the processes: 6 files the report no longer linked. Now drafts the report doesn't select are moved to `work/artifacts_retired/`.
8. **Smaller issues:** Git Bash rewrote `"/observe"` into a path (fixed with `MSYS_NO_PATHCONV=1`), and my own quote checker broke on `\r\n`. With that fixed, all 1,400 report quotes and all 75 artifact sources match the raw files.

## Where the system is most likely wrong

- **The process list is the least stable output, even with consensus.** Six independent consolidations agree on 53% of grouped label pairs on average (weighted by observations). Keeping the most central of 3 lifts agreement between two consensus rounds to 62%, from 52% for single runs. That helps but doesn't solve it: totals of $1,024 and $1,281, and top-5 lists sharing 3 processes. Real-time power scheduling is #1 in every run. Processes under 50% stability are marked and not drafted.
- **Minutes are now much steadier.** With one free-form estimate, the #1 process went from $136 to $238 between runs, only because Sonnet said 25 minutes instead of 15. With fixed scales, listed steps and the median of 3, two rounds on the same 22 processes gave the same median minutes for 16, and no change bigger than one scale step. The total still moved 11%.
- **Taken on faith:** the estimate anchors (a lookup is 5 to 10 minutes, a re-entry 10 to 15) are my judgment; nothing in the corpus can check them. The scales make estimates consistent, not correct.
- **Counting:** an occurrence is one email thread, so work done by phone, in systems or in unarchived mail is invisible, which is why every figure is a floor. A stall is a reply gap over 48 h, so weekends and threads that needed no reply inflate the stall counts.
- **The gates check provenance, not relevance.** A quote can be verbatim and still be thin (for example, "Send me your time reports today."). Whether a merged process is a single real process can't be checked by code.
- **Judgment calls in code:** the 20 h dedupe window, the own vs quoted split heuristics, and 3 messages with unusable dates.

## With another week

1. Anchor the grouping: give later runs the previous consensus as a fixed list of processes and let them only assign labels or add a process when they must. Re-runs would then be stable by construction, at the cost of inheriting the first grouping's mistakes. Also raise the estimate runs from 3 to 5.
2. Hand-label about 150 messages to measure extractor precision and recall, and to calibrate the minutes estimates against thread timestamps.
3. Add a reviewer mode to the dashboard: accept or reject each process merge and each estimate, and re-score instantly from the code.
