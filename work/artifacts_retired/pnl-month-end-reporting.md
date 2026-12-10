# Checklist: P&L, book officialization and month-end close

This checklist covers the gas desk's book officialization, daily P&L and position checks, and month-end close. The archive shows 91 threads (102 messages) on this process, about 3.37 per month. The observed opportunity is 0.8 hours/month, $68/month. These figures are what the archive directly shows (4 mailboxes, 1999-12 to 2002-03). They are a floor, not the company's total cost. Reply gaps in these threads have a median of 20.4 h, and 10 gaps run over 48 h. Stalls come from differences nobody resolves [S1], regions that do not submit [S6] and approvals that wait on one person [S7].

## 1. Nightly officialize, position and P&L checks

- [ ] Compare the official books to the prior run and list every difference. Assign each difference to a named owner. Catch: differences sit unresolved until someone asks for help [S1].
- [ ] Open every variance, including small ones. Record the cause. Catch: a small variance gets accepted without finding the cause [S10].
- [ ] Check that traders' basis positions rolled off on the Benchmark. Catch: positions were not rolled off [S8].
- [ ] Check that each region with P&L has transactions in that region. Catch: P&L shown for a region with no transactions [S9].
- [ ] Confirm the daily report (DPR) for each business day went out. Catch: nobody is sure it was sent [S3].

## 2. Origination, PMAs and MTM values

- [ ] For each origination amount, confirm the ticket was granted and booked. Catch: a ticket was handed over and nobody confirmed the amount was granted [S11].
- [ ] Confirm the origination amount comes out of a book. Catch: recognized origination that no book shows [S13].
- [ ] Compare the counterparty's daily and schedule to our amount. Catch: the other side does not show the amount on their daily or schedule [S12].
- [ ] Get an answer on each open PMA and state which are still open. Catch: PMA requests with no reply [S15].
- [ ] Resolve open MTM value disputes with a named owner and a date. Catch: a large amount stays unresolved across messages [S14].

## 3. Liquidations

- [ ] Before a re-run, get written confirmation that the fix is done. Then tell the person who re-runs the liquidations. Catch: the re-run waits on a "done" message [S2].
- [ ] Check that support exists for transport liquidations. Catch: support cannot be provided from ERMS for transport [S5].

## 4. Month-end close

- [ ] List every region and mark each one received or missing: P&L top pages and curve shift reports. Catch: regions that have not submitted [S6].
- [ ] Send a reminder to each missing region on the day it is missing. Assumption: no fixed reminder day is shown in the sources, so the desk must set one.
- [ ] Give the OK to create the CPR detail file only after the checks above are clear. Catch: the file creator waits for the OK [S7].
- [ ] Answer information requests from other groups the same day. Catch: requests that need an ASAP reply [S4].

## Done when

- [ ] All differences and variances have a cause and an owner.
- [ ] Every region is marked received.
- [ ] The CPR detail file has been released.

## Sources
- [S1] giron-d/inbox/138 "Can you guys help try to resolve these differences?"
- [S2] giron-d/sent/168 "Please let me know when this is done so I can let Shannon McPearson know that she needs to re-run the February Liquidations."
- [S3] giron-d/sent/221 "Did you ever send out the DPR for Feb 13th?"
- [S4] giron-d/sent/326 "Could you please read this request and get back to Mark with the info ASAP?"
- [S5] giron-d/sent/345 "We are still unable to provide support out of ERMS for the liquidations relating to transport."
- [S6] giron-d/sent/420 "we have not received the P&L top pages or curve shift reports for the following regions"
- [S7] giron-d/sent/430 "Nagesh is waiting for me to give him the O.K. to create the CPR detail file that OA imports into their database."
- [S8] giron-d/sent/442 "On the Benchmark, these traders basis positions were not rolled off."
- [S9] giron-d/sent/513 "Yet, I show no transactions for them in that region."
- [S10] giron-d/sent/58 "I will see a variance that is rather small and just take it without looking into the underlying cause more carefully."
- [S11] giron-d/sent/675 "Did you grant the $750 in orig from the ticket I gave you yesterday?"
- [S12] giron-d/sent/722 "They are not, however showing this amount on their daily or their scheduale."
- [S13] giron-d/sent/763 "Darron, you recognized 3.975 (thousand) of orig, and I did not see that coming out of any book."
- [S14] williams-w3/sent_items/424 "I am still having a problem with the WBOM $108,000 as you are aware."
- [S15] williams-w3/sent_items/426 "Any word on the BOM PMA?"
