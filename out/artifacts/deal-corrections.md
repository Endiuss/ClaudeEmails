# Template: Deal, price and ticket correction request

Deal corrections in Sitara, Tagg, POPS and EOL show up in the archive as 108 threads (124 messages), about 4.00 per month. The opportunity observed is 0.7 hours/month, $60/month (4 occurrences/mo x 20 min x 50% automatable x $85/h). These are observed figures from 4 mailboxes, not the company's total cost. Reply gaps in these threads have a median of 18.7 h, p90 616.8 h, and 23 gaps over 48 h. Requesters chase with lines like "Have you had a chance to look at this yet?" [S7][S10]. One request says "Today is the last day we can make changes in the system." [S9].

## How to use this template

1. Fill in one request per deal and per field. Send it to the person or group who can change the deal. Assumption: the system owner for each system (Sitara, Tagg, POPS, EOL) is known to the sender.
2. Put the system and the deal number in the first line of the subject, so the thread can be found later.
3. State the deadline if there is one, for example a month-end cutoff [S9] or a day-of-week target [S12].
4. Add a named owner. One thread stalled with "Logistics is waiting to hear from Daren on this issue." [S14].
5. If there is no reply, follow up using the rule at the bottom.

## Request form

| Field | What to enter | Why it is needed |
|---|---|---|
| System | Sitara, Tagg, POPS or EOL | Corrections are made in several systems. |
| Deal number(s) | Every affected deal or ticket number | Requesters ask for status on lists of deals [S13]. |
| Problem type | Price, counterparty, volume, duplicate, or failed transfer (bridge, EOL, downstream system) | Routes the request. |
| Field to change | The exact field name | Avoids guessing which field is wrong. |
| Old value | The value now in the system | Lets the fixer confirm they have the right deal. |
| New value | The value it must become | Removes a back-and-forth. |
| Reason / source | Why the change is needed, with the confirmation or email it comes from | Gives the fixer the evidence. |
| Deadline | Date, and whether it is a system cutoff | Changes may be locked after a cutoff [S9]. |
| Owner | Person accountable for the answer | Avoids waiting on an unnamed person [S14]. |
| Already tried | What you attempted and the error you saw | See example below [S6]. |
| Date first sent | Date of first request | Needed for follow-up and for re-sending [S11]. |

## Problem types and what to add

- Price: give the old and new price and the deal. A requester had to ask "Have you had a chance to change the pricing in the system?" [S4].
- Counterparty: say whether you tried to change it and what happened [S6].
- Volume: name the deals whose expected volume must go to "0" [S13].
- Duplicate or shared contract: list both deal numbers and the contract number they share [S15].
- Failed transfer: give the deal number and the system it did not reach. Examples seen are a deal not flowing to mops [S1], a deal not reaching Unify Settlements [S2], and bridge transfers still erroring out [S5]. Add the date the error must be cleared by, if any [S12].

## Worked example (from a source)

Source thread: farmer-d/logistics/1497 [S6]. Only the quoted line is known from the facts. Other fields are shown as placeholders.

| Field | Entry |
|---|---|
| System | {system} |
| Deal number(s) | {deal number} |
| Problem type | Counterparty |
| Field to change | Counterparty |
| Old value | {current counterparty} |
| New value | {correct counterparty} |
| Reason / source | {confirmation or email} |
| Deadline | {date} |
| Owner | {name} |
| Already tried | "I have tried to change the counterparty, but I am not able." [S6] |
| Date first sent | {date} |

## Follow-up rule

- No reply within 2 business days: reply on the same thread with the form attached again, and name the owner. Assumption: 2 business days is a working target, not a company policy. Observed reply gaps are a median of 18.7 h, with 23 gaps over 48 h.
- Still no reply: send a short reminder that states the deadline, as one requester did with "I need an answer a.s.a.p." [S8].
- Ask for status on the whole list, not one deal at a time [S3][S13].
- If the request is a repeat, link the earlier email [S11].

## Automation idea (not yet in place)

- Use this form for every correction request.
- Produce a daily list of failed bridge or EOL transfers so they are not found by email chase [S5][S2].

## Sources
- [S1] farmer-d/logistics/1019 "It doesn't seem to want to flow over to mops at the moment though."
- [S2] farmer-d/logistics/112 "Unable to get deal to come across to Unify Settlements."
- [S3] farmer-d/logistics/1160 "Have we made any progress on these issues?"
- [S4] farmer-d/logistics/1200 "Have you had a chance to change the pricing in the system?"
- [S5] farmer-d/logistics/1323 "Keep an eye on the bridge - these are still erroring out."
- [S6] farmer-d/logistics/1497 "I have tried to change the counterparty, but I am not able."
- [S7] farmer-d/logistics/16 "Have you had a chance to look at this yet?"
- [S8] farmer-d/logistics/2040 "I sent him an email today to remind him that I need an answer a.s.a.p."
- [S9] farmer-d/logistics/2099 "Today is the last day we can make changes in the system."
- [S10] farmer-d/logistics/59 "Have you had a chance to look at this yet?"
- [S11] farmer-d/logistics/62 "This is the e-mail that we sent to you on the 27th of August."
- [S12] farmer-d/logistics/649 "I need to have this error clear off by Thursday."
- [S13] farmer-d/logistics/748 "there are still two sitara deals that need to have the expected volume brought down to "0" of the list that I previously sent you."
- [S14] farmer-d/logistics/784 "Logistics is waiting to hear from Daren on this issue."
- [S15] farmer-d/logistics/933 "There are two Storage deals that are using the same contract number."
