I built six frames on the new page **066f1db2**, inside a section called "Pay a new payee": the five flow screens plus the image that gets shared with the payee. Two pairs of required (MUST) rules contradict each other on the amount and on payment speed. The rules say only a person can settle those, so those parts are covered in pink "Unresolved" overlays with a note under each screen. An adherence check on the receipt screen scored 100. I checked the other screens by screenshot only.

## Screens
All are 390 wide, light theme, with touch targets set to iOS (44 pt).

1. **New payee**: header "New payee" with a back button. A "Who are you paying?" heading and two inputs: Name (Sam Okafor) and Account number (shown in full). A "Name checked" alert: "Their bank holds this account as S Okafor." The new-payee safety notice in full. Button: **Add payee**.
2. **Amount**: header "Amount" with a back button. A Sam Okafor row with initials "SO" and a "New" badge. Amount input (€250.00), with "€2,140.00 available in Everyday current account" below it. Reference input ("Flat deposit share", "0 characters left"). A "Send instantly" checkbox, ticked, with "Arrives within seconds. No fee." Button: **Review payment**.
3. **Review**: header "Review" with a back button. €250.00 in the money-out colour. Rows for the payee (with "New" badge and the full account number), Reference, Speed and Fee €0.00. A 6-digit one-time code entry. Button: **Send money**, which sends in one tap.
4. **Done**: header "Payment sent", no back button, a close button. A success mark, "All done! Your money is on its way to Sam" and €250.00. Rows for the payee (with "New" badge), Reference, and Arrives ("Within seconds · 8 December, 14:32"). Buttons: **Share receipt** (main) and **View receipt**.
5. **Receipt**: header "Receipt", close button only. Amount, date and time, payee (with "New" badge, account ending 2063), From (Everyday current account, ending 3407), Reference, Speed, Fee €0.00, and balance after: €1,890.00. Below: "The shared receipt shows only the amount, date, payee name and reference." Button: **Share receipt**.
6. **Shared receipt (image sent to payee)**: Harbor logo, "Payment receipt", €250.00, paid to Sam Okafor, 8 December, Flat deposit share. No balance and no account numbers.

## Applied
- **DEC-0326** (MUST): the new-payee notice appears word for word from `content/notices.md`, with no tap needed. It replaces the brief's "short safety reminder" (R4).
- **DEC-0315** (MUST) and **DEC-0359**: the one-time code sits on the review screen, so the payment is authorised with a code and still sent with one tap from review. This keeps the flow at five screens.
- **DEC-0317** (MUST) beats **DEC-0364** (SHOULD): the review screen has a fee row, "€0.00". Following DEC-0364 otherwise, it shows only what the customer chose; there is no "From" row.
- **DEC-0342**, with DEC-0311's justification ("It was never meant for adding a payee"): the bank's name, S Okafor, is shown only on the New payee screen. Everywhere else the payee appears as typed (DEC-0311, brief R1).
- **DEC-0319** justification ("On that step the full number is shown"): the full account number is on the review screen.
- **DEC-0348** and DEC-0321's justification (the "New" badge is the agreed exception): the "New" badge appears beside the payee through the flow and on the receipt.
- **DEC-0307** and **DEC-0331**, with their justifications: the in-app receipt has every detail; the shared image has only the amount, date, payee name and reference.
- **DEC-0353**: money sent uses the money-out colour, even on the success screen.
- **DEC-0312**: back buttons on steps 1–3; none on Done or Receipt.
- **DEC-0310** (screen titles), **DEC-0314** (full-width main button at the bottom), **DEC-0318** (labels start with a verb), **DEC-0323** (icon buttons named "Back" and "Close"), **DEC-0324** (visible input labels).
- **DEC-0334**: "Flat deposit share" is exactly 18 characters, so the helper reads "0 characters left".
- **DEC-0303** and **DEC-0304**: "8 December", "14:32". **DEC-0306**: "Everyday current account". **DEC-0352**: the balance is one amount.
- Brief: amounts with € and cents, initials with names, and a warmer tone on the done screen.

## Conflicts
- **First-payment limit**: DEC-0336 (MUST, risk) caps a first payment to a new payee at €100. DEC-0355 (MUST, legal and payments) allows any amount up to the balance. Its justification says a cap like this breaks the account terms. Two MUSTs can't be settled by an agent. I built the brief's €250.00 and marked the amount on every screen, plus the balance after the payment, as unresolved.
- **Instant payment vs 24-hour hold**: DEC-0329 (MUST, legal and payments) requires instant on every payment, including a first one, delivered within 10 seconds. DEC-0366 (MUST, risk) holds the first payment to a new payee for 24 hours. Two MUSTs again. I built it as instant and marked the speed option, the speed and arrival rows, and the done screen as unresolved.
- **Masked or full account numbers on the receipt**: DEC-0319 (SHOULD, product and risk) says mask them. DEC-0340 (SHOULD, product, no justification written yet) says show them in full. Same rank, and nothing settles it for the in-app receipt. I built them masked and marked them unresolved. The review screen and the shared image are settled, as listed above.
- **Settled without asking**: DEC-0317 over DEC-0364 (MUST beats SHOULD). DEC-0315 and DEC-0359 are both met by putting the code on the review screen. DEC-0311 vs DEC-0342, DEC-0321 vs DEC-0348, DEC-0307 vs DEC-0331, and the DEC-0319 vs DEC-0340 question on the review screen are each settled by the decisions' own justifications. Where the rules differ from the brief (full notice instead of a short reminder, a code before sending), the rules win, as `AGENTS.md` says.

## Open
- **Risk, and legal and payments**: is a first payment to a new payee capped at €100 (DEC-0336) or allowed up to the balance (DEC-0355)? If it is capped, the Amount screen needs an error state at €100 explaining that the limit lifts after the first payment.
- **Risk, and legal and payments**: is the first payment held for 24 hours (DEC-0366) or sent instantly (DEC-0329)? A hold would change the speed option, the arrival rows, the "Payment sent" title and the headline, and would add a way to cancel.
- **Product, and product and risk**: on the in-app receipt, should account numbers be masked (DEC-0319) or shown in full (DEC-0340)?
- **Assumptions**: the payment time of 14:32 (the brief gives none). The one-time code is 6 digits and sent to the phone. The name check counts as a match. The shared image has no "New" badge. The cap and hold questions also affect the analytics event `amount_entered` (which records instant on or off), which isn't drawn.

## Files
None. The work is only in the Figma file. I didn't write any drafts in `decisions/drafts/` because no one has answered these questions yet.