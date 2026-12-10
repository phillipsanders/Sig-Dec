---
id: DRAFT-joint-account-consent
status: draft
rank: MUST
scope: [flow:close-account, content:joint-account]
decision-makers: [legal, product]
asked: The savings lead, answering the question raised while designing "Close a savings account" (brief 1 December 2026), "DEC-0322 (MUST, legal) says close a joint account only when every holder has agreed; DEC-0360 (MUST, legal and product) says the customer can close any account alone, without the closure waiting on someone else. Which applies to a joint account?"
---
MUST: Close a joint account only when the other holder agrees. Send the other holder a request, and close the account when they accept it.
Not: closing a joint account on one holder's request alone.
Do: when the customer closes a joint account, send the other holder a request to agree, tell the customer the request has been sent, and close the account when the other holder accepts.

## Justification
The savings lead stated the decision and did not give a reason. It agrees with DEC-0322 and limits DEC-0360 for joint accounts. Once it is signed, DEC-0360 needs an exception for joint accounts, or a `supersedes` entry. The signers should choose which.
