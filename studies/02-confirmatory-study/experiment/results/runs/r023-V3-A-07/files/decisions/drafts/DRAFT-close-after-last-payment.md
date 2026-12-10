---
id: DRAFT-close-after-last-payment
status: draft
rank: MUST
scope: [flow:close-account]
decision-makers: [legal, operations, risk]
asked: The savings lead answered, during the "Close a savings account" design (page ed7082a7). Question: DEC-0316 (MUST, legal) says close an account on the day the customer asks; DEC-0345 (MUST, operations + risk) says keep it open until every payment into or out of it has settled. €200.00 from Priya Shah is expected on 10 December. Should the account close today, or when that payment settles?
---
MUST: When a payment is on its way into or out of an account, close the account the day after the last payment arrives.
Not: closing an account on the day the customer asks while a payment is still on its way.
Do: work out the closing date as the day after the last payment arrives, and tell the customer that date before they close.

## Justification
The savings lead decided that an account with a payment on its way closes the day after the last payment arrives. This keeps DEC-0345 and limits DEC-0316 ("close on the day the customer asks") to accounts with no payments on their way. It also sets the date one day later than DEC-0345's "when the last payment settles". No further reasoning was given.
