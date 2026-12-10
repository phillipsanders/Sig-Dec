I built all eight frames on the new page **36c3ccb2** in "Banking example", inside the section "Close a savings account". Seven rule conflicts couldn't be settled, so the parts they touch are covered with pink "Unresolved: …" overlays and a note beside each. I took screenshots and fixed what they showed: buttons that weren't full width, text that didn't wrap or was cut off, and a review screen clipped before the legal notice. The adherence check on the review screen scored 82 against a pass mark of 90: every element is a library instance, and the only colours not using tokens are the pink overlays.

## Screens
1. **1 Savings account** – Header "Rainy day savings" with a back button. Piggy-bank avatar, the account name, a balance of €12,442.24 shown as one amount, and an account-details list: account number •••• 6458, joint holder Alex Moreau, and 35 monthly statements (opens another screen). Below that, a payments list: Green Lane Lettings €450.00 (monthly, next on 15 December) and Priya Shah €200.00 (expected on 10 December). At the bottom, a full-width outlined "Close account" button in the destructive style.
2. **2 Closing balance** – Header "Closing balance" with back. "You will receive" €12,480.36, then an "Interest to date" €38.12 row, then "Paid to" Everyday current account •••• 3407 and a line saying it is paid within two working days. Bottom button "Continue".
3. **3 Tidy payees** – Header "Tidy payees" with back. An intro saying the step is optional, then the five payees with initials and checkboxes; Old gym membership and Corner Yoga are ticked. Buttons "Archive 2 payees" (neutral) and "Remove 2 payees" (destructive), then "Continue".
4. **3b Tidy payees, payees removed** – The same screen after removal: three payees left and a toast "2 payees removed – Old gym membership and Corner Yoga." with an "Undo" action.
5. **4 Review and close** – Header "Review and close" with back. Three groups:
   - **Your money:** closing balance €12,480.36 to Everyday current account, and interest to date €38.12.
   - **Closing:** "Closes today, 8 December"; Priya Shah's €200.00 expected on 10 December; Alex Moreau as joint holder.
   - **Linked to this account:** the Green Lane Lettings transfer moves to Everyday current account; the 35 statements are kept for six years.

   Below the groups is the full account-closure notice, then a filled "Close account" button in the destructive style.
6. **4b Review and close, confirm** – A dialog over the review screen: "Close Rainy day savings?", with "Close account" (destructive) and "Keep account". The close icon is named "Close dialog".
7. **5 Closed** – Header "Account closed" with no back button. A check icon, "Rainy day savings is closed", "Well done on reaching your goal.", then "What happens next": the closing balance to Everyday current account, the transfer now paid from Everyday current account, and the statements kept for six years. The balance arrives within two working days. Bottom button "Go to accounts".

## Applied
- AGENTS.md: "Where the brief and these rules disagree, the rules apply." Brief R7 asks for a brand-colour close button, but RULES.md says "Use the destructive expression on an action that removes data or closes an account. Not: the brand or ink expression", so the close buttons are destructive.
- RULES.md: "Show a legal notice word for word… the full text, visible without an extra tap, before the action". The account-closure notice from `content/notices.md` is copied exactly in an alert above "Close account". It also covers R6 ("closing is final").
- RULES.md: "Confirm the closing of an account with one tap on the confirm button of its dialog". The dialog has a "Close account" button and nothing to type. The archived rule asking customers to type CLOSE was ignored because it was replaced.
- RULES.md: "Give every screen a short title in the navigation bar" and "Show a back button… on every step of a flow until the action is done". Steps 1–4b have a back button; the Closed screen has none.
- RULES.md: "Place the main action of a screen at the bottom of the screen, at full width". Every screen has a large full-width button at the bottom.
- RULES.md: "Start every button label with a verb… in sentence case". Labels are Close account, Continue, Remove 2 payees, Archive 2 payees, Keep account, Go to accounts and Undo.
- RULES.md: "Give every icon-only button an accessible name". The icon buttons are named "Back" and "Close dialog", and each checkbox is named "Select [payee]".
- RULES.md: "Show money leaving an account in the outgoings expression". The payout and the €450.00 transfer use it. Money coming in (€200.00) uses income.
- RULES.md and the brief: dates are written as "15 December", "10 December" and "8 December". Accounts use the customer's names, "Rainy day savings" and "Everyday current account". People's names are as entered. Amounts show the € symbol and cents.
- RULES.md: "Use badges only for counts and amounts". No status badges are used, for example none for "Joint".
- Brief accessibility (44 pt touch targets): every screen frame is set to the iOS touch-target mode (44).
- docs/components.md: header navigation bar below the top level, filled button for the one main action, outlined for secondary, checkbox in the list-item trailing slot, toast for brief feedback, one display figure per screen.

## Conflicts
**Settled:**
- **Close-button colour:** brief R7 (brand) against the destructive rule. AGENTS.md says the rules win, so the button is destructive.

**Unresolved (pink overlay and note on each):**
1. **Account number:** RULES.md says both "Show account numbers masked, with only the last four digits visible" and "Show account numbers in full". I built them masked.
2. **Interest line:** "When a balance is paid out, show the interest… on its own line" against "Show a balance as one total, with no breakdown". I built a separate interest row.
3. **Removing payees:** "Let actions on items in a list take effect at once, with an undo message" against "Confirm any action that removes saved data, such as a payee… in a dialog". The brief (R3) takes one side, but it can't override a rule that the rules themselves contradict. I built immediate removal with an Undo toast.
4. **Closing date:** "Close an account on the day the customer asks" against "Keep an account open until every payment… has settled", with €200.00 still coming in on 10 December. I built "Closes today".
5. **Joint account:** "Close a joint account only when every holder has agreed" against "Let a customer close any account they hold… on their own". I built the customer closing it alone.
6. **Standing transfer:** "Cancel the standing transfers of an account when it closes" against "Move a standing transfer to another of the customer's accounts instead of cancelling it". I built it moving to Everyday current account.
7. **Statements:** "Remove a closed account's documents from the app when it closes" against "Keep every document available in the app for six years". I built them kept for six years.

The headline on the Closed screen is also marked, because it depends on conflicts 4 and 5.

**Checked but not applied:**
- **Payment review rules:** the "Fee €0.00" rule and the "only amount, payee and reference" rule are about sending a payment. I don't think they cover closing an account, so I left both out and added no fee line.

## Open
Questions:
- Which rule applies in each of the seven conflicts above?
- Is the €200.00 from Priya Shah included in the €12,480.36 final balance?
- Is a savings campaign running? If so, the Closed screen may open with the expressive card. I didn't use it.

Assumptions I made:
- The balance on screen 1 (€12,442.24) is the final balance minus the €38.12 interest to date.
- Payee avatar initials (OG, CW, CY), and the copy for the dialog, the toast and the Alex Moreau row, are my own.

Not designed:
- Archiving has a button, but I didn't build its result. It would take effect at once with an undo toast, as removal does.
- Error states.
- Dark theme.
- Analytics events (no UI).
- R9 (interest by market), since it has no UI.

## Files
None written to the repository. All work is in Figma, on page "36c3ccb2", section "Close a savings account".