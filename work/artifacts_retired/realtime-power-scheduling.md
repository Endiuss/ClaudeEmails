# Checklist: Real-time power scheduling and ISO settlement checkout

This checklist exists because the West power real-time desk repeatedly hit the same stalls: missing finals, schedule sheet gaps, bid and price mismatches, cut entry errors and settlement disputes. The archive observes 87 threads (92 messages) from 2001-06 to 2002-02, about 9.67 per month. The observed opportunity is 1.9 hours/month, $162/month (9.6667 occurrences/mo x 30 min x 40% automatable = 1.9 h/mo x $85/h). Reply gaps in these threads had a median of 9.4 h and a p90 of 62.6 h, with 2 gaps over 48 h. These are floor figures from 4 mailboxes, not the company's total cost. Example stall: "I was not able to download HA finals from the ISO and finals were not created." [S1]

Assumption: the "hourly" and "nightly" timing below is the proposed automation idea from the facts file, not a documented desk policy.

## Hourly checkout

### Schedules
- [ ] Confirm every schedule appears in the EPE schedule sheet. Catches: schedules left out of the sheet day after day. [S2]
- [ ] Check that the schedule-change log shows each change with its time and who made it. Catches: no one knowing who is tracking ADS. [S7]
- [ ] Check imports and Import IDs (for example ENRJ_CISO_8000) against the intended schedule for each hour. Catches: a wrong Import ID that needs a whole-day correction. [S14] [S15]

### Bids and awards
- [ ] Compare awarded MWs on any congestion management schedule with published prices and our bids. Catches: published prices that did not match bids. [S4]
- [ ] Check that CAISO is reading our bids without errors. If not, log the date it started and raise it the same day. Catches: a bid-reading problem that ran for a week. [S5]
- [ ] If a mismatch appears, start checking our own side right away. Catches: delay in finding problems on our end. [S6]

### Cuts
- [ ] Enter each cut in the cuts database, then confirm the entry saved without errors. Catches: entries that errored with no confidence they were recorded. [S13]
- [ ] Flag weekend cuts, especially imports into California, for a second look. Catches: weekend cut handling that overwhelmed the desk. [S12]

## Nightly checkout

### Finals
- [ ] Confirm DA and HA finals were downloaded from the ISO and created for the day. Catches: missing finals for a day or more. [S1] [S3]
- [ ] If HA finals creation fails (for example with SQL errors), report it and note which reports could not run. Catches: reports blocked by failed finals. [S11]
- [ ] Before the weekend, confirm both days have finals, not just the first. Catches: finals missing for consecutive days (1/27 and 1/28). [S3]

### Congestion revenue and settlement
- [ ] Compare congestion revenue in the daily flash with the hours and MWs we ran. Catches: revenue missing from the flash, such as HE 7 on a Saturday (10 mws at $99.00). [S10]
- [ ] Confirm Risk has received all ISO true-up information, not only part of it. Catches: Risk seeing only one month's variance ($86,743 for July). [S9]
- [ ] Check for counterparty disputes on deals that flowed in the last few days and send them to the owner. Catches: disputes piling up (about 30 for the 20th and 21st). [S8]

### Close the day
- [ ] Log any correction sent to a counterparty or ISO, with the date range it covers. Catches: corrections that are not traceable later. [S14]
- [ ] Follow up on any open question with no reply after 24 hours. Assumption: 24 hours is a proposed trigger, since observed gaps ran to a median of 9.4 h and a p90 of 62.6 h.

## Done when
- Every hour has a schedule entry and no open mismatch.
- DA and HA finals exist for the day.
- Congestion revenue in the flash matches our runs.
- Every cut is saved and logged.
- Open issues are logged with an owner.

## Sources
- [S1] williams-w3/inbox/102 "I was not able to download HA finals from the ISO and finals were not created."
- [S2] williams-w3/inbox/52 "For yet another day we seem to be having problems including all the schedules in our EPE schedule sheet."
- [S3] williams-w3/inbox/93 "Therefore, there were no DA or HA finals created for 1/27 or the 1/28."
- [S4] williams-w3/sent_items/117 "Basically, we were awarded mw's on a congestion management schedule and the published prices did not match our bids."
- [S5] williams-w3/sent_items/159 "The CISO is again having difficulties reading our bids. They have been working on this for a week."
- [S6] williams-w3/sent_items/169 "I would like to figure this out as soon as possible so that we can fix any problems that might exist on our end."
- [S7] williams-w3/sent_items/195 "Is anyone working on this - or staying up to date on ADS?"
- [S8] williams-w3/sent_items/226 "We have already received approximately 30 disputes filed by various counterparties regarding deals that flowed on the 20th and 21st."
- [S9] williams-w3/sent_items/266 "It looks as though the only ISO true-up information Risk received was regarding our July variance of $86,743."
- [S10] williams-w3/sent_items/302 "We are missing the congestion revenue from HE 7 on Saturday morning (10 mws at $99.00) in the flash we received yesterday."
- [S11] williams-w3/sent_items/37 "We have had some problems recently with the creation of HA finals, with SQL errors, and as a result we have not been able to run reports."
- [S12] williams-w3/sent_items/61 "We are having a nightmare taking care of weekend cuts, particularly imports into California."
- [S13] williams-w3/sent_items/69 "I attempted to enter this in the cuts database but got several errors and do not have confidence that this occurred."
- [S14] williams-w3/inbox/125 "ENRJ_CISO_8000 has been corrected for the whole day."
- [S15] williams-w3/inbox/126 "Please note that for Wednesday 01/02/02, Import ID ENRJ_CISO_8000 is wrong."
