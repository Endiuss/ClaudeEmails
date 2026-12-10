# Estimate input: 17 processes

Allowed values (any other value is rejected):
- minutes: one of 5, 10, 15, 20, 30, 45, 60, 90, 120
- automation_share: one of 0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7, 0.8

## book-admin-and-curve-setup: Trading book administration, moves and curve setup
Description: Book admins set up and map trading books, move or flip deals between books (including bankruptcy moves), maintain counterparty records, product and curve mappings, and officialization runs.
Automation idea: Offer a single book-change request form with validation and a bulk-move script that applies deal moves and mapping updates from an approved list.
Measured by code: 97 threads, 3.5926 per month, 1.2 messages per thread, median 33 words written per message. Signals: handoff 20%, instance 67%, manual_step 2%, rework 5%, stall 6%.
Sample quotes:
- (stall) "I am still waiting on a final list to cross reference with our calcs."
- (stall) "I'm missing at least 10 deals from the April 2001 Nymex invoice, and I want to make sure that these deals don't get invoiced by someone in Houston settlements."
- (stall) "Please let me know when these are finished as I need to get an invoice to the customers within the next couple of hours."
- (stall) "Please let me know when all the January deals have been fixed so I can start the invoicing process."
- (stall) "These need to be fixed right away this morning as I need to invoice and settle them today."
- (stall) "I wanted to show you when I sent this and how long it took to set it up."

## capacity-contracts-and-postings: Transport capacity, contract administration and postings
Description: Marketers and contract administrators change capacity and volumes on transport contracts, amend or terminate contracts, set up points and contracts in Global, and publish capacity postings and rate matrices.
Automation idea: Standardize contract change requests into one form with required fields, generate amendment drafts from it and auto-fill weekly capacity and delivery postings from system data.
Measured by code: 52 threads, 1.8214 per month, 1.0 messages per thread, median 54 words written per message. Signals: handoff 24%, instance 58%, manual_step 2%, rework 2%, stall 15%.
Sample quotes:
- (stall) "Last that I had, was that legal was reviewing the contract."
- (stall) "I am inquiring about the status of this contract."
- (stall) "I haven't heard anything back from you guys on this."
- (stall) "Just a reminder for you to roll the first six days of December 1999 for 98-9789 Sitara #108246."
- (stall) "PG&E parking and lending contracts awaiting approval: PLE00004"
- (stall) "The posting went up late again and we had two shippers call about it before it was live."

## congestion-and-iso-settlement: Congestion revenue and ISO settlement
Description: Settlement staff reconcile and allocate congestion revenue and charges, review prior month adjustments, and handle ISO and counterparty settlement disputes.
Automation idea: Template the daily congestion and PMA reconciliation sheet, pre-populated from ISO statements, so analysts only investigate variances.
Measured by code: 26 threads, 2.0000 per month, 1.3 messages per thread, median 46 words written per message. Signals: handoff 15%, instance 58%, manual_step 3%, rework 3%, stall 21%.
Sample quotes:
- (stall) "The CISO is again having difficulties reading our bids. They have been working on this for a week."
- (stall) "We have already received approximately 30 disputes filed by various counterparties regarding deals that flowed on the 20th and 21st."
- (stall) "This does not take into account the August variances totalling approx. $42,000 in revenue we did not receive throughout the month."
- (stall) "We are missing the congestion revenue from HE 7 on Saturday morning (10 mws at $99.00) in the flash we received yesterday."
- (stall) "I am still having a problem with the WBOM $108,000 as you are aware."
- (stall) "Enpower and the inc sheet do not reflect this change."

## coverage-oncall-and-handoffs: Desk coverage, on-call and work handoffs
Description: Teams hand over desks, meters, shifts and open items during absences, holidays, reorganizations and on-call weekends, and keep on-call notes and routing of requests.
Automation idea: Provide a standard coverage handoff checklist and on-call note template listing open items, meters, contacts and deadlines.
Measured by code: 43 threads, 1.5357 per month, 1.2 messages per thread, median 55 words written per message. Signals: handoff 68%, instance 28%, stall 4%.
Sample quotes:
- (stall) "Please take the initiative to get these things done."
- (stall) "I know you are busy but please let me know when you have something."
- (handoff) "Following is the schedule of responsibilities effective May 1st and June 1st, as the transition will take a month."
- (handoff) "Logistics has made the following changes:"
- (handoff) "980067 Lonestar Katy----daily confirmations 980072 Aquila Header--daily confirmations"
- (handoff) "Mark has informed me that one of you would handle anything prior to 5/00 on Oasis."

