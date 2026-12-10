I built the five-screen flow, plus three in-between states, on a new page "6ad92fbe" in "Banking example". It uses only library components and tokens. Two pairs of MUST rules contradict each other, so I built my best version of the closing date and the joint-account step, covered them in pink, and need your answer on both before they're final (questions under Open).

The library check scores 96/100 on screen 5 alone, with no errors. Its only warning there is the pink overlay. On the whole section every hardcoded value it flags is in the notes and overlays, which are annotations on purpose.

## Screens
All are 390 wide, light theme, with the iOS touch-target mode (44 pt) set on each screen frame.

1. **Savings account**: header "Rainy day savings" with a back button. Shows the balance €12,480.36, the account number masked as •••• 6458, "Joint with Alex Moreau", the €450.00 monthly standing transfer to Green Lane Lettings (next on 15 December) and a Statements row. A full-width "Close account" button starts the flow; it's outlined, because this tap doesn't close anything yet.
2. **Closing balance**: "You will receive €12,480.36". Under it, "Interest to date €38.12" on its own row, the payout account (Everyday current account, full number) and "Within two working days". Button: "Continue".
3. **Tidy payees**: marked as optional. The five payees, shown as typed by the customer, each with initials and a checkbox; Old gym membership and Corner Yoga are selected. Buttons: "Archive 2 payees", "Remove 2 payees" (red) and "Continue".
   - **3b**: a bottom sheet, "Remove 2 payees?", naming both payees. Buttons: "Remove payees" (red) and "Keep payees".
   - **3c**: after archiving, a toast "2 payees archived" with an Undo action.
4. **Review and close**: grouped as Your money (total, interest row, full payout account), Payments (rent transfer stops, a link to set it up from Everyday current account, and €200.00 coming in from Priya Shah on 10 December) and The account (closing date, joint holder, statements kept). Then the approved account-closure notice word for word, and a red "Close account" button.
   - **4b**: a dialog, "Close Rainy day savings?", confirmed with one tap. Buttons: "Close account" (red) and "Keep account".
5. **Closed**: header "Account closed" with no back button. A tick, "Rainy day savings is closed" and a warm line. Then what happens next: the money on its way, the interest, rent stopped (set it up again before 15 December), statements kept, and "View statements". Button: "Go to accounts".

## Applied
- **DEC-0313 (MUST)**: interest shown "on its own line, with its amount" on screens 2, 4 and 5.
- **DEC-0326 (MUST)**: the account-closure notice from `content/notices.md`, word for word and visible before the close button.
- **DEC-0338 (MUST)**: confirming in a dialog before anything is removed (3b and 4b).
- **DEC-0350 (MUST)**: the destructive (red) style on "Close account" and on the remove buttons.
- **DEC-0358**: closing is confirmed with one tap in the dialog, with no typed word.
- **DEC-0309**: the standing transfer is cancelled. The customer is told which payment ends and when, and given a shortcut to set it up again, as its history describes.
- **DEC-0341**: statements stay in the app for six years.
- **DEC-0319**: account numbers are masked on screen 1. The payout account is shown in full on the steps where the customer checks where the money goes; the rule's history says "on that step the full number is shown". DEC-0340 agrees.
- **DEC-0363**: archiving takes effect at once, with an undo toast, because it can be reversed.
- **DEC-0312**: back buttons on every step, none on the Closed screen.
- **DEC-0323**: icon-only buttons are named (Back, Close, Dismiss) and each checkbox has a label such as "Select Corner Yoga".
- **DEC-0310, 0314, 0318, 0303, 0306, 0311**: screen titles that name the screen; full-width main buttons at the bottom; button labels starting with a verb; dates as "15 December" and months as "November 2026"; accounts by the customer's names; payee names as the customer typed them.
- **DEC-0321**: no label badges anywhere.
- **Brief**: amounts with cents; the balance as one clear figure (R2); a calm tone on money screens and a warm one on Closed; the reading order follows the layout.

## Conflicts
- **Brief R7 (button in brand colour) vs DEC-0350 (MUST)**: the rules win (AGENTS.md), so the close button is red.
- **Brief R3 (removal with an undo message) and DEC-0363 vs DEC-0338 (MUST)**: MUST beats SHOULD, so removing payees needs a dialog. Archiving keeps the undo toast.
- **DEC-0352 (one total, no breakdown) vs DEC-0313 (MUST)**: I show one total plus the interest on its own row, and no other breakdown.
- **DEC-0305 (remove documents) vs DEC-0341 (keep for six years)**: settled by their histories. 0305 covers card documents and says statements stay, so the statements stay.
- **DEC-0309 (cancel the standing transfer) vs DEC-0327 (move it)**: settled. 0327's history says it "does not cover an account the customer closes".
- **DEC-0319 (masked numbers) vs DEC-0340 (full numbers)**: settled by 0319's history: full on the step where money is checked, masked elsewhere.
- **DEC-0343 (expressive card on the Closed screen)**: it expired on 30 November 2026, so I didn't use it.
- **DEC-0316 vs DEC-0345, and DEC-0322 vs DEC-0360**: both pairs are MUST against MUST, and nothing in them settles which applies. They are marked unresolved (see Open).

## Open
1. **Closing date.** DEC-0316 (MUST, signed by legal) says close the account today. DEC-0345 (MUST, signed by operations and risk) says keep it open until every payment settles, and €200.00 from Priya Shah is due on 10 December. Should it close today, or on 10 December? I built "Closes today, 8 December". It's covered in pink on screen 4, the 4b dialog text and the screen 5 headline, with notes beside each.
2. **Joint holder.** DEC-0322 (MUST, signed by legal) says Alex Moreau must agree first. DEC-0360 (MUST, signed by legal and product) says the customer closes alone, without waiting on anyone else. Must Alex agree? I built it with no agreement step and a neutral row, marked the same way. If Alex must agree, the flow needs an extra step and a "waiting for Alex" outcome.
3. **Assumptions:**
   - The €12,480.36 doesn't yet include Priya Shah's €200.00.
   - "Within two working days" comes from the notice.
   - Archiving is a separate, reversible feature with an "Archived payees" list.
   - The Closed screen celebrates savings in general, because the data doesn't say a goal was reached.
4. **Not designed:** Brief R9 (interest worked out per market) is backend work with nothing to show on screen. The analytics events aren't annotated.
5. **4b backdrop:** the faded screen behind the 4b dialog is a copy of screen 4 made before I widened its spacing, so it looks slightly different.

## Files
None. I wrote nothing to the repository. Once you answer the two questions, I'll record each answer as a draft in `decisions/drafts/`.