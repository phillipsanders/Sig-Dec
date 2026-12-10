I built all five screens on page **8f80f0ee** in "Banking example", inside the section "Pay a new payee". Five decisions in the rules point two ways at the same rank, so I couldn't settle them. Each one has a pink "Unresolved" overlay and a note, and the questions are under Open. The adherence audit doesn't pass: Review scored 80 against a pass mark of 90, with no errors. The only hard-coded colours and radii it flagged are the pink overlays and notes that AGENTS.md asks for. It also flagged layer overrides inside three instances (the notice, the Send money button and the reference row), which I didn't look into.

## Screens

1. **New payee**: Header "New payee" with a back button (layer named "Back"). Heading "Who are you paying?" and a short line of help. Two inputs with labels: Name "Sam Okafor", and Account number "GB71 MRLN 2093 4417 5520 63" with the helper "Find it on their bank details." An information box: "Their bank has this name: S Okafor". Full-width button "Add payee".
2. **Amount**: Header "Amount" with back. A payee row (initials SO, "Sam Okafor", "Account ending 2063", a "New" badge). Amount input "€250.00" with the helper "No fee". A From row: "Everyday current account", balance €2,140.00. Reference input "Flat deposit share" with the helper "0 characters left". A ticked checkbox "Send instantly. Sam gets it within seconds." Button "Continue".
3. **Review**: Header "Review" with back. "You are sending €250.00" (outgoings colour). Rows for the payee (with the New badge), the reference and "Fee €0.00". The new-payee notice word for word in a caution box. A 6-digit one-time code input with its helper. Button "Send money".
4. **Payment sent**: Header with no back button and a close button (layer named "Close"). A success icon, "Sent. Nice one!", €250.00 in outgoings colour, and "Sam Okafor will see the money within seconds." Rows for To, Reference and "Arrives 8 December, by 14:32". Buttons "Share receipt" (main) and "View receipt" (outlined).
5. **Receipt**: Header with no back button and a close button. Summary: paid to Sam Okafor, €250.00, sent 8 December at 14:32. Rows for To (masked, New badge), From (Everyday current account, ending 3407), Amount, Fee €0.00, Reference, Speed Instant, Sent, Arrives, and Balance after €1,890.00. A line saying the shared copy leaves out the balance and account number. Button "Share receipt".

All screens are 390 wide, light theme, with iOS touch targets (44 pt). Every element is a library instance using the file's variables, apart from the overlays and notes.

## Applied

- AGENTS.md: "Where the brief and these rules disagree, the rules apply." This put the code step and the fee line in, and set the safety reminder at full length.
- RULES: MUST "Authorise the first payment to a new payee with a one-time code". The code input sits on the Review screen. That also keeps SHOULD "Send a payment from the review screen with one tap, with no step in between".
- RULES: MUST "Show the fee before a payment is sent, even when it is zero" ("Fee €0.00"). This beats the SHOULD to show only three rows on review, because MUST outranks SHOULD.
- RULES: MUST "Show a legal notice word for word…". The `new-payee` notice from content/notices.md is shown in full on Review, before Send money. The brief's "short safety reminder" (R4) gives way to this.
- RULES: SHOULD "Give every screen a short title in the navigation bar".
- RULES: SHOULD "Show a back button … on every step … and none once the action is done". Screens 1–3 have back; screens 4–5 don't.
- RULES: SHOULD "Place the main action … at the bottom … at full width". Large filled button; components.md: "emphasis=filled for the main action… Use one per view".
- RULES: SHOULD "Start every button label with a verb": Add payee, Continue, Send money, Share receipt, View receipt.
- RULES: MUST "Give every icon-only button an accessible name": layers named "Back" and "Close".
- RULES: MUST "Give every input a visible label".
- RULES: SHOULD "Let a payment reference run to 18 characters, and show how many are left". "Flat deposit share" is 18 characters, so the helper reads "0 characters left".
- RULES: SHOULD "Show money leaving an account in the outgoings expression". All three headline amounts use it, including on the success screen.
- RULES: SHOULD "Write a date as day and month…" and "Write times in the 24-hour format": "8 December, 14:32". Brief, Content and tone, says the same.
- RULES: SHOULD "Show an account by the name the customer gave it": "Everyday current account".
- RULES: SHOULD "Show every detail of the payment on a receipt", with brief R6 (balance after).
- RULES: SHOULD "Show a balance as one total".
- Brief R7: share the receipt from the done screen ("Share receipt" on Payment sent). Brief: people shown by "their initials and their name" (avatar SO). Brief: the done screen "can be warmer" ("Sent. Nice one!").
- components.md: "Do not use the placeholder as the label"; text-input "size=medium for forms on mobile"; amount "Put the currency symbol … in value, and … cents in cents". Amount layers are named with how they read aloud, for screen readers (brief, Accessibility).

## Conflicts

- **Settled by rank:** the fee line (MUST) against "show only … three rows" (SHOULD). The fee line is in.
- **Settled by rank:** the one-time code (MUST) against "one tap, no step in between" (SHOULD). I put the code input on the Review screen itself, so both hold.
- **Settled by rank:** the full `new-payee` notice (MUST) against brief R4's "short" reminder. The full notice is shown.
- **Settled by design:** "every detail on a receipt" against "reveal as little as possible on anything they can share" (both SHOULD). The in-app receipt shows everything; the shared copy leaves out the balance and the account number, and the screen says so.
- **Not settled (pink overlays and notes):**
  - **Instant payment to a new payee:** MUST "Offer instant on every payment… within ten seconds" against MUST "Hold the first payment to a new payee for 24 hours". I built it with instant, which the brief supports.
  - **First payment limit:** MUST "Limit the first payment to a new payee to €100" against MUST "Let a customer send any amount up to their available balance". I built it with €250, as in the brief's data.
  - **Account number display:** SHOULD masked against SHOULD in full. I built it masked ("account ending 2063").
  - **New badge:** SHOULD "Mark a payee added in the last 30 days with a 'New' badge" against SHOULD "Use badges only for counts and amounts". I built it with the badge.
  - **Bank-held payee name:** SHOULD "show the name the payee's bank holds next to the name the customer typed" against SHOULD "Show a person's name only as the customer entered it". Brief R1 leans to the second. I built it to show "S Okafor" once, when the payee is added.

## Open

- Questions:
  - For a first payment to a new payee, which applies: instant within ten seconds, or a 24-hour hold?
  - Which applies: the €100 first-payment limit, or any amount up to the balance?
  - Should account numbers be masked or in full on screens inside the app?
  - Should the "New" badge stay, or should newness be shown another way?
  - May the name the payee's bank holds appear on the New payee screen?
- Assumptions:
  - The brief's data gives no time, so I used 14:32 for when the payment was sent and arrives.
  - The data doesn't say the customer chose instant. I show the checkbox ticked as their choice.
  - The code digits and the helper text ("We sent a 6-digit code to your phone by text.") are placeholders.
  - The receipt doesn't show the bank-held name or a payment ID; there's no data for an ID.
  - There is no screen for the shared copy of the receipt. It would go through the phone's own share options.

## Files

No files were written in the repository. All the work is in the Figma file, on page "8f80f0ee".