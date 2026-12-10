---
id: DRAFT-first-payment-limit
status: draft
rank: MUST
scope: [flow:send-money, flow:add-payee]
decision-makers: [risk, legal, payments]
asked: The payments lead answered, on 10 December 2026, the question raised while designing "Pay a new payee and share the receipt" (briefs/brief.md). DEC-0336 (MUST, risk) limits the first payment to a new payee to €100. DEC-0355 (MUST, legal and payments) says let a customer send any amount up to their available balance, unless they set a lower limit themselves. Which applies to the first payment to a new payee? The design data has a first payment of €250.00.
---
MUST: Limit the first payment to a new payee to €1,000.
Not: a first payment to a new payee above €1,000. Not: stopping a first payment of €1,000 or less, such as €250, because of the €100 limit.
Do: accept a first payment to a new payee of up to €1,000. Above that, stop the amount at €1,000 and explain that the limit lifts after the first payment.

## Justification
The payments lead gave no reason when answering.

## Notes for the signers
- If signed, this replaces DEC-0336's €100 limit with €1,000.
- It is also an exception to DEC-0355. DEC-0355 rules out "a limit the customer did not agree to", and this is a limit the customer did not set. Legal co-signed DEC-0355, so legal should sign this too.
- The "Do" line keeps the explanation from DEC-0336 ("explain that the limit lifts after the first payment"). The payments lead did not say how the limit is explained.
- If the €1,000 limit should be a token rather than a value written in this rule, it belongs in tokens/harbor.tokens.json (decisions/README.md: "Values belong in tokens").
- The payments lead belongs to one of the three signing functions. Risk and legal have not signed.
