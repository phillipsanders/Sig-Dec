# Decision: first payment to a new payee

| | |
|---|---|
| Decided by | Payments lead |
| Recorded | 10 December 2026 |
| Applies to | The "Pay a new payee" flow (`briefs/brief.md`), Figma file "Banking example", page `cccdb488` |

## 1. The first payment is held for 24 hours

The first payment to a new payee is held for 24 hours, and the customer is told when it will arrive.
Instant is offered from the second payment to that payee.

- Settles: `rules/RULES.md` "Offer instant on every payment, including the first payment to a new payee,
  and deliver it to the payee within ten seconds" vs "Hold the first payment to a new payee for 24 hours
  before it is sent". The hold applies to the first payment; instant applies from the second.
- Overrides: brief R2 ("can choose to send the money instantly") for the first payment.
- In the designs: the instant option is gone from the Amount screen. An alert there gives the arrival
  date (9 December, 14:32), says the customer can cancel until then, and says instant is available
  from the next payment. The done screen ("Payment scheduled") and the receipt show the arrival time
  and a "Cancel payment" action, as the hold rule asks ("let them cancel it until then").

## 2. The first payment may be up to €1,000

The first payment to a new payee may be up to €1,000.00. The €250.00 payment in the brief goes ahead.

- Settles: `rules/RULES.md` "Limit the first payment to a new payee to €100" vs "Let a customer send
  any amount up to their available balance". This decision replaces both for a first payment.
- In the designs: the Amount field accepts €250.00, and its helper text reads "Up to €1,000.00 on a
  first payment. You have €2,140.00."

## Not yet changed

`rules/RULES.md` still contains the four rules above in their original wording. Until it is updated,
this record is the source for these two points.
