---
id: DRAFT-joint-account-closure-consent
status: draft
rank: MUST
scope: [flow:close-account, content:joint-account]
decision-makers: [legal, product]
asked: The savings lead answered, relayed by the person who gave the task. Question: DEC-0322 (MUST, legal) says close a joint account only when every holder has agreed; DEC-0360 (MUST, legal + product) says a customer can close any account on their own, without the closure waiting on someone else. Rainy day savings is joint with Alex Moreau. Does the other holder need to agree before the account closes, and if so, what does the flow show?
---
MUST: Close a joint account only when the other holder agrees: send the other holder a request, and close the account when they accept.
Not: closing a joint account on one holder's request alone.
Do: when a customer asks to close a joint account, send the other holder a request to agree; tell the customer the request has been sent and that the account closes when the other holder accepts.

## Justification
The savings lead gave no reason when the answer was passed on. Their decision settles the conflict between DEC-0322 and DEC-0360 for joint accounts in favour of DEC-0322. For a joint account this goes against what DEC-0360 rules out ("making the closure wait on someone else"), so legal and product must both sign before this applies.
