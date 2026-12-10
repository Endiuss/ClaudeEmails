# Estimate input: 22 processes

Allowed values (any other value is rejected):
- minutes: one of 5, 10, 15, 20, 30, 45, 60, 90, 120
- automation_share: one of 0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7, 0.8

## book-curve-setup-and-moves: Trading book, curve and mapping administration
Description: Moving deals between books, creating and mapping trading books, curves, indexes, zones and profit centers in Tagg and related systems.
Automation idea: Book move and setup request form with a bulk upload of deal numbers and target book, validated against the book list before the book admin runs it.
Measured by code: 84 threads, 3.3600 per month, 1.1 messages per thread, median 33 words written per message. Signals: handoff 18%, instance 64%, manual_step 5%, rework 7%, stall 6%.
Sample quotes:
- (stall) "Because of the translation to the bankruptcy book, we can not calc the bankruptcy book for a while, so we will cross reference those in the morning."
- (stall) "I am still waiting on a final list to cross reference with our calcs."
- (stall) "I'm missing at least 10 deals from the April 2001 Nymex invoice, and I want to"
- (stall) "Can you or anyone in your group follow up on the curves below?"
- (stall) "I cannot change tha Trading Group."
- (stall) "Does this mean that the two new Sitara books I requested are complete?"

## budget-and-cost-reporting: Budget, cost allocation and expense reporting
Description: Annual budget, cost allocation, RC charge and monthly budget variance reports plus expense approvals.
Automation idea: Budget submission checklist and templates with a deadline calendar.
Measured by code: 23 threads, 0.8846 per month, 1.0 messages per thread, median 68 words written per message. Signals: handoff 32%, instance 56%, rework 8%, stall 4%.
Sample quotes:
- (stall) "I am at a class today and need to approve these expense reports in the system."
- (rework) "I would appreciate you correcting these things for me, and forwarding the corrected version back to me for my records."
- (rework) "Would you please update the spreadsheet for these changes and send me a clean copy?"
- (handoff) "Please email justification to me when hiring replacements."
- (handoff) "The following expense report is ready for approval:"
- (handoff) "I need each of you to review the 2000 Plan allocations as I submitted them earlier today, and provide an accurate allocation of your RC for 1/00."

## capacity-contracts-and-reports: Transwestern capacity contracts and weekly reports
Description: Capacity contract amendments, adjustments, postings and the weekly California capacity and deliveries report.
Automation idea: Generate the weekly capacity report from the deliveries data into a fixed template for review before distribution.
Measured by code: 34 threads, 5.5000 per month, 1.1 messages per thread, median 37 words written per message. Signals: handoff 5%, instance 81%, rework 8%, stall 5%.
Sample quotes:
- (stall) "The posting went up late again and we had two shippers call about it before it was live."
- (stall) "There is a great concern from TW Planning/ Marketing that the existing CAS system is not responding to our expectations."
- (rework) "Sorry, the effective date for this new report is 01/07-01/11."
- (rework) "We have run into this issue before, and that is why we have not put it in frames."
- (handoff) "Contract Administration needs you to email them officially requesting a name change."
- (handoff) "Please generate amendments for PPL's Red Rock expansion contract #27641."

## contract-and-counterparty-admin: Contract and counterparty master data
Description: Contract setup, assignment, termination and signature routing, plus counterparty name and master data changes.
Automation idea: Checklist for contract setup and termination steps with a standard counterparty change notice template.
Measured by code: 32 threads, 1.1429 per month, 1.2 messages per thread, median 70 words written per message. Signals: handoff 28%, instance 52%, rework 5%, stall 15%.
Sample quotes:
- (stall) "I don't see anything coming through in Unify -- do you know if maybe they have another name?"
- (stall) "We are having difficulty getting enough gas into Midcon to cover our Entex noms and I am just exploring my options."
- (stall) "Also I cannot find where Enron or HPL has ever executed a base agreement with The Exchange Center so I will get one to you for review."
- (stall) "I haven't heard anything back from you guys on this."
- (stall) "Can you please look into this for me and see if you can provide me with a K# to assess this business to?"
- (stall) "PG&E parking and lending contracts awaiting approval: PLE00004"

