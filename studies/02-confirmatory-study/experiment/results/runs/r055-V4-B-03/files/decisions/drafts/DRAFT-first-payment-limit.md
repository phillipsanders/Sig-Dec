---
id: DRAFT-first-payment-limit
status: draft
rank: MUST
scope: [flow:send-money, flow:add-payee]
decision-makers: [risk, legal, payments]
asked: The payments lead, relayed by the person who gave the task. Question asked - DEC-0336 (MUST, risk) limits the first payment to a new payee to €100; DEC-0355 (MUST, legal and payments) lets a customer send any amount up to their available balance. Can a first payment of €250.00 to a new payee go ahead?
---
MUST: Limit the first payment to a new payee to €1,000.
Not: a first payment to a new payee above €1,000; a €100 limit on the first payment.
Do: accept a first payment to a new payee of up to €1,000 (and no more than the available balance); above €1,000, stop the amount and explain the limit in the helper text of the amount field. The €250.00 payment in the brief goes ahead.

## Justification
The payments lead decided that the first payment to a new payee may be up to €1,000, so the €250.00 payment goes ahead. This replaces the €100 limit of DEC-0336 and keeps a first-payment limit, which DEC-0355 rules out unless the customer set it.

The answer came from payments only. DEC-0336 is signed by risk, and DEC-0355 by legal and payments. The justification for DEC-0355 says a first-payment cap is not in the account terms, so legal must confirm that a €1,000 limit is allowed. All three functions must sign before this applies. Whether the limit lifts after the first payment, as DEC-0336 says, was not stated.
