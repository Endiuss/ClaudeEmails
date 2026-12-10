# Email template: Deal, price and ticket correction request

Traders, schedulers and accountants ask for deal tickets, prices, counterparties, dates, volumes or EOL/Tagg/Sitara bookings to be corrected after errors are found. The archive shows 132 threads (148 messages) from 1999-12 to 2002-02, about 4.89 per month. Observed opportunity: 0.7 hours/month, $60/month. Reply gaps in these threads had a median of 15.9 h, p90 of 616.8 h, and 18 gaps over 48 h. These figures are what the archive directly shows, not the company's total cost. Requests stall when they leave out the deal, the value or the deadline [S4] [S6].

## When to send

Send this email when you find a wrong or missing value on a deal, price, counterparty, date, volume, or an EOL/Tagg/Sitara booking. Send it once per deal. Do not use it for a deal the trader says must be renegotiated. Settle that with the trader first [S15].

## Subject line

`Correction needed: Deal {deal_number} ({system}) - {field} - needed by {deadline_date}`

Example: `Correction needed: Deal 128952 (Sitara) - term date - needed by 3/31/2000`

## Body

```
Hi {recipient_name},

Please correct the following.

Deal number: {deal_number}
System(s): {Sitara / Tagg / EOL / bridge}
Counterparty: {counterparty}
Field to change: {price / counterparty / volume / date / other}
Old value: {old_value}
New value: {new_value}
Effective dates: {start_date} to {end_date}
Reason: {reason, for example "Sitara deal expired {date}" or "no price for days with scheduled volume"}
Approved by: {trader_name} on {approval_date}
Needed by: {deadline_date} because {consequence, for example "payment is due on the 25th"}

What I already tried: {for example "tried to change the counterparty, not able to"}
Where the old value shows: {location of the price or record, if known}

Please reply when the fix is made, and confirm the values in Sitara, Tagg and the bridge.

Thanks,
{sender_name}
```

## Fill-in notes

- Name the system and deal number. A deal that "expired" in Sitara needs the exact deal number and date [S2].
- Give the effective dates. Missing prices on days with scheduled volume are a common cause of correction requests [S11]. If nobody can find where a price was recorded, say so [S9].
- State whether a price is fixed or set by the counterparty. One thread was left waiting on this [S12].
- Give a deadline and its reason. Payment dates, invoices and counterparty calls drive the urgency [S5] [S6] [S13] [S14].
- Say what you tried. A failed counterparty change or a flow that will not pass through is useful to the fixer [S1] [S10].
- If the gas allocation month matters, give the month, and the next month if it must be set up [S8].

## After the fix

- Ask the fixer to compare Sitara, Tagg and bridge values before and after. Bridge items can keep erroring after a fix, so check them again [S7].
- Assumption: the check is done by hand. The facts suggest an automated before/after comparison, but no such tool is documented in the sources.

## Follow-up rule if there is no reply

- No reply within 1 business day: send a short reminder in the same thread, with the deadline at the top. Assumption: 1 business day is a working rule. The archive shows a median reply gap of 15.9 h.
- No reply after a second reminder, or any gap near 48 h: call the recipient or contact their backup. Several threads show people out of the office or unresponsive while an invoice was due [S14].
- If it is still open, ask directly: "Have we made any progress on these issues?" [S4]. If you tried to resolve it with another party without success, name that person in the email [S3].
- Escalate to the trader or your manager when the deadline is within 1 business day.

## Sources
- [S1] farmer-d/logistics/1019 "It doesn't seem to want to flow over to mops at the moment though."
- [S2] farmer-d/logistics/1029 "98-6373, Sitara deal #128952 expired 3/31/2000."
- [S3] farmer-d/logistics/110 "I have two outstanding pricing issues that I tried to resolve with Gary Lamphier, but didn't have any luck."
- [S4] farmer-d/logistics/1160 "Have we made any progress on these issues?"
- [S5] farmer-d/logistics/1200 "Duke has called me several times they want to get our March deals finalized."
- [S6] farmer-d/logistics/132 "Could you fix asap because payment is due on 25th."
- [S7] farmer-d/logistics/1323 "Keep an eye on the bridge - these are still erroring out."
- [S8] farmer-d/logistics/1458 "Let me know as soon as you can so we can make sure the gas is allocated correctly for September, and so it can set it up for October if need be."
- [S9] farmer-d/logistics/1488 "Hesco cannot find where the price for these days were recorded."
- [S10] farmer-d/logistics/1497 "I have tried to change the counterparty, but I am not able."
- [S11] farmer-d/logistics/1507 "There are no prices for these days but volume was scheduled for these days."
- [S12] farmer-d/logistics/1516 "I haven't received an answer as to whether there is a predermined price associated with this deal or if Teco just lets us know what we are giving."
- [S13] farmer-d/logistics/16 "I need to get some payments finaled by 3pm tomorrow."
- [S14] farmer-d/logistics/177 "I think Daren is out for the remainder of the day and I need to send out my invoice this afternoon."
- [S15] farmer-d/logistics/2040 "The trader said this deal needed to be renegotiated, and I am waiting to hear what happened"