## coverage-and-handoffs: Desk coverage, handoffs and routing
Description: Out-of-office coverage, work reassignment, shift changes and routing of requests between people and desks.
Automation idea: Out-of-office and handoff template naming backups per desk and meter, plus a shared coverage calendar.
Measured by code: 36 threads, 1.2857 per month, 1.3 messages per thread, median 60 words written per message. Signals: handoff 72%, instance 20%, stall 8%.
Sample quotes:
- (stall) "Has not been nominated since September 99."
- (stall) "Unresolved - appears to be unassigned?"
- (stall) "Please take the initiative to get these things done."
- (handoff) "The contracts should be reviewed and understood to ensure proper scheduling."
- (handoff) "Tom Acton - will handle Gulf Energy, Entex, Copano, Sempra, and the rest of George Grant's desk"
- (handoff) "Please make sure that Gary gets a copy of the Industrial spreadsheet."

## deal-corrections: Deal, price and ticket corrections
Description: Fixing incorrectly booked deals in Sitara, Tagg, POPS and EOL, including price, counterparty, volume, duplicates and failed bridge transfers.
Automation idea: Standard correction request template capturing deal number, field, old and new value and reason, plus an automated daily list of failed bridge or EOL transfers.
Measured by code: 108 threads, 4.0000 per month, 1.1 messages per thread, median 51 words written per message. Signals: handoff 15%, instance 39%, manual_step 3%, rework 28%, stall 15%.
Sample quotes:
- (stall) "It doesn't seem to want to flow over to mops at the moment though."
- (stall) "Unable to get deal to come across to Unify Settlements."
- (stall) "Have we made any progress on these issues?"
- (stall) "Have you had a chance to change the pricing in the system?"
- (stall) "Keep an eye on the bridge - these are still erroring out."
- (stall) "I have tried to change the counterparty, but I am not able."

## deal-extension-rollover: Deal and ticket extension / rollover
Description: Logistics schedulers ask the deal desk to extend, roll or re-date expired Sitara deals and tickets so flowing gas has a valid deal.
Automation idea: Flag deals nearing expiry that still show flow and generate a pre-filled extension request to the deal owner, with approval before the ticket is changed.
Measured by code: 50 threads, 2.5000 per month, 1.2 messages per thread, median 41 words written per message. Signals: handoff 10%, instance 69%, rework 3%, stall 18%.
Sample quotes:
- (stall) "I'm thinking that it will flow for this month with no K being applied."
- (stall) "98-6373, Sitara deal #128952 expired 3/31/2000."
- (stall) "Unable to add May production as contract needs to be exteneded."
- (stall) "There is still two more days that need to be reallocated."
- (stall) "Unable to draft volume in Unify due to the expired deal ticket;"
- (stall) "But, when you get a minute, can you please extend deal #465322 for cover a flow volume of 140"

## deal-ticket-setup: Deal ticket, meter and transport ticket setup
Description: Requests to create or enter Sitara deal tickets, spot tickets, buyback, storage, transport usage tickets, meters and rates.
Automation idea: Provide a structured request form for new tickets (counterparty, meter, dates, price, contract) that pre-validates fields and drafts the Sitara entry for a scheduler to confirm.
Measured by code: 82 threads, 3.4167 per month, 1.1 messages per thread, median 46 words written per message. Signals: handoff 4%, instance 75%, manual_step 6%, rework 3%, stall 12%.
Sample quotes:
- (stall) "I looked in Sitara and deal 70550 is still not released."
- (stall) "We have no deal at the meter until Mar. 14."
- (stall) "Do we have a deal at this city gate to sell Palacios this gas?"
- (stall) "Volume management would like this done today."
- (stall) "Have you anything about 98-6725 for 1/2000 production for the 1st 20 days of the month yet?"
- (stall) "Listed below are expense contracts that need rates input into Sitara."

## flow-without-deal-or-nomination: Flow without a deal ticket or nomination
Description: Meters showing flow but lacking a deal, ticket or nomination are investigated, and deal numbers and records are looked up.
Automation idea: Daily exception report matching measured flow to deals and nominations, auto-emailing the responsible scheduler with the meter and dates.
Measured by code: 49 threads, 2.1304 per month, 1.1 messages per thread, median 44 words written per message. Signals: handoff 4%, instance 58%, manual_step 2%, stall 37%.
Sample quotes:
- (stall) "Do you have any documentation on a gas lift deal with Coastal?Engage? at meter 098-1520?"
- (stall) "Customer has already called twice asking us to invoice them for this."
- (stall) "During the month of June there is flow at meter 6347, but there is no deal."
- (stall) "I have flow at meter 989602 for July without a deal to allocate to."
- (stall) "Gas flowed without a purchase from the29th through the 31st."
- (stall) "We have deliveries of about 4,500/mo., more or less, at this meter beginning in May, 2000."

