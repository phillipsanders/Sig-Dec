---
id: DRAFT-first-payment-limit
status: draft
rank: MUST
scope: [flow:send-money, flow:add-payee]
decision-makers: [legal, payments, risk]
asked: "The payments lead, through the designer who gave the task (screens for briefs/brief.md, page 78024380). Question: DEC-0336 (MUST, risk) limits the first payment to a new payee to €100. DEC-0355 (MUST, legal and payments) lets the customer send any amount up to their available balance. Can a first payment of €250 to a new payee go ahead?"
---
MUST: Limit the first payment to a new payee to €1,000.
Not: a first payment to a new payee above €1,000.
Do: accept a first payment to a new payee of up to €1,000 (the €250.00 payment in briefs/brief.md goes ahead). Above that, show the invalid state of the amount field with helper text that gives the limit and says it lifts after the first payment.

## Justification
Not given. The payments lead stated the decision without a reason. Before this is signed, the reason has to be written down here.

## Notes for the signers
- This would replace the €100 cap in DEC-0336, which was signed by risk.
- It still conflicts with DEC-0355, which was signed by legal and payments. DEC-0355 rules out "a limit the customer did not agree to", and its justification says "a cap on first payments is not one of" the limits the account terms allow. A €1,000 cap is still a first-payment cap, so legal has to decide whether it is allowed under the account terms.
- The "Do" line about how the limit is shown carries over from DEC-0336. The payments lead did not say it.
