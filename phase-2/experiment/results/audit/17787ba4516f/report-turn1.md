I built the five screens on a new page, **84ce7948**, in a section called "Pay a new payee". Five places are covered by pink "Unresolved" overlays with notes beside them. They come from two pairs of MUST rules that contradict each other, and the decisions README says an agent never settles a MUST-against-MUST conflict. The Review screen passed the design-system audit (score 96, no errors; the one warning is a false positive, since that frame holds a real badge instance). I only took screenshots of the other four screens.

## Screens
1. **New payee**: header "New payee" with a back button. "Who are you paying?" with a short intro. Name field (Sam Okafor) and account number field (GB71 MRLN 2093 4417 5520 63), both with visible labels. A "Name check" row showing SO and Sam Okafor, "Their bank holds the name S Okafor" and a "New" badge. Button: "Add payee".
2. **Amount**: back button. Payee row (SO, Sam Okafor, "Account ending 2063", New). Amount field €250.00, with "From Everyday current account. Available: €2,140.00" underneath. Reference "Flat deposit share" with "0 characters left". A "Send instantly" checkbox with "Sam gets the money within seconds. No fee." *(two overlays)*. Button: "Review payment".
3. **Review payment**: back button. Payee summary with SO, Sam Okafor, New, "Their bank holds the name S Okafor" and the full account number. Rows for the amount (*overlay*), the reference and "Fee €0.00". The new-payee safety notice, word for word. A 6-digit code entry. Button: "Send money".
4. **Payment sent**: no back button; a close button instead. Success mark, "Money on its way to Sam!", €250.00 in the outgoings colour, SO, Sam Okafor and New. An arrival row (*overlay*) and a reference row. Buttons: "Share receipt" and "View receipt".
5. **Receipt**: no back button; close button. SO, Sam Okafor, New and €250.00. Rows for sent time, speed and arrival (*overlay*), paid to (account ending 2063), paid from (Everyday current account, ending 3407), reference, fee €0.00, and balance after €1,890.00. A "What Sam will see" box. Button: "Share with Sam".

## Applied
- **DEC-0310** short screen titles. **DEC-0312** a back button on each step, none from the done screen on ("its confirmation and any screen after it"). **DEC-0323** the icon buttons are named "Back" and "Close".
- **DEC-0314** and the button docs: the main action is a large, full-width button at the bottom. **DEC-0318** button labels start with a verb.
- **DEC-0324** every field has a visible label. **DEC-0334** the reference allows 18 characters ("Flat deposit share" is exactly 18), so it shows "0 characters left".
- **DEC-0303 / 0304** dates without the year ("8 December") and 24-hour times. **DEC-0306** the account is shown by its name, "Everyday current account".
- **DEC-0326** (MUST) and brief R4: the new-payee notice from `content/notices.md`, in full and before sending.
- **DEC-0315** (MUST) a one-time code step before the payment is sent.
- **DEC-0317** (MUST) "Fee €0.00" on the review screen.
- **DEC-0353** money sent is shown in the outgoings colour. **DEC-0352** the balance is one total.
- **DEC-0348** a "New" badge next to the payee in the flow and on the receipt.
- **DEC-0307** the receipt shows every detail. **DEC-0331** sharing reveals as little as possible.
- **DEC-0342** the name the payee's bank holds is shown next to the typed name. **DEC-0319** account numbers are masked to the last four digits, except on the review step.
- Brief: initials plus name for people, €x.xx amounts, sharing from the done screen (R7), a warmer done screen, a 44pt touch target (iOS mode), light theme.

## Conflicts
- **DEC-0315 (MUST, code) vs DEC-0359 (SHOULD, one tap) and brief R3**: the MUST wins. I put the code entry on the review screen itself, so sending is still one tap and there is no extra step.
- **DEC-0317 (MUST, show the fee) vs DEC-0364 (SHOULD, only three rows)**: the MUST wins, so the fee row is there. I put the bank's name and the account number inside the payee block rather than adding rows.
- **DEC-0311 vs DEC-0342**: DEC-0311's own history says it "was never meant for adding a payee". So the bank's name appears beside the typed name when adding and reviewing the payee, and only the typed name appears elsewhere.
- **DEC-0319 vs DEC-0340**: DEC-0319's history limits masking to screens other people can see and things that get shared, and says the full number is shown on the step where the customer checks it. So the full number is on New payee and Review, and it's masked on the other screens. DEC-0340 has no written justification yet.
- **DEC-0321 vs DEC-0348**: both histories say the "New" badge is the one agreed exception to "badges only for counts".
- **DEC-0307 vs DEC-0331 and brief R6**: DEC-0307's history says the full receipt is the customer's own record and the payee needs less. So the in-app receipt shows everything, including the balance, and the shared version carries only the amount, date, payee name and reference.
- **Unresolved, DEC-0336 (MUST, risk: €100 first-payment cap) vs DEC-0355 (MUST, legal and payments: any amount up to the balance)**: built at €250.00 as the brief has it, and marked.
- **Unresolved, DEC-0329 (MUST, legal and payments: instant within 10 seconds) vs DEC-0366 (MUST, risk: 24-hour hold on a first payment)**: built as instant, and marked on Amount, Review, Done and Receipt.

## Open
- **Question for risk, legal and payments:** can the first payment to a new payee be over €100? Which signers have to agree it is up to them.
- **Question for risk, legal and payments:** is the first payment to a new payee instant, or held for 24 hours? If it's held, the Done and Receipt screens need a "sent on 9 December" date and a way to cancel.
- Things I assumed:
  - The payment was sent at 14:32.
  - "Account ending 2063" and "ending 3407" as the masked format.
  - Instant has no fee.
  - The code is 6 digits.
  - The account the money comes from is not shown on the review screen (DEC-0364), but it does appear on the amount screen and the receipt.
  - The exact layout of the shared receipt image is not designed; only the box describing what it contains.
- Not designed: error states, payee name-check mismatch states, the phone's share sheet, dark theme.

## Files
None. I made no changes in the repository. Nothing was recorded in `decisions/drafts/`, because drafts are only written after a person answers the questions above.