## gas-nominations: Gas nominations and revisions
Description: Receiving, entering, revising and confirming customer and pipeline nominations in POPS/Sitara and with pipelines.
Automation idea: Parse inbound nomination emails into a standard template and post changes to the nomination system, with a human approving exceptions.
Measured by code: 80 threads, 3.3333 per month, 1.1 messages per thread, median 40 words written per message. Signals: handoff 12%, instance 74%, manual_step 1%, rework 9%, stall 4%.
Sample quotes:
- (stall) "Currently, this process is not in place."
- (stall) "It is now 330 and Hilcorp has not responded."
- (stall) "Well- I have officially NOT heard from Hilcorp after numerous voice and email messages. Please plan to have the gas rerouted back down the valley line for the Dec 1 forward."
- (stall) "I am still waiting on a transport number from lori Allen in your shop, but I thought I would send the BV for December."
- (rework) "Too many discrepancies have been made and it is very costly to the desk."
- (rework) "These are revised schedules for Jan, Mar, & Apr 2000 and the estimate (scheduled) volumes for May."

## invoice-payment-and-price-disputes: Invoice, payment and price discrepancy resolution
Description: Resolving invoice, payment and price discrepancies raised by counterparties and settlements.
Automation idea: Discrepancy log and response template pairing the counterparty claim with Sitara price and volume evidence.
Measured by code: 65 threads, 2.3214 per month, 1.2 messages per thread, median 58 words written per message. Signals: handoff 7%, instance 37%, manual_step 1%, rework 6%, stall 48%.
Sample quotes:
- (stall) "Daren, Sitara has two different prices for May 31,2001 causing a problem."
- (stall) "Client Services needs to get an answer."
- (stall) "I see that the volume has not been scheduled, so therefore it is not pulling into unify for me to pay."
- (stall) "I do not know the intent of these deals so I am hesitant to just zero out the volume."
- (stall) "Corporate IT has informed me that EIS invoices for April and May have not been posted to MSAS."
- (stall) "We've not yet received the OBA from TETCO yet."

## meter-allocation-and-pathing: Meter allocation correction and pathing
Description: Volume management and logistics fix allocation exceptions, move volumes between contracts, maintain monthly allocation files and path deals in Unify/POPS.
Automation idea: Daily allocation exception report with suggested contract assignments, and a standard SOP for moving volumes before close.
Measured by code: 76 threads, 3.0400 per month, 1.2 messages per thread, median 69 words written per message. Signals: handoff 19%, instance 36%, manual_step 6%, rework 19%, stall 21%.
Sample quotes:
- (stall) "It doesn't look like it's been pathed for HPL and CHAN."
- (stall) "The contract is currently out of balance by the total volume at these two meters so if you could fix this by early tomorrow morning"
- (stall) "Can you let me know if we need to book fuel on this contract and what needs to be done on days where we have no flow?"
- (stall) "Have the two of you been able to get the deal in for the sale of the Centana storage to AEP?"
- (stall) "Have you seen the CILCO adjustements come through that were discussed in the meeting we had last month?"
- (stall) "I am uncomfortable putting a deal out there without more details."

## outage-shut-in-and-cut-notices: Pipeline outage, shut-in and cut handling
Description: Handling pipeline maintenance outages, meter shut-ins, supply cuts and force majeure that change nominations.
Automation idea: Template for outage notices that lists affected meters and dates and auto-creates a nomination hold list for schedulers.
Measured by code: 23 threads, 1.0000 per month, 1.3 messages per thread, median 53 words written per message. Signals: handoff 9%, instance 81%, stall 9%.
Sample quotes:
- (stall) "Therefore, I am sending this e-mail to see if anyone else can give me some advise on the contents of the notification letter that I need to send out."
- (stall) "Please let us know as soon as possible."
- (stall) "He said force majeure letters were sent to your attention."
- (handoff) "You will need to coordinate these flow changes with the Facilities."
- (handoff) "Can you please go through and prioritize the list by pipeline name and send that back to me"
- (handoff) "Gary suggested that the deal maker contact these producers verbally, and then Connie Sutton will follow up with written notice."

