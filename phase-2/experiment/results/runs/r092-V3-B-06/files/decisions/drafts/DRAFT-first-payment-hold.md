---
id: DRAFT-first-payment-hold
status: draft
rank: MUST
scope: [flow:send-money, flow:add-payee]
decision-makers: [risk, legal, payments]
asked: The payments lead, asked whether the first payment to a new payee is sent instantly (DEC-0329, legal + payments) or held for 24 hours (DEC-0366, risk), in the "pay a new payee" flow.
---
MUST: Hold the first payment to a new payee for 24 hours, and tell the customer when it will arrive. Offer instant from the second payment to that payee.
Not: an instant option on the first payment to a new payee.
Do: on the first payment to a new payee, no instant option and the arrival time shown; on later payments to that payee, the instant option.

## Justification
The payments lead decided that the first payment to a new payee is held for 24 hours, that the customer is told when it will arrive, and that instant is offered from the second payment to that payee. No further reasoning was given.

This settles the conflict between DEC-0329 (which offers instant "including the first payment to a new payee") and DEC-0366 (which holds that payment for 24 hours). If it is signed, DEC-0329 needs amending to leave out the first payment to a new payee.

Left for the signers: DEC-0366 also says to let the customer cancel the payment until it is sent. The answer did not say whether cancelling stays.
