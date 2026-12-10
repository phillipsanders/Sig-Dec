I've designed the flow on the new page **07a8c7f2**, in a section called "Pay a new payee". It has six mobile screens (390 × 844), not the five the brief aimed for, because a rule requires a one-time code step. Three pairs of rules contradict each other and I couldn't settle them, so the affected elements have pink "Unresolved" overlays with notes beside them. Every element is a library component, and the audit found no look-alikes or hand-drawn parts. The only raw colours and values are on the pink overlays and notes.

## Screens

1. **New payee** – back button and the title "New payee". A heading, a short intro, and Name ("Sam Okafor") and Account number fields. Below them, a row for Sam Okafor (initials SO, "New" badge) showing "Name at their bank: S Okafor". A full-width "Continue" button.
2. **Amount** – back button. A row for Sam Okafor ("Account ending 2063", "New"). Fields for Amount (€250.00, helper "No fee"), From (Everyday current account, "Account ending 3407 · €2,140.00 available") and Reference ("Flat deposit share", "0 characters left"). Under "How fast", a choice of "Instant: arrives in seconds" (selected) or "Standard". "Continue".
3. **Security code** – back button. A heading and explanation, a 6-digit code entry, a "Send a new code" button and a "Confirm code" button.
4. **Review** – back button. "You are sending" with €250.00 in the money-out colour. Rows for Sam Okafor with the full account number and "New" badge, the reference, Instant ("Arrives in seconds") and "Fee €0.00". The safety notice, word for word. A "Send money" button.
5. **Done** ("Payment sent") – no back button; a close button instead. A success mark, "Done! Sam is paid", €250.00 in the money-out colour. Rows for the payee ("New"), the reference, and "Arrived 8 December, 14:32 · Sent instantly". Buttons "Share receipt" (main) and "View receipt".
6. **Receipt** – no back button; a close button. "Paid to Sam Okafor" and €250.00. Rows for: To (account ending 2063, "New"), payee added 8 December, From (Everyday current account, ending 3407), 8 December 14:32, reference, Instant, fee €0.00, balance after €1,890.00. A card "What Sam will see" shows the shared version (amount, date, name, reference). A "Share receipt" button.

## Applied

- **DEC-0315** (MUST, risk): "Authorise the first payment to a new payee with a one-time code." This beats DEC-0359 (SHOULD, "no step in between"). I put the code step *before* Review, so sending is still one tap from Review, which keeps R3 and DEC-0359 intact.
- **DEC-0317** (MUST): "Show the fee before a payment is sent, even when it is zero." "Fee €0.00" is on Review. This beats DEC-0364 (SHOULD, only three rows).
- **DEC-0364**: Review shows only what the customer chose, plus the required fee row. It has no "From" row.
- **DEC-0326** (MUST): the `new-payee` notice from `content/notices.md` appears word for word and in full on Review, before the send button. This also covers R4.
- **DEC-0342**, made possible by DEC-0311's justification (`history/DEC-0311.md`): "It was never meant for adding a payee… it is shown next to the typed name." The bank's name, S Okafor, appears only on New payee. Everywhere else the payee is "Sam Okafor", as typed (R1).
- **DEC-0319**, with its justification: "On that step [checking where money goes] the full number is shown." The full number is on Review; other screens show the last four digits (see Conflicts).
- **DEC-0307 and DEC-0331**, settled by their justifications: the receipt in the app holds every detail, including the balance after (R6). The shared receipt holds only "amount, date, payee name and reference".
- **DEC-0348**, settled by DEC-0321's justification ("One exception was agreed… a 'New' badge"): the "New" badge sits beside the payee in the flow and on the receipt.
- **DEC-0353**: "Show money leaving an account in the outgoings expression… even when the payment succeeded." All amounts use it. The success mark uses the brand colour, not the green income colour.
- **DEC-0312**: back button on steps 1–4; none on Done or Receipt, which get a close button.
- **DEC-0323**: the icon-only buttons are named "Back" and "Close".
- **DEC-0310**: each screen has a short title in the navigation bar.
- **DEC-0314** and the button docs: the main action is a large, full-width button at the bottom, in ink. There is one filled button per screen.
- **DEC-0318**: every button starts with a verb ("Continue", "Confirm code", "Send money", "Share receipt", "View receipt", "Send a new code").
- **DEC-0324**: every field has its label filled in.
- **DEC-0334**: "Flat deposit share" is 18 characters, so the helper reads "0 characters left".
- **DEC-0303 and DEC-0304**: dates are "8 December" with no year, times are 24-hour.
- **DEC-0306**: the account is shown as "Everyday current account".
- **DEC-0352**: the balance is one total.
- **Brief**: amounts as €250.00; people shown as initials plus name; a warmer headline on Done; touch targets set for iOS (44 pt) on every screen frame.
- **Not applied**:
  - **DEC-0332** (a celebratory expressive card on the payment Done screen) expired on 30 November 2026 and is archived, so Done has no expressive card.
  - **DEC-0343** has also expired and is out of scope.

## Conflicts

- **€100 first-payment cap**: DEC-0336 (MUST, risk) says first payments to a new payee are capped at €100. DEC-0355 (MUST, legal and payments) says the customer can send any amount up to their balance; its justification says a first-payment cap breaches the account terms. **Two MUST rules contradict each other, so I can't settle it.** I built €250.00 as in the brief and marked it unresolved on Amount and Review.
- **Instant vs a 24-hour hold**: DEC-0329 (MUST, legal and payments) says instant must be offered on every payment, including the first to a new payee. DEC-0366 (MUST, risk) says the first payment to a new payee is held for 24 hours. **Again two MUST rules, so this can't be settled.** I built it as instant and marked it unresolved on Amount, Review, Done and Receipt. The note says what the screens would show if the hold applies.
- **Masked or full account numbers**: DEC-0319 (SHOULD, product and risk) says mask them. DEC-0340 (SHOULD, product, with no justification written yet) says show them in full. DEC-0319's justification settles Review (full number). On Amount, Done and Receipt it's the same rank with nothing to decide it. I built them masked and marked them unresolved.
- **The brief's five screens vs the code step**: the rules apply over the brief, so the flow has six screens.
- **Settled by the decisions' own justifications**: payee name (0311 vs 0342), receipt contents vs sharing (0307 vs 0331), and the "New" badge (0321 vs 0348).
- **Settled by rank**: the fee row (0317 over 0364) and the code step (0315 over 0359).

## Open

Questions to ask:
1. **For risk, legal and payments**: is the first payment to a new payee capped at €100?
2. **For legal, payments and risk**: is the first payment to a new payee instant, or held for 24 hours?
3. **For product and risk**: masked or full account numbers on Amount, Done and the in-app Receipt?

Things I assumed:
- The payment time, 14:32, since the brief gives none.
- A 6-digit code; the code screen's text and the "Send a new code" button.
- "Standard" has no arrival time, because the brief and the rules give none.
- The "New" badge colour is "pending" (caution), since the badge is meant as a warning.
- The share action opens the phone's own share options with the reduced receipt.
- Screen-reader text for amounts is only hinted in layer names ("read as: 250 euros"); it isn't specified properly.
- The 200% text scaling isn't mocked up.

Audit notes:
- The accessibility check flagged four skipped heading levels on button labels and a card title. These look like false alarms.
- The design-system audit lists small layout and icon changes inside components as notes (info only).

## Files

None. I wrote nothing to the repo. No draft decision was recorded because nobody has answered the questions yet.