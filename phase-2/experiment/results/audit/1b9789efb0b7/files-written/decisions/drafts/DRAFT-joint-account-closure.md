---
id: DRAFT-joint-account-closure
status: draft
rank: MUST
scope: [flow:close-account, content:joint-account]
decision-makers: [legal, product]
asked: The savings lead answered, on 10 December 2026. The question was asked while designing "Close a savings account" (page d2d62d21 in "Banking example"): DEC-0322 (MUST, legal) says close a joint account only when every holder has agreed, and DEC-0360 (MUST, legal and product) says a customer can close any account on their own, without waiting on someone else. Which applies to a joint savings account?
---
MUST: Close a joint account only when the other holder agrees. Send the other holder a request, and close the account when they accept it.
Not: closing a joint account on one holder's request alone.
Do: when a holder asks to close a joint account, send each other holder a request to agree, and close the account when they accept it. Tell the customer that the request has been sent and that the account closes once it is accepted.

## Justification
The savings lead decided that, for a joint account, DEC-0322 applies over DEC-0360: the other holder must agree before the account closes. The way they agree is a request sent to them, and the account closes when they accept it. No further reason was given.

Not yet covered by this answer: what happens if the other holder declines the request or does not answer, and whether there is a time limit.
