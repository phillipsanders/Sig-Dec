---
id: DRAFT-close-after-pending-payments
status: draft
rank: MUST
scope: [flow:close-account]
decision-makers: [legal, operations, risk]
asked: The savings lead answered. Question asked: DEC-0316 (MUST; legal) says close an account on the day the customer asks, and DEC-0345 (MUST; operations, risk) says keep an account open until every payment into or out of it has settled. When is Rainy day savings closed while €200.00 from Priya Shah is still on its way?
---
MUST: When a payment is on its way into or out of an account, close the account the day after the last payment arrives.
Not: closing an account on the day of the request while a payment is still on its way.
Do: tell the customer the closing date before they close, for example "Closes on 11 December, the day after €200.00 from Priya Shah arrives."

## Justification
The savings lead decided that an account with a payment on its way closes the day after the last payment arrives. They did not give a reason.

This settles the conflict between DEC-0316 and DEC-0345 in favour of DEC-0345 and sets the closing date to one day after the last payment arrives. If it is signed, DEC-0316 will need to say that it does not cover accounts with a payment on its way, or this decision will need to supersede it for those accounts.
