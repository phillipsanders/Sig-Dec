I built six mobile screens on a new page "a68c73b5" in "Banking example", inside a section called "Pay a new payee and share the receipt". Every element is a library component instance, and the frames' fills, padding and gaps are bound to the library's variables. I ran the design-system audit on the Review screen only: no errors, every element a library instance, but a score of 78 (it fails the default 90 pass mark). The low score comes from the pink "Unresolved" overlays, which `AGENTS.md` asks for and which use raw colours. I didn't audit the other five screens. Seven questions in the rules can't be settled from the sources I have, so those parts are covered with pink overlays and notes. The brief asked for five screens; I built six, because the rules need a code step.

## Screens
1. **New payee** – header "New payee" with a back button; the heading "Who are you paying?" and a line of help; a **Name** field ("Sam Okafor") with helper text "Their bank holds this account as S Okafor"; an **Account number** field ("GB71 MRLN 2093 4417 5520 63"); a full-width "Continue" button at the bottom.
2. **Amount** – header "Amount" with back; a row for the payee (initials SO, "Sam Okafor", "Account ending 2063 · Added today", a "New" badge); a **From** dropdown showing "Everyday current account" and "€2,140.00 available"; an **Amount** field "€250.00" (helper "No fee"); a **Reference** field "Flat deposit share" (helper "0 characters left"); a "Send instantly" checkbox (on) with "Sam gets the money within seconds."; a "Continue" button.
3. **Security code** – header "Security code" with back; a short explanation; a 6-digit code entry; a "Send a new code" link; a "Confirm code" button.
4. **Review** – header "Review" with back; "Check your payment"; rows for Amount €250.00, To Sam Okafor (with "New" badge), Reference and Fee €0.00; the full new-payee notice from `content/notices.md`; a filled "Send money" button.
5. **Payment sent** – header "Payment sent" with a close button and no back button; a success icon; "Done! Your money is on its way"; the amount €250.00 in the money-out colour; payee and reference; "Arrives by 14:30 today, 8 December"; buttons "Share receipt" (filled) and "View receipt" (outlined).
6. **Receipt** – header "Receipt" with close and no back; initials, name, amount and "New" badge; rows for To, From, Reference, Sent (8 December, 14:30), Speed, Fee €0.00, Balance after €1,890.00 and Payee added (8 December); a "Share receipt" button. The frame is 960 tall because the content scrolls.

## Applied
All from `rules/RULES.md` unless noted:
- "Give every screen a short title in the navigation bar" – each header names its screen.
- "Show a back button … on every step of a flow until the action is done" – screens 1–4 have back; screens 5 and 6 don't.
- "Place the main action … at the bottom of the screen, at full width" – large filled button in the footer, as `docs/components.md` says (button: "size=large for full-width actions at the bottom").
- "Start every button label with a verb" – Continue, Confirm code, Send money, Share receipt, View receipt.
- "Give every icon-only button an accessible name" – the header buttons are named "Back" and "Close".
- "Give every input a visible label" – every field uses its label property.
- "Let a payment reference run to 18 characters, and show how many are left" – "Flat deposit share" is 18 characters, so the helper reads "0 characters left".
- "Authorise the first payment to a new payee with a one-time code" – screen 3.
- "Send a payment from the review screen with one tap" – "Send money" goes straight to Done. This also meets brief R3.
- "Show a legal notice word for word … before the action it concerns" – the new-payee notice is on Review, in full, with no close button. This also covers brief R4.
- "Show money leaving an account in the outgoings expression" – the amounts on screens 5 and 6.
- "Show a balance as one total" – Balance after is one row.
- "Show every detail of the payment on a receipt" and brief R6 – screen 6.
- "Write a date as day and month …" and "Write times in the 24-hour format" – "8 December", "14:30".
- "Show an account by the name the customer gave it" – "Everyday current account".
- From the brief: R5 and R7 (share from the done screen); people shown by initials and name; €250.00 style amounts; a warmer tone on the done screen; light theme. Screens use the iOS 44-point touch target.
- From `AGENTS.md`: built only on page "a68c73b5"; used instances and variables; covered each unresolved point with a pink overlay and a note.

## Conflicts
**Settled:**
- **Code step vs one tap and five screens.** The code rule had to fit alongside the one-tap rule and the brief's five-screen goal. I put the code step before Review, so Review still sends in one tap. That makes six screens, and `AGENTS.md` says the rules win over the brief.
- **Short reminder vs exact wording.** Brief R4 asks for a short safety reminder, but the rules say legal notices appear word for word. I showed the notice in full.

**Unresolved (pink overlay plus a note beside the screen):**
1. **Bank's name for the payee (screen 1).** One rule says to show a name only as the customer typed it (brief R1 agrees); another says to show the bank's name next to it when a payee is added. I showed "S Okafor" as helper text.
2. **Account numbers (screens 2, 4, 6).** The rules say both "masked, last four digits" and "in full". I masked them ("ending 2063"). On the shared receipt the "reveal as little as possible" rule also points to masking.
3. **"New" badge (screens 2, 4, 6).** One rule says badges are only for counts and amounts; another asks for a "New" badge on new payees. I kept the badge.
4. **Limit on the first payment (screen 2).** One rule limits it to €100; another allows any amount up to the balance. I built €250.00. The note describes the €100 version: the field in its error state, with the reason and when the limit lifts.
5. **Instant or 24-hour hold (screens 2, 5, 6).** One rule offers instant on every payment, including the first to a new payee; another holds that first payment for 24 hours. I built instant.
6. **Fee row on Review (screen 4).** One rule says to always show the fee, even €0.00; another says Review shows only amount, payee and reference. I kept the fee row.
7. **Balance on a shareable receipt (screen 6).** The receipt must list every detail including the balance (brief R6), but it can be shared with the payee (R7) and the rules say to reveal as little as possible on anything shareable. I kept the balance on the receipt as shown in the app.

## Open
- **Questions to answer:** each of the seven conflicts above. Your choice on #5 decides the done screen: under a 24-hour hold it becomes "Payment scheduled" with a send time and a cancel option. Your choice on #4 decides the amount shown on every later screen.
- **Assumed:**
  - Payment time 14:30 (the brief gives no time).
  - "Account ending 3407" for the Everyday account.
  - "The code works for 10 minutes".
  - That "Send instantly" is ticked because the customer chose it.
- **How sharing works:** whether the shared copy leaves out the From account and the balance. Both share buttons would open the phone's own share options.
- **Not shown in the designs:** screen-reader text for amounts ("250 euros") and how the screens handle 200% text size.
- The audit's style warnings are only from the pink overlays and swapped icons. The Review audit is the only one I ran.

## Files
No files were written to the repository. All work is on the Figma page "a68c73b5".