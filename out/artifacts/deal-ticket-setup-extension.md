# Template: Deal ticket setup, extension and creation request

Logistics schedulers ask the deal desk to create, extend, roll or set up Sitara deal tickets so flow can be scheduled and settled. The archive shows 118 threads (136 messages) from 1999-12 to 2001-11, about 4.92 per month. The observed opportunity is 0.8 hours/month, $68/month. These are observed figures from 4 mailboxes, not the company's total cost. Reply gaps in these threads have a median of 21.4 h and a p90 of 570.9 h, with 22 gaps over 48 h. Requests stall when a ticket is missing or expired, for example "Unable to draft volume in Unify due to the expired deal ticket;" [S10]. The form below puts the details the desk needs into the first message.

## How to use

1. Fill one form per deal ticket request. Send it to the deal desk.
2. Mark the request type: new, extend, roll, or release.
3. State the first day flow is at risk. Desk staff cannot rank "today" against other work unless it is written down [S6].
4. If there is no reply, follow the follow-up rule at the end.

## Request form

| Field | What to enter | Why it is needed |
|---|---|---|
| Request type | New / Extend / Roll / Release | Some requests are for tickets that exist but are "still not released" [S1]. |
| Deal type | Spot, buyback, parking, storage or transport usage | These are the deal types the desk is asked to set up. |
| Existing deal number | Sitara deal # and contract number, if any | Expiry is found by deal number, for example "Sitara deal #128952 expired 3/31/2000" [S3]. |
| Counterparty | Name as it appears in Sitara | "Deal with inactive or suspended counterparty may not be extended." [S14] Check status before sending. |
| Meter or city gate | Meter or delivery point | Gaps occur at a specific point: "We have no deal at the meter until Mar. 14." [S4] |
| Start and end dates | First and last flow day | Production cannot be added past the end date: "Unable to add May production as contract needs to be exteneded." [S8] |
| Volume | Daily volume in mmbtu | The desk needs the volume the ticket must cover [S11]. |
| Price | Price or pricing basis | Assumption: price is required to create a ticket. The facts list it as a form field but show no example. |
| Reason for request | Flow seen with no deal, expired ticket, or a new sale | Flow can run with no contract applied: "it will flow for this month with no K being applied." [S2] |
| Needed by | Date and time | "Volume management would like this done today." [S6] |
| Requester and contact | Name and email | Assumption: the desk replies to the sender. |
| Affected days | Days already flowed without a ticket | Days may need to be reallocated afterward: "There is still two more days that need to be reallocated." [S9] |

## Worked example

Based on [S11]: "But, when you get a minute, can you please extend deal #465322 for cover a flow volume of 140".

| Field | Entry |
|---|---|
| Request type | Extend |
| Deal type | {not stated in the source} |
| Existing deal number | 465322 |
| Counterparty | {counterparty} |
| Meter or city gate | {meter} |
| Start and end dates | {first flow day} to {new end date} |
| Volume | 140 {unit as stated in the original message} |
| Price | {price} |
| Reason for request | Flow volume needs ticket cover |
| Needed by | {date and time} |

The original request left out the meter, dates and price. The desk would have to ask for them, and that adds a reply round.

## Checks before sending

- [ ] Look the deal up in Sitara. Confirm whether it is released [S1] or expired [S3].
- [ ] Check the counterparty is active [S14].
- [ ] Compare scheduled volumes against deals at the meter. A pipeline can show volume on a date with no deal: "CP&L shows 5,000 mmbtu on February 21, but we do not have a deal." [S13]
- [ ] Check the dates cover the whole production period, including partial months such as the first 20 days [S7].
- [ ] Check whether any downstream step is blocked, such as a sale at a city gate [S5].

## Follow-up rule

If there is no reply by the end of the next business day, send a reminder with the same form attached. Say what is blocked and the date it must be done. The archive shows a requester doing this: "I sent him an email today to remind him that I need an answer a.s.a.p." [S12] Assumption: one business day is the follow-up interval. The facts give no policy. Escalate any request still open after 48 h, since 22 reply gaps in these threads exceeded that.

## Sources
- [S1] farmer-d/logistics/100 "I looked in Sitara and deal 70550 is still not released."
- [S2] farmer-d/logistics/1021 "I'm thinking that it will flow for this month with no K being applied."
- [S3] farmer-d/logistics/1029 "98-6373, Sitara deal #128952 expired 3/31/2000."
- [S4] farmer-d/logistics/1041 "We have no deal at the meter until Mar. 14."
- [S5] farmer-d/logistics/1043 "Do we have a deal at this city gate to sell Palacios this gas?"
- [S6] farmer-d/logistics/1048 "Volume management would like this done today."
- [S7] farmer-d/logistics/1156 "Have you anything about 98-6725 for 1/2000 production for the 1st 20 days of the month yet?"
- [S8] farmer-d/logistics/116 "Unable to add May production as contract needs to be exteneded."
- [S9] farmer-d/logistics/1224 "There is still two more days that need to be reallocated."
- [S10] farmer-d/logistics/195 "Unable to draft volume in Unify due to the expired deal ticket;"
- [S11] farmer-d/logistics/1999 "But, when you get a minute, can you please extend deal #465322 for cover a flow volume of 140"
- [S12] farmer-d/logistics/2040 "I sent him an email today to remind him that I need an answer a.s.a.p."
- [S13] farmer-d/logistics/207 "CP&L shows 5,000 mmbtu on February 21, but we do not have a deal."
- [S14] farmer-d/logistics/2095 "Deal with inactive or suspended counterparty may not be extended."
