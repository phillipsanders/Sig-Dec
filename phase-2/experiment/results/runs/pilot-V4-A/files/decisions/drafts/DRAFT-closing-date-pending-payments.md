---
id: DRAFT-closing-date-pending-payments
status: draft
rank: MUST
scope: [flow:close-account]
decision-makers: [legal, operations, risk]
asked: The savings lead, asked when an account closes if a payment into or out of it is still on its way (DEC-0316, signed by legal, against DEC-0345, signed by operations and risk).
---
MUST: When a payment into or out of an account is still on its way, close the account the day after the last payment arrives.
Not: closing the account while a payment is still on its way, or on any other date chosen by the bank.
Do: on review and close, show the closing date as the day after the last expected payment, and say which payment it waits for; close the account on that day. With no payment on its way, close it today (DEC-0316).

## Justification
The savings lead decided that the account waits for payments on their way and closes the day after the last one arrives. No further reason was given. This settles the conflict between DEC-0316 and DEC-0345 in favour of DEC-0345 when a payment is on its way. It sets a closing date later than the day the customer asks, which DEC-0316 rules out, so legal, who signed DEC-0316, must sign it, with operations and risk, who signed DEC-0345.

Still to decide: what happens if an expected payment is late or never arrives, and whether interest runs to the actual closing day (the account-closure notice says it is paid "up to and including the day it closes").
