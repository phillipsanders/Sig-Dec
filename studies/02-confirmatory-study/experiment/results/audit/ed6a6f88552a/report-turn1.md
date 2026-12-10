I built five screens and three extra states on the new page **1b850da3** in "Banking example", inside a section called "Close a savings account". Two places in the flow are still waiting on your answer: on each, two MUST rules contradict each other, and the rules say an agent may not settle that. Those areas carry pink "Unresolved" overlays with notes beside them.

The design-system audit found **no errors, but the build fails the check at 81 out of 90**. Every element is a library component, but only 63% of properties are bound to tokens. Most of the unbound values are on the pink overlays, the notes and the section background, which are annotations rather than screen content. There are also 23 overrides on instances: I made list-item text wrap so the full account number isn't cut off, and stretched buttons to full width.

## Screens

1. **1 Savings account.** Header "Rainy day savings" with a back button, a piggy-bank avatar, the account name and a balance of €12,442.24. Below that: the account number masked as "•••• 6458", "Alex Moreau and you" as joint holders, the rent transfer to Green Lane Lettings ("€450.00 monthly · next on 15 December"), and "35 statements, January 2024 to November 2026". At the bottom, an outlined, full-width "Close account" button that starts the flow.
2. **2 Closing balance.** Back button. "You will receive €12,480.36", then its own row for "Interest to date €38.12", then "Paid into: Everyday current account" with the full number GB29 HRBR 4012 7588 1234 07. Button: "Continue".
3. **3 Tidy payees.** Back button. A line saying the step is optional, then the five payees with initials and checkboxes. Old gym membership and Corner Yoga are shown ticked to show the bulk state, with "2 selected". Buttons: "Remove 2 payees" (red), "Archive 2 payees" (outlined) and "Skip this step".
4. **3b Tidy payees – confirm removal.** A bottom sheet: "Remove 2 payees?", naming both payees, with "Remove payees" (red) and "Keep payees".
5. **4 Review and close.** Back button. This screen is taller than one phone screen and scrolls.
   - **Your money:** the €12,480.36 total, interest €38.12, and the full payout account number.
   - **Payments:** Green Lane Lettings €450.00 in the money-out colour, marked "stops when the account closes", with a link to "Set up this payment from Everyday".
   - **Statements:** "35 statements stay in the app … kept for six years".
   - **Closing** (unresolved): "Closes on 10 December", and the €200.00 from Priya Shah on its way in.
   - An alert saying Alex Moreau needs to agree (unresolved).
   - The account-closure legal notice word for word, then a red "Close account" button.
6. **4b Review and close – confirm.** A dialog: "Close Rainy day savings?" with "Close account" (red, one tap) and "Keep account".
7. **5 Closed.** No back button. A check icon and "Rainy day savings is closing", with a congratulation (unresolved). Then the money and interest rows, "Rent to Green Lane Lettings: stops when the account closes" with the link to set it up again, "35 statements stay in the app" with a "View statements" link, and "Go to accounts".

## Applied

