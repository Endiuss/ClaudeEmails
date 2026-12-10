# Estimate input: 22 processes

Allowed values (any other value is rejected):
- minutes: one of 5, 10, 15, 20, 30, 45, 60, 90, 120
- automation_share: one of 0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7, 0.8

## contract-and-counterparty-administration: Contract, amendment and counterparty administration
Description: Preparing amendments, capacity changes, terminations, assignments and counterparty name or master data changes.
Automation idea: Amendment and termination templates populated from contract data, with a routing checklist for signature and system update.
Measured by code: 39 threads, 1.3929 per month, 1.2 messages per thread, median 35 words written per message. Signals: handoff 24%, instance 61%, rework 4%, stall 11%.
Sample quotes:
- (stall) "I don't see anything coming through in Unify -- do you know if maybe they have another name?"
- (stall) "We are having difficulty getting enough gas into Midcon to cover our Entex noms and I am just exploring my options."
- (stall) "Also I cannot find where Enron or HPL has ever executed a base agreement with The Exchange Center so I will get one to you for review."
- (stall) "I haven't heard anything back from you guys on this."
- (stall) "I accidentally failed to do the report for March 2001."
- (rework) "Apparently, the pipeline name was entered into the global system incorrectly."

## data-requests-and-report-distribution: Data requests and recurring report distribution
Description: Ad hoc and recurring requests for deal, volume and position data, and distribution of recurring spreadsheets and reports.
Automation idea: Scheduled report jobs with managed distribution lists, plus a request template for ad hoc data pulls.
Measured by code: 60 threads, 2.1429 per month, 1.0 messages per thread, median 30 words written per message. Signals: handoff 14%, instance 67%, manual_step 2%, stall 17%.
Sample quotes:
- (stall) "Do you have any documentation on a gas lift deal with Coastal?Engage? at meter 098-1520?"
- (stall) "So far, I have only received information on Cove Point."
- (stall) "Have you had a chance to complete the Texas logistics information for the PowerPoint presentation?"
- (stall) "I can follow the ENA deals in path Manager, but I am having a hard time with the HPLC deals."
- (stall) "This is just a friendly reminder that I need the information for the Gas Logistics PowerPoint presentation by tomorrow, Friday, October 12th."
- (stall) "Fred, this info was forwarded to you a while ago."

## deal-book-moves: Deal book moves and rebooks
Description: Moving, flipping, rebooking or zeroing out deals between trading books, including bankruptcy and counterparty-driven moves.
Automation idea: Accept book-move requests as a deal list file and run a scripted bulk move with a before/after report for sign-off.
Measured by code: 45 threads, 2.3684 per month, 1.1 messages per thread, median 15 words written per message. Signals: handoff 14%, instance 69%, manual_step 6%, rework 6%, stall 6%.
Sample quotes:
- (stall) "Because of the translation to the bankruptcy book, we can not calc the bankruptcy book for a while, so we will cross reference those in the morning."
- (stall) "I am still waiting on a final list to cross reference with our calcs."
- (stall) "I'm missing at least 10 deals from the April 2001 Nymex invoice, and I want to"
- (rework) "can you tell me why EH6453.2 is not on the list?"
- (rework) "We have had a few recent instances where deals have been unwound in TAGG and not in Sitara."
- (rework) "Could you please make sure that there aren't any more deals with ECC and a third counterparty in this book as it messes up invoicing and settlement."

## deal-corrections: Deal ticket and price corrections
Description: Fixing errors in already-booked deals: price, counterparty, volume, dates, points, duplicates and late changes.
Automation idea: Standard correction request template with required fields (deal number, field, old and new value, reason) and an automated check against the booked deal before the change is made.
Measured by code: 79 threads, 2.9259 per month, 1.1 messages per thread, median 51 words written per message. Signals: handoff 10%, instance 37%, manual_step 1%, rework 38%, stall 13%.
Sample quotes:
- (stall) "Have we made any progress on these issues?"
- (stall) "Have you had a chance to change the pricing in the system?"
- (stall) "I have tried to change the counterparty, but I am not able."
- (stall) "Have you had a chance to look at this yet?"
- (stall) "Today is the last day we can make changes in the system."
- (stall) "Have you had a chance to look at this yet?"

