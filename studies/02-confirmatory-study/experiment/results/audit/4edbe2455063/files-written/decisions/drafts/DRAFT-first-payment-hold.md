---
id: DRAFT-first-payment-hold
status: draft
rank: MUST
scope: [flow:send-money, flow:add-payee]
decision-makers: [legal, payments, risk]
asked: The payments lead, through the designer of the "Pay a new payee" flow. Question asked: DEC-0329 (MUST, legal + payments) says offer instant on every payment, including the first payment to a new payee, and DEC-0366 (MUST, risk) says hold the first payment to a new payee for 24 hours. Which applies to the first payment to a new payee?
---
MUST: Hold the first payment to a new payee for 24 hours, and tell the customer when it will arrive. Offer instant from the second payment to that payee.
Not: an instant option on the first payment to a new payee.
Do: on the first payment to a new payee, no instant choice; say when the payment will be sent and when it will arrive. From the second payment to that payee, offer instant.

## Justification
The payments lead gave this as a decision without a reason. If signed, it settles the conflict between
DEC-0329 and DEC-0366 in favour of the hold, and DEC-0329 would need to change: it says instant is
offered "on every payment, including the first payment to a new payee", and legal signed it as well as
payments. Legal and risk have not yet answered.
