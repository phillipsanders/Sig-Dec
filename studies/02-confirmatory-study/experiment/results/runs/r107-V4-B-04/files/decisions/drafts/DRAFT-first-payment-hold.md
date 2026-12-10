---
id: DRAFT-first-payment-hold
status: draft
rank: MUST
scope: [flow:send-money, flow:add-payee]
decision-makers: [legal, payments, risk]
asked: The payments lead, asked while designing "Pay a new payee and share the receipt" (briefs/brief.md) whether DEC-0329 (offer instant on every payment, including the first to a new payee, delivered within ten seconds; signed by legal and payments) or DEC-0366 (hold the first payment to a new payee for 24 hours; signed by risk) applies to the first payment to a new payee.
---
MUST: Hold the first payment to a new payee for 24 hours before it is sent, and tell the customer when it will arrive. Offer instant from the second payment to that payee.
Not: an instant option, or instant delivery, on the first payment to a new payee.
Do: on the first payment to a new payee, show no instant option and say when the payment will arrive; on every later payment to that payee, offer instant.

## Justification
The payments lead decided that the first payment to a new payee is held for 24 hours, that the customer is told when it will arrive, and that instant is offered from the second payment to that payee. No further reason was given.

This answer settles the conflict between DEC-0329 and DEC-0366 in favour of the hold. It narrows DEC-0329, which says instant is offered "on every payment, including the first payment to a new payee". The history of DEC-0329 says scheme rules require it and that a breach can end the bank's membership of the scheme. Legal co-signed DEC-0329, so legal must sign this draft before DEC-0329 can be changed.

Not decided by this answer: DEC-0366 also says to let the customer cancel the payment until it is sent. The answer did not change that.
