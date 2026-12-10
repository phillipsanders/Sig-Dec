---
id: DRAFT-closing-date-pending-payment
status: draft
rank: MUST
scope: [flow:close-account]
decision-makers: [legal, operations, risk]
asked: The savings lead answered, for the close-a-savings-account flow (page 178a8fbe), the question "DEC-0316 (MUST; legal) says close an account on the day the customer asks; DEC-0345 (MUST; operations, risk) says keep it open until every payment into or out of it has settled. Rainy day savings has €200.00 from Priya Shah expected on 10 December. On which day does it close?"
---
MUST: When a payment into or out of the account is on its way, close the account the day after the last payment arrives.
Not: closing an account while a payment is still on its way.
Do: tell the customer the closing date, the day after the last payment arrives (for Rainy day savings, 11 December, after Priya Shah's €200.00 arrives on 10 December).

## Justification
Not given. The savings lead gave the decision without a reason.

## Note
This conflicts with DEC-0316 (MUST; legal), which rules out "a later closing date chosen by the bank". It also differs from DEC-0345, which closes the account when the last payment settles, not the day after. Only legal, operations and risk can settle it by signing this draft. Until they do, the screens keep the "Unresolved: closing date" marking.
