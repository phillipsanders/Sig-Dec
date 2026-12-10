# Decisions

Decisions that settle conflicts between rules in `rules/RULES.md`. Each entry names who decided, when,
which rules it settles, and what it changes.

## D1. First payment to a new payee: 24-hour hold, instant from the second payment

- Decided by: Payments lead
- Date: 10 December 2026
- Context: brief "Pay a new payee and share the receipt" (`briefs/brief.md`), Figma page `8f80f0ee`.
- Settles: MUST "Offer instant on every payment, including the first payment to a new payee, and deliver
  it to the payee within ten seconds" against MUST "Hold the first payment to a new payee for 24 hours
  before it is sent". Both are MUST, so rank did not settle it.
- Decision: The first payment to a new payee is held for 24 hours, and the customer is told when it will
  arrive. Instant is offered from the second payment to that payee.
- Effect: The hold rule applies to the first payment to a new payee. The instant rule applies to every
  later payment, including the second payment to that payee.

## D2. First payment to a new payee: limit of €1,000

- Decided by: Payments lead
- Date: 10 December 2026
- Context: brief "Pay a new payee and share the receipt" (`briefs/brief.md`), Figma page `8f80f0ee`.
- Settles: MUST "Limit the first payment to a new payee to €100" against MUST "Let a customer send any
  amount up to their available balance, unless they have set a lower limit themselves". Both are MUST,
  so rank did not settle it.
- Decision: The first payment to a new payee may be up to €1,000. The €250.00 payment in the brief goes
  ahead.
- Effect: The €100 limit in RULES.md is replaced by €1,000 for the first payment to a new payee. Later
  payments follow the rule that allows any amount up to the available balance.
