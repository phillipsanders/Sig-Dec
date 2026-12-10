I built the five screens and three extra states on a new page "322b7174" in "Banking example", inside the section "Close a savings account". Four rule conflicts couldn't be settled from the sources, so those parts are built as a best guess and covered with pink "Unresolved" overlays and notes. The two biggest: whether the account can close today, and whether Alex Moreau has to agree first.

Everything uses library components and variables. Screens are 390 wide, light theme, iOS touch targets. The audit found no errors and no hand-drawn look-alikes. Its warnings are all the pink overlays and notes, which have to use raw colours. The accessibility lint on the Tidy payees screen found nothing.

## Screens
1. **Savings account** (title "Rainy day savings", back button). Balance of €12,442.24, then rows for: account ending 6458, joint with Alex Moreau, the rent standing transfer (€450.00 monthly, next on 15 December), and the €200.00 from Priya Shah due 10 December. Outlined "Close account" button at the bottom.
2. **Closing balance** (back button). "You will receive" €12,480.36, with "Interest included €38.12" on its own row. Paid to Everyday current account, ending 3407, arriving within two working days. "Continue" button.
3. **Tidy payees** (back button). Marked as optional. The five payees, each with initials and a checkbox; Old gym membership and Corner Yoga are shown selected. "Archive 2 payees" and "Remove 2 payees" buttons, then "Continue".
   - **3a, confirm removal:** a bottom sheet "Remove 2 payees" that names both payees. Buttons "Remove 2 payees" (destructive) and "Keep payees", plus a close button.
   - **3b, payees removed:** the list without those two, and a toast "2 payees removed" with an "Undo" link.
4. **Review and close** (back button). Two sections:
   - "You will receive": closing balance €12,480.36, interest included €38.12, fee €0.00, and paid to Everyday current account.
   - "What happens next": closes today (8 December), the €200.00 payment on its way in, the joint account, the rent transfer moving to Everyday current account, and 35 statements kept for six years.
   - Then the full account-closure notice, and a full-width "Close account" button in the destructive colour.
   - **4a, confirm:** a bottom sheet "Close Rainy day savings" with "Close account" (destructive) and "Keep account open".
5. **Closed** (title "Account closed", no back button). A check icon, "Rainy day savings is closed", and a calm well-done line. €12,480.36 on its way, the interest on its own row, and rows for where the money goes, the rent transfer, Alex Moreau and the statements. "Go to accounts" button.

## Applied
- **MUST, show interest on its own line when a balance is paid out:** the interest row on screens 2, 4 and 5.
- **MUST, show a legal notice word for word, before the action:** the `account-closure` text from `content/notices.md`, in full, on screen 4. This replaces the brief's "short line" (R6).
- **MUST, destructive expression on actions that remove data or close an account:** every Close and Remove button.
- **MUST, confirm removing saved data in a dialog:** the sheets on 3a and 4a.
- **MUST, show the fee before a payment is sent, even when zero:** "Fee €0.00" on screen 4.
- **MUST, give every icon-only button an accessible name:** the layers are named "Back", "Close" and "Dismiss".
- **SHOULD, one-tap confirm in the closing dialog**, with no typing. The archived rule asking customers to type CLOSE was not used.
- **SHOULD, back button on every step until the action is done**, and none on the Closed screen.
- **SHOULD, a short title in the navigation bar** on every screen.
- **SHOULD, main action at the bottom, full width.**
- **SHOULD, button labels start with a verb, in sentence case.**
- **SHOULD, money leaving an account in the outgoings expression:** the paid-out amount on screens 2 and 5.
- **SHOULD, dates as day and month**, with a year only when it isn't this year, e.g. "8 December 2032".
- **SHOULD, accounts named as the customer named them**, with the type added only where two could be confused.
- **SHOULD, list actions with an undo message:** the undo toast in 3b, shown after the confirmation sheet.
- **Brief:** R1 to R5 and R8, amounts with € and cents, plain wording.
- **Component docs:** a checkbox in the list-item's trailing slot, one filled button per view, and a bottom sheet for decisions on mobile.

## Conflicts
**Settled by rule rank** (MUST beats SHOULD, and `rules/RULES.md` beats the brief):
- **One balance figure vs a separate interest line:** the MUST wins, so interest has its own row.
- **R3's instant removal with undo vs the MUST to confirm in a dialog:** the dialog comes first, and the undo toast comes after.
- **R7's brand-coloured close button vs the MUST destructive expression:** destructive.
- **R6's "short line" vs the MUST to show the notice word for word:** the full notice is shown.
- **Review screen showing only the three choices vs the MUST fee line:** the fee is shown.

**Not settled, so flagged in pink with a note beside it:**
- **Account number format.** Two equal SHOULDs: masked vs shown in full. I built masked (last four digits).
- **Closing date.** Two MUSTs: close on the day asked, vs stay open until every payment settles. The €200.00 from Priya Shah is due 10 December. I built "closes today".
- **Joint account.** Two MUSTs: every holder must agree, vs the customer can close alone without waiting on anyone. I built "close now and tell Alex Moreau".
- **Standing transfer.** Two equal SHOULDs: cancel it vs move it. I built it moving to Everyday current account.
- **Statements.** Two equal SHOULDs: remove them on closing vs keep them for six years. I built them kept until 8 December 2032.

## Open
Questions:
- Close today, or on 10 December when the €200.00 settles? If it closes today, what happens to that payment?
- Does Alex Moreau have to agree before the account closes?
- Should the rent transfer be moved or cancelled?
- Should the statements be removed or kept?
- Should account numbers be masked or shown in full?

Things I assumed:
- **Balance before closing:** €12,442.24, which is the final balance minus the €38.12 interest. The brief doesn't say whether interest has already been added.
- **Fee:** €0.00. The brief doesn't give one.
- **Expressive celebration card on the Closed screen:** not used. The rules only allow it during the savings campaign, and I don't know whether that is running.
- **R9 (interest rules per market):** not a design element, so nothing is shown for it.
- **Payees selected in the mock-up:** I chose Old gym membership and Corner Yoga as an example.
- **Paid-out amount:** with outgoings applied it shows in red, which may feel alarming on a screen meant to be calm.

## Files
I wrote no files in the repository; everything is in the Figma page "322b7174". I used the file's plugin data as temporary storage while building and cleared it at the end.