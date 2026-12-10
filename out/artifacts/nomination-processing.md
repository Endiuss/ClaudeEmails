# SOP: Handling pipeline and customer nominations (monthly, daily, intraday)

This SOP exists because nomination threads stall and get reworked. The archive shows 92 threads (103 messages) from 1999-12 to 2001-11, about 3.83 per month. Reply gaps in these threads have a median of 24.1 h and a p90 of 1558.1 h, with 21 gaps over 48 h. The observed opportunity is 0.7 hours/month, $60/month (3.8333 occurrences/mo x 15 min x 70% automatable x $85/h). These are observed figures from 4 mailboxes, not the company's total cost. Threads show missed changes [S8], wrong volumes [S10] and unanswered counterparties [S2].

## Purpose

Give one repeatable way to receive, enter, revise and confirm gas nominations, cuts and volume changes, so changes are not missed, mis-entered or left waiting.

## Scope

Covers monthly, daily and intraday nominations and volume changes with pipelines and customers. It does not cover contract setup or invoicing.

## Roles

- Nomination desk (scheduler): receives, enters and confirms nominations.
- Counterparty contact (pipeline or customer): sends or confirms the volume.
- Desk lead: approves exceptions and resolves escalations. Assumption: this role exists. The facts do not name it.

Most observed traffic comes from mark.mccoy@enron.com (8), mary.poorman@enron.com (8), ami.chokshi@enron.com (7), michael.mitcham@enron.com (7) and rickya@calpine.com (6).

## Procedure

1. Log each inbound nomination or change in writing the day it arrives. Phone-only changes get missed [S8].
2. Record the key fields: counterparty, deal or ticket number, dates, volume, and the point or meter. Do not enter a volume until you have the deal or transport number. One thread waited on a transport number while the desk sent the volume anyway [S4].
3. Enter the volume in the scheduling system (Sitara in the sources). If you enter estimated volumes, label them as estimates and name the source of the estimate [S15].
4. When adding to a counterparty's nomination, state the added volume and the deal number in the confirmation, for example 5,000 added at Gas Daily on top of their 34,000 [S14].
5. Check the split between price types after entry. One entry left 500 of 10,000 at Gas Daily without being noticed until later [S9].
6. Check the date range before sending or releasing. An EDI load filled the 25th through the 31st with one 16,700 nom on every day [S11].
7. When a schedule is revised, send the full revised set with the months named [S7]. Do not change a volume for someone else without telling them. A volume was cut to 12,400 from 13,000 while the owner was away [S12].
8. Send a written confirmation to the counterparty for every entry or change. Ask for a reply.
9. When a cut comes from a pipeline or customer, find a new home for the remaining volume the same day, and record where it went. One cut left only 2/d of flow, and 9718/d had to be placed elsewhere [S13].
10. Follow up on unanswered requests. At 24 h with no reply, send a second message. At 48 h, call and escalate (see below). Assumption: these time limits are proposed here, based on the median 24.1 h gap and the 21 gaps over 48 h. The facts do not state a policy.
11. Correct errors at once. Tell the counterparty in writing what was wrong and what the right number is [S10].

## Exceptions and escalation

- No response from the counterparty: after voice and email attempts, tell the desk lead and plan the fallback route. In one case the desk had to plan to reroute gas after repeated contact failed [S2][S3].
- Missing transport number or contact: ask the named person and note the open item on the thread [S4].
- Force majeure: confirm who received the letters and file them with the thread [S5].
- No defined process for the case: raise it with the desk lead and write down the agreed handling. One thread says the process was not in place [S1].
- Repeated discrepancies: escalate. One message says too many discrepancies had been made and it was very costly to the desk [S6].
- Any change that is not clearly a counterparty request needs the desk lead's approval before entry.

## Done-when

- The volume in the scheduling system matches the counterparty's written confirmation.
- The confirmation is on the thread, with deal or transport number and dates.
- Any cut volume has a recorded destination.
- No request is waiting more than 48 h without escalation.

## Sources
- [S1] farmer-d/logistics/1232 "Currently, this process is not in place."
- [S2] farmer-d/logistics/1530 "It is now 330 and Hilcorp has not responded."
- [S3] farmer-d/logistics/1532 "Well- I have officially NOT heard from Hilcorp after numerous voice and email messages. Please plan to have the gas rerouted back down the valley line for the Dec 1 forward."
- [S4] farmer-d/logistics/1539 "I am still waiting on a transport number from lori Allen in your shop, but I thought I would send the BV for December."
- [S5] farmer-d/logistics/681 "He said force majeure letters were sent to your attention."
- [S6] farmer-d/logistics/1008 "Too many discrepancies have been made and it is very costly to the desk."
- [S7] farmer-d/logistics/1170 "These are revised schedules for Jan, Mar, & Apr 2000 and the estimate (scheduled) volumes for May."
- [S8] farmer-d/logistics/586 "As we discussed, this change was missed but was discussed with you last week."
- [S9] farmer-d/logistics/721 "As Sitara currently stands, 500 of the 10,000 for EGP Fuels will be at Gas Daily."
- [S10] farmer-d/logistics/762 "On Beaumont Methanol, I made a mistake for the noms at the start of the month"
- [S11] farmer-d/logistics/792 "It was edi'd over to POPS from the 25th through the 31st populating all days with the 16,700 nom."
- [S12] farmer-d/logistics/803 "Daren I since you were at the offsite I went ahead and changed the volume down to 12,400 from 13,000."
- [S13] giron-d/inbox/395 "Later in the day Reliant told us that we had been cut at Laquiba--only 2/d of flow there for the weekend, so we had to find another home for the remaining 9718/d."
- [S14] farmer-d/logistics/1368 "So, I added 5,000 for September (#139057 @ GD) in addition to the 34,000 they nom'd."
- [S15] farmer-d/logistics/717 "FYI - I've entered estimated vols into Sitara based on the following info from Mobil:"
