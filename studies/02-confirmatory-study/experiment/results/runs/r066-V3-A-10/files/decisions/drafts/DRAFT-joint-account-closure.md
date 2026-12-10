---
id: DRAFT-joint-account-closure
status: draft
rank: MUST
scope: [flow:close-account, content:joint-account]
decision-makers: [legal, product]
asked: Savings lead, asked whether a joint account can be closed on one holder's request (DEC-0322, legal) or must wait for the other holder (DEC-0360, legal + product), using Rainy day savings, held jointly with Alex Moreau
---
MUST: Close a joint account only when the other holder agrees. Send the other holder a request, and close the account when they accept it.
Not: closing a joint account on one holder's request alone.
Do: a step in the closing flow that sends the other holder a request to agree, and close the account when they accept it.

## Justification
The savings lead decided this to settle the conflict between DEC-0322 and DEC-0360. It follows DEC-0322. It goes against DEC-0360's "not making the closure wait on someone else" for joint accounts, so it needs the signatures of legal and product, who signed DEC-0360. The savings lead gave no further reasons.