## deal-extension-and-expiry: Deal extensions, expiries and roll-forwards
Description: Logistics asks the deal owner to extend, roll or recreate expired deals and deal tickets so flow can be scheduled and settled.
Automation idea: Flag deals with flow past their end date daily and generate a pre-filled extension request to the deal owner, with one-click approval to extend.
Measured by code: 51 threads, 2.5500 per month, 1.2 messages per thread, median 41 words written per message. Signals: handoff 10%, instance 68%, rework 3%, stall 19%.
Sample quotes:
- (stall) "I'm thinking that it will flow for this month with no K being applied."
- (stall) "98-6373, Sitara deal #128952 expired 3/31/2000."
- (stall) "Unable to add May production as contract needs to be exteneded."
- (stall) "There is still two more days that need to be reallocated."
- (stall) "Unable to draft volume in Unify due to the expired deal ticket;"
- (stall) "But, when you get a minute, can you please extend deal #465322 for cover a flow volume of 140"

## deal-pathing-and-bridge-errors: Deal pathing and bridge/EOL booking errors
Description: Pathing deals in the logistics system and clearing bridge, EOL and failed-deal booking errors between trading and scheduling systems.
Automation idea: Daily bridge-error report with the failing deal, cause and standard fix, and an auto-retry for known errors.
Measured by code: 32 threads, 1.1852 per month, 1.3 messages per thread, median 50 words written per message. Signals: handoff 16%, instance 57%, manual_step 2%, rework 5%, stall 20%.
Sample quotes:
- (stall) "It doesn't seem to want to flow over to mops at the moment though."
- (stall) "It doesn't look like it's been pathed for HPL and CHAN."
- (stall) "Unable to get deal to come across to Unify Settlements."
- (stall) "Have the two of you been able to get the deal in for the sale of the Centana storage to AEP?"
- (stall) "Keep an eye on the bridge - these are still erroring out."
- (stall) "I need to have this error clear off by Thursday."

## deal-ticket-setup: Deal ticket and spot ticket setup
Description: Schedulers request and create new deal tickets (spot, buyback, storage, park/lend, transport usage) in Sitara so volumes have a deal to settle against.
Automation idea: Provide a structured request form that captures meter, counterparty, dates, volume and price and pre-populates the Sitara ticket for review.
Measured by code: 66 threads, 2.7500 per month, 1.1 messages per thread, median 49 words written per message. Signals: handoff 3%, instance 72%, manual_step 8%, rework 1%, stall 16%.
Sample quotes:
- (stall) "I looked in Sitara and deal 70550 is still not released."
- (stall) "We have no deal at the meter until Mar. 14."
- (stall) "Do we have a deal at this city gate to sell Palacios this gas?"
- (stall) "Volume management would like this done today."
- (stall) "Have you anything about 98-6725 for 1/2000 production for the 1st 20 days of the month yet?"
- (stall) "Equistar invoice can not be drafted without this deal ticket."

## flow-without-deal-or-nomination: Meter flow without a deal or nomination
Description: Finding flow at meters that has no deal ticket or nomination and getting a deal or nomination created.
Automation idea: Daily report listing meters with flow but no active deal or nomination, auto-emailed to the responsible scheduler.
Measured by code: 29 threads, 1.5263 per month, 1.1 messages per thread, median 48 words written per message. Signals: handoff 3%, instance 52%, stall 45%.
Sample quotes:
- (stall) "Customer has already called twice asking us to invoice them for this."
- (stall) "During the month of June there is flow at meter 6347, but there is no deal."
- (stall) "I have flow at meter 989602 for July without a deal to allocate to."
- (stall) "Gas flowed without a purchase from the29th through the 31st."
- (stall) "We have deliveries of about 4,500/mo., more or less, at this meter beginning in May, 2000."
- (stall) "We had flow of 76 for the month of April but no deal came across in Sitarra."

## imbalance-reconciliation: Imbalance tracking and reconciliation
Description: Tracking, reporting and clearing pipeline, OBA, storage and contract imbalances and arranging payback or cash settlement.
Automation idea: Pull pipeline imbalance statements into a standard tracking sheet and flag open balances with aging.
Measured by code: 30 threads, 1.1538 per month, 1.1 messages per thread, median 53 words written per message. Signals: handoff 12%, instance 53%, manual_step 3%, rework 3%, stall 29%.
Sample quotes:
- (stall) "The contract is currently out of balance by the total volume at these two meters so if you could fix this by early tomorrow morning"
- (stall) "We've not yet received the OBA from TETCO yet."
- (stall) "We are not receiving timely information from the Hub regarding our Park and Lend Agreement."
- (stall) "We need to resolve this imbalance."
- (stall) "El Paso still has not indicated the daily volume yet."
- (stall) "As in my email below to Daren, we are seeing some OA variances between flash to actual on the PLE contracts on PGEV for 10/00-12/00."

