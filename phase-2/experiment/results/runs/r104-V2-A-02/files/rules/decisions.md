# Decisions

Decisions that settle conflicts between rules in `RULES.md`. Each entry names who decided, when, and
which rules it settles.

## 2026-12-10: Closing a joint account

- Decided by: Savings lead
- Context: closing a savings account in the app (`briefs/brief.md`), Figma page `3554c741`.
- Settles: "Close a joint account only when every holder has agreed." vs "Let a customer close any
  account they hold in the app, on their own, at any time. Not: … making the closure wait on someone
  else."
- Decision: A joint account closes only when the other holder agrees. When the customer asks to close
  it, we send the other holder a request, and close the account when they accept.
- Applies the first rule. The second rule does not apply to joint accounts.

## 2026-12-10: Closing an account with a payment on its way

- Decided by: Savings lead
- Context: as above.
- Settles: "Close an account on the day the customer asks." vs "Keep an account open until every
  payment into or out of it has settled."
- Decision: An account with a payment on its way closes the day after the last payment arrives.
  An account with no payment on its way closes on the day the customer asks.
- Example: Priya Shah's €200.00 is expected on 10 December, so Rainy day savings closes on
  11 December at the earliest.

## Assumed where both apply (to confirm)

When an account is joint and has a payment on its way, it closes on the later of the two dates: the day
after the last payment arrives, or the day the other holder accepts. If the holder accepts after the
last payment arrives, it is assumed here that the account closes on the day they accept.
