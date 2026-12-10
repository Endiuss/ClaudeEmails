# Facts for: Gas nomination and pathing changes (process_id: nomination-changes)
Artifact type to produce: sop
Description: Gas schedulers receive new or revised nominations, volume estimates and pathing requests, then enter or re-path them in the scheduling systems and spreadsheets.
Automation idea: Parse inbound nomination emails and attachments into a standard record, compare it with the current nomination, and queue the changes for a scheduler to approve before posting.

## Measured by code (use these figures verbatim; do not compute new ones)
- Basis: All hours and dollars are what this archive directly shows: 4 mailboxes, 3,199 unique messages, 1999-12 to 2002-03. They are not projected to the whole company, so they are a floor, not an estimate of total cost. Describe figures as observed, never as the company's total cost.
- Occurrences observed: 64 threads (71 messages), 1999-12 to 2002-02; 2.37 per month
- Opportunity: 0.4 hours/month, $34/month
- Formula: 2.3704 occurrences/mo x 15 min x 60% automatable = 0.4 h/mo x $85/h = $34/mo
- Reply gaps in these threads: median 2.4 h, p90 167.7 h, 3 gaps over 48 h
- People who send most of this traffic: mary.poorman@enron.com (9), mark.mccoy@enron.com (5), ami.chokshi@enron.com (4), bill.williams@enron.com (3), g..barkowsky@enron.com (3)

## Sources (verbatim, verified by code; cite as [S1], [S2], ...)
- [S1] farmer-d/logistics/102 (stall) "Daren - what about February 2000? It doesn't look like it's been pathed for HPL and CHAN."
- [S2] farmer-d/logistics/1146 (stall) "Loraine sent an allocation for fuel that is not scheduled."
- [S3] farmer-d/logistics/1474 (stall) "Daren - There is flow at meters 6387 & 5192 for Oct. without a nom."
- [S4] farmer-d/logistics/1530 (stall) "If we don't hear by 4pm, we are supposed to bypass the gas"
- [S5] farmer-d/logistics/1532 (stall) "Well- I have officially NOT heard from Hilcorp after numerous voice and email messages."
- [S6] farmer-d/logistics/1539 (stall) "I am still waiting on a transport number from lori Allen in your shop, but I thought I would send the BV for December."
- [S7] farmer-d/logistics/640 (stall) "HPL Operational - This Shipper on HPL has been left unpathed for December and January 1. Who is this assigned to?"
- [S8] farmer-d/logistics/97 (stall) "Daren - can you please let me know the status on this for 02/2000? Thanks, Gloria"
- [S9] farmer-d/logistics/17 (rework) "I have terminated about 12 to 13 inactive inter pipe/internal pools effective 12/01/01."
- [S10] farmer-d/logistics/191 (rework) "We unpathed the gathering agreement and brokered the HPL purchase to the TU tickets and moved the gas on our transport on GEPL to the plant, effective April 1."
- [S11] farmer-d/logistics/2072 (rework) "I changed points on this deal from PGTT-TECO Waha 18002800 to PGTT-TECO Katy 20606100 for the 2nd."
- [S12] farmer-d/logistics/63 (rework) "I show you pathed deal 951474 on 8/23/01 for production months January and February 2001. This deal expired 12/31/00, and the late pathing has caused a bridgeback error for January and February 2001."
- [S13] farmer-d/logistics/721 (rework) "As Sitara currently stands, 500 of the 10,000 for EGP Fuels will be at Gas Daily."
- [S14] farmer-d/logistics/73 (rework) "The pricing on the base deal should also be based on GD. I have changed the price to GDP."
- [S15] farmer-d/logistics/1001 (manual_step) "I've made the change in my spreadsheet."
