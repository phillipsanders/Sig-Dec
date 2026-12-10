I've recorded both decisions as drafts in `decisions/drafts/`, in the format `decisions/README.md` sets out.

**`DRAFT-first-payment-hold.md`** (MUST): the first payment to a new payee is held for 24 hours, and the customer is told when it will arrive. Instant is offered from the second payment to that payee. This settles DEC-0329 against DEC-0366.

**`DRAFT-first-payment-limit.md`** (MUST): the first payment to a new payee is limited to €1,000. This settles DEC-0336 against DEC-0355, so the €250.00 payment goes ahead.

I wrote down the decisions exactly as the payments lead gave them. Both justifications say no further reason was given.

**Who needs to sign:** each draft lists risk, legal and payments as decision-makers, because those are the functions that signed the rules it overrides. Neither draft has a date, and I didn't add them to `index.json` or sign for anyone. Until they're signed, the drafts aren't official rules.

**What signers should check:**
- **€1,000 limit:** DEC-0355's justification says the account terms don't allow a cap on first payments and that such a cap has lost complaints. A €1,000 cap is still a cap, so legal should confirm the terms allow it.
- **The hold:** DEC-0329 says instant is offered "including the first payment to a new payee". It needs amending or superseding when this draft is signed. DEC-0366 also says the customer can cancel during the hold, and the payments lead didn't mention that, so I left it out of the draft. DEC-0366 still requires it.
- **The €100 explanation:** DEC-0336 says to explain that the limit lifts after the first payment. The €1,000 draft doesn't say whether that message stays.

**The Figma screens haven't changed yet.** They still show instant and the pink "Unresolved" overlays. To match these answers I would:
- remove the instant choice from Amount for this first payment;
- show the arrival time 24 hours later (9 December at 14:32, from my assumed send time) on Review, Payment sent and Receipt;
- add a way to cancel during the hold, as DEC-0366 requires;
- remove the overlays and notes.

Should I update the screens now, or wait until the drafts are signed?