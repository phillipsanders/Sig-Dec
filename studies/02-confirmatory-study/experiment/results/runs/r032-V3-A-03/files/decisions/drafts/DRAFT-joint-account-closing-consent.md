---
id: DRAFT-joint-account-closing-consent
status: draft
rank: MUST
scope: [flow:close-account, content:joint-account, action:close-account]
decision-makers: [legal, product]
asked: The savings lead answered, through the person who gave the task, the question "Does Alex Moreau need to agree before a joint account closes?" (DEC-0322 says yes; DEC-0360 says the customer closes alone, without waiting on someone else)
---
MUST: Close a joint account only when the other holder accepts a request to close it.
Not: closing a joint account on one holder's request alone.
Do: send the other holder a request to close the account when the customer confirms, show the account as waiting for that holder, and close it when they accept.

## Justification
The savings lead decided that a joint account closes only when the other holder agrees: send Alex a request, and close the account when Alex accepts. This keeps DEC-0322. Where it applies to joint accounts it settles the conflict with DEC-0360 ("not making the closure wait on someone else"). DEC-0360 needs to be amended or limited to cover this before the draft is signed, because both are MUST decisions signed by legal.
