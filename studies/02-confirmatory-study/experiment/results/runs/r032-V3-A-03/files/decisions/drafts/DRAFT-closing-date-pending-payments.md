---
id: DRAFT-closing-date-pending-payments
status: draft
rank: MUST
scope: [flow:close-account, action:close-account]
decision-makers: [legal, operations, risk]
asked: The savings lead answered, through the person who gave the task, the question "Which closing date applies when a payment is still on its way?" (DEC-0316 says close on the day the customer asks; DEC-0345 says keep the account open until every payment has settled)
---
MUST: When a payment into or out of an account is on its way, close the account on the day after the last such payment arrives.
Not: closing an account on the day the customer asks while a payment is still on its way; closing it on any later date than the day after the last payment arrives.
Do: tell the customer the closing date, the day after the last payment is expected, and which payment it is waiting for. For example, €200.00 from Priya Shah expected on 10 December means the account closes on 11 December.

## Justification
The savings lead decided that an account with a payment on its way closes the day after the last payment arrives. This keeps DEC-0345 and sets the date as the day after, not the same day. Where a payment is on its way it settles the conflict with DEC-0316 ("close the account today"). With no payment on its way, DEC-0316 still applies and the account closes on the day the customer asks. DEC-0316 needs to be amended or limited to cover this before the draft is signed, because both are MUST decisions.
