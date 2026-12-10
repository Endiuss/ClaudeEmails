# SOP: West power real-time scheduling and settlement

Real-time schedulers enter deals in Enpower and CAPS, submit and correct ISO schedules, manage cuts and congestion revenue, and reconcile settlements. The archive shows 153 threads (160 messages) from 2001-06 to 2002-02, about 17.00 per month. The observed opportunity is 2.8 hours/month, $238/month (17 occurrences/mo x 25 min x 40% automatable = 2.8 h/mo x $85/h). These figures are observed in 4 mailboxes and are a floor, not the company's total cost. Reply gaps are a median of 1.1 h, but p90 is 742.5 h and 6 gaps exceed 48 h, so the steps below focus on the stalls [S1][S5][S10].

## Purpose

Give schedulers one fixed sequence for hourly entries, schedule changes, cut notices and next-day reconciliations. Each step carries a check for a stall seen in the archive.

## Scope

West power real-time scheduling: ISO schedule submission and finals, deal entry in Enpower and CAPS, congestion revenue, position and SAR checks, and settlement disputes. It does not cover gas scheduling beyond confirming that Gas daily prices are loaded [S3].

## Roles

- Real-time scheduler: runs the procedure. Most observed traffic comes from bill.williams@enron.com (137 messages).
- Other senders seen: albert.meyers@enron.com (7), jill.chatterton@enron.com (3), john.anderson@enron.com (2), marketopshourahead@caiso.com (2).
- Risk and settlements contacts: Assumption: named by desk; the facts do not name them [S11].

## Procedure

1. Confirm the deal sheet exists for every day, including holiday spans, before the shift starts [S2].
2. Confirm all schedules appear in the EPE schedule sheet. If any are missing, report it that day rather than letting it repeat [S4].
3. Enter deals in Enpower and CAPS. Match outside deals (for example Bloomberg) to Enpower entries the same day, and send unmatched ones in a spreadsheet [S12].
4. Check that Gas daily is loaded. If not, re-check periodically and send it when available [S3].
5. Submit ISO schedules and bids. If the ISO cannot read the bids, notify them at once and record the date it began [S7].
6. Download the HA and DA finals from the ISO. If the download fails, finals are not created, so flag it that day and check the following day too [S1][S5].
7. Check congestion management awards against your bids. If published prices do not match, raise it with the ISO and investigate your side as well [S6][S8].
8. Send position, schedule-change and cut notices in the same fixed format, with the hour, MW and price (for example "10 mws at $99.00" in HE 7) [S14].
9. Next day, reconcile the flash against your records for missing congestion revenue [S14].
10. Check position manager by location and look for variances in the SAR (for example West BOM Book) [S13][S15].
11. Check ISO true-up information has reached Risk, not just one month's variance [S11].
12. Watch ADS. Name who is covering it each shift [S9].
13. During disputes, log counterparty disputes by deal date and work them as a group [S10].

## Exceptions and escalation

- Finals not created or bids unreadable for more than a day: escalate to the ISO contact and your manager. Assumption: the facts do not name the escalation contact [S5][S7].
- Any reply gap over 48 h: send a follow-up. Six such gaps are observed.
- Many disputes at once (about 30 were seen for the 20th and 21st): treat as a batch and tell Risk [S10].

## Done-when

- Deal sheets, schedules, Gas daily and finals are confirmed for every day.
- Congestion awards and revenue match bids and the flash.
- Position and SAR variances are explained or escalated.
- Notices are sent in the standard format.
- No ISO or Risk item is left without a named owner.

## Sources
- [S1] williams-w3/inbox/102 "I was not able to download HA finals from the ISO and finals were not created."
- [S2] williams-w3/inbox/122 "We are currently missing the deal sheet for 12/30/01 to 01/01/02."
- [S3] williams-w3/inbox/50 "They do not have Gas daily loaded yet, I will check back periodically, if and when it becomes available I will send it."
- [S4] williams-w3/inbox/52 "For yet another day we seem to be having problems including all the schedules in our EPE schedule sheet."
- [S5] williams-w3/inbox/93 "Therefore, there were no DA or HA finals created for 1/27 or the 1/28."
- [S6] williams-w3/sent_items/117 "Basically, we were awarded mw's on a congestion management schedule and the published prices did not match our bids."
- [S7] williams-w3/sent_items/159 "The CISO is again having difficulties reading our bids. They have been working on this for a week."
- [S8] williams-w3/sent_items/169 "I would like to figure this out as soon as possible so that we can fix any problems that might exist on our end."
- [S9] williams-w3/sent_items/195 "Is anyone working on this - or staying up to date on ADS?"
- [S10] williams-w3/sent_items/226 "We have already received approximately 30 disputes filed by various counterparties regarding deals that flowed on the 20th and 21st."
- [S11] williams-w3/sent_items/266 "It looks as though the only ISO true-up information Risk received was regarding our July variance of $86,743."
- [S12] williams-w3/sent_items/273 "Please find attached an excel spreadsheet of Bloomberg deals I can't seem to match up with our deals in Enpower."
- [S13] williams-w3/sent_items/291 "We are off in position manager at Mid Columbia because of Enron Canada."
- [S14] williams-w3/sent_items/302 "We are missing the congestion revenue from HE 7 on Saturday morning (10 mws at $99.00) in the flash we received yesterday."
- [S15] williams-w3/sent_items/312 "We had a variance in the SAR for the West BOM Book on Friday night."
