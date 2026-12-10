I built the five screens on a new page, "bc2a14b5", plus a sixth frame showing the image the payee receives when the receipt is shared. Two of the rules contradict each other at MUST level and the rules say only a person can settle that. Those parts are covered with pink "Unresolved" overlays and need your answer.

The adherence audit found no errors and 100% component coverage: everything on the screens is a library instance. Its warnings come from the pink overlays and notes, which use raw colours on purpose, and from the section background. The rest are info-level notes about icon swaps, full-width buttons and renamed layers.

## Screens

All are 390 wide, light theme, with the iOS touch target (44 pt) set on every screen.

1. **New payee**: title "New payee" with a back button. "Who are you paying?", Name field (Sam Okafor), Account number field (full IBAN), and an information alert: "Their bank has this account as S Okafor. Check this is the person you mean to pay before you add them." Button: **Add payee**.
2. **Amount**: back button. Payee row (initials SO, Sam Okafor, "Account ending 2063", **New** badge). Amount field €250.00 with "No fee". Reference field "Flat deposit share" with "0 characters left". "How fast should it go?" with Instant (selected) and Standard. A From picker showing Everyday current account, "Balance €2,140.00". Button: **Review payment**.
3. **Review**: back button. "You are sending €250.00" in the money-out colour. Rows for To (Sam Okafor, full IBAN, New badge), Reference, Speed and Fee €0.00. The new-payee safety notice word for word, a 6-digit code field, and **Send €250.00**. This screen is taller (882) and scrolls.
4. **Done** ("Payment sent"): no back button; a close button named "Close: go to home". A check icon, "Your money is on its way", €250.00 in the money-out colour, "Sam Okafor will have it in seconds", and rows for To (with New badge), Reference and Arrives. Buttons: **Share receipt** and **View receipt**.
5. **Receipt**: no back button; a close button named "Close receipt". Sam Okafor with New badge, €250.00, and "Sent 8 December, 14:32". Rows for Amount, Fee, Sent, Speed and arrival, To (account ending 2063), From (Everyday current account, account ending 3407), Reference, and Balance after €1,890.00. A line saying what sharing sends and leaves out, then **Share receipt**.
6. **Shared receipt image** (not a screen; what Sam receives): Harbor logo, "Payment sent", €250.00, To Sam Okafor, the date and time, and the reference. No balance, no account numbers, no badge.

## Applied

- **AGENTS.md**: built only on the page "bc2a14b5" from library instances and variables; screen fills and spacing use `surface/background`, `surface/padding` and `surface/gap`.
- **DEC-0310**, "Give every screen a short title in the navigation bar": New payee, Amount, Review, Payment sent, Receipt.
- **DEC-0312**, "Show a back button … on every step of a flow until the action is done": back on screens 1–3, none on Done or Receipt (close only).
- **DEC-0314** (main action at the bottom, full width) and **DEC-0318** (labels start with a verb): Add payee, Review payment, Send €250.00, Share receipt, View receipt.
- **DEC-0315** (MUST), "Authorise the first payment to a new payee with a one-time code": code field on Review. **DEC-0359**, "Send … from the review screen with one tap, with no step in between": putting the code on the Review screen itself satisfies both and keeps the flow at five screens.
- **DEC-0317** (MUST), "Show the fee before a payment is sent, even when it is zero": "Fee €0.00" on Review.
- **DEC-0326** (MUST) with `content/notices.md` § new-payee: the notice appears in full on Review, before Send. This also covers the brief's R4.
- **DEC-0323**: icon-only buttons are named "Back", "Close: go to home" and "Close receipt".
- **DEC-0324**: every field has a visible label.
- **DEC-0334**: the reference allows 18 characters and the helper shows what's left. "Flat deposit share" is exactly 18, so it reads "0 characters left".
- **DEC-0353**, "Show money leaving an account in the outgoings expression": every €250.00 the customer sees uses it, including on Done. The shared image uses the default colour because, for Sam, it is money coming in.
- **DEC-0352**: the balance after is one figure. **DEC-0306**: "Everyday current account".
- **DEC-0303 / DEC-0304**: "8 December" with no year, and 24-hour time.
- **DEC-0348** with DEC-0321's justification: a "New" badge beside the payee in the flow and on the receipt.
- **DEC-0342** with DEC-0311's justification: the name the bank holds (S Okafor) appears next to the typed name only on New payee. Everywhere else it is "Sam Okafor", as the brief's R1 asks.
- **DEC-0319**'s justification: the full payee account number on New payee and Review (the steps where the customer checks it), masked to the last four digits elsewhere.
- **DEC-0307** and **DEC-0331**, each read with its justification: the in-app receipt shows every detail, and the shared image shows only amount, date, payee name and reference.
- **Brief**: the data, five screens, the done screen warmer than the rest, and amounts named in full for screen readers (e.g. "amount: 250 euros and 0 cents").

