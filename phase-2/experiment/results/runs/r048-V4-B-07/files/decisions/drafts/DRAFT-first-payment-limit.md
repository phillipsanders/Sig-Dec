---
id: DRAFT-first-payment-limit
status: draft
rank: MUST
scope: [flow:send-money, flow:add-payee]
decision-makers: [legal, payments, risk]
asked: The payments lead answered, through the person who gave the design task. The question was which applies to the amount of a first payment to a new payee, given that DEC-0336 (MUST, risk) limits it to €100 and DEC-0355 (MUST, legal and payments) allows any amount up to the available balance unless the customer has set a lower limit.
---
MUST: Limit the first payment to a new payee to €1,000.
Not: a first payment to a new payee above €1,000.
Do: accept a first payment to a new payee of up to €1,000, within the available balance. A €250.00 first payment goes ahead.

## Justification
The payments lead decided this and gave no further reason. The draft needs signatures from all three functions because it changes two accepted decisions:
- It replaces the €100 limit in DEC-0336, signed by risk.
- It still sets a limit the customer did not agree to. DEC-0355, signed by legal and payments, rules that out, and its justification says such a cap breaches the account terms.
