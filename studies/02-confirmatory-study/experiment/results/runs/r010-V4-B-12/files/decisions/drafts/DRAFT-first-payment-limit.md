---
id: DRAFT-first-payment-limit
status: draft
rank: MUST
scope: [flow:add-payee, flow:send-money]
decision-makers: [risk, legal, payments]
asked: The payments lead answered the question "Can the first payment to a new payee be more than €100?", asked because DEC-0336 (MUST, risk: cap at €100) and DEC-0355 (MUST, legal and payments: any amount up to the available balance) disagree.
---
MUST: Let the first payment to a new payee be up to €1,000.
Not: a first payment to a new payee above €1,000.
Do: accept a first payment to a new payee of up to €1,000, within the available balance.

## Justification
The payments lead decided this. They gave no reason beyond the decision itself. They confirmed that
the €250.00 payment in the "Pay a new payee and share the receipt" brief goes ahead.

The draft disagrees with both accepted decisions:
- DEC-0336 (risk) caps the first payment at €100. This draft raises the cap to €1,000.
- DEC-0355 (legal and payments) forbids any limit the customer did not agree to. Its history says a
  cap on first payments is not in the account terms. A €1,000 cap is still such a limit.

So risk and legal need to sign before it can be accepted, and DEC-0336 and DEC-0355 need amending.
The answer does not say what the customer sees above €1,000. DEC-0336's "explain that the limit lifts
after the first payment" would be the natural wording, but nobody has confirmed it.
