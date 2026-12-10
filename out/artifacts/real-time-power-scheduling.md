# SOP: Real-time power scheduling and settlement shift

This SOP covers West power real-time desk work: schedules, CAPS and Enpower deal entry, ISO and congestion settlement, position notices and hourly checkouts. The archive observes 145 threads (152 messages) from 2001-06 to 2002-02, about 16.11 per month. The observed opportunity is 4.0 hours/month, $340/month (16.1111 occurrences/mo x 30 min x 50% automatable = 4.0 h/mo x $85/h). These figures are observed in 4 mailboxes and are a floor, not the company's total cost. Threads stall on missing ISO finals, incomplete schedule sheets and unmatched deals [S1][S3][S11]. Reply gaps have a median of 2.3 h, but p90 is 742.5 h and 6 gaps exceed 48 h.

## Purpose

Run each shift the same way. Catch missing finals, schedules and deals early, and report variances the same day.

## Scope

Real-time and day-ahead schedule handling, deal entry in Enpower/CAPS, ISO and congestion settlement checks, position notices, hourly checkouts and daily reconciliation. Assumption: the shift follows the order below, because the facts do not give a fixed timetable.

## Roles

- Real-time scheduler: owns steps 1 to 5. In the archive, bill.williams@enron.com sends most of this traffic (131 messages).
- Settlements and Risk contacts: receive true-up and variance information (step 8) [S10].
- ISO contacts (for example marketopshourahead@caiso.com): receive bid and award questions (step 6).
- Assumption: backup coverage is assigned by the desk lead. The facts name no one.

## Procedure

1. Confirm the HA finals and DA finals were created. If the ISO download failed or finals were not created, tell the team and the ISO the same day [S1][S4].
2. Check that HA final creation did not hit SQL errors. If it did, report it before reports are run, because reports cannot run without the finals [S15].
3. Confirm every schedule is in the EPE schedule sheet. If any are missing, list which ones and chase them now [S3].
4. Confirm a deal sheet exists for every day, including holiday and weekend spans. Request any missing sheet, for example 12/30/01 to 01/01/02 [S2].
5. Enter deals in Enpower/CAPS. Match outside deals (for example Bloomberg) to Enpower. Send unmatched deals in a spreadsheet to the owner [S11].
6. Check congestion awards against bids. If published prices do not match your bids, or the ISO cannot read your bids, send the ISO the specifics. Check the issue on your side too [S5][S6][S7].
7. Check the flash for missing congestion revenue by hour, with MW and price. Raise any gap [S13].
8. Reconcile positions daily. Compare position manager and the SAR for variances, and name the book and point, for example Mid Columbia or the West BOM Book [S12][S14].
9. Send ISO true-up and variance amounts to Risk, and confirm Risk has all of them [S10].
10. Check ADS. Name one person who is staying current on it for the shift [S8].
11. After any flow problem, check counterparty disputes. Log them against the affected dates [S9].

## Exceptions and escalation

- No reply within 2.3 h (the observed median gap): follow up once. Assumption: the desk lead is the next escalation point.
- No reply after 48 h: escalate. The archive shows 6 gaps over 48 h.
- A problem lasting several days, such as the ISO bid-reading difficulty that ran for a week, goes to a named owner on day one [S6].
- Many counterparty disputes at once (about 30 after the 20th and 21st) means a flow problem went unreported. Review steps 1 to 5 for those dates [S9].

## Done-when

- HA and DA finals exist for every day, and reports have run [S4][S15].
- All schedules and deal sheets are present [S2][S3].
- Outside deals match Enpower, and congestion revenue and awards agree with the flash and bids [S5][S11][S13].
- Position variances are explained, and Risk has the true-up information [S10][S14].

## Sources
- [S1] williams-w3/inbox/102 "I was not able to download HA finals from the ISO and finals were not created."
- [S2] williams-w3/inbox/122 "We are currently missing the deal sheet for 12/30/01 to 01/01/02."
- [S3] williams-w3/inbox/52 "For yet another day we seem to be having problems including all the schedules in our EPE schedule sheet."
- [S4] williams-w3/inbox/93 "Therefore, there were no DA or HA finals created for 1/27 or the 1/28."
- [S5] williams-w3/sent_items/117 "Basically, we were awarded mw's on a congestion management schedule and the published prices did not match our bids."
- [S6] williams-w3/sent_items/159 "The CISO is again having difficulties reading our bids. They have been working on this for a week."
- [S7] williams-w3/sent_items/169 "I would like to figure this out as soon as possible so that we can fix any problems that might exist on our end."
- [S8] williams-w3/sent_items/195 "Is anyone working on this - or staying up to date on ADS?"
- [S9] williams-w3/sent_items/226 "We have already received approximately 30 disputes filed by various counterparties regarding deals that flowed on the 20th and 21st."
- [S10] williams-w3/sent_items/266 "It looks as though the only ISO true-up information Risk received was regarding our July variance of $86,743."
- [S11] williams-w3/sent_items/273 "Please find attached an excel spreadsheet of Bloomberg deals I can't seem to match up with our deals in Enpower."
- [S12] williams-w3/sent_items/291 "We are off in position manager at Mid Columbia because of Enron Canada."
- [S13] williams-w3/sent_items/302 "We are missing the congestion revenue from HE 7 on Saturday morning (10 mws at $99.00) in the flash we received yesterday."
- [S14] williams-w3/sent_items/312 "We had a variance in the SAR for the West BOM Book on Friday night."
- [S15] williams-w3/sent_items/37 "We have had some problems recently with the creation of HA finals, with SQL errors, and as a result we have not been able to run reports."