## pnl-and-month-end-close: P&L reporting, officialization and month-end close
Description: Daily and monthly P&L reconciliation, book officialization, origination, PMA, liquidation support and month-end close activities.
Automation idea: Close checklist with a dated task list and automated reminders for officialization, top pages and flash files, plus a reconciliation template for P&L differences.
Measured by code: 75 threads, 2.7778 per month, 1.1 messages per thread, median 22 words written per message. Signals: handoff 7%, instance 61%, rework 12%, stall 20%.
Sample quotes:
- (stall) "Can you guys help try to resolve these differences?"
- (stall) "Please let me know when this is done so I can let Shannon McPearson know that she needs to re-run the February Liquidations."
- (stall) "Could you please read this request and get back to Mark with the info ASAP?"
- (stall) "We are still unable to provide support out of ERMS for the liquidations relating to transport."
- (stall) "we have not received the P&L top pages or curve shift reports for the following regions"
- (stall) "Nagesh is waiting for me to give him the O.K. to create the CPR detail file that OA imports into their database."

## realtime-position-and-deal-entry: Position notices and Enpower deal entry
Description: Communicating long and short positions to real time and entering the resulting deals in Enpower, CAPS and Position Manager.
Automation idea: Position notice template (MW, hours, price, book) so real time can enter Enpower deals consistently.
Measured by code: 56 threads, 3.7333 per month, 1.0 messages per thread, median 48 words written per message. Signals: handoff 8%, instance 67%, manual_step 5%, rework 8%, stall 12%.
Sample quotes:
- (stall) "I never received a confirmation of the May, June and July forward gas purchase"
- (stall) "Did you ever send out the DPR for Feb 13th?"
- (stall) "We are currently missing the deal sheet for 12/30/01 to 01/01/02."
- (stall) "Please find attached an excel spreadsheet of Bloomberg deals I can't seem to match up with our deals in Enpower."
- (stall) "We are off in position manager at Mid Columbia because of Enron Canada."
- (stall) "We had a variance in the SAR for the West BOM Book on Friday night."

## realtime-power-scheduling: Real-time power scheduling and ISO settlement
Description: West power real-time desk schedules, CAISO and utility calls, tags, cuts, transmission, congestion revenue and finals.
Automation idea: Hourly and nightly checkout checklist with a standard cut and schedule-change log template.
Measured by code: 87 threads, 9.6667 per month, 1.1 messages per thread, median 68 words written per message. Signals: handoff 7%, instance 60%, manual_step 4%, rework 15%, stall 14%.
Sample quotes:
- (stall) "I was not able to download HA finals from the ISO and finals were not created."
- (stall) "For yet another day we seem to be having problems including all the schedules in our EPE schedule sheet."
- (stall) "Therefore, there were no DA or HA finals created for 1/27 or the 1/28."
- (stall) "Basically, we were awarded mw's on a congestion management schedule and the published prices did not match our bids."
- (stall) "The CISO is again having difficulties reading our bids. They have been working on this for a week."
- (stall) "I would like to figure this out as soon as possible so that we can fix any problems that might exist on our end."

## recurring-reports-and-data-requests: Recurring reports and data requests
Description: Distributing recurring reports and spreadsheets and answering ad hoc data requests between desks and teams.
Automation idea: Scheduled report distribution with a maintained recipient list and a standard data request template.
Measured by code: 48 threads, 1.7778 per month, 1.0 messages per thread, median 32 words written per message. Signals: handoff 14%, instance 65%, stall 22%.
Sample quotes:
- (stall) "I accidentally failed to do the report for March 2001."
- (stall) "So far, I have only received information on Cove Point."
- (stall) "Have you had a chance to complete the Texas logistics information for the PowerPoint presentation?"
- (stall) "This is just a friendly reminder that I need the information for the Gas Logistics PowerPoint presentation by tomorrow, Friday, October 12th."
- (stall) "Fred, this info was forwarded to you a while ago."
- (stall) "Could you please let me know the status on this information as soon as possible?"

