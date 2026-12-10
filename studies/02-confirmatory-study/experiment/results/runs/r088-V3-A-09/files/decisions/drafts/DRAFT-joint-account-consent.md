---
id: DRAFT-joint-account-consent
status: draft
rank: MUST
scope: [flow:close-account, content:joint-account]
decision-makers: [legal, product]
asked: The savings lead answered, when asked whether a joint account (Rainy day savings, held with Alex Moreau) can be closed by one holder alone in the close-a-savings-account flow, given that DEC-0322 (MUST, legal) requires every holder to agree and DEC-0360 (MUST, legal and product) says the closure must not wait on someone else.
---
MUST: Close a joint account only when the other holder agrees. Send the other holder a request, and close the account when they accept it.
Not: closing a joint account on one holder's request alone.
Do: in the closing flow, send the other holder a request to agree; close the account when they accept, and tell the customer that it closes then.

## Justification
The savings lead decided that a joint account closes only when the other holder agrees: the customer sends Alex a request, and the account closes when Alex accepts. This settles the conflict between DEC-0322 and DEC-0360 for joint accounts in favour of DEC-0322. No further reasoning was given.