## Conflicts

**Settled by the decisions themselves:**
- **DEC-0315 (MUST) vs DEC-0359 (SHOULD)**: the code field sits on the Review screen, so both are met.
- **DEC-0317 (MUST) vs DEC-0364 (SHOULD, review shows only amount, payee and reference)**: MUST wins, so the fee row is shown.
- **DEC-0311 vs DEC-0342** (both SHOULD): DEC-0311's justification says it "was never meant for adding a payee", so the bank-held name appears on New payee only.
- **DEC-0319 vs DEC-0340** (both SHOULD): DEC-0319's justification says the full number is shown on the step where the customer checks it, so I masked it everywhere else.
- **DEC-0321 vs DEC-0348** (both SHOULD): DEC-0321's justification names the "New" badge as the agreed exception.
- **DEC-0307 vs DEC-0331** (both SHOULD): DEC-0307's history says it was written for the receipt kept in the app, and DEC-0331's lists what a shared image keeps. So there is a full receipt in the app and a minimal shared image.
- **Rules over brief**: R3 asks for amount, payee and reference only, but the fee row (DEC-0317) and the code field (DEC-0315) are added.

**Unresolved (pink overlays, with notes under each screen):**
- **Amount**: DEC-0336 (MUST, risk) limits the first payment to a new payee to €100. DEC-0355 (MUST, legal and payments) says any amount up to the balance, and its justification says a first-payment cap isn't in the account terms. I built the brief's €250.00. Overlays are on the amount field, the Review amount, the Send button, and the Done and Receipt amounts.
- **Speed and arrival**: DEC-0329 (MUST, legal and payments) says offer instant on every payment, including the first to a new payee, delivered within ten seconds. DEC-0366 (MUST, risk) says hold the first payment to a new payee for 24 hours, with a cancel option. I built Instant, "arrives in seconds". Overlays are on the speed choice, the Review speed row, the Done arrival text and row, and the Receipt arrival row.

## Open

- **Question for risk, legal and payments:** may the first payment to a new payee be €250.00, or must it stop at €100 (DEC-0336 vs DEC-0355)?
- **Question for risk, legal and payments:** is the first payment to a new payee instant, or held for 24 hours and cancellable (DEC-0329 vs DEC-0366)? If it is held, screens 2–5 change; the notes say how.
- Assumed a send time of 14:32; the brief gives none.
- Assumed the Standard option reads "arrives by 9 December" and that both speeds are free. The real arrival time should come from the payments service.
- DEC-0340 has no written justification yet, so it is unclear whether it wants full account numbers on the in-app receipt. I masked them there.
- The customer's own account isn't on Review, because DEC-0364 limits Review to what the customer chose. It is shown on Amount and on the receipt.
- The code screen's phone wording, the share sheet itself (the phone's own share options) and the analytics events are not drawn.

## Files

None. All the work is in the Figma file "Banking example", page "bc2a14b5", section "Pay a new payee". No drafts were written, because nothing has been answered yet.