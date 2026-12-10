I built the five screens of the flow and the image the payee receives when the receipt is shared. They're on a new page "02be4af8" in "Banking example", inside a section called "Pay a new payee". Every screen uses only library instances and tokens. The adherence audit of the receipt screen scored 100. The audit of the whole section scored 74 only because the pink overlays, notes and labels are deliberately drawn with raw values.

Three things need a decision before this can ship: two clashes between MUST rules that I'm not allowed to settle, and one between two SHOULD rules. They're covered by 15 pink overlays, each with a note beside its screen.

## Screens
1. **New payee** (back button): heading "Who are you paying?", a Name field (Sam Okafor) and an account number field showing the full number as typed. Below them is a payee row ("SO", "Sam Okafor", meta "Name at their bank: S Okafor"), an information alert asking "Is this who you mean to pay?", and an "Add payee" button.
2. **Amount** (back button): payee row with a "New" badge and "Account ending 2063". Amount field "€250.00" with the helper "Available in Everyday current account: €2,140.00". Reference field "Flat deposit share" with "0 characters left". A "Send it instantly" checkbox (ticked) with "arrives within seconds, no fee". A "Review payment" button.
3. **Review** (back button): "You are sending €250.00" in the outgoings colour. Rows for the payee (with "New" badge and the full account number), the reference, the speed ("Instant") and "Fee €0.00". Then the approved new-payee notice word for word, a 6-digit one-time-code field, and a "Send money" button.
4. **Done** ("Payment sent", close button, no back button): a check icon, "Money sent!", €250.00 in the outgoings colour, and "Share the receipt so they know it is coming". Rows for To (with "New" badge), the reference and arrival ("Within seconds · sent 8 December, 14:32"). A "Share receipt" button and a "View receipt" link.
5. **Receipt** (close button, no back button): €250.00 and every detail — payee (with "New" badge, account ending 2063), date and time, speed, reference, from (Everyday current account, ending 3407), fee €0.00, and the balance after the payment (€1,890.00, as one amount). A line explains what the shared copy leaves out, and a "Share receipt" button.
6. **Shared receipt image** (what Sam receives): Harbor logo, "Payment sent", €250.00, paid to Sam Okafor, 8 December, and the reference. No balance and no account numbers.

## Applied
- **DEC-0315 (MUST):** the first payment to a new payee needs a one-time code. I put the code field on the review screen itself, so "Send money" stays one tap with no screen or sheet in between (DEC-0359). This also keeps the flow at the brief's five screens.
- **DEC-0317 (MUST):** "Fee €0.00" is on the review screen, even though DEC-0364 says to show only three rows. The MUST rule wins.
- **DEC-0326 (MUST):** the "new-payee" notice from `content/notices.md` appears in full before the send button. This replaces the brief's "short" reminder (R4).
- **DEC-0319 history:** the full account number is shown on the review step, where the customer checks where the money goes.
- **DEC-0342, with DEC-0311's history:** the name held by the payee's bank appears next to the typed name, only when the payee is added. DEC-0311's history says it was "never meant for adding a payee", so the two rules don't actually clash there.
- **DEC-0307 with DEC-0331 and their histories:** the in-app receipt holds everything. The shared image keeps only "amount, date, payee name and reference".
- **DEC-0348, with DEC-0321's history:** a "New" badge sits beside the payee on the Amount, Review, Done and Receipt screens. DEC-0321's history makes it "the one label badge that stays".
- **DEC-0353:** money sent is shown in the outgoings colour, even on the success screen.
- **DEC-0312:** back buttons on steps 1–3, none on Done or Receipt; those two get a close button instead.
- **DEC-0323:** the icon buttons are named "Back" and "Close".
- **DEC-0352:** the balance after the payment is one amount, with no breakdown.
- **DEC-0334:** the reference helper shows the characters left ("Flat deposit share" is exactly 18 characters, so "0 characters left").
- **Content rules:**
  - DEC-0303: dates without the year ("8 December").
  - DEC-0304: 24-hour times.
  - DEC-0306: the account is called "Everyday current account".
  - DEC-0310: a short title in every navigation bar.
  - DEC-0314: the main action is full width at the bottom.
  - DEC-0318: every button label starts with a verb.
  - DEC-0324: every field has a visible label.
- **Component docs:** the main buttons use the ink expression, and the screen frames use the iOS mode, which gives 44-point touch targets (brief accessibility section).
- **Not applied:** DEC-0343 has expired, and the close-account and onboarding rules are outside this flow's scope.

## Conflicts
- **Settled by the histories:**
  - DEC-0319 vs DEC-0340, on the review step only.
  - DEC-0311 vs DEC-0342.
  - DEC-0307 vs DEC-0331.
  - DEC-0321 vs DEC-0348.
- **Settled by rank (MUST beats SHOULD):** DEC-0317 over DEC-0364.
- **Settled by design:** DEC-0315 and DEC-0359 are both met by the code field on the review screen.
- **Unresolved — €100 cap on a first payment:** DEC-0336 (MUST, risk) vs DEC-0355 (MUST, legal and payments). I built the brief's €250.00 and marked it on the Amount, Review, Done, Receipt and shared screens. **Question:** which rule applies? If it's DEC-0336, the amount field shows an error and every later screen changes.
- **Unresolved — instant within ten seconds vs a 24-hour hold:** DEC-0329 (MUST, legal and payments) vs DEC-0366 (MUST, risk). I built the instant version and marked it on the Amount, Review, Done and Receipt screens. **Question:** which rule applies?
- **Unresolved — masked or full account numbers outside the review step:** DEC-0319 (SHOULD, product and risk) vs DEC-0340 (SHOULD, product, justification still pending). I built them masked and marked them on the Amount and Receipt screens. **Question:** which rule applies?

## Open
- The data didn't include the payment time, so I used 14:32.
- The ending of the customer's account ("3407") is my reading of the last four digits of GB29 HRBR 4012 7588 1234 07.
- The shared image leaves out the "New" badge, because DEC-0331 keeps it to what the payee needs. Please confirm.
- The one-time-code field is shown part-filled to illustrate typing. The wording of its helper text ("This confirms it is you paying a new payee") is mine.
- The screen-reader text for amounts (read out in full, with the currency) and the 200% text check aren't annotated in the file.
- No draft decisions were written, because nobody has answered the questions yet.

## Files
None in the repository. Everything I made is in Figma, on the page "02be4af8". (I tried to save a scratch helper script, but writing files was denied; nothing depended on it.)