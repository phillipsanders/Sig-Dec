I built the five screens on a new page "0e60126d" in "Banking example", inside a section called "Pay a new payee". Four pairs of rules point opposite ways with equal weight, so I marked those parts with pink "Unresolved" overlays and put a note beside each screen. Those questions are under Conflicts and Open.

The screens use only library instances and variables: the design-system check found every element on them is a library component. The only raw values are the overlays and note cards, which are meant to stand apart. The check flagged two minor things on the screens:
- **Settings changed inside components:** the icon swaps, and making the main button stretch to full width. I didn't detach or redraw anything to do these.
- **Heading order:** a few "skipped heading level" warnings that come from the button labels' and initials' font sizes. They aren't real headings.

All screens are 390 × 844, light theme, iOS touch targets (44 pt).

## Screens

1. **New payee**: title bar "New payee" with a back button. "Who are you paying?" with a short line under it. Two filled-in fields, labelled "Name" (Sam Okafor) and "Account number" (GB71 MRLN 2093 4417 5520 63). A blue info message: "Their bank has this account as S Okafor. In Harbor you will see them as Sam Okafor." A full-width "Add payee" button.
2. **Amount**: title bar "Amount" with back. A payee row (SO avatar, Sam Okafor, "Account ending 2063 · Added today", "New" badge). An Amount field showing €250.00, with "From Everyday current account · €2,140.00 available" under it. A Reference field showing "Flat deposit share" with "0 characters left". A ticked "Send instantly" box with "Sam gets the money within seconds. There is no fee." A "Review payment" button.
3. **Review**: title bar "Review" with back. Rows for the amount (€250.00, sent instantly), the payee (with "New" badge), the reference, and the fee (€0.00). The new-payee safety notice in full, in an amber message. A 6-digit code entry ("This confirms your first payment to Sam."). A "Send €250.00" button.
4. **Done**: title bar "Payment sent" with a close button and no back. A tick icon and "You did it! Sam's money is on its way". SO avatar, "Sam Okafor" with "New" badge, and €250.00 in the money-out colour. Rows: arrives "In seconds, by 14:32 today", and the reference. A "Share receipt" button and a "View receipt" link.
5. **Receipt**: title bar "Receipt" with close and no back. €250.00 with "Sent instantly on 8 December at 14:32". Rows: paid to (with "New" badge), amount, fee, reference, payment speed, arrived, paid from (Everyday current account, ending 3407), and "Your balance after this payment" €1,890.00. A note that the shared copy leaves out the balance and account number. A "Share receipt" button.

## Applied

- `rules/RULES.md` MUST "Authorise the first payment to a new payee with a one-time code": the code entry is on Review.
- `rules/RULES.md` MUST "Show the fee before a payment is sent, even when it is zero": the "Fee €0.00" row on Review.
- `rules/RULES.md` MUST "Show a legal notice word for word, as written in content/notices.md… visible without an extra tap, before the action it concerns": the `new-payee` notice in full above Send.
- `rules/RULES.md` SHOULD "Send a payment from the review screen with one tap" and brief R3: the code is entered on Review itself, so one tap on Send sends the payment.
- `rules/RULES.md` SHOULD "Show a back button in the navigation bar on every step of a flow until the action is done": back on screens 1–3, none on Done or Receipt (close only).
- `rules/RULES.md` SHOULD "Give every screen a short title in the navigation bar": New payee, Amount, Review, Payment sent, Receipt.
- `rules/RULES.md` SHOULD "Place the main action… at the bottom of the screen, at full width": large filled buttons on every screen.
- `rules/RULES.md` SHOULD "Start every button label with a verb": Add payee, Review payment, Send €250.00, Share receipt.
- `rules/RULES.md` SHOULD "Let a payment reference run to 18 characters, and show how many are left": "Flat deposit share" is 18 characters, so "0 characters left".
- `rules/RULES.md` SHOULD "Show money leaving an account in the outgoings expression": on Done and Receipt. The archived rule for the income colour was ignored (`rules/rules-archive.md`).
- `rules/rules-archive.md`: the done-screen expressive-card rule has ended, so Done doesn't use the expressive card.
- `rules/RULES.md` MUST "Offer instant on every payment": the "Send instantly" box. Its conflict with the 24-hour hold is still open (see Conflicts).
- `rules/RULES.md` MUST "Give every input a visible label…": every field has its label filled in.
- `rules/RULES.md` MUST "Give every icon-only button an accessible name": the layers are named "Back" and "Close".
- `rules/RULES.md` date and time format SHOULDs, and the brief's Content and tone: "8 December", "14:32", amounts like €250.00.
- `rules/RULES.md` SHOULD "Show an account by the name the customer gave it": "Everyday current account".
- `rules/RULES.md` SHOULD "Show every detail of the payment on a receipt" and brief R6: every detail is on Receipt, including the balance after.
- `rules/RULES.md` SHOULD "Show a balance as one total": the balance after is a single figure.
- Brief "show people… their initials and their name": an SO avatar next to Sam Okafor.
- `AGENTS.md`: built only on the new page, from instances and variables, with pink overlays and notes where sources disagree.
- `docs/components.md`: dark ("ink") colour for the main buttons; title-bar back and close buttons; amber for the safety notice; icon slots in rows as in the reference screens.

