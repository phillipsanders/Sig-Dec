---
id: DRAFT-first-payment-hold
status: draft
rank: MUST
scope: [flow:add-payee, flow:send-money]
decision-makers: [legal, payments, risk]
asked: The payments lead answered, during the "Pay a new payee" design (page 4b327650 of "Banking example"). Question asked was "Should the first payment to a new payee be sent instantly (DEC-0329, MUST, legal + payments) or held for 24 hours (DEC-0366, MUST, risk)?"
---
MUST: Hold the first payment to a new payee for 24 hours, and tell the customer when it will arrive. Offer instant from the second payment to that payee.
Not: an instant option on the first payment to a new payee.
Do: no speed choice on the first payment to a new payee, an arrival time 24 hours later shown before and after sending, and the instant option on every later payment to that payee.

## Justification
The payments lead decided this in answer to the conflict between DEC-0329 and DEC-0366, but gave no reason.
It keeps DEC-0366 for the first payment and narrows DEC-0329 ("instant on every payment, including the
first payment to a new payee") to the second and later payments. Legal and payments signed DEC-0329, so
they need to sign this draft too, not just the payments lead. The answer doesn't mention cancelling.
DEC-0366 still asks that the customer can cancel until the payment is sent, and this draft doesn't change that.
