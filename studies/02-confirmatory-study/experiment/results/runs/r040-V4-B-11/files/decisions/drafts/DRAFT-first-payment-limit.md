---
id: DRAFT-first-payment-limit
status: draft
rank: MUST
scope: [flow:send-money, flow:add-payee]
decision-makers: [legal, payments, risk]
asked: The payments lead answered, for the "Pay a new payee and share the receipt" flow (page 07a8c7f2). Question asked: DEC-0336 (MUST, risk) limits the first payment to a new payee to €100. DEC-0355 (MUST, legal and payments) lets the customer send any amount up to their available balance. Does a first payment to a new payee have a cap, and what is it?
---
MUST: Limit the first payment to a new payee to €1,000.
Not: a first payment to a new payee above €1,000.
Do: accept a first payment to a new payee of up to €1,000. For example, the €250.00 payment in the brief goes ahead.

## Justification
The payments lead gave the decision without a reason. No justification has been recorded yet.

Points for the decision-makers to settle before signing:
- This replaces the €100 cap in DEC-0336, signed by risk. Risk needs to agree to the higher cap. If it is signed, DEC-0336 needs to be changed or marked superseded.
- DEC-0355, signed by legal and payments, allows any amount up to the available balance. Its justification says a cap on first payments is not among the limits in the account terms, and applying one "breaches the terms". Legal needs to confirm that a €1,000 cap is allowed under the account terms, or that the terms will change.
- Decide how the cap is explained to the customer. DEC-0336 says to "explain that the limit lifts after the first payment".
