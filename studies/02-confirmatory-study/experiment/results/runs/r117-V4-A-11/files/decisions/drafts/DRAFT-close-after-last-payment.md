---
id: DRAFT-close-after-last-payment
status: draft
rank: MUST
scope: [flow:close-account]
decision-makers: [legal, operations, risk]
asked: The savings lead, asked while designing "Close a savings account" (page 35a17347) when an account closes if a payment into or out of it is still on its way, because DEC-0316 (MUST, legal: close on the day the customer asks) and DEC-0345 (MUST, operations and risk: keep the account open until every payment has settled) conflict.
---
MUST: When a payment into or out of an account is on its way, close the account the day after the last payment arrives.
Not: closing an account while a payment is still on its way, or on the day the last payment arrives.
Do: keep the account open, close it the day after the last payment arrives, and tell the customer that date. For example, a payment expected on 10 December means the account closes on 11 December.

## Justification
The savings lead gave no reason with the answer. It follows DEC-0345 in keeping the account open, adds
one day after the last payment arrives, and sets aside DEC-0316's same-day close in this case. Signing
this draft settles that conflict.
