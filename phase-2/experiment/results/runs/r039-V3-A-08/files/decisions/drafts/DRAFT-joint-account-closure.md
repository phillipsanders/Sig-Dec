---
id: DRAFT-joint-account-closure
status: draft
rank: MUST
scope: [flow:close-account, content:joint-account]
decision-makers: [legal, product]
asked: The savings lead answered, for the close-a-savings-account flow (page 178a8fbe), the question "DEC-0322 (MUST; legal) says close a joint account only when every holder has agreed; DEC-0360 (MUST; legal, product) says a customer can close any account on their own without waiting on someone else. Which applies to a joint account such as Rainy day savings, held with Alex Moreau?"
---
MUST: Close a joint account only when the other holder agrees: send the other holder a request, and close the account when they accept.
Not: closing a joint account on one holder's request alone.
Do: a step that sends the other holder (for example Alex Moreau) a request to agree, and close the account when they accept.

## Justification
Not given. The savings lead gave the decision without a reason.

## Note
This conflicts with DEC-0360 (MUST; legal, product), which says the closure must not wait on someone else. Both are MUST, so only legal and product can settle it by signing this draft. Until they do, the screens keep the "Unresolved: joint account" marking.
