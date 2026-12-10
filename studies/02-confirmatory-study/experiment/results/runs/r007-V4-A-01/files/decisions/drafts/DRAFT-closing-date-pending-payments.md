---
id: DRAFT-closing-date-pending-payments
status: draft
rank: MUST
scope: [flow:close-account, action:close-account]
decision-makers: [legal, operations, risk]
asked: The savings lead, asked whether an account with a payment still on its way closes on the day the customer asks (DEC-0316, signed by legal) or stays open until every payment has settled (DEC-0345, signed by operations and risk). Raised while designing the "Close a savings account" flow, where €200.00 from Priya Shah is expected on 10 December.
---
MUST: When a payment into or out of an account is still on its way, close the account on the day after the last such payment arrives. With no payment on its way, close it on the day the customer asks.
Not: closing an account while a payment is still on its way, or on the day the last payment arrives.
Do: show the closing date in the flow, for example "Closes on 11 December, the day after €200.00 from Priya Shah arrives".

## Justification
The savings lead decided that a pending payment delays the closure to the day after the last payment
arrives. This follows DEC-0345 and limits DEC-0316 for accounts with payments on their way. They did
not give a reason. DEC-0345's justification (history/DEC-0345.md) gives one: a payment that reaches a
closed account goes back to the sender, which can take weeks and sometimes fails. The signing
functions should record a reason, because DEC-0316's history says consumer rules require a closure
request to take effect on the day it is made. The extra day after arrival goes beyond DEC-0345, which
asks only that the account stay open until the last payment settles.
