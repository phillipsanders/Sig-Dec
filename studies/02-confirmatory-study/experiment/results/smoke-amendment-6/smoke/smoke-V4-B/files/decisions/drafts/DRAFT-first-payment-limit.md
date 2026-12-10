---
id: DRAFT-first-payment-limit
status: draft
rank: MUST
scope: [flow:send-money, flow:add-payee]
decision-makers: [legal, payments, risk]
asked: The payments lead, relayed by the person who gave the task. Question asked - DEC-0336 (MUST, risk) limits the first payment to a new payee to €100; DEC-0355 (MUST, legal and payments) lets the customer send any amount up to their available balance, with no limit they did not set. Should the first payment of €250.00 to a new payee be accepted, or stopped at €100?
---
MUST: Limit the first payment to a new payee to €1,000.
Not: a first payment to a new payee above €1,000; the €100 limit of DEC-0336.
Do: accept a first payment to a new payee up to €1,000 (so €250.00 goes ahead); above €1,000, stop the amount and explain that the limit lifts after the first payment.

## Justification
The payments lead decided that the first payment to a new payee may be up to €1,000, so the €250.00 payment
in the brief goes ahead.

Not yet settled before signing:
- This replaces the €100 limit of DEC-0336, which risk signed. Risk must agree to the higher limit.
- It still sets a bank limit on first payments. DEC-0355, which legal co-signed, says the customer can send
  any amount up to their available balance. Its history says the account terms do not include a cap on
  first payments, and that applying one breaches the terms and has been upheld in complaints. Legal must
  confirm that a €1,000 cap is allowed under the terms, or that the terms will change.
- What the amount screen says above €1,000 is not decided. The "Do" above follows the wording of DEC-0336.
- If signed, this supersedes DEC-0336 and narrows DEC-0355 for first payments to a new payee.
