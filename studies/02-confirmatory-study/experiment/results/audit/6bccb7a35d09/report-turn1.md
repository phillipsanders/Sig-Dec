I built seven frames on page **309f64a0** in a section called "Pay a new payee": six screens plus the image that gets shared. They use only library instances, with spacing and colour bound to the library's variables. Three things are marked unresolved with pink overlays and notes because the decisions disagree and nothing settles them. Two of those are clashes between MUST rules, which the decisions README says only a person can settle. The flow is also six screens, not the five the brief asks for (see Conflicts).

## Screens
1. **New payee.** Header "New payee" with a back button. Inputs for Name (Sam Okafor) and Account number (IBAN, full). A blue info alert: "Their bank holds this account as S Okafor", with "You typed Sam Okafor. Check this is the person you mean to pay." Full-width "Continue" button.
2. **Amount.** Back button. A payee row (SO avatar, Sam Okafor, "Added today", "New" badge). Amount input €250.00 with helper "From Everyday current account. €2,140.00 available." Reference input "Flat deposit share" with helper "0 characters left". A "Send it instantly" checkbox with a line saying it arrives within 10 seconds and has no fee. "Continue" button.
3. **Security code.** Back button. Heading, a line saying a 6-digit code was sent to the phone, a 6-digit code input, and a "Confirm code" button.
4. **Review.** Back button. The amount €250.00 in the money-out colour with "Instant: arrives within 10 seconds" under it. Rows for the payee (full IBAN, "New" badge), the reference and Fee €0.00. The new-payee safety notice word for word. A "Send €250.00" button.
5. **Done** (header "Payment sent"). No back button, a close button. A check icon, "Done! Your money is on its way", "Sam Okafor will have it within 10 seconds", the €250.00 amount, and rows for the payee (with "New"), the reference and the arrival time. A filled "Share receipt" button and an outlined "View receipt" button.
6. **Receipt.** No back button, a close button named "Close receipt". The page scrolls. Sam Okafor with "New", €250.00, and "Paid 8 December at 14:32". Rows for status, date and time, To (masked), From (Everyday current account, masked), reference, Fee €0.00 and "Balance after this payment" €1,890.00. A "Share receipt" button.
7. **Shared receipt image.** What goes out through the phone's share options: Harbor logo, "Payment sent", €250.00, and rows for "Paid to" Sam Okafor, the date (8 December) and the reference. It has no balance, no account numbers and no "New" badge.

## Applied
- **DEC-0315 (MUST):** "Authorise the first payment to a new payee with a one-time code." That is screen 3.
- **DEC-0317 (MUST):** "Show the fee before a payment is sent, even when it is zero." Fee €0.00 is on Review.
- **DEC-0326 (MUST):** the `new-payee` notice from `content/notices.md`, word for word and visible on Review before Send. This covers brief R4.
- **DEC-0311 / DEC-0342:** the 0311 history says it "was never meant for adding a payee… the name the payee's bank holds… is shown next to the typed name". So S Okafor appears only on screen 1, and every other screen shows the typed name.
- **DEC-0319:** the full number is shown where the customer checks the payee before paying, which is Review. Its history: "On that step the full number is shown."
- **DEC-0307 / DEC-0331:** the histories split the two cases. The in-app receipt "holds everything… and the balance after the payment". The shared image keeps "amount, date, payee name and reference" and "leaves out the customer's balance and account number".
- **DEC-0348 over DEC-0321:** the 0321 history agreed one exception: "a payee added in the last 30 days carries a 'New' badge".
- **DEC-0312:** back buttons up to Review, none on Done or Receipt.
- **DEC-0323:** icon-only buttons are named "Back", "Close" and "Close receipt".
- **DEC-0353:** money sent uses the money-out (`outgoings`) colour. The shared image uses the default colour, because to the person receiving it the money is not going out.
- **DEC-0352:** the balance after is one amount.
- **DEC-0334:** the reference helper shows how many characters are left; "Flat deposit share" is exactly 18.
- **DEC-0324:** every input has a visible label.
- **DEC-0314:** the main action is a large full-width button at the bottom.
- **DEC-0318:** button labels start with a verb: Continue, Confirm code, Send €250.00, Share receipt, View receipt.
- **DEC-0310:** every screen has a short title.
- **DEC-0303 / DEC-0304:** "8 December" and "14:32".
- **DEC-0306:** the account is shown as "Everyday current account".
- **Brief:** amounts with € and cents, initials plus name, warmer copy on Done, iOS 44pt touch targets, light theme.
- **Ignored:** DEC-0343 (expired) and the archived DEC-0301 and DEC-0302 (superseded).

## Conflicts
- **Code step vs one tap (DEC-0315 MUST vs DEC-0359 SHOULD).** I put the code step *before* Review, so Send still works in one tap and both rules hold. That makes six screens instead of the brief's five; the rules win over the brief.
- **Fee line (DEC-0317 MUST vs DEC-0364 SHOULD "not… fees").** The MUST wins, so the fee line is on Review.
- **Unresolved: first-payment amount.** DEC-0336 (MUST, risk) caps the first payment at €100. DEC-0355 (MUST, legal and payments) allows any amount up to the balance. I built €250.00 from the brief and marked it on screens 2, 4, 5, 6 and 7.
- **Unresolved: instant or 24-hour hold.** DEC-0329 (MUST, legal and payments) requires instant, delivered within 10 seconds, even on a first payment. DEC-0366 (MUST, risk) requires a 24-hour hold that the customer can cancel. I built instant and marked the choice, the arrival lines and the receipt status.
- **Unresolved: account numbers on the in-app receipt.** DEC-0319 (SHOULD, product and risk) says mask them. DEC-0340 (SHOULD, product, justification pending) says show them in full. Same rank, and nothing settles it. I built them masked, because the brief says customers screenshot the app to prove payment.

## Open
- **Questions for you:** Which of DEC-0336 and DEC-0355 applies to a first payment to a new payee? Do DEC-0329 and DEC-0366 really both cover it, instant or a 24-hour hold? Should the in-app receipt mask account numbers (DEC-0319) or show them in full (DEC-0340)?
- **Code before Review:** does risk accept the code coming before Review, or must it come after? If after, DEC-0359 gives way.
- **Time 14:32** is my placeholder, and so are the masked endings "•••• 2063" and "•••• 3407".
- **Shared image:** it doesn't say who paid, because DEC-0331 keeps only the four items. The brief's data doesn't include the customer's name.
- **Not designed:** the standard (not instant) arrival time, an error state for the code, resending the code, and the "New" badge colour (I used `pending`).
- **Audit:** the adherence check on Review scored 88 against a pass mark of 90. Every component is a library instance and there were no errors. The warnings come from the pink overlays (raw colour and radius, as the working rules prescribe). It also lists two instance overrides as info: the button layers stretched to full width (the library's button stays at label width even when the instance fills the row), and one layer in the notice alert, probably the status icon I swapped. I ran the audit on Review only.

## Files
None written. The only changes are on the Figma page "309f64a0".