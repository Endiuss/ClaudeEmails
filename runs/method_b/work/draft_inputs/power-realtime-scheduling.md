# Facts for: Real-time power scheduling and deal entry (process_id: power-realtime-scheduling)
Artifact type to produce: checklist
Description: Power desk operators cover long and short positions, handle cuts and outages, enter and correct deals and schedules, and check out with counterparties according to desk instructions.
Automation idea: Consolidate desk instructions into one real-time shift checklist covering deal entry, tagging, hourly checkouts and cut handling, with automatic Enpower-to-schedule comparison.

## Measured by code (use these figures verbatim; do not compute new ones)
- Basis: All hours and dollars are what this archive directly shows: 4 mailboxes, 3199 unique messages, 1999-12 to 2002-03. They are not projected to the whole company, so they are a floor, not an estimate of total cost. Describe figures as observed, never as the company's total cost.
- Occurrences observed: 94 threads (100 messages), 2001-06 to 2002-02; 10.4444 per month
- Opportunity: 0.9 hours/month, $77/month
- Formula: 10.4444 occurrences/mo x 15 min x 35% automatable = 0.9 h/mo x $85/h = $77/mo
- Reply gaps in these threads: median 1.0 h, p90 742.5 h, 5 gaps over 48 h
- People who send most of this traffic: bill.williams@enron.com (90), albert.meyers@enron.com (6), megan.parker@enron.com (1), ryan.slinger@enron.com (1), kate.symes@enron.com (1)

## Sources (verbatim, verified by code; cite as [S1], [S2], ...)
- [S1] williams-w3/inbox/122 (stall) "We are currently missing the deal sheet for 12/30/01 to 01/01/02."
- [S2] williams-w3/inbox/52 (stall) "For yet another day we seem to be having problems including all the schedules in our EPE schedule sheet."
- [S3] williams-w3/sent_items/159 (stall) "The CISO is again having difficulties reading our bids. They have been working on this for a week."
- [S4] williams-w3/sent_items/273 (stall) "I was told in June to allow a two day grace period before the deals should be in Enpower and that did not occur."
- [S5] williams-w3/sent_items/291 (stall) "We are off in position manager at Mid Columbia because of Enron Canada."
- [S6] williams-w3/sent_items/37 (stall) "We have had some problems recently with the creation of HA finals, with SQL errors, and as a result we have not been able to run reports."
- [S7] williams-w3/sent_items/373 (stall) "We are short 14 mws at the Portland General System in position manager for Friday, July 20th."
- [S8] williams-w3/sent_items/61 (stall) "We are having a nightmare taking care of weekend cuts, particularly imports into California."
- [S9] williams-w3/sent_items/73 (stall) "I tried to get him to take out the schedule and he would not, so I suggested that we pull the tapes."
- [S10] williams-w3/inbox/125 (rework) "ENRJ_CISO_8000 has been corrected for the whole day."
- [S11] williams-w3/inbox/126 (rework) "Please note that for Wednesday 01/02/02, Import ID ENRJ_CISO_8000 is wrong."
- [S12] williams-w3/inbox/127 (rework) "Please be sure to reempliment the original schedule."
- [S13] williams-w3/inbox/137 (rework) "I just tested the schedule pull again and found one more deal type we need to exclude - ANNUITIES."
- [S14] williams-w3/inbox/79 (rework) "Lending is wrong in the EPE schedules (it is 75mw from PSCO instead of 50mw)."
- [S15] williams-w3/sent_items/120 (rework) "so it is imperative that any information included in an e-mail to Real Time corroborates with data entered into Enpower."
