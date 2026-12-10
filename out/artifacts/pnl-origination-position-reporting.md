# SOP: Daily and month-end P&L, origination, position and curve reporting

This SOP covers how risk and desk staff produce, reconcile and correct P&L, positions, origination credit, PMAs and curve validations. The archive shows 72 threads (82 messages) from 2000-06 to 2002-02, about 3.43 per month. The observed opportunity is 0.7 hours/month, $60/month. Reply gaps in these threads have a median of 4.2 h and a p90 of 868.2 h, with 8 gaps over 48 h. People chase missing reports and unexplained numbers by email [S7] [S3]. All figures are observed in this archive (4 mailboxes, 3,199 unique messages). They are a floor, not the company's total cost.

## Purpose

Make daily and month-end reporting complete, reconciled and on time. Catch the stalls the sources show: missing top pages and curve reports, unrolled positions, unreconciled origination credit, and open PMA questions.

## Scope

- Daily P&L, DPR, position and curve distribution.
- Month-end P&L, origination credit, PMAs, curve validation and officializing books.
- Not covered: how any individual book is built. Assumption: book-level mechanics stay with each desk.

## Roles

- Reporting owner: the risk or desk person who sends the daily and month-end reports. The archive shows darron.giron@enron.com sends most of this traffic (60 messages). Assumption: this person acts as reporting owner.
- Regional or desk contacts: submit top pages, curve shift reports and ticket support.
- Origination and PMA reviewers: confirm credit and PMA charges. bill.williams@enron.com raises PMA questions (7 messages).
- Backup: a named person in the owner's group who follows up when the owner is out [S1] [S2]. Assumption: the desk assigns this person.

## Procedure

Daily
1. Before the deadline, list the regions and desks expected to send P&L top pages and curve shift reports. Chase any that are missing, naming each region [S7].
2. Confirm that the DPR for each business day went out. Check the previous days too, as a missing DPR is only noticed after the fact [S3].
3. Check that spreadsheets are loaded from the correct source location, not left on an old directory [S6].
4. Check that basis and other positions were rolled off on the benchmark, trader by trader [S8].
5. Compare each variance to the prior day. Find the cause of every variance, even a small one. Do not accept it without looking [S9].
6. Distribute the reports. If distribution is late, for example from a systems issue, send a short note stating the delay and the new time [S4].
7. If you are out, name a backup to handle open curve follow-ups. On return, review everything sent while you were away [S1] [S2].

Origination credit
8. For each origination ticket, confirm in writing whether the amount was granted. Quote the amount and the ticket date [S10].
9. Reconcile recognized origination to the books it came from. Flag any amount recognized that does not come out of a book [S12].
10. If a counterparty's daily or schedule does not show the amount, ask them to confirm and correct it [S11].

PMAs and month-end
11. List every open PMA. Chase each open PMA with a specific question and amount, such as the BOM PMA or the WBOM item [S13] [S14].
12. For each PMA charge, confirm the reason and the deal it relates to, such as a reduced purchase [S15].
13. Route information requests from other groups to the person who can answer, with a clear deadline [S5].
14. Run curve validation and confirm the curve follow-ups from step 7 are closed [S1].
15. Officialize books only after steps 1 to 14 are cleared or documented.

## Exceptions and escalation

- No reply after 2 business days: send a second note naming the item. Assumption: the 2-day rule is a desk policy and not stated in the sources. The archive has 8 gaps over 48 h.
- Still unanswered after the second note: escalate to the requester's manager. Assumption: the reporting line is known to the owner.
- A number cannot be reconciled by month-end: officialize with a written open item listing the amount, the book and the person responsible [S12] [S13].
- Systems issue delays distribution: notify recipients as in step 6 [S4].

## Done-when check

- Every expected region has sent top pages and curve shift reports, or the gap is logged [S7].
- The DPR and curve reports were distributed for each business day [S3].
- Positions are rolled off on the benchmark [S8].
- Each variance has a stated cause [S9].
- Each origination ticket is confirmed as granted or declined, and recognized origination matches a book [S10] [S12].
- Every PMA is closed or has a named owner and a date [S14].
- Books are officialized.

## Sources
- [S1] giron-d/sent/132 "Can you or anyone in your group follow up on the curves below?"
- [S2] giron-d/sent/154 "I don't know if you got any of these while I was out."
- [S3] giron-d/sent/221 "Did you ever send out the DPR for Feb 13th?"
- [S4] giron-d/sent/255 "I apologize for the delay on the distribution, as we had systems issues."
- [S5] giron-d/sent/326 "Could you please read this request and get back to Mark with the info ASAP?"
- [S6] giron-d/sent/382 "The following spreadsheets were still loaded from the ng_directory."
- [S7] giron-d/sent/420 "we have not received the P&L top pages or curve shift reports for the following regions"
- [S8] giron-d/sent/442 "On the Benchmark, these traders basis positions were not rolled off."
- [S9] giron-d/sent/58 "I will see a variance that is rather small and just take it without looking into the underlying cause more carefully."
- [S10] giron-d/sent/675 "Did you grant the $750 in orig from the ticket I gave you yesterday?"
- [S11] giron-d/sent/722 "They are not, however showing this amount on their daily or their scheduale."
- [S12] giron-d/sent/763 "Darron, you recognized 3.975 (thousand) of orig, and I did not see that coming out of any book."
- [S13] williams-w3/sent_items/424 "I am still having a problem with the WBOM $108,000 as you are aware."
- [S14] williams-w3/sent_items/426 "Any word on the BOM PMA?"
- [S15] williams-w3/sent_items/441 "The PMA indicates a charge of $42750 for a reduction in our purchase from Transalta."
