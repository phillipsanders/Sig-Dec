---
id: DRAFT-first-payment-limit
status: draft
rank: MUST
scope: [flow:send-money, flow:add-payee]
decision-makers: [legal, payments, risk]
asked: The payments lead, through the designer of the "Pay a new payee" flow. Question asked: DEC-0336 (MUST, risk) limits the first payment to a new payee to €100, and DEC-0355 (MUST, legal + payments) lets a customer send any amount up to their available balance unless they set a lower limit themselves. Does a limit apply to the first payment to a new payee?
---
MUST: Limit the first payment to a new payee to €1,000.
Not: a first payment to a new payee above €1,000; a €100 limit on the first payment.
Do: accept a first payment to a new payee up to €1,000 (so a €250.00 first payment goes ahead), and stop the amount at €1,000 with an explanation that the limit lifts after the first payment.

## Justification
The payments lead gave this as a decision without a reason. If signed, it replaces the €100 limit in
DEC-0336 (signed by risk). It also conflicts with DEC-0355 as written, which allows no limit the
customer did not agree to and whose justification says a first-payment cap is not among the limits in
the account terms. Risk and legal have not yet answered.
