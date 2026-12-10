# SOP: Meter allocation correction and pathing

This SOP covers how Volume Management and Logistics fix allocation exceptions, move volumes between contracts, and path deals in Unify/POPS. The archive shows 76 threads (95 messages) on this work, about 3.04 per month. The observed opportunity is 0.8 hours/month, or $68/month. Reply gaps in these threads have a median of 25.3 h and a p90 of 1563.7 h, and 29 gaps run over 48 h. Requests stall when nobody owns them ("No one resolved this. It still needs to be done." [S14]) and when a contract is out of balance and the fix is time-sensitive [S2]. These figures are observed in 4 mailboxes (3,199 unique messages, 1999-12 to 2002-03). They are a floor, not the company's total cost.

## Purpose

Give every allocation exception one named owner, one complete request, and one close-out check. This avoids the stalls the sources show.

## Scope

- Allocation exceptions on meters and contracts, such as out-of-balance contracts [S2] and meter errors for a past month [S9].
- Moving volumes between contracts and maintaining monthly allocation files.
- Pathing deals in Unify/POPS [S1] [S12].
- Billing corrections caused by meter adjustments [S11].

Not covered: deal pricing and approval decisions. Assumption: these stay with the deal owner.

## Roles

Assumption: the facts do not name formal job titles. The roles below are by function.

- Requester: the person who finds the exception (the top senders in the archive are jackie.young@enron.com, michael.olsen@enron.com, charlotte.hawkins@enron.com, aimee.lannou@enron.com and kenneth.seaman@enron.com).
- Owner: the one person who fixes it. Name them in the first reply.
- Decision maker: the person whose direction is needed when the fix is a judgment call [S7] [S10].

## Procedure

1. Identify the exception. Note the meter number, contract, and month. Past-month errors are common, for example meter 5892 for September 00 [S9], and several months can be affected at once [S15].
2. Write the request with all details in the first message: meter, contract, month(s), volume, what is wrong, and a deadline. Incomplete details lead to replies like "I am uncomfortable putting a deal out there without more details." [S6]
3. State the impact. If the contract is out of balance, give the volume and the date you need it fixed by [S2].
4. Check pathing in Unify/POPS. Confirm each path is set up, for example for HPL and CHAN [S1]. If you have trouble with a field of gas in Unify, say which one [S12].
5. Ask any open questions in the same message. Examples: whether fuel must be booked, and what to do on no-flow days [S3]. Do not make the owner chase you with a second round of questions [S13].
6. Name the owner in the first reply. Do not leave the request open to "the two of you" [S4].
7. If the fix depends on a person's direction, record who and by when. Do not leave the thread waiting on an email [S7]. If someone says to wait [S10], write down the date to resume.
8. Make the correction (move volumes between contracts or update the monthly allocation file) before the monthly close.
9. For billing effects, check whether the invoice was based on nominated quantities and whether the customer shortpaid after meter adjustments [S11]. Confirm that agreed adjustments have actually come through [S5].
10. Reply on the thread with what was changed, then close it.

## Follow-up rule

- If there is no reply in 24 hours, send a status request such as "Can you give us a status on this request?" [S8].
- If there is no reply in 48 hours, escalate to the decision maker. The archive shows 29 gaps over 48 h.

Assumption: the 24-hour and 48-hour triggers are suggested here and are not in the facts. They are based on the observed median gap of 25.3 h.

## Exceptions and escalation

- Out-of-balance contract with a near deadline: escalate to the decision maker straight away [S2].
- Owner is away or told to wait: assign a backup, and note the resume date [S10].
- Problem unresolved from an earlier thread: reopen it with the original thread cited [S14].
- Billing dispute with a customer: send it to the billing owner with the meter adjustment details [S11].

## Done-when

- [ ] The path exists in Unify/POPS for every point named in the request [S1].
- [ ] The contract is in balance [S2].
- [ ] The monthly allocation file reflects the move.
- [ ] Any billing adjustment has come through [S5] [S11].
- [ ] The thread has a closing reply naming what changed.

## Automation note

The archive suggests a daily allocation exception report with suggested contract assignments, and a standard SOP for moving volumes before close. The observed opportunity is 0.8 hours/month, $68/month (3.04 occurrences/mo x 30 min x 50% automatable = 0.8 h/mo x $85/h = $68/mo).

## Sources
- [S1] farmer-d/logistics/102 "It doesn't look like it's been pathed for HPL and CHAN."
- [S2] farmer-d/logistics/1035 "The contract is currently out of balance by the total volume at these two meters so if you could fix this by early tomorrow morning"
- [S3] farmer-d/logistics/1146 "Can you let me know if we need to book fuel on this contract and what needs to be done on days where we have no flow?"
- [S4] farmer-d/logistics/12 "Have the two of you been able to get the deal in for the sale of the Centana storage to AEP?"
- [S5] farmer-d/logistics/1241 "Have you seen the CILCO adjustements come through that were discussed in the meeting we had last month?"
- [S6] farmer-d/logistics/1356 "I am uncomfortable putting a deal out there without more details."
- [S7] farmer-d/logistics/1357 "I'm now awaiting on an e-mail from Gary as to the direction that he is going to take."
- [S8] farmer-d/logistics/1377 "Can you give us a status on this request?"
- [S9] farmer-d/logistics/1456 "I need some help with meter 5892 for September 00 due to a feedback error."
- [S10] farmer-d/logistics/1458 "Daren said to wait until he gets back next week before we do anything with it."
- [S11] farmer-d/logistics/1554 "We originally billed TXU on nominated quantities and they have shortpaid us due to meter adjustments."
- [S12] farmer-d/logistics/585 "There are two fields of gas that I am having difficulty with in the Unify System."
- [S13] farmer-d/logistics/601 "I need you to answer a few questions to resolve this issue."
- [S14] farmer-d/logistics/605 "No one resolved this. It still needs to be done."
- [S15] farmer-d/logistics/62 "I have the same issue as Hakeem for January, February, and March 1999:"
