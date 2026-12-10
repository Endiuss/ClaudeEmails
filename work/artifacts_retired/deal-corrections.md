# Template: Deal, price and counterparty correction request (Sitara/Tagg)

Deal corrections between Sitara, Tagg, EOL and Unify are a recurring process. The archive shows 100 threads (116 messages) from 1999-12 to 2002-02, about 3.70 per month. The observed opportunity is 0.6 hours/month, $51/month. These figures cover only the 4 mailboxes in the archive, so they are a floor, not the company's total cost. Reply gaps in these threads have a median of 18.1 h, a p90 of 616.8 h, and 18 gaps over 48 h. Requesters keep chasing with "Have you had a chance to look at this yet?" [S7][S9]. This form puts everything the owner needs into the first message.

## How to use

1. Fill in one form per problem deal, or one form for a short list of deals with the same problem.
2. Send it straight to the owner of the system or step where the deal is stuck. Assumption: the owner is whoever last changed the deal or runs the bridge. The sources do not name a standing owner.
3. Put the deadline in the first line if there is one. A close deadline was only stated late in one thread [S8], and in another the requester needed the error cleared "by Thursday" [S11].
4. If there is no reply, follow the chase rule at the end.

## Form fields

| Field | What to write | Why it is needed |
|---|---|---|
| Deal number(s) | Sitara deal number and Tagg deal number. List every deal affected. | Lists sent earlier were later found incomplete, with deals still left over [S12]. |
| Systems involved | Sitara, Tagg, EOL, Unify, or the bridge between them. | Deals can fail to flow to one system only [S1][S2]. |
| Error type | One of: price, counterparty, volume, dates, contract number, bridge error, missing link field. | Sorts the request to the right owner. |
| What is wrong | The current value as entered. | The owner sees the problem without a reply round trip. |
| What it should be | The correct value, and the document that proves it (contract, confirmation). Assumption: a contract or confirmation exists for each correction. | Price changes sat waiting for confirmation [S4]. |
| What you already tried | For example "tried to change the counterparty, not able". | Shows when the requester lacks permission to edit [S6]. |
| Deadline | The last date the change can be made in the system. | Changes are cut off at a closing date [S8]. |
| Earlier request | Date and subject of any earlier email on this. | Earlier requests get lost [S10]. |
| Requester and owner | Names and email addresses. | Replies go to a named person. |

## Worked example

Based on a thread in giron-d/sent [S15], with the follow-up in [S14]. Values in braces are placeholders to fill in.

| Field | Entry |
|---|---|
| Deal number(s) | {Sitara deal number}, {Tagg deal number} |
| Systems involved | Tagg, Sitara |
| Error type | Missing link field |
| What is wrong | The deals look good in both Tagg and Sitara, but the link field in Tagg has not been populated with the Sitara number [S15]. |
| What it should be | The Sitara number entered in the Link field in Tagg [S14]. |
| What you already tried | Checked that the deals match in both systems. |
| Deadline | {date, or "none stated"} |
| Earlier request | {date of first email}. Asked when the Sitara number can be entered [S14]. |
| Requester and owner | {requester} to {owner} |

## Other cases seen in the archive

- Deal does not flow to Unify Settlements [S2] or to mops [S1]. Error type: bridge error. Name the system the deal fails to reach.
- Bridge keeps erroring out [S5]. List the deals still in error and say whether they are still erroring.
- Two storage deals share one contract number [S13]. Error type: contract number. Give both deal numbers and the contract number.
- Sitara deals need the expected volume brought down to "0" [S12]. Error type: volume. List every deal on the list.
- Counterparty cannot be changed by the requester [S6]. Say so in "What you already tried".

## Chase rule

- Assumption: a working-day reply is reasonable. The sources give no standard.
- If there is no reply after one working day, resend the same form with the earlier request date filled in. Do not send a bare "any progress?" message [S3][S7].
- If the deadline field is within two working days and there is still no reply, resend and add the deadline to the subject line. Assumption: two working days is the escalation point.
- When the owner fixes the deal, the requester checks both systems and replies with the result.

## Sources
- [S1] farmer-d/logistics/1019 "It doesn't seem to want to flow over to mops at the moment though."
- [S2] farmer-d/logistics/112 "Unable to get deal to come across to Unify Settlements."
- [S3] farmer-d/logistics/1160 "Have we made any progress on these issues?"
- [S4] farmer-d/logistics/1200 "Have you had a chance to change the pricing in the system?"
- [S5] farmer-d/logistics/1323 "Keep an eye on the bridge - these are still erroring out."
- [S6] farmer-d/logistics/1497 "I have tried to change the counterparty, but I am not able."
- [S7] farmer-d/logistics/16 "Have you had a chance to look at this yet?"
- [S8] farmer-d/logistics/2099 "Today is the last day we can make changes in the system."
- [S9] farmer-d/logistics/59 "Have you had a chance to look at this yet?"
- [S10] farmer-d/logistics/62 "This is the e-mail that we sent to you on the 27th of August."
- [S11] farmer-d/logistics/649 "I need to have this error clear off by Thursday."
- [S12] farmer-d/logistics/748 "there are still two sitara deals that need to have the expected volume brought down to "0" of the list that I previously sent you."
- [S13] farmer-d/logistics/933 "There are two Storage deals that are using the same contract number."
- [S14] giron-d/sent/372 "When do you think we will be able to get the Sitara number entered in the Link field in Tagg?"
- [S15] giron-d/sent/383 "The deals look good in both Tagg and Sitara, but the link field in Tagg has not been populated with the Sitara number."
