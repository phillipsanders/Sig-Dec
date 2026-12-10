---
id: DRAFT-joint-account-closure
status: draft
rank: MUST
scope: [flow:close-account, content:joint-account]
decision-makers: [legal, product]
asked: The savings lead, through the person who gave the task. Question asked: "DEC-0322 (MUST, legal) says close a joint account only when every holder has agreed; DEC-0360 (MUST, legal and product) says the customer closes any account on their own, without the closure waiting on someone else. Rainy day savings is joint with Alex Moreau. Must Alex agree before it closes?"
---
MUST: Close a joint account only when the other holder agrees: send them a request, and close the account when they accept.
Not: closing a joint account on one holder's request alone.
Do: in the closing flow, a step that sends the other holder a request to agree, and an outcome that says the account will close when they accept.

## Justification
The savings lead decided that a joint account closes only when the other holder agrees: Harbor sends
the other holder a request, and the account closes when they accept. No further reasoning was given.
This settles the conflict between DEC-0322 and DEC-0360 in favour of DEC-0322. Until legal and product
sign, DEC-0360 still says the closure must not wait on someone else.
