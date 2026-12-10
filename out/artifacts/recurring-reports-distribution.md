# Template: Recurring report run sheet and distribution record

Analysts compile and send recurring daily, weekly and monthly reports and ad hoc data pulls by hand. The archive shows 45 threads (47 messages) from 1999-12 to 2002-03, about 1.61 per month. The observed opportunity is 0.8 hours/month, $68/month (1.6071 occurrences/mo x 45 min x 70% automatable x $85/h). These figures cover 4 mailboxes and 3,199 unique messages. They are a floor, not the company's total cost. Reports stall waiting on inputs [S1][S3], get skipped [S2], and get re-sent because the file was wrong [S6][S7]. Reply gaps in these threads were a median of 3.9 h and p90 of 5.9 h, with none over 48 h. This form records each report once so those problems show up before the send.

## How to use
Fill one copy per report, per period. Keep it with the report file. Complete it before you send.

## Report definition (fill once, reuse each period)

| Field | Description |
|---|---|
| Report name | Name people use for it. |
| Frequency | Daily, weekly, monthly or ad hoc. |
| Period covered | The month, week or day this run covers. Check it against the last run so no period is skipped [S2]. |
| Owner | Analyst who builds and sends it. |
| Backup | Person who runs it if the owner is out. Assumption: the facts do not name backups, so each desk assigns one. |
| Requester / audience | Who asked for it and who receives it. |
| Distribution list | Every recipient, named. Add anyone who must get a copy, such as a named colleague [S10]. |
| Source and input owner | Where each input comes from and who supplies it. Note if a report can be generated from a system instead of rebuilt by hand [S9]. |
| Format | File type and layout. Print a copy to check it [S7]. |
| Change contact | Who tells you when upstream facts change, so the report reflects it [S13]. |

## Run checklist (fill each period)

| Field | Description |
|---|---|
| Inputs due | Each input and its expected date. |
| Inputs received | Mark each as received or still waiting. Say which are missing, not only "some" [S3]. |
| Waiting on | Who you are waiting for and what you told them, such as "will send when the e-mail arrives" [S1][S5]. |
| Check-back time | When you will look again. Set one when data is not loaded yet [S5]. |
| Previous period done? | Yes or no. If a past period was missed or revised late, do it first [S2]. |
| Correct version? | Confirm the right file for the right counterparty or customer before sending [S6]. |
| Header and disclaimer | Confirm both show on screen and when printed [S7]. |
| Reviewer | Person who looks it over carefully before it goes out [S11]. |
| Sent date and to whom | Date, time and recipients. |

## Ad hoc data pull request (fill when someone asks)

| Field | Description |
|---|---|
| Question being answered | State what the requester needs the data for. |
| Scope filters | What to include or exclude, such as buys or desk-to-desk deals [S14]. Confirm the filters give the requester what they need. |
| Needed by | Date and reason, such as a presentation to managers [S4]. |
| Purpose line for recipients | One sentence on why they are receiving it [S15]. |

## Worked example

Source [S12] shows a manager asking: "I need you to update this for March." Source [S2] shows the failure this form guards against: a revised February 2001 report went out so late that the March 2001 report was missed.

| Field | Entry |
|---|---|
| Report name | Monthly report update (as in [S12]) |
| Frequency | Monthly |
| Period covered | March |
| Owner | Analyst who received the request |
| Requester / audience | Manager who sent the request |
| Previous period done? | Check the prior month is finished before starting March [S2]. |
| Inputs received | List each input. If one is missing, record who you are waiting on and when you will check back [S1][S5]. |
| Reviewer | A second person reads it before it is sent [S11]. |
| Sent date and to whom | Fill in at send time. |

## Follow-up rule
If an input has not arrived by the check-back time, ask the supplier again and record the new check-back time. Reply gaps in the archive stayed under 48 h, so escalate to the requester if an input is still missing after 48 h. Assumption: the 48 h escalation point is a suggested limit, not a documented policy.

## Sources
- [S1] farmer-d/logistics/193 "As soon as we get a e-mail from Duke I will send it to you."
- [S2] farmer-d/logistics/2114 "Since I did the revision to the February 2001 report so late last month, I accidentally failed to do the report for March 2001."
- [S3] farmer-d/logistics/2116 "So far, I have only received information on Cove Point."
- [S4] farmer-d/logistics/27 "I need this info. ASAP so that I can send the presentation to all of the Logistics managers."
- [S5] williams-w3/inbox/50 "They do not have Gas daily loaded yet, I will check back periodically, if and when it becomes available I will send it."
- [S6] farmer-d/logistics/1217 "This is the correct spreadsheet for HL&P."
- [S7] lokay-m/sent_items/87 "When you print it the header nor disclaimer no longer shows up."
- [S9] farmer-d/logistics/1131 "We have reports which can be generated out of CPR that can list all deals by counterparty for ENA."
- [S10] farmer-d/logistics/1253 "Please make sure that Gary gets a copy of the Industrial spreadsheet."
- [S11] farmer-d/logistics/650 "Please make sure that you look at this carefully."
- [S12] farmer-d/logistics/852 "I need you to update this for March."
- [S13] farmer-d/logistics/934 "But in the future we need to devise some sort of communication from Lisa Kinsey so if there is a change with Cilco, it is communicated to either you or me or Aimee or Kenny or someone and it is reflected on our withdrawal report."
- [S14] farmer-d/logistics/1098 "If I eliminate the Buys & the desk-to-desk deals, will this give me everything that I need?"
- [S15] farmer-d/logistics/1124 "This data is provided to inform you of the activity at this meter."
