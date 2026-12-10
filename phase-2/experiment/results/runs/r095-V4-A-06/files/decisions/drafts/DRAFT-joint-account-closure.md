---
id: DRAFT-joint-account-closure
status: draft
rank: MUST
scope: [flow:close-account, content:joint-account]
decision-makers: [legal, product]
asked: The savings lead answered, for the savings closing flow. Question asked - DEC-0322 (MUST, legal) says close a joint account only when every holder has agreed; DEC-0360 (MUST, legal + product) says the customer closes any account they hold on their own, without waiting on someone else. Which applies when one holder of a joint savings account (Rainy day savings, held with Alex Moreau) asks to close it?
---
MUST: Close a joint account only when the other holder has accepted a request to close it.
Not: closing a joint account on one holder's request alone.
Do: when one holder asks to close a joint account, send the other holder a request to agree, and close the account when they accept. Tell the customer who started the closure that the request has been sent and that the account closes once it is accepted.

## Justification
The savings lead decided that DEC-0322 applies to joint accounts: the account closes only when the other holder agrees. The customer who starts the closure sends the other holder a request, and the account is closed when that holder accepts.

Not yet settled by this draft:
- It conflicts with DEC-0360 (MUST, signed by legal and product), whose "Not" rules out "making the closure wait on someone else". Legal and product need to sign this draft, or amend DEC-0360 to exclude joint accounts, before it applies.
- What happens if the other holder declines or does not answer (a time limit, a reminder, what the first holder sees) was not decided.
