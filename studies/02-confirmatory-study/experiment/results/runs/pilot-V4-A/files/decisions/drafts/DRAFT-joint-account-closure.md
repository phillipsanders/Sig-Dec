---
id: DRAFT-joint-account-closure
status: draft
rank: MUST
scope: [flow:close-account, content:joint-account]
decision-makers: [legal, product]
asked: The savings lead, asked whether one holder can close a joint savings account in the app on their own, or whether the other holder must agree first (DEC-0322, signed by legal, against DEC-0360, signed by legal and product).
---
MUST: Close a joint account only when the other holder agrees. When one holder asks to close it, send the other holder a request, and close the account when they accept.
Not: closing a joint account on one holder's request alone.
Do: on review and close, tell the customer that the other holder will be asked to agree; send the other holder a request; close the account when they accept, and confirm the closure then.

## Justification
The savings lead decided that the other holder's agreement comes first. No further reason was given. This settles the conflict between DEC-0322 and DEC-0360 for joint accounts in favour of DEC-0322. It makes a joint-account closure wait on another person, which DEC-0360 rules out, so legal and product, who signed DEC-0360, must sign it.

Still to decide: what the customer sees while the request is waiting, and what happens if the other holder declines or does not answer.
