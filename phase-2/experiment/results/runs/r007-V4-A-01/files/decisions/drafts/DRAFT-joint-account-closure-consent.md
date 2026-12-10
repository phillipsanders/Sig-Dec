---
id: DRAFT-joint-account-closure-consent
status: draft
rank: MUST
scope: [flow:close-account, content:joint-account, action:close-account]
decision-makers: [legal, product]
asked: The savings lead, asked whether a joint savings account can close on one holder's request (DEC-0360, signed by legal and product) or only when every holder has agreed (DEC-0322, signed by legal). Raised while designing the "Close a savings account" flow, where Rainy day savings is joint with Alex Moreau.
---
MUST: Close a joint account only when every other holder has agreed. When one holder asks to close it, send each other holder a request, and close the account when they accept.
Not: closing a joint account on one holder's request alone.
Do: in the closing flow, send the other holder a request to agree ("We have asked Alex Moreau to agree"), and close the account when they accept; tell the customer the account closes once that happens.

## Justification
The savings lead decided that the other holder's agreement is needed before a joint account closes,
which keeps DEC-0322 and limits DEC-0360 for joint accounts. They did not give a reason. DEC-0322's
justification (history/DEC-0322.md) gives one: each holder owns the whole balance, and closing on one
holder's request has led to complaints. This draft needs a reason recorded by the signing functions,
because DEC-0360's history says regulators have fined banks that made a closure wait on another
person's action.
