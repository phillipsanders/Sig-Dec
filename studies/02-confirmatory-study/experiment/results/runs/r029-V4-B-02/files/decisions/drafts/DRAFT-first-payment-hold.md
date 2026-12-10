---
id: DRAFT-first-payment-hold
status: draft
rank: MUST
scope: [flow:send-money, flow:add-payee]
decision-makers: [risk, legal, payments]
asked: Payments lead, answering the question raised while designing "Pay a new payee and share the receipt" (page 309f64a0) — DEC-0329 (MUST, legal and payments) requires instant on every payment including the first to a new payee; DEC-0366 (MUST, risk) requires the first payment to a new payee to be held for 24 hours. Which applies to the first payment to a new payee?
---
MUST: Hold the first payment to a new payee for 24 hours and tell the customer when it will arrive. Offer instant from the second payment to that payee.
Not: an instant option on the first payment to a new payee.
Do: no instant choice on the first payment to a new payee; show when the held payment will arrive on the amount, review, done and receipt screens; offer instant on every later payment to that payee.

## Justification
The payments lead gave the answer without a reason. The draft follows DEC-0366 for the first payment and limits DEC-0329, which says instant must be offered "on every payment, including the first payment to a new payee". If it is signed, DEC-0329 needs to be changed or superseded, and legal needs to confirm the scheme rules allow it. DEC-0329 is signed by legal, so legal must sign this draft.
The answer does not say whether the customer can cancel during the hold. DEC-0366 still says they can, until the payment is sent.
