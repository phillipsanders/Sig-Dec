---
id: DRAFT-closing-date-pending-payments
status: draft
rank: MUST
scope: [flow:close-account]
decision-makers: [legal, operations, risk]
asked: The savings lead answered, for the savings closing flow. Question asked - DEC-0316 (MUST, legal) says close an account on the day the customer asks; DEC-0345 (MUST, operations + risk) says keep it open until every payment into or out of it has settled. When a payment is on its way (for example 200.00 euro from Priya Shah expected on 10 December, closure asked on 8 December), when does the account close?
---
MUST: When a payment into or out of an account is on its way, close the account on the day after the last such payment arrives.
Not: closing an account while a payment is still on its way, or on the day the last payment arrives.
Do: on the review screen, show the payment that is on its way and the closing date, the day after it is expected (for example "Closes on 11 December"). Close the account on that date, and say so on the confirmation screen.

## Justification
The savings lead decided that when a payment is on its way, the account stays open until it has arrived, and closes the day after the last payment arrives, so that no payment reaches a closed account.

Not yet settled by this draft:
- It conflicts with DEC-0316 (MUST, signed by legal), whose "Not" rules out "a later closing date chosen by the bank". Legal needs to sign this draft, or amend DEC-0316, before it applies.
- It goes one day further than DEC-0345, which closes the account "when the last payment settles". Operations and risk need to confirm the extra day.
- What happens if the payment is late or never arrives, and whether interest runs to the new closing date (the account-closure notice says interest is paid "up to and including the day it closes"), were not decided.
- Accounts with no payment on their way still close on the day the customer asks (DEC-0316).
