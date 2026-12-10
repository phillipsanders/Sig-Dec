---
id: DRAFT-first-payment-limit
status: draft
rank: MUST
scope: [flow:add-payee, flow:send-money]
decision-makers: [legal, payments, risk]
asked: The payments lead, asked whether the first payment to a new payee follows DEC-0336 (limit it to €100; signed by risk) or DEC-0355 (accept any amount up to the available balance unless the customer set a lower limit; signed by legal and payments).
---
MUST: Let the first payment to a new payee be up to €1,000.
Not: a first payment to a new payee above €1,000.
Do: accept a first payment to a new payee of up to €1,000, within the available balance.

## Justification
The payments lead decided this on the "Pay a new payee and share the receipt" flow (page 871a4b99 in "Banking example"), so the €250.00 payment in that flow goes ahead. They gave no further reason.
Once signed, this would replace the €100 limit in DEC-0336. It would also narrow DEC-0355, which rules out "a limit the customer did not agree to".
DEC-0336 is signed by risk and DEC-0355 by legal and payments, so all three need to sign.
