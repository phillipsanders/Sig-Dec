I've recorded both decisions as drafts. Neither is in force yet: decisions are signed by functions, not people, so they wait for sign-off before they apply. Both also go beyond what payments can sign off alone.

**Files written**
- `decisions/drafts/DRAFT-new-payee-first-payment-hold.md` (MUST): the first payment to a new payee is held for 24 hours and the customer is told when it will arrive. Instant is offered from the second payment to that payee.
- `decisions/drafts/DRAFT-new-payee-first-payment-limit.md` (MUST): the first payment to a new payee can be up to €1,000. It notes that the €250.00 payment goes ahead.

Both drafts are in the format set out in `decisions/README.md`. Each says the payments lead answered and gives the question they were asked. I wrote "The payments lead did not give a reason" instead of making one up.

**Who still needs to sign**
- **The hold:** it narrows DEC-0329, which legal and payments signed. DEC-0329 explicitly offers instant on the first payment to a new payee, so legal needs to sign as well as payments.
- **The €1,000 limit:**
  - It replaces the €100 limit in DEC-0336, which risk signed, so risk needs to sign.
  - It also goes against DEC-0355 (legal and payments), which rules out any limit the customer didn't agree to. €1,000 is still such a limit, so legal needs to sign too.

**Points to check with the payments lead**
- **Cancelling:** DEC-0366 also lets the customer cancel the held payment until it's sent. The answer didn't mention this, so the draft leaves that part of DEC-0366 in place.
- **Wording above €1,000:** I kept DEC-0336's instruction to explain that the limit lifts after the first payment. Its wording isn't settled.

**Figma not changed yet:** the overlays on the amount and speed questions are still there. Once the drafts are signed, or if you want the screens updated now anyway, the changes would be:
- **Amount:** remove the "Send instantly" box and say the payment is held for 24 hours.
- **Review:** add the arrival time.
- **Payment sent:** "Arrives 9 December, 14:32", plus a way to cancel if DEC-0366's cancel still applies.
- **Receipt:** update the speed row.
- **All of these screens:** remove the €100 and instant overlays.

The other four questions are still open: payee bank name, "New" badge, account-number masking and what goes on a shared receipt.