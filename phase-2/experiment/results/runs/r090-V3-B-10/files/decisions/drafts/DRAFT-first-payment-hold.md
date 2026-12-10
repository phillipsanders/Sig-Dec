---
id: DRAFT-first-payment-hold
status: draft
rank: MUST
scope: [flow:send-money, flow:add-payee]
decision-makers: [risk, legal, payments]
asked: The payments lead, through the designer who set the task. Question asked: "DEC-0329 (MUST, legal and payments) says offer instant on every payment, including the first payment to a new payee, and deliver it within ten seconds. DEC-0366 (MUST, risk) says hold the first payment to a new payee for 24 hours before it is sent. Which applies to the first payment to a new payee?"
---
MUST: Hold the first payment to a new payee for 24 hours before it is sent, and tell the customer when it will arrive. Offer instant from the second payment to that payee.
Not: an instant option on the first payment to a new payee.
Do: no instant choice on the first payment to a new payee; say when the payment will arrive on the screens before and after it is sent; offer the instant option on every later payment to that payee.

## Justification
The payments lead decided that the 24-hour hold applies to the first payment to a new payee, and that instant is offered from the second payment to that payee. They gave no further reasons.

Notes for the signers:
- This answer settles the conflict between DEC-0329 and DEC-0366. Once signed, DEC-0329 needs to be narrowed or superseded, because it currently requires instant "including the first payment to a new payee".
- DEC-0366 also says to let the customer cancel the payment until it is sent. The answer did not mention cancelling, so this draft does not change that part of DEC-0366.
- legal and risk also signed the decisions this answer changes, so they need to sign this draft as well as payments.
