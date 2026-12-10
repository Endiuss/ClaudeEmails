# Checklist: Real-time power scheduling and position management

This checklist exists because the West real-time desk's scheduling work shows repeated stalls. The archive shows 123 threads (131 messages) from 2000-03 to 2002-02, about 5.13 per month. Observed reply gaps have a median of 12.0 h and a p90 of 187.3 h, with 2 gaps over 48 h. The observed opportunity is 0.9 hours/month, or $77/month. These figures are what the archive directly shows, not the company's total cost. Typical stalls are missing instructions to dispatchers [S1], missing deal sheets [S2], and schedules that do not match between systems [S6].

## 1. Before the shift: deals and sheets
- [ ] Confirm a deal sheet exists for every delivery day, including holiday spans. Catches: "We are currently missing the deal sheet for 12/30/01 to 01/01/02." [S2]
- [ ] Confirm every schedule is included in the EPE schedule sheet. Catches: schedules missing from the sheet day after day. [S3]
- [ ] Confirm each transaction is scheduled correctly when it is entered. Catches: "This transaction has not been scheduled correctly." [S13]
- [ ] Confirm any ID-S (inter-scheduling-coordinator) trade needed for the weekend is entered, for example ST-WBOM to ST-CALI. Catches: "We are missing an ID-S from ST-WBOM to ST-CALI for Saturday." [S9]

## 2. Handoffs and instructions
- [ ] Name who tells the dispatchers the details, and confirm they were told. Catches: "Steve was supposed to let the dispatchers know all the details." [S1]
- [ ] Check that dispatch instructions arrived through ADR. If they did not, check the dispatched quantities. Catches: instructions not received through ADR and strange dispatched quantities. [S5]
- [ ] Before a weekend, assign who handles cuts, especially imports into California. Catches: weekend cuts becoming "a nightmare". [S12]
- [ ] Confirm the log-in card or access for each system works before the shift. Catches: an expired card that blocked log-in. [S11] Assumption: the desk has a named backup who can request access.

## 3. Hourly: Enpower, CAPS and transmission
- [ ] Compare Enpower and CAPS schedules for the hour. List each mismatch and who resolves it. Catches: Bloomberg deals that cannot be matched to Enpower deals. [S6]
- [ ] Check that the transmission schedule shows the current hour's quantity, not an earlier one. Catches: "SRP transmission still showed the 75 mw schedule from HE 13." [S4]
- [ ] Check position manager against the deals. Catches: "We are off in position manager at Mid Columbia because of Enron Canada." [S7]
- [ ] Check that the hour-ahead final schedules were created and reports can run. Catches: HA finals failing with SQL errors, so reports could not run. [S8]

## 4. Corrections
- [ ] When an import ID is wrong, send a correction that names the date and the ID. Example: "for Wednesday 01/02/02, Import ID ENRJ_CISO_8000 is wrong." [S15]
- [ ] Send a follow-up confirming the fix and its scope. Example: "ENRJ_CISO_8000 has been corrected for the whole day." [S14]
- [ ] If no reply arrives within 12.0 h (the observed median gap), chase it. Escalate any item still open after 48 h, since 2 observed gaps ran longer. Assumption: the 12 h and 48 h chase points are desk choices, not policies shown in the sources.

## 5. Transmission cost check
- [ ] Release or flow any reserved transmission. Catches: "We have recently paid PACE $57,000 for transmission in May that we reserved but did not flow." [S10]

## Done when
- [ ] Every mismatch from the hourly comparison has an owner or is resolved.
- [ ] No open correction is older than the chase point above.

## Sources
- [S1] williams-w3/inbox/103 "Steve was supposed to let the dispatchers know all the details."
- [S2] williams-w3/inbox/122 "We are currently missing the deal sheet for 12/30/01 to 01/01/02."
- [S3] williams-w3/inbox/52 "For yet another day we seem to be having problems including all the schedules in our EPE schedule sheet."
- [S4] williams-w3/sent_items/182 "SRP transmission still showed the 75 mw schedule from HE 13."
- [S5] williams-w3/sent_items/234 "In addition to not getting the instructions through ADR, it looks to me like we are getting dispatched for some strange quantities."
- [S6] williams-w3/sent_items/273 "Please find attached an excel spreadsheet of Bloomberg deals I can't seem to match up with our deals in Enpower."
- [S7] williams-w3/sent_items/291 "We are off in position manager at Mid Columbia because of Enron Canada."
- [S8] williams-w3/sent_items/37 "We have had some problems recently with the creation of HA finals, with SQL errors, and as a result we have not been able to run reports."
- [S9] williams-w3/sent_items/390 "We are missing an ID-S from ST-WBOM to ST-CALI for Saturday."
- [S10] williams-w3/sent_items/395 "We have recently paid PACE $57,000 for transmission in May that we reserved but did not flow."
- [S11] williams-w3/sent_items/469 "Unfortunately Brett's card appears to have expired this morning as we can no longer log in."
- [S12] williams-w3/sent_items/61 "We are having a nightmare taking care of weekend cuts, particularly imports into California."
- [S13] farmer-d/logistics/929 "This transaction has not been scheduled correctly."
- [S14] williams-w3/inbox/125 "ENRJ_CISO_8000 has been corrected for the whole day."
- [S15] williams-w3/inbox/126 "Please note that for Wednesday 01/02/02, Import ID ENRJ_CISO_8000 is wrong."
