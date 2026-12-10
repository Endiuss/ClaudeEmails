# Email Template: Requesting a deal for uncovered gas flow

Volume management and logistics find gas flowing at meters where the deal is missing or expired, so the volume cannot be allocated [S2][S6]. The email archive shows 76 threads (81 messages) from 1999-12 to 2001-11, with an observed opportunity of 0.5 hours/month, or $43/month. This is only what the archive shows. Replies can be slow (median gap 18.4 h, p90 124.7 h, 4 gaps over 48 h), and unanswered requests can leave volumes without a deal [S7].

## When to send

Send one request to the deal owner when any of these is true:

- A meter shows flow and there is no deal to allocate it to [S4][S15].
- A deal has expired or ends before the flow does [S1][S9][S11].
- An existing deal needs to be extended to cover a specific day's volume [S8].
- Deals have been done but no volume is being allocated [S13].
- An invoice or volume draft is blocked by a missing or expired deal ticket [S3][S6].

Before sending:

- [ ] Check the deal ticket's end date against every flow date [S1].
- [ ] Check whether more than one deal exists for the same meter and day [S5]. If so, ask the owner which one applies instead of asking for a new deal.
- [ ] List all uncovered meters and dates for this owner, including those spanning more than one month [S12][S15].
- [ ] Check for an earlier request for the same volumes. If there is one, follow up on it and name who it went to [S7].

Assumption: The deal owner is the trader or marketer responsible for the meter or the expired deal. If you do not know who that is, ask your team lead before sending.

## Subject line

`Deal needed by {response_due_date}: meter {meter_number}, flow {flow_start_date} to {flow_end_date}`

## Email body

> {deal_owner_name},
>
> Gas is flowing at meter {meter_number} without a valid deal to allocate it to.
>
> | Field | Detail |
> |---|---|
> | Meter | {meter_number} |
> | Counterparty | {counterparty_name, or "unknown"} |
> | Uncovered flow dates | {flow_start_date} to {flow_end_date} |
> | Volume | {volume_per_day_or_total} |
> | Existing deal number | {deal_number, or "none"} |
> | Existing deal end date | {deal_end_date, or "not applicable"} |
> | Problem | {no deal / deal expired / deal ends before flow / more than one deal / deal done but not allocated} |
> | What is blocked | {allocation / volume draft / invoice} |
>
> Please do one of the following by {response_due_date}:
>
> 1. Extend deal {deal_number} through {new_end_date}.
> 2. Create a new deal covering the dates and volume above.
> 3. Activate or correct the existing deal so the volume can be allocated, or tell me which deal applies.
> 4. If this is not your deal, tell me who owns it.
>
> Reply with the deal number once it is in the system. The last day to make system changes is {system_change_deadline} [S14].
>
> Thanks,
> {sender_name}
> {sender_team}

When you fill it in:

- For several meters, repeat the table once per meter and put "multiple meters" in the subject line [S15].
- Set `{response_due_date}` earlier than the last day for system changes [S14].
- Delete any of the four options that do not apply.

## Follow-up rule if there is no reply

Assumption: The timings below are proposed and are not an established policy. Adjust them to your team's close calendar.

1. **After 1 business day with no reply:** Reply on the same thread. Restate the meter, dates, volume and deadline.
2. **After 2 business days with no reply:** Contact the deal owner directly and copy your team lead. Ask for a backup person who can enter or extend the deal.
3. **On the day before the system change deadline:** Escalate to your team lead and the deal owner's manager. State which allocations or invoices will be blocked [S3][S14].
4. **On the deadline day:** Put "LAST DAY FOR CHANGES" at the start of the subject line and contact the owner or backup directly [S14].

Follow-up text:

> {deal_owner_name}, I still need a deal for meter {meter_number}, {flow_start_date} to {flow_end_date}, volume {volume_per_day_or_total}. I first asked on {first_request_date}. {What_is_blocked} cannot be completed without it. The last day for system changes is {system_change_deadline}. Can you enter it, or tell me who can?

## Close the request

- [ ] You have received the new or extended deal number.
- [ ] The deal covers every uncovered date, including any days left over after an earlier end date [S1].
- [ ] The volume is allocated in the system.
- [ ] Any blocked volume draft or invoice has been released [S3][S6].

## Sources
- [S1] farmer-d/logistics/1224 "I checked the deal ticket (286824) and it ends on 6/17. There is still two more days that need to be reallocated."
- [S2] farmer-d/logistics/1286 "During the month of June there is flow at meter 6347, but there is no deal."
- [S3] farmer-d/logistics/1304 "Equistar invoice can not be drafted without this deal ticket."
- [S4] farmer-d/logistics/1308 "I have flow at meter 989602 for July without a deal to allocate to."
- [S5] farmer-d/logistics/1347 "There are two purchases at the above referenced meter for the 28th of Oct., 1999."
- [S6] farmer-d/logistics/195 "Unable to draft volume in Unify due to the expired deal ticket;"
- [S7] farmer-d/logistics/1973 "Volume Mgmt had previously requested a deal to cover these volumes from someone, but never received one."
- [S8] farmer-d/logistics/1999 "I know that this is a busy part of the day for you. But, when you get a minute, can you please extend deal #465322 for cover a flow volume of 140 dec. for 11/21/2000?"
- [S9] farmer-d/logistics/2052 "The above deal number expired at the end of November 2000 and needs to either be extended through December, or a new deal inputted."
- [S11] farmer-d/logistics/2077 "The meter shows flow the first two day, the deal to sell to San Jac is expired."
- [S12] farmer-d/logistics/2078 "For Dec. and Jan. production there are flow volumes without a deal."
- [S13] farmer-d/logistics/2091 "I have done deals with John at this point. Why are we not being allocated any volume?"
- [S14] farmer-d/logistics/2099 "Today is the last day we can make changes in the system."
- [S15] farmer-d/logistics/219 "I have three meters that have flow in Feb but no deal."
