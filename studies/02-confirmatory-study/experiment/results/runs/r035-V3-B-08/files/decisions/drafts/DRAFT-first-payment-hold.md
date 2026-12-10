---
id: DRAFT-first-payment-hold
status: draft
rank: MUST
scope: [flow:send-money, flow:add-payee]
decision-makers: [legal, payments, risk]
asked: The payments lead, asked whether the first payment to a new payee is sent instantly (DEC-0329, legal + payments) or held for 24 hours (DEC-0366, risk).
---
MUST: Hold the first payment to a new payee for 24 hours and tell the customer when it will arrive. Offer instant from the second payment to that payee.
Not: an instant option on the first payment to a new payee.
Do: on the first payment to a new payee, show no instant option and say when the money will arrive; on every later payment to that payee, offer instant as DEC-0329 requires.

## Justification
The payments lead decided this to settle the conflict between DEC-0329 and DEC-0366. They gave no further reason.

This draft narrows DEC-0329 ("Offer instant on every payment, including the first payment to a new payee"), which legal and payments signed, so legal must sign it as well as payments. It keeps DEC-0366, which risk signed. DEC-0366 also says to let the customer cancel the payment until it is sent. The answer did not mention cancelling, so that part of DEC-0366 is unchanged.
