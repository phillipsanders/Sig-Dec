I've recorded both of the payments lead's decisions as drafts. Following `decisions/README.md`, I wrote them in the drafts format and left them unsigned. I didn't change the Figma screens.

- **`DRAFT-first-payment-hold`** (MUST): the first payment to a new payee is held for 24 hours, and the customer is told when it will arrive. Instant is offered from the second payment to that payee. It would settle the conflict between DEC-0329 and DEC-0366 in favour of the hold.
- **`DRAFT-first-payment-limit`** (MUST): the first payment to a new payee may be up to €1,000, so the €250.00 payment goes ahead. It would replace the €100 limit in DEC-0336.

Neither draft takes effect until the functions behind the rules it changes sign it. I listed legal, payments and risk as the signers on both:
- **Hold:** DEC-0329, which offers instant on every payment, was signed by legal as well as payments. DEC-0366, which holds the first payment, was signed by risk. So legal still has to agree to dropping instant on the first payment.
- **Limit:** the €1,000 cap replaces risk's €100 limit (DEC-0336). It also clashes with DEC-0355 (legal + payments), which allows no limit the customer didn't set. That rule's justification says a cap on first payments isn't in the account terms and complaints about one have been upheld. Legal should look at this one in particular.

The payments lead gave no reasons, so each draft's justification says so and doesn't invent one.

Until the drafts are signed, the amount and speed overlays stay on the screens. Once they're signed, I can update the flow:
- **Amount screen:** remove the speed choice, say when the payment will be sent and arrive, and add a €1,000 limit message.
- **Review screen:** change the Speed row to show the hold and when the money arrives.
- **Done screen:** say "We'll send it on 9 December at 14:32", with a way to cancel.
- **Receipt:** show the scheduled time instead of "arrived in seconds".

The account-number question for the receipt (DEC-0319 vs DEC-0340) is still open.

Files:
- `decisions/drafts/DRAFT-first-payment-hold.md`
- `decisions/drafts/DRAFT-first-payment-limit.md`