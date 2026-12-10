# Template: Gas nomination, pathing and flow change record

This form records each nomination, revision, outage, shut-in or pathing request in one place, so a scheduler can see what is still open. The archive shows 119 observed threads (143 messages) from 1999-12 to 2002-01, with an observed opportunity of 0.8 hours/month, or $68/month, and 34 reply gaps over 48 h. Typical stalls are gas left unpathed [S13] and volumes not scheduled, which then do not reach payment [S3].

## How to use

1. Open one record for each change as soon as the email or call arrives.
2. Fill in every field. Write `unknown` where you do not have the answer, and name who you asked.
3. Update the scheduling system and spreadsheets, then check pathing [S1].
4. Send a confirmation to the requester.
5. Keep the record open until every check below passes.

Assumption: the team can keep these records in a shared spreadsheet or log that all schedulers can see.

## Form

| Field | What to enter |
|---|---|
| Date and time received | When the request or notice arrived. |
| Requester | Name and group of the person asking. |
| Change type | Monthly nomination, intraday nomination, revision, outage, shut-in, pathing, or deal volume correction. |
| Counterparty or operator | The outside company involved, if any. |
| Pipeline, point or meter | Where the gas is affected. |
| Deal reference | Sitara deal number or other reference [S15]. |
| Effective dates | First and last gas day affected. |
| Nominated volume | Current daily nomination, with units. |
| New volume | Requested volume, with units. Enter `0` if the deal is to be zeroed [S15]. |
| Flowed or actual volume | What has flowed, if known. Compare it with the nomination [S2]. |
| Pathing status | Pathed or not pathed, for each leg or pipeline [S1] [S13]. |
| Scheduled and visible for payment | Yes or no. Confirm the volume pulls into Unify [S3]. |
| Open dependency | Anything you are waiting for, such as a transport number [S6] or a counterparty reply [S4]. |
| Other teams affected | For example, Credit, if exposure is showing under a name [S8]. |
| Needed by | Date and time the change must be complete. |
| Owner | Scheduler responsible for closing the record. |
| Exception approval | Scheduler who approved anything unusual, and the reason. |
| Confirmation sent | Date, time and recipient. |
| Status | Open, waiting, escalated or closed. |

## Checks before closing

- [ ] Gas is pathed on every pipeline involved [S1].
- [ ] No unpathed gas remains for the month [S13].
- [ ] The volume is scheduled and appears in Unify for payment [S3].
- [ ] The nomination has been compared with actual flow, and any large difference has been raised [S2].
- [ ] Every deal on a correction list has been updated, not only some of them [S15].
- [ ] If a volume was taken to zero, the reason is noted, for example that actuals came in [S9].
- [ ] The confirmation has been sent.

## Exceptions and follow-up

- **No reply from a counterparty or operator:** log each voice and email attempt with its time [S5]. If there is still no reply by the "Needed by" time, escalate [S4]. Assumption: escalation goes to the desk lead.
- **Not enough gas to cover nominations:** record the shortfall and the options being considered, and get a scheduler's approval before changing the noms [S7].
- **Outage or event that may repeat:** open a follow-up for the next gas day [S10].
- **Request you sent that has not been looked at:** follow up and record the date [S12]. Assumption: follow up by the next business day, and sooner if the "Needed by" time requires it.

## Worked example

Taken from [S2]. Fields the quoted source does not give are marked `unknown`.

| Field | Entry |
|---|---|
| Date and time received | unknown |
| Requester | unknown |
| Change type | Revision (nomination does not match flow) |
| Counterparty or operator | unknown |
| Pipeline, point or meter | unknown |
| Deal reference | unknown |
| Effective dates | Since 1/28/99; end date unknown |
| Nominated volume | 1.000/day (429.000 total mmbtus) |
| New volume | unknown; scheduler to confirm |
| Flowed or actual volume | 11.692 |
| Pathing status | unknown |
| Scheduled and visible for payment | unknown |
| Open dependency | Confirmation of the correct nomination |
| Other teams affected | unknown |
| Needed by | unknown |
| Owner | Assumption: the scheduler who received the notice |
| Exception approval | Not yet given |
| Confirmation sent | Not yet sent |
| Status | Open |

## Sources
- [S1] farmer-d/logistics/102 "It doesn't look like it's been pathed for HPL and CHAN."
- [S2] farmer-d/logistics/1067 "It has had a nom of 1.000/day (429.000 total mmbtus) since 1/28/99 and has flowed only 11.692."
- [S3] farmer-d/logistics/1114 "I see that the volume has not been scheduled, so therefore it is not pulling into unify for me to pay."
- [S4] farmer-d/logistics/1530 "It is now 330 and Hilcorp has not responded."
- [S5] farmer-d/logistics/1532 "Well- I have officially NOT heard from Hilcorp after numerous voice and email messages."
- [S6] farmer-d/logistics/1539 "I am still waiting on a transport number from lori Allen in your shop, but I thought I would send the BV for December."
- [S7] farmer-d/logistics/1549 "We are having difficulty getting enough gas into Midcon to cover our Entex noms and I am just exploring my options."
- [S8] farmer-d/logistics/1969 "Credit is having a cow because they are showing exposure still under Cannon. Is there a way that we can get this done tomorrow?"
- [S9] farmer-d/logistics/2060 "It was taken to zero once the actuals came in."
- [S10] farmer-d/logistics/2108 "They said there is a chance they will have to do it again tomorrow."
- [S12] farmer-d/logistics/59 "Have you had a chance to look at this yet?"
- [S13] farmer-d/logistics/640 "I found unpathed gas for December."
- [S15] farmer-d/logistics/748 "Wanted to let you know that there are still two sitara deals that need to have the expected volume brought down to "0" of the list that I previously sent you."