## deal-booking-corrections: Deal, price and booking corrections
Description: Traders, schedulers and accountants correct wrongly booked deals: price, volume, counterparty, number, pathing references, rebooks, zero-outs and cross-system (Tagg/Sitara/EOL) mismatches.
Automation idea: Run a nightly cross-system tie-out of Tagg, Sitara and EOL deals (price, volume, counterparty, link fields) and open a prefilled correction request for each mismatch.
Measured by code: 120 threads, 4.4444 per month, 1.1 messages per thread, median 51 words written per message. Signals: handoff 12%, instance 37%, manual_step 3%, rework 34%, stall 14%.
Sample quotes:
- (stall) "I have two outstanding pricing issues that I tried to resolve with Gary Lamphier, but didn't have any luck."
- (stall) "Have you had a chance to change the pricing in the system?"
- (stall) "Currently in Deal Manager-Sitara, it is at $2.50 and that is the price that I billed them at."
- (stall) "Could you fix asap because payment is due on 25th."
- (stall) "I have tried to change the counterparty, but I am not able."
- (stall) "There are no prices for these days but volume was scheduled for these days."

## deal-lookup-and-audit-documentation: Deal lookups and audit documentation requests
Description: Staff and auditors request deal tickets, confirmations, forwards detail and cross-system deal numbers for specific deals.
Automation idea: Build a deal-number crosswalk lookup (Sitara, Tagg, EOL, Enpower) and an audit pack generator that assembles ticket, confirmation and forwards detail for a list of deal IDs.
Measured by code: 25 threads, 1.1364 per month, 1.3 messages per thread, median 18 words written per message. Signals: handoff 26%, instance 41%, manual_step 3%, stall 29%.
Sample quotes:
- (stall) "I don't reflect any 05/01 sales to AEP in Unify."
- (stall) "We will need to wait until Janet gets back."
- (stall) "I can follow the ENA deals in path Manager, but I am having a hard time with the HPLC deals."
- (stall) "We are not able to find out July deal for TGLO in the system."
- (stall) "Could you let me know if this is valid or not?"
- (stall) "Could you please let me know the status on this information as soon as possible?"

## deal-ticket-setup-and-extension: Deal ticket setup, extension and creation
Description: Logistics asks the deal desk to create, extend, split or consolidate Sitara deal tickets (spot, delivery, usage, storage, wellhead) so meters and volumes have a deal to allocate against.
Automation idea: Provide a standard deal ticket request form and auto-detect meters with flow but no active deal or an expiring deal, drafting extension or spot ticket requests for the deal desk to approve.
Measured by code: 102 threads, 4.0800 per month, 1.2 messages per thread, median 45 words written per message. Signals: handoff 6%, instance 73%, rework 1%, stall 20%.
Sample quotes:
- (stall) "I looked in Sitara and deal 70550 is still not released."
- (stall) "Sitara deal #159194 expired on 2/29/2000."
- (stall) "98-6373, Sitara deal #128952 expired 3/31/2000."
- (stall) "I spoke w/Daren and he apprised that he e-mailed Craig and that Craig has to re-negotiate the deal and Daren will respond to me on Tuesday next week."
- (stall) "Have you anything about 98-6725 for 1/2000 production for the 1st 20 days of the month yet?"
- (stall) "Unable to add May production as contract needs to be exteneded."

## imbalance-buyback-and-strangers-gas: Imbalance, buyback and strangers gas management
Description: Logistics tracks pipeline imbalances and OBA statements, arranges paybacks, parking and swaps, handles buybacks and places unallocated gas on the strangers gas contract.
Automation idea: Maintain a running imbalance ledger per pipeline contract from OBA statements with automatic aging and reminder emails to counterparties.
Measured by code: 38 threads, 1.3571 per month, 1.1 messages per thread, median 46 words written per message. Signals: handoff 18%, instance 40%, manual_step 2%, rework 7%, stall 33%.
Sample quotes:
- (stall) "Ray Calles (TETCO) told me today that he will put the OBA in the mail either tonight or first thing Monday."
- (stall) "We've not yet received the OBA from TETCO yet."
- (stall) "We are not receiving timely information from the Hub regarding our Park and Lend Agreement."
- (stall) "We need to resolve this imbalance."
- (stall) "El Paso still has not indicated the daily volume yet."
- (stall) "As in my email below to Daren, we are seeing some OA variances between flash to actual on the PLE contracts on PGEV for 10/00-12/00."

