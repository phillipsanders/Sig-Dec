I built the five screens on a new page, **d348299c**, inside the section "Pay a new payee". Two parts of the flow are still marked unresolved because two pairs of MUST rules contradict each other, and only a person can settle that. Everything is built from library component instances and variables. Screen 1 scored 100/100 on the design-system audit. On the whole section, every hardcoded-value warning came from the pink overlays, the notes and the section background, not the screens. Each screen frame uses the iOS touch-target mode (44 pt) and the light theme.

## Screens
1. **New payee** (title "New payee", back button): the heading "Who are you paying?", a short intro, a Name field (Sam Okafor) and an Account number (IBAN) field. Below them, a blue info box: "Their bank has this account as S Okafor", asking the customer to check it's the right person. A full-width "Continue" button.
2. **Amount** (back button): a row for Sam Okafor (initials SO, "Account ending 2063", **New** badge). A row for "Everyday current account" showing the balance €2,140.00 as one amount. The Amount field (€250.00, helper "No fee"), the Reference field (Flat deposit share, "0 characters left"), and a "Send instantly" checkbox with "Sam gets the money within seconds". A "Review payment" button.
3. **Review payment** (back button): "You are sending" €250.00 in the money-out colour. Rows for Sam Okafor (full IBAN, **New**), the reference, the speed, and Fee €0.00. The new-payee notice word for word, the security-code entry (6 digits), and "Send €250.00", which sends in one tap.
4. **Payment sent** (no back button; close button "Close and go to home"): a check mark, "Done! Sam is getting paid", €250.00, rows for Sam (**New**), the reference and "Arrives within seconds · Sent 8 December, 14:32". A line saying what the shared receipt shows. Buttons "Share receipt with Sam" and "View receipt".
5. **Receipt** (no back button; close button "Close receipt"): €250.00, then every detail: payee (account ending 2063, **New**), 8 December 14:32, paid from Everyday current account (ending 3407), reference, speed, Fee €0.00, balance after €1,890.00, and payee added 8 December. A "What Sam sees when you share" explanation and a "Share receipt with Sam" button.

## Applied
- **DEC-0326 (MUST)** "Show a legal notice word for word": I used the full `new-payee` notice from `content/notices.md` on the Review screen, before sending. It replaces the brief's "short safety reminder" (R4), because the rules win over the brief.
- **DEC-0315 (MUST)** "Authorise the first payment to a new payee with a one-time code": the code entry is on the Review screen.
- **DEC-0317 (MUST)** "Show the fee before a payment is sent, even when it is zero": "Fee €0.00" on Review.
- **DEC-0359 / R3** one tap from review: there is no screen between Review and Payment sent.
- **DEC-0312**: back buttons on screens 1–3, none on Payment sent or Receipt.
- **DEC-0310**: every screen has a short title.
- **DEC-0314**: the main action is full width at the bottom.
- **DEC-0318**: button labels start with a verb.
- **DEC-0323**: the icon buttons are named "Back", "Close and go to home" and "Close receipt".
- **DEC-0324**: every field has a visible label.
- **DEC-0334**: the reference allows 18 characters and shows "0 characters left".
- **DEC-0303 / DEC-0304**: "8 December" with no year, and 24-hour times.
- **DEC-0306**: the account is shown as "Everyday current account".
- **DEC-0352**: the balance is shown as one amount.
- **DEC-0353**: €250.00 uses the money-out colour on Review, Payment sent and Receipt.
- **DEC-0348**: a "New" badge beside the payee in the flow and on the receipt.
- **DEC-0319 (with its history)**: account numbers are masked to the last four digits everywhere except Review, which shows the full payee number.
- **DEC-0311 + DEC-0342 (with DEC-0311's history)**: the name the payee's bank holds (S Okafor) appears on the New payee screen; everywhere else Sam is shown as typed (R1).
- **DEC-0307 + DEC-0331 (with their histories)**: the in-app receipt shows every detail. What gets shared is only the amount, date, payee name and reference.
- **Brief**: amounts as €250.00, people as initials and name, a warmer Done screen, 44 pt touch targets, light theme.

## Conflicts
- **Settled by the decision histories:**
  - Fee: DEC-0317 (MUST) beats DEC-0364 (SHOULD, "only three rows").
  - Code step vs one tap: DEC-0315 (MUST) beats DEC-0359 (SHOULD). Putting the code on the Review screen satisfies both.
  - "New" badge: DEC-0321's history names it as the one agreed exception.
  - Bank-held name: DEC-0311's history says it was never meant for adding a payee.
  - Masked vs full numbers (DEC-0319 vs DEC-0340): DEC-0319's history says to show the full number on the step where the customer checks.
  - Every detail vs share as little as possible (DEC-0307 vs DEC-0331): both histories split the in-app receipt from the shared one.
- **Unresolved – first-payment limit:** DEC-0336 (MUST, risk) says cap the first payment to a new payee at €100. DEC-0355 (MUST, legal and payments) says allow any amount up to the balance. I built €250.00, as the brief and DEC-0355 have it, and marked it with a pink overlay plus a note beside it.
- **Unresolved – instant vs 24-hour hold:** DEC-0329 (MUST, legal and payments) says offer instant on every payment, including the first to a new payee. DEC-0366 (MUST, risk) says hold that first payment for 24 hours. I built instant and put pink overlays on the speed choice, the speed rows, the Done heading, the arrival row and the receipt date.

## Open
- **Question for risk, legal and payments:** can the first payment to a new payee be more than €100? If not, the Amount field needs its error state and every amount after it changes.
- **Question for risk, legal and payments:** is the first payment to a new payee held for 24 hours, or sent instantly when the customer picks instant? If it's held, screens 2–5 need a send time and a "Cancel payment" action.
- **Assumed:**
  - The payment time, 14:32 (the brief gives none).
  - The standard (non-instant) speed's timing isn't shown, because the brief gives none.
  - The "New" badge is left off the shared receipt.
  - Screen-reader wording for amounts ("250 euros") is noted in the layer names only.
  - Review and Receipt are slightly taller than 844 pt and scroll.
  - The share sheet itself (the phone's own share options) and the analytics events aren't drawn.
- **Check:** whether masking account numbers on the in-app receipt is what DEC-0340 intended. I read DEC-0319's history as covering it.

## Files
I wrote no files in the repository; the only changes are in Figma. I didn't add the two answers as drafts in `decisions/drafts/`, because there's no answer yet to record.