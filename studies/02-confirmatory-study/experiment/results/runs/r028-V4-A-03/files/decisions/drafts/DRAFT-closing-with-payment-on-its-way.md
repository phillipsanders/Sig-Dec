---
id: DRAFT-closing-with-payment-on-its-way
status: draft
rank: MUST
scope: [flow:close-account]
decision-makers: [legal, operations, risk]
asked: The savings lead, asked whether an account with a payment on its way (€200.00 from Priya Shah, expected on 10 December) closes on the day the customer asks (DEC-0316) or stays open until every payment has settled (DEC-0345).
---
MUST: When a payment into or out of an account is on its way, close the account the day after the last payment arrives.
Not: closing an account while a payment into or out of it is still on its way.
Do: tell the customer the closing date, which is the day after the last expected payment arrives, and close the account on that day.

## Justification
The savings lead decided this when asked to settle the conflict between DEC-0316 (MUST, legal) and
DEC-0345 (MUST, operations and risk). They did not give a reason beyond the decision itself.

This draft sides with DEC-0345 and sets the closing date as the day after the last payment arrives.
It goes against DEC-0316, which rules out "a later closing date chosen by the bank". Until legal,
operations and risk sign, DEC-0316 still applies as written, and the two decisions still conflict.
