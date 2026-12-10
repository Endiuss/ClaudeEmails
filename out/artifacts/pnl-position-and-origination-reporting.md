# Checklist: Daily P&L, position reporting, origination and audit support

The risk and book administration group runs daily position and P&L reports, officializes books, reconciles origination and flash numbers, and answers audit and valuation requests. The archive shows 90 threads (101 messages) between 1999-12 and 2002-02, about 3.33 per month. Observed reply gaps have a median of 22.7 h, a p90 of 868.2 h, and 14 gaps over 48 h. The observed opportunity is 0.7 hours/month, $60/month. These figures cover only the 4 mailboxes in the archive, so they are a floor, not the company's total cost. Threads stall on missing inputs, unreconciled deals and late distribution [S1][S3][S10].

## 1. Collect inputs before the run

- [ ] List every region or desk that owes data (P&L top pages, curve shift reports, position info). Check: a region with nothing received is chased before the run. Otherwise you get "only received information on Cove Point" [S1] or "have not received the P&L top pages or curve shift reports" [S13].
- [ ] Ask for a final deal list early and name a deadline. Check: no one is "still waiting on a final list to cross reference with our calcs" [S5].
- [ ] State who is gathering the data. Check: the owner is named in the request [S6].
- [ ] If a deliverable is needed for a presentation, state the date in the request. Check: no "I need this info. ASAP" follow-up [S2].
- [ ] If you were out, review the backlog of requests. Check: ask "I don't know if you got any of these while I was out" before assuming they were handled [S8].

## 2. Reconcile deals, books and amounts

- [ ] List the deals that do not tie back to Sitara numbers. Check: none remain unlisted [S3].
- [ ] Send reconciliation requests in a standard format listing deals, books and amounts. Check: each difference has a named owner, so the team is not left asking "Can you guys help try to resolve these differences?" [S4].
- [ ] Confirm trader basis positions were rolled off on the benchmark. Check: no positions are left on the book [S15].
- [ ] Confirm spreadsheets are not still loaded from the ng_directory. Check: the directory is clear [S12].
- [ ] For transport liquidations, confirm support is available from ERMS. Check: if not, flag it as an open issue in the request [S11].

## 3. Officialize books and distribute

- [ ] Get the O.K. before the CPR detail file is created. Check: the file creator is not left waiting for approval [S14].
- [ ] Confirm the DPR for each date went out. Check: ask "Did you ever send out the DPR for Feb 13th?" before the next run [S9].
- [ ] Distribute the position files. Check: if distribution is late, send the delay notice with the reason, for example systems issues [S10].

## 4. Chase and close

- [ ] If an input has no reply, send a status request with a due time. Check: [S7] shows this was done by asking for status "as soon as possible"; set a specific time instead.
- [ ] Escalate any request open over 48 h. Check: the observed data has 14 gaps over 48 h.
- [ ] Record open items in the final distribution. Check: the open items list is empty or each item has an owner.

Assumption: the 48 h escalation point comes from the observed gap threshold, not from a documented policy.

## Sources
- [S1] farmer-d/logistics/2116 "So far, I have only received information on Cove Point."
- [S2] farmer-d/logistics/27 "I need this info. ASAP so that I can send the presentation to all of the Logistics managers."
- [S3] giron-d/inbox/103 "Please note that there are still several deals that I am trying to reconcile back to Sitara numbers."
- [S4] giron-d/inbox/138 "Can you guys help try to resolve these differences?"
- [S5] giron-d/inbox/95 "I am still waiting on a final list to cross reference with our calcs."
- [S6] giron-d/sent/118 "I have a person in my group getting the information together."
- [S7] giron-d/sent/120 "Could you please let me know the status on this information as soon as possible?"
- [S8] giron-d/sent/154 "I don't know if you got any of these while I was out."
- [S9] giron-d/sent/221 "Did you ever send out the DPR for Feb 13th?"
- [S10] giron-d/sent/255 "I apologize for the delay on the distribution, as we had systems issues."
- [S11] giron-d/sent/345 "We are still unable to provide support out of ERMS for the liquidations relating to transport."
- [S12] giron-d/sent/382 "The following spreadsheets were still loaded from the ng_directory."
- [S13] giron-d/sent/420 "we have not received the P&L top pages or curve shift reports for the following regions"
- [S14] giron-d/sent/430 "Nagesh is waiting for me to give him the O.K. to create the CPR detail file that OA imports into their database."
- [S15] giron-d/sent/442 "On the Benchmark, these traders basis positions were not rolled off."
