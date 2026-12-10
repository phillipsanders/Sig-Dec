---
id: DRAFT-first-payment-limit
status: draft
rank: MUST
scope: [flow:send-money, flow:add-payee]
decision-makers: [risk, legal, payments]
asked: The payments lead, asked whether the first payment to a new payee is capped at €100 (DEC-0336, risk) or allowed up to the available balance (DEC-0355, legal + payments), in the "pay a new payee" flow.
---
MUST: Let the first payment to a new payee be up to €1,000.
Not: a first payment to a new payee above €1,000; a cap of €100 on that payment.
Do: accept a first payment to a new payee of up to €1,000, and stop the amount above €1,000.

## Justification
The payments lead decided that the first payment to a new payee may be up to €1,000, so a first payment of €250 goes ahead. No further reasoning was given.

This replaces the €100 cap in DEC-0336. It is still a limit the customer did not set, which DEC-0355 rules out ("Not: a limit the customer did not agree to"), so DEC-0355 needs amending, or an exception adding, if this is signed.

Left for the signers: what the customer is told when they reach the limit. DEC-0336 asks to explain that the limit lifts after the first payment, and the answer did not cover it.
