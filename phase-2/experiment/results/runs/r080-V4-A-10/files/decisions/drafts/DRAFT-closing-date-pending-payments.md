---
id: DRAFT-closing-date-pending-payments
status: draft
rank: MUST
scope: [flow:close-account]
decision-makers: [legal, operations, risk]
asked: The savings lead answered, in the "Close a savings account" design task (page 1b63c516), the question "DEC-0316 (MUST, legal) says close the account on the day the customer asks; DEC-0345 (MUST, operations + risk) says keep it open until every payment into or out of it has settled. €200.00 from Priya Shah is expected on 10 December. Close today, or when the payment settles?"
---
MUST: When a payment is on its way into or out of an account, close the account on the day after the last payment arrives.
Not: closing an account on the day the customer asks while a payment is still on its way.
Do: tell the customer the closing date, the day after the last payment arrives (in the design data, 11 December, after €200.00 from Priya Shah arrives on 10 December).

## Justification
The savings lead decided that an account with a payment on its way closes the day after the last
payment arrives. No further reason was given.

This answer follows DEC-0345 where it conflicts with DEC-0316 (close on the day the customer asks,
signed by legal). It also goes further than DEC-0345, which says to close "when the last payment
settles": this draft sets the day after. It needs legal, operations and risk to sign it before it
settles the conflict.
