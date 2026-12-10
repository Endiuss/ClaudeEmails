# Template: Gas nomination and nomination change record

Schedulers handle gas nominations and changes from plants, producers and pipelines in POPS, MOPS or Unify. The archive shows 82 threads (90 messages) from 1999-12 to 2001-11, about 3.42 per month. Reply gaps in these threads are long: median 116.9 h, p90 1558.1 h, and 20 gaps over 48 h. The observed opportunity is 0.7 hours/month, $60/month, which is a floor and not the company's total cost. Threads stall on missing information [S2][S5] and get reworked after errors [S9][S12]. This form captures the facts of each nomination once, so nothing is missing when it is entered.

## How to use

1. Fill in one form per nomination or nomination change, taken from the inbound email or attachment.
2. Leave no required field blank. If a field is unknown, write `OPEN` and name who you asked.
3. A person approves any exception before the change is entered in the scheduling system.
4. Assumption: the system (POPS, MOPS or Unify) is chosen by the scheduler per meter. The facts do not say which applies when.

## Form fields

| Field | Description | Catches this problem |
|---|---|---|
| Request type | New nomination, change, cut, or correction of an earlier entry | Changes missed after a verbal discussion [S10] |
| Received from / date | Sender and date of the email | Follow-up timing [S1] |
| Counterparty / plant | Plant, producer or pipeline | Wrong location, for example a mistake at the start of the month [S12] |
| Meter(s) | Every meter affected. List all of them | Missing meters [S5] |
| Deal / ticket reference | Deal number or ticket, and whether the ticket is protected | Protected ticket cannot be corrected directly [S8] |
| Transport or reference number | Number from the transporter or the counterparty's contact | Waiting on a transport number [S2] |
| Volume and period | Daily or monthly volume, start and end dates | Deal confirmed at 20M on a deal volume of zero [S9] |
| Pricing split | Any part at an index, such as Gas Daily | Volume split not matching the system [S11] |
| Source of volumes | Gas control volumes, counterparty email, or estimate | Meter overrides entered from gas control [S7] |
| Entry type | Actual, or estimate column (MOPS) | Cuts entered as estimates [S14][S15] |
| Supply check | Is there enough gas to cover the nomination? | Supply shortfall against nominations [S3] |
| Imbalance check | Will changing or not changing leave another party out of balance at this meter? | Imbalance at a meter [S6] |
| Zero-out check | Was the old nomination set to zero before the new one was entered? | Change notification not triggered [S13] |
| Deadline | Date the volume must be entered by | Month-end entry deadlines [S4] |
| Status | Entered / Confirmed / OPEN | Items left unanswered [S1] |
| Approver | Person who approved any exception | Exceptions need a person |

## Worked example

Based on [S13]: a nomination change that the system did not flag.

| Field | Value |
|---|---|
| Request type | Change |
| Meter(s) | One meter, name from the email thread |
| Zero-out check | No. The nom was never zeroed out in POPS, so the change notification process did not pick up a change at this meter [S13] |
| Action | Zero out the old nomination, enter the new one, then tell the counterparty directly |
| Status | OPEN until the counterparty confirms |
| Approver | Scheduler lead (Assumption: this role exists) |

## Follow-up rule

If a field is marked `OPEN` and there is no answer, chase the sender again. Reply gaps over 48 h are common in these threads, and "Have you had a chance to check this out?" shows a request left waiting [S1]. Assumption: chase after 48 h, since the facts give that figure but no policy.

## Sources
- [S1] farmer-d/logistics/1072 "Have you had a chance to check this out?"
- [S2] farmer-d/logistics/1539 "I am still waiting on a transport number from lori Allen in your shop, but I thought I would send the BV for December."
- [S3] farmer-d/logistics/1549 "We are having difficulty getting enough gas into Midcon to cover our Entex noms and I am just exploring my options."
- [S4] farmer-d/logistics/39 "I have been advised that this volume needs to be entered by the end of October if at all possible, therefore, your prompt attention to this matter would be most appreciated."
- [S5] farmer-d/logistics/43 "I am missing the following meters:"
- [S6] farmer-d/logistics/866 "If we change don't Kim will have an imbalance at this meter"
- [S7] farmer-d/logistics/1014 "I have updated the info at Enron Methanol per gas control's volumes (via meter overrides)."
- [S8] farmer-d/logistics/1204 "how do I correct this since the deal ticket is protected???"
- [S9] farmer-d/logistics/2050 "Checked in POPS and discovered that the deal was confirmed at 20M on a deal volume of zero."
- [S10] farmer-d/logistics/586 "this change was missed but was discussed with you last week."
- [S11] farmer-d/logistics/721 "As Sitara currently stands, 500 of the 10,000 for EGP Fuels will be at Gas Daily."
- [S12] farmer-d/logistics/762 "On Beaumont Methanol, I made a mistake for the noms at the start of the month"
- [S13] farmer-d/logistics/792 "The nom was never -0- out in POPS therefore the change notification process in POPS did not pick up a change at this meter."
- [S14] farmer-d/logistics/1133 "I entered these cuts in the estimate column in MOPS for both Oasis/HPL & Oasis/ENA"
- [S15] farmer-d/logistics/1182 "I will enter in MOPS as estimates."
