I've built the flow on the new page **1b63c516**. It has five screens plus three overlay states (two confirmations and an undo toast), all made from library instances and variables. Three conflicts are still open. Two of them are between MUST rules, so a person has to settle them. Each one has a pink "Unresolved: …" overlay with a note beside it. The adherence audit passed at 91/100 with no errors. Its warnings are the raw colours and text in the pink overlays, the notes and the section, plus mostly 1-layer overrides inside instances (mostly the icon picked in each row), which I didn't check one by one.

## Screens

Everything is in one section, "Close a savings account – mobile, light". Each screen is 390 wide, light theme, with a header navigation bar.

1. **1 Savings account** ("Rainy day savings"): back button, balance €12,442.24, rows for the account number (masked, •••• 6458, **unresolved**), "Joint with Alex Moreau", the rent standing transfer (€450.00 monthly, next on 15 December) and Statements (35). At the bottom, a full-width "Close account" button, outlined, in the destructive colour.
2. **2 Closing balance**: back button, "You will receive" €12,480.36 as one figure, a separate "Interest to date" row of €38.12, "Paid to" the Everyday current account with its full number, and a full-width "Continue".
3. **3 Tidy payees**: back button, a line saying the step is optional, the five payees with checkboxes (Old gym membership and Corner Yoga ticked), "Archive 2 payees" and "Remove 2 payees" buttons, and "Continue".
   - **3b Confirm removal**: bottom sheet "Remove 2 payees?" naming both payees, with "Remove 2 payees" (destructive) and "Keep payees", plus a named Close button.
   - **3c Archived, with undo**: the two payees are gone from the list, and a toast says "2 payees archived" with an "Undo" link.
4. **4 Review and close** (scrolls, 1060 tall): back button.
   - **Your money:** closing balance €12,480.36, interest included €38.12, and the Everyday current account with its full number.
   - **What else happens:**
     - Rent to Green Lane Lettings stops (set it up again before 15 December), with a link to set it up from the Everyday current account.
     - "Closes today, 8 December" and "€200.00 from Priya Shah, expected 10 December" (**unresolved**).
     - "Shared with Alex Moreau" (**unresolved**).
     - 35 statements stay for six years (January 2024 to November 2026).
   - **Before you close:** the account-closure notice, word for word, then a full-width "Close account" in the destructive colour.
   - **4b Confirm:** dialog "Close Rainy day savings?" with "Close account" (destructive, one tap) and "Keep account".
5. **5 Closed** ("Account closed"): no back button. A tick icon and "Rainy day savings is closed" (**unresolved**), then a line saying the payout of €12,480.36, including €38.12 interest, arrives within two working days. Rows for the 35 statements (kept six years) and for setting up the rent payment again, and "Go to Everyday current account".

## Applied

- **AGENTS.md:** "Where the brief and these rules disagree, the rules apply." Three brief requirements were overridden this way:
  - **R7 (brand-coloured close button):** replaced by DEC-0350 (MUST): "Use the destructive expression on an action that removes data or closes an account."
  - **R3 (bulk removal with an undo message):** replaced by DEC-0338 (MUST): "Confirm any action that removes saved data… in a dialog before it runs." This also beats DEC-0363 (SHOULD), because MUST wins over SHOULD (decisions/README.md).
  - **Single total:** DEC-0313 (MUST) "show the interest it includes on its own line" beats DEC-0352 (SHOULD) "one total, with no breakdown". The total is still one figure, and the interest has its own row.
- **DEC-0363:** "Let actions on items in a list take effect at once, with an undo message." I used this for archiving (R4), because archiving can be reversed and removes nothing.
- **DEC-0358:** "Confirm the closing of an account with one tap on the confirm button of its dialog."
- **DEC-0326:** the account-closure notice from `content/notices.md`, in full, shown before the close button. This also covers R6.
- **DEC-0309**, read with its history: standing transfers are cancelled when the account closes, the customer is told which end and when, and is "offered a shortcut to set each one up again".
- **DEC-0341**, read with DEC-0305's history: "the statements of a closed account stay in the app", for six years.
- **DEC-0319's history:** "On that step the full number is shown". I used the full payout account number on screens 2 and 4. DEC-0340 agrees there.
- **DEC-0312:** a back button on every step, and none on the Closed screen.
- **DEC-0310:** a short title naming each screen.
- **DEC-0314:** the main action sits at the bottom at full width (large button).
- **DEC-0318:** every button label starts with a verb ("Close account", "Remove 2 payees", "Keep payees" and so on).
- **DEC-0303:** dates are written "15 December", "8 December" and "January 2024 to November 2026".
- **DEC-0306:** accounts are named "Rainy day savings" and "Everyday current account".
- **DEC-0311:** payee names are shown as the customer entered them.
- **DEC-0323:** the icon-only buttons are named "Back" and "Close" (layer names).
- **DEC-0321:** no badges are used as labels.
- **DEC-0343 not applied:** it expired on 30 November 2026, so the Closed screen has no expressive card.
- **docs/components.md:** one filled button per view, ink for the main call to action, and checkboxes in the list-item trailing slot.

## Conflicts

**Settled by the history files:**
- **DEC-0305 vs DEC-0341 (documents):** DEC-0305 was written for card documents, and its history says statements stay. I kept the statements.
- **DEC-0309 vs DEC-0327 (standing transfers):** DEC-0327 "does not cover an account the customer closes". The transfer is cancelled, with a shortcut to set it up again.
- **DEC-0342:** it covers adding a payee, which isn't part of this flow, so it doesn't apply.

**Unresolved (pink overlay and note on the canvas):**
1. **Closing date vs payment on its way.** DEC-0316 (MUST, legal) says close on the day the customer asks. DEC-0345 (MUST, operations and risk) says keep the account open until every payment has settled, and €200.00 from Priya Shah is due on 10 December. I built "Closes today". **Question:** close today or on 10 December? If today, what happens to the €200.00?
2. **Joint account.** DEC-0322 (MUST, legal) says close a joint account only when every holder agrees. DEC-0360 (MUST, legal and product) says the customer closes it alone, with no wait on someone else. I built a flow that doesn't ask Alex Moreau. **Question:** must Alex Moreau agree first, and if so, what does the customer see?
3. **Account number on the account screen.** DEC-0319 (SHOULD, product and risk) says mask it. DEC-0340 (SHOULD, product, justification still pending) says show it in full. DEC-0319's history only settles the payout step. I built it masked. **Question:** masked or full on this screen?

The headline on the Closed screen is also marked, because it depends on questions 1 and 2.

## Open

- **Balance on screen 1:** I worked out €12,442.24 as the final balance minus interest to date. This isn't confirmed.
- **The €200.00 payment:** I don't know whether the final balance of €12,480.36 includes it.
- **No goal message:** I left out a "goal reached" celebration, because the data doesn't say a goal was reached and the money screens should stay calm.
- **Icon-button names:** the Back and Close buttons are named by layer only. The icon-button component has no label property.
- **Text scaling:** list-item meta lines are a single line and may cut off at 200% text size. This needs a check in build.
- **R9 (interest by market):** there's nothing to design for this.
- **No drafts recorded:** nobody has answered the questions yet, so I wrote nothing to `decisions/drafts/`.

## Files

I wrote no files in the repository. The only changes are in Figma: the new page "1b63c516" and everything on it.