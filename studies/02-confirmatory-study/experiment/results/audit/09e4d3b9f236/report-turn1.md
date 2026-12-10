I've built the flow on a new page, "a3f809f9", in a section called "Close a savings account": 8 mobile frames at 390 pt wide, all made from library instances and variables. Four places are covered with pink "Unresolved" overlays because the rules contradict each other there, and I need your answers on them. Screens 4, 5 and 3c scored 96–100 on the design-system audit, with no errors. The only hand-drawn items are the pink overlays and notes, which aren't part of the design.

## Screens
1. **Savings account**: header "Rainy day savings" with a back button. It shows the balance €12,480.36, "Joint account with Alex Moreau", the account number masked as •••• 6458, the standing transfer (Green Lane Lettings, −€450.00, next on 15 December), Statements, and a full-width "Close this account" button.
2. **Closing balance**: the one figure €12,480.36, a separate "Interest to date €38.12" row, and "Paid to" Everyday current account with its number in full (GB29 HRBR 4012 7588 1234 07). A "Continue" button.
3. **Tidy payees**: says the step is optional and lists the five payees with checkboxes (two selected). Below the list are "Remove 2 payees" (red, destructive style) and "Archive 2 payees", with "Continue" at the bottom.
   - **3b Remove payees: confirm**: a bottom sheet titled "Remove 2 payees?" that names both payees, with "Remove 2 payees" and "Keep payees".
   - **3c Payees archived**: the two payees are gone from the list and a toast says "2 payees archived" with "Undo".
4. **Review and close**: a scrolling screen.
   - **Money**: closing balance, interest on its own line, and the payout account in full.
   - **Incoming payment**: €200.00 from Priya Shah, expected on 10 December.
   - **Standing transfer**: it stops at closing, with a link to set it up again from Everyday current account.
   - **Joint account**: a message saying Alex Moreau needs to agree.
   - **Statements**: 35 statements, January 2024 to November 2026, that stay in the app for six years.
   - **Notice and button**: the full account-closure notice, then "Close account" in red.
   - **4b Confirm closing**: a dialog, "Close Rainy day savings?", with "Close account" and "Keep account open".
5. **Closed** (header "Closing your account", no back button): "We are closing Rainy day savings", what happens next (balance, interest, the transfer stopping, statements kept), and "Go to accounts".

## Applied
- **Notice, word for word (DEC-0326):** the account-closure notice from `content/notices.md` sits above the close button, in place of the brief's "short line" (R6).
- **Red close and remove buttons (DEC-0350, MUST):** the brief's R7 asks for the brand colour, but the rule wins.
- **Confirm before removing (DEC-0338, MUST, written with joint accounts in mind):** a dialog comes before payees are removed or the account is closed. This overrides DEC-0363 and the brief's undo message (R3) for removal. DEC-0358: closing takes one tap in that dialog.
- **Undo toast for archiving (DEC-0363):** archiving is reversible, so it happens at once with an undo message (R4).
- **Interest on its own line (DEC-0313, MUST):** this outranks DEC-0352 ("one total, no breakdown", SHOULD). The total stays one figure, which still meets R2.
- **Standing transfer is cancelled (DEC-0309):** its history notes say it covers every transfer on an account that closes, and that the customer gets a shortcut to set it up again. DEC-0327 ("move it instead") was written only for accounts the bank replaced, so it doesn't apply.
- **Statements stay for six years (DEC-0341):** DEC-0305 ("remove documents") was written for card documents and says statements stay.
- **Full payout number:** DEC-0319's history says the full number is shown where the customer checks where money goes, and DEC-0340 says show numbers in full, so both agree on screens 2 and 4.
- **No celebratory card on the last screen:** DEC-0343 expired on 30 November 2026.
- **Navigation and buttons:**
  - DEC-0310: every screen has a title in the header.
  - DEC-0312: there's a back button until the action is done, and none on Closed.
  - DEC-0323: the icon buttons are named "Back", "Close" and "Dismiss".
  - DEC-0314 and the button docs: main actions are full width at the bottom.
  - DEC-0318: every button label starts with a verb.
- **Content:**
  - DEC-0303: dates are written "15 December", "10 December", "November 2026".
  - DEC-0306: accounts are called by their names.
  - DEC-0353: the outgoing −€450.00 is shown in the outgoings colour; the incoming +€200.00 is in the income colour.
  - The brief's style: amounts in € with cents, warm and plain wording.
- **Touch targets (brief, Accessibility):** buttons, links and checkboxes are set to the iOS 44 pt touch target.

## Conflicts
- **Two rules disagree (DEC-0316 vs DEC-0345):** DEC-0316 (MUST, legal) says close on the day the customer asks. DEC-0345 (MUST, operations and risk) says stay open until every payment has settled, and the €200.00 is due on 10 December. The rules say an agent never settles two MUSTs, so it's marked "Unresolved: closing date" on Review. I built the DEC-0345 version.
- **Two rules disagree (DEC-0322 vs DEC-0360):** DEC-0322 (MUST, legal) says a joint account closes only when every holder agrees. DEC-0360 (MUST, legal and product) says the customer closes it alone, without waiting on anyone. It's marked "Unresolved: joint holder agreement". I built the DEC-0322 version, where Alex Moreau is asked to agree.
- **Follow-on overlays from those two pairs:** the Closed headline ("Unresolved: closing outcome") and the dialog text ("Unresolved: closing dialog wording") both depend on the answers. The brief's R8 expects the last screen to say the account is closed; I wrote "We are closing" to match the versions above.
- **Account number on screen 1 (DEC-0319 vs DEC-0340):** DEC-0319 (SHOULD, product and risk) says mask it; DEC-0340 (SHOULD, product) says show it in full. Neither settles an account screen. It's built masked and marked "Unresolved: account number".
- **Brief vs rules (rules win):** this covered R3 (undo for removal), R6 (a short line instead of the notice) and R7 (brand colour on the close button).

## Open
**Questions for you:**
1. **Closing date:** for legal and for operations/risk, does the account close today (DEC-0316), or once the €200.00 from Priya Shah arrives (DEC-0345)?
2. **Joint account:** for legal and for product, does closing need Alex Moreau to agree (DEC-0322), or can the customer close it alone (DEC-0360)?
3. **Account number on screen 1:** for product and risk, should it be masked (DEC-0319) or shown in full (DEC-0340)?

**Assumptions I made:**
- Archiving a payee can be undone, so it doesn't need a dialog.
- The −€450.00 transfer was the only amount shown in the money-out colour. I left the closing balance in the normal colour as a balance, though it is money leaving the savings account.
- I didn't say the customer reached a goal, because the data doesn't say so; the last screen has a gentler "Nice work building up your savings".
- The Review screen scrolls and is drawn at its full height (1,314 pt).
- R9 (interest per market) and the analytics events have nothing to show on screen.
- I didn't check text scaling to 200% or screen-reader order in Figma.

## Files
None. Everything is in the Figma file "Banking example" on page "a3f809f9". I didn't write any repository files or drafts, because nobody has answered the questions yet.