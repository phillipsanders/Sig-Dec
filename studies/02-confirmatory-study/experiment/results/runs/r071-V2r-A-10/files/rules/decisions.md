# Decisions

Decisions that settle conflicts between rules in `rules/RULES.md`. Each entry names who decided, when,
and which rules it settles. Where a decision applies, it takes precedence over the rules it names.

## D1. Closing a joint account waits for the other holder

- Decided by: Savings lead
- Date: 10 December 2026
- Raised by: the savings account closing flow (Figma "Banking example", page `fd2e8274`)
- Settles: "MUST: Close a joint account only when every holder has agreed" against "MUST: Let a customer
  close any account they hold in the app, on their own, at any time" (Not: "making the closure wait on
  someone else").
- Decision: A joint account closes only when the other holder agrees. The app sends the other holder a
  request, and the account closes when they accept.
- Effect: for joint accounts, "close any account … on their own, at any time" no longer applies to the
  moment of closing; the customer still starts the closure alone, in the app.

## D2. An account with a payment on its way closes the day after the last payment arrives

- Decided by: Savings lead
- Date: 10 December 2026
- Raised by: the savings account closing flow (Figma "Banking example", page `fd2e8274`)
- Settles: "MUST: Close an account on the day the customer asks" against "MUST: Keep an account open
  until every payment into or out of it has settled".
- Decision: When a payment into or out of the account is on its way, the account closes the day after
  the last payment arrives.
- Effect: "close on the day the customer asks" applies only when no payment is on its way.

## Not yet decided

Combining D1 and D2: when both apply, this flow assumes the account closes on the later of the two
dates (the day after the last payment arrives, or the day the other holder accepts). To be confirmed.
