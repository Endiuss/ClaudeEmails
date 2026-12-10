# Checklist: Deal book moves and rebooks

This checklist covers moving, flipping, rebooking or zeroing out deals between trading books, including bankruptcy and counterparty-driven moves. The archive shows 45 threads (49 messages) from 2000-08 to 2002-02, about 2.37 per month. The observed opportunity is 0.6 hours/month, $51/month. These figures are observed in 4 mailboxes only, so they are a floor and not the company's total cost. Threads stall on missing lists and manual moves [S2] [S9]. The median reply gap is 4.2 h, but 3 gaps ran over 48 h.

## 1. Receive and scope the request

- [ ] Get the deal list as an attached file, not in the email body. Check: a final list is in hand before any calcs start, because work waits on it otherwise [S2].
- [ ] Confirm the source book, the target book and the reason (bankruptcy, counterparty change, flip). Check: do not assume the impact of the move; ask [S11].
- [ ] Compare the list against the invoice or source report. Check: missing deals surface early. One thread found at least 10 deals missing from an invoice [S3], and another asked why a deal was not on the list [S4].
- [ ] Check which books actually hold deals to move. Check: list only the books where deals were found [S14].

## 2. Choose who moves the deals

- [ ] If only a few deals are involved, ask the Risk groups to move them. Check: small bankruptcy moves were handed to Risk rather than IT [S13].
- [ ] If many deals share the same change, ask whether they can be changed systematically. Check: a manual move by risk was estimated at a day or more [S9], and a bulk change was requested [S7].
- [ ] Assumption: a scripted bulk move with a before/after report is the target state. The sources only show the request for a systematic change [S7].

## 3. Make the move

- [ ] Zero out the deals instead of killing them. Check: a killed deal causes a problem in Unify if paths are attached to it [S12].
- [ ] Move the deals in every system that holds them. Check: deals unwound in TAGG but not in Sitara caused rework [S5].
- [ ] Record the move on the thread, naming the book (for example, "moved the deals ... on WGR") [S8].
- [ ] For bankruptcy book moves, note that the bankruptcy book cannot be calculated for a while after the translation. Plan a cross-reference the next morning [S1].

## 4. Notify and hand off

- [ ] Tell Logistics about the move. Check: Logistics must call Stacey Richardson in contracts if volumes flowed after 11/30 on these deals [S10].
- [ ] Communicate any deal booked to the East quickly [S15].
- [ ] Ask the owner to confirm no deal remains with ECC and a third counterparty in the book. Check: such deals mess up invoicing and settlement [S6].

## 5. Verify and close

- [ ] Cross-reference the moved deals against the calcs and the final list [S1] [S2].
- [ ] Compare before and after deal lists and get sign-off from the requester.
- [ ] Follow up on any request with no reply. Assumption: follow up after 48 hours, because 3 gaps in these threads ran over 48 h.

## Sources
- [S1] giron-d/inbox/94 "Because of the translation to the bankruptcy book, we can not calc the bankruptcy book for a while, so we will cross reference those in the morning."
- [S2] giron-d/inbox/95 "I am still waiting on a final list to cross reference with our calcs."
- [S3] giron-d/sent/108 "I'm missing at least 10 deals from the April 2001 Nymex invoice, and I want to"
- [S4] giron-d/inbox/42 "can you tell me why EH6453.2 is not on the list?"
- [S5] giron-d/sent/294 "We have had a few recent instances where deals have been unwound in TAGG and not in Sitara."
- [S6] giron-d/sent/407 "Could you please make sure that there aren't any more deals with ECC and a third counterparty in this book as it messes up invoicing and settlement."
- [S7] farmer-d/logistics/1371 "Is there a way that you can change all of these deals systematically?"
- [S8] farmer-d/logistics/2108 "so I moved the deals to reflect this on WGR"
- [S9] giron-d/inbox/85 "I am afraid it would take at least a day for risk to move manually"
- [S10] farmer-d/logistics/3 "Logistics, as stated in earlier e-mails, call Stacey Richardson in contracts if any volumes have flowed after 11/30 on these deals."
- [S11] farmer-d/logistics/4 "Let's not assume what impact this will have."
- [S12] farmer-d/logistics/5 "If a deal is killed it poses a problem for us in Unify if there are any paths associated with the deal; therefore, we request the deals be zeroed out."
- [S13] giron-d/inbox/76 "There aren't enough deals to involve IT, so can you please have your Risk groups move the attached deals to the Bankruptcy books."
- [S14] giron-d/sent/114 "These were the only books that I found deals to be flipped."
- [S15] giron-d/sent/384 "it is extremely important that any deal booked to the East is communicated quickly"
