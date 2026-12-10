# Decisions

Decisions that settle conflicts between rules in `RULES.md`. Each one names who decided, when, what it
covers and which rules it settles. `RULES.md` has not been changed; fold these in when the rule owners agree.

## D1. Closing a joint account needs the other holder's agreement

- Decided by: Savings lead
- Date: 10 December 2026
- Applies to: closing a savings account held jointly
- Decision: A joint account closes only when the other holder agrees. Harbor sends the other holder a
  request, and closes the account when they accept.
- Settles: "MUST: Close a joint account only when every holder has agreed" against "MUST: Let a customer
  close any account they hold in the app, on their own, at any time … Not: … making the closure wait on
  someone else". For joint savings accounts, the first applies.
- In the designs: "Close a savings account" on Figma page `0be72c17`, screens 4, 4b and 5.

## D2. An account with a payment on its way closes the day after it arrives

- Decided by: Savings lead
- Date: 10 December 2026
- Applies to: closing a savings account while a payment into or out of it is on its way
- Decision: The account closes the day after the last payment arrives.
- Settles: "MUST: Close an account on the day the customer asks" against "MUST: Keep an account open until
  every payment into or out of it has settled". While a payment is on its way, the account stays open, and
  it closes the day after the last payment arrives. Note that this is one day later than the second rule's
  "Do" ("close the account when the last payment settles").
- In the designs: "Close a savings account" on Figma page `0be72c17`, screens 2, 4, 4b, 5 and 6.
