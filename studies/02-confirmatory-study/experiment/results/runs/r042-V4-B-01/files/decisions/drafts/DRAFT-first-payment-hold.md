---
id: DRAFT-first-payment-hold
status: draft
rank: MUST
scope: [flow:send-money, flow:add-payee]
decision-makers: [risk, legal, payments]
asked: The payments lead, asked whether the first payment to a new payee is sent instantly (DEC-0329, MUST, legal and payments) or held for 24 hours (DEC-0366, MUST, risk), for the "Pay a new payee and share the receipt" flow.
---
MUST: Hold the first payment to a new payee for 24 hours, and tell the customer when it will arrive. Offer instant from the second payment to that payee.
Not: an instant option on the first payment to a new payee.
Do: no instant option on the first payment to a new payee, with the arrival date and time shown before and after sending; the instant option on every later payment to that payee.

## Justification
The payments lead decided that the 24-hour hold on the first payment to a new payee applies, and that the
customer is told when the money will arrive. Instant is offered from the second payment to that payee.

This settles the conflict between DEC-0329 and DEC-0366 for the first payment to a new payee. It narrows
DEC-0329, which was signed by legal and payments and rests on the instant payment scheme rules, so legal must
sign it as well as payments. It also keeps the hold of DEC-0366, which risk signed.