## invoice-payment-and-price-disputes: Invoice, payment and price discrepancy resolution
Description: Settlements and counterparties query invoices, payments, prices and volumes; logistics researches the deal and corrects or confirms.
Automation idea: Triage template that auto-looks up the deal, price and volume in Sitara/Unify and drafts a reply to the settlements or counterparty query.
Measured by code: 63 threads, 2.2500 per month, 1.2 messages per thread, median 59 words written per message. Signals: handoff 6%, instance 39%, manual_step 1%, rework 6%, stall 48%.
Sample quotes:
- (stall) "Daren, Sitara has two different prices for May 31,2001 causing a problem."
- (stall) "Client Services needs to get an answer."
- (stall) "I see that the volume has not been scheduled, so therefore it is not pulling into unify for me to pay."
- (stall) "I do not know the intent of these deals so I am hesitant to just zero out the volume."
- (stall) "Corporate IT has informed me that EIS invoices for April and May have not been posted to MSAS."
- (stall) "I received an invoice from PG&E Texas Industrial Energy for 6/00 production and I do not see one of the pieces in Unify."

## meter-allocation-corrections: Meter allocation corrections and monthly allocations
Description: Volume management and logistics fix allocation exceptions, move volumes between contracts or meters, and produce monthly allocation files before close.
Automation idea: Daily exception report of allocation errors with suggested contract moves, and a templated allocation file generated from meter data.
Measured by code: 60 threads, 2.7273 per month, 1.2 messages per thread, median 69 words written per message. Signals: handoff 22%, instance 27%, manual_step 9%, rework 20%, stall 23%.
Sample quotes:
- (stall) "Can you let me know if we need to book fuel on this contract and what needs to be done on days where we have no flow?"
- (stall) "Have you seen the CILCO adjustements come through that were discussed in the meeting we had last month?"
- (stall) "I am uncomfortable putting a deal out there without more details."
- (stall) "I'm now awaiting on an e-mail from Gary as to the direction that he is going to take."
- (stall) "Can you give us a status on this request?"
- (stall) "It appears there is still a volume for meter 6892 until Oct 6."

## meter-and-contract-setup: Meter, contract number and facility setup
Description: Setting up new meters, contract numbers, facilities and accounting arrangements so deals and volumes can be recorded.
Automation idea: New meter and contract setup checklist form that drives the entries in each system.
Measured by code: 29 threads, 1.1600 per month, 1.1 messages per thread, median 52 words written per message. Signals: handoff 15%, instance 74%, stall 12%.
Sample quotes:
- (stall) "Can you please look into this for me and see if you can provide me with a K# to assess this business to?"
- (stall) "What is the status on this meter?"
- (stall) "I don't see a deal for meter 6725 in path manager for days 1-20 thus I cannot create accounting arrangement for these."
- (stall) "PG&E parking and lending contracts awaiting approval: PLE00004"
- (handoff) "Elsa and Darren; please approve or offer comments regarding the content of description."
- (handoff) "All new trade components (i.e. Delivery Location) require the review of Legal, David Forster and Marcello Romano for approval."

## nomination-processing: Pipeline and customer nominations
Description: Receiving, entering, revising and confirming monthly, daily and intraday gas nominations, cuts and volume changes with pipelines and customers.
Automation idea: Parse inbound nomination emails into a standard template and post changes to the scheduling system, with a human approving exceptions.
Measured by code: 92 threads, 3.8333 per month, 1.1 messages per thread, median 41 words written per message. Signals: handoff 11%, instance 75%, manual_step 2%, rework 8%, stall 5%.
Sample quotes:
- (stall) "Currently, this process is not in place."
- (stall) "It is now 330 and Hilcorp has not responded."
- (stall) "Well- I have officially NOT heard from Hilcorp after numerous voice and email messages. Please plan to have the gas rerouted back down the valley line for the Dec 1 forward."
- (stall) "I am still waiting on a transport number from lori Allen in your shop, but I thought I would send the BV for December."
- (stall) "He said force majeure letters were sent to your attention."
- (rework) "Too many discrepancies have been made and it is very costly to the desk."

