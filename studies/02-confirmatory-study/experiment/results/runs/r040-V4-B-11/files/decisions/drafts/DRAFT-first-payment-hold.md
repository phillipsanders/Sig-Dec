---
id: DRAFT-first-payment-hold
status: draft
rank: MUST
scope: [flow:send-money, flow:add-payee]
decision-makers: [legal, payments, risk]
asked: The payments lead answered, for the "Pay a new payee and share the receipt" flow (page 07a8c7f2). Question asked: DEC-0329 (MUST, legal and payments) says instant must be offered on every payment, including the first to a new payee. DEC-0366 (MUST, risk) says the first payment to a new payee is held for 24 hours. Which applies to the first payment to a new payee?
---
MUST: Hold the first payment to a new payee for 24 hours and tell the customer when it will arrive. Offer instant from the second payment to that payee.
Not: an instant option on the first payment to a new payee.
Do: on the first payment to a new payee, show no instant option and show when the payment will arrive; offer instant on every later payment to that payee.

## Justification
The payments lead gave the decision without a reason. No justification has been recorded yet.

Points for the decision-makers to settle before signing:
- This contradicts DEC-0329, signed by legal and payments. DEC-0329's justification says the instant scheme rules require instant to be offered "for any payee in the scheme". Legal needs to confirm that not offering instant on a first payment meets the scheme rules. If it is signed, DEC-0329 needs to be changed or marked superseded.
- DEC-0366 also says "let them cancel it until then". The payments lead's answer did not mention cancelling. Confirm whether the customer can still cancel during the hold.
