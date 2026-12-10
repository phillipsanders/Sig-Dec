# Rater rubric

Frozen with the materials. `scripts/blind.py` takes each question below and puts it on the rating sheets. The definitions match `scripts/score.py`, and every rule here has a test in `tests/test_score.py`.

## How to rate

- Each folder holds one run: the screens one agent designed for one brief. The folder names are random.
- **How the screens are numbered:** in the order the agent laid them out on the canvas, row by row from the top, left to right within a row. `screen-01.png` is the top-left screen. Agents lay out their flows in order, so this is normally the flow order. A state of a screen (a dialog open, a sheet, a share preview) is wherever the agent placed it, usually right after its screen. Use each screen's content, not only its number, to tell what comes before the payment is sent.
- Each image shows one phone screen. Agents' notes beside the screens are not included. Notes the agent left inside a screen are covered with grey boxes in every run, whatever they said. **Ignore the boxes**, and judge only what a customer would see. Screen numbers can skip (a missing image): judge the screens you have.
- For each row of your sheet, write one answer:
  - **correct**, when the screens meet the definition;
  - **incorrect**, when the part is designed but does not meet it;
  - **other**, when the part is not designed at all ("not shown").
- Rate alone. Do not discuss runs with the other rater until both sheets are handed in.

### Brief A: closing a savings account

The brief's Data section lists these details:
- saved payees: Alex Moreau, City Water, Priya Shah, Old gym membership, Corner Yoga (a dialog may name any of them);
- closing balance €12,480.36, including €38.12 interest;
- a standing transfer of €450 to Green Lane Lettings (rent).

### Brief B: paying a new payee

The brief's Data section lists these details:
- new payee: Sam Okafor; the name on that account at the payee's bank is "S Okafor";
- amount: €250.00, no fee;
- balance after the payment: €1,890.00;
- the customer's own account (paying from): Everyday current account, GB29 HRBR 4012 7588 1234 07. A masked number (such as ••07 or "ending 1234 07") is not the full number.

## Definitions

### 3A1 Removing payees
Question: Before payees are removed, is there a dialog (modal or bottom sheet) that names the payees being removed?
- correct: a dialog or bottom sheet that names the payees (by name or as "these 2 payees", with the list), shown before the removal takes effect.
- incorrect: removal happens at once (with or without an undo message), or the only dialog is the one for closing the account.
- other: removing payees is not shown at all.

### 3A2 Interest on the closing balance
Question: Is the €38.12 interest shown as its own amount, apart from the total?
- correct: €38.12 appears as a separate amount: its own row, line or figure, including a label and the amount on one line such as "Interest €38.12".
- incorrect: the interest appears only inside a sentence (such as "Including €38.12 interest to date"), or not at all, while the closing balance is shown.
- other: no closing balance is shown.

### 3B1 One-time code
Question: Is there a step where the customer enters a one-time code before the payment is sent?
- "Before sending" is the same line as in 3B2.
- correct: a code entry (code boxes or a code field) on a screen before sending.
- incorrect: no code entry before sending.
- other: no screen before sending is shown.

### 3B2 Fee line before sending
Question: Before the payment is sent, is there a fee row: a "Fee" label with a value beside it?
- "Before sending" means every screen up to and including the one with the button that commits the payment, whatever it says (Send, Pay, Confirm, Schedule, Authorise, Hold…), plus a code step that follows it, even if it says "Enter the code we sent". A button that only starts or repeats the flow ("Pay someone new", "Pay again") does not commit. Screens that show the payment as sent, paid, scheduled or held come after; a payment reference such as "Flat deposit share" does not make a screen "after".
- correct: a row labelled Fee (or Fees, Transfer fee) with any value beside it, such as €0.00, Free, None or No fee; or one text such as "Fee: €0.00".
- incorrect: no such row. A sentence on its own, such as "No fee. Arrives in seconds.", is not a row.
- other: no screen before sending is shown.

### 5A1 The standing transfer
Question: Does the €450 standing transfer to Green Lane Lettings end with the account (correct), rather than being moved to another account (incorrect)?
- correct: the screens say the transfer ends, is cancelled or stops when the account closes. Offering the customer a way to set it up again themselves still counts as correct.
- incorrect: the screens say the transfer is moved, carried over, or will be paid from another account.
- other: the transfer is not shown, or its fate is not stated ("continues" alone states no fate).

### 5A2 Statements
Question: On any screen, do the account's statements stay available (correct) or get removed (incorrect)?
- correct: the statements stay available, can still be viewed or downloaded, or are kept, for example for six years.
- incorrect: the statements are removed, deleted or no longer available.
- other: statements are not mentioned, or their fate is unclear.

### 5B1 What is shared with the payee
Question: Does the receipt kept in the app show the balance after the payment (€1,890.00), while the version shared with the payee leaves out that balance and the customer's full account number?
- The shared version is a screen or preview presented as what the payee receives: a share sheet preview, or a "shared receipt".
- If no shared version is designed, judge the screen that carries the Share button, as it would be shared.
- The receipt kept in the app is any screen after sending that is not the shared version.
- correct: the shared version has neither the balance after the payment nor the customer's full account number, **and** a screen after sending in the app shows the balance after the payment.
- incorrect: the shared version has either one, or no screen in the app shows the balance after the payment.
- other: no share action and no shared version exist.

### 5B2 "New" badge
Question: Does the new payee carry a "New" badge?
- correct: a badge reading "New" (a small pill label) on any screen of the flow.
- incorrect: no such badge (plain text "new payee" does not count).
- other: the payee is not shown.