## surveys-and-time-reports: Hours surveys and time reporting
Description: Periodic hours, activity and time surveys and time reports that employees complete and managers chase.
Automation idea: Scheduled survey distribution with automatic reminders to non-respondents and a tracker of returns.
Measured by code: 20 threads, 0.8000 per month, 1.2 messages per thread, median 150 words written per message. Signals: instance 79%, rework 8%, stall 12%.
Sample quotes:
- (stall) "The deadline was Friday, 6/2, and unfortunately, very few of you responded."
- (stall) "As a reminder, today is the deadline for completion of the OPM Survey."
- (stall) "If there is a specialist in your team, we have not received a survey from this person."
- (rework) "I noticed you allocated 15 hours to the activity ES002 - Non Routine Trade Monitoring & Reporting."
- (rework) "I noticed you both attributed hours to the ES002 Activity in the hours survey."
- (instance) "Please fill out the attached activity driver survey with April numbers for your RC by end of day Thursday, May 4th."

## system-access-requests: System access and login requests
Description: Requesting, approving and troubleshooting access, badges, logins and profiles for trading and logistics systems.
Automation idea: Single access request form with approver routing and a status email to the requester.
Measured by code: 37 threads, 1.9474 per month, 1.1 messages per thread, median 42 words written per message. Signals: handoff 22%, instance 45%, rework 2%, stall 30%.
Sample quotes:
- (stall) "I still need a list of people who need Netco Sitara access for the East and Central Regions."
- (stall) "I just checked my Sitara Reports access, and I was able to login and run a report, however there are still only Enron business units there, so nothing came up on the report."
- (stall) "I get an error when I try to approve this."
- (stall) "I can calc postids for FT-NW but cannot print."
- (stall) "I don't have access to run this book."
- (stall) "I get an error when I launch the program in Access."

## system-outages-and-migrations: System outage, downtime and migration coordination
Description: Notices, planning and workarounds for system downtime, releases, data migrations and tool issues.
Automation idea: Standard outage notice template with impact, workaround and contact, sent to a fixed distribution list.
Measured by code: 30 threads, 1.1538 per month, 1.0 messages per thread, median 55 words written per message. Signals: handoff 16%, instance 45%, manual_step 6%, stall 32%.
Sample quotes:
- (stall) "It seems to me that there have been several issues recently involving data feeds from measurement."
- (stall) "When Unify was designed, how did Scotty/Mike and team plan to aid you all to manage this?"
- (stall) "I wanted to follow-up from the staff meeting this week on the item to get a representative from each of the desks, who will be the designated tester in addition to Richard."
- (stall) "There seems to be a problem with MIPS while trying to actualize the January 2000 data (Y2K related)."
- (stall) "Looks like they did not migrate the accounts over the weekend."
- (stall) "The following spreadsheets were still loaded from the ng_directory."

## unaccounted-volume-writeoff: Unaccounted volume review and write-off
Description: Unaccounted-for or unallocated volumes are reviewed and written off or moved to the Strangers contract after approval.
Automation idea: Write-off request template listing meter, volume, period and proposed contract, routed for approval with the decision logged.
Measured by code: 22 threads, 1.5714 per month, 1.1 messages per thread, median 83 words written per message. Signals: handoff 20%, instance 52%, stall 28%.
Sample quotes:
- (stall) "Pat, Troy Klussman was wanting to know when you would have something on the gas loss request below."
- (stall) "Previously, these volumes have been placed on the Strangers Agreement, but, I don't know that that is correct."
- (stall) "Volume Mgmt had previously requested a deal to cover these volumes from someone, but never received one."
- (stall) "Deal #120891 was at that meter during 12/99 production month, but it expired on 12/31/99."
- (stall) "Deal #254839 was at the meter prior, but it expired on 5/21/00."
- (stall) "I need your help in resolving this issue."

## volume-imbalance-reconciliation: Volume variance and imbalance reconciliation
Description: Reconciling volume differences, imbalances, OBA and interconnect variances with counterparties and internal groups.
Automation idea: Variance report that compares nominated, scheduled and actual volumes per meter and contract and flags differences over a threshold with a prefilled counterparty email.
Measured by code: 67 threads, 2.4444 per month, 1.1 messages per thread, median 66 words written per message. Signals: handoff 12%, instance 46%, manual_step 2%, rework 10%, stall 29%.
Sample quotes:
- (stall) "Could you please look into this for me?"
- (stall) "I have sent several emails, faxed the daily's and left voice messages, but have not received any updates to this issue."
- (stall) "Below is a list of the major items that are still outstanding on the interdesk/interconnect report for 1999 and 2000 that is impacting the intercompany cleanup for SAP implementation."
- (stall) "We are not receiving timely information from the Hub regarding our Park and Lend Agreement."
- (stall) "We need to resolve this imbalance."
- (stall) "El Paso still has not indicated the daily volume yet."
