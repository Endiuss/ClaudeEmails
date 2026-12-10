# SOP: Correcting deal price, term and booking errors on gas deal tickets

The email archive shows 106 threads (117 messages) about these corrections from 1999-12 to 2002-02, or 3.9259 per month, with an observed opportunity of 0.5 hours/month, $43/month. Delay is the bigger problem: the median reply gap is 15.9 h, the p90 is 431.2 h, and 16 gaps ran over 48 h. Typical stalls are an unanswered pricing question [S3] and a deal that is still not released [S1].

## Purpose

Find wrong deal data, confirm the correct value with the trader, fix it in Sitara and Tagg, and check that the fix reached the downstream step.

## Scope

Covers wrong prices, rates, counterparties, dates, points and duplicate entries on gas deal tickets.

Assumption: Contract changes and payment processing follow their own procedures and are covered here only where they block a correction.

## Roles

- **Requester:** the person who finds the mismatch. Owns the item until it is verified as fixed.
- **Trader:** confirms the correct value.
- **System editor:** makes the change in Sitara and Tagg.
- **Backup:** covers for the trader or system editor when either is away.

Assumption: Each desk names a backup for every trader and system editor, and one person with authority to approve corrections.

## Procedure

1. **Check for mismatches daily.** Compare deal tickets with confirmations and contract terms. Check price, rate, counterparty, dates, points and duplicates.
   - Assumption: A daily check is a proposed control. The sources do not show that one exists.
2. **Check the deal status.** Look up the deal in Sitara. Note whether it is released [S1] and whether it has come across to Unify Settlements. If it has not, check whether the contract has expired [S4].
3. **Set the deadline.** Record any payment or invoice date the correction affects [S7] [S14]. Work items with the nearest deadline first.
4. **Send one correction request to the trader.** Include:
   - Deal number
   - Counterparty and production month or flow dates
   - Field that is wrong
   - Old value (in the system)
   - Proposed new value and where it came from, such as the counterparty's price [S11]
   - Approver
   - Date and time an answer is needed, and why
5. **Ask for the value if you do not know it.** Name the deal and production month, and ask for the correct price [S9]. Do not guess.
6. **Follow up if there is no answer.** Assumption: Follow up by the end of the same business day, or sooner if a deadline falls that day. If the trader still does not answer, go to the backup. Do not keep calling one person [S2] [S3].
7. **Make the change.** The system editor updates Sitara and Tagg after the trader confirms. Record who confirmed and when.
8. **If the system will not accept the change,** send the system editor or system support the deal number, the field, the new value and what happened when you tried [S10].
9. **Confirm back to the requester.** The system editor reports that the change is made, without waiting to be asked [S5] [S12].
10. **Verify the result.** Reopen the deal in Sitara and Tagg. Check that it is released [S1], has come across to settlements [S4] and is no longer erroring on the bridge [S8]. If it still errors, keep the item open and return to step 8.

## Exceptions and escalation

| Situation | Action |
|---|---|
| Trader or editor has left or is out [S6] [S14] | Send the request to the backup, with the full details from step 4. |
| Change request arrives late in the day [S6] [S13] | Hand it to the backup or log it as first work for the next morning. Tell the requester which. |
| Payment or invoice is due [S7] [S14] | Mark the request urgent, state the due date in the subject line, and send it to the trader, backup and approver together. |
| Only one person can resolve it and they are away [S15] | Ask the approver to assign someone else. If waiting is the only option, record the expected return date and tell everyone affected by the deadline. |
| No answer after the backup has been tried | Escalate to the approver. |
| Contract may be expired [S4] | Confirm the contract status before editing the deal. |

## Done when

- [ ] The trader or backup has confirmed the correct value.
- [ ] Sitara and Tagg both show the new value.
- [ ] The old value, new value, approver and change date are recorded.
- [ ] The deal is released and has reached settlements.
- [ ] No bridge error remains for the deal.
- [ ] The requester has been told the change is made.

## Sources
- [S1] farmer-d/logistics/100 "I looked in Sitara and deal 70550 is still not released."
- [S2] farmer-d/logistics/110 "I have two outstanding pricing issues that I tried to resolve with Gary Lamphier, but didn't have any luck."
- [S3] farmer-d/logistics/111 "I've called Gary Lamphier, but no response and Client Services needs to get an answer."
- [S4] farmer-d/logistics/112 "Has contract expired? Unable to get deal to come across to Unify Settlements."
- [S5] farmer-d/logistics/1200 "Have you had a chance to change the pricing in the system?"
- [S6] farmer-d/logistics/1299 "I got a call on Friday evening about this deal being changed but you had already left."
- [S7] farmer-d/logistics/132 "Could you fix asap because payment is due on 25th."
- [S8] farmer-d/logistics/1323 "Keep an eye on the bridge - these are still erroring out."
- [S9] farmer-d/logistics/1381 "When you get a chance could you please let me know what the correct price is for May 2000 production."
- [S10] farmer-d/logistics/1497 "I have tried to change the counterparty, but I am not able."
- [S11] farmer-d/logistics/1519 "Hesco is showing a price of $2.85 for tne 29 & 30"
- [S12] farmer-d/logistics/16 "Will you let me know when this change has been made?"
- [S13] farmer-d/logistics/176 "I left early yesterday and this did not get done till this morning."
- [S14] farmer-d/logistics/177 "I think Daren is out for the remainder of the day and I need to send out my invoice this afternoon."
- [S15] farmer-d/logistics/2070 "We will need to wait until Janet gets back."
