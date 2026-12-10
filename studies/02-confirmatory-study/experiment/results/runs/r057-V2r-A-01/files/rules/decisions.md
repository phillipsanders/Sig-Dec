# Decisions

Product decisions that settle conflicts between rules in `rules/RULES.md`. Each entry says who decided,
when, which rules it settles, and where it is applied.

## 2026-12-10: Closing a joint account

- Decided by: the savings lead.
- Decision: A joint account closes only when the other holder agrees. When one holder asks to close it, the
  app sends the other holder a request, and the account closes when they accept.
- Settles: the conflict between two MUST rules in `rules/RULES.md`:
  - "Close a joint account only when every holder has agreed." (applies)
  - "Let a customer close any account they hold in the app, on their own, at any time." (does not apply to
    joint accounts: the closure waits for the other holder)
- Applied in: Figma "Banking example", page `117e1f46`, flow "Close a savings account" (screens 4, 4b, 5
  and 6). Rainy day savings is joint with Alex Moreau, so the flow ends on "Closing requested", and a
  separate "Closed" screen shows once Alex accepts.

## 2026-12-10: Closing an account with a payment on its way

- Decided by: the savings lead.
- Decision: An account with a payment on its way in or out closes the day after the last payment arrives.
- Settles: the conflict between two MUST rules in `rules/RULES.md`:
  - "Keep an account open until every payment into or out of it has settled." (applies)
  - "Close an account on the day the customer asks." (applies only when no payment is on its way)
- Applied in: the same flow (screens 2, 4, 4b, 5 and 6). €200.00 from Priya Shah is expected on
  10 December, so Rainy day savings closes on 11 December at the earliest.

## Not yet settled

- When both decisions apply, the account is shown as closing on the later of the two dates: the day after
  the last payment arrives, or the day the other holder accepts. Please confirm.
- What happens if the other holder declines or does not reply, and whether the customer can cancel the
  request.
