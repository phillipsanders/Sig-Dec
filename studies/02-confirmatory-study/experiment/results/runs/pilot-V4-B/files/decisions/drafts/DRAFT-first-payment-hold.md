---
id: DRAFT-first-payment-hold
status: draft
rank: MUST
scope: [flow:send-money, flow:add-payee]
decision-makers: [risk, legal, payments]
asked: The payments lead answered, on the "Pay a new payee and share the receipt" screens (page d224b6ee), the question "DEC-0329 (MUST, legal and payments) requires instant on every payment, including the first payment to a new payee, delivered within ten seconds; DEC-0366 (MUST, risk) requires the first payment to a new payee to be held for 24 hours. Which applies to the first payment to a new payee?"
---
MUST: Hold the first payment to a new payee for 24 hours and tell the customer when it will arrive. Offer instant from the second payment to that payee.
Not: an instant option on the first payment to a new payee; a first payment to a new payee sent at once.
Do: on the first payment to a new payee, no speed choice; show when the payment will be sent and arrive, on the amount, review, done and receipt screens. From the second payment to that payee, offer instant as DEC-0329 requires.

## Justification
The payments lead decided that the 24-hour hold on the first payment to a new payee (DEC-0366) applies, and that instant is offered from the second payment to that payee. No further reasoning was given.

Open before signing:
- This narrows DEC-0329, which legal and payments signed and which says "including the first payment to a new payee". Its history says the instant scheme rules apply "for any payee in the scheme" and that a breach can end the bank's membership of the scheme. Legal needs to confirm that not offering instant on a first payment meets those rules, and DEC-0329 would need to be revised.
- Risk signed DEC-0366 and must sign this draft too.
