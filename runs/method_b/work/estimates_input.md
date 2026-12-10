# Estimate input: 17 processes

Allowed values (any other value is rejected):
- minutes: one of 5, 10, 15, 20, 30, 45, 60, 90, 120
- automation_share: one of 0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7, 0.8

## admin-approvals-surveys: Expense, time, budget and HR administration
Description: Managers and staff handle expense approvals, time and activity surveys, budgets, shift schedules and personnel record updates.
Automation idea: Send automatic reminders with due dates and one-click links for pending approvals and submissions, escalating overdue items.
Measured by code: 29 threads, 1.1154 per month, 1.1 messages per thread, median 56 words written per message. Signals: handoff 35%, instance 39%, stall 26%.
Sample quotes:
- (stall) "As a reminder, today is the deadline for completion of the OPM Survey."
- (stall) "I need this info. ASAP so that I can send the presentation to all of the Logistics managers."
- (stall) "If there is a specialist in your team, we have not received a survey from this person."
- (stall) "Don't forget to send me the names of the people that you intend on reviewing."
- (stall) "Our records indicate that you have not taken your pre-employment drug test for UBS."
- (stall) "Some information is missing on your UBS application."

## book-curve-setup: Trading book and curve setup and maintenance
Description: Book administrators set up books, trader mappings and price curves, validate them and make sure books are officialized.
Automation idea: Use one setup request with all required book, trader and curve fields, feeding a checklist that tracks each system until the book is officialized.
Measured by code: 37 threads, 1.5417 per month, 1.3 messages per thread, median 40 words written per message. Signals: handoff 14%, instance 57%, manual_step 12%, rework 4%, stall 12%.
Sample quotes:
- (stall) "This will be fixed after the code freeze that is now in place is released."
- (stall) "I cannot change tha Trading Group. Do you do this as well?"
- (stall) "I really need this completed by the end of the week."
- (stall) "And as usual I need these as soon as possible."
- (stall) "I wanted to show you when I sent this and how long it took to set it up."
- (stall) "I looked in Sitara and could not find the new names."

## book-transfers: Moving deals between trading books
Description: Risk and book administrators move or rebook deals between books and legal entities, including terminated and bankruptcy-related positions.
Automation idea: Collect move requests in one form listing deals, source and target books, and run them as a batch with an automatic confirmation back to the requester.
Measured by code: 35 threads, 2.1875 per month, 1.2 messages per thread, median 11 words written per message. Signals: handoff 17%, instance 62%, manual_step 2%, rework 5%, stall 14%.
Sample quotes:
- (stall) "Please confirm the following: 1. I can't find the book ENA-WT-SOCAL in Estate database (please provide the CP ID)"
- (stall) "I just got back from UBS orientation and will start work on it now. Will let you know when I'm done."
- (stall) "Because of the translation to the bankruptcy book, we can not calc the bankruptcy book for a while, so we will cross reference those in the morning."
- (stall) "I am still waiting on a final list to cross reference with our calcs."
- (stall) "Please let me know when these are finished as I need to get an invoice to the customers within the next couple of hours."
- (stall) "These need to be fixed right away this morning as I need to invoice and settle them today."

## contract-administration: Contract setup, amendment and approval
Description: Commercial staff set up, amend, route, approve and terminate transport, capacity and sales contracts.
Automation idea: Track each contract request through drafting, credit, approval and system setup with a standard intake and automatic status reminders.
Measured by code: 20 threads, 0.8000 per month, 1.1 messages per thread, median 31 words written per message. Signals: handoff 48%, instance 43%, stall 10%.
Sample quotes:
- (stall) "I need to know if you still have possession of this contract or who has possession of this contract."
- (stall) "PG&E parking and lending contracts awaiting approval: PLE00004"
- (handoff) "After discussions with the desk, we have decided to keep the Oasis contracts under ENA."
- (handoff) "A termination letter is being prepared to be faxed to Exxon with an original to follow for their records."
- (handoff) "Yes, it is a GTC Spot"
- (handoff) "Darron will coordinate the return of the document to you."

