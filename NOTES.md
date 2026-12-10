# NOTES

## The one rule: models judge, code computes

Python (stdlib only, `pipeline/`) does everything that must be exactly right: parsing, dedupe, batching, citation matching, counting, the hours and dollars arithmetic in `Decimal`, every gate, the report and the server. Models only label messages with verbatim quotes (Haiku), group labels into processes, estimate minutes and automatable share, and draft artifacts (Sonnet). Every model output passes a code gate before anything uses it, and code decides retries.

## How I drove Claude Code

I built it in one Claude Code session: design discussed first, the big choices made by the human (both orchestrators, Haiku for volume and Sonnet for judgment, the draft rule), each change test-first, and each run checked by my own scripts, not by the run itself (every quote against the raw files, output hashes for determinism, a crawl of every dashboard link). The result is one pipeline with two orchestrators sharing the same CLI, prompts, agent files and cache:

- **A, `/observe`** (`.claude/commands/observe.md`): Claude Code only dispatches. It runs `python -m pipeline <stage>` and hands each pending entry to a subagent with the model and prompt the code chose. It never reads an email or computes a number. This is the run that ships.
- **B, `python run.py`**: the same stages through `claude -p` calls from a thread pool, proving the design doesn't depend on the dispatcher behaving well.

Enforcement lives in `.claude/`: permission rules allow only the pipeline commands and block edits to the corpus, the code verdicts and the report. A `PostToolUse` hook validates every file a subagent writes and, on failure, exits 2 so the rejections go straight back to that subagent, once.

## Subagents, context budget, parallelism

| Agent | Model | Input | Why this model |
|---|---|---|---|
| extractor ×28 | Haiku (retry: Haiku with feedback, then Sonnet) | one batch | High volume, shallow judgment; code checks every quote |
| consolidator ×3 | Sonnet | label inventory: counts and sample quotes | Grouping decides what each figure is about; code keeps the most central answer and scores stability |
| estimator ×3 | Sonnet | per process: code-measured effort facts and 6 quotes | The only judgment in the dollar formula; fixed scales, code takes the median |
| drafter ×5 | Sonnet | facts file: code-computed figures and ≤15 numbered sources | Writing quality; the gate rejects invented figures |

Context budget: 28 thread-grouped batches of at most 35k tokens (953k in all), read in pages of at most 15k tokens so the Read tool never truncates. Nothing a sender wrote is cut: long own text is split into parts that repeat the header. Quoted text is context only (1.5k), since its original is usually in the corpus, and the one 3,600-row table is condensed to 7 rows plus a marker. Consolidators and estimators never see whole emails; the dispatcher sees only command output.

Parallelism: in A, up to 8 extractors at once, and the 3 consolidators, 3 estimators and 5 drafters each together. In B, 6 worker threads. Everything is cached by content hash.

**Run that ships (method A): one command, `claude -p "/observe"`, from an empty cache, 837 s unattended**, 39 subagents each on its intended model, 0 permission denials (`run_a_transcript.jsonl`). 3,240 messages became 3,199 after removing 41 duplicates. 1,463 observations were accepted and 6 rejected. That produced 17 processes and **$837/month (9.8 h/month) observed**, with 1,461 citations across 1,395 messages. Running it again took 32 s, dispatched no subagents and left the report and artifacts byte-identical (`run_a_rerun_*`). Method B on the same corpus, also from an empty cache, took 285 s and produced byte-identical ingest and batches, but its one-shot Haiku replies kept fewer observations (841 vs 1,463) and found $582/month (`runs/method_b/`).

## Draft threshold, and why

Every figure is what the 4 mailboxes show, so it's a floor, not the company's cost. The total is $837/month, and the top opportunity is $85. A dollar threshold either picks nothing (at $1,000 none qualified) or is arbitrary. So the rule is **the top 5 by observed $/month among processes with ≥30 observed occurrences and a grouping the other consolidation runs reproduce at least 50% of**. Every artifact rests on at least 30 real threads, and on a process that doesn't vanish when the grouping is redone.

## Where Claude Code got it wrong, and how I caught it

1. **Dedupe missed 38 of 41 duplicates.** Grepping raw files showed the same email in several mailboxes with a shifted Date header. I added a near-duplicate pass (same subject and body, under 20 h apart; a 24 h window merged real daily recurrences in a test).
2. **The first method A run died in 21 s.** The workspace was untrusted, so the allow rules were ignored, and the dispatcher chained `&&` commands. Fix: trust the workspace, and "one Bash command per call" in `observe.md`.
3. **The run wasn't reproducible.** Tied actor counts followed set order, so `report.json` changed with `PYTHONHASHSEED` and triggered redrafts. I caught it by hashing every stage's output under several seeds.
4. **Drafts went stale three ways:** an old artifact was re-approved after its facts changed, a deleted one stayed "done", and drafts for renamed processes stayed in `out/`. All fixed and tested. A 4-decimal rate ("6.6800 per month") also leaked into prose; no gate caught it, I did, by reading the artifacts.
5. **The wait figures counted daily emails as stalls.** "Calpine Daily Gas Nomination" arrives every day under one subject, and each gap between two of them counted as a wait. I caught it by clicking through the new per-wait list. A wait now needs a real reply (a "Re:" from another sender, within 30 days): 189 "waits" became 27.
6. **Smaller issues:** the dispatcher's summary said "Retries: none" when the report counts 2 (the report is the source of truth), Git Bash rewrote `"/observe"` into a path, and my own quote checker broke on `\r\n`. With that fixed, all 1,461 report quotes and all 74 artifact sources match the raw files.

## Where the system is most likely wrong

- **The process list is the least stable output, even with consensus.** Independent consolidations agree on 53% of grouped label pairs on average (weighted by observations). Keeping the most central of 3 lifts agreement between two consensus rounds to 62%, from 52% for single runs. That helps but doesn't solve it: full runs gave $582 to $1,281, and real-time power scheduling, #1 in six earlier runs, is #3 in the shipped one. Processes under 50% stability are marked and not drafted.
- **Minutes are much steadier now.** One free-form estimate moved the #1 process from $136 to $238 between runs (25 minutes instead of 15). With fixed scales, listed steps and the median of 3, two rounds on the same 22 processes gave the same minutes for 16, with no change above one scale step.
- **Taken on faith:** the estimate anchors (a lookup is 5 to 10 minutes, a re-entry 10 to 15) are my judgment; nothing in the corpus can check them. The scales make estimates consistent, not correct.
- **Counting:** an occurrence is one email thread, so work done by phone, in systems or in unarchived mail is invisible, which is why every figure is a floor. Threads are grouped by subject, so unrelated mail that reuses a subject can merge into one "thread". A wait is the gap before a reply from someone else within 30 days, so a reply that never came, or came by phone, is not counted.
- **The gates check provenance, not relevance.** A quote can be verbatim and still be thin (for example, "Send me your time reports today."). Whether a merged process is a single real process can't be checked by code.
- **Judgment calls in code:** the 20 h dedupe window, the own vs quoted split heuristics, and 3 messages with unusable dates.

## With another week

1. Anchor the grouping: give later runs the previous consensus as a fixed list of processes and let them only assign labels or add a process when they must. Re-runs would then be stable by construction, at the cost of inheriting the first grouping's mistakes. Also raise the estimate runs from 3 to 5.
2. Hand-label about 150 messages to measure extractor precision and recall, and to calibrate the minutes estimates against thread timestamps.
3. Add a reviewer mode to the dashboard: accept or reject each process merge and each estimate, and re-score instantly from the code.
