I've built the flow on a new page **d01f628f** in "Banking example", inside a section called "Pay a new payee". It has six mobile screens (390 × 844, light theme, iOS touch targets), not the five in the brief, because one rule requires a code step (see Conflicts). Every screen is built from library instances and variables. The adherence check scored 100 on a screen with no overlays (Security code). The checks on the other screens flag only my pink overlays and notes, which are plain annotations, plus 17 info-level style overrides I didn't look into.

Four rule clashes are still open, and each one is covered by a pink "Unresolved" overlay with a note beside it. Two of them set two MUST rules against each other, so I'm not allowed to settle them. They change the payment itself, so the flow can't ship until someone answers them (questions under Open).

## Screens
1. **New payee** (back button). Heading "Who are you paying?" with one short line. Name input "Sam Okafor" and Account number input "GB71 MRLN 2093 4417 5520 63". A blue info box saying the payee's bank holds the account as "S Okafor" (**Unresolved**). Full-width "Continue" button.
2. **Amount** (back). Payee row: initials SO, "Sam Okafor", "Added today", "New" badge (**Unresolved**). "From" picker set to "Everyday current account" with "€2,140.00 available". Amount input "€250.00" with "No fee" (**Unresolved**). Reference input "Flat deposit share" with "0 characters left". A checked "Send instantly" box with "The money arrives in seconds. There is no fee." (**Unresolved**). "Continue".
3. **Security code** (back). "Check it is you", why the code is needed, a 6-digit code entry with two digits typed, a "Send a new code" button and "Confirm code".
4. **Review** (back). "You are sending €250.00" in the money-out colour (**Unresolved**). Rows: To Sam Okafor with "New" badge (**Unresolved**), Reference, Fee €0.00. The new-payee notice in full in a caution box. "Send €250.00" button.
5. **Payment sent** (no back button, close in the header). Success tick, "Money sent. Nice one!", "Your payment to Sam Okafor is on its way.", €250.00 (**Unresolved**). Rows: To (with "New" badge, **Unresolved**), Reference, Arrives "Within seconds · 8 December, 14:32" (**Unresolved**). "Share receipt" (main button) and "View receipt".
6. **Receipt** (no back button, close). "You sent €250.00" (**Unresolved**). Rows:
   - To Sam Okafor with "New" badge (**Unresolved**)
   - Their account "•••• 2063" (**Unresolved**)
   - Reference
   - Sent "8 December, 14:32"
   - Speed "Instant · arrived within seconds" (**Unresolved**)
   - Fee €0.00
   - From "Everyday current account · •••• 3407" (**Unresolved**)
   - Balance after "€1,890.00" (**Unresolved**)

   Then a "Share receipt" button.

## Applied
- **AGENTS.md:** built only on the new page, from library instances and variables; pink "Unresolved: …" overlays with notes where sources disagree.
- **DEC-0315 (MUST, risk):** "Authorise the first payment to a new payee with a one-time code" → screen 3.
- **DEC-0359 (SHOULD):** "Send a payment from the review screen with one tap, with no step in between" → the code step comes before Review, and the button on Review sends.
- **DEC-0317 (MUST):** "Show the fee before a payment is sent, even when it is zero" → "Fee €0.00" on Review.
- **DEC-0326 (MUST) and content/notices.md `new-payee`:** the notice is word for word and visible on Review before sending. This also covers brief R4.
- **DEC-0353:** money sent is shown in the money-out colour, even on the success screen.
- **DEC-0352:** the balance after is one total.
- **DEC-0312:** back button on each step; none on Payment sent or Receipt.
- **DEC-0310:** every screen has a short title in the top bar.
- **DEC-0314 and the button docs:** main button full width at the bottom.
- **DEC-0318:** button labels start with a verb ("Send €250.00", "Share receipt", "Confirm code").
- **DEC-0323:** icon-only buttons are named "Back" and "Close".
- **DEC-0324:** every input has a visible label.
- **DEC-0334:** "Let a payment reference run to 18 characters, and show how many are left" → "0 characters left".
- **DEC-0303 and DEC-0304:** "8 December" with no year, 24-hour times.
- **DEC-0306:** the account is shown as "Everyday current account".
- **DEC-0307 and brief R6:** the receipt shows every detail.
- **Brief:** "€250.00" amount format; people shown with initials and name; R7 share from the Payment sent screen; a warmer tone on that screen.
- **Docs:** the ink colour for main buttons; caution colour and warning icon for the notice box.

