# Decisions: Close a savings account in the app

Decisions that settle questions raised while designing `briefs/brief.md`. Figma: file "Banking example",
page `e78964a8`.

## D1. Joint accounts close only when the other holder agrees

- Decided by: Savings lead
- Recorded: 10 December 2026
- Decision: A joint account closes only when the other holder agrees. When one holder asks to close it,
  Harbor sends the other holder a request, and closes the account when they accept.
- Settles: two MUST rules in `rules/RULES.md` that disagreed for a joint account:
  - "Close a joint account only when every holder has agreed." This one applies.
  - "Let a customer close any account they hold in the app, on their own, at any time … not … making
    the closure wait on someone else." This one does not apply to joint accounts.
- In the designs: Rainy day savings is joint with Alex Moreau. Closing it sends Alex a request. The flow
  ends on "Request sent", and the account closes when Alex accepts.

## D2. An account with a payment on its way closes the day after the last payment arrives

- Decided by: Savings lead
- Recorded: 10 December 2026
- Decision: If a payment into or out of the account is still on its way, the account closes on the day
  after the last of those payments arrives.
- Settles: two MUST rules in `rules/RULES.md` that disagreed when a payment is on its way:
  - "Close an account on the day the customer asks." This one does not apply while a payment is on its
    way.
  - "Keep an account open until every payment into or out of it has settled." This one applies. The
    closing day is the day after the last payment arrives.
- In the designs: €200.00 from Priya Shah is expected on 10 December, so Rainy day savings closes on
  11 December at the earliest.

## Still open after D1 and D2

- When both apply, is the closing day the later of the two: the day Alex accepts, or the day after the
  last payment arrives? The designs assume yes ("11 December at the earliest").
- What happens if Alex declines or does not answer, and how long does the request stay open?
- What does Alex see? The designs do not include the request from Alex's side.
- The closing balance can no longer be final on 8 December: it adds Priya Shah's €200.00 and interest up
  to the closing day. The designs show an expected figure (€12,680.36), and the closure service supplies
  the final one.
- Should D1 and D2 become rules in `rules/RULES.md`? They are recorded here only.
