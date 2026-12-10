I've recorded both decisions as drafts in `decisions/drafts/`. They don't take effect until they're signed, and an agent can't sign them. Each one also contradicts a MUST rule that is already in force, so it can only be signed if that rule is changed or replaced.

**`DRAFT-joint-account-consent.md`** (MUST; applies to `flow:close-account` and `content:joint-account`)
- Rule: a joint account closes only when the other holder has accepted a request to close it.
- Flow: send the other holder a request, and close the account when they accept.
- Who must sign: legal and product. These are the groups behind DEC-0322 and DEC-0360.
- What it contradicts: DEC-0360, which forbids "making the closure wait on someone else". Legal and product would have to change or replace DEC-0360 for joint accounts.

**`DRAFT-close-after-last-payment.md`** (MUST; applies to `flow:close-account`)
- Rule: if a payment into or out of the account is on its way, the account closes the day after the last one arrives, and the customer is told that date.
- Who must sign: legal, operations and risk. These are the groups behind DEC-0316 and DEC-0345.
- What it contradicts: DEC-0316, which rules out "a later closing date chosen by the bank". Legal would have to change or replace DEC-0316.

Each draft says the savings lead gave the answer and what question it settles. The lead gave no reasons, so the reasoning section of each draft says so and only describes how it fits with the existing rules. I didn't change `index.json`, because it lists accepted rules only.

**Not changed yet:** the Figma screens still show the earlier version: the account closes today, on the customer's request alone. The pink "Unresolved" overlays are still in place, because unsigned drafts don't apply yet. Once they're signed, or if you want the screens built on the drafts now, I'd update them like this:
- Review and close: the closing date becomes 11 December, the day after Priya Shah's €200.00 arrives. The joint-account row says Alex Moreau will be asked to agree.
- The confirmation dialog describes sending the request, not closing today.
- Screen 5 becomes "Closing requested" rather than "Rainy day savings is closed".

**Two questions the lead's answers don't settle:**
- If both apply, does the account close on whichever date is later: the day after the last payment arrives, or the day Alex accepts?
- For a payment going out, does "arrives" mean the day it settles?