# Facts for: Position notices and Enpower deal entry (process_id: realtime-position-and-deal-entry)
Artifact type to produce: template
Description: Communicating long and short positions to real time and entering the resulting deals in Enpower, CAPS and Position Manager.
Automation idea: Position notice template (MW, hours, price, book) so real time can enter Enpower deals consistently.

## Measured by code (use these figures verbatim; do not compute new ones)
- Basis: All hours and dollars are what this archive directly shows: 4 mailboxes, 3,199 unique messages, 1999-12 to 2002-03. They are not projected to the whole company, so they are a floor, not an estimate of total cost. Describe figures as observed, never as the company's total cost.
- Occurrences observed: 56 threads (57 messages), 2000-11 to 2002-01; 3.73 per month
- Opportunity: 0.6 hours/month, $51/month
- Formula: 3.7333 occurrences/mo x 15 min x 60% automatable = 0.6 h/mo x $85/h = $51/mo
- Reply gaps in these threads: median 1.3 h, p90 742.5 h, 3 gaps over 48 h
- People who send most of this traffic: bill.williams@enron.com (51), darron.giron@enron.com (3), csulzer@grenergy.com (2), lucy.ortiz@enron.com (1)

## Sources (verbatim, verified by code; cite as [S1], [S2], ...)
- [S1] giron-d/inbox/276 (stall) "I never received a confirmation of the May, June and July forward gas purchase"
- [S2] giron-d/sent/221 (stall) "Did you ever send out the DPR for Feb 13th?"
- [S3] williams-w3/inbox/122 (stall) "We are currently missing the deal sheet for 12/30/01 to 01/01/02."
- [S4] williams-w3/sent_items/273 (stall) "Please find attached an excel spreadsheet of Bloomberg deals I can't seem to match up with our deals in Enpower."
- [S5] williams-w3/sent_items/291 (stall) "We are off in position manager at Mid Columbia because of Enron Canada."
- [S6] williams-w3/sent_items/312 (stall) "We had a variance in the SAR for the West BOM Book on Friday night."
- [S7] williams-w3/sent_items/390 (stall) "We are missing an ID-S from ST-WBOM to ST-CALI for Saturday."
- [S8] williams-w3/sent_items/120 (rework) "it is imperative that any information included in an e-mail to Real Time corroborates with data entered into Enpower."
- [S9] williams-w3/sent_items/234 (rework) "It still is in the master file at 87.92."
- [S10] williams-w3/sent_items/366 (rework) "On the new deal summary for 07/23/01, I changed the El Paso Electric deal #697528 price from $4 to $68."
- [S11] williams-w3/sent_items/391 (rework) "Please make sure that the $44 is accounted for under ST-WBOM in the Volume Management flash."
- [S12] williams-w3/sent_items/88 (rework) "Epmicalpool deals continue to provide problems with reports."
- [S13] williams-w3/sent_items/133 (manual_step) "I have entered the following annuities to reconcile El Paso records and Enpower for 2000."
- [S14] williams-w3/sent_items/308 (manual_step) "I have added deals to Enpower to flatten the report, these deals are only necessary for the sake of the report."
- [S15] williams-w3/sent_items/340 (manual_step) "You will know you've done this correctly when the CARP report EXACTLY matches the El Paso model."
