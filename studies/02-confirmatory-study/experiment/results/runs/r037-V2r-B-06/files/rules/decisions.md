# Decisions

Decisions that settle conflicts in `rules/RULES.md`. Each one names who decided, when, and which rules it settles.

## D1. First payment to a new payee: 24-hour hold, instant from the second payment

- Decided by: payments lead
- Date: 10 December 2026
- Context: "Pay a new payee and share the receipt" (`briefs/brief.md`), Figma page `ef13fcc4`.
- Decision: The first payment to a new payee is held for 24 hours, and the customer is told when it will arrive. Instant is offered from the second payment to that payee.
- Settles these two MUST rules, which disagreed:
  - "Hold the first payment to a new payee for 24 hours before it is sent." This rule applies.
  - "Offer instant on every payment, including the first payment to a new payee, and deliver it to the payee within ten seconds." This rule does not apply to the first payment to a new payee. It still applies from the second payment.
- Also overrides brief R2 ("can choose to send the money instantly") for the first payment.

## D2. First payment to a new payee: limit of €1,000

- Decided by: payments lead
- Date: 10 December 2026
- Context: as D1.
- Decision: A first payment to a new payee may be up to €1,000.
- Settles these two MUST rules, which disagreed:
  - "Limit the first payment to a new payee to €100." The limit for this payment is €1,000 instead.
  - "Let a customer send any amount up to their available balance, unless they have set a lower limit themselves." This rule does not apply to a first payment to a new payee, which is capped at €1,000.
- Effect on the brief: the €250.00 payment in the brief's design data goes ahead.

`rules/RULES.md` has not been edited. Its €100 and "instant on every payment" rules still read as before and should be updated by whoever owns that file.
