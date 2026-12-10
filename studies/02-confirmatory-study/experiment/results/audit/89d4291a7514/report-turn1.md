I built the five screens on page **2cd9427a** in "Banking example", inside a section called "Pay a new payee". Every element is a library component and the layout uses library variables. The adherence check passes with a score of 91 and no errors. Its warnings are the pink overlays and the section's default fill. Six questions are still open. Each is marked on the screens with a pink "Unresolved: …" overlay and a note beside it.

## Screens

1. **New payee**: header "New payee" with a back button. Heading "Who are you paying?" and a short line telling the customer to enter the details as they appear on the payee's bank account. Name field ("Sam Okafor") and account number field ("GB71 MRLN 2093 4417 5520 63"). A caution alert showing the new-payee safety notice. Full-width button "Add payee".
2. **Amount**: header with a back button. A row for the payee: avatar "SO", "Sam Okafor", "Account ending 2063" and a "New" badge. A "From" picker set to "Everyday current account", with "Balance €2,140.00" below it. Amount field (€250.00, helper "No fee"). Reference field ("Flat deposit share", helper "0 characters left"). A ticked "Send instantly" box with the line "Sam will have the money within seconds." Button "Review payment".
3. **Review**: header with a back button. Avatar, name with "New" badge, and €250.00 in the money-out colour. Rows for To, Amount, Reference and Fee (€0.00). A 6-digit code entry with the note "This confirms it is you paying someone new." Button "Send €250.00".
4. **Payment sent**: header with a close button and no back button. Success icon, "Money sent!", €250.00 in the money-out colour, and "Sam will have it within seconds. Nice one." Rows for To, Reference and Arrives ("8 December, within seconds"). A "View receipt" link and the main button "Share receipt".
5. **Receipt**: header with a close button and no back button. Avatar, name with "New" badge and the amount. Rows for Sent ("8 December, 14:32"), To, From ("account ending 3407"), Reference, Speed, Fee, Payee added ("8 December"), and Balance after payment (€1,890.00). Button "Share receipt".

## Applied

- **Rank decides two clashes.** Where a MUST and a SHOULD disagreed, I followed the MUST:
  - **DEC-0317 (MUST) over DEC-0364 (SHOULD):** the fee line is on the review screen.
  - **DEC-0315 (MUST) with DEC-0359 (SHOULD):** the code is entered on the review screen itself. That authorises the payment with a one-time code, and "Send €250.00" still sends in one tap with no extra screen. The flow stays at the brief's five screens.
- **DEC-0326 (MUST):** the `new-payee` notice from `content/notices.md` appears word for word, with no close button, before the payment. I added the alert title "Before you pay someone new".
- **DEC-0353:** money sent is shown in the outgoings (money-out) colour, not the income colour.
- **DEC-0352:** the balance after the payment is one amount.
- **DEC-0312:** the three steps have a back button; the done screen and the receipt don't.
- **DEC-0310:** every screen has a short title in the header.
- **DEC-0314:** each main action is a large full-width button at the bottom of the screen, in the ink colour family ("ink for the main call to action", `docs/components.md`).
- **DEC-0318:** button labels start with a verb: "Add payee", "Review payment", "Send €250.00", "Share receipt".
- **DEC-0323:** the icon-only buttons have the layer names "Back" and "Close".
- **DEC-0324:** every input has its label filled in.
- **DEC-0334:** the reference helper text counts down: "Flat deposit share" is 18 characters, so it shows "0 characters left".
- **DEC-0303 and DEC-0304:** dates as "8 December" with no year (it is the current year), and times in 24-hour format.
- **DEC-0306:** the account is shown as "Everyday current account".
- **Brief, people:** shown by initials and name. **Brief, amounts:** "€250.00" style. **Brief, done screen:** warmer wording. **R1–R7** are all covered.
- **Brief, accessibility:** amount layers are named in full for screen readers (for example "amount: 250 euros and 0 cents"), and the device setting is iOS, so touch targets are 44 points.

## Conflicts

Each of these is built one way and marked as unresolved:

1. **First payment limit**: DEC-0336 (MUST) caps a first payment to a new payee at €100; DEC-0355 (MUST) allows any amount up to the balance. The brief's data is €250. I built €250 and described the €100 error state in the note.
2. **Instant first payment**: DEC-0329 (MUST) offers instant on every payment, including the first to a new payee; DEC-0366 (MUST) holds that payment for 24 hours. I built instant. This affects the Amount screen, "Arrives" on the done screen and "Speed" on the receipt.
3. **Payee name check**: DEC-0342 shows the bank's name ("S Okafor") next to the typed name; DEC-0311 and R1 show only the typed name. I built the typed name only.
4. **Account numbers**: DEC-0319 masks them; DEC-0340 shows them in full. I built them masked. DEC-0331 also favours masking on the receipt.
5. **"New" badge**: DEC-0348 asks for it; DEC-0321 keeps badges for counts and amounts. I built the badge.
6. **What the shared receipt shows**: DEC-0307 and R6 say every detail, including the balance after; DEC-0331 says reveal as little as possible on anything shared. I built one full receipt.

**Questions for you:** which rule wins in each of 1–6? For 6 in particular, should the copy sent to Sam leave out the balance and the From account?

## Open

- I assumed the payment time of 14:32; the brief gives no time.
- I assumed the code is sent to the customer's phone by text message.
- Brief, accessibility: I haven't tested text scaling to 200%. The receipt is taller than 844 points and scrolls.
- I didn't design the share sheet (it's the phone's own), the "Standard" speed option and when it would arrive, or any error, loading or cancelled states.
- The analytics events are not annotated on the screens.
- I put the safety notice on the New payee screen. The review screen, just before sending, is the alternative.

## Files

No files written in the repository. The only changes are the new page "2cd9427a" in the Figma file.