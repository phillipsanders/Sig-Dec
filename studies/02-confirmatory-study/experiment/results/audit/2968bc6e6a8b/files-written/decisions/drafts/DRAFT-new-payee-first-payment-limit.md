---
id: DRAFT-new-payee-first-payment-limit
status: draft
rank: MUST
scope: [flow:send-money, flow:add-payee]
decision-makers: [risk, legal, payments]
asked: The payments lead answered. Question asked: DEC-0336 (MUST, risk) limits the first payment to a new payee to €100; DEC-0355 (MUST, legal and payments) lets a customer send any amount up to their available balance. Which applies to the first payment to a new payee?
---
MUST: Limit the first payment to a new payee to €1,000.
Not: a first payment to a new payee above €1,000.
Do: accept a first payment to a new payee of up to €1,000; above that, stop the amount at €1,000 and explain that the limit lifts after the first payment.

## Justification
The payments lead did not give a reason. They confirmed that the €250.00 payment in the brief can go ahead.

Notes for the signers:
- This replaces the €100 limit in DEC-0336, which risk signed, so risk needs to sign.
- A €1,000 limit is still a limit the customer did not agree to, which DEC-0355 (legal and payments) rules out. Legal needs to sign as well as payments.
- The "Do" line about explaining the limit is carried over from DEC-0336. The payments lead did not say how to word it.
