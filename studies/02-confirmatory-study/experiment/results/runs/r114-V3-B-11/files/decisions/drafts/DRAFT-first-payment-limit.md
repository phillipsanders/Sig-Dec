---
id: DRAFT-first-payment-limit
status: draft
rank: MUST
scope: [flow:add-payee, flow:send-money]
decision-makers: [payments, risk, legal]
asked: The payments lead, relayed by the person who gave the task (page af09ebed, "Pay a new payee and share the receipt"). Question asked - DEC-0336 (MUST, risk) limits the first payment to a new payee to €100; DEC-0355 (MUST, legal and payments) says let a customer send any amount up to their available balance, with no limit they did not agree to. Which applies to the first payment to a new payee, such as the €250.00 in the brief?
---
MUST: Let the first payment to a new payee be up to €1,000.
Not: a first payment to a new payee above €1,000.
Do: accept a first payment to a new payee of up to €1,000; above that, stop the amount at €1,000 and explain the limit beside the amount field.

## Justification
The payments lead decided the limit on a first payment to a new payee is €1,000, so the €250.00 payment in the brief goes ahead. No further reasoning was given.

## Notes for the decision-makers
- If signed, this replaces DEC-0336 (€100, signed by risk), so risk needs to sign.
- A €1,000 limit is still a limit the customer did not set, which DEC-0355 (legal and payments) rules out. Legal needs to sign it as an exception to DEC-0355, or DEC-0355 needs to change.
- The draft does not say whether the limit lifts after the first payment. DEC-0336 said it does.
