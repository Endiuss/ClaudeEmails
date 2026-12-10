# SOP: Clearing meter allocation exceptions and pathing

Volume management clears allocation exceptions: meters with flow but no deal or nomination, and pathing and reallocation in Unify/POPS. The archive shows 142 threads (176 messages) on this work, about 5.64 per month. Observed opportunity is 0.9 hours/month, $77/month (5.64 occurrences/mo x 20 min x 50% automatable = 0.9 h/mo x $85/h). These are observed figures from 4 mailboxes, not the company's total cost. Reply gaps in these threads have a median of 16.7 h and a p90 of 143.7 h, with 4 gaps over 48 h. Typical requests are "During the month of June there is flow at meter 6347, but there is no deal." [S13] and "I have flow at meter 989602 for July without a deal to allocate to." [S15]

## Purpose

Give every meter with flow a deal, nomination and path, so volumes allocate and the payment or receivable can pull through. Answer exception requests in one working day and avoid repeat chasing.

## Scope

Covers meters with flow but no deal or nomination, missing pathing, wrong contract attachment, and items that fail to pull through to Unify or POPS. Does not cover legal or contract decisions. Those go to the escalation owner below.

## Roles

- Volume management analyst: receives the exception, researches it, and confirms the fix. The most frequent senders in the archive are mary.poorman@enron.com (20), aimee.lannou@enron.com (16), jackie.young@enron.com (15), clem.cernosek@enron.com (12) and mark.mccoy@enron.com (8).
- Deal owner or trader: confirms or creates the deal.
- Gas Control: reports meters that are flowing [S7].
- Assumption: a team lead resolves anything unanswered after two working days. The facts do not name this role.

## Procedure

1. Log the exception. Record the meter number, the flow month and the volume. Example: "Sean in Gas Control called and said meter 9687 was flowing approx. 16,000 mmbtu/day." [S7]
2. Check for a deal at the meter for the flow dates. Some meters have none for part of a month: "We have no deal at the meter until Mar. 14." [S3]
3. For a sale at a city gate or similar point, ask whether a deal exists to sell that gas. [S4]
4. Check the path. Confirm it is pathed at every point, for example "It doesn't look like it's been pathed for HPL and CHAN." [S1]
5. Identify the transport contract the deal attaches to. Ask the deal owner in the same message, and state the deal number. A missed answer stalled one item: "I never heard back from Aimee on which Transport contract to attach the deal 269123 to" [S9]. Check how POPS links the sale and transport contract [S10].
6. Check the item is visible to the person who needs it. One case was unresolved because "Yes, this is the Blue Dolphin but I dont know why shes not able to see it." [S12]
7. Make the allocation or deal fix, then confirm it pulls through to Unify for payment [S14].
8. Reply to the requester with what was changed. Do not leave it for a second request: "We're back on this issue again." [S6]
9. Follow up. If there is no reply within one working day, send a short reminder naming the meter and month. Example of a nudge: "Have you had a chance to check this out?" [S5]

## Exceptions and escalation

- Legal question open: say so, give the name of who is waiting and the expected date. One analyst held an answer "after he's spoken w/Legal" [S2]. Do not leave the requester without a status.
- Receivable linked to the exception: if a large receivable balance depends on the fix, name who the team is waiting on and escalate after two working days [S11]. Assumption: two working days is the trigger, since the facts show gaps over 48 h occurred but set no policy.
- Requests from other groups, such as gas loss, must get an owner and date: "Troy Klussman was wanting to know when you would have something on the gas loss request below." [S8]

## Done-when

- Every flowing meter in the exception has a deal, nomination and path for the flow dates.
- The item pulls through to Unify or POPS.
- The requester has a written reply stating the change.
- No open question lacks a named owner.

## Automation note

Candidate: a daily allocation exception report listing meters with flow but no deal, nomination or path, with suggested deal and contract matches for the analyst to confirm.

## Sources
- [S1] farmer-d/logistics/102 "It doesn't look like it's been pathed for HPL and CHAN."
- [S2] farmer-d/logistics/1038 "I'm waiting for Karry to phone me back, after he's spoken w/Legal, before I give you a concrete answer."
- [S3] farmer-d/logistics/1041 "We have no deal at the meter until Mar. 14."
- [S4] farmer-d/logistics/1043 "Do we have a deal at this city gate to sell Palacios this gas?"
- [S5] farmer-d/logistics/1072 "Have you had a chance to check this out?"
- [S6] farmer-d/logistics/1149 "We're back on this issue again."
- [S7] farmer-d/logistics/1169 "Sean in Gas Control called and said meter 9687 was flowing approx. 16,000 mmbtu/day."
- [S8] farmer-d/logistics/1176 "Pat, Troy Klussman was wanting to know when you would have something on the gas loss request below."
- [S9] farmer-d/logistics/1178 "I never heard back from Aimee on which Transport contract to attach the deal 269123 to"
- [S10] farmer-d/logistics/1206 "Howard is telling me that the CILCO sale is tied to the transport (206) contract in POPS."
- [S11] farmer-d/logistics/1241 "If it relates to the CILCO sale that has created the large receivable balance, then we are waiting on a response from Daren."
- [S12] farmer-d/logistics/127 "Yes, this is the Blue Dolphin but I dont know why shes not able to see it."
- [S13] farmer-d/logistics/1286 "During the month of June there is flow at meter 6347, but there is no deal."
- [S14] farmer-d/logistics/130 "I'm trying to get this to pull through to Unify for payment to Spinnaker."
- [S15] farmer-d/logistics/1308 "I have flow at meter 989602 for July without a deal to allocate to."
