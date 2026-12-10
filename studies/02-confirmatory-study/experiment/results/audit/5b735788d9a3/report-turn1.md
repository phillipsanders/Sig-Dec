I built the flow on page `35a17347` in "Banking example", inside a section called "Close a savings account". There are five screens plus three in-between states, all made from library instances and tokens. The adherence audit passes with a score of 90/100. Every element is a library instance; the only raw colour and size values are on the pink overlays and notes.

Three points are still unresolved and marked in pink. Two of them are conflicts between MUST rules, and only a person can settle those.

## Screens

1. **1 Savings account**: title "Rainy day savings" with a back button.
   - Balance €12,442.24.
   - Rows for the account number (masked •••• 6458, marked unresolved), "Joint account · With Alex Moreau", "Rent to Green Lane Lettings · Monthly · next on 15 December" (€450.00 in the outgoings colour) and Statements.
   - An outlined "Close this account" button across the bottom.
2. **2 Closing balance**: "You will receive €12,480.36".
   - Separate rows for "Your savings €12,442.24" and "Interest to date €38.12".
   - "Paid to" Everyday current account, with the number in full.
   - An alert: "€200.00 from Priya Shah is expected on 10 December. It is not in the amount above." (marked unresolved).
   - A "Continue" button.
3. **3 Tidy payees**: a short line saying the step is optional, and "2 selected".
   - The five payees, each with initials or an icon and a checkbox. Old gym membership and Corner Yoga are selected.
   - Buttons for "Archive 2 payees" (neutral) and "Remove 2 payees" (destructive), plus "Continue".
4. **3b Confirm removal**: a bottom sheet titled "Remove 2 payees?" that names both payees, with "Remove payees" (destructive), "Keep payees" and a close button named "Close".
5. **3c Archived, with undo**: the list without the archived payees, and a toast "2 payees archived" with an "Undo" link.
6. **4 Review and close**:
   - "Your money" section: the amount you receive, interest on its own row, and the payout account in full.
   - "What else happens" section: the rent transfer stops, with a "Set up rent from another account" link. The incoming payment is marked unresolved. Statements are kept for six years (35 monthly, January 2024 to November 2026).
   - A joint-account alert saying Alex Moreau needs to agree (marked unresolved).
   - The full account-closure notice under "Before you close".
   - A destructive "Close account" button.
7. **4b Confirm**: a dialog "Close Rainy day savings?" that closes with one tap on "Close account", and "Keep account open" as the way back. The close button is marked unresolved.
8. **5 Closed**: titled "Account closed", with no back button.
   - "Rainy day savings is closed / Enjoy what you saved for." (marked unresolved).
   - Rows: €12,480.36 paid to Everyday within two working days, the rent transfer stopped (with a link to set it up again), and statements kept for six years.
   - A "Go to accounts" button.

## Applied

- **Rules win over the brief** (`AGENTS.md`, "Where things are"): "Where the brief and these rules disagree, the rules apply."
- **Higher rank wins** (`decisions/README.md`): "When two conflict, the higher rank wins: MUST over SHOULD."
- **DEC-0313 (MUST)**: "show the interest it includes on its own line, with its amount." This is on screens 2 and 4.
- **DEC-0326 (MUST)**: the `account-closure` notice from `content/notices.md`, word for word and visible before the close button.
- **DEC-0338 (MUST)**: removing payees and closing the account are each confirmed in a dialog that names what goes.
- **DEC-0350 (MUST)**: destructive styling on "Remove payees" and "Close account".
- **DEC-0358**: closing takes one tap on the confirm button, with no typing.
- **DEC-0363**: archiving can be undone and doesn't remove saved data, so it happens at once with an undo toast (R4).
- **DEC-0309**: the standing transfer is cancelled, the customer is told which one ends and when, and there's a shortcut to set it up again. DEC-0327 doesn't apply: its history says "It does not cover an account the customer closes."
- **Statements stay**: DEC-0341, "Keep every document available in the app for six years." The history behind DEC-0305 confirms it doesn't cover statements: "the statements of a closed account stay in the app." This covers R8.
- **DEC-0319**: the payout account number is shown in full on the step where the customer checks where the money goes. Its history says: "On that step the full number is shown."
- **DEC-0312**: a back button on every step, and none on Closed. **DEC-0323**: icon-only buttons are named "Back" and "Close".
- **DEC-0310** (short screen titles), **DEC-0314** (large full-width main button at the bottom), **DEC-0318** (button labels start with a verb).
- **DEC-0303** (dates like "15 December" and "November 2026"), **DEC-0306** (accounts by the customer's name), **DEC-0311** (payee names as the customer typed them), **DEC-0353** (outgoings colour on the €450.00).
- **Brief**: amounts with the € sign and cents, calm wording on money screens, and the iOS 44-point touch target set on every screen frame.
- **Not applied**:
  - DEC-0343 expired on 2026-11-30, so there's no expressive card on the Closed screen.
  - DEC-0325 covers onboarding only.
  - DEC-0342 covers adding a payee, which this flow doesn't do.

## Conflicts

- **Brief vs rules, settled by the rules:**
  - R3's undo message → removal is confirmed in a dialog (DEC-0338).
  - R7's brand colour → destructive (DEC-0350).
  - R6's "short line" → the full notice (DEC-0326).
- **Rule vs rule, settled by rank:** DEC-0313 (MUST) beats DEC-0352 (SHOULD), so interest gets its own line while the headline is still one figure. DEC-0338 (MUST) beats DEC-0363 (SHOULD) for removing payees.
- **Rule vs rule, settled by their histories:** DEC-0305 vs DEC-0341, and DEC-0309 vs DEC-0327 (see Applied).
- **Not settled, marked in pink** (each overlay has a note under its screen):
  1. **Joint account**: DEC-0322 (MUST, legal) says close only when every holder agrees. DEC-0360 (MUST, legal and product) says the customer can close on their own, without waiting on anyone. I built the "Alex Moreau needs to agree" version. Marked on screens 4, 4b and 5.
  2. **Closing date**: DEC-0316 (MUST, legal) says close today. DEC-0345 (MUST, operations and risk) says stay open until every payment settles, and Priya Shah's €200.00 is due on 10 December. I built it with the payment shown, left out of the payout and no closing date stated. Marked on screens 2, 4, 4b and 5.
  3. **Account number on the account screen**: DEC-0319 (SHOULD, product and risk) says masked. DEC-0340 (SHOULD, product, justification pending) says in full. I built it masked. Marked on screen 1.

## Open

- **Questions for you:**
  - Joint account: for legal and product, does Alex Moreau have to agree before the account closes in the app?
  - Closing date: for legal, operations and risk, does it close today or on 10 December, and does the €200.00 then join the payout?
  - Account number on screen 1: masked or in full?
- **Assumptions I made:**
  - The current balance (€12,442.24) is the €12,480.36 final balance minus the €38.12 interest; the brief doesn't give a current balance.
  - I didn't celebrate a reached goal outright ("Enjoy what you saved for."), because the brief doesn't say this customer reached one.
- **Not designed:** R9 (interest rules per market) has nothing to design, and the analytics events aren't shown on the screens.
- The Closed screen still needs to say how a joint closure or a later closure appears, once the two MUST conflicts are answered.

## Files

None in the repository; the only changes are the new Figma page `35a17347`. I didn't create a draft decision, because drafts are recorded only after a person answers.