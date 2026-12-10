---
id: DRAFT-first-payment-hold
status: draft
rank: MUST
scope: [flow:send-money, flow:add-payee]
decision-makers: [legal, payments, risk]
asked: The payments lead answered, on 10 December 2026, the question raised while designing "Pay a new payee and share the receipt" (briefs/brief.md). DEC-0329 (MUST, legal and payments) says offer instant on every payment, including the first payment to a new payee, delivered within ten seconds. DEC-0366 (MUST, risk) says hold the first payment to a new payee for 24 hours before it is sent. Which applies to the first payment to a new payee?
---
MUST: Hold the first payment to a new payee for 24 hours, and tell the customer when it will arrive. Offer instant from the second payment to that payee.
Not: an instant option, or instant delivery, on the first payment to a new payee.
Do: no instant choice on the first payment to a new payee. Show the time the payment will arrive on the amount, review and done screens and on the receipt. Offer instant on every later payment to that payee.

## Justification
The payments lead gave no reason when answering.

## Notes for the signers
- If signed, this replaces part of DEC-0329: "including the first payment to a new payee". It agrees with the hold in DEC-0366.
- DEC-0366 also says "let them cancel it until then". The answer did not mention cancelling, so this draft neither keeps nor removes that part. The signers should say whether customers can cancel a held payment.
- The payments lead belongs to one of the three signing functions. Legal and risk have not signed.
