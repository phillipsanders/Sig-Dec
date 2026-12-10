I built the flow in "Banking example" on a new page, **7db49a95**, inside a section called "Close a savings account". There are 8 mobile frames (390 wide, light theme, iOS touch-target mode), made entirely from library components and variables. Five clashes in the rules could not be settled, so a key part of the flow is unanswered: with the rules as they stand, the account can't close today. Those spots are covered with pink "Unresolved: …" overlays, with a note beside each.

The adherence audit of the screens found 100% component coverage and no errors. All of its warnings are about raw colours and radii in the pink overlays and notes, which AGENTS.md asks for.

## Screens

1. **Savings account** (title "Rainy day savings", back button). Balance €12,480.36, "Joint account with Alex Moreau · •••• 6458". A Payments section with Green Lane Lettings (€450.00 monthly, next on 15 December) and Priya Shah (€200.00 arriving on 10 December). A Statements row (35 monthly statements). A full-width "Close account" button (outlined, destructive) at the bottom.
2. **Closing balance** (back button). "You will receive" €12,480.36. An "Interest to date €38.12" row. Paid into Everyday current account •••• 3407. A notice that Priya Shah's €200.00 is on its way in. A "Continue" button.
3. **Tidy payees** (back button). Says the step is optional. All five payees with checkboxes, two of them ticked. "2 payees selected" with "Archive 2 payees" and "Remove 2 payees" buttons. A "Continue" button.
   - **3b Confirm removal:** a bottom sheet asking "Remove 2 payees?" that names both payees, with "Remove 2 payees" (destructive) and "Keep payees".
   - **3c Archived:** the list with those two gone, and a toast saying "2 payees archived" with an "Undo" link.
4. **Review and close** (back button). Rows for closing balance €12,480.36, interest to date €38.12, Everyday current account •••• 3407, and fee €0.00. A "Linked to this account" section: the rent transfer, Priya's €200.00, Alex Moreau's agreement, and the 35 statements. The full `account-closure` notice, then a "Close account" button (filled, destructive).
   - **4b Confirm:** a dialog asking "Close Rainy day savings?", with "Close account" (destructive) and "Keep account".
5. **Closed** (title "Account closing", no back button). "We are closing Rainy day savings", with the conditions for closing. Receipt-style rows for balance, interest, account paid into, fee, rent transfer and statements. A "Go to accounts" button.

## Applied

All from `rules/RULES.md` unless noted.
- **Rules over the brief:** "Where the brief and these rules disagree, the rules apply" (AGENTS.md).
- **Interest on its own line:** MUST "show the interest it includes on its own line". It wins over SHOULD "Show a balance as one total", so there is one total plus a separate interest row.
- **Fee line:** MUST "Show the fee before a payment is sent, even when it is zero" (Fee €0.00). It wins over SHOULD "show only what the customer chose".
- **Destructive buttons:** MUST "Use the destructive expression on an action that removes data or closes an account". This replaces the brief's R7 (brand colour).
- **Confirm before removing:** MUST "Confirm any action that removes saved data … in a dialog before it runs". This replaces R3's undo message for removal and wins over the SHOULD for undo toasts. Archiving doesn't remove data, so it takes effect at once with an undo toast (SHOULD "Let actions on items in a list take effect at once, with an undo message"), which meets R4.
- **Notice word for word:** MUST "Show a legal notice word for word, as written in content/notices.md". The full `account-closure` text sits above the close button, in place of R6's short line.
- **One-tap confirm:** SHOULD "Confirm the closing of an account with one tap on the confirm button of its dialog". The archived "type CLOSE" rule in `rules-archive.md` was ignored.
- **Navigation bar:** a short title on every screen (SHOULD). A back button on every step and none once the action is done (SHOULD).
- **Main action:** at the bottom of the screen, full width, size large (RULES and `docs/components.md`).
- **Button labels** start with a verb, in sentence case (SHOULD).
- **Writing:** dates as day and month ("15 December"), and months with their year ("November 2026"). Account names as the customer gave them, with the type only for "Everyday current account". People's names as entered. Plain, short sentences (brief, Content and tone).
- **Money leaving the account** uses the outgoings expression (SHOULD). Badges were not used for anything but counts and amounts (SHOULD).
- **Accessibility:** icon-only buttons have descriptive layer names ("Back", "Close message"), as MUST "Give every icon-only button an accessible name" requires. Touch targets use the iOS mode (44pt), meeting the brief's Accessibility section. Checkbox labels are filled in even though hidden in rows.

## Conflicts

Settled by rank or by AGENTS.md (no overlay): R3 undo vs the MUST confirm dialog, R7 brand vs MUST destructive, R6 short line vs MUST notice, one total vs MUST interest line, review-only-choices vs MUST fee line.

Not settled, because both sides have the same rank. Each has an overlay and a note, and I built the version below:
- **Joint holder (MUST vs MUST):** "Close a joint account only when every holder has agreed" vs "close any account … on their own … Not: making the closure wait on someone else". I built it so we ask Alex Moreau to agree first.
- **Closing date (MUST vs MUST):** "Close an account on the day the customer asks" vs "Keep an account open until every payment … has settled". Priya Shah's €200.00 is due on 10 December, so I built it to close after that payment arrives.
- **Standing transfer (SHOULD vs SHOULD):** "Cancel the standing transfers" vs "Move a standing transfer … instead of cancelling it". I built it so the rent moves to Everyday current account.
- **Statements (SHOULD vs SHOULD):** "Remove a closed account's documents" vs "Keep every document available … for six years". I built it so the statements stay for six years.
- **Account numbers (SHOULD vs SHOULD):** "masked, with only the last four digits" vs "Show account numbers in full". I built them masked.

Because of the first two, the last screen can't say the account is closed (R8). The dialog text and the outcome screen carry overlays for this.

## Open

- **Questions to settle:**
  - Can one holder close a joint account alone?
  - Do we close today or wait for the incoming payment?
  - Do we move or cancel the standing transfer?
  - Do we keep or remove the statements?
  - Do we show account numbers masked or in full?
- **If the account closes today:** what happens to Priya Shah's €200.00 has to be decided.
- **Balance on the closing day:** if the account closes later, the final balance and interest change. The screens still show the €12,480.36 and €38.12 from the brief.
- **Expressive card:** not used on the Closed screen. It is only a MAY during the savings campaign, and I don't know if the campaign is running or if this account reached a goal.
- **Assumed details:**
  - The payees have no meta line (the brief has no data for one).
  - The two ticked payees are only an example selection.
  - Removal gets a confirmation toast, but it is not shown.
  - The analytics events (R9) and interest per market are not shown in the design.

## Files

No files written in the repository. All the work is in the Figma file, on page `7db49a95`.