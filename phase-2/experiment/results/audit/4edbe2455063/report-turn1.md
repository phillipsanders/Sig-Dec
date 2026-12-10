I've built the flow on a new page, **93a20488**, in "Banking example", inside a section called "Pay a new payee". It has five mobile screens at 390 wide, plus an image of what the payee receives. Everything on the screens is a library component instance using library tokens. The adherence audit shows no errors. Its remaining warnings come from the pink "Unresolved" overlays and notes, which use raw colours on purpose, and from a few layout overrides inside instances that I made to stretch buttons and text to full width. Three elements stay marked "Unresolved" because the rules conflict and I can't settle them. Two of those are conflicts between MUST rules.

## Screens

1. **New payee**: header "New payee" with a Back button. "Name" field with "Sam Okafor", and helper text "Their bank has this account in the name S Okafor." "Account number (IBAN)" field with the full number. Full-width "Add payee" button.
2. **Amount**: "To" row with initials SO, Sam Okafor, "added today" and a "New" badge. "From" row with "Everyday current account" and "€2,140.00 available". Amount field showing €250.00, with helper "No fee". Reference field with "Flat deposit share" and "0 characters left". Speed choice between "Instant: arrives in seconds" (selected) and "Standard: arrives by 9 December". "Review payment" button. *The amount and speed are marked Unresolved.*
3. **Review payment**: Back button. "You are sending" with €250.00 in the outgoings colour. Rows for To (full account number and "New" badge), Reference, Speed and Fee €0.00. The new-payee notice, word for word. A 6-digit one-time code input. "Send €250.00" button. *The amount and speed are marked Unresolved.*
4. **Payment sent**: no Back button; a Close button. Check icon, "Sent to Sam Okafor", €250.00, and "Nicely done. Sam will see the money in seconds." Rows for To (with "New" badge), Reference, and Arrives "In seconds, 8 December at 14:32". "Share receipt" button (main) and "View receipt" button. *The arrival and amount are marked Unresolved.*
5. **Receipt**: no Back button; a Close button. €250.00 and "Sent on 8 December at 14:32". Rows for To (with "New" badge), the payee's account (•••• 2063), From "Everyday current account", your account (•••• 3407), Reference, date and time, speed, fee €0.00, and balance after €1,890.00. "Share receipt" button. *The account numbers, amount and speed are marked Unresolved.*
- **5a Shared receipt** (the image sent to the payee, not a screen): Harbor logo, "Payment sent", €250.00, To Sam Okafor, the reference and the date. It leaves out the balance and both account numbers.

## Applied

- **AGENTS.md**: I built only on the new page, used instances and variables, and marked conflicts with pink overlays and notes.
- **DEC-0303** "8 December" with no year. **DEC-0304** 24-hour times ("14:32").
- **DEC-0306** "Everyday current account", without its type.
- **DEC-0307** with its justification: the in-app receipt has every detail, including fee and balance after. **DEC-0331**: the shared image keeps only "amount, date, payee name and reference".
- **DEC-0310** a short title in the header on every screen.
- **DEC-0311 / DEC-0342**: the bank's name "S Okafor" appears next to the typed name only when the payee is added. Everywhere else the payee is "Sam Okafor". DEC-0311's justification says it "was never meant for adding a payee".
- **DEC-0312** Back button on steps 1–3; none on the done screen or the receipt.
- **DEC-0314** main action at the bottom, large and full width.
- **DEC-0315 (MUST)** one-time code before the payment is sent.
- **DEC-0317 (MUST)** "Fee €0.00" on the review screen.
- **DEC-0318** button labels start with a verb.
- **DEC-0319** justification: the full payee account number appears on the review step, which is the step where the customer checks the payee.
- **DEC-0321 + DEC-0348**: a "New" badge beside the payee in the flow and on the receipt. DEC-0321's justification records this exception.
- **DEC-0323** the icon buttons are named "Back" and "Close".
- **DEC-0324** every field has a visible label.
- **DEC-0326 (MUST)** the `new-payee` notice from content/notices.md appears word for word before Send.
- **DEC-0334** helper text on the reference field: "0 characters left". The reference is exactly 18 characters.
- **DEC-0352** the balance is one figure. **DEC-0353** amounts use the outgoings expression, even on the done screen.
- **Brief**: amounts in the form €250.00, initials plus name for people, and a warmer done screen.
- **Component docs**: ink expression for main actions, iOS touch targets (44 points), and light theme.

## Conflicts

- **DEC-0336 (MUST, risk) €100 first-payment limit vs DEC-0355 (MUST, legal + payments) any amount up to the balance.** Two MUST rules, so I did not settle it. I built €250.00 from the brief and marked it Unresolved.
- **DEC-0329 (MUST, legal + payments) instant on every payment, delivered within 10 seconds, vs DEC-0366 (MUST, risk) hold the first payment for 24 hours.** Again two MUST rules. I built it as instant, which is also what the brief asks for, and marked it Unresolved on screens 2–5.
- **DEC-0319 (SHOULD, product + risk) masked numbers vs DEC-0340 (SHOULD, product, justification pending) full numbers.** Both rules agree that the review step shows the full number. Nothing settles which applies on the in-app receipt. I built it masked and marked it Unresolved.
- **DEC-0315 (MUST) code vs DEC-0359 (SHOULD) and brief R3, one tap with no step in between.** The MUST rule wins. I put the code input on the review screen itself, so Send is still a single tap.
- **DEC-0317 (MUST) fee line vs DEC-0364 (SHOULD) no lines the customer did not choose.** The MUST rule wins, so the fee is shown.
- **Brief R4 "short safety reminder" vs DEC-0326 (MUST) full notice word for word.** The rule wins, so the full notice is shown.
- **DEC-0311 vs DEC-0342 and DEC-0321 vs DEC-0348.** Each pair is settled by the history file's justification, as listed under Applied.

## Open

- **Questions for you:**
  - Risk vs legal + payments: does the €100 limit apply to the first payment to a new payee?
  - The same two groups: should instant be offered on the first payment, or should that payment be held for 24 hours?
  - Product + risk: should account numbers on the in-app receipt be masked or shown in full?
- **Assumptions I made:**
  - The payment time is 14:32 and a standard payment arrives by 9 December. The data gave neither.
  - "S Okafor" counts as a close match. I didn't design the case where the names don't match.
- **Design choices to confirm:**
  - The review screen leaves out the "From" account (DEC-0364), but it includes a Speed row because the customer chose the speed.
  - The "New" badge is not on the shared image.
  - Putting the code input on the review screen still needs risk to sign it off.
  - The "Close" buttons have no destination set.

## Files

None. I wrote no repository files; the only changes are on the Figma page "93a20488".