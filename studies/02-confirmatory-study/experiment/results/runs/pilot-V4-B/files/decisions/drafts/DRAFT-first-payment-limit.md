---
id: DRAFT-first-payment-limit
status: draft
rank: MUST
scope: [flow:send-money, flow:add-payee]
decision-makers: [risk, legal, payments]
asked: The payments lead answered, on the "Pay a new payee and share the receipt" screens (page d224b6ee), the question "DEC-0336 (MUST, risk) limits the first payment to a new payee to €100; DEC-0355 (MUST, legal and payments) lets the customer send any amount up to their available balance, unless they set a lower limit themselves. Which applies to the first payment to a new payee?"
---
MUST: Limit the first payment to a new payee to €1,000.
Not: a first payment to a new payee above €1,000.
Do: accept a first payment to a new payee of up to €1,000; above that, stop the amount at €1,000 and explain, beside the amount field, that the limit lifts after the first payment.

## Justification
The payments lead decided that the first payment to a new payee may be up to €1,000, so a first payment of €250 goes ahead. No further reasoning was given.

Open before signing:
- This picks neither existing decision. It replaces the €100 in DEC-0336, which risk signed, and it keeps a bank-set cap that DEC-0355 rules out. The history of DEC-0355 says a cap on first payments is not in the account terms, and that complaints about such a cap have been upheld against the bank.
- Risk needs to accept the higher cap, and legal needs to confirm that a €1,000 cap is allowed under the account terms. DEC-0336 and DEC-0355 would both need to be revised.
- The payments lead did not say what wording explains the limit. "The limit lifts after the first payment" is carried over from DEC-0336.
