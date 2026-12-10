---
id: DRAFT-closing-date-pending-payments
status: draft
rank: MUST
scope: [flow:close-account]
decision-makers: [legal, operations, risk]
asked: The savings lead answered, relayed by the person who gave the task. Question: DEC-0316 (MUST, legal) says close an account on the day the customer asks; DEC-0345 (MUST, operations + risk) says keep an account open until every payment into or out of it has settled. A payment of €200.00 from Priya Shah is expected on 10 December. Does the account close today or after the payment settles?
---
MUST: When a payment into or out of an account is on its way, close the account on the day after the last payment arrives.
Not: closing an account while a payment is still on its way, or closing it on the day the customer asks when a payment is still due.
Do: work out the closing date as the day after the last expected payment, and tell the customer that date before they confirm and on the confirmation screen.

## Justification
The savings lead gave no reason when the answer was passed on. Their decision settles the conflict between DEC-0316 and DEC-0345 in favour of DEC-0345 when a payment is on its way. This goes against what DEC-0316 rules out ("a later closing date chosen by the bank"), so legal must sign along with operations and risk before this applies. With the design data, the €200.00 is expected on 10 December, so Rainy day savings would close on 11 December.
