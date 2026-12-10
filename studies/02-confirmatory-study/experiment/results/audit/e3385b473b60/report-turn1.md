I've built the flow on a new page, **99a1967e**, in "Banking example". It's five screens plus an image of the receipt the payee receives. Two places stay marked as unresolved: the amount, and instant payment to a new payee. In each case two MUST rules disagree, and an agent may not settle that. I built the brief's version of both, covered them with pink overlays and put notes beside them.

The design-system audit found no errors, and every UI element is a library instance. Its 44 warnings are all on my annotation layers (the pink overlays, the notes and the section background), which aren't part of the design. Each screen sets the iOS touch-target mode (44 pt) and the light theme.

## Screens
1. **New payee**: navigation bar "New payee" with a Back button. A short heading and intro, then inputs for Name ("Sam Okafor") and Account number (shown in full). An informative alert says the payee's bank holds the account as "S Okafor", next to what the customer typed. Main button "Continue".
2. **Amount**: Back button. A payee row (initials "SO", Sam Okafor, account ending 2063, "New" badge). Amount input showing €250.00, with "€2,140.00 available in Everyday current account" below. Reference input "Flat deposit share" with "0 characters left". A choice of Instant (selected) or Standard. Main button "Review payment".
3. **Review**: Back button. €250.00 in the outgoings colour, then rows for the payee (account number in full, "New" badge), the amount ("sent instantly"), the reference and "Fee €0.00". Below them, the new-payee notice word for word, a 6-digit one-time code input, and the main button "Send €250.00".
4. **Payment sent**: no Back button, only Close. A success icon, "Done! Your money is on its way", €250.00 in outgoings, SO "to Sam Okafor" with the "New" badge, and rows for the reference and the arrival time. Main button "Share receipt", second button "View receipt".
5. **Receipt**: no Back button, Close only (named "Close receipt"). €250.00, then rows for To (ending 2063, "New"), From (Everyday current account, ending 3407), reference, "8 December, 14:32", speed, "Fee €0.00" and "Balance after this payment €1,890.00". Main button "Share receipt", with a line explaining what sharing shows.
6. **Shared receipt image** (the extra frame: what goes out through the phone's share options): Harbor logo, "Payment receipt", amount, payee name, date and reference. No balance and no account numbers.

## Applied
- **DEC-0315** (MUST, one-time code before the first payment to a new payee) overrides **DEC-0359** (SHOULD, one tap from review to sent). I put the code input on the Review screen itself, so the send button still sends in one tap with no extra screen.
- **DEC-0317** (MUST) "Show the fee before a payment is sent, even when it is zero" overrides **DEC-0364** (SHOULD, only three rows on review), so Review shows "Fee €0.00".
- **DEC-0319** (show account numbers masked) and **DEC-0340** (show them in full) are settled by DEC-0319's history file: masking "was never meant for the step where a customer checks where their money will go… On that step the full number is shown." So the number is in full on New payee and Review, and shows only the last four digits on Amount and Receipt.
- **DEC-0311** (show a name only as the customer entered it) and **DEC-0342** (show the bank-held name too) are settled by DEC-0311's history file: "It was never meant for adding a payee." So "S Okafor" appears only on the New payee screen, and the payee is "Sam Okafor" everywhere else (also the brief's R1).
- **DEC-0307** (every detail on a receipt) and **DEC-0331** (reveal as little as possible on anything shared) are settled by their history files. The in-app receipt holds everything, including the balance after (also R6). The shared image keeps only "amount, date, payee name and reference."
- **DEC-0348** puts the "New" badge on the payee in the flow and on the receipt. **DEC-0321** (badges only for counts and amounts) allows this: its history names it as "One exception… a payee added in the last 30 days carries a 'New' badge."
- **DEC-0326** with `content/notices.md` "new-payee": the notice is shown in full, word for word, on the Review screen before Send. This covers R4.
- **DEC-0312**: Back button on every step, none on Payment sent or Receipt.
- **DEC-0353**: the amount sent uses the outgoings colour, even on the success screen.
- **DEC-0310**: every screen has a short title. **DEC-0314**: the main action is full width at the bottom. **DEC-0318**: button labels start with a verb.
- **DEC-0303 / DEC-0304**: dates as "8 December" with no year, times in 24-hour format.
- **DEC-0306**: "Everyday current account". **DEC-0334**: the reference has "0 characters left" ("Flat deposit share" is 18 characters).
- **DEC-0324**: every input has a visible label. **DEC-0323**: the icon buttons are named "Back", "Close" and "Close receipt".
- From the brief and `docs/components.md`: initials plus name for people, amounts in euros with cents, the ink colour for main actions, and amount layers named "screen reader: 250 euros".

## Conflicts
- **Amount (unresolved).** DEC-0336 (MUST, signed by risk) limits the first payment to a new payee to €100. DEC-0355 (MUST, signed by legal and payments) says the customer can send any amount up to their available balance, and its history says a first-payment cap breaches the account terms. I built €250.00 with no cap and marked it on screens 2–6.
- **Instant payment to a new payee (unresolved).** DEC-0329 (MUST, signed by legal and payments) says instant must be offered on the first payment to a new payee and arrive within ten seconds. DEC-0366 (MUST, signed by risk) says the first payment must be held for 24 hours. I built instant as offered, arriving within seconds, and marked it on screens 2–5.
- The other disagreements were settled as listed under Applied: rank decided the code and fee questions, and the history files decided account numbers, payee names, the receipt and the badge.

## Open
- **Question for risk, legal and payments:** may the first payment to a new payee be over €100 (DEC-0336 or DEC-0355)?
- **Question for risk, legal and payments:** is that first payment instant within ten seconds, or held for 24 hours (DEC-0329 or DEC-0366)? If it's held, the arrival wording, the speed choice and a way to cancel during the hold all change.
- **Assumed:** the payment time, 14:32 (the brief gives no time).
- **Assumed:** a standard payment arrives by 9 December.
- **Assumed:** the code is 6 digits and the message says "we sent to your phone".
- **Assumed:** the success icon uses the income (green) colour. No rule covers it.
- **Library gaps:** there's no switch component, so instant is a choice between two radio buttons. The icon button has no accessible-name property, so the names are only on the layers.
- **Not covered:** the Standard option has no unresolved marking of its own, and I haven't built dark-theme or error states.

## Files
None written. Everything I made is in Figma: page "99a1967e", section "Pay a new payee — mobile (light)". I didn't save drafts in `decisions/drafts/`, because a draft records a person's answer and the two questions above haven't been answered yet.