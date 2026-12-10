I've built the close-savings-account flow on a new page, **d7781bdd**, in "Banking example": 5 screens plus 3 state frames. Two pairs of legal MUST rules disagree and only a person can settle them, so parts of screens 4 and 5 are marked unresolved and need your answer (questions under Open).

Everything is built from library instances on the light theme, with the iOS touch-target mode (44 pt) and Harbor variables. The only raw values are the pink "Unresolved" overlays and their notes, which aren't part of the UI. The adherence audit on the review screen gave no errors and a score of 89 against a pass mark of 90. The only warnings were the overlays' raw colour and corner radius.

## Screens
1. **Savings account.** Header "Rainy day savings" with Back; balance €12,442.24; "Joint account with Alex Moreau"; account number •••• 6458 (marked unresolved); the Green Lane Lettings standing transfer (−€450.00, monthly, next on 15 December); a Statements row; an outlined "Close this account" button at the bottom.
2. **Closing balance.** "You will receive" €12,480.36; an "Interest to date €38.12" row; "Paid to" the Everyday current account with its full number GB29 HRBR 4012 7588 1234 07; "Continue".
3. **Tidy payees.** A short line saying the step is optional; the 5 payees with checkboxes (Old gym membership and Corner Yoga ticked); "2 selected"; "Archive 2 payees" and "Remove 2 payees" (red) side by side; "Continue".
   - **3b.** A bottom sheet "Remove 2 payees?" that names both payees, with a red "Remove 2 payees" button and "Keep payees".
   - **3c.** After archiving: a toast "2 payees archived" with an Undo action.
4. **Review and close.** The amount you'll receive with interest on its own row; the payout account; "What happens": closes today, 8 December; €200.00 from Priya Shah expected on 10 December; Alex Moreau as joint holder; the Green Lane Lettings transfer ends, with a line about the 15 December rent and a link "Set up from Everyday current account"; statements stay for six years; the full closure notice; a red "Close account" button.
   - **4b.** A dialog "Close Rainy day savings?" with a red "Close account" button and "Go back".
5. **Closed.** No back button. "Rainy day savings is closed" and a calm "Well done on reaching your goal."; €12,480.36 paid out within two working days; interest €38.12 on its own row; statements stay for six years; Green Lane Lettings ended; "Go to Everyday current account".

## Applied
- **DEC-0313 (MUST):** "show the interest it includes on its own line". There's an interest row on screens 2, 4 and 5. This beats DEC-0352 (SHOULD, "one total, with no breakdown") and the brief's "one clear figure" (R2).
- **DEC-0326 (MUST):** the `account-closure` notice from `content/notices.md`, word for word and visible, before the Close button. This replaces the brief's "short line" (R6).
- **DEC-0350 (MUST):** "Use the destructive expression on an action that removes data or closes an account". Close account and Remove payees are red, not the brand colour the brief asks for in R7. Starting the flow on screen 1 closes nothing, so that button is neutral.
- **DEC-0338 (MUST):** "Confirm any action that removes saved data … in a dialog". Removing payees gets the sheet in 3b instead of the brief's undo message (R3). This beats DEC-0363 (SHOULD).
- **DEC-0363:** archiving removes no data, so it takes effect at once with an undo toast (3c).
- **DEC-0358:** closing is confirmed with one tap in the dialog, with no typed word.
- **DEC-0309:** the standing transfer is cancelled. The customer is told which transfer ends and when, and gets a shortcut to set it up again. DEC-0327 doesn't apply: its history says "It does not cover an account the customer closes".
- **DEC-0341:** statements stay in the app for six years. DEC-0305 doesn't apply: its history says it was "written for card documents … the statements of a closed account stay in the app".
- **DEC-0319 (history):** "On that step the full number is shown". The payout account number is in full on screens 2 and 4.
- **DEC-0343 (MAY)** ended on 30 November 2026, so the Closed screen has no expressive card.
- **DEC-0311:** payee names are shown as the customer entered them. DEC-0342 is about adding a payee, which this flow doesn't do.
- **DEC-0353:** −€450.00 is shown in the outgoings colour.
- **DEC-0303:** dates as "15 December" and "January 2024 to November 2026".
- **DEC-0306:** accounts are called by their names.
- **DEC-0310:** every screen has a short title.
- **DEC-0312:** Back on every step, none on Closed.
- **DEC-0314:** the main action is full width at the bottom.
- **DEC-0318:** button labels start with a verb.
- **DEC-0321:** no label badges.
- **DEC-0323:** icon-only buttons have named layers: "Back", "Close", "Close dialog", "Dismiss message".
- **Component docs:** one filled button per view; checkboxes in the list-item trailing slot; toast for brief feedback; header navigation-bar.
- **Brief:** content rules, the R1–R8 data, 44 pt targets.

## Conflicts
- **Brief vs rules (R2, R3, R6, R7):** the rules apply, as listed under Applied.
- **DEC-0305 vs DEC-0341 and DEC-0309 vs DEC-0327:** settled by the decisions' own histories.
- **DEC-0316 (MUST, legal) vs DEC-0345 (MUST, operations + risk):** close today, or stay open until Priya Shah's €200.00 arrives on 10 December? I built "Closes today, 8 December" and marked it unresolved on 4 and 4b.
- **DEC-0322 (MUST, legal) vs DEC-0360 (MUST, legal + product):** does Alex Moreau have to agree, or can the customer close it alone? I built closing alone, with Alex Moreau told, and marked it unresolved on 4.
- **DEC-0319 (SHOULD, product + risk) vs DEC-0340 (SHOULD, product; justification pending):** masked or full account number on the account screen? I built it masked and marked it unresolved on 1.
- **Closed outcome on screen 5:** marked unresolved because it depends on the first two MUST conflicts.

Each overlay has a note under its screen naming both decisions and who signed them.

## Open
- **Closing date:** should the account close today, 8 December, or on 10 December when Priya Shah's €200.00 has arrived? This needs legal, operations and risk together. It also changes the interest figure and the date on the Closed screen.
- **Joint account:** must Alex Moreau agree before the account closes, or can the customer close it alone? This needs legal and product. If Alex has to agree, the flow needs an extra step and a "waiting for Alex Moreau" outcome.
- **Account number on screen 1:** masked or in full? This needs product and risk.
- **Things I assumed:**
  - **Balance on screen 1:** I showed €12,442.24 (the final balance less the interest to date). The brief doesn't give the current balance.
  - **The €200.00:** I left out of the €12,480.36 payout.
  - **Archiving:** I treated it as keeping the payee's details, so it can't be undone by mistake.
  - **Shortcut destination:** the set-it-up-again link goes to the Everyday current account.
  - **Not designed:** analytics events and the rule that interest follows each market's rules (R9) don't show up in the designs.

## Files
None. I wrote no files in the repo, and no drafts, because nobody has answered the questions yet. The only changes are the new Figma page d7781bdd; I didn't touch the `components` or `reference screens` pages.