# Template: Position notice for real time and Enpower deal entry

Position notices to real time are entered as deals in Enpower, CAPS and Position Manager. The archive shows 56 threads (57 messages) from 2000-11 to 2002-01, 3.73 per month. The observed opportunity is 0.6 hours/month, $51/month (3.7333 occurrences/mo x 15 min x 60% automatable = 0.6 h/mo x $85/h). These figures are what the archive shows (4 mailboxes, 3,199 unique messages). They are a floor, not the company's total cost. Notices go wrong when the email and Enpower disagree [S8], when deal sheets or confirmations are missing [S1][S3], and when prices or volumes are corrected later [S9][S10]. Observed reply gaps: median 1.3 h, p90 742.5 h, 3 gaps over 48 h.

## How to use this template

1. Fill in one notice per position change. Use one row per deal line.
2. Enter the same values in Enpower. The email must match Enpower [S8].
3. Send the notice to real time. Keep the sent copy.
4. Run the checks at the bottom before you close the thread.

## Position notice form

| Field | Description | Why it is here |
|---|---|---|
| Date sent | Date and time of the notice | Lets the reader tell which notice is current |
| Flow dates | First and last flow date, for example 12/30/01 to 01/01/02 | Deal sheets for date ranges have gone missing [S3] |
| Position | Long or short | Notices communicate long and short positions |
| Book | Book name, for example ST-WBOM | Variances show up by book [S6][S11] |
| Counterparty | Name of the other party | Mismatches with counterparties cause position differences [S5] |
| Delivery point | Point, for example Mid Columbia | Position Manager can be off at a point [S5] |
| MW | Megawatts per hour | Core field of the notice |
| Hours | Hour ending range or on-peak/off-peak | Core field of the notice |
| Price | Price per unit with the currency unit | Wrong prices were corrected after entry [S9][S10] |
| Enpower deal number | Number once entered | Lets others find and correct the deal [S10] |
| Entered in | Enpower, CAPS, Position Manager (tick each) | The deal is entered in all three |
| Change note | If this replaces an earlier notice, state old and new values | Corrections have been sent by email only [S10] |

## Worked example

Based on the correction in [S10]. A price on a deal was fixed in the deal summary.

| Field | Value |
|---|---|
| Date sent | 07/23/01 |
| Flow dates | Assumption: 07/23/01 (the source names the deal summary date only) |
| Counterparty | El Paso Electric |
| Enpower deal number | 697528 |
| Price | $68 |
| Change note | Price changed from $4 to $68 on the new deal summary for 07/23/01 [S10] |

Leave the other fields blank unless the source supplies them.

## Checks before closing the thread

- [ ] The email values match Enpower exactly [S8].
- [ ] A confirmation has come back for each forward purchase. If not, ask for it [S1].
- [ ] A deal sheet exists for every flow date, including holiday ranges [S3].
- [ ] A daily report (DPR) was sent for the date. Ask if unsure [S2].
- [ ] Price in the notice matches the master file. Update the master file if it differs [S9].
- [ ] Imbalances between books, such as a missing ID-S from ST-WBOM to ST-CALI, are entered [S7].
- [ ] The amount appears under the right book in the Volume Management flash [S11].
- [ ] Bloomberg deals have been matched to Enpower deals. Send unmatched ones as a spreadsheet [S4].
- [ ] Position Manager agrees at each delivery point. Check for an offset from another entity [S5].
- [ ] No variance in the SAR for the book [S6].
- [ ] Deals that exist only to flatten a report are labelled as such [S14].
- [ ] Annuities added to reconcile with El Paso records are noted [S13].
- [ ] The CARP report matches the El Paso model exactly [S15].
- [ ] Epmicalpool deals are checked against reports. They have caused report problems [S12].

## Follow-up rule

Assumption: no policy for chasing is stated in the sources. If a confirmation, deal sheet or report is not back after the median observed reply gap of 1.3 h, ask again. Escalate after 48 h, because 3 gaps in these threads ran over 48 h.

## Sources
- [S1] giron-d/inbox/276 "I never received a confirmation of the May, June and July forward gas purchase"
- [S2] giron-d/sent/221 "Did you ever send out the DPR for Feb 13th?"
- [S3] williams-w3/inbox/122 "We are currently missing the deal sheet for 12/30/01 to 01/01/02."
- [S4] williams-w3/sent_items/273 "Please find attached an excel spreadsheet of Bloomberg deals I can't seem to match up with our deals in Enpower."
- [S5] williams-w3/sent_items/291 "We are off in position manager at Mid Columbia because of Enron Canada."
- [S6] williams-w3/sent_items/312 "We had a variance in the SAR for the West BOM Book on Friday night."
- [S7] williams-w3/sent_items/390 "We are missing an ID-S from ST-WBOM to ST-CALI for Saturday."
- [S8] williams-w3/sent_items/120 "it is imperative that any information included in an e-mail to Real Time corroborates with data entered into Enpower."
- [S9] williams-w3/sent_items/234 "It still is in the master file at 87.92."
- [S10] williams-w3/sent_items/366 "On the new deal summary for 07/23/01, I changed the El Paso Electric deal #697528 price from $4 to $68."
- [S11] williams-w3/sent_items/391 "Please make sure that the $44 is accounted for under ST-WBOM in the Volume Management flash."
- [S12] williams-w3/sent_items/88 "Epmicalpool deals continue to provide problems with reports."
- [S13] williams-w3/sent_items/133 "I have entered the following annuities to reconcile El Paso records and Enpower for 2000."
- [S14] williams-w3/sent_items/308 "I have added deals to Enpower to flatten the report, these deals are only necessary for the sake of the report."
- [S15] williams-w3/sent_items/340 "You will know you've done this correctly when the CARP report EXACTLY matches the El Paso model."