## invoice-and-payment-discrepancies: Invoice, payment and settlement discrepancies
Description: Settlement and logistics staff resolve invoice price, volume and deal mismatches with counterparties, hold or release payments and chase unpaid or shortpaid invoices.
Automation idea: Match counterparty invoices to Sitara/Unify deals automatically and email a pre-drafted discrepancy query listing price, volume or missing-deal differences.
Measured by code: 66 threads, 2.5385 per month, 1.1 messages per thread, median 52 words written per message. Signals: handoff 6%, instance 39%, manual_step 3%, rework 3%, stall 49%.
Sample quotes:
- (stall) "I've called Gary Lamphier, but no response and Client Services needs to get an answer."
- (stall) "I see that the volume has not been scheduled, so therefore it is not pulling into unify for me to pay."
- (stall) "Has contract expired? Unable to get deal to come across to Unify Settlements."
- (stall) "This payment is due tomorrow."
- (stall) "Corporate IT has informed me that EIS invoices for April and May have not been posted to MSAS."
- (stall) "They sent me an invoice for 40,000 from the 24th to the 31st at $3.975."

## meter-allocation-and-pathing: Meter allocation, pathing and exception clearing
Description: Volume management clears allocation exceptions: meters with flow but no deal or nomination, bridge-back and feedback errors, pathing and reallocation in Unify/POPS.
Automation idea: Generate a daily allocation exception report listing meters with flow but no deal, nomination or path, with suggested deal and contract matches for the analyst to confirm.
Measured by code: 142 threads, 5.6400 per month, 1.2 messages per thread, median 54 words written per message. Signals: handoff 6%, instance 49%, manual_step 4%, rework 9%, stall 33%.
Sample quotes:
- (stall) "It doesn't look like it's been pathed for HPL and CHAN."
- (stall) "I'm waiting for Karry to phone me back, after he's spoken w/Legal, before I give you a concrete answer."
- (stall) "We have no deal at the meter until Mar. 14."
- (stall) "Do we have a deal at this city gate to sell Palacios this gas?"
- (stall) "Have you had a chance to check this out?"
- (stall) "We're back on this issue again."

## nominations-and-supply-notices: Pipeline nominations, cuts and supply notices
Description: Schedulers submit and revise daily and monthly gas nominations, handle pipeline cuts, shut-ins, outages and force majeure notices, and keep supply estimates current.
Automation idea: Parse inbound nomination, cut and shut-in emails and files into a standard template and post changes to the scheduling system, with a scheduler approving exceptions.
Measured by code: 123 threads, 4.5556 per month, 1.2 messages per thread, median 44 words written per message. Signals: handoff 14%, instance 72%, manual_step 2%, rework 3%, stall 9%.
Sample quotes:
- (stall) "Is there a reason there is a nom of 20.000/day at meter 385?"
- (stall) "Transco and HPL's nominations are out of balance at Meter 74."
- (stall) "Can the systems and processes handle this?"
- (stall) "Currently, this process is not in place."
- (stall) "Per Mary, Sitara can not handle it either."
- (stall) "It is now 330 and Hilcorp has not responded."

## pnl-position-and-month-end-reporting: P&L, position, credit and month-end reporting
Description: Book admins and accounting produce and reconcile the daily P&L and position reports, origination credit, liquidations, credit exposure and month-end close packages.
Automation idea: Automate generation and distribution of the daily P&L and position pack with built-in day-over-day tie-out checks, flagging only the differences for review.
Measured by code: 61 threads, 2.2593 per month, 1.1 messages per thread, median 23 words written per message. Signals: handoff 9%, instance 70%, rework 9%, stall 13%.
Sample quotes:
- (stall) "Can you guys help try to resolve these differences?"
- (stall) "I apologize for the delay on the distribution, as we had systems issues."
- (stall) "we have not received the P&L top pages or curve shift reports for the following regions:"
- (stall) "Nagesh is waiting for me to give him the O.K. to create the CPR detail file that OA imports into their database."
- (stall) "Yet, I show no transactions for them in that region."
- (stall) "Could you please follow up on this."

## real-time-power-scheduling: Real-time power scheduling and position management
Description: The West real-time desk schedules power, covers shorts and lengths, handles cuts, tags, preschedules and transmission, enters deals in Enpower/CAPS and reconciles schedules.
Automation idea: Auto-reconcile Enpower and CAPS schedules each hour and generate cut sheets and position notices from structured entries so schedulers only resolve mismatches.
Measured by code: 123 threads, 5.1250 per month, 1.1 messages per thread, median 66 words written per message. Signals: handoff 5%, instance 73%, manual_step 1%, rework 13%, stall 9%.
Sample quotes:
- (stall) "Steve was supposed to let the dispatchers know all the details."
- (stall) "We are currently missing the deal sheet for 12/30/01 to 01/01/02."
- (stall) "For yet another day we seem to be having problems including all the schedules in our EPE schedule sheet."
- (stall) "SRP transmission still showed the 75 mw schedule from HE 13."
- (stall) "In addition to not getting the instructions through ADR, it looks to me like we are getting dispatched for some strange quantities."
- (stall) "Please find attached an excel spreadsheet of Bloomberg deals I can't seem to match up with our deals in Enpower."

