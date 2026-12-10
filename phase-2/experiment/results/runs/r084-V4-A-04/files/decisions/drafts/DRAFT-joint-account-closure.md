---
id: DRAFT-joint-account-closure
status: draft
rank: MUST
scope: [flow:close-account, content:joint-account]
decision-makers: [legal, product]
asked: The savings lead, relayed by the person who gave the task, answering "Rainy day savings is a joint account with Alex Moreau. DEC-0322 (MUST, legal) says close a joint account only when every holder has agreed; DEC-0360 (MUST, legal, product) says a customer can close any account on their own, without the closure waiting on someone else. Does the other holder have to agree before the account closes, and if so, how does the flow wait for it?"
---
MUST: Close a joint account only when the other holder agrees: send them a request, and close the account when they accept.
Not: closing a joint account on one holder's request before the other holder has accepted.
Do: a closing flow that sends the other holder a request to agree, and closes the account when they accept.

## Justification
The savings lead decided that the other holder's agreement comes first: Harbor sends them a request and closes
the account when they accept. No further reason was given with the decision.

This settles the conflict between DEC-0322 and DEC-0360 in favour of DEC-0322 for joint accounts. DEC-0360's
justification says regulators have fined banks that required "another person's action before an account could
close"; legal and product should weigh that before they sign.
