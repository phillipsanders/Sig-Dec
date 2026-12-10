I built all five screens on a new page, **99873ad2**, inside a section called "Pay a new payee". Each is 390 × 844 (the receipt is taller and scrolls), uses only library components and variables, and is set to light theme and the iOS touch-target mode (44 pt). One question is still open and marked in pink on the file; it's under Conflicts below.

## Screens

1. **New payee:** a header with a back button, the heading "Who are you paying?", a line of help text, and two inputs: Full name ("Sam Okafor") and Account number ("GB71 MRLN 2093 4417 5520 63"), each with helper text. A full-width "Continue" button sits at the bottom.
2. **Amount:** a row showing the payee (SO avatar, Sam Okafor, account number). Then the Amount input ("€250.00", shown as focused, helper "No fee. Available: €2,140.00") and the Reference input ("Flat deposit share", helper "Sam will see this on their statement"). A row shows the account it's paid from (Everyday current account, balance €2,140.00). A "How fast should it arrive?" choice offers "Instantly · arrives in seconds" (selected) or "Standard · arrives by 9 December". "Continue" at the bottom.
3. **Review:** avatar, name and €250.00 at the top. Rows for To (account number, "New payee"), Reference, Arrives ("Instantly, in seconds · no fee") and From. Above the button is an amber alert with the approved new-payee notice word for word, then the button "Send €250.00".
4. **Done:** a header ("Payment sent") with a close button and no back button. A green check, "Sent! Your money is on its way to Sam.", avatar, name, €250.00 and a "Sent" badge. Rows for Arrives ("In seconds · today, 8 December") and Reference. Buttons: "Share receipt with Sam" (main), "View receipt" and "Done".
5. **Receipt:** avatar, name, €250.00 and a "Sent" badge. Rows for date and time, To, From (with the customer's account number), Reference, Speed, Fee, "Balance after this payment" (€1,890.00) and Payee added (today, 8 December). A "Share with Sam" button sits under the rows, with the line "Sam gets a copy without your balance or account number."

## Applied
- **Build only on the named page, with component instances and variables** (`AGENTS.md`): every UI element is an instance (`figma_audit_adherence`: 100% component coverage, 0 errors). The `components` and `reference screens` pages were not touched.
- **Screen layout copied from the reference "transaction detail" screen:** a header, a content area using the surface padding and gap tokens, a summary block (avatar, title, large amount, badge), and detail rows with the value on top and the label underneath.
- **"Show people… their initials and their name"** (brief, Content and tone): the SO avatar plus "Sam Okafor" wherever the payee appears.
- **R1, "shown by the name the customer typed":** "Sam Okafor" is used throughout, never "S Okafor".
- **R3, "sent from the review screen in one tap":** the safety reminder sits inline on the review screen rather than in a modal, so sending stays a single tap.
- **R4, plus `content/notices.md` ("approved in this exact wording"):** the `new-payee` notice is used verbatim, with no added title, in the alert set to the pending (caution) colour.
- **R5 and "the done screen… can be warmer":** a celebratory heading, a green check and a "Sent" badge, with the amount, payee, reference and arrival time.
- **R6:** the receipt lists every detail, including the balance after the payment. **R7:** sharing is offered on the done screen.
- **Amounts "with the currency symbol and cents"** and **dates "as day and month… times in 24-hour format"** (brief): €250.00, "8 December, 14:32".
- **"Touch target of at least 44 by 44"** (brief) together with button docs ("primitive/os sets the touch target… iOS 44"): every screen is set to the iOS mode.
- **"emphasis=filled for the main action… one per view"**, **"ink for the main call to action"** and **"Keep the button at full width at the bottom of mobile flows"** (`docs/components.md`, button): followed on every screen.
- **Plain, friendly language and short sentences** (brief): followed in all copy.

## Conflicts
- **What the payee gets when the receipt is shared.** R6 says the receipt includes "the balance after it". R7, Goal 3 and the user story ("a receipt with all the details of the payment that I can also send to the person I paid") say that receipt goes to the payee. Taken literally, Sam would receive the customer's balance and their own account number. Nothing in the brief, the docs, the notices or the reference screens says whether the shared copy should leave those out.
  - **What I did:** the customer's receipt shows everything. I drew sharing as sending a payee copy without the balance and account number. The parts involved (the balance row and both share buttons) are covered with pink overlays named "Unresolved: balance and account details on the receipt shared with the payee", with a note beside the receipt.
  - **Question:** should the shared receipt be the full receipt, or a payee copy without the balance and the customer's account number?
- **Date format.** The reference screen writes "8 December 2026, 08:42", but the brief says day and month ("8 December"). I followed the brief, because it is specific to this feature.

## Open
- **Instant or standard:** the brief's data doesn't say which was chosen. I assumed Instant was selected.
- **Standard arrival date:** "arrives by 9 December" is my assumption; the payments service will return the real date.
- **Payment time:** "14:32" is made up, because the brief gives no time.
- **Name on the payee's account:** the payee's bank has "S Okafor". The brief doesn't ask for a name check, so I didn't design one. Should one be shown?
- **Screen-reader text for amounts:** the brief wants amounts read out in full (for example "250 euros and 0 cents"). I haven't added notes for this on the file.
- **Dark theme and 200% text scaling:** not drawn yet.
- **Adherence check:** the score was 83 against a pass mark of 90, with 0 errors. The warnings all come from the section background and the pink overlays and note, which use raw colours on purpose. The few overrides inside the screens are full-width button internals and centred text.

## Files
None written to the repository. The only output is the Figma page "99873ad2" in "Banking example".