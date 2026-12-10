# Facts for: Gas nominations and nomination changes (process_id: nominations-management)
Artifact type to produce: template
Description: Schedulers receive, enter, revise and confirm daily and monthly gas nominations from plants, producers and pipelines in POPS, MOPS or Unify.
Automation idea: Parse inbound nomination emails and attachments into a standard template and load them into the scheduling system, with a person approving exceptions.

## Measured by code (use these figures verbatim; do not compute new ones)
- Basis: All hours and dollars are what this archive directly shows: 4 mailboxes, 3,199 unique messages, 1999-12 to 2002-03. They are not projected to the whole company, so they are a floor, not an estimate of total cost. Describe figures as observed, never as the company's total cost.
- Occurrences observed: 82 threads (90 messages), 1999-12 to 2001-11; 3.42 per month
- Opportunity: 0.7 hours/month, $60/month
- Formula: 3.4167 occurrences/mo x 20 min x 60% automatable = 0.7 h/mo x $85/h = $60/mo
- Reply gaps in these threads: median 116.9 h, p90 1558.1 h, 20 gaps over 48 h
- People who send most of this traffic: tom.acton@enron.com (7), mary.poorman@enron.com (6), michael.mitcham@enron.com (6), susan.trevino@enron.com (6), ami.chokshi@enron.com (5)

## Sources (verbatim, verified by code; cite as [S1], [S2], ...)
- [S1] farmer-d/logistics/1072 (stall) "Have you had a chance to check this out?"
- [S2] farmer-d/logistics/1539 (stall) "I am still waiting on a transport number from lori Allen in your shop, but I thought I would send the BV for December."
- [S3] farmer-d/logistics/1549 (stall) "We are having difficulty getting enough gas into Midcon to cover our Entex noms and I am just exploring my options."
- [S4] farmer-d/logistics/39 (stall) "I have been advised that this volume needs to be entered by the end of October if at all possible, therefore, your prompt attention to this matter would be most appreciated."
- [S5] farmer-d/logistics/43 (stall) "I am missing the following meters:"
- [S6] farmer-d/logistics/866 (stall) "If we change don't Kim will have an imbalance at this meter"
- [S7] farmer-d/logistics/1014 (rework) "I have updated the info at Enron Methanol per gas control's volumes (via meter overrides)."
- [S8] farmer-d/logistics/1204 (rework) "how do I correct this since the deal ticket is protected???"
- [S9] farmer-d/logistics/2050 (rework) "Checked in POPS and discovered that the deal was confirmed at 20M on a deal volume of zero."
- [S10] farmer-d/logistics/586 (rework) "this change was missed but was discussed with you last week."
- [S11] farmer-d/logistics/721 (rework) "As Sitara currently stands, 500 of the 10,000 for EGP Fuels will be at Gas Daily."
- [S12] farmer-d/logistics/762 (rework) "On Beaumont Methanol, I made a mistake for the noms at the start of the month"
- [S13] farmer-d/logistics/792 (rework) "The nom was never -0- out in POPS therefore the change notification process in POPS did not pick up a change at this meter."
- [S14] farmer-d/logistics/1133 (manual_step) "I entered these cuts in the estimate column in MOPS for both Oasis/HPL & Oasis/ENA"
- [S15] farmer-d/logistics/1182 (manual_step) "I will enter in MOPS as estimates."
