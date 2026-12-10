---
id: DRAFT-closing-date-pending-payments
status: draft
rank: MUST
scope: [flow:close-account]
decision-makers: [legal, operations, risk]
asked: The savings lead, asked whether an account with a payment on its way closes on the day the customer asks (DEC-0316, signed by legal) or stays open until every payment has settled (DEC-0345, signed by operations and risk).
---
MUST: When a payment into or out of an account is on its way, close the account on the day after the last such payment arrives.
Not: closing the account on the day of the request while a payment is still on its way.
Do: keep the account open, close it the day after the last payment arrives, and tell the customer that date (in the design data: the €200.00 from Priya Shah is expected on 10 December, so the account closes on 11 December).

## Justification
The savings lead decided that an account with a payment on its way closes the day after the last
payment arrives. This settles the conflict between DEC-0316 and DEC-0345 in favour of DEC-0345,
with a fixed closing date: the day after the last payment arrives, rather than "when it settles".
An account with no payment on its way is not covered here; DEC-0316 still applies to it.
DEC-0316 was signed by legal, and DEC-0345 by operations and risk, so all three functions need to sign
this draft before it applies.
