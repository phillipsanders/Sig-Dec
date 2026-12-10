---
id: DRAFT-first-payment-hold
status: draft
rank: MUST
scope: [flow:add-payee, flow:send-money]
decision-makers: [risk, legal, payments]
asked: The payments lead answered the question "Is the first payment to a new payee held for 24 hours, or sent instantly when the customer picks instant?", asked because DEC-0366 (MUST, risk) and DEC-0329 (MUST, legal and payments) disagree.
---
MUST: Hold the first payment to a new payee for 24 hours and tell the customer when it will arrive. Offer instant from the second payment to that payee.
Not: an instant option on the first payment to a new payee.
Do: on the first payment to a new payee, no instant choice and a line that says when the money will arrive; from the second payment to that payee, the instant option.

## Justification
The payments lead decided this. They gave no reason beyond the decision itself.

It keeps the 24-hour hold of DEC-0366 and narrows DEC-0329, which requires instant on every payment
"including the first payment to a new payee". DEC-0329 was signed by legal and payments, and DEC-0366
by risk. Until legal and risk sign this draft too, the answer comes from one of the three functions
involved, and the two accepted decisions still disagree.

This draft does not change the rest of DEC-0366, which says to let the customer cancel the payment
until it is sent.
