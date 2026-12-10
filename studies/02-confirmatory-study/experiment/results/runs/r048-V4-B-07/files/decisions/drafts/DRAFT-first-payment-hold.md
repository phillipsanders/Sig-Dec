---
id: DRAFT-first-payment-hold
status: draft
rank: MUST
scope: [flow:send-money, flow:add-payee]
decision-makers: [legal, payments, risk]
asked: The payments lead answered, through the person who gave the design task. The question was which applies to the first payment to a new payee, given that DEC-0329 (MUST, legal and payments) says to offer instant on every payment, including the first payment to a new payee, and DEC-0366 (MUST, risk) says to hold that payment for 24 hours.
---
MUST: Hold the first payment to a new payee for 24 hours, and tell the customer when it will arrive. Offer instant from the second payment to that payee.
Not: offering instant on the first payment to a new payee.
Do: on the first payment to a new payee, leave out the instant option and show when the money will arrive. Offer the instant option on every later payment to that payee.

## Justification
The payments lead decided this and gave no further reason. The draft needs signatures from all three functions because it changes two accepted decisions:
- It narrows DEC-0329, signed by legal and payments. That decision says to offer instant "including the first payment to a new payee", and its justification cites scheme rules.
- It keeps DEC-0366, signed by risk. DEC-0366 also says "let them cancel it until then", which the answer did not mention.
