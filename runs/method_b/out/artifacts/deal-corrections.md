# Template: Deal Entry and Price Correction Request (Sitara / Tagg)

Deals booked with the wrong price or rate stall while staff chase fixes by email, for example "Have you had a chance to change the pricing in the system?" [S2], sometimes with payment deadlines at stake [S4]. The archive shows 107 observed threads (116 messages) from 2000-03 to 2002-02, or 4.46 per month, with an observed opportunity of 0.6 hours/month, $51/month. Use this form so each request carries what is needed to find, apply and confirm the correction.

## How to use

1. Fill in one form per deal and per field to be corrected. For a batch, repeat the table row for each deal [S6].
2. Look up the deal in Sitara or Tagg and copy the current value exactly. If you cannot find the deal, write "NOT FOUND" and list where you looked [S1].
3. Send the form to the person who can make the change. Assumption: your team names this correction owner, since the facts do not define the role.
4. If payment or invoicing depends on the fix, state the deadline in the form and the subject line [S4] [S8].
5. Keep the request open until you have checked the new value in the system.

## Subject line

`Deal correction: {deal number} - {field} - needed by {date/time}`

## Correction request form

| Field | What to enter |
|---|---|
| Requester | Your name |
| Correction owner | Person asked to make the change |
| System | Sitara, Tagg, or both |
| Deal number | The deal ID. If missing, write "NOT FOUND" and give counterparty, entity (e.g. ENA, HPL) and flow date [S1] |
| Counterparty and contact | Company, and the trader's name if known. If unknown, mark it as an open question [S13] |
| Location / price index | Meter, point or index code affected [S5] [S15] |
| Flow date(s) or production month | Every date affected [S7] |
| Field to correct | Price, rate, volume, counterparty or terms |
| Old value (in system now) | Copy exactly as shown |
| New value (should be) | The correct value |
| Evidence | Deal ticket, draft, confirmation or email supporting the new value |
| Blocker | For example: deal ticket is protected [S3], waiting for all deal tickets to appear in Sitara [S14], or no known way to trace the deal [S9] |
| Number of deals affected | Count. For large batches, ask the owner how to handle them before zeroing out deals one by one [S10] |
| Related errors | Any PMAs or other errors this fix should clear [S6] [S12] |
| Deadline and reason | Date and time, and what depends on it (e.g. payment due) [S4] [S8] |
| Status | Open / Blocked / Applied / Verified |
| Applied by and date | Filled in by the correction owner |
| Verified by and date | Filled in by the requester after checking the system |

## Worked example

Taken from a source about a wrong index price [S5]. Items in braces were not given in the source.

| Field | Entry |
|---|---|
| Requester | {your name} |
| Correction owner | {name} |
| System | {Sitara / Tagg} |
| Deal number | {deal number} |
| Location / price index | WAHA.WTX.IF.M.I.. |
| Flow date(s) or production month | 5/00 production |
| Field to correct | Price |
| Old value (in system now) | {price the system is pulling} |
| New value (should be) | {correct price} |
| Evidence | {attach support} |
| Deadline and reason | {date/time and reason} |
| Status | Open |

## Follow-up and escalation

- [ ] Owner replies to confirm receipt and gives an expected time. Assumption: observed reply gaps were a median 4.4 h and p90 25.0 h, so follow up sooner than that when a deadline is close.
- [ ] If there is no reply and the deadline is at risk, follow up and ask directly whether the change has been made [S2] [S8].
- [ ] If the ticket is protected or you cannot edit it, set Status to Blocked and ask the owner who can make the change [S3].
- [ ] If rates are missing or wrong on transport usage tickets, list every affected ticket in one request [S11].
- [ ] If a rate was changed at some locations but not others, list the locations still wrong [S15].

## Done when

- [ ] The new value shows in each system named on the form.
- [ ] Every deal, date and location listed has been checked.
- [ ] The requester has been told the change is made [S8].
- [ ] Status is set to Verified.

## Sources
- [S1] farmer-d/logistics/117 "I don't have see a sales draft under ENA or HPL for 05/01 sales to D&H, nor do I see any 05/01 sales deal under SA-70120."
- [S2] farmer-d/logistics/1200 "Have you had a chance to change the pricing in the system?"
- [S3] farmer-d/logistics/1204 "how do I correct this since the deal ticket is protected???"
- [S4] farmer-d/logistics/132 "Could you fix asap because payment is due on 25th."
- [S5] farmer-d/logistics/1381 "I believe the system is pulling in the wrong price for WAHA.WTX.IF.M.I.. for 5/00 production."
- [S6] farmer-d/logistics/1497 "I need some assistance getting these deals corrected in the system for the weekend, so that I can get my errors clear."
- [S7] farmer-d/logistics/1507 "Daren would you look at the price for 29 and 30th of March 2000 ."
- [S8] farmer-d/logistics/16 "Will you let me know when this change has been made? I need to get some payments finaled by 3pm tomorrow."
- [S9] farmer-d/logistics/30 "I can follow the ENA deals in path Manager, but I am having a hard time with the HPLC deals."
- [S10] farmer-d/logistics/4 "Even though it is better to zero out deals we(VM) wouldn't want to go in and zero out 2000 deals."
- [S11] farmer-d/logistics/867 "Right now we have not entered in or corrected rates in their transport usage tickets."
- [S12] farmer-d/logistics/874 "I have a lot of PMA's for 1999 related to rates missing or incorrect."
- [S13] farmer-d/logistics/904 "Can you tell me the trader's name at Amoco that the deal was done with?"
- [S14] giron-d/inbox/395 "Bonnie said that we needed to wait until she could see all of the deal tickets in Sitara."
- [S15] giron-d/sent/508 "The rate at some locations has not been changed in Sitara."
