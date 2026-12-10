---
id: DRAFT-joint-account-closure
status: draft
rank: MUST
scope: [flow:close-account, content:joint-account]
decision-makers: [legal, product]
asked: The savings lead answered, for the savings account closing flow. Question asked: DEC-0322 (MUST, legal) says a joint account closes only when every holder has agreed; DEC-0360 (MUST, legal and product) says the customer closes on their own, without waiting on someone else. For Rainy day savings, joint with Alex Moreau, does Alex have to agree, and if so, how does the flow end?
---
MUST: Close a joint account only when the other holder agrees: send the other holder a request, and close the account when they accept.
Not: closing a joint account on one holder's request alone.
Do: send the other holder a request to close, and close the account when they accept.

## Justification
The savings lead decided that the other holder's agreement is required. They gave no further reason.
This sides with DEC-0322 and limits DEC-0360's "not making the closure wait on someone else" for
joint accounts. DEC-0360 is signed by legal and product, so both must sign this draft for it to apply.
