---
id: DRAFT-joint-account-closure
status: draft
rank: MUST
scope: [flow:close-account, content:joint-account]
decision-makers: [legal, product]
asked: The savings lead answered, in the "Close a savings account" design task (page 1b63c516), the question "DEC-0322 (MUST, legal) says close a joint account only when every holder has agreed; DEC-0360 (MUST, legal + product) says the customer closes any account on their own, with no wait on someone else. Rainy day savings is joint with Alex Moreau. Must Alex Moreau agree first, and if so what does the customer see?"
---
MUST: Close a joint account only when the other holder agrees: send the other holder a request, and close the account when they accept.
Not: closing a joint account on one holder's request alone.
Do: in the closing flow, send the other holder (in the design data, Alex Moreau) a request to agree, and close the account when they accept.

## Justification
The savings lead decided that a joint account closes only when the other holder agrees, and that the
customer starts this by sending the other holder a request. No further reason was given.

This answer follows DEC-0322 where it conflicts with DEC-0360, whose "Not" rules out "making the closure
wait on someone else". DEC-0360 is a MUST signed by legal and product, so this draft needs legal and
product to sign it before it settles the conflict.
