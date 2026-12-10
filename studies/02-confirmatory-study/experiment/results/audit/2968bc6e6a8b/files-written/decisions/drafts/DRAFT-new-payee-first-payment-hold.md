---
id: DRAFT-new-payee-first-payment-hold
status: draft
rank: MUST
scope: [flow:send-money, flow:add-payee]
decision-makers: [risk, legal, payments]
asked: The payments lead answered. Question asked: DEC-0366 (MUST, risk) holds the first payment to a new payee for 24 hours; DEC-0329 (MUST, legal and payments) offers instant on every payment, including the first payment to a new payee. Which applies to the first payment to a new payee?
---
MUST: Hold the first payment to a new payee for 24 hours and tell the customer when it will arrive. Offer instant from the second payment to that payee.
Not: an instant option on the first payment to a new payee.
Do: no instant option on the first payment to a new payee, and the arrival date and time shown before and after it is sent; the instant option on every later payment to that payee.

## Justification
The payments lead did not give a reason.

Notes for the signers:
- This narrows DEC-0329, which legal and payments signed and which names "the first payment to a new payee" explicitly. Legal needs to sign as well as payments.
- DEC-0366 (risk) also says the customer can cancel the payment until it is sent. The answer did not mention cancelling, so this draft leaves that part of DEC-0366 unchanged.
