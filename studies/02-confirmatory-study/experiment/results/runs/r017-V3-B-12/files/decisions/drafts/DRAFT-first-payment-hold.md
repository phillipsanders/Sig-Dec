---
id: DRAFT-first-payment-hold
status: draft
rank: MUST
scope: [flow:add-payee, flow:send-money]
decision-makers: [legal, payments, risk]
asked: The payments lead, asked whether the first payment to a new payee follows DEC-0329 (offer instant on every payment, including the first to a new payee; signed by legal and payments) or DEC-0366 (hold the first payment to a new payee for 24 hours; signed by risk).
---
MUST: Hold the first payment to a new payee for 24 hours and tell the customer when it will arrive. Offer instant from the second payment to that payee.
Not: an instant option on the first payment to a new payee.
Do: no instant option on the first payment to a new payee; show when the money will arrive on the review, done and receipt screens; offer instant on every later payment to that payee.

## Justification
The payments lead decided this on the "Pay a new payee and share the receipt" flow (page 871a4b99 in "Banking example"). They gave no further reason.
Once signed, this would narrow DEC-0329 (instant on every payment) so that it does not cover the first payment to a new payee. It agrees with DEC-0366, which still applies, including letting the customer cancel the payment until it is sent.
DEC-0329 is signed by legal and payments and DEC-0366 by risk, so all three need to sign.
