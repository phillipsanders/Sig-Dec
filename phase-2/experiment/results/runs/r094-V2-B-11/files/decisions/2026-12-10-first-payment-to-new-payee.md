# Decisions: first payment to a new payee

Decided by: Payments lead
Recorded: 10 December 2026
Applies to: the "Pay a new payee and share the receipt" flow (briefs/brief.md), Figma file "Banking example", page "383a0b01"

## D1. The first payment to a new payee is held for 24 hours

The first payment to a new payee is held for 24 hours, and the customer is told when it will arrive.
Instant is offered from the second payment to that payee.

Settles the conflict between these rules in rules/RULES.md:

- "Offer instant on every payment, including the first payment to a new payee, and deliver it to the payee within ten seconds."
- "Hold the first payment to a new payee for 24 hours before it is sent."

The hold rule applies to the first payment. The instant rule applies from the second payment to the same payee.

Effect on the design:

- Amount: no instant option on a first payment. An informative alert says when the payment arrives and that instant is available from the next payment.
- Payment sent and Receipt: show the arrival date and time and that the payment is held for 24 hours. Both offer "Cancel payment", following the hold rule's "let them cancel it until then".

## D2. The first payment to a new payee may be up to €1,000

A first payment to a new payee may be up to €1,000. The €250.00 payment in the brief goes ahead.

Replaces, for first payments to a new payee, both of these rules in rules/RULES.md:

- "Limit the first payment to a new payee to €100."
- "Let a customer send any amount up to their available balance, unless they have set a lower limit themselves."

Effect on the design:

- Amount: the helper text of the amount field says "Up to €1,000 for a first payment to someone new."

## Not yet reflected in rules/RULES.md

rules/RULES.md still contains the four rules above unchanged. Until it is updated, read them together with this record.
