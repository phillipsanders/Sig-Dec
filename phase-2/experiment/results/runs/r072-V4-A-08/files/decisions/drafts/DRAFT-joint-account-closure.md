---
id: DRAFT-joint-account-closure
status: draft
rank: MUST
scope: [flow:close-account, content:joint-account]
decision-makers: [legal, product]
asked: The savings lead, asked whether closing a joint savings account must wait for the other holder to agree (DEC-0322, signed by legal) or whether one holder can close it alone (DEC-0360, signed by legal and product).
---
MUST: Close a joint account only when the other holder has accepted a request to close it.
Not: closing a joint account on one holder's request alone.
Do: when a holder asks to close a joint account, send the other holder a request in the app, and close the account when they accept it.

## Justification
The savings lead decided that a joint account closes only when the other holder agrees: Harbor sends
the other holder (in the design data, Alex Moreau) a request, and closes the account when they accept.
This settles the conflict between DEC-0322 and DEC-0360 for joint accounts in favour of DEC-0322.
DEC-0360 was signed by legal and product, and DEC-0322 by legal, so both functions need to sign this
draft before it applies.
