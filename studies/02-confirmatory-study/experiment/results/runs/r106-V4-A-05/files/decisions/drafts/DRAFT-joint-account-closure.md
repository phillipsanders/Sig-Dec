---
id: DRAFT-joint-account-closure
status: draft
rank: MUST
scope: [flow:close-account, content:joint-account]
decision-makers: [legal, product]
asked: The savings lead, asked "Can one joint holder close Rainy day savings alone, or must Alex Moreau agree first?" (DEC-0322 vs DEC-0360, both MUST)
---
MUST: Close a joint account only when the other holder agrees: send the other holder a request, and close the account when they accept.
Not: closing a joint account on one holder's request alone.
Do: in the closing flow, send the other holder a request to agree, tell the customer it has been sent, and close the account when the other holder accepts.

## Justification
The savings lead decided that a joint account closes only with the other holder's agreement: the customer starts the closure, Harbor sends the other holder (here, Alex Moreau) a request, and the account closes when they accept. This follows DEC-0322 (each holder owns the money in a joint account). It conflicts with DEC-0360 ("not … making the closure wait on someone else"), which legal and product signed, so it needs their signatures before it can be applied.
