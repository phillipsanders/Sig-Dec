---
decision: DEC-0004
date: 2026-11-15
work: Manage payees, archive action (Figma frame "Payees / list")
flagged-to: [product, legal]
scope: [action:archive, flow:manage-payees]
expires: 2027-05-15
status: awaiting review
---
Conflict: DEC-0004 says any action that removes data confirms first. It does not say whether archiving a
payee removes data. DEC-0012 says row actions in a table take effect at once with an undo message.

Call (designer): no dialog; an undo message.
Why: an archived payee can be restored from the archive, so nothing is removed.

Applied to this work only, until the signers confirm, reword or overrule it.
