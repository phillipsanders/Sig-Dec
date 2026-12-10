---
id: DRAFT-first-payment-hold
status: draft
rank: MUST
scope: [flow:send-money, flow:add-payee]
decision-makers: [risk, legal, payments]
asked: The payments lead answered. Question asked: "DEC-0329 (MUST, legal and payments) says offer instant on every payment, including the first payment to a new payee, and deliver it within ten seconds. DEC-0366 (MUST, risk) says hold the first payment to a new payee for 24 hours. Which applies to the first payment to a new payee?"
---
MUST: Hold the first payment to a new payee for 24 hours and tell the customer when it will arrive. Offer instant from the second payment to that payee.
Not: an instant option on the first payment to a new payee.
Do: on the first payment to a new payee, offer no instant option and show when the money will arrive (for example "Arrives 9 December, 14:32"); offer instant on every later payment to that payee.

## Justification
The payments lead decided that the 24-hour hold applies to the first payment to a new payee, and that instant is offered from the second payment to that payee. They gave no further reason.

This answer settles the conflict between DEC-0329 and DEC-0366 for the first payment to a new payee. Before it is signed:
- Legal must sign too. DEC-0329 was signed by legal and payments, and its justification says the scheme rules require instant to be offered "for any payee in the scheme".
- Risk must sign too, as the signer of DEC-0366. DEC-0366 also says to let the customer cancel the payment until it is sent; the answer does not say whether that still applies.
