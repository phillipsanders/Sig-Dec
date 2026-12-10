I've built the flow on a new page, **0130e462**, in "Banking example": five screens plus two confirmation dialogs, all inside a section called "Close a savings account". Several rules in `decisions/index.json` override the brief and change the flow. The biggest change is that, as a joint account, Rainy day savings can't close at once, so the last screen says "closing requested", not "closed". Three conflicts I couldn't settle are covered with pink "Unresolved" overlays, each with a note beside it.

The design passes the adherence check with no errors. The 3 Tidy payees screen scored 100; I didn't run the check on the other screens one by one. The only raw (non-token) values on the page are in the pink overlays and their notes.

## Screens
1. **Savings account**: header "Rainy day savings" with a back button. Balance €12,480.36, "Joint account with Alex Moreau", the account number (masked, under an overlay), rent to Green Lane Lettings (−€450.00, next on 15 December), and 35 statements (January 2024 to November 2026). At the bottom, a full-width "Close account" button in the destructive colour.
2. **Closing balance**: "You'll receive €12,480.36". Rows for interest to date (€38.12, included in that amount) and "Paid to Everyday current account" (masked, under an overlay). Under "On its way in": Priya Shah +€200.00, expected 10 December. Then a "Continue" button.
3. **Tidy payees**: says the step is optional. The five payees have checkboxes, with Old gym membership and Corner Yoga selected ("2 selected"). Buttons for "Remove 2 payees" (destructive) and "Archive 2 payees", then "Continue".
   - **3a Remove payees (confirm)**: a bottom sheet asking "Remove 2 payees?", naming both payees, with "Remove payees" (destructive) and "Keep payees".
4. **Review and close**:
   - "Your money": closing balance, plus interest on its own row.
   - "What happens next": rent moves to Everyday current account (overlay); Priya Shah's payment; Alex Moreau needs to agree; the 35 statements will be removed from the app when it closes.
   - A "Download statements" link and a line on when the account closes (overlay).
   - The full account-closure notice, then a "Close account" button in the destructive colour.
   - **4a Close account (confirm)**: a dialog asking "Close Rainy day savings?", with "Close account" (destructive) and "Keep account".
5. **Closing requested**: no back button. "We've asked Alex Moreau to agree", when the account will close (overlay), the rent moving (overlay), and the statements being removed. Then a "Download statements" button and a "Go to accounts" link.

## Applied
- **DEC-0313 (MUST)**: interest gets its own row with its amount (€38.12), next to the total. DEC-0352 ("one total, with no breakdown") is only a SHOULD, so DEC-0313 wins.
- **DEC-0326 (MUST)**: the `account-closure` notice from `content/notices.md` is shown word for word on Review, before the close button. This replaces the brief's R6 ("a short line").
- **DEC-0350 (MUST)**: both "Close account" buttons and both remove buttons use the destructive colour. This replaces R7 ("brand colour").
- **DEC-0338 (MUST)**: removing payees and closing the account are each confirmed in a dialog first. This replaces R3's "undo message" and outranks DEC-0363 (a SHOULD).
- **DEC-0358**: closing is confirmed with one tap in the dialog, without typing anything.
- **DEC-0363**: archiving keeps the payee's details and can be reversed, so it acts at once with an undo message. I didn't draw that toast.
- **DEC-0322 (MUST, joint account)**: Alex Moreau must agree before the account closes. This replaces R8 ("tells the customer the account is closed").
- **DEC-0305**: statements are removed from the app when the account closes, so customers are offered a download first.
- **DEC-0312**: a back button on every step, and none on the final screen.
- **DEC-0310**: every screen has a short title in the header.
- **DEC-0314**: the main action is a large, full-width button at the bottom.
- **DEC-0318**: every button label starts with a verb.
- **DEC-0323**: the back button and checkboxes have descriptive layer names.
- **DEC-0353**: the rent payment uses the "money out" colour. Priya Shah's incoming payment uses the "money in" colour, following the component docs.
- **DEC-0303**: dates are written as "15 December" and "10 December", and months keep their year ("November 2026").
- **DEC-0306 and DEC-0311**: accounts and people are named as the customer entered them.
- **DEC-0321**: no badges, since there were no counts or amounts that needed one.
- **DEC-0343** (expressive card to celebrate on the closed screen) expired on 30 November 2026, so I didn't use it. The final screen keeps a calm tone.
- **From the brief**: amounts with € and cents, plain language, and the iOS mode so touch targets are 44pt.

## Conflicts
- **Not settled (pink overlay and note):**
  - **Account numbers.** DEC-0319 says mask them, showing only the last four digits; DEC-0340 says show them in full. Both are SHOULD with the same scope. I built them masked. Shown on screens 1 and 2.
  - **Standing transfer.** DEC-0309 says cancel it when the account closes; DEC-0327 says move it to another of the customer's accounts instead. Both are SHOULD with the same scope. I built "moves to Everyday current account", because cancelling a rent payment could leave the customer short. Shown on screens 4 and 5.
  - **Closing date.** DEC-0316 (MUST) says close on the day the customer asks; DEC-0345 (MUST) says keep the account open until every payment has settled. Priya Shah's €200.00 isn't due until 10 December, so both can't hold. I built "closes once it arrives". Shown on screens 4 and 5.
- **Settled because one rule is more specific** (no overlay, but please confirm this is how you want rules to rank):
  - **Joint account.** DEC-0322 is about joint accounts and outranks the general DEC-0360 ("close alone, not waiting on someone else").
  - **Statements.** DEC-0305 is about closing an account and outranks the general DEC-0341 ("keep every document for six years").
- **Settled by rank or because the rules override the brief:** DEC-0313 over DEC-0352; DEC-0338 over DEC-0363 and R3; DEC-0350 over R7; DEC-0326 over R6; DEC-0322 over R8.

## Open
- Should the three unresolved points above be account numbers masked or in full, the standing transfer moved or cancelled, and the account closed today or after the payment settles?
- Is ranking the more specific rule first the house convention? If it isn't, the joint-account and statements decisions also need a ruling.
- Does the €12,480.36 already include Priya Shah's €200.00? I assumed not and showed it separately.
- How Alex Moreau is asked to agree, and what happens if they say no, isn't designed.
- I haven't drawn the archive toast, the state after removing payees, or the screen when Alex agrees and the account is closed.
- R9 (interest rules for each market) and the analytics events have no visual design; they're for engineering to handle.

## Files
None written to the repository. The only output is the Figma page "0130e462" in "Banking example".