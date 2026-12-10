---
id: DRAFT-first-payment-hold
status: draft
rank: MUST
scope: [flow:send-money, flow:add-payee]
decision-makers: [legal, payments, risk]
asked: The payments lead, relayed by the person who gave the task. Question asked - DEC-0329 (MUST, legal and payments) requires an instant option on every payment, including the first payment to a new payee, delivered within ten seconds; DEC-0366 (MUST, risk) requires the first payment to a new payee to be held for 24 hours. Which applies to the first payment to a new payee?
---
MUST: Hold the first payment to a new payee for 24 hours, tell the customer when it will arrive, and offer instant from the second payment to that payee.
Not: an instant option on the first payment to a new payee; a first payment to a new payee sent at once.
Do: no instant choice on the first payment to a new payee; the review, done and receipt screens say when the payment will arrive. From the second payment to that payee, offer instant.

## Justification
The payments lead decided that the first payment to a new payee is held for 24 hours and the customer is
told when it will arrive, and that instant is offered from the second payment to that payee.

Not yet settled before signing:
- This narrows DEC-0329, which says instant is offered "on every payment, including the first payment to
  a new payee", and which legal co-signed. Its history says the instant scheme rules forbid accepting an
  instant payment and sending it later, and that a breach can end the bank's membership of the scheme.
  This draft avoids that by not offering instant on a first payment. Legal must confirm that the scheme
  rules allow this.
- DEC-0366 says the customer can cancel until the payment is sent. The payments lead's answer does not
  mention cancelling. Confirm that the cancel option stays.
- If signed, this supersedes DEC-0329 for first payments to a new payee and agrees with DEC-0366.
