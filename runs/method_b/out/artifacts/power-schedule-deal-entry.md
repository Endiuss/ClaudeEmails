# Checklist: Power schedule and deal entry with checkout

Use this each shift to enter power deals and schedules, handle cuts, tag, and check out with counterparties. In the email archive, this work shows up as 65 observed threads from 2001-06 to 2002-02 (7.22 per month), with an observed automation opportunity of 1.2 hours/month, or $102/month. Typical problems include deals built in one system but not another [S13] and schedules missing from the schedule sheet [S11].

Assumption: Each desk names a shift owner for this checklist and a person to escalate to.

## 1. Start of shift
- [ ] Confirm you have a deal sheet for every date you cover, including weekends and holidays. **Check:** list the dates and tick off each sheet. Request any missing sheet right away [S2].
- [ ] Review open items from the last shift, including mismatches, failed entries and deferred work. **Check:** each item has an owner and a next action.

## 2. Deal entry
- [ ] Enter each deal in every system that needs it. **Check:** a deal found in Caps must also be in Enpower [S13].
- [ ] Compare Enpower with the information given to Real Time. **Check:** write down each difference and resolve it or assign it [S14].
- [ ] For net schedules, state the counterparty, export name, MWs, and the in and out points in writing [S15]. **Check:** the person entering the deal confirms the same details back.

## 3. Schedule entry and schedule pull
- [ ] Run the schedule pull and confirm that excluded deal types, including ANNUITIES, do not appear [S10]. **Check:** filter the output by deal type.
- [ ] Compare the EPE schedule sheet in Excel against the source schedules [S12]. **Check:** every schedule is present [S11] and the values match. If any are wrong or missing, correct the sheet and report it.
- [ ] Verify Import IDs for each flow date [S9]. **Check:** match each ID to its deal before sending, and report any wrong ID with its date.

## 4. Tagging
- [ ] Confirm every schedule leg has its tag or ID, including weekend legs. **Check:** look for missing ID-S entries between each pair of points, such as ST-WBOM to ST-CALI [S7].
- [ ] Assumption: Record the tag reference next to the deal so checkout can trace it.

## 5. Cuts
- [ ] Enter each cut in the cuts database.
- [ ] **Check:** reopen the record and confirm it saved. If you get errors or are unsure it saved, do not treat it as entered [S8].
- [ ] If entry fails, send the cut details and error text to the escalation contact, and carry the item in the handoff until someone confirms it is recorded.

## 6. HA finals and reports
- [ ] Download HA finals from the ISO. **Check:** the download succeeded and the finals were created [S1].
- [ ] Run the reports that depend on HA finals. **Check:** no SQL errors, and the reports actually produced output [S5].
- [ ] If either step fails, report the date, the failed step and the error text to the escalation contact the same shift [S1][S5].

## 7. Checkout and mismatches
- [ ] Compare scheduling and deal systems deal by deal: presence, counterparty, points, MWs and dates [S13][S14]. **Check:** every difference is on a mismatch list. Assumption: this comparison is manual until an automatic one is built.
- [ ] Check position manager by location. **Check:** if a location is off, such as Mid Columbia, identify the counterparty causing it and follow up [S3].
- [ ] Check out with each counterparty. **Check:** each one is marked agreed, or open with the reason.
- [ ] Send outside parties the information they are waiting for. **Check:** confirm it was sent. For example, BPA needs it to close its accounting books and meet reliability performance measures [S4].

## 8. Follow-up and handoff
- [ ] Before deferring an item to tomorrow [S6], confirm that no deadline, flow date or outside party depends on it today. **Check:** write down the owner and when it will be done.
- [ ] Follow up on unanswered requests. Observed reply gaps in these threads were a median of 12.0 h and a p90 of 187.3 h. Assumption: chase by the next shift, and escalate if still unanswered after that.
- [ ] Hand off all open mismatches, missing deal sheets, missing tags, unconfirmed cuts and failed reports. **Check:** the incoming person acknowledges the list.

## Done when
- [ ] All deals and schedules are entered and match across systems.
- [ ] All tags are present and all cuts are confirmed as saved.
- [ ] HA finals and reports are created, or the failure has been escalated.
- [ ] Every counterparty checkout is agreed, or open with a named owner.

## Sources
- [S1] williams-w3/inbox/102 "I was not able to download HA finals from the ISO and finals were not created."
- [S2] williams-w3/inbox/122 "We are currently missing the deal sheet for 12/30/01 to 01/01/02."
- [S3] williams-w3/sent_items/291 "We are off in position manager at Mid Columbia because of Enron Canada."
- [S4] williams-w3/sent_items/357 "The group at BPA cannot close their accounting books and meet reliability performance measures without our information."
- [S5] williams-w3/sent_items/37 "We have had some problems recently with the creation of HA finals, with SQL errors, and as a result we have not been able to run reports."
- [S6] williams-w3/sent_items/384 "Perhaps it can wait till tomorrow."
- [S7] williams-w3/sent_items/390 "We are missing an ID-S from ST-WBOM to ST-CALI for Saturday."
- [S8] williams-w3/sent_items/69 "I attempted to enter this in the cuts database but got several errors and do not have confidence that this occurred."
- [S9] williams-w3/inbox/126 "Please note that for Wednesday 01/02/02, Import ID ENRJ_CISO_8000 is wrong."
- [S10] williams-w3/inbox/137 "I just tested the schedule pull again and found one more deal type we need to exclude - ANNUITIES."
- [S11] williams-w3/inbox/52 "For yet another day we seem to be having problems including all the schedules in our EPE schedule sheet."
- [S12] williams-w3/inbox/79 "Please note the following due to the past two days schedules have been wrong in the EPE Schedules in Excel:"
- [S13] williams-w3/sent_items/112 "The deal is built in Caps but not in enpower."
- [S14] williams-w3/sent_items/120 "Following are the discrepancies I see between Enpower and the information given to Real Time:"
- [S15] williams-w3/sent_items/182 "I told Bhavin the export -EPMI_CISO_SALSA- would be going to CERS and that it was effectively a net schedule(90 mws out at PV devers/90 mws in at PV devers)."
