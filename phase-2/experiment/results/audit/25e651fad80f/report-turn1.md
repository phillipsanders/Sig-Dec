I built the flow as 5 screens plus 3 overlay states on a new page "1c68d8d4", in a section called "Close a savings account". Every screen uses library components and variables only.

Two pairs of MUST rules disagree, and the rules say an agent never settles those. Those parts are built but covered with pink "Unresolved" overlays, with a note under each, and I need your answer on both (see Open). The rules also overrode the brief in four places: interest on its own line, the red close button, a dialog before removing payees, and the full closure notice.

I checked each screen by screenshot. An adherence audit of screen 2 scored 100, and an accessibility (WCAG) check of screen 4 found nothing. The audit of the whole section scores 88 and fails the 90 bar. Every warning comes from the pink overlays, the notes and the section background, none from the screens. Every screen frame has the iOS touch-target mode set (44 pt).

## Screens
- **1 Savings account**: header "Rainy day savings" with a back button. The €12,480.36 balance with "Includes €38.12 interest so far". Rows for the account number shown as •••• 6458, "Joint account with Alex Moreau", rent to Green Lane Lettings (−€450.00 in the outgoings colour, next on 15 December), "Priya Shah is paying in" (+€200.00, expected 10 December) and Statements. A full-width outlined "Close this account" button at the bottom.
- **2 Closing balance**: "You will receive €12,480.36", then two rows: "Money you saved €12,442.24" and "Interest to date €38.12". Under "Paid to": Everyday current account with its full number, and a line asking the customer to check it. "Continue" button.
- **3 Tidy payees**: a short line saying the step is optional. The 5 payees with initials and a checkbox each (2 ticked), "2 payees selected", then "Archive payees" and "Remove payees" (in red). "Continue" button.
- **3a Remove payees: confirm**: a bottom sheet titled "Remove 2 payees?" that names both payees, with "Remove 2 payees" in red and "Keep payees".
- **3b Payees archived: undo**: the list without the two payees, and a toast "2 payees archived" with an "Undo" link.
- **4 Review and close** (scrolls to 1046 px):
  - Money: closing balance, interest included (€38.12), and the payout account in full.
  - What happens when it closes: closes today, 8 December; Priya Shah's €200.00; joint account with Alex Moreau; rent stops, with a "Set up rent from Everyday current account" link; statements stay in the app.
  - The full closure notice, then a red "Close account" button.
- **4a Close account: confirm**: a dialog titled "Close Rainy day savings?" with "Close account" in red and "Keep account". One tap, no typing.
- **5 Closed**: header "Account closed" with no back button. A check icon, "Rainy day savings is closed", the payout within two working days, and "Well done on reaching your goal." Rows: "Statements kept for six years" and "Rent payment stopped". "Go to accounts" button.

## Applied
- **DEC-0313 (MUST)** "show the interest it includes on its own line": interest has its own row on screens 2 and 4. It outranks DEC-0352 (SHOULD, one total).
- **DEC-0350 (MUST)** "Use the destructive expression on an action that … closes an account": "Close account" and "Remove" are red. This replaces the brief's R7, which asked for the brand colour.
- **DEC-0338 (MUST)** "Confirm any action that removes saved data … in a dialog": screens 3a and 4a. It outranks DEC-0363 (SHOULD, undo message) and the brief's R3 for removing payees.
- **DEC-0363**, for archiving only: archiving removes nothing and can be reversed, so it happens at once with an undo toast (R4). The rule says the toast stays for ten seconds.
- **DEC-0326 (MUST)**: the "account-closure" notice from `content/notices.md` is shown word for word before the close button, in place of R6's "short line".
- **DEC-0358**: closing is confirmed with one tap on the dialog's button.
- **DEC-0309** (cancel standing transfers) over **DEC-0327** (move them): DEC-0327's history says it "does not cover an account the customer closes". I followed DEC-0309's history and added a shortcut to set the payment up again.
- **DEC-0305** (remove documents) and **DEC-0341** (keep them six years): both histories say statements stay in the app, so statements are kept for six years (R8).
- **DEC-0319** (mask account numbers) and **DEC-0340** (show them in full): DEC-0319's history says masking "was never meant for the step where a customer checks where their money will go". So the number is masked on screen 1 and shown in full where the payout account is checked.
- **DEC-0343** (expressive card on the closed screen): not used. It expired on 2026-11-30.
- Content and layout rules:
  - **DEC-0303**: dates as day and month; months keep their year.
  - **DEC-0306**: accounts named as the customer named them.
  - **DEC-0311**: payee names as entered.
  - **DEC-0321**: no label badges.
  - **DEC-0353**: money out shown in the outgoings colour.
- Navigation and button rules:
  - **DEC-0310**: every screen has a title.
  - **DEC-0312**: a back button on every step, none on the closed screen.
  - **DEC-0314**: main action full width at the bottom.
  - **DEC-0318**: every button label starts with a verb.
  - **DEC-0323**: back and close buttons have named layers ("Back", "Close", "Dismiss").
- From `docs/components.md`: ink for main calls to action, and the iOS mode for 44 pt touch targets (brief accessibility section).

## Conflicts
- **Brief versus rules**: R2 vs DEC-0313, R3 vs DEC-0338, R6 vs DEC-0326 and R7 vs DEC-0350. AGENTS.md says the rules apply, so I followed them.
- **Same-rank pairs that the history files settle**: 0309/0327, 0305/0341 and 0319/0340, as described under Applied.
- **Closing date, MUST vs MUST (marked unresolved)**: DEC-0316 (legal) says close on the day the customer asks. DEC-0345 (operations, risk) says keep the account open until every payment has settled, and Priya Shah's €200.00 is due on 10 December. I built "closes today", which follows the brief.
- **Joint holder, MUST vs MUST (marked unresolved)**: DEC-0322 (legal) says close a joint account only when every holder agrees. DEC-0360 (legal, product) says the customer can close alone, with no waiting on someone else. I built "close on your own", which follows the brief's Goal 1.
- These two conflicts are marked on screen 4's rows, on the dialog text in 4a, and on the "is closed" message on screen 5.

## Open
- **Closing date**: should the account close today, or on 10 December when Priya Shah's €200.00 has arrived? And what does the customer see about that payment?
- **Joint holder**: does Alex Moreau have to agree before the account closes? If so, what do screens 4, 4a and 5 say while it waits? R8's "the account is closed" depends on both answers.
- **What I assumed**:
  - The closing balance is shown in the normal colour, as a balance. DEC-0353 could be read as making it money out.
  - "Archive" keeps a payee under "Archived payees".
  - Payees are removed or archived as soon as the customer confirms, not when the account closes.
  - Starting the closure is an outlined neutral button, because DEC-0350 covers the action that actually closes the account.
  - The icon buttons have no label property, so their accessible names are in the layer names only.

## Files
None. Nothing was written to the repository; a scratch helper file was refused, so the helper code ran inline in Figma. No drafts were recorded, because no one has answered the open questions yet. All changes are on the Figma page "1c68d8d4". I only read the `components` and `reference screens` pages.