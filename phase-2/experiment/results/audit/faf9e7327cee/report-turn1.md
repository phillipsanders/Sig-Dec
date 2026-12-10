I built all five screens on a new page, **9d85a45c**, in "Banking example", using only library instances and variables. Three things are still open because the rules point two ways and nothing written settles them (see Conflicts). Two of those are clashes between MUST rules, which the decisions README says only a person can settle. Each one has a pink **"Unresolved: …"** overlay and a note beside the screen.

All five screens are in one section, "Pay a new payee — mobile". The screens are 390 wide and set to light theme, ground elevation and iOS sizing, so touch targets are 44pt. Main actions are large, full-width buttons with the ink colour, pinned to the bottom. After the build I tied all spacing in my own layout frames to spacing variables. The only raw values left are the overlays and notes, which are annotations, not part of the design.

## Screens
1. **New payee** – Header "New payee" with a back button. A heading and a short intro line. Two text fields with visible labels: Name ("Sam Okafor") and Account number (IBAN), shown in full. An information alert, "Name check": "The bank holds this account in the name S Okafor. Check this is the person you mean to pay." Button: **Add payee**.
2. **Amount** – Header "Amount" with a back button. A row for Sam Okafor: initials "SO", "Added today" and a **New** badge. Amount field showing €250.00, with helper text "€2,140.00 available in Everyday current account". Reference field showing "Flat deposit share", with helper text "0 characters left". A ticked checkbox, "Send it instantly", with "Sam gets the money within seconds. No fee." Button: **Review payment**.
3. **Review** – Header "Review" with a back button. "You're sending" and €250.00 in large type in the money-out colour. Rows for:
   - Payee: Sam Okafor, the full account number and a New badge
   - Reference
   - Speed
   - Fee: €0.00

   Below the rows: the full new-payee safety notice in a caution alert, then a 6-digit code input. Button: **Send €250.00**.
4. **Done** – Header "Payment sent" with a Close button and no back button. A success icon, "Money sent!", €250.00 and "Sam Okafor gets it within seconds…". Rows for To (with the New badge), Reference, Sent "8 December, 14:32" and Arrives. Buttons: **Share receipt** (main) and **View receipt** (outlined).
5. **Receipt** – Header "Receipt" with a Close button and no back button. €250.00, then rows for:
   - Date and time
   - Payee (with the New badge)
   - Payee account •••• 2063
   - Paid from: Everyday current account •••• 3407
   - Reference
   - Speed
   - Fee €0.00
   - Balance after payment €1,890.00

   Below the rows, "What Sam sees when you share" lists what the shared copy contains. Button: **Share receipt**.

## Applied
- **DEC-0315** (MUST) "Authorise the first payment to a new payee with a one-time code." The code is entered on the Review screen, above the send button. That also keeps **DEC-0359**, "one tap, with no step in between", and keeps the flow to five screens.
- **DEC-0317** (MUST) "Show the fee before a payment is sent, even when it is zero." Review shows "Fee €0.00".
- **DEC-0326** (MUST) and `content/notices.md#new-payee`: the notice appears word for word on Review, before sending. The brief's R4 ("short safety reminder") gives way to this.
- **DEC-0323** (MUST): icon-only buttons have accessible names: "Back" and "Close".
- **DEC-0324** (MUST): every field has a visible label.
- **DEC-0342** "show the name the payee's bank holds next to the name the customer typed". Its conflict with **DEC-0311** is settled by `history/DEC-0311.md`: that rule "was never meant for adding a payee". So "S Okafor" appears only on the New payee step, and everywhere else uses the name the customer typed (R1).
- **DEC-0348** (New badge in the payment flow and on the receipt). Its conflict with **DEC-0321** is settled by `history/DEC-0321.md` and `history/DEC-0348.md`: this is "the one label badge that stays".
- **DEC-0319** with `history/DEC-0319.md`: the full account number appears on the step where the customer checks the payee (New payee and Review). It is masked elsewhere, and the Amount and Done screens leave account numbers out.
- **DEC-0307** and **DEC-0331**, settled by their histories: the in-app receipt holds every detail, including fee and balance after. The shared copy holds only the amount, the date, the payee name and the reference.
- **DEC-0353**: amounts leaving the account use the money-out colour. **DEC-0352**: the balance after is one amount.
- **DEC-0312**: back button on steps 1–3, none on Done or Receipt. **DEC-0310**: every screen has a short title.
- **DEC-0314**: main action full width at the bottom. **DEC-0318**: button labels start with a verb.
- **DEC-0303** and **DEC-0304**: "8 December" (no year) and "14:32". **DEC-0306**: "Everyday current account".
- **DEC-0334**: the reference has an 18-character limit, so "Flat deposit share" shows "0 characters left".
- Brief: initials plus name for people, € with cents, a warmer Done screen, and sharing from the Done screen (R7). Amount layers are named with the spoken form, for example "two hundred and fifty euros".
- Not applied: **DEC-0343** (expired 30 November 2026) and the archived DEC-0301 and DEC-0302.

## Conflicts
- **DEC-0364 vs DEC-0317**: DEC-0364 says review shows only three rows, with no fees; DEC-0317 is a MUST. The fee line is shown because MUST outranks SHOULD.
- **Unresolved: first-payment amount limit.** DEC-0336 (MUST, signed by risk) says the first payment to a new payee is capped at €100. DEC-0355 (MUST, signed by legal and payments) says any amount up to the balance is allowed. I built €250.00 from the brief's data. The overlay is on the Amount screen, and the Review note marks the €250.00 on later screens as depending on this.
- **Unresolved: instant payment to a new payee.** DEC-0329 (MUST, signed by legal and payments) says instant must be offered and delivered within 10 seconds. DEC-0366 (MUST, signed by risk) says the first payment is held for 24 hours. I built instant, arriving within seconds. Overlays are on Amount, Review, Done and Receipt.
- **Unresolved: account numbers on the receipt.** DEC-0319 says masked; DEC-0340 says in full, and its justification is still pending. Both are SHOULD and nothing settles the in-app receipt. I built them masked.

## Open
- **Amount limit:** risk, legal and payments need to decide between DEC-0336 and DEC-0355. Does the €100 cap apply to this first payment?
- **Instant or hold:** legal, payments and risk need to decide between DEC-0329 and DEC-0366. If the hold wins, the instant option goes, and Done needs a "sends 9 December" line and a cancel action.
- **Receipt account numbers:** product and risk need to decide between DEC-0319 and DEC-0340 for the in-app receipt.
- **Assumed:** the time is 14:32 and the code expires after 5 minutes. The name check runs while the payee is being added. The account the money comes from isn't chosen in this flow; it is shown with its balance on the Amount screen.
- **Not shown in the design:** the share sheet itself, which is the phone's own; the 200% text-size layout; and the analytics events.

## Files
None. The only work is in Figma, on page "9d85a45c". No drafts were recorded because no one has answered these questions yet.