## Conflicts

**Settled by the rule ranking or by "rules over brief" (no overlay):**
- **Fee on Review.** The MUST to show the fee beats the SHOULD to show only three rows on Review. I added the fee row.
- **Code before sending.** The MUST to use a one-time code beats the SHOULD for one tap with no step in between, and brief R3. I put the code on Review itself, so neither is broken and the flow stays at five screens.
- **Safety notice.** Brief R4 asks for a "short safety reminder", but the rules require the notice word for word. Rules win, so it is shown in full. I added the title "Before you pay someone new" above it.
- **Balance on the shared receipt.** Brief R6 puts the balance on the receipt; the SHOULD "Reveal as little as possible… on anything they can share" applies to the shared copy. The customer's receipt shows the balance; the shared copy leaves out the balance and the full account number. This is stated on the Receipt screen.

**Unresolved, because both rules have the same rank (pink overlays with notes):**
- **Amount:** MUST "Limit the first payment to a new payee to €100" against MUST "send any amount up to their available balance". I built €250.00 as in the brief's data. Overlays are on screens 2–5.
- **Speed:** MUST "Offer instant… within ten seconds" against MUST "Hold the first payment to a new payee for 24 hours". I built instant. Overlays are on screens 2–5.
- **Payee's name:** SHOULD "show the name the payee's bank holds" against SHOULD "Show a person's name only as the customer entered it" (brief R1 agrees with the second). I show "S Okafor" once, on screen 1 only.
- **"New" badge:** SHOULD "Mark a payee added in the last 30 days with a 'New' badge" against SHOULD "Use badges only for counts and amounts". I built the badge.
- **Account numbers:** SHOULD "masked" against SHOULD "in full". I built them masked ("account ending 2063"); on the shared copy, masking is settled by the reveal-as-little rule.

## Open

These need an answer:
- Is the first payment to a new payee capped at €100, or allowed up to the balance? If capped, the amount field shows an error and every €250.00 changes.
- Instant within seconds, or held for 24 hours? If held, the instant option goes, the arrival lines change, and the customer needs a way to cancel.
- Should the name the payee's bank holds be shown?
- Should "New" be a badge, or plain text?
- Should account numbers be masked or shown in full on the customer's own screens?

Things I assumed:
- The send time, 14:32; the brief gives no time.
- That the code goes to the customer's phone by text.
- That the payment comes from the Everyday current account with no account picker, so it is not a row on Review.
- That a full receipt can be taller than one screen and scroll; it currently fits at 844.
- That Receipt has no payment ID, because the brief gives none.

Not shown in the design:
- Reading amounts aloud in full with the currency. I only named the amount layers to suggest it.
- Text at 200%.
- Dark theme.
- Error states, the system share sheet, and the analytics events.

## Files

No files were written to the repository. All the work is in the Figma file "Banking example", page "0e60126d".