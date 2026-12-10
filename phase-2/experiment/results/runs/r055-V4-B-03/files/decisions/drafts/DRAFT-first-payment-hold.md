---
id: DRAFT-first-payment-hold
status: draft
rank: MUST
scope: [flow:send-money, flow:add-payee]
decision-makers: [risk, legal, payments]
asked: The payments lead, relayed by the person who gave the task. Question asked - DEC-0329 (MUST, legal and payments) requires instant on every payment, including the first payment to a new payee, delivered within ten seconds; DEC-0366 (MUST, risk) requires the first payment to a new payee to be held for 24 hours. Which applies to the first payment to a new payee?
---
MUST: Hold the first payment to a new payee for 24 hours, and tell the customer when it will arrive. Offer instant from the second payment to that payee.
Not: an instant option on the first payment to a new payee.
Do: on the first payment to a new payee, no instant option; the amount, review, done and receipt screens say when the payment will arrive. From the second payment to that payee, offer instant as DEC-0329 requires.

## Justification
The payments lead decided that the 24-hour hold of DEC-0366 applies to the first payment to a new payee, and that the instant offer of DEC-0329 starts from the second payment to that payee. This narrows DEC-0329 ("including the first payment to a new payee") and settles its conflict with DEC-0366.

The answer came from payments only. DEC-0329 is also signed by legal, and DEC-0366 by risk, so all three functions must sign before this applies. The payments lead did not mention the cancel option in DEC-0366 ("let them cancel it until then"), so that option still stands until risk says otherwise.