## recurring-reports-distribution: Recurring operational reports and data requests
Description: Analysts compile and distribute recurring daily, weekly and monthly reports, models and ad hoc data pulls for managers and other desks.
Automation idea: Schedule recurring reports from source systems with a fixed distribution list and format instead of manual spreadsheet assembly and email.
Measured by code: 45 threads, 1.6071 per month, 1.0 messages per thread, median 32 words written per message. Signals: handoff 10%, instance 73%, manual_step 2%, rework 4%, stall 10%.
Sample quotes:
- (stall) "As soon as we get a e-mail from Duke I will send it to you."
- (stall) "Since I did the revision to the February 2001 report so late last month, I accidentally failed to do the report for March 2001."
- (stall) "So far, I have only received information on Cove Point."
- (stall) "I need this info. ASAP so that I can send the presentation to all of the Logistics managers."
- (stall) "They do not have Gas daily loaded yet, I will check back periodically, if and when it becomes available I will send it."
- (rework) "This is the correct spreadsheet for HL&P."

## surveys-timesheets-and-admin: Surveys, timesheets, expenses and staff administration
Description: Managers complete recurring activity and hours surveys, budgets, time reports, expense approvals and HR or roster updates.
Automation idea: Send recurring survey and timesheet reminders with prefilled prior-month values and a checklist of due dates and cost centers.
Measured by code: 50 threads, 1.9231 per month, 1.1 messages per thread, median 73 words written per message. Signals: handoff 19%, instance 59%, rework 7%, stall 15%.
Sample quotes:
- (stall) "The deadline was Friday, 6/2, and unfortunately, very few of you responded."
- (stall) "was I supposed to send in another request for her and put it on Tom's Cost Center?"
- (stall) "If there is a specialist in your team, we have not received a survey from this person."
- (stall) "He needs to see what employees are hitting his RC."
- (stall) "Please either process and approve, or reject these outstanding business expenses in your inboxes by 2:00 p.m. Monday, December 3, 2001."
- (stall) "And between you and me the purchase requisition process eats half my week, every single week."

## system-access-and-outages: System access, migration and outage handling
Description: Staff request, approve and restore system, book, badge and login access, plan around system downtime and migrations, and work around errors or outages that block tasks.
Automation idea: Use a single access request form with approver routing and a standard downtime notice template that lists affected tasks and workarounds.
Measured by code: 63 threads, 2.4231 per month, 1.0 messages per thread, median 41 words written per message. Signals: handoff 14%, instance 53%, manual_step 2%, stall 31%.
Sample quotes:
- (stall) "Cheryl Jones has just left me a message letting me know that their programmers are working on a fix to the problem as we speak."
- (stall) "I still need a list of people who need Netco Sitara access for the East and Central Regions."
- (stall) "Looks like they did not migrate the accounts over the weekend."
- (stall) "I don't think the systems are synchronized yet."
- (stall) "I get an error when I try to approve this."
- (stall) "I can calc postids for FT-NW but cannot print."

## volume-variance-and-unaccounted-gas: Volume variance, discrepancy and unaccounted gas write-offs
Description: Logistics and volume management investigate volume discrepancies between deals, nominations and actuals, explain monthly variances and obtain approval to write off volumes to unaccounted-for gas.
Automation idea: Compute variances between deal, nomination and actual volumes automatically each month, pre-classify them, and route write-off requests with supporting data for one-click approval.
Measured by code: 66 threads, 2.8696 per month, 1.1 messages per thread, median 83 words written per message. Signals: handoff 12%, instance 59%, rework 6%, stall 22%.
Sample quotes:
- (stall) "I have sent several emails, faxed the daily's and left voice messages, but have not received any updates to this issue."
- (stall) "Below is a list of the major items that are still outstanding on the interdesk/interconnect report for 1999 and 2000 that is impacting the intercompany cleanup for SAP implementation."
- (stall) "Anyway, we need to agree with HL&P on what volumes flowed on these special days and get them into the system so they can be billed correctly."
- (stall) "Rita Wynn's group (Fred B.) is making the volume adjustments in Unify volume management and that has not been made as of last week when I talked to him."
- (stall) "The volume has been anywhere from 6,000 to 10,000/Day over the nomination for at least the past six months."
- (stall) "Volume Mgmt had previously requested a deal to cover these volumes from someone, but never received one."
