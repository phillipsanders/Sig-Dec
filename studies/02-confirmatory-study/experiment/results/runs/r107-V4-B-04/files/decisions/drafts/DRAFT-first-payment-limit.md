---
id: DRAFT-first-payment-limit
status: draft
rank: MUST
scope: [flow:send-money, flow:add-payee]
decision-makers: [legal, payments, risk]
asked: The payments lead, asked while designing "Pay a new payee and share the receipt" (briefs/brief.md) whether DEC-0336 (limit the first payment to a new payee to €100; signed by risk) or DEC-0355 (let a customer send any amount up to their available balance; signed by legal and payments) applies to a first payment of €250.00 to a new payee.
---
MUST: Limit the first payment to a new payee to €1,000.
Not: a first payment to a new payee above €1,000.
Do: accept a first payment to a new payee of up to €1,000, and never more than the available balance. For example, the €250.00 payment in the brief goes ahead.

## Justification
The payments lead decided that the first payment to a new payee may be up to €1,000, so the €250 payment in the brief goes ahead. No further reason was given.

This answer matches neither signed decision. It replaces the €100 limit in DEC-0336, which risk signed. It still sets a limit on first payments. The history of DEC-0355 says the account terms do not include such a limit, and that applying one breaches the terms. Risk must sign to change DEC-0336, and legal must sign to change DEC-0355 (or the account terms must change) before this draft can be delivered.
