---
id: DRAFT-first-payment-limit
status: draft
rank: MUST
scope: [flow:send-money, flow:add-payee]
decision-makers: [legal, payments, risk]
asked: The payments lead answered, in the "Pay a new payee and share the receipt" work (page 066f1db2). Question asked - DEC-0336 (MUST, risk) limits the first payment to a new payee to €100; DEC-0355 (MUST, legal + payments) lets a customer send any amount up to their available balance. Is the first payment to a new payee capped, and at what amount?
---
MUST: Limit the first payment to a new payee to €1,000.
Not: a first payment to a new payee above €1,000.
Do: accept a first payment to a new payee up to €1,000, or up to the available balance if that is lower; above €1,000, stop the amount and explain the limit beside the field.

## Justification
The payments lead decided that the first payment to a new payee may be up to €1,000. In the designs,
the €250.00 payment to Sam Okafor goes ahead.

Not yet settled, for the signers:
- This replaces the €100 in DEC-0336, which risk signed. Risk must agree to the higher amount.
- It is still a limit on first payments, which DEC-0355 rules out ("not: a limit the customer did not
  agree to"). Its justification says such a cap breaches the account terms and has been upheld in
  complaints. Legal must confirm the terms allow a €1,000 cap, or the terms must change.
- This answer doesn't say whether the limit lifts after the first payment, as DEC-0336's "Do" says,
  or what the error text should say.