## deal-corrections: Deal entry and price corrections
Description: Staff find deals booked with wrong price, volume, counterparty or terms and request or make corrections in Sitara and Tagg.
Automation idea: Use a structured correction request with deal number, field, old value and new value that is validated against the system and tracked until applied.
Measured by code: 107 threads, 4.4583 per month, 1.1 messages per thread, median 60 words written per message. Signals: handoff 9%, instance 39%, manual_step 7%, rework 29%, stall 17%.
Sample quotes:
- (stall) "I don't have see a sales draft under ENA or HPL for 05/01 sales to D&H, nor do I see any 05/01 sales deal under SA-70120."
- (stall) "Have you had a chance to change the pricing in the system?"
- (stall) "how do I correct this since the deal ticket is protected???"
- (stall) "Could you fix asap because payment is due on 25th."
- (stall) "I believe the system is pulling in the wrong price for WAHA.WTX.IF.M.I.. for 5/00 production."
- (stall) "I need some assistance getting these deals corrected in the system for the weekend, so that I can get my errors clear."

## flow-without-deal: Deal setup and extension for uncovered gas flow
Description: Volume management and logistics find gas flowing with no valid deal and ask for a deal to be created, extended or activated so the volume can be allocated.
Automation idea: Run a daily match of metered flow against active deals and send the deal owner a prefilled extension or new-deal request for each uncovered meter-day, with escalation before month-end close.
Measured by code: 76 threads, 3.1667 per month, 1.1 messages per thread, median 45 words written per message. Signals: handoff 7%, instance 59%, rework 2%, stall 31%.
Sample quotes:
- (stall) "I checked the deal ticket (286824) and it ends on 6/17. There is still two more days that need to be reallocated."
- (stall) "During the month of June there is flow at meter 6347, but there is no deal."
- (stall) "Equistar invoice can not be drafted without this deal ticket."
- (stall) "I have flow at meter 989602 for July without a deal to allocate to."
- (stall) "There are two purchases at the above referenced meter for the 28th of Oct., 1999."
- (stall) "Unable to draft volume in Unify due to the expired deal ticket;"

## invoice-payment-disputes: Invoice, payment and price disputes
Description: Settlements staff investigate invoices that do not match booked deals, resolve price differences with counterparties and chase payments.
Automation idea: Match inbound invoices to deals automatically and open a tracked dispute case with the price and volume differences and a drafted counterparty follow-up.
Measured by code: 40 threads, 1.6000 per month, 1.1 messages per thread, median 60 words written per message. Signals: handoff 17%, instance 26%, rework 7%, stall 50%.
Sample quotes:
- (stall) "The customer is showing a pricing difference according to what we have in Sitara. Can you please help me resolve this pricing issue."
- (stall) "The deal # is 257141. I see that the volume has not been scheduled, so therefore it is not pulling into unify for me to pay."
- (stall) "Has contract expired? Unable to get deal to come across to Unify Settlements."
- (stall) "Customer has already called twice asking us to invoice them for this."
- (stall) "I do not see one of the pieces in Unify."
- (stall) "Payment MUST be set up by noon 5/24/01 for prompt payment to Spinnaker."

## meter-allocation-fixes: Meter allocation corrections
Description: Logistics and volume management correct how metered gas is allocated across contracts and deals and clear allocation exceptions.
Automation idea: Maintain an exception queue that records each meter, day and requested allocation, routes it to the responsible analyst, and tracks it until the system reflects the fix.
Measured by code: 50 threads, 2.0833 per month, 1.3 messages per thread, median 70 words written per message. Signals: handoff 22%, instance 38%, manual_step 4%, rework 18%, stall 18%.
Sample quotes:
- (stall) "I will need to set up accounting arrangements for this meter for these months so please provide me the correct transportation contract and valid deal # for this transaction."
- (stall) "We're back on this issue again. There is gas out there for days 1-3 and 6-20 but the deal is only good for 21-31."
- (stall) "Have you anything about 98-6725 for 1/2000 production for the 1st 20 days of the month yet?"
- (stall) "I never heard back from Aimee on which Transport contract to attach the deal 269123 to so for the months in question the gas is still allocated to the Strangers Gas contract."
- (stall) "Keep an eye on the bridge - these are still erroring out."
- (stall) "Previously, these volumes have been placed on the Strangers Agreement, but, I don't know that that is correct."

