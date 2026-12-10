---
id: DRAFT-first-payment-hold
status: draft
rank: MUST
scope: [flow:send-money, flow:add-payee]
decision-makers: [risk, legal, payments]
asked: The payments lead, asked whether the first payment to a new payee is sent instantly within ten seconds (DEC-0329, signed by legal and payments) or held for 24 hours (DEC-0366, signed by risk).
---
MUST: Hold the first payment to a new payee for 24 hours and tell the customer when it will arrive. Offer instant from the second payment to that payee.
Not: an instant option on the first payment to a new payee.
Do: on the first payment to a new payee, show no instant option and show when the payment will arrive; from the second payment to that payee, offer instant.

## Justification
The payments lead decided that the 24-hour hold in DEC-0366 applies to the first payment to a new payee, and that instant (DEC-0329) is offered from the second payment to that payee. No further reason was given when the answer was recorded.
