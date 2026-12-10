---
id: DRAFT-joint-account-closure
status: draft
rank: MUST
scope: [flow:close-account, content:joint-account]
decision-makers: [legal, product]
asked: The savings lead, asked whether closing a joint savings account (Rainy day savings, joint with Alex Moreau) waits for the other holder to agree (DEC-0322) or closes on one holder's request alone (DEC-0360).
---
MUST: Close a joint account only when the other holder agrees. Send the other holder a request, and close the account when they accept it.
Not: closing a joint account on one holder's request alone.
Do: in the closing flow, send the other holder a request to agree; tell the customer the request has been sent and that the account closes when the other holder accepts; close the account on acceptance.

## Justification
The savings lead decided this when asked to settle the conflict between DEC-0322 (MUST, legal) and
DEC-0360 (MUST, legal and product). They did not give a reason beyond the decision itself.

This draft sides with DEC-0322. It goes against DEC-0360, which rules out "making the closure wait on
someone else". Until legal and product sign, DEC-0360 still applies as written, and the two
decisions still conflict.
