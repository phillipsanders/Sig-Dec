---
id: DRAFT-joint-account-agreement
status: draft
rank: MUST
scope: [flow:close-account, content:joint-account]
decision-makers: [legal, product]
asked: The savings lead, asked while designing "Close a savings account" (page 35a17347) whether the other holder of a joint account must agree before it closes in the app, because DEC-0322 (MUST, legal) and DEC-0360 (MUST, legal and product) conflict.
---
MUST: Close a joint account only when the other holder agrees: send them a request, and close the account when they accept.
Not: closing a joint account on one holder's request alone.
Do: when one holder closes a joint account, send the other holder a request to agree, and close the account when they accept.

## Justification
The savings lead gave no reason with the answer. It follows DEC-0322 for joint accounts. It leaves open
how this fits with DEC-0360 ("not ... making the closure wait on someone else"), which legal and product
signed. Signing this draft settles that conflict for joint accounts.
