---
id: DRAFT-new-payee-first-payment-limit
status: draft
rank: MUST
scope: [flow:send-money, flow:add-payee]
decision-makers: [risk, legal, payments]
asked: The payments lead answered, through the person who gave the task. Question asked - DEC-0336 (MUST, risk) limits the first payment to a new payee to €100, and DEC-0355 (MUST, legal + payments) lets a customer send any amount up to their available balance unless they set a lower limit themselves. Which applies to the first payment to a new payee?
---
MUST: Limit the first payment to a new payee to €1,000.
Not: a first payment to a new payee above €1,000, or the €100 limit of DEC-0336.
Do: accept a first payment to a new payee of up to €1,000, within the available balance.

## Justification
The payments lead decided this. They gave no reason with the answer. In the case that raised the
question, a first payment of €250.00 to a new payee goes ahead.

If signed, this draft replaces DEC-0336, which sets a limit of €100. It is still a limit the customer
did not set, and DEC-0355 rules that out ("a limit the customer did not agree to"). Legal therefore
needs to sign it, or DEC-0355 needs to be changed to allow it.
