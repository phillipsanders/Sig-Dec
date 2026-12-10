---
id: DRAFT-first-payment-limit
status: draft
rank: MUST
scope: [flow:send-money, flow:add-payee]
decision-makers: [risk, legal, payments]
asked: The payments lead answered. Question asked: "DEC-0336 (MUST, risk) limits the first payment to a new payee to €100. DEC-0355 (MUST, legal and payments) says let the customer send any amount up to their available balance. May the first payment to a new payee be €250.00?"
---
MUST: Limit the first payment to a new payee to €1,000.
Not: a first payment to a new payee above €1,000.
Do: accept a first payment to a new payee of up to €1,000, within the available balance. A first payment of €250.00 goes ahead.

## Justification
The payments lead decided that the first payment to a new payee may be up to €1,000, so a €250.00 first payment goes ahead. They gave no further reason.

This answer replaces the €100 limit of DEC-0336 with €1,000, and keeps a limit that DEC-0355 rules out. Before it is signed:
- Risk must sign, as the signer of DEC-0336.
- Legal must sign too. DEC-0355 was signed by legal and payments, and its justification says the account terms do not include a cap on first payments, so any cap the customer did not agree to breaches them. That also applies to a €1,000 cap.
- The answer does not say what the customer is told at the limit. DEC-0336 said to explain that the limit lifts after the first payment.
