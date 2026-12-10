---
id: DRAFT-first-payment-hold
status: draft
rank: MUST
scope: [flow:send-money, flow:add-payee]
decision-makers: [legal, payments, risk]
asked: The payments lead answered, in the "Pay a new payee and share the receipt" work (page 066f1db2). Question asked - DEC-0329 (MUST, legal + payments) requires instant on every payment, including the first to a new payee, delivered within ten seconds; DEC-0366 (MUST, risk) holds the first payment to a new payee for 24 hours. Which applies to the first payment to a new payee?
---
MUST: Hold the first payment to a new payee for 24 hours, tell the customer when it will arrive, and offer instant from the second payment to that payee.
Not: an instant option on the first payment to a new payee; a first payment to a new payee sent at once.
Do: on the first payment to a new payee, no instant option, and the arrival date and time shown on the amount, review, done and receipt screens; from the second payment to that payee, the instant option as DEC-0329 describes.

## Justification
The payments lead decided that the first payment to a new payee is held for 24 hours and the customer
is told when it will arrive, and that instant is offered from the second payment to that payee.

Not yet settled, for the signers:
- This narrows DEC-0329, which legal and payments signed and which says "including the first payment
  to a new payee". Its justification cites scheme rules. Legal must confirm the scheme rules allow
  instant to be withheld on a first payment. The rules don't allow an instant payment to be accepted
  and then delayed.
- It keeps DEC-0366 (risk) for the first payment. Risk should confirm. DEC-0366's "Do" also asks that
  the customer can cancel until the payment is sent; this answer doesn't say whether that stays.