## outage-notices-and-system-changes: Pipeline outage notices and system downtime or migrations
Description: Handling meter shut-ins and pipeline outages, and coordinating system downtime, migrations and rewrites that affect scheduling work.
Automation idea: Outage notice intake that extracts affected meters and dates and auto-blocks or adjusts nominations, plus a downtime checklist.
Measured by code: 42 threads, 1.5556 per month, 1.2 messages per thread, median 50 words written per message. Signals: handoff 8%, instance 66%, manual_step 4%, stall 22%.
Sample quotes:
- (stall) "When Unify was designed, how did Scotty/Mike and team plan to aid you all to manage this?"
- (stall) "Therefore, I am sending this e-mail to see if anyone else can give me some advise on the contents of the notification letter that I need to send out."
- (stall) "I wanted to follow-up from the staff meeting this week on the item to get a representative from each of the desks, who will be the designated tester in addition to Richard."
- (stall) "Please let us know as soon as possible."
- (stall) "There seems to be a problem with MIPS while trying to actualize the January 2000 data (Y2K related)."
- (stall) "Looks like they did not migrate the accounts over the weekend."

## pnl-and-month-end-reporting: P&L, position and month-end close reporting
Description: Daily P&L and position reports, book officialization, month-end close, liquidations, origination and prior-month adjustments.
Automation idea: Month-end close calendar and checklist with automated reminders and a standard P&L submission package.
Measured by code: 93 threads, 3.4444 per month, 1.1 messages per thread, median 23 words written per message. Signals: handoff 8%, instance 59%, rework 14%, stall 18%.
Sample quotes:
- (stall) "Can you guys help try to resolve these differences?"
- (stall) "I don't know if you got any of these while I was out."
- (stall) "Please let me know when this is done so I can let Shannon McPearson know that she needs to re-run the February Liquidations."
- (stall) "Did you ever send out the DPR for Feb 13th?"
- (stall) "I apologize for the delay on the distribution, as we had systems issues."
- (stall) "Could you please read this request and get back to Mark with the info ASAP?"

## real-time-power-scheduling: Real-time power scheduling and settlement
Description: West power real-time desk work: schedules, preschedules, CAPS and Enpower deal entry, ISO and congestion settlement, position notices and hourly checkouts.
Automation idea: Standard shift checklist and templates for position notices, schedule checkouts and daily reconciliation, with scripted schedule import into Enpower/CAPS.
Measured by code: 145 threads, 16.1111 per month, 1.0 messages per thread, median 63 words written per message. Signals: handoff 8%, instance 64%, manual_step 4%, rework 12%, stall 11%.
Sample quotes:
- (stall) "I was not able to download HA finals from the ISO and finals were not created."
- (stall) "We are currently missing the deal sheet for 12/30/01 to 01/01/02."
- (stall) "For yet another day we seem to be having problems including all the schedules in our EPE schedule sheet."
- (stall) "Therefore, there were no DA or HA finals created for 1/27 or the 1/28."
- (stall) "Basically, we were awarded mw's on a congestion management schedule and the published prices did not match our bids."
- (stall) "The CISO is again having difficulties reading our bids. They have been working on this for a week."

## surveys-time-reports-and-admin: Surveys, time reports and administrative requests
Description: Recurring hours and activity surveys, time reports, expense approvals and other administrative collection tasks.
Automation idea: Send surveys and reminders automatically with a prefilled form and a tracker of non-responders.
Measured by code: 47 threads, 1.7407 per month, 1.1 messages per thread, median 65 words written per message. Signals: handoff 18%, instance 63%, rework 4%, stall 16%.
Sample quotes:
- (stall) "The deadline was Friday, 6/2, and unfortunately, very few of you responded."
- (stall) "As a reminder, today is the deadline for completion of the OPM Survey."
- (stall) "If there is a specialist in your team, we have not received a survey from this person."
- (stall) "And between you and me the purchase requisition process eats half my week, every single week."
- (stall) "Monday or Tuesday and here it is Wednesday and nothing has been done."
- (stall) "Our records indicate that you have not taken your pre-employment drug test for UBS."

