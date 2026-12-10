# Checklist: Real-time power scheduling and deal entry

This checklist puts desk instructions for deal entry, schedule checks, checkouts and cut handling into one shift list. The archive shows 94 threads from 2001-06 to 2002-02, an observed opportunity of 0.9 hours/month ($77/month), with problems such as missing deal sheets [S1] and incomplete schedule sheets [S2]. These are observed figures from the archive, not the company's total cost.

Assumption: The desk works in shifts, and the person on shift owns each item below unless the desk assigns someone else.

## Start of shift

- [ ] Confirm that you have the deal sheet for every date you will cover, including weekends and holidays [S1]. **Check:** each date has a sheet. If one is missing, request it before scheduling that date.
- [ ] Read the day's desk instructions and note any wrong or changed schedule IDs [S11]. **Check:** each noted ID is marked as corrected or still open [S10].
- [ ] Look for any instruction to restore an original schedule [S12]. **Check:** the schedule in place matches the original.

## Deal entry

- [ ] Enter deals in Enpower. Make sure anything sent to Real Time by e-mail matches the Enpower entry [S15]. **Check:** compare the e-mail with the Enpower record field by field.
- [ ] Check that deals are in Enpower when they are due [S4]. **Check:** list any deal agreed but not yet entered and follow up with its owner. Assumption: the desk confirms the current entry deadline or grace period, because [S4] only reports what was said in June.

## Schedule and position check

- [ ] Compare Enpower with the schedule sheet and confirm that all schedules are included [S2]. **Check:** every Enpower deal for the day appears on the sheet. Assumption: this comparison is manual until an automatic one exists.
- [ ] Confirm the source and MW on each schedule line [S14]. **Check:** MW and counterparty match the Enpower deal.
- [ ] After pulling schedules, look for deal types that should be excluded, such as annuities [S13]. **Check:** no excluded deal type appears in the pull.
- [ ] Review position manager for long or short positions at each point [S7]. **Check:** every short or long position is covered or explained.
- [ ] If position manager is off, trace which counterparty or entity's deals cause the difference [S5]. **Check:** the difference is tied to specific deals and reported to whoever can correct them.

## Bids, tagging and hourly checkouts

- [ ] Confirm that the CISO can read the submitted bids [S3]. **Check:** if the CISO reports a reading problem, record the date and escalate. Do not assume it will clear on its own.
- [ ] Tag schedules and confirm that each tag matches its schedule. Assumption: the sources do not describe the tagging steps, so follow current desk instructions.
- [ ] Check out each hour with counterparties. Assumption: the checkout timing and method follow current desk instructions.
- [ ] If a counterparty will not remove a disputed schedule, ask for the recorded calls to be pulled [S9]. **Check:** note the hour, schedule, counterparty and what each side said.

## Cuts and outages

- [ ] Log each cut as it arrives, and give weekend cuts and imports into California extra attention [S8]. **Check:** every cut has a replacement or covering action recorded, or is listed as open.
- [ ] After a cut or outage, recheck the position and update Enpower and the schedule sheet. **Check:** the two agree [S15].

## End of shift

- [ ] Confirm that HA finals were created and reports can run [S6]. **Check:** if you see SQL errors, record the message and escalate. Note which reports are missing.
- [ ] Hand over open items: missing deal sheets [S1], wrong schedule IDs [S11], unresolved position differences [S5] and open cuts [S8]. **Check:** the next shift has each item with its current status.

## Sources
- [S1] williams-w3/inbox/122 "We are currently missing the deal sheet for 12/30/01 to 01/01/02."
- [S2] williams-w3/inbox/52 "For yet another day we seem to be having problems including all the schedules in our EPE schedule sheet."
- [S3] williams-w3/sent_items/159 "The CISO is again having difficulties reading our bids. They have been working on this for a week."
- [S4] williams-w3/sent_items/273 "I was told in June to allow a two day grace period before the deals should be in Enpower and that did not occur."
- [S5] williams-w3/sent_items/291 "We are off in position manager at Mid Columbia because of Enron Canada."
- [S6] williams-w3/sent_items/37 "We have had some problems recently with the creation of HA finals, with SQL errors, and as a result we have not been able to run reports."
- [S7] williams-w3/sent_items/373 "We are short 14 mws at the Portland General System in position manager for Friday, July 20th."
- [S8] williams-w3/sent_items/61 "We are having a nightmare taking care of weekend cuts, particularly imports into California."
- [S9] williams-w3/sent_items/73 "I tried to get him to take out the schedule and he would not, so I suggested that we pull the tapes."
- [S10] williams-w3/inbox/125 "ENRJ_CISO_8000 has been corrected for the whole day."
- [S11] williams-w3/inbox/126 "Please note that for Wednesday 01/02/02, Import ID ENRJ_CISO_8000 is wrong."
- [S12] williams-w3/inbox/127 "Please be sure to reempliment the original schedule."
- [S13] williams-w3/inbox/137 "I just tested the schedule pull again and found one more deal type we need to exclude - ANNUITIES."
- [S14] williams-w3/inbox/79 "Lending is wrong in the EPE schedules (it is 75mw from PSCO instead of 50mw)."
- [S15] williams-w3/sent_items/120 "so it is imperative that any information included in an e-mail to Real Time corroborates with data entered into Enpower."
