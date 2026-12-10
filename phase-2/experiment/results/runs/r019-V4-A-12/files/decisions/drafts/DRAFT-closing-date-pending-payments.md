---
id: DRAFT-closing-date-pending-payments
status: draft
rank: MUST
scope: [flow:close-account]
decision-makers: [legal, operations, risk]
asked: The savings lead answered, during design of the savings account closing flow (briefs/brief.md). Question asked: DEC-0316 (MUST, legal) says close an account on the day the customer asks; DEC-0345 (MUST, operations, risk) says keep an account open until every payment into or out of it has settled. With €200.00 from Priya Shah expected on 10 December, does the account close today or when the last payment settles?
---
MUST: When a payment into or out of an account is on its way, close the account the day after the last payment arrives.
Not: closing an account while a payment is still on its way; closing it on the day the customer asks when a payment has not yet arrived.
Do: tell the customer the date the account will close, the day after the last payment arrives (for example "Closes on 11 December" when the last payment is expected on 10 December), and close it then.

## Justification
The savings lead decided that an account with a payment on its way closes the day after the last
payment arrives. This settles the conflict between DEC-0316 and DEC-0345 for accounts with payments
on their way, in favour of keeping the account open (DEC-0345), with closing set for the day after
the last payment arrives. The savings lead gave no further reason. DEC-0316 was signed by legal, and
DEC-0345 by operations and risk, so legal, operations and risk must sign this draft before it applies.
