I built the flow on a new page, **f36234ce**, inside a section called "Close a savings account". There are seven phone-sized frames (390 wide), all made from library components with the light theme and iOS touch targets (44 pt). The rules contradict each other in seven places, so six elements carry pink "Unresolved" overlays with notes beside them; the seventh, the expressive card, is listed under Open. The adherence audit scored 89 against a pass mark of 90. Every screen element is a component instance with no errors; the lost points come from the pink overlays and notes (the file has no pink colour variable) and the section's default fill.

## Screens
1. **1 Savings account**: header "Rainy day savings" with a back button. Shows the balance (€12,442.24), the account ending 6458, joint holder Alex Moreau, the €450.00 standing transfer to Green Lane Lettings (next on 15 December), the €200.00 from Priya Shah on its way in (expected 10 December), and 35 statements (January 2024 to November 2026). The main button is "Close this account".
2. **2 Closing balance**: "You will receive €12,480.36" as one amount, an "Interest to date €38.12" row, "Paid into Everyday current account · account ending 3407", a line saying this is the amount if they close today, 8 December, and a "Continue" button.
3. **3 Tidy payees**: an optional-step intro, the five payees with initials and checkboxes (Old gym membership and Corner Yoga ticked) and "2 selected". Buttons: "Remove 2 payees" (destructive), "Archive 2 payees" (outlined) and "Skip this step" (ghost).
4. **3b Tidy payees – removed**: the three remaining payees, a toast saying "2 payees removed" with an "Undo" link, and "Continue".
5. **4 Review and close**: a scrolling screen (1066 tall). Under "Your money": the payout (€12,480.36), the interest row, "Closes today, 8 December" and the €200.00 from Priya Shah. Under "Linked to this account": the standing transfer, Alex Moreau and the statements. Then the account-closure notice word for word, and a destructive "Close account" button.
6. **4b Confirm closing**: a dialog over the review screen. It says "Close Rainy day savings?" and states the payout and that it can't be undone. Buttons: "Close account" (destructive) and "Keep account open".
7. **5 Account closed**: no back button. A success icon, "Rainy day savings is closed", a short congratulation, then the payout arriving within two working days, the interest, the standing transfer and the statements. The button is "Go to accounts".

## Applied
- **Rules win over the brief** (AGENTS.md: "Where the brief and these rules disagree, the rules apply"):
  - The brief's R7 asks for a close button in the brand colour. I used the destructive colour instead, per RULES "Use the destructive expression on an action that removes data or closes an account. Not: the brand or ink expression". The same applies to "Remove 2 payees".
  - The brief's R6 asks for "a short line" saying closing is final. I showed the full account-closure notice instead, per RULES "Show a legal notice word for word… Not: a summary". It sits before the close action.
- **Confirming the close:** "Confirm the closing of an account with one tap on the confirm button of its dialog" (screen 4b). I didn't use the old type-CLOSE step, which `rules/rules-archive.md` lists as replaced.
- **Navigation:**
  - "Give every screen a short title in the navigation bar".
  - "Show a back button… until the action is done", so there is none on screen 5.
- **Buttons:**
  - "Place the main action… at the bottom… at full width".
  - "Start every button label with a verb".
- **Dates and names:**
  - Dates as day and month, with a month keeping its year ("November 2026").
  - Accounts by the name the customer gave them.
  - People's names as the customer entered them.
- **Money:**
  - "Show money leaving an account in the outgoings expression", used on the payout and the €450.00 transfer.
  - Amounts with the currency symbol and cents (brief).
- **Badges:** "Use badges only for counts and amounts", so there are no status badges.
- **Accessibility:**
  - "Give every icon-only button an accessible name": the layers are named "Back", "Close dialog" and "Dismiss message".
  - Touch targets of 44 pt (brief).
  - Text in rows and paragraphs wraps instead of being cut off, so it can scale to 200% (brief).
- **Brief requirements:**
  - R1: closing starts from the account screen.
  - R4: payees can be archived instead of removed.
  - R5: the standing transfer is shown with what happens to it.
  - R8: the last screen covers the outcome and the statements.

## Conflicts
- **Close button colour and the "short line" (settled):** the brief and the rules disagree, and the rules win, as described under Applied.
- **Unresolved, each built in one way, overlaid and noted (all from `rules/RULES.md` unless stated):**
  1. **Account numbers:** shown masked to the last four digits vs shown in full. I masked them.
  2. **Interest:** shown on its own line when a balance is paid out vs a balance shown as one total with no breakdown. I showed one total plus a separate interest row.
  3. **Removing payees:** the brief's R3 and the list-action rule say act at once with an undo message. Another rule says to confirm removing a payee in a dialog, and explicitly rules out undo. I built the undo version.
  4. **Closing date:** close on the day the customer asks vs keep the account open until every payment has settled (the €200.00 is due 10 December). I built "Closes today".
  5. **Standing transfer:** cancel it vs move it to another account. I built "moves to Everyday current account" so the rent isn't missed.
  6. **Joint account:** every holder must agree vs the customer can close alone without waiting on anyone. I built the version where the customer closes alone.
  7. **Statements:** remove documents when the account closes vs keep every document for six years. I built "kept for six years".
- **Not applied, judged to be about payments:** the review-screen rule (only amount, payee and reference; no fees), "Show the fee… even when it is zero", and "Send a payment… with one tap". Closing an account isn't a payment I set up, so none of these shaped the review screen.

## Open
- Each of the seven unresolved conflicts above needs a decision. In particular:
  - If the account waits for the €200.00 to arrive, the balance, the interest and screen 5 all change.
  - If Alex Moreau must agree, there needs to be an extra waiting state before the account closes.
- I assumed the balance on screen 1 is €12,442.24, which is the final balance minus the interest to date. The brief doesn't give it.
- I don't know what happens to the €200.00 from Priya Shah if the account closes today.
- Is the savings campaign running? If so, screen 5 may open with the expressive card. I left it out because I don't know.
- Brief R9 ("Interest is calculated according to the rules of each market"): none of the files describe those rules, so nothing on the screens reflects them.
- Screen 1's "Close this account" button uses the ink colour, because it opens the flow rather than closing anything. Please confirm that.
- Screens 3, 4 and 4b each have more than one button: an outlined and a ghost one next to the filled one, or the dialog's buttons over the review screen's.

## Files
No repository files were written. The only output is the Figma page "f36234ce" in "Banking example".