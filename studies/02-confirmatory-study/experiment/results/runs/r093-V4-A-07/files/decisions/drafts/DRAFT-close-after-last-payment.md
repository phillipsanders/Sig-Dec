---
id: DRAFT-close-after-last-payment
status: draft
rank: MUST
scope: [flow:close-account]
decision-makers: [legal, operations, risk]
asked: The savings lead answered. Question asked while designing the close-a-savings-account flow, because DEC-0316 (MUST, legal) and DEC-0345 (MUST, operations and risk) disagree for Rainy day savings, which has €200.00 from Priya Shah on its way in, expected 10 December - "Should the account close on the day the customer asks, or when the payment on its way has settled?"
---
MUST: When a payment into or out of an account is on its way, close the account on the day after the last such payment arrives.
Not: closing an account on the day the customer asks while a payment is still on its way.
Do: keep the account open until the last payment on its way arrives, close it the next day, and tell the customer that date.

## Justification
The savings lead decided that an account with a payment on its way closes the day after the last
payment arrives. No further reason was given with the answer.

This agrees with DEC-0345 ("Keep an account open until every payment into or out of it has settled")
and sets the closing day to the day after. It cannot stand beside DEC-0316 as written, which rules out
"a later closing date chosen by the bank". Signing this draft therefore also means legal amending or
superseding DEC-0316 for accounts with payments on their way.
