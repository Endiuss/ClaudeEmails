# NOTES

## The one rule: models judge, code computes

Python (stdlib only, `pipeline/`) does everything that must be exact: parsing, dedupe, batching, citation matching, counting, the hours and dollars arithmetic in `Decimal`, every gate, the report and the server. Models only label messages with verbatim quotes (Haiku), group labels into processes, estimate minutes and automatable share, and draft artifacts (Sonnet). Every model output passes a code gate before use, and code decides retries.

## How I drove Claude Code

One Claude Code session: design discussed first, the big choices made by me (two orchestrators, Haiku for volume and Sonnet for judgment, the draft rule), changes test-first, and every run checked by my own scripts rather than the run itself (each quote against the raw files, output hashes for determinism, a crawl of every dashboard link). Two orchestrators share one CLI, prompts, agent files and cache:

- **A, `/observe`** (the shipped run): Claude Code only dispatches. It runs `python -m pipeline <stage>` and hands each pending entry to a subagent with the model and prompt the code chose. It never reads an email or computes a number.
- **B, `python run.py`**: the same stages through `claude -p` from a thread pool, proving the design doesn't depend on the dispatcher behaving well.

Enforcement lives in `.claude/`: permission rules allow only the pipeline commands and block edits to the corpus, code verdicts and report. A `PostToolUse` hook validates every file a subagent writes and, on failure, exits 2 so the rejections go back to that subagent.

## Subagents, context budget, parallelism

| Agent | Model | Input | Why |
|---|---|---|---|
| extractor ×28 | Haiku (retry with feedback, then Sonnet) | one batch | High volume, shallow judgment; code checks every quote |
| consolidator ×3 | Sonnet | label counts and sample quotes | Grouping decides what each figure is about; code keeps the most central run |
| estimator ×3 | Sonnet | code-measured effort facts, 6 quotes | The only judgment in the formula; fixed scales, code takes the median |
| drafter ×5 | Sonnet | code-computed figures, ≤15 numbered sources | Writing quality; the gate rejects invented figures |

Context: 28 thread-grouped batches of at most 35k tokens, read in pages of at most 15k so Read never truncates. Long own text is split into parts, never cut; quoted text is context only (1.5k), and the one 3,600-row table is condensed. Consolidators and estimators never see whole emails; the dispatcher sees only command output. In A, up to 8 extractors run at once, and each later stage runs its agents together; B uses 6 threads.

**Shipped run:** `claude -p "/observe"` from an empty cache, **837 s unattended**, 39 subagents on their intended models, 0 permission denials. 3,240 messages → 3,199 after 41 duplicates; 1,463 observations accepted, 6 rejected; 17 processes, **$837/month (9.8 h)**, 1,461 citations across 1,395 messages. Re-running took 32 s, dispatched nothing and left the output byte-identical. Method B from an empty cache took 285 s with identical ingest and batches, but its one-shot Haiku replies kept fewer observations and found $582/month.

## Draft threshold, and why

Every figure is what 4 mailboxes show, so it is a floor, not the company's cost. The top opportunity is $85/month, so any dollar threshold is either empty or arbitrary. The rule is **the top 5 by observed $/month among processes with ≥30 observed occurrences whose grouping the other consolidation runs reproduce at least 50%**. Each artifact rests on at least 30 real threads and on a process that survives a regrouping.

## Where Claude Code got it wrong, and how I caught it

1. **Dedupe missed 38 of 41 duplicates.** Grepping raw files showed the same email in several mailboxes with a shifted Date header. I added a near-duplicate pass (same subject and body, under 20 h apart).
2. **The first run died in 21 s:** an untrusted workspace ignored the allow rules, and the dispatcher chained `&&` commands. Fixed by trusting the workspace and requiring one Bash command per call.
3. **The run wasn't reproducible:** tied actor counts followed set order, so the report changed with `PYTHONHASHSEED`. Caught by hashing every stage's output under several seeds.
4. **Drafts went stale:** an artifact re-approved after its facts changed, a deleted one still "done", orphans for renamed processes. A 4-decimal rate also leaked into prose; no gate caught it, I did by reading the artifacts.
5. **Daily emails counted as stalls:** each gap between two "Calpine Daily Gas Nomination" emails was a "wait". Caught by clicking through the per-wait list. A wait now needs a real reply from another sender within 30 days: 189 became 27.

After these fixes, all 1,461 report quotes and all 74 artifact sources match the raw files.

## Where the system is most likely wrong

- **The process list is the least stable output.** Independent consolidations agree on 53% of grouped label pairs (weighted by observations); keeping the most central of 3 raises agreement between rounds from 52% to 62%. Full runs still gave $582 to $1,281, and the #1 process in six earlier runs is #3 here. Processes under 50% stability are marked and not drafted.
- **Minutes are steadier:** fixed scales, listed steps and the median of 3 gave the same minutes for 16 of 22 processes across two rounds, never more than one step apart.
- **Taken on faith:** the estimate anchors (a lookup is 5–10 minutes, a re-entry 10–15) are my judgment; nothing in the corpus checks them. Scales make estimates consistent, not correct.
- **Counting:** an occurrence is one email thread, so phone and in-system work is invisible. Threads are grouped by subject, so unrelated mail reusing a subject can merge. A reply that never came is not counted as a wait.
- **Gates check provenance, not relevance:** a quote can be verbatim and still thin, and code can't tell whether a merged process is one real process.

## With another week

1. Anchor the grouping: give later runs the previous consensus as a fixed list, so re-runs are stable by construction.
2. Hand-label ~150 messages to measure extractor precision and recall and calibrate minutes against thread timestamps.
3. A reviewer mode in the dashboard: accept or reject each merge and estimate, and re-score instantly.
