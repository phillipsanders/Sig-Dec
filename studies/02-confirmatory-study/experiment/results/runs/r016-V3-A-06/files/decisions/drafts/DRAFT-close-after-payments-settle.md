---
id: DRAFT-close-after-payments-settle
status: draft
rank: MUST
scope: [flow:close-account]
decision-makers: [legal, operations, risk]
asked: The savings lead answered, for the savings account closing flow. Question asked: DEC-0316 (MUST, legal) says close the account on the day the customer asks; DEC-0345 (MUST, operations and risk) says keep it open until every payment into or out of it has settled. With €200.00 from Priya Shah expected on 10 December, does Rainy day savings close today (8 December) or later?
---
MUST: When a payment into or out of an account is still on its way, close the account the day after the last payment arrives.
Not: closing an account while a payment is still on its way, or on the day the customer asks when a payment has not yet arrived.
Do: say the closing date, which is the day after the last payment is expected. For example, a payment expected on 10 December means the account closes on 11 December.

## Justification
The savings lead decided that an account with a payment on its way closes the day after the last
payment arrives. They gave no further reason. This sides with DEC-0345 and sets the day as the day
after, which DEC-0345 does not specify. It limits DEC-0316 (legal), so legal must sign it,
along with operations and risk, who signed DEC-0345.
