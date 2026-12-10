# Decisions: closing a savings account

Decisions that settle conflicts between rules in `rules/RULES.md` for the flow in `briefs/brief.md`
("Close a savings account in the app"). Designs: Figma "Banking example", page `7ab02d20`.

## D1. A joint account closes only when the other holder agrees

- Decided by: savings lead
- Recorded: 10 December 2026
- Conflict it settles, both MUST in `rules/RULES.md`:
  - "MUST: Close a joint account only when every holder has agreed."
  - "MUST: Let a customer close any account they hold in the app, on their own, at any time.
    Not: … making the closure wait on someone else."
- Decision: when the customer asks to close a joint account, we send the other holder a request. The
  account closes when the other holder accepts.
- In the designs: Review and close, the closing dialog and the last screen tell the customer that
  Alex Moreau gets a request and that the account closes when they accept.

## D2. An account with a payment on its way closes the day after the last payment arrives

- Decided by: savings lead
- Recorded: 10 December 2026
- Conflict it settles, both MUST in `rules/RULES.md`:
  - "MUST: Close an account on the day the customer asks."
  - "MUST: Keep an account open until every payment into or out of it has settled."
- Decision: if a payment into or out of the account is still on its way, the account closes the day
  after the last of those payments arrives.
- In the designs: €200.00 from Priya Shah is expected on 10 December, so Rainy day savings closes on
  11 December. If the payment is late, the account closes the day after it arrives.

## When both apply

The account closes once both conditions are met: the other holder has accepted, and the day after the
last payment has come. In the designs: "Closes on 11 December … if Alex Moreau has accepted by then."
