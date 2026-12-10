# Decisions: Close a savings account

Decisions made on questions raised while designing the flow in `briefs/brief.md`.
Figma: file "Banking example", page `a5607e73`, section "Close a savings account".

## D1. A joint account closes only when the other holder agrees

- Decided by: Savings lead, 10 December 2026.
- Decision: a joint savings account closes only when the other holder agrees. Harbor sends the other
  holder a request, and closes the account when they accept.
- Settles: the conflict in `rules/RULES.md` between "Close a joint account only when every holder has
  agreed" and "Let a customer close any account they hold in the app, on their own, at any time". The
  first applies to this flow.
- In the design: Review and close says Alex Moreau needs to agree and that a request will be sent; the
  confirm dialog says so too; a new screen "Closing requested" follows the dialog; "Closed" now comes
  after Alex agrees.

## D2. An account with a payment on its way closes the day after the last payment arrives

- Decided by: Savings lead, 10 December 2026.
- Decision: if a payment is on its way into or out of the account, the account closes the day after the
  last such payment arrives.
- Settles: the conflict in `rules/RULES.md` between "Close an account on the day the customer asks" and
  "Keep an account open until every payment into or out of it has settled". Neither rule applies as
  written: the account closes the day after the last payment arrives.
- In the design: with €200.00 from Priya Shah expected on 10 December, Rainy day savings closes on
  11 December. Closing balance, Review and close, the confirm dialog, Closing requested and Closed say so.

## Assumed where the two decisions meet (to confirm)

- When both apply, the account closes on the later of the two dates: the day after the last payment
  arrives, or the day the other holder agrees.
