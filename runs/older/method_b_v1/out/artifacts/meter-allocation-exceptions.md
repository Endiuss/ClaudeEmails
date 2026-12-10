# SOP: Resolving unallocated flow and meter allocation exceptions

Gas can flow at a meter with no deal to allocate it to [S6][S7], and a customer may end up calling to ask for an invoice [S4]. The email archive shows 63 observed threads (75 messages) from 1999-12 to 2001-07, with an observed opportunity of 0.7 hours/month, or $60/month. Replies in these threads had an observed median gap of 19.8 h and a p90 of 147.8 h, with 11 gaps over 48 h.

## Purpose

Get every metered volume onto the correct deal or contract, with a named owner and a recorded next action for each open item.

## Scope

Use this SOP when you find any of the following:

- Flow at a meter with no deal [S6][S10]
- Days within a month that have no deal [S15]
- Volumes sitting on the Strangers Agreement [S1][S11]
- More than one deal that could take the same volume [S8]
- A feedback error on a meter [S9][S12]
- A deal or item that one person expects but another cannot see [S5]

## Roles

- **Volume management analyst:** finds the exception, logs it, chases it and confirms the fix.
- **Desk owner:** assigns the volume to a deal, creates or corrects the deal, or states why it cannot be done yet.
- **Escalation contact:** steps in when the desk owner does not reply or the fix is blocked. Assumption: this is the desk owner's manager.

## Procedure

1. **List the exceptions each working day.** Include metered flow with no matching deal, volumes on the Strangers Agreement and open feedback errors [S7][S9][S11]. Assumption: a daily review is practical with the data available.
2. **Record each exception on its own line.** Capture:
   - Meter number
   - Flow dates or production month
   - Volume
   - Exception type
   - Deal or contract currently allocated, if any
   - Desk owner
   - Date first asked
   - Next action and its due date
3. **State the exact days affected.** Say whether it is the whole month [S1], part of the month [S3] or specific days [S15].
4. **Check what is already there before asking.**
   - Check whether a deal exists in Sitarra [S10].
   - If there are two or more deals at the meter for the same day, list each one and ask which takes the volume [S8].
   - If a colleague cannot see an item you can see, send them the meter, dates and deal details, and log the visibility problem [S5].
5. **Do not treat the Strangers Agreement as resolved.** Keep the line open until the desk owner confirms where the volume belongs [S1][S11].
6. **Assign the line to one desk owner and send the request.** Assumption: you keep a meter-to-desk list. If the owner is unknown, ask the desk to name one.

   > Subject: Meter {meter number}: {exception type} for {dates}
   >
   > There is flow of {volume} at meter {meter number} for {dates}. {What is wrong: no deal / on Strangers Agreement / multiple deals / feedback error}.
   > Please assign a deal or tell me what is blocking it, by {due date}.

7. **Chase on the due date.** Reply on the same thread, restate the meter and dates, and ask for status [S3][S13]. Assumption: the due date is one working day after the request.
8. **Record blockers with a follow-up date.** For example, if a deal has to be renegotiated, note who is doing it and when the next answer is expected [S2]. Chase on that date.
9. **Confirm the fix.** After the desk replies, check that the volume is allocated to the stated deal for every affected day [S15]. For feedback errors, check that the item has cleared from the feedback error report [S9][S12].
10. **Close the line.** Record the deal used, who confirmed it and the date.

## Exceptions and escalation

| Situation | Action |
|---|---|
| No reply after the follow-up | Send to the escalation contact with the original thread. Assumption: escalate once an item has had no reply for 48 h. |
| Customer is asking for an invoice [S4] | Mark the line urgent and escalate the same day. Tell the desk owner that the customer is waiting. |
| Deal must be renegotiated [S2] | Keep the line open, record the expected reply date and chase on it. |
| Unsure whether the Strangers Agreement is correct [S11] | Ask the desk owner to confirm in writing. Do not carry the earlier treatment forward without confirmation. |
| Same meter has flow again in a later month [S14] | Check for an earlier line on that meter and include its outcome in the new request. |

## Done when

- [ ] Every affected day has a deal or contract allocated.
- [ ] No volume for the item remains on the Strangers Agreement unless the desk owner has confirmed that is correct.
- [ ] Any related feedback error has cleared.
- [ ] The desk owner's confirmation is saved with the line.
- [ ] Any pending customer invoice request has been passed to whoever invoices.

## Sources

- [S1] farmer-d/logistics/1009 "The above mentioned meter is on stranger's for the entire month of Jan. 2000."
- [S2] farmer-d/logistics/1152 "I spoke w/Daren and he apprised that he e-mailed Craig and that Craig has to re-negotiate the deal and Daren will respond to me on Tuesday next week."
- [S3] farmer-d/logistics/1156 "Have you anything about 98-6725 for 1/2000 production for the 1st 20 days of the month yet?"
- [S4] farmer-d/logistics/1246 "Customer has already called twice asking us to invoice them for this."
- [S5] farmer-d/logistics/127 "Yes, this is the Blue Dolphin but I dont know why shes not able to see it."
- [S6] farmer-d/logistics/1286 "During the month of June there is flow at meter 6347, but there is no deal."
- [S7] farmer-d/logistics/1308 "I have flow at meter 989602 for July without a deal to allocate to."
- [S8] farmer-d/logistics/1347 "There are two purchases at the above referenced meter for the 28th of Oct., 1999."
- [S9] farmer-d/logistics/1351 "We are trying to clear the feedback error report."
- [S10] farmer-d/logistics/137 "We had flow of 76 for the month of April but no deal came across in Sitarra."
- [S11] farmer-d/logistics/1374 "Previously, these volumes have been placed on the Strangers Agreement, but, I don't know that that is correct."
- [S12] farmer-d/logistics/1456 "I need some help with meter 5892 for September 00 due to a feedback error."
- [S13] farmer-d/logistics/1485 "What is the status of meter 6387?"
- [S14] farmer-d/logistics/1506 "Just to let you know, ther is flow for November at meter 5192."
- [S15] farmer-d/logistics/1512 "There is no deal for these days."
