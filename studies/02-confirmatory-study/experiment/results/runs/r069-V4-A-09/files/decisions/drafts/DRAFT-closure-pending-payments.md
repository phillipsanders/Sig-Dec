---
id: DRAFT-closure-pending-payments
status: draft
rank: MUST
scope: [flow:close-account]
decision-makers: [legal, operations, risk]
asked: The savings lead answered, on 10 December 2026. The question was asked while designing "Close a savings account" (page d2d62d21 in "Banking example"): DEC-0316 (MUST, legal) says close an account on the day the customer asks, and DEC-0345 (MUST, operations and risk) says keep an account open until every payment into or out of it has settled. Which applies when a payment is on its way?
---
MUST: When a payment into or out of an account is on its way, close the account the day after the last such payment arrives.
Not: closing an account on the day the customer asks while a payment is still on its way.
Do: keep the account open until the last payment on its way has arrived, close it the next day, and tell the customer that date before they confirm.

## Justification
The savings lead decided that, when a payment is on its way, DEC-0345 applies over DEC-0316: the account stays open until the last payment arrives and closes the following day. No further reason was given.

Not yet covered by this answer: the date to show when a payment arrives later than expected, and whether a payment that arrives after the request is included in the closing balance.
