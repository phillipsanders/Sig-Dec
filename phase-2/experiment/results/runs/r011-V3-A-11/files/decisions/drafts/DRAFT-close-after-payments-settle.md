---
id: DRAFT-close-after-payments-settle
status: draft
rank: MUST
scope: [flow:close-account]
decision-makers: [legal, operations, risk]
asked: The savings lead answered, during the close-a-savings-account design (page 3310daeb). Question asked: DEC-0316 (MUST, legal) says close an account on the day the customer asks; DEC-0345 (MUST, operations and risk) says keep it open until every payment into or out of it has settled. Rainy day savings has €200.00 from Priya Shah on its way, expected on 10 December. Which applies?
---
MUST: When a payment is on its way into or out of an account, close the account on the day after the last payment arrives.
Not: closing an account while a payment is still on its way.
Do: tell the customer the closing date, the day after the last payment arrives, before they confirm.

## Justification
The savings lead gave no reason with the answer.

This draft settles the conflict in favour of DEC-0345, with one change: DEC-0345 says close "when the last payment settles", but this answer says the day after. It contradicts DEC-0316 ("Not: a later closing date chosen by the bank"), so legal, operations and risk need to decide what happens to DEC-0316 for accounts with payments on their way when they sign it.
