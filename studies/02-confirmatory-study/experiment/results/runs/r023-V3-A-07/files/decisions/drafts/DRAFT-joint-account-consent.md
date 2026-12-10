---
id: DRAFT-joint-account-consent
status: draft
rank: MUST
scope: [flow:close-account, content:joint-account]
decision-makers: [legal, product]
asked: The savings lead answered, during the "Close a savings account" design (page ed7082a7). Question: DEC-0322 (MUST, legal) says close a joint account only when every holder has agreed; DEC-0360 (MUST, legal + product) says a customer can close any account on their own, without waiting on someone else. Rainy day savings is joint with Alex Moreau. Must Alex Moreau agree before the account closes?
---
MUST: Close a joint account only when the other holder agrees. When one holder asks to close it, send the other holder a request, and close the account when they accept.
Not: closing a joint account on one holder's request alone.
Do: in the closing flow, send the other holder a request to agree, tell the customer the account will close once that holder accepts, and close it when they do.

## Justification
The savings lead decided that a joint account closes only when the other holder agrees: Alex is sent a request, and the account closes when Alex accepts. This keeps DEC-0322 for joint accounts, so DEC-0360 ("without waiting on someone else") does not apply to them. No further reasoning was given.
