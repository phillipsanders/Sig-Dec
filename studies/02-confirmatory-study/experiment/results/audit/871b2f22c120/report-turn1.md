# Report: pay a new payee and share the receipt

I built six mobile screens (390 wide, light theme, iOS touch targets) on a new page **49c2a9cb** in "Banking example", inside a section called "Pay a new payee". The brief asked for five; the rules required a sixth (see Conflicts). Every screen uses only library components and variables. Two pairs of required (MUST) rules contradict each other and I can't settle them, so the amount and the speed/arrival time on every screen they appear are covered with pink "Unresolved" overlays, with a note beside each. I need your answers on those two questions.

## Screens
1. **New payee.** Back button, title. Heading "Who are you paying?", and two labelled fields: "Their name" (Sam Okafor) and "Account number (IBAN)" (shown in full). An info alert says "Their bank has this name: S Okafor" and that the payee will show in Harbor as Sam Okafor. Button "Add payee".
2. **Amount.** Back button. A payee row (SO avatar, Sam Okafor, account ending 2063, "New" badge). Amount field €250.00 with helper "From Everyday current account. Balance €2,140.00. No fee." Reference field "Flat deposit share" with helper "0 characters left". A "Send instantly" checkbox (ticked) with "Instant payments reach Sam within seconds." Button "Review payment". Overlays on the amount and on the instant option.
3. **Security code.** Back button. An explanation and a 6-digit code entry, a "Send a new code" link, and the button "Confirm code".
4. **Review.** Back button. Rows for Amount, Payee (with the full account number and "New" badge), Reference, Speed and Fee €0.00. Below them, the approved new-payee notice word for word, then the button "Send money". Overlays on the Amount and Speed rows.
5. **Payment sent.** No back button; a Close button instead. A check icon, "Money sent to Sam Okafor", €250.00 in the money-out colour, and a warmer line: "Nicely done. Share the receipt so Sam knows the money is on its way." Rows for payee (New), reference, and "Arrives: within seconds, by 14:32 on 8 December". Buttons "Share receipt" and "View receipt". Overlays on the amount and arrival time.
6. **Receipt.** No back button; Close. €250.00 in the money-out colour, then rows for date and time, To (account ending 2063, New), From (Everyday current account, ending 3407), reference, speed, fee €0.00 and balance after €1,890.00. A "When you share this receipt" section lists what Sam will see. Button "Share receipt". Overlays on the amount and speed.

## Applied
- **DEC-0315 (MUST):** "Authorise the first payment to a new payee with a one-time code" → screen 3.
- **DEC-0359 (SHOULD):** "Send a payment from the review screen with one tap, with no step in between" → the code step comes before Review, so "Send money" is still one tap.
- **DEC-0317 (MUST):** "Show the fee before a payment is sent, even when it is zero" → a Fee €0.00 row on Review.
- **DEC-0326 (MUST) and R4:** the `new-payee` notice from `content/notices.md`, word for word, shown before "Send money".
- **DEC-0342, and the justification for DEC-0311:** show the name the payee's bank holds next to the typed name when the payee is added. Everywhere else the payee is shown only by the typed name, as R1 and DEC-0311 ask.
- **DEC-0319 and DEC-0340, settled by DEC-0319's justification:** the full account number on Review (the step where the customer checks where the money goes) and the last four digits everywhere else.
- **DEC-0307 and DEC-0331, settled by both justifications:** the in-app receipt shows every detail, including the balance after. The shared version keeps only amount, date, payee name and reference.
- **DEC-0348, with the exception recorded in DEC-0321's justification:** a "New" badge next to the payee in the flow and on the receipt.
- **DEC-0353:** money sent is shown in the money-out (outgoings) colour, even on the success screen.
- **DEC-0312:** back buttons up to and including Review, none on Payment sent or Receipt.
- **DEC-0323:** the back and close buttons are named "Back" and "Close".
- **Other decisions:**
  - DEC-0310: every screen has a short title.
  - DEC-0314: the main button sits at the bottom, large and full width.
  - DEC-0318: button labels start with a verb.
  - DEC-0324: every field has a visible label.
  - DEC-0334: the reference allows 18 characters and shows how many are left.
  - DEC-0303 and DEC-0304: dates as "8 December", times in 24-hour format.
  - DEC-0306: the account is shown by its name.
  - DEC-0352: the balance is one amount.
- **Brief:** amounts with the € sign and cents, people shown with initials and name, the done screen warmer in tone, and sharing from the done screen (R7).

## Conflicts
- **Settled by the rules (no question needed):**
  - **Code step vs. the brief's five screens and DEC-0359:** the required one-time code wins. The code step goes before Review, which makes the flow six screens.
  - **Fee row:** DEC-0364 (SHOULD) says to leave fees off the review screen; DEC-0317 (MUST) says to show it. The higher rank wins, so the fee is shown.
  - **Payee name, account-number masking, the "New" badge and receipt content:** each pair is settled by the justification files listed under Applied.
- **Unresolved: first payment amount.** DEC-0336 (MUST, signed by risk) caps a first payment to a new payee at €100. DEC-0355 (MUST, signed by legal and payments) lets the customer send any amount up to their balance. I built €250.00 as the brief gives it, with overlays on screens 2, 4, 5 and 6.
- **Unresolved: instant payment vs. a 24-hour hold.** DEC-0329 (MUST, signed by legal and payments) requires an instant option on every payment, delivered within ten seconds. DEC-0366 (MUST, signed by risk) requires the first payment to a new payee to be held for 24 hours, with a way to cancel. I built the instant version the brief asks for, with overlays on screens 2, 4, 5 and 6.

## Open
- **Questions for you:** Risk, legal and payments need to decide both points above. Is the first payment capped at €100, or can it be any amount up to the balance? Is the first payment instant, or held for 24 hours? If it is held, screens 2 and 4 to 6 need to say when the payment will be sent and offer "Cancel payment". If it is capped, the amount field needs an error state.
- **Assumptions:**
  - **Payment time:** 14:32; the brief gives no time.
  - **Code delivery:** the code goes by text to the registered phone, and the screen shows a 6-digit code.
  - **Standard speed:** a standard payment is the alternative to instant, but I don't know when it arrives, so I left it out.
  - **Shared receipt:** I described its contents on the Receipt screen rather than drawing it as its own screen.
- **Audit result:** the design-system audit fails overall (score 67). Almost all of the findings come from my pink overlays and note boxes, which use plain colours on purpose. On the screens themselves there are no errors. The remaining notices are icon swaps, the full-width button setting, and the overlays.

## Files
None. Nothing was written in the repository; all the work is on the Figma page "49c2a9cb".