## Conflicts
- **Brief "five screens" and R3 vs DEC-0315 (MUST).** The rules win, so I added the code step and the flow has six screens.
- **DEC-0317 (MUST, fee line) vs DEC-0364 (SHOULD, only amount, payee and reference).** MUST wins, so the fee line is on Review.
- **Brief "warmer" success screen vs DEC-0353.** The rule wins: the amount stays in the money-out colour, and the warmth comes from the wording.
- **DEC-0336 (MUST, risk: €100 first-payment limit) vs DEC-0355 (MUST, legal and payments: any amount up to the balance).** Two MUSTs, so I can't settle it. I built €250.00 from the brief and marked it on screens 2, 4, 5 and 6.
- **DEC-0366 (MUST, risk: hold for 24 hours) vs DEC-0329 (MUST, legal and payments: instant within ten seconds, including to new payees).** Two MUSTs. I built the instant option and marked "Send instantly", "Arrives" and "Speed".
- **DEC-0342 (SHOULD, product: show the bank's name for the payee) vs DEC-0311 (SHOULD, privacy: show only the name the customer typed).** I built the "S Okafor" box and marked it.
- **DEC-0348 (SHOULD, risk: "New" badge) vs DEC-0321 (SHOULD, design system: badges only for counts and amounts).** I built the badge and marked it on screens 2, 4, 5 and 6.
- **DEC-0319 (SHOULD, product and risk: hide all but the last four digits) vs DEC-0340 (SHOULD, product: show numbers in full).** I masked the numbers on the receipt and marked them. DEC-0331 leans towards masking, but no rule decides between the two.
- **DEC-0307 (SHOULD, every detail on a receipt, including when shared) vs DEC-0331 (SHOULD, risk: reveal as little as possible on anything shared).** I showed the From account and balance after on the receipt and marked both rows.

## Open
- **Amount limit:** does the €100 limit (DEC-0336, risk) or "any amount up to the balance" (DEC-0355, legal and payments) apply to a first payment to a new payee?
- **Speed:** does the 24-hour hold (DEC-0366, risk) or instant for every payment (DEC-0329, legal and payments) apply? If it's the hold, screens 2, 5 and 6 need "Sent on 9 December at 14:32" and a way to cancel.
- **Payee name:** should the screens show the name the payee's bank holds (DEC-0342, product) or only the name the customer typed (DEC-0311, privacy)?
- **"New" badge:** is it allowed (DEC-0348, risk) or ruled out (DEC-0321, design system)?
- **Account numbers:** masked (DEC-0319, product and risk) or in full (DEC-0340, product)?
- **Shared receipt:** should it include the balance after and the From account (DEC-0307, product and operations) or hide them (DEC-0331, risk)?
- **Assumptions I made:**
  - The payment time 14:32 (the brief gives no time).
  - The code length of 6, the two digits shown as typed, and the "Send a new code" action.
  - A checkbox for the instant choice, ticked on.
  - No receipt or transaction ID, because the brief gives none.
  - The From account shown as a picker.
  - The "Close" button on the last two screens.
- **Not designed:** error states, the share sheet (it uses the phone's own share options), dark theme, 200% text scaling, and screen-reader names for amounts. Analytics events are not annotated.

## Files
- No files written in the repository. No drafts in `decisions/drafts/`, because no one has answered the questions yet.
- In Figma: page `d01f628f` with the section "Pay a new payee", holding the six screens, the overlays and the notes. I also saved my build script in the Figma plugin's local storage (key `H`); it is not in the design file.