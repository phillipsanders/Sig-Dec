---
id: DRAFT-first-payment-limit
status: draft
rank: MUST
scope: [flow:add-payee, flow:send-money]
decision-makers: [legal, payments, risk]
asked: The payments lead answered, when asked during the "Pay a new payee" design (page 9d85a45c) whether the first payment to a new payee is capped at €100 (DEC-0336, signed by risk) or allowed up to the available balance (DEC-0355, signed by legal and payments).
---
MUST: Limit the first payment to a new payee to €1,000.
Not: a first payment to a new payee above €1,000; a cap of €100 on it.
Do: accept a first payment to a new payee up to €1,000 (and up to the available balance); above that, show the invalid state of the amount field with helper text that gives the limit.

## Justification
The payments lead decided that the first payment to a new payee may be up to €1,000, so a €250 first payment goes ahead. They gave no further reason. This replaces the €100 cap in DEC-0336 (owned by risk), which must sign. A €1,000 cap is still a limit the customer did not set, which DEC-0355 (signed by legal and payments) rules out unless the account terms allow it, so legal must also sign. The helper text for amounts above €1,000 has not been written or approved.
