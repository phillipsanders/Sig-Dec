---
id: DRAFT-first-payment-limit
status: draft
rank: MUST
scope: [flow:add-payee, flow:send-money]
decision-makers: [risk, legal, payments]
asked: The payments lead, asked whether the first payment to a new payee is limited to €100 (DEC-0336, risk) or allowed up to the available balance (DEC-0355, legal + payments).
---
MUST: Let the first payment to a new payee be up to €1,000, and no more than the available balance.
Not: a first payment to a new payee above €1,000.
Do: accept any amount up to €1,000 on the first payment to a new payee; above that, stop the amount at €1,000 and explain that the limit lifts after the first payment.

## Justification
The payments lead decided this to settle the conflict between DEC-0336 and DEC-0355. They gave no further reason. With this rule, the €250.00 payment in the "Pay a new payee" brief can go ahead.

This draft sets a limit that neither decision sets. It would replace the €100 in DEC-0336, which risk signed. It also keeps a limit the customer did not agree to, which DEC-0355 rules out ("Not: a limit the customer did not agree to"), and legal and payments signed that decision. Risk and legal must both sign it, not payments alone.