## meter-outage-notices: Outage and shut-in coordination
Description: Gas staff pass on meter shut-ins and pipeline outages and adjust nominations and customer notices to match.
Automation idea: Capture each outage in a shared log with meters, dates and volumes, and automatically notify the affected schedulers and customers.
Measured by code: 13 threads, 0.5909 per month, 1.1 messages per thread, median 59 words written per message. Signals: handoff 21%, instance 64%, stall 14%.
Sample quotes:
- (stall) "I need help on this one."
- (stall) "We will not be able to feed these from HPL during the outage."
- (handoff) "What would you like to do with the two day outage on May 8th and 9th."
- (handoff) "Meters 6040 and 584 are back up."
- (handoff) "We would have the following hourly physical products out until 6 PM CST (4 PST) on Friday"
- (instance) "Meter 98-6487 was shut-in at approximately 10:30 AM on Tuesday, May 23, 2000."

## nomination-changes: Gas nomination and pathing changes
Description: Gas schedulers receive new or revised nominations, volume estimates and pathing requests, then enter or re-path them in the scheduling systems and spreadsheets.
Automation idea: Parse inbound nomination emails and attachments into a standard record, compare it with the current nomination, and queue the changes for a scheduler to approve before posting.
Measured by code: 64 threads, 2.3704 per month, 1.1 messages per thread, median 49 words written per message. Signals: handoff 11%, instance 64%, manual_step 5%, rework 8%, stall 11%.
Sample quotes:
- (stall) "Daren - what about February 2000? It doesn't look like it's been pathed for HPL and CHAN."
- (stall) "Loraine sent an allocation for fuel that is not scheduled."
- (stall) "Daren - There is flow at meters 6387 & 5192 for Oct. without a nom."
- (stall) "If we don't hear by 4pm, we are supposed to bypass the gas"
- (stall) "Well- I have officially NOT heard from Hilcorp after numerous voice and email messages."
- (stall) "I am still waiting on a transport number from lori Allen in your shop, but I thought I would send the BV for December."

## pnl-valuation-requests: P&L, position and support data requests
Description: Risk staff gather and send P&L, position, valuation and audit support data to colleagues, auditors and counterparties.
Automation idea: Publish scheduled P&L and position packs to a shared location and track ad hoc requests with owner and due date.
Measured by code: 47 threads, 1.7407 per month, 1.2 messages per thread, median 22 words written per message. Signals: handoff 20%, instance 59%, manual_step 4%, rework 5%, stall 12%.
Sample quotes:
- (stall) "We will need to wait until Janet gets back."
- (stall) "Could you please let me know the status on this information as soon as possible?"
- (stall) "Could you please read this request and get back to Mark with the info ASAP?"
- (stall) "In review of our third quarter file, we have not received the P&L top pages or curve shift reports for the following regions:"
- (stall) "Nagesh is waiting for me to give him the O.K. to create the CPR detail file that OA imports into their database."
- (stall) "He sent me a spreadsheet with deals but I cannot even come close to tying them out to what we have booked in Tagg."

## power-congestion-settlement: Congestion revenue and power settlement adjustments
Description: Power desk staff verify congestion awards and revenue, book annuities and dispute settlement adjustments.
Automation idea: Pull awarded congestion volumes and prices from settlement data, compute expected revenue and flag differences against booked deals.
Measured by code: 19 threads, 3.8000 per month, 1.2 messages per thread, median 48 words written per message. Signals: handoff 8%, instance 42%, manual_step 4%, rework 12%, stall 33%.
Sample quotes:
- (stall) "The CISO is again having difficulties reading our bids. They have been working on this for a week."
- (stall) "I think the only variances we still have out there for the WHOURLY book are the four that occurred in August"
- (stall) "We are missing the congestion revenue from HE 7 on Saturday morning (10 mws at $99.00) in the flash we received yesterday."
- (stall) "I am still having a problem with the WBOM $108,000 as you are aware."
- (stall) "We could pull tapes? Ask the person who did the deal? There is nothing in notebooks. Any word on the BOM PMA?"
- (stall) "If this deal was zeroed out (and it has been after the fact), then we should also have received a credit for no longer buying from MPC"

## power-schedule-deal-entry: Power schedule and deal entry with checkout
Description: Real-time and preschedule desks enter power deals and schedules, handle cuts, tag them, check out with counterparties and fix mismatches.
Automation idea: Provide a standard shift checklist for entry, tagging and checkout, with an automatic comparison of scheduling and deal systems that flags mismatches.
Measured by code: 65 threads, 7.2222 per month, 1.1 messages per thread, median 61 words written per message. Signals: handoff 7%, instance 60%, manual_step 1%, rework 21%, stall 11%.
Sample quotes:
- (stall) "I was not able to download HA finals from the ISO and finals were not created."
- (stall) "We are currently missing the deal sheet for 12/30/01 to 01/01/02."
- (stall) "We are off in position manager at Mid Columbia because of Enron Canada."
- (stall) "The group at BPA cannot close their accounting books and meet reliability performance measures without our information."
- (stall) "We have had some problems recently with the creation of HA finals, with SQL errors, and as a result we have not been able to run reports."
- (stall) "Perhaps it can wait till tomorrow."

