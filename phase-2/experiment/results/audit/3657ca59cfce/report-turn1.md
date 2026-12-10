I built 9 frames on a new page "a618bd66": the five screens in the brief plus four in-between states. They sit in a section called "Close a savings account". Every element is a library component instance; the only drawn shapes are the pink overlays. Three questions need a person to answer before this can ship. Each is marked on the canvas with a pink "Unresolved: …" overlay and a note beside it.

The design-system audit of Review and close scored 87 against a pass mark of 90. Every element there is a library component. The score fell short only because of the pink overlays (there is no pink token, so their colour is hard-coded) and because I turned off text truncation inside list rows so account numbers and longer lines show in full. I only audited that one screen.

## Screens
1. **Savings account** – header "Rainy day savings" with a back button. Shows the balance (€12,442.24), the joint holder Alex Moreau, the account number masked as •••• 6458, the rent transfer (€450.00 monthly, next on 15 December) and statements. At the bottom, a full-width outlined "Close account" button that starts the flow.
2. **Closing balance** – "You will receive €12,480.36". Below it, "Interest to date €38.12" on its own row, then "Paid to Everyday current account" with the full number GB29 HRBR 4012 7588 1234 07 and "within two working days". Button: "Continue".
3. **Tidy payees** – one line explaining the step is optional, then the five payees, each with a checkbox. Old gym membership and Corner Yoga are selected. Buttons: "Archive selected", "Remove selected" (red) and "Continue".
   - **3a. Confirm removal** – a bottom sheet: "Remove 2 payees?", names both payees, with "Remove payees" (red) and "Keep payees".
   - **3b. Archived** – a message "2 payees archived" with "Undo" (shown for 10 seconds).
4. **Review and close** (a longer, scrolling screen):
   - **Your money:** closing balance €12,480.36, interest included €38.12, and the payout account in full.
   - **What else happens:**
     - closes today, 8 December
     - €200.00 from Priya Shah on its way in, expected 10 December
     - joint account with Alex Moreau
     - the rent to Green Lane Lettings stops (€450.00 in the money-out colour), with a link to set it up again from the Everyday account
     - the 35 statements stay in the app
   - The account-closure legal notice, word for word.
   - A full-width red "Close account" button.
   - **4a. Confirm close** – a bottom sheet: "Close Rainy day savings?" with one-tap "Close account" (red) and "Keep account".
5. **Account closed** – no back button. A tick, "Rainy day savings is closed", a short thank-you, and four rows: the money on its way (within two working days), interest €38.12 on its own row, the rent transfer has stopped (with the set-up link), and statements kept for six years. Button: "Go to accounts".

## Applied
- **`AGENTS.md`:** the rules in `decisions/index.json` win over the brief.
- **Decision rules (`decisions/README.md`):** MUST beats SHOULD, and a rule only applies where its scope matches. Archived and expired rules are never applied.
- **DEC-0338 (MUST):** removing payees and closing the account are both confirmed in a dialog "that names what will be removed".
- **DEC-0363:** archiving keeps data, so it happens at once "with an undo message", shown for ten seconds.
- **DEC-0350 (MUST):** "Use the destructive expression on an action that removes data or closes an account." This applies to "Remove selected", "Remove payees" and "Close account".
- **DEC-0358:** the close is confirmed "with one tap on the confirm button of its dialog", with no typing.
- **DEC-0313 (MUST):** the interest is on its own line, with its amount, on screens 2, 4 and 5.
- **DEC-0309 and its history:** standing transfers are cancelled when an account closes, the customer is told which ones end and when, and is offered "a shortcut to set each one up again".
- **DEC-0341 and its history:** statements are kept in the app for six years.
- **DEC-0326 (MUST):** the `account-closure` notice from `content/notices.md` is shown word for word, before the close button. It also covers brief R6 (closing is final).
- **DEC-0319 history:** "On that step the full number is shown." The payout account appears in full on screens 2 and 4.
- **DEC-0353:** the €450.00 rent is shown in the money-out colour.
- **DEC-0303:** dates like "15 December" and months like "November 2026".
- **DEC-0306:** accounts by their customer-given names. **DEC-0311:** payee names as the customer entered them.
- **DEC-0310:** each screen has a short title. **DEC-0312:** a back button on every step and none after closing.
- **DEC-0314:** the main action is full width at the bottom. **DEC-0318:** button labels start with a verb.
- **DEC-0323:** icon-only buttons are named "Back", "Close", "Dismiss message" and "Undo archive". Checkboxes are named after their payee.
- **Brief:** amounts as "€1,250.00", plain warm wording, a calm tone on money screens, light theme. The iOS setting gives 44-point touch targets.

## Conflicts
Settled ones:
- **Payee removal:** brief R3 and DEC-0363 ask for removal with an undo message, but DEC-0338 (MUST) requires a dialog. I used the dialog; undo is kept only for archiving.
- **Close button colour:** brief R7 asks for the brand colour, but DEC-0350 (MUST) requires red. I used red.
- **Balance breakdown:** DEC-0352 asks for a single total, but DEC-0313 (MUST) requires interest on its own line. The total stays one clear figure with the interest row beside it.
- **Standing transfer:** DEC-0309 cancels it; DEC-0327 moves it. DEC-0327's history says it does not cover accounts the customer closes, so the transfer is cancelled.
- **Documents:** DEC-0305 removes them; DEC-0341 keeps them. DEC-0305's history says it covers card documents only and that statements stay, so statements are kept.
- **Expired rule:** DEC-0343 (the celebratory card on the closed screen) expired on 30 November 2026, so I didn't use it.
- **Payee names:** DEC-0342 (show the bank's name for a payee) only applies when a payee is added, which this flow doesn't do. DEC-0311 alone applies.

Marked unresolved:
- **Closing date (screen 4, row overlay):** DEC-0316 (MUST, legal) says close today; DEC-0345 (MUST, operations and risk) says wait until the €200.00 arriving on 10 December has settled.
- **Joint account (screen 4, row overlay):** DEC-0322 (MUST, legal) says every holder must agree; DEC-0360 (MUST, legal and product) says the customer can close alone without waiting on anyone. Both conflicts also affect the "is closed" headline on screen 5.
- **Account number on screen 1 (row overlay):** DEC-0319 (SHOULD, product and risk) says mask it; DEC-0340 (SHOULD, product, no justification written yet) says show it in full. I built it masked.

## Open
- **Questions for you:**
  - Should the account close on 8 December or on 10 December, once Priya Shah's payment has settled?
  - Does Alex Moreau need to agree before the account closes?
  - Should the account number on the account screen be masked or shown in full?
- **Assumptions I made:**
  - The balance on screen 1 (€12,442.24) is the final balance minus interest to date; the brief doesn't give it.
  - I assumed €12,480.36 doesn't include the incoming €200.00.
  - The confirm-close dialog (4a) carries no overlay of its own; its outcome depends on the same two closing questions.
  - "Go to accounts" is a button rather than a link.
  - There's no savings goal in the data, so the closed screen thanks the customer rather than celebrating a goal.
- **Not done:** the analytics events and R9 (interest worked out per market) don't change the screens, so they aren't shown.

## Files
I didn't write any files. The only changes are in Figma: the new page "a618bd66" and the section on it.