I've recorded both decisions in `rules/RULES.md`, so the four rules that were contradicting each other now agree:

- **Joint accounts:** the joint-account rule now says to send the other holders a request to close, and to close the account when they accept.
- **Payments on their way:** the rule that kept an account open until payments settle now says the account closes the day after the last payment arrives, and the customer is told which day.
- **Closing today:** the rule now says "on the day the customer asks, unless a payment is on its way".
- **Closing on your own:** the rule now says a joint account closes when the other holders accept, and an account with a payment on its way closes the day after the last payment arrives. I took out "on their own" and "not making the closure wait on someone else", because they contradicted the decision.

I copied the four old wordings into `rules/rules-archive.md` with a note saying the savings lead replaced them on 10 December 2026.

**Not done:** the Figma screens still show the old version. "Closes today", "Rainy day savings is closed" and Alex as a joint holder who is only told are all still there, with their pink overlays. For this account, the new rules mean:
- Closing sends Alex a request instead of closing the account.
- The account closes on 11 December at the earliest, the day after Priya Shah's €200.00 arrives.
- The last screen becomes "Request sent to Alex Moreau" and says when the account will close, not "closed".

Should I rebuild the review, dialog and last screens to match?

**Two questions for the savings lead:**
- **If both apply, which date wins?** If Alex accepts before 10 December, does the account close on 11 December? If Alex accepts later, does it close the day Alex accepts? My reading is that it closes once both conditions are met, but I haven't written that into the rules.
- **Does a scheduled payment count as "on its way"?** If the €450.00 rent transfer due on 15 December stays on this account, it could push the closing date back. That depends on the cancel-or-move question about the transfer, which is still open.