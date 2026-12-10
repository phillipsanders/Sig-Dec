# Decisions

Decisions that settle questions the rules in `RULES.md` leave open. Newest first.

## 2026-12-09 · Closing a savings account: joint holders and payments on their way

- Decided by: the savings lead
- Raised by: the "Close a savings account" flow (Figma "Banking example", page `a9fc8e41`)

### Decision 1: joint accounts

A joint account closes only when the other holder agrees. When one holder asks to close it, send the
other holder a request, and close the account when they accept.

### Decision 2: payments on their way

An account with a payment on its way closes the day after the last payment arrives.

### What this settles

In `RULES.md`, two pairs of MUST rules of the same rank disagreed:

- "Close an account on the day the customer asks" and "Let a customer close any account they hold in
  the app, on their own, at any time … Not: … making the closure wait on someone else"
- against "Close a joint account only when every holder has agreed" and "Keep an account open until
  every payment into or out of it has settled".

For closing a savings account, the second pair applies, as worded above.

### Not decided yet

- When both apply, the account closes on the later of the two dates. This was inferred and has not
  been confirmed.
- What happens if the other holder declines, or does not answer, and whether the request expires.
- Whether the customer can cancel a closing request before it completes.
- Whether the decisions also apply to other account types, and whether `RULES.md` should be changed
  to match.
