# SOP: Handling gas nomination and pathing changes

The email archive shows 64 threads (71 messages) about nomination and pathing changes from 1999-12 to 2002-02, or 2.37 per month, with an observed automation opportunity of 0.4 hours/month ($34/month). Observed reply gaps had a median of 2.4 h and a p90 of 167.7 h, with 3 gaps over 48 h. This SOP targets the problems seen in those threads, such as unpathed volumes [S7] and flow without a nomination [S3].

## Purpose
Get each new or revised nomination, volume estimate or pathing request entered correctly, with a named owner, before it causes a scheduling gap or correction.

## Scope
- New and revised nominations, volume estimates and pathing requests.
- Point changes, unpathing, re-pathing, pool terminations, and related deal or pricing mismatches.
- Entry in the scheduling systems (for example, Sitara [S13]) and any spreadsheets that track the same volumes [S15].

## Roles
- **Scheduler (owner):** Takes the request, makes the change, verifies it and confirms back to the requester.
- **Requester:** Supplies the deal, meter or point, volume and effective dates.
- **Escalation contact:** Assigns unowned items and decides when a reply is overdue. Assumption: this is the scheduling team lead.

## Procedure

### 1. Take ownership
1. Log the request with the requester, date received and any deadline. Assumption: the team keeps a shared log of open requests.
2. Name one scheduler as owner. Do not leave a shipper unpathed while its assignment is unclear [S7]. If you cannot tell who owns it, send it to the escalation contact the same day.
3. Reply to status requests with the current state and the next action [S8].

### 2. Collect the details
4. Record the deal number, shipper or counterparty, pipeline, meters or points, volume, price basis, and effective dates or production months.
5. List anything missing, such as a transport number [S6], and ask the person who holds it. Keep the item open until it arrives.

### 3. Check before changing
6. Compare the request with the current nomination and note each difference.
7. Check that the deal is active for every production month requested. Pathing an expired deal late has caused a bridgeback error [S12].
8. Check that every required month is pathed on every required pipeline [S1].
9. Check that flowing meters have a nomination [S3].
10. Check that each allocation, including fuel, has matching scheduled volume [S2].
11. Check that the price basis agrees between the base deal, the system and the request [S13] [S14].

### 4. Make the change
12. Enter the change in the scheduling system with its effective date.
13. For point changes, record the old point, new point and gas day [S11].
14. For unpathing or re-pathing, record what was removed, where the gas now moves and the effective date [S10].
15. For pool terminations, confirm the pools are inactive and record the effective date [S9].
16. Update any related spreadsheet at the same time [S15].

### 5. Verify and confirm
17. Reopen the entry and check points, volume, price basis and months against the request.
18. Send the requester a confirmation stating what changed, the effective date and anything still open.

## Exceptions and escalation

| Situation | Action |
|---|---|
| A counterparty has not replied and there is a deadline | Try both phone and email [S5]. Escalate before the cutoff, and state what happens if no answer arrives, such as bypassing the gas by 4pm [S4]. |
| Gas is flowing without a nomination | Treat as urgent. Identify the meters and month, assign an owner and enter or request the nomination [S3]. |
| An allocation exists but nothing is scheduled | Confirm the volume with the sender, then schedule it or record why not [S2]. |
| A shipper or month is unpathed and has no owner | Send to the escalation contact for assignment [S7]. |
| The deal has expired for the month requested | Do not path it until the deal dates are resolved with the requester [S12]. |
| System pricing differs from the intended pricing | Confirm the correct basis, correct the deal and tell the requester [S13] [S14]. |
| A required number or document is still outstanding | Follow up with its holder [S6]. Assumption: escalate if there is no reply within one business day, or sooner if gas flow is affected. |

## Done when
- [ ] One owner is recorded.
- [ ] The deal is active for all months changed.
- [ ] All required months, pipelines and meters are pathed and nominated.
- [ ] Allocations match scheduled volumes, or the difference is explained.
- [ ] Price basis matches the request.
- [ ] The scheduling system and related spreadsheets agree.
- [ ] The requester has received confirmation.
- [ ] Open items have an owner and a follow-up date.

## Sources
- [S1] farmer-d/logistics/102 "Daren - what about February 2000? It doesn't look like it's been pathed for HPL and CHAN."
- [S2] farmer-d/logistics/1146 "Loraine sent an allocation for fuel that is not scheduled."
- [S3] farmer-d/logistics/1474 "Daren - There is flow at meters 6387 & 5192 for Oct. without a nom."
- [S4] farmer-d/logistics/1530 "If we don't hear by 4pm, we are supposed to bypass the gas"
- [S5] farmer-d/logistics/1532 "Well- I have officially NOT heard from Hilcorp after numerous voice and email messages."
- [S6] farmer-d/logistics/1539 "I am still waiting on a transport number from lori Allen in your shop, but I thought I would send the BV for December."
- [S7] farmer-d/logistics/640 "HPL Operational - This Shipper on HPL has been left unpathed for December and January 1. Who is this assigned to?"
- [S8] farmer-d/logistics/97 "Daren - can you please let me know the status on this for 02/2000? Thanks, Gloria"
- [S9] farmer-d/logistics/17 "I have terminated about 12 to 13 inactive inter pipe/internal pools effective 12/01/01."
- [S10] farmer-d/logistics/191 "We unpathed the gathering agreement and brokered the HPL purchase to the TU tickets and moved the gas on our transport on GEPL to the plant, effective April 1."
- [S11] farmer-d/logistics/2072 "I changed points on this deal from PGTT-TECO Waha 18002800 to PGTT-TECO Katy 20606100 for the 2nd."
- [S12] farmer-d/logistics/63 "I show you pathed deal 951474 on 8/23/01 for production months January and February 2001. This deal expired 12/31/00, and the late pathing has caused a bridgeback error for January and February 2001."
- [S13] farmer-d/logistics/721 "As Sitara currently stands, 500 of the 10,000 for EGP Fuels will be at Gas Daily."
- [S14] farmer-d/logistics/73 "The pricing on the base deal should also be based on GD. I have changed the price to GDP."
- [S15] farmer-d/logistics/1001 "I've made the change in my spreadsheet."
