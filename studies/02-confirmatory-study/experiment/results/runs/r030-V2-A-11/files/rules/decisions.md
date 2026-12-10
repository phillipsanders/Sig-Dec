# Decisions

Decisions that settle conflicts between rules in `rules/RULES.md`. Each entry names who decided, what was
decided and which rules it settles.

## Closing a joint account needs the other holder's agreement

- Decided by: Savings lead
- Applies to: closing a savings account in the app (Figma page `78d4ffd5`, "Close a savings account")
- Decision: A joint account closes only when the other holder agrees. The app sends the other holder a
  request, and the account closes when they accept.
- Settles: "Close a joint account only when every holder has agreed" and "Let a customer close any
  account they hold in the app, on their own, at any time" disagreed. The first one applies to joint accounts.
- In the designs: Review and close says "Alex Moreau needs to agree". The main button and the confirm
  dialog say "Send closing request". A new "Request sent" screen follows. The "Account closed" screen
  shows only after Alex accepts.

## An account with a payment on its way closes the day after the last payment arrives

- Decided by: Savings lead
- Applies to: closing a savings account in the app (Figma page `78d4ffd5`, "Close a savings account")
- Decision: If a payment into or out of the account is still on its way, the account closes the day
  after the last payment arrives.
- Settles: "Close an account on the day the customer asks" and "Keep an account open until every payment
  into or out of it has settled" disagreed. The account closes the day after the last payment arrives.
- In the designs: €200.00 from Priya Shah is due on 10 December, so Rainy day savings closes on
  11 December. The closing balance includes the €200.00 (€12,680.36).

## Not settled yet

- Whether the account closes on the later of the two dates (the day after the last payment, or the day
  the other holder accepts), or waits for some other trigger.
- Whether these decisions should also change the wording of `rules/RULES.md`.
