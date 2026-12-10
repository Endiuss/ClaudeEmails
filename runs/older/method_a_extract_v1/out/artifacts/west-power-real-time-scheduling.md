# SOP: West power real-time scheduling, settlements and ISO reporting

The Portland real-time and settlements desk schedules power, enters deals in Enpower and CAPS, and sends daily reconciliation and settlement sheets. The archive shows 147 threads (156 messages) from 2001-06 to 2002-02, about 16.33 per month. The observed opportunity is 1.6 hours/month, $136/month. This is a floor, not the company's total cost. The same problems keep coming back: missing ISO finals, missing deal sheets and unmatched deals [S1][S2][S10]. This SOP standardizes how the desk checks and reports them.

## Purpose

Catch the failures that stall the daily schedule, ISO submission and settlement cycle, and report each one in a consistent notice. Observed reply gaps in these threads: median 2.3 h, p90 742.5 h, and 9 gaps over 48 h. Slow replies are the main risk.

## Scope

- Day-ahead (DA) and hour-ahead (HA) schedules and finals from the ISO.
- Deal entry and matching in Enpower and CAPS.
- Congestion, cuts and schedule-change notices.
- Daily reconciliation, flash and settlement sheets.

Out of scope: pricing and trading decisions.

## Roles

- Real-time/settlements scheduler (Portland desk): runs the steps below. Most observed traffic comes from bill.williams@enron.com (142 of the senders counted).
- Other senders seen: albert.meyers@enron.com (6), john.anderson@enron.com (3), cara.semperger@enron.com (1).
- ISO market operations: marketopshourahead@caiso.com (2).
- Assumption: a backup scheduler and an escalation owner exist. The facts do not name them. Fill in names before use.

## Procedure

1. Download the HA finals from the ISO. If the download fails, no finals are created [S1]. Record the failure and notify the ISO and your lead the same day.
2. Check that DA and HA finals exist for every day, including weekends. A missed download left no DA or HA finals for two consecutive days [S4].
3. If finals creation shows SQL errors, you cannot run reports [S15]. Report the error with the dates affected.
4. Confirm a deal sheet exists for every day, including holiday stretches. A deal sheet was missing for 12/30/01 to 01/01/02 [S2]. Request any missing sheet right away.
5. Confirm all schedules are included in the EPE schedule sheet. Repeat failures were reported day after day [S3]. Name the missing schedules in your notice.
6. Enter deals in Enpower and CAPS. Match Bloomberg and EOL trades against Enpower. Send unmatched deals as a spreadsheet [S10]. Volume from EOL trades has strained the process [S11].
7. Check positions. Differences can come from another desk, for example the Mid Columbia position mismatch caused by Enron Canada [S12]. State the cause and the desk involved.
8. On congestion management schedules, compare published prices to your bids. Awards have been made where published prices did not match bids [S5]. Check net MW purchased against what you expect [S7].
9. For ISO bid-reading problems, send the ISO a dated notice. One problem had run for a week [S6]. Escalate it at the Exceptions step below.
10. For dispatch questions, name the date and the units, then ask for a check of your theory [S8].
11. Check the daily flash against the congestion revenue you expect. State the hour, MW and price of anything missing [S13].
12. When a settlement variance affects revenue, state the amount and period [S9]. Ask in the notice what the correct fix is, so the next occurrence is handled the same way [S14].
13. Send each notice using the same fields: date, item, what is missing or different, impact, action requested, and reply-by time. Assumption: no template is defined in the facts, so this field list is a starting point.

## Exceptions and escalation

- No reply within 48 hours: resend and escalate to your lead. Nine gaps over 48 h are observed. Assumption: 48 hours is the trigger because that is the threshold the facts measure. It is not a stated policy.
- ISO bid-reading or finals problems lasting more than one day: escalate to the ISO and your lead [S6][S1].
- Unexplained revenue variance: send the amount and dates to settlements [S9].

## Done-when

- DA and HA finals exist for every scheduled day, or each gap has a logged notice [S1][S4].
- A deal sheet exists for every day [S2].
- All schedules appear in the EPE sheet [S3].
- Bloomberg and EOL deals match Enpower, or the unmatched list is sent [S10].
- Every notice has an owner and a reply-by time.

## Sources
- [S1] williams-w3/inbox/102 "I was not able to download HA finals from the ISO and finals were not created."
- [S2] williams-w3/inbox/122 "We are currently missing the deal sheet for 12/30/01 to 01/01/02."
- [S3] williams-w3/inbox/52 "For yet another day we seem to be having problems including all the schedules in our EPE schedule sheet."
- [S4] williams-w3/inbox/93 "Therefore, there were no DA or HA finals created for 1/27 or the 1/28."
- [S5] williams-w3/sent_items/117 "Basically, we were awarded mw's on a congestion management schedule and the published prices did not match our bids."
- [S6] williams-w3/sent_items/159 "The CISO is again having difficulties reading our bids. They have been working on this for a week."
- [S7] williams-w3/sent_items/165 "We only purchased 130 MW net during this time frame."
- [S8] williams-w3/sent_items/234 "Can we check this theory for the dispatch on September 4 for Harbgn_7_units?"
- [S9] williams-w3/sent_items/266 "This does not take into account the August variances totalling approx. $42,000 in revenue we did not receive throughout the month."
- [S10] williams-w3/sent_items/273 "Please find attached an excel spreadsheet of Bloomberg deals I can't seem to match up with our deals in Enpower."
- [S11] williams-w3/sent_items/275 "We have had significant difficulty integrating the increased volume of EOL trades into our current business practice."
- [S12] williams-w3/sent_items/291 "We are off in position manager at Mid Columbia because of Enron Canada."
- [S13] williams-w3/sent_items/302 "We are missing the congestion revenue from HE 7 on Saturday morning (10 mws at $99.00) in the flash we received yesterday."
- [S14] williams-w3/sent_items/312 "If this is not the correct to remedy the variance please advise me of what to do next time."
- [S15] williams-w3/sent_items/37 "We have had some problems recently with the creation of HA finals, with SQL errors, and as a result we have not been able to run reports."
