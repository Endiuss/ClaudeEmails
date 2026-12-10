# Facts for: Deal setup and extension for uncovered gas flow (process_id: flow-without-deal)
Artifact type to produce: email_template
Description: Volume management and logistics find gas flowing with no valid deal and ask for a deal to be created, extended or activated so the volume can be allocated.
Automation idea: Run a daily match of metered flow against active deals and send the deal owner a prefilled extension or new-deal request for each uncovered meter-day, with escalation before month-end close.

## Measured by code (use these figures verbatim; do not compute new ones)
- Basis: All hours and dollars are what this archive directly shows: 4 mailboxes, 3,199 unique messages, 1999-12 to 2002-03. They are not projected to the whole company, so they are a floor, not an estimate of total cost. Describe figures as observed, never as the company's total cost.
- Occurrences observed: 76 threads (81 messages), 1999-12 to 2001-11; 3.17 per month
- Opportunity: 0.5 hours/month, $43/month
- Formula: 3.1667 occurrences/mo x 20 min x 50% automatable = 0.5 h/mo x $85/h = $43/mo
- Reply gaps in these threads: median 18.4 h, p90 124.7 h, 4 gaps over 48 h
- People who send most of this traffic: jackie.young@enron.com (17), mary.poorman@enron.com (14), aimee.lannou@enron.com (11), michael.olsen@enron.com (4), julie.meyers@enron.com (3)

## Sources (verbatim, verified by code; cite as [S1], [S2], ...)
- [S1] farmer-d/logistics/1224 (stall) "I checked the deal ticket (286824) and it ends on 6/17. There is still two more days that need to be reallocated."
- [S2] farmer-d/logistics/1286 (stall) "During the month of June there is flow at meter 6347, but there is no deal."
- [S3] farmer-d/logistics/1304 (stall) "Equistar invoice can not be drafted without this deal ticket."
- [S4] farmer-d/logistics/1308 (stall) "I have flow at meter 989602 for July without a deal to allocate to."
- [S5] farmer-d/logistics/1347 (stall) "There are two purchases at the above referenced meter for the 28th of Oct., 1999."
- [S6] farmer-d/logistics/195 (stall) "Unable to draft volume in Unify due to the expired deal ticket;"
- [S7] farmer-d/logistics/1973 (stall) "Volume Mgmt had previously requested a deal to cover these volumes from someone, but never received one."
- [S8] farmer-d/logistics/1999 (stall) "I know that this is a busy part of the day for you. But, when you get a minute, can you please extend deal #465322 for cover a flow volume of 140 dec. for 11/21/2000?"
- [S9] farmer-d/logistics/2052 (stall) "The above deal number expired at the end of November 2000 and needs to either be extended through December, or a new deal inputted."
- [S10] farmer-d/logistics/2054 (stall) "I have flow at the meter everyday without a deal in Dec."
- [S11] farmer-d/logistics/2077 (stall) "The meter shows flow the first two day, the deal to sell to San Jac is expired."
- [S12] farmer-d/logistics/2078 (stall) "For Dec. and Jan. production there are flow volumes without a deal."
- [S13] farmer-d/logistics/2091 (stall) "I have done deals with John at this point. Why are we not being allocated any volume?"
- [S14] farmer-d/logistics/2099 (stall) "Today is the last day we can make changes in the system."
- [S15] farmer-d/logistics/219 (stall) "I have three meters that have flow in Feb but no deal."