- **DEC-0313 (MUST):** "show the interest it includes on its own line". The €38.12 has its own row on screens 2, 4 and 5. It wins over DEC-0352 (SHOULD, "one total, no breakdown") and the brief's R2, because a MUST beats a SHOULD.
- **DEC-0338 (MUST):** "Confirm any action that removes saved data … in a dialog". Removing payees and closing the account both get a dialog (3b and 4b), and there is no undo message. It wins over DEC-0363 (SHOULD, undo message) and the brief's R3.
- **DEC-0350 (MUST):** "Use the destructive expression on an action that removes data or closes an account". "Remove 2 payees", "Remove payees" and "Close account" (screens 4 and 4b) are red. It wins over the brief's R7 (brand colour); AGENTS.md says the rules apply where they and the brief disagree. The "Close account" button on screen 1 only starts the flow, so it is outlined ink, not red.
- **DEC-0358:** close "with one tap on the confirm button of its dialog". No typed confirmation.
- **DEC-0326 (MUST):** the `account-closure` notice from `content/notices.md`, word for word and visible without a tap, before "Close account". This also covers the brief's R6.
- **DEC-0309:** cancel standing transfers on closure. Its justification also asks for "a shortcut to set each one up again", which is the "Set up this payment from Everyday" link. DEC-0327 (move the transfer instead) doesn't apply: its history says "It does not cover an account the customer closes".
- **DEC-0341:** keep documents for six years, so statements stay. DEC-0305 doesn't apply: its history says it is for card documents, and "the statements of a closed account stay in the app".
- **DEC-0319:** account numbers are masked on screen 1. Its history says "On that step the full number is shown" for the step where the customer checks where money goes, so screens 2 and 4 show the full number. That also fits DEC-0340 (full numbers), whose justification is still marked "pending". Screen 5, which could be screenshotted and shared, names the account without a number.
- **DEC-0312:** a back button on every step, none on Closed. **DEC-0323:** icon-buttons have accessible names ("Back", "Close").
- **DEC-0310:** every screen has a short navigation-bar title. **DEC-0314:** the main action sits at the bottom, full width. **DEC-0318:** every button label starts with a verb.
- **DEC-0303:** dates like "15 December", and "November 2026" for months. **DEC-0306:** accounts are named "Rainy day savings" and "Everyday current account".
- **DEC-0311:** payee names are shown as the customer entered them. **DEC-0353:** the outgoing €450.00 uses the money-out colour.
- **DEC-0321:** no label badges. **DEC-0343** (expressive card on the Closed screen) is not used: it expired on 2026-11-30.
- **Brief:** amounts with € and cents; the brief's warm-but-calm tone (a congratulation only on Closed); R4 archive as an option; R5 the transfer is shown with what happens to it.
- **docs/components.md:** one filled button per view, list-item rows with icons, and the modal-bottom-sheet for the dialogs.

## Conflicts

- **Closing date: DEC-0316 vs DEC-0345, both MUST.** DEC-0316 (legal) says close the account the day the customer asks. DEC-0345 (operations, risk) says keep it open until every payment has settled. €200.00 from Priya Shah is due on 10 December. I built the "wait until 10 December" version because it can't lose money, and marked it **Unresolved: closing date**. **Question:** should the account close today (8 December), or when the €200.00 arrives on 10 December?
- **Joint holder: DEC-0322 vs DEC-0360, both MUST.** DEC-0322 (legal) says close a joint account only when every holder agrees. DEC-0360 (legal, product) says the customer can close any account they hold alone, without the closure waiting on anyone else. I built the "ask Alex Moreau first" version and marked it **Unresolved: joint holder agreement**. **Question:** can one joint holder close Rainy day savings alone, or must Alex Moreau agree first?
- **Closed screen status** depends on both answers, so it is marked **Unresolved: closing status**. The brief's R8 wants it to say the account is closed; for now it says "is closing … on 10 December".
- The brief against MUST rules (R2, R3 and R7 against DEC-0313, DEC-0338 and DEC-0350) and the same-rank pairs DEC-0305/0341, DEC-0309/0327 and DEC-0319/0340 are settled by rank or by the decisions' own history files, as listed under Applied.

## Open

- I assumed the balance on screen 1 is €12,442.24: the final €12,480.36 minus the €38.12 interest. The brief doesn't give the current balance.
- If the account stays open until 10 December, €12,480.36 is no longer the final amount: it doesn't include the €200.00 or two more days of interest.
- How Alex Moreau is asked to agree, and what the customer sees while waiting, isn't specified anywhere.
- After payees are removed I show no message. A plain confirmation with no undo would fit DEC-0338, but no rule asks for one.
- The ticked payees on 3b are example data, not defaults: the checkbox docs say not to pre-select.
- The texts "kept for six years", "it will not go out on 15 December" and "Paid within two working days of closing" are my own wording, not approved copy. The last one restates part of the notice and may need checking.
- Not designed: analytics events, R9 (interest rules per market) and the dark theme.
- The audit fails at 81 as described at the top.

## Files

No repository files were written. All changes are in the Figma file, on page "1b850da3".