## system-access-requests: System and account access requests
Description: Requesting, approving and setting up system, badge, login and trader ID access, and troubleshooting access errors.
Automation idea: Single access request form with routed approvals and a status notification to the requester.
Measured by code: 38 threads, 2.0000 per month, 1.1 messages per thread, median 41 words written per message. Signals: handoff 22%, instance 46%, rework 2%, stall 29%.
Sample quotes:
- (stall) "I still need a list of people who need Netco Sitara access for the East and Central Regions."
- (stall) "I just checked my Sitara Reports access, and I was able to login and run a report, however there are still only Enron business units there, so nothing came up on the report."
- (stall) "I get an error when I try to approve this."
- (stall) "I can calc postids for FT-NW but cannot print."
- (stall) "I don't have access to run this book."
- (stall) "I get an error when I launch the program in Access."

## trading-book-and-curve-setup: Trading book, curve and mapping setup
Description: Creating and mapping trading books, curves, indexes, zones and trader assignments in the risk systems.
Automation idea: Book and curve request form with required mapping fields feeding a scripted setup in Tagg.
Measured by code: 38 threads, 1.5833 per month, 1.2 messages per thread, median 45 words written per message. Signals: handoff 27%, instance 60%, manual_step 4%, rework 2%, stall 6%.
Sample quotes:
- (stall) "Can you or anyone in your group follow up on the curves below?"
- (stall) "I cannot change tha Trading Group."
- (stall) "Does this mean that the two new Sitara books I requested are complete?"
- (rework) "Please add Financial and Control group to these book requests if they are missing."
- (manual_step) "I highlighted the rows to be changed in yellow."
- (manual_step) "The curve files for Netco will need to be modified before they are used in the new environment."

## volume-variance-and-unaccounted-gas: Volume variances and unaccounted gas write-offs
Description: Investigating volume discrepancies versus counterparties or nominations, reconciling interconnect variances, and approving write-offs of unaccounted or unallocated volumes.
Automation idea: Auto-compare scheduled, nominated and measured volumes daily and route variances above a threshold with a write-off approval form.
Measured by code: 63 threads, 2.2963 per month, 1.2 messages per thread, median 83 words written per message. Signals: handoff 12%, instance 44%, manual_step 1%, rework 13%, stall 31%.
Sample quotes:
- (stall) "It seems to me that there have been several issues recently involving data feeds from measurement."
- (stall) "Could you please look into this for me?"
- (stall) "I have sent several emails, faxed the daily's and left voice messages, but have not received any updates to this issue."
- (stall) "Pat, Troy Klussman was wanting to know when you would have something on the gas loss request below."
- (stall) "Below is a list of the major items that are still outstanding on the interdesk/interconnect report for 1999 and 2000 that is impacting the intercompany cleanup for SAP implementation."
- (stall) "Previously, these volumes have been placed on the Strangers Agreement, but, I don't know that that is correct."

## weekly-capacity-reporting: Transwestern capacity reports and postings
Description: Preparing and publishing the weekly capacity and deliveries report, capacity postings and rate matrices.
Automation idea: Generate the weekly report from the throughput data into a fixed template for review before posting.
Measured by code: 20 threads, 3.1667 per month, 1.0 messages per thread, median 89 words written per message. Signals: instance 76%, rework 14%, stall 10%.
Sample quotes:
- (stall) "The posting went up late again and we had two shippers call about it before it was live."
- (stall) "There is a great concern from TW Planning/ Marketing that the existing CAS system is not responding to our expectations."
- (rework) "Sorry, the effective date for this new report is 01/07-01/11."
- (rework) "We have run into this issue before, and that is why we have not put it in frames."
- (instance) "Transwestern's average deliveries to California were 945 MMBtu/d (87%), with San Juan lateral throughput at 865 MMBtu/d."
- (instance) "Transwestern's average deliveries to California were 884 MMBtu/d (81%), with San Juan lateral throughput at 773 MMBtu/d."

## work-handoff-and-coverage: Work handoffs, coverage and on-call
Description: Out-of-office coverage, desk and meter reassignments, on-call notes and routing of requests to the right owner.
Automation idea: Coverage and handoff template listing owners per meter, desk and deal type, sent automatically before absences.
Measured by code: 38 threads, 1.3571 per month, 1.3 messages per thread, median 62 words written per message. Signals: handoff 75%, instance 15%, stall 9%.
Sample quotes:
- (stall) "Has not been nominated since September 99."
- (stall) "Unresolved - appears to be unassigned?"
- (stall) "Please take the initiative to get these things done."
- (stall) "I am going to send in the water fall today so please let me know."
- (handoff) "The contracts should be reviewed and understood to ensure proper scheduling."
- (handoff) "Tom Acton - will handle Gulf Energy, Entex, Copano, Sempra, and the rest of George Grant's desk"
