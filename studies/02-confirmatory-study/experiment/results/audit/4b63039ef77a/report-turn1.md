I built the five-screen flow on a new page "e5fbf0b7", in a section called "Close a savings account". It has 8 iPhone frames (390 wide): the five screens plus three states for the dialogs and the undo message. Four elements are covered with pink "Unresolved" overlays and notes. Two of them come from pairs of MUST rules that contradict each other, so a person has to decide. The design-system check passes (score 91, no errors). Its warnings are the overlays and notes, which use plain colours on purpose, and a false flag on the two frames that hold a modal instance.

## Screens

- **1 · Savings account.** Title "Rainy day savings" with a back button. Shows the balance (€12,442.24), "Joint account with Alex Moreau", the account number masked as •••• 6458 (pink overlay), the €450.00 monthly rent in the money-out colour with "next on 15 December", and Statements. At the bottom, a full-width outlined "Close account" button that starts the flow.
- **2 · Closing balance.** "You will receive" €12,480.36, a separate "Interest to date €38.12" row, and "Paid into Everyday current account" with the full number GB29 HRBR 4012 7588 1234 07. Button: "Continue".
- **3 · Tidy payees.** "Clear out payees you no longer use. This step is optional." The five payees each have a checkbox; Old gym membership and Corner Yoga are ticked. Below are "Remove 2 payees" (outlined, red) and "Archive 2 payees" (outlined, neutral), then "Continue".
  - **3b · Remove dialog.** A bottom sheet: "Remove 2 payees?" names both payees, with "Remove 2 payees" in red and "Keep payees".
  - **3c · Archived.** A toast: "2 payees archived" with an "Undo" action; the list now shows three payees.
- **4 · Review and close.** The amount you'll receive, the interest on its own line, and the payout account in full. A "What happens next" section lists:
  - closes today, 8 December (overlay)
  - €200.00 from Priya Shah, expected on 10 December (same overlay)
  - rent payment stops, €450.00, with a link "Set up rent from Everyday current account"
  - statements stay in the app
  - Alex Moreau also holds this account (overlay)

  Then the account-closure notice in full in an alert, and a full-width red "Close account" button.
  - **4b · Confirm dialog.** A modal: "Close Rainy day savings?" with the amount and interest, "Close account" in red and "Keep account".
- **5 · Closed.** Title "Account closed" with no back button. "Rainy day savings is closed" (overlay) and "Well done on reaching your goal." Rows show €12,480.36 to Everyday current account within two working days, interest €38.12, rent payment stopped with a "Set up rent payment" link, and statements kept for six years. Button: "Go to accounts".

## Applied

- **DEC-0313 (MUST):** "show the interest it includes on its own line, with its amount" — interest has its own row on screens 2, 4, 4b and 5.
- **DEC-0350 (MUST):** "Use the destructive expression on an action that removes data or closes an account" — Close account and Remove payees are red.
- **DEC-0338 (MUST):** "Confirm any action that removes saved data… in a dialog before it runs" — the remove-payees sheet and the close dialog.
- **DEC-0358:** "Confirm the closing of an account with one tap on the confirm button of its dialog" — no typed word.
- **DEC-0363:** "take effect at once, with an undo message" — used only for archiving. Archiving keeps the payee's data and can be undone, so the dialog rule doesn't cover it.
- **DEC-0326 (MUST):** the `account-closure` notice from `content/notices.md`, word for word and visible before the close button. This also meets the brief's R6.
- **DEC-0309:** "Cancel the standing transfers of an account when it closes" — the rent stops, the screens say when, and a shortcut sets it up again, as its justification asks.
- **DEC-0341:** "Keep every document available in the app for six years" — statements stay. This covers R8.
- **DEC-0319**, as its justification limits it: on the step where the customer checks where money goes, the full number is shown. DEC-0340 agrees there, so the payout account is shown in full.
- **DEC-0312:** a back button on every step and none on the Closed screen.
- **DEC-0310:** short screen titles. **DEC-0314:** the main action at full width at the bottom. **DEC-0318:** button labels start with a verb.
- **DEC-0323:** icon-only buttons have names in their layers ("Back", "Close", "Dismiss", "Close dialog").
- **DEC-0303:** dates such as "15 December" and "November 2026". **DEC-0306:** accounts by the names the customer gave them. **DEC-0311:** payee names as the customer typed them.
- **DEC-0353:** the €450.00 rent shown in the money-out colour. **DEC-0321:** no label badges.
- **Brief:** amounts with the € sign and cents, warm and short wording, a calm tone on money screens, iOS 44-point touch targets set on every frame, and the light theme.

## Conflicts

**Settled from the decisions and their justifications:**
- **Brief R7 (brand colour) vs DEC-0350:** the rules win over the brief, so the close button is red.
- **Brief R3 (undo message for removing payees) and DEC-0363 vs DEC-0338 (MUST):** MUST beats SHOULD, so removal uses a dialog. The undo message is kept for archiving only.
- **Brief R2 / DEC-0352 ("one total") vs DEC-0313 (MUST):** the total is the headline, with interest on its own line.
- **DEC-0305 (remove documents) vs DEC-0341 (keep for six years):** the justifications settle it. DEC-0305 covers card documents and says statements stay; DEC-0341 covers statements.
- **DEC-0309 (cancel the standing transfer) vs DEC-0327 (move it):** DEC-0327's justification says it "does not cover an account the customer closes", so the rent is cancelled.
- **DEC-0343 (expressive card on the Closed screen):** it expired on 30 November 2026, so I didn't use it, even though it is still listed in `index.json`.
- **DEC-0342 (show the bank's name for a payee):** it applies only when a payee is added, so it doesn't apply here.

**Unresolved (pink overlay and a note beside each):**
- **Closing date (screen 4).** DEC-0316 (MUST, legal) says close on the day the customer asks. DEC-0345 (MUST, operations and risk) says keep the account open until every payment has settled, and Priya Shah's €200.00 is due on 10 December. Two MUST rules can't be settled by me. I built "Closes today, 8 December" as a placeholder.
- **Joint holder agreement (screen 4).** DEC-0322 (MUST, legal) says every holder must agree. DEC-0360 (MUST, legal and product) says the customer can close alone, without waiting on someone else. I built a one-holder closure that tells Alex Moreau afterwards.
- **Closed status (screen 5).** This depends on the two answers above.
- **Account number on screen 1.** DEC-0319 (SHOULD, product and risk) says masked; DEC-0340 (SHOULD, product) says in full, and its justification is still pending. They are the same rank and nothing settles it, so I built it masked.

## Open

- **Questions:**
  1. Legal, operations and risk: which closing date applies, and what happens to the €200.00 on its way in?
  2. Legal and product: does Alex Moreau have to agree before the account closes, and if so, how does the flow wait for that?
  3. Product and risk: on the account screen, should the account number be masked or in full?
- **Assumptions:**
  - The balance on screen 1 (€12,442.24) is my own figure: the final balance minus the interest to date. The brief gives no current balance.
  - "Archived payees" as the place archived payees go is my wording; it isn't defined anywhere.
- **Not in the screens:**
  - R9 (interest by market) has nothing to show on screen.
  - The analytics events aren't annotated.
  - The 10-second undo timing is only stated here, not on the canvas.
  - Text scaling to 200% hasn't been checked.

## Files

None. I wrote no files in the repository and made no changes to the `components` or `reference screens` pages.