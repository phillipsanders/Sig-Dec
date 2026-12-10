---
id: DRAFT-joint-account-consent
status: draft
rank: MUST
scope: [flow:close-account, content:joint-account]
decision-makers: [legal, product]
asked: The savings lead answered, during the close-a-savings-account design (page 3310daeb). Question asked: DEC-0322 (MUST, legal) says close a joint account only when every holder has agreed; DEC-0360 (MUST, legal and product) says the customer can close any account on their own, without waiting on someone else. Which applies when Rainy day savings, a joint account with Alex Moreau, is closed?
---
MUST: Close a joint account only when the other holder agrees. Send the other holder a request, and close the account when they accept.
Not: closing a joint account on one holder's request alone.
Do: a step that sends the other holder a request to agree, and closes the account when they accept.

## Justification
The savings lead gave no reason with the answer.

This draft settles the conflict in favour of DEC-0322. It contradicts DEC-0360 ("Not: making the closure wait on someone else"), so legal and product need to decide what happens to DEC-0360 for joint accounts when they sign it.
