---
id: DRAFT-first-payment-limit
status: draft
rank: MUST
scope: [flow:send-money, flow:add-payee]
decision-makers: [risk, legal, payments]
asked: The payments lead, asked whether the first payment to a new payee is limited to €100 (DEC-0336, MUST, risk) or allowed up to the available balance (DEC-0355, MUST, legal and payments), for the "Pay a new payee and share the receipt" flow, where the payment is €250.00.
---
MUST: Limit the first payment to a new payee to €1,000.
Not: a first payment to a new payee above €1,000, or a €100 limit on it.
Do: accept a first payment to a new payee up to €1,000 (and up to the available balance), and stop it above that amount.

## Justification
The payments lead decided that the first payment to a new payee may be up to €1,000, so a €250 first payment
goes ahead.

This replaces the €100 limit in DEC-0336, which risk signed, and it is a limit that DEC-0355 (signed by legal
and payments) does not allow unless the account terms include it. Risk and legal must sign it as well as
payments. The text the customer sees when an amount is over the limit has not been decided.