## recurring-report-distribution: Recurring operational and market reports
Description: Staff prepare, correct and distribute periodic capacity, market and management reports.
Automation idea: Generate the reports from source data on a schedule with a standard layout and distribution list, with a human check before sending.
Measured by code: 26 threads, 1.4706 per month, 1.0 messages per thread, median 88 words written per message. Signals: handoff 12%, instance 69%, rework 12%, stall 8%.
Sample quotes:
- (stall) "The posting went up late again and we had two shippers call about it before it was live."
- (stall) "They do not have Gas daily loaded yet, I will check back periodically, if and when it becomes available I will send it."
- (rework) "Sorry, the effective date for this new report is 01/07-01/11."
- (rework) "When you print it the header nor disclaimer no longer shows up."
- (rework) "HA market HE's 0700-1100 GMM's and TMM's have been re-published."
- (handoff) "Please use new URL for NETCO Sitara Reporting Production system."

## system-access-issues: System access, errors and outages
Description: Employees request access and equipment, and report system errors or downtime that block their work.
Automation idea: Route access and error reports through a single intake with required fields, approver reminders and status updates, including a standard new-hire access bundle.
Measured by code: 48 threads, 1.9200 per month, 1.1 messages per thread, median 52 words written per message. Signals: handoff 23%, instance 36%, manual_step 2%, rework 2%, stall 38%.
Sample quotes:
- (stall) "Who do I talk to about getting Daren Farmer a Labor Distribution report."
- (stall) "Cheryl is postponing our meeting for tomorrow till she has more information from the programmers."
- (stall) "I still need a list of people who need Netco Sitara access for the East and Central Regions."
- (stall) "Due to a variety of circumstances we did not migrate employees to the UBSWE environment tonight (Monday, February 4, 2002)."
- (stall) "I get an error when I try to approve this."
- (stall) "I don't have access to run this book. Will you please get me authorization?"

## volume-imbalance-reconciliation: Volume and imbalance reconciliation
Description: Analysts compare volumes across pipeline statements, internal systems and counterparties, then chase and resolve variances and imbalances.
Automation idea: Automatically compare pipeline, scheduling and accounting volumes by meter and day and produce a variance list with owners and aging.
Measured by code: 54 threads, 1.9630 per month, 1.0 messages per thread, median 51 words written per message. Signals: handoff 17%, instance 37%, manual_step 3%, rework 8%, stall 34%.
Sample quotes:
- (stall) "Ray Calles (TETCO) told me today that he will put the OBA in the mail either tonight or first thing Monday."
- (stall) "Could you please look into this for me? Thanks."
- (stall) "This issue still has not been resolved, and it is effecting the PG&E contract 5095-037, HPLC transport contract TA99-027, several deals on the interconnect report, and causing payment issues"
- (stall) "Charlotte Hawkins is having trouble confirming the volume of 5,733 with El Paso. El Paso will not confirm the volume that high."
- (stall) "We've not yet received the OBA from TETCO yet."
- (stall) "We are not receiving timely information from the Hub regarding our Park and Lend Agreement."

## work-handover: Responsibility handovers and process transition
Description: Teams reassign desks, accounts and procedures and document who now handles each task.
Automation idea: Keep a shared responsibility matrix with a handover checklist covering tasks, contacts and backups.
Measured by code: 5 threads, 0.1923 per month, 1.0 messages per thread, median 59 words written per message. Signals: handoff 100%.
Sample quotes:
- (handoff) "Logistics has made the following changes:"
- (handoff) "Please add any items and forward back to me."
- (handoff) "As of January 2000, I have taken over scheduling all "Industrial Accounts" without the assistance of Kenneth Seaman."
- (handoff) "Could you please let me know if there are any procedures that any UBS people are still running that should be run by the estate team?"
- (handoff) "When you do the write up for Sally, put down that the invoice approval piece is handled and leave it off the list."
