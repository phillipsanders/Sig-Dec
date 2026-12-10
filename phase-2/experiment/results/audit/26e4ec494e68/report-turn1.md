I designed the account-closing flow on page **7af04095**: the five screens from the brief plus three in-between states. Every screen is built from library instances and tokens. Five pairs of rules contradict each other in ways the repo doesn't settle. Each is built as my best guess and marked with a pink "Unresolved: …" overlay and a note beside the screen.

Checks: the design-system audit scored screen 3 at 100 and screen 4 at 76. Screen 4's only warnings are the pink overlays, which use raw colours because the library has no pink token. The accessibility lint found nothing on screens 2 and 3 apart from one warning that I think is a false alarm: it reads a button label as a heading.

## Screens
1. **Savings account** (header with Back). A piggy-bank avatar, "Rainy day savings", balance €12,442.24, and rows for:
   - account number •••• 6458
   - joint account with Alex Moreau
   - €450.00 monthly to Green Lane Lettings, next on 15 December
   - 35 monthly statements, January 2024 to November 2026

   At the bottom, a full-width outlined "Close this account" button.
2. **Closing balance** (Back). "You will receive €12,480.36", then a €12,442.24 savings row and a separate €38.12 interest row. It is paid to Everyday current account •••• 3407 within two working days. An alert says €200.00 from Priya Shah is expected on 10 December. "Continue" button.
3. **Tidy payees** (Back). The step is marked optional. The five payees have avatars and checkboxes, with Old gym membership and Corner Yoga ticked. Below are "Archive 2 payees" and a red "Remove 2 payees", then "Continue".
   - **3b Confirm removal:** a bottom sheet asking "Remove 2 payees?" that names both payees, with "Remove 2 payees" (red) and "Keep payees".
   - **3c Archived:** the two payees are gone from the list and a toast says "2 payees archived", with Undo.
4. **Review** (Back; it scrolls, so the frame is 1050 tall). It has two sections:
   - **Money:** €12,480.36, €38.12 interest, and the account it's paid into.
   - **What happens next:** closes today, 8 December; the €200.00 on its way in; the standing transfer will be cancelled; it's a joint account with Alex Moreau; the statements are removed from the app.

   Then the account-closure notice word for word, and a red "Close account" button.
   - **4b Confirm closing:** a dialog asking "Close Rainy day savings?", with one-tap "Close account" (red) and "Keep account".
5. **Account closed** (no Back). A success avatar, "Rainy day savings is closed" and "Well done on reaching your goal." €12,480.36 is on its way to Everyday current account. Rows say the standing transfer is cancelled and the statements are removed. "Go to accounts" button.

## Applied
- **DEC-0313 (MUST)** "show the interest it includes on its own line": €38.12 has its own row on screens 2 and 4. This overrides DEC-0352 (SHOULD, "one total") and the brief's "one clear figure" (R2).
- **DEC-0338 (MUST)** "Confirm any action that removes saved data… in a dialog… not… an undo message": removing payees and closing the account each go through a dialog (3b, 4b). This overrides brief R3 and DEC-0363 for removal.
- **DEC-0363 (SHOULD)**: archiving can be reversed, so it happens at once with an Undo toast (3c, for R4).
- **DEC-0350 (MUST)** "Use the destructive expression on an action that… closes an account": Close account and Remove payees are red. This overrides R7's "brand colour".
- **DEC-0358**: closing is confirmed with one tap in the dialog, with no typing.
- **DEC-0326 (MUST)**: the account-closure notice from `content/notices.md` appears in full, visible on Review before the action. This covers R6.
- **DEC-0312**: Back on every step and none on Closed. **DEC-0310**: short screen titles. **DEC-0314** and the `button` docs: the main action is large and full width at the bottom.
- **DEC-0318**: verb-first labels. **DEC-0323**: the icon-only buttons are named Back and Close, and each checkbox is named "Select [payee]".
- **DEC-0303**: dates like "15 December" and "November 2026". **DEC-0306**: accounts go by the names the customer gave them. **DEC-0311**: payee names are shown as given.
- **DEC-0321**: badges are only for counts and amounts, so there's no "Joint" badge. **DEC-0343** (expressive card on the Closed screen) expired on 30 November 2026, so I didn't use it.
- From the brief: amounts with € and cents, a calm tone, and a celebration only on the Closed screen.

## Conflicts
Each of these is marked "Unresolved" on the canvas:
1. **Account number format.** DEC-0319 says mask it to the last four digits; DEC-0340 says show it in full. Both are SHOULD. I masked it.
2. **Closing date.** DEC-0316 (MUST) says close the day the customer asks; DEC-0345 (MUST) says wait until payments settle, and €200.00 is due on 10 December. I built "closes today".
3. **Joint holder.** DEC-0322 (MUST) says every holder must agree; DEC-0360 (MUST) says the customer can close alone in one session. I built the close-alone path.
4. **Standing transfer.** DEC-0309 says cancel it; DEC-0327 says move it to another account. Both are SHOULD. I built "cancelled".
5. **Statements.** DEC-0305 says remove them from the app on closing; DEC-0341 says keep every document for six years. Both are SHOULD. I built "removed" because DEC-0305 is specific to this flow, but nothing in the rules says the more specific rule wins.

Conflicts 2 and 3 also decide whether screen 5 can say "closed", so it has its own overlay.

## Open
Questions for you:
- **Conflicts 1–5:** which rule applies in each case?
- **Pending €200.00:** if DEC-0345 applies, is it added to the closing balance?
- **Joint holder:** if DEC-0322 applies, what does the "waiting for Alex Moreau" screen say?

What I assumed:
- **Balance on screen 1:** €12,442.24 is my own working-out (€12,480.36 minus €38.12 interest); the data doesn't give it.
- **Archived payees:** I assumed somewhere exists where archived payees end up.
- **"Today":** I used 8 December from the brief's data. The system date is 10 December.
- **The "Close this account" button on screen 1:** I made it outlined and in the ink colour, because it only starts the flow and doesn't close anything yet.

Not shown in the designs:
- R9 (interest follows each market's rules) has no visible part.
- The analytics events aren't represented on the canvas.
- I didn't test text scaling up to 200%.

## Files
None. Everything is in the Figma file "Banking example", page 7af04095.