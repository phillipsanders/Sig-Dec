---
id: DRAFT-first-payment-limit
status: draft
rank: MUST
scope: [flow:add-payee, flow:send-money]
decision-makers: [legal, payments, risk]
asked: The payments lead answered, during the "Pay a new payee" design (page 4b327650 of "Banking example"). Question asked was "Does the €100 limit on the first payment to a new payee (DEC-0336, MUST, risk) apply, or may the customer send any amount up to their balance (DEC-0355, MUST, legal + payments)?"
---
MUST: Let the first payment to a new payee be up to €1,000.
Not: a limit of €100 on the first payment to a new payee.
Do: accept a first payment to a new payee of up to €1,000.

## Justification
The payments lead decided this in answer to the conflict between DEC-0336 and DEC-0355, but gave no reason.
The €1,000 figure matches neither rule. It raises the €100 limit in DEC-0336 (signed by risk), and it is
still a limit the customer did not set, which DEC-0355 (signed by legal and payments) rules out.
Risk and legal therefore need to sign as well as payments. Still to settle: what the screen does above
€1,000, and whether the limit lifts after the first payment as DEC-0336 says.
