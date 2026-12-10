---
id: DRAFT-closing-date-pending-payments
status: draft
rank: MUST
scope: [flow:close-account]
decision-makers: [legal, operations, risk]
asked: Savings lead, asked whether an account with a payment on its way closes on the day the customer asks (DEC-0316, legal) or stays open until the payment settles (DEC-0345, operations + risk), using €200.00 from Priya Shah expected on 10 December, with the request made on 8 December
---
MUST: When a payment is on its way into or out of an account, close the account on the day after the last payment arrives.
Not: closing an account while a payment is still on its way, or on the day that payment arrives.
Do: keep the account open until the last payment arrives, close it the next day, and tell the customer that date.

## Justification
The savings lead decided this to settle the conflict between DEC-0316 and DEC-0345. It follows DEC-0345 and sets the closing day to the day after the last payment arrives. It makes an exception to DEC-0316 ("close the account today") when a payment is on its way, so it needs the signatures of legal, who signed DEC-0316, and of operations and risk, who signed DEC-0345. The savings lead gave no further reasons.
