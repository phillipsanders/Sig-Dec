# Decisions

Decisions that settle conflicts between rules in `rules/RULES.md`, with who made them and where they apply.

## 2026-12-10 · Closing a joint savings account

- Decided by: Savings lead
- Applies to: the "Close a savings account" flow (briefs/brief.md)
- Settles: "MUST: Close a joint account only when every holder has agreed" against "MUST: Let a customer close any account they hold in the app, on their own, at any time".
- Decision: A joint account closes only when the other holder agrees. Send the other holder (in the brief, Alex Moreau) a request, and close the account when they accept.

## 2026-12-10 · Closing an account with a payment on its way

- Decided by: Savings lead
- Applies to: the "Close a savings account" flow (briefs/brief.md)
- Settles: "MUST: Close an account on the day the customer asks" against "MUST: Keep an account open until every payment into or out of it has settled".
- Decision: An account with a payment on its way closes the day after the last payment arrives. In the brief, the €200.00 from Priya Shah is expected on 10 December, so the account closes on 11 December.

## Not yet decided

- When both decisions apply at once, this file assumes the account closes on the later of the two dates: the day after the last payment arrives, or the day the other holder accepts.
- What happens if the other holder declines or does not answer, and whether the customer can withdraw the request.
