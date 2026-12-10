I built all five screens on the new page **ed3bdc7b**, inside a section called "Pay a new payee". Three things are still open: two pairs of MUST rules contradict each other, and a pair of SHOULD rules disagrees about account numbers. I built my best version of each, covered it with a pink "Unresolved: …" overlay and put a note beside each screen. They need decisions from you (see Conflicts).

Every element on the screens is a library component, and frame spacing and background are bound to variables. The audit found no errors and every element is a component. It scored 79 out of 90, a fail. Most of the lost points come from the pink overlays and notes, which are deliberately unstyled, and the section background. The rest are small layout overrides on components, such as stretching buttons to full width. I set the screens to the iOS mode, which gives 44pt touch targets.

## Screens

1. **New payee** (back button). Heading "Who are you paying?". Fields for Name ("Sam Okafor") and Account number ("GB71 MRLN 2093 4417 5520 63"). A "Name check" row shows SO and Sam Okafor, then "Name at their bank: S Okafor", with a "New" badge. Explanatory line, then the **Add payee** button.
2. **Amount** (back button). Payee row with the "New" badge. "Pay from: Everyday current account", with "Balance €2,140.00" below it. Amount €250.00 ("No fee"). Reference "Flat deposit share" ("0 characters left"). A "Send it instantly" checkbox, ticked. **Review payment** button.
3. **Review** (back button, scrolls). €250.00 to Sam Okafor. Rows for the payee (full account number, "New" badge), Reference, Speed, From and Fee €0.00. The new-payee notice in full. A 6-digit one-time code field with a "Send a new code" link. **Send €250.00** button.
4. **Done**, titled "Payment sent" (no back button). Tick, "Money sent!", €250.00 and "Nice one. Sam Okafor will see it in their account within seconds." Rows for Paid to (with "New"), Reference and Arrives ("sent 8 December, 14:32"). Buttons: **Share receipt** (main), **View receipt** and **Go to home**.
5. **Receipt** (close button only, scrolls). The full record: amount, payee with "New", their account •••• 2063, from Everyday current account •••• 3407, "8 December, 14:32", reference, speed, fee €0.00, balance after €1,890.00. Below that, "What Sam Okafor gets when you share" lists the four shared items. **Share receipt** button.

## Applied

- **AGENTS.md**: "Where the brief and these rules disagree, the rules apply." I built only on the new page, using instances and variables, and marked conflicts with pink overlays.
- **DEC-0315 (MUST)** "Authorise the first payment to a new payee with a one-time code." The code field sits on the Review screen, above the send button.
- **DEC-0317 (MUST)** "Show the fee before a payment is sent, even when it is zero." I added a "Fee €0.00" row to Review.
- **DEC-0326 (MUST)** I showed the `new-payee` notice from `content/notices.md` word for word, with no close button, before Send. This meets the brief's R4.
- **DEC-0323 (MUST)** Icon-only buttons are named "Back" and "Close receipt".
- **DEC-0324 (MUST)** Every field has a visible label.
- **DEC-0312** Back button on steps 1–3, none on Done or Receipt.
- **DEC-0310** Short screen titles. **DEC-0314** Main action full width at the bottom. **DEC-0318** Button labels start with a verb: "Add payee", "Send €250.00", "Share receipt".
- **DEC-0303 / DEC-0304** Dates as "8 December" with no year; times in 24-hour format, e.g. 14:32.
- **DEC-0306** "Everyday current account" is used as the account name.
- **DEC-0334** Reference allows up to 18 characters and shows "0 characters left".
- **DEC-0348** "New" badge beside the payee in the flow and on the receipt.
- **DEC-0353** Money sent is shown in the outgoings colour, including on the success screen.
- **DEC-0352** The balance after the payment is a single amount.
- **DEC-0342 with DEC-0311's justification** The bank's name ("S Okafor") appears next to the typed name only when the payee is added. Everywhere else the payee is "Sam Okafor".
- **DEC-0307 with DEC-0331's justifications** The in-app receipt shows every detail. The shared version shows only the amount, date, payee name and reference.
- **Brief** Five-screen flow, € amounts with cents, initials with the name, a warmer done screen, light theme.
- **Not applied:**
  - DEC-0343 expired on 2026-11-30.
  - DEC-0325 and the account-closing rules are about other flows.
  - DEC-0301 and DEC-0302 are archived.

## Conflicts

**Still open. These need your decision:**

1. **Payment amount.** DEC-0336 (MUST, risk) limits the first payment to a new payee to €100. DEC-0355 (MUST, legal and payments) lets customers send anything up to their balance.
   - I built the brief's €250.00. The overlay covers the amount on all four screens that show it, plus the Send button.
   - **Which applies?** If it's the €100 limit, the amount field needs its error state and every figure downstream changes.
2. **Instant payment or 24-hour hold.** DEC-0329 (MUST, legal and payments) requires instant payment on every payment, arriving within ten seconds. DEC-0366 (MUST, risk) holds the first payment to a new payee for 24 hours, with a cancel option.
   - I built it as instant, as the brief asks. The overlay covers the speed or arrival details on Amount, Review, Done and Receipt.
   - **Which applies?**
3. **Account numbers on the receipt.** DEC-0319 (SHOULD, product and risk) masks them to the last four digits. DEC-0340 (SHOULD, product, no written justification yet) shows them in full.
   - Neither outranks the other. I built them masked and covered both rows.
   - **Which applies on the in-app receipt?** Both rules already allow the full number on Review, and the shared receipt leaves account numbers out either way.

**Settled by rank or by a justification:**

- **Fee row (DEC-0317 MUST vs DEC-0364 SHOULD):** the MUST wins, so Review shows the fee.
- **One-time code (DEC-0315 MUST vs DEC-0359 SHOULD and the brief's R3):** the code goes on the Review screen. That keeps one tap from Review to sent, with no extra screen.
- **"New" badge (DEC-0321 vs DEC-0348):** DEC-0321's justification makes the "New" badge an exception.
- **Bank's name for the payee (DEC-0311 vs DEC-0342):** DEC-0311's justification says it was never meant for adding a payee.
- **Full receipt vs shareable (DEC-0307 vs DEC-0331):** both justifications separate the receipt the customer keeps from the image they share.
- **Brief R1 (payee shown by the typed name):** the rules apply, so the bank-held name is added at the add-payee step.

## Open

- **Time:** the brief gives no time, so I assumed 14:32.
- **Standard payments:** I don't know when a standard payment would arrive, so the checkbox only offers "Send it instantly".
- **One-time code:** the delivery channel (text message) and the "Send a new code" link are my assumptions.
- **Shared receipt:** I assumed the shared version leaves out the "New" badge, following DEC-0331's list of what to share. The phone's own share sheet isn't designed.
- **Not designed:**
  - Error states, apart from the noted €100 case.
  - Dark theme.
  - Text at 200% size.
  - How screen readers announce amounts. This can't be expressed in Figma and needs a development note.

## Files

None. All work is in the Figma file "Banking example", on page ed3bdc7b.