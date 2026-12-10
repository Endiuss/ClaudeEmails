# NOTES

## The one rule: models judge, code computes

Python (stdlib only, in `pipeline/`) does everything that has to be exactly right: MIME and quoted-printable parsing, the own-text vs quoted-text split, dedupe, batching, citation matching, occurrence and stall counting, the hours and dollars arithmetic in `Decimal`, the draft gate, the report and the server. Models do three jobs: label messages and pull verbatim quotes (Haiku), merge labels into processes and estimate minutes and automatable share (Sonnet), and draft artifacts (Sonnet). Every model output passes through a code gate before anything downstream uses it. Python decides retry policy, not the model.

## How I drove Claude Code

I built one pipeline with two orchestrators, sharing the same CLI, prompts, agent files and cache:

- **A, `/observe`** (`.claude/commands/observe.md`). Claude Code is only the dispatcher. It runs `python -m pipeline <stage>`, one command per call, and sends each `pending` entry to a subagent with the model and prompt the code chose. It never reads an email or computes a number. This is the run that ships.
- **B, `python run.py`.** The same stages, driven by `claude -p` with `--tools ""` and the agent file's body as the system prompt. I used it to prove the design doesn't depend on the dispatcher behaving well.

Enforcement lives in `.claude/`: permission rules allow only the pipeline commands, and `work/validated/`, `work/batches/`, `corpus/` and `out/report.json` can't be edited. A `PostToolUse` hook (`.claude/hooks/check_output.py`) validates every extraction, consolidation and draft file the moment a subagent writes it. If the file fails, the hook exits with code 2 and sends the rejections back to that subagent so it can fix them, once.

## Subagents, context budget, parallelism

| Agent | Model | Input | Why this model |
|---|---|---|---|
| extractor ×28 | Haiku (retry 2: Haiku with feedback; retry 3: Sonnet) | one batch | High volume, shallow judgment, and every quote is checked by code anyway |
| consolidator ×1 | Sonnet | label inventory (counts plus sample quotes) | A merge across the whole corpus, done once |
| drafter ×5 | Sonnet | a facts file: figures computed by code plus ≤15 numbered sources | Writing quality; it can't invent figures because the gate rejects them |

Context budget: batches are thread-grouped and capped at 35k estimated tokens, so 28 batches hold about 953k tokens. Each batch is split into pages of at most 15k tokens and 1,500 lines so the Read tool never truncates. Nothing a sender wrote is cut: own text over 12k characters is split into parts that each repeat the message header (8 messages, 2 parts each). Quoted or forwarded text is context only, capped at 1.5k, because its original is usually its own message in the corpus. Tables over 20 rows are condensed (one 3,600-row table became 7 rows plus a marker). The consolidator sees label counts and sample quotes, never emails. The dispatcher's own context holds only command output.

Parallelism: in A, up to 8 extractor agents ran at once and the 5 drafters ran together. In B, 6 worker threads. Everything is cached by content hash. On an unchanged corpus a re-run makes no model calls and finishes in 19–31 s.

**Run that ships (method A):** 705 s unattended, 34 subagents, each on its intended model, 0 permission denials. 3,240 messages became 3,199 after removing 41 duplicates. 1,418 observations were accepted and 4 rejected, giving 1,418 citations across 1,330 messages. That produced 18 processes and **$838/month (9.8 h/month) observed**. Logs: `work/logs/run.jsonl` and `run_a_*` transcripts. Earlier runs, kept for comparison: `runs/method_a_extract_v1/` (method A before splitting long messages) and `runs/method_b/`.

## Draft threshold, and why

Every figure is what the 4 mailboxes show, so it's a floor, not the company's cost. The total is $838/month, and the top opportunity is $238. A dollar threshold either picks nothing (at $1,000 none qualified) or is arbitrary. So the rule is **the top 5 by observed $/month among processes with ≥30 observed occurrences**. The occurrence floor means every SOP or checklist is built from at least 30 real threads, not a handful of anecdotes. The dollar ranking decides which 5 get drafted first.

## Where Claude Code got it wrong, and how I caught it

1. **Dedupe missed 38 of 41 duplicates.** The first version keyed on Message-ID and exact content, and found 3. Grepping raw files turned up the same email in several mailboxes with a shifted Date header. I added a near-duplicate pass (same subject and body, less than 20 h apart). The first window, 24 h with ≤, merged real daily recurrences in a test, so I tightened it to strictly under 20 h.
2. **The first method A run died in 21 s.** The workspace was untrusted, so the allow rules were ignored, and the dispatcher chained `&&` commands, which no rule permits. The fix was trusting the workspace, plus "one Bash command per call, no chaining" in `observe.md`.
3. **The run wasn't reproducible.** Tied actor counts were ordered by set iteration, so `report.json` changed with `PYTHONHASHSEED`, which changed the draft facts and triggered redrafts. I caught it by hashing every stage's output under several seeds. Ties are now broken by address, and tests cover it.
4. **Stale drafts passed the gate.** When the facts changed, the gate re-checked the old artifact on disk and approved it, and a deleted artifact stayed "done". Now a draft written against older facts waits for a rewrite, and a missing file is never done. Both have tests.
5. **A 4-decimal rate leaked into prose** ("about 6.6800 per month"). I found it by reading the artifacts, not through any gate. The facts now show 2 decimals, rounded half-up the same way the scorer rounds.
6. **The dispatcher's summary misreported.** It said "Retries: none" while the report counts 2 corrections done through the hook. The report is the source of truth, and the dispatcher's summary is only a convenience.
7. **Smaller issues:** Git Bash rewrote `"/observe"` into a path (fixed with `MSYS_NO_PATHCONV=1`), and my own quote checker broke on `\r\n`. With that fixed, all 1,418 report quotes and all 74 artifact sources match the raw files.

## Where the system is most likely wrong

- **Run-to-run variance is the biggest risk.** Three full runs on the same corpus gave $633 (B), $676 (A, before the part split) and $838 (A, shipped). All three rank real-time power scheduling #1, but their top-5 lists differ by 1 to 3 processes. None of the shipped evidence came from text the earlier 12k cut had hidden, so the split didn't cause the jump. Labeling, merging and estimates are model judgment and move between runs.
- **The clearest case:** the #1 process went from $136 to $238 with almost the same count (147 vs 153 threads), only because Sonnet estimated 25 minutes per occurrence instead of 15.
- **Taken on faith:** minutes per occurrence and automatable share. Sonnet estimates them with a written rationale, and code only bounds them (≤480 min, 0–1). Every dollar figure scales with these two numbers, and nothing in the corpus can check them. The $85/h rate was given.
- **Counting:** an occurrence is one email thread, so work done by phone, in systems or in unarchived mail is invisible, which is why every figure is a floor. A stall is a reply gap over 48 h, so weekends and threads that needed no reply inflate the stall counts.
- **The gates check provenance, not relevance.** A quote can be verbatim and still be thin (for example, "Send me your time reports today."). Whether a merged process is a single real process can't be checked by code.
- **Judgment calls in code:** the 20 h dedupe window, the own vs quoted split heuristics, and 3 messages with unusable dates.

## With another week

1. Run extraction and consolidation 3 times and report how stable each process is and a range for each figure, instead of a single number.
2. Hand-label about 150 messages to measure extractor precision and recall, and to calibrate the minutes estimates against thread timestamps.
3. Add a reviewer mode to the dashboard: accept or reject each process merge and each estimate, and re-score instantly from the code.
