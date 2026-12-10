---
id: DRAFT-first-payment-limit
status: draft
rank: MUST
scope: [flow:send-money, flow:add-payee]
decision-makers: [risk, legal, payments]
asked: The payments lead, through the designer who set the task. Question asked: "DEC-0336 (MUST, risk) limits the first payment to a new payee to €100. DEC-0355 (MUST, legal and payments) says a customer can send any amount up to their available balance unless they set a lower limit themselves. Which applies to the first payment to a new payee? (The brief's example payment is €250.00.)"
---
MUST: Limit the first payment to a new payee to €1,000.
Not: a first payment to a new payee above €1,000.
Do: accept a first payment to a new payee of up to €1,000, within the available balance; stop the amount at €1,000 and explain that the limit applies only to the first payment.

## Justification
The payments lead decided that the first payment to a new payee may be up to €1,000, so the €250.00 payment in the brief goes ahead. They gave no further reasons.

Notes for the signers:
- This answer is neither of the two signed rules: it replaces DEC-0336's €100 with €1,000, and it sets a limit the customer did not choose, which DEC-0355 rules out. Once signed, DEC-0336 needs to be superseded and DEC-0355 needs an exception for the first payment to a new payee.
- The "Do" wording (stop at €1,000 and explain it) follows DEC-0336's pattern; the payments lead did not specify the wording.
- risk signed DEC-0336, and legal and payments signed DEC-0355, so all three need to sign this draft.
