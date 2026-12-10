---
id: DRAFT-first-payment-hold
status: draft
rank: MUST
scope: [flow:add-payee, flow:send-money]
decision-makers: [legal, payments, risk]
asked: The payments lead answered, when asked during the "Pay a new payee" design (page 9d85a45c) whether the first payment to a new payee is sent instantly (DEC-0329, signed by legal and payments) or held for 24 hours (DEC-0366, signed by risk).
---
MUST: Hold the first payment to a new payee for 24 hours before it is sent, and tell the customer when it will arrive. Offer instant from the second payment to that payee.
Not: an instant option, or a payment sent at once, on the first payment to a new payee.
Do: no instant option on the first payment to a new payee; say when the payment will arrive on the review and done screens and on the receipt; offer instant on every later payment to that payee.

## Justification
The payments lead decided that the 24-hour hold applies to the first payment to a new payee, and that instant is offered from the second payment to that payee. They gave no further reason. This settles the conflict between DEC-0329 and DEC-0366 for the first payment to a new payee. The wording of DEC-0329 ("including the first payment to a new payee") would need changing, and that rule is co-signed by legal, so legal must also sign. Risk must sign because it owns DEC-0366.
