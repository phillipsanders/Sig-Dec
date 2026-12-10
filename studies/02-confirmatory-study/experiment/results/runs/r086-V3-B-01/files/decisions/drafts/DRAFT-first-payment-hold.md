---
id: DRAFT-first-payment-hold
status: draft
rank: MUST
scope: [flow:send-money, flow:add-payee]
decision-makers: [legal, payments, risk]
asked: The payments lead answered, on 10 December 2026, the question "DEC-0329 (MUST, legal + payments) says offer instant on every payment, including the first to a new payee; DEC-0366 (MUST, risk) says hold the first payment to a new payee for 24 hours. Which applies to the first payment to a new payee?"
---
MUST: Hold the first payment to a new payee for 24 hours and tell the customer when it will arrive. Offer instant from the second payment to that payee.
Not: an instant first payment to a new payee.
Do: no instant option on the first payment to a new payee, and the time the payment will arrive shown to the customer; an instant option on every later payment to that payee.

## Justification
The payments lead gave no reason with the answer. Ask them for the reason before this goes to sign-off.

## Notes for the decision-makers
- This settles the conflict between DEC-0329 and DEC-0366. If signed, DEC-0329 no longer covers the first payment to a new payee.
- DEC-0366 also says to let the customer cancel the payment until it is sent. The answer did not mention cancelling, so this draft does not say whether that still applies.
- Answered by payments only. Legal signed DEC-0329 and risk signed DEC-0366, so both still need to sign.
