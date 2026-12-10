---
id: DRAFT-closing-date-pending-payments
status: draft
rank: MUST
scope: [flow:close-account]
decision-makers: [legal, operations, risk]
asked: The savings lead answered, when asked whether an account with a payment on its way should close today or when the payment settles (Rainy day savings, with €200.00 from Priya Shah expected on 10 December), given that DEC-0316 (MUST, legal) says close an account on the day the customer asks and DEC-0345 (MUST, operations and risk) says keep it open until every payment into or out of it has settled.
---
MUST: When a payment into or out of an account is on its way, close the account on the day after the last payment arrives.
Not: closing an account while a payment is still on its way, or on the day the last payment arrives.
Do: close the account the day after the last payment arrives, and tell the customer that date.

## Justification
The savings lead decided that an account with a payment on its way closes the day after the last payment arrives. This settles the conflict between DEC-0316 and DEC-0345 for accounts with payments on their way. No further reasoning was given.
