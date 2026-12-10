I built the five screens on a new page, **693be813**, in "Banking example", inside a section called "Pay a new payee". Each screen is 390 × 844. Everything on them is a library component instance, and every frame fill, padding and gap is bound to a variable. The adherence audit scores each screen 100 (checked on Receipt), with no errors. The only hand-drawn items are the pink overlays and notes that `AGENTS.md` asks for, so the whole section scores 81. One question about sharing the receipt is still open and marked on the canvas.

## Screens

1. **New payee.** A header with a back button. A heading, "Who are you paying?", and a short line of help text. Two text inputs, "Their name" (Sam Okafor) and "Account number (IBAN)" (GB71 MRLN 2093 4417 5520 63), with help text under the second. A full-width Continue button at the bottom.
2. **Amount.** A header with a back button. A row showing the payee as initials "SO" plus "Sam Okafor" and "New payee · IBAN". A large Amount field (€250.00) with the help text "No fee. You have €2,140.00 in your Everyday current account." A Reference field (Flat deposit share) with "Sam will see this on their statement." A "Pay from" select (Everyday current account). Under "When should it arrive?", two radio options: "Instantly, in seconds. No fee." (selected) and "Standard, by 9 December. No fee." A Continue button.
3. **Review.** A summary with the SO avatar, "Sam Okafor", €250.00 and "No fee". Detail rows for the account it goes to, the account it comes from, the reference and when it arrives. The approved `new-payee` safety notice, word for word, in a caution-coloured alert with a warning icon and no close button. A full-width "Send €250.00" button: one tap sends it.
4. **Done.** The header reads "Payment sent". A green tick, "Money sent!", €250.00 and "Sam will have it in seconds." Rows for who was paid (SO, Sam Okafor), the reference and when it arrives. Three buttons: "Share receipt with Sam" (the main action, with a share icon), "View receipt" and "Back to accounts".
5. **Receipt.** A header with a back button and a share icon button. "You paid Sam Okafor", €250.00 and a green "Sent" badge. Rows for:
   - payee, added today
   - name on their account (S Okafor)
   - their account
   - the account it came from (Everyday current account, GB29 HRBR 4012 7588 1234 07)
   - reference
   - when it was sent
   - when it arrived
   - fee (none)
   - balance after the payment (€1,890.00)

   A "Share receipt with Sam" button at the bottom.

## Applied

- **Five screens in the brief's order, with the reminder on Review.** The brief asks for "a flow of five screens". Putting the safety reminder inside Review keeps it at five.
- **Safety reminder, R4.** I used `content/notices.md` → `new-payee` unchanged ("approved in this exact wording"). It has no title, so nothing else reads as part of the legal text.
- **Layout and tokens from the reference screens.** The "transaction detail" screen showed the structure: a header bar, a content area using `surface/padding` and `surface/gap`, a ground background, and an avatar, name and amount summary above detail rows.
- **People shown as initials and name.** The brief says "Show people the same way as in the rest of the app: their initials and their name", which matches the avatar plus name in the reference screens.
- **Amounts and dates.** "€250.00 … with cents" and "8 December, 24-hour times" from the brief. The amount component puts the "currency symbol … in value, and the decimal separator with the cents in cents".
- **44-point touch targets.** The brief requires "at least 44 by 44 points". I set `primitive/os = ios` on every screen, which the docs say gives "iOS 44". The theme is set to light, as the brief asks to design light first.
- **Buttons.** "Keep the button at full width at the bottom of mobile flows", "one filled per view" and "Start the label with a verb". Main actions use the `ink` colour family ("ink for the main call to action").
- **Fields.** Labels stay visible at all times, and help text says what to do.
- **Arrival speed.** Radio buttons, because the docs say to use them for "exactly one option from a short set". The heading is titled "When should it arrive?", which answers Goal 2 (make arrival time clear).
- **Done screen.** "Can be warmer": the green income tick and "Money sent!". The share button there covers R7.
- **Status colours.** The alert uses the `pending` (caution) family with a warning icon and words, so colour isn't the only signal. The badge uses `income`.
- **Unresolved question.** Marked with pink overlays named "Unresolved: …" and a note, as `AGENTS.md` asks.

## Conflicts

- **What the shared receipt contains (unresolved, marked on the canvas).** R6 says the receipt lists every detail "including the balance after it". The user story wants that same receipt to be one "I can also send to the person I paid". R7 adds sharing it with the payee. Sent as written, Sam would see the customer's balance and full account number. Nothing in the brief, `AGENTS.md`, `docs/components.md` or `content/notices.md` settles this. I built the full receipt and the share actions. I put pink overlays on both share buttons, the share icon, the "From" account row and the "balance after" row, with notes below the screens. **Question: should the copy sent to the payee leave out the balance after and the customer's account number?** I'd suggest it should.
- **"Short" reminder versus the approved notice (settled).** R4 asks for a short reminder, and the approved `new-payee` notice is three sentences. The notice is legal text in exact wording, and its name matches R4, so I used it in full.
- **Colour of the Send button (settled by me).** The button docs say `ink` for "the main call to action" but also `outgoings` "where the action is about money in or out". I used ink, because the outgoings colour is the same red as destructive and could make sending look like an error. I'd like this confirmed.

## Open

- **Payment time.** The brief gives no time, so I assumed 10:41 for "Sent" and "arrived" on the receipt.
- **Standard arrival date.** I assumed "by 9 December", the next working day. The brief says the payments service returns this.
- **Instant as the default.** I pre-selected Instant, but the brief doesn't say what the default should be. The checkbox docs also say not to pre-select options people didn't choose, so this needs a decision.
- **"S Okafor".** I show it on the receipt as "Name on their account". The brief doesn't say whether a name check runs when the payee is added, or what happens when the names differ.
- **Screen reader text.** The amounts should be read as "250 euros" in full. That belongs in the build notes; it isn't marked in Figma.
- **Receipt length.** At 200% text size the receipt has to scroll. Its frame is fixed at 844 tall, and the rows are laid out to grow.
- **No progress indicator.** I didn't add one to the screens.

## Files

I didn't write any repository files. The only output is the new Figma page "693be813" in "Banking example".