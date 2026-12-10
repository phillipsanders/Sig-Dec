---
id: DRAFT-joint-account-closure
status: draft
rank: MUST
scope: [flow:close-account, content:joint-account]
decision-makers: [legal, product]
asked: The savings lead answered, during design of the savings account closing flow (briefs/brief.md). Question asked: DEC-0322 (MUST, legal) says close a joint account only when every holder has agreed; DEC-0360 (MUST, legal, product) says a customer can close any account on their own, without the closure waiting on someone else. For Rainy day savings, held jointly with Alex Moreau, does the flow ask Alex to agree first, or close on one holder's request alone?
---
MUST: Close a joint account only when the other holder agrees: send the other holder a request, and close the account when they accept.
Not: closing a joint account on one holder's request alone.
Do: in the closing flow, send the other holder a request to agree, tell the customer the request has been sent, and close the account when the other holder accepts.

## Justification
The savings lead decided that a joint account closes only when the other holder agrees: the customer's
request is sent to the other holder, and the account closes when they accept. This settles the
conflict between DEC-0322 and DEC-0360 for joint accounts in favour of DEC-0322. The savings lead gave
no further reason. DEC-0360 was signed by legal and product and says the closure must not wait on
someone else, so legal and product must sign this draft before it applies.
