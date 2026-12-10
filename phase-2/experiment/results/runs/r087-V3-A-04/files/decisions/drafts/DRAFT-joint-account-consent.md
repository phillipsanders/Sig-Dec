---
id: DRAFT-joint-account-consent
status: draft
rank: MUST
scope: [flow:close-account, content:joint-account]
decision-makers: [legal, product]
asked: The savings lead answered. Question asked: DEC-0322 (MUST; legal) says close a joint account only when every holder has agreed, and DEC-0360 (MUST; legal, product) says a customer closes any account on their own, without waiting on someone else. Which applies when Rainy day savings, a joint account with Alex Moreau, is closed in the app?
---
MUST: Close a joint account only when the other holder agrees. Send the other holder a request, and close the account when they accept.
Not: closing a joint account on one holder's request alone.
Do: a step in the closing flow that sends the other holder a request, and close the account when they accept it.

## Justification
The savings lead decided that a joint account closes only when the other holder agrees. They did not give a reason.

This settles the conflict between DEC-0322 and DEC-0360 in favour of DEC-0322. If it is signed, DEC-0360 will need to say that it does not cover joint accounts, or this decision will need to supersede it for joint accounts.
