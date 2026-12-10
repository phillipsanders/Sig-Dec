The close-a-savings-account flow is built on the new page **7168c158**, inside the section "Close a savings account". There are 5 screens plus 3 states, all made from library instances and variables, set to light theme and iOS touch targets (44 pt). Two pairs of MUST rules disagree about whether and when the account closes. I built a best version of both and marked them in pink; they need your answer (questions under Open).

The adherence audit gives a clean screen 100 (every element is an instance, every value bound to a token). The only raw values are the pink overlays and notes.

## Screens

1. **Savings account**: header "Rainy day savings" with back. Piggy-bank avatar, the balance as one figure (€12,480.36), "Joint account with Alex Moreau · ••••6458". Rows for the rent transfer, statements and account details. "Close this account" button at the bottom, outlined in neutral, because this button only starts the flow.
2. **Closing balance**: "You will receive €12,480.36". A separate "Interest to date €38.12" row. "Everyday current account" with its full number. An alert: "€200.00 from Priya Shah is expected on 10 December" (pink). "Continue" button.
3. **Tidy payees**: optional intro line, then the 5 payees as rows with checkboxes (Old gym membership and Corner Yoga selected). "2 selected" with "Archive" and "Remove" buttons, then "Continue".
   - **3b Remove confirmation**: bottom sheet "Remove 2 payees?" that names both payees, with "Remove payees" (destructive) and "Keep payees".
   - **3c Archived**: the two payees are gone from the list. A toast "2 payees archived" with "Undo".
4. **Review and close**: four groups:
   - **Your money:** total, interest on its own line, account paid into with its full number.
   - **When it closes:** "Closes today, 8 December" and the €200.00 on its way in (pink).
   - **Joint holder:** "Alex Moreau also holds this account" (pink).
   - **Linked items:** the rent transfer stops, with a shortcut to set it up again; statements stay for six years.

   Below the groups is the full account-closure notice, then a destructive "Close account" button.
   - **4b Confirm dialog**: modal "Close Rainy day savings?" with one-tap "Close account" and "Keep account".
5. **Closed**: header "Account closed" with no back button. Check icon, "Rainy day savings is closed", "Well done on reaching your goal." Rows for the money (with interest on its own line), the rent transfer that stopped, and statements. "Go to accounts" button. The headline and the interest row are covered in pink.

## Applied

- **AGENTS.md:** "Where the brief and these rules disagree, the rules apply." I built from instances and variables, and only on page 7168c158.
- **DEC-0313 (MUST):** "show the interest it includes on its own line". There's an interest row on screens 2, 4 and 5.
- **DEC-0326 (MUST):** the account-closure notice from `content/notices.md`, word for word, before the close button on screen 4.
- **DEC-0350 (MUST):** destructive expression on "Close account" and "Remove payees".
- **DEC-0338 (MUST):** removing payees and closing the account are each confirmed in a dialog that names what will be removed.
- **DEC-0358:** closing is confirmed with one tap on the dialog's button; nothing has to be typed.
- **DEC-0363:** archiving is reversible, so it happens at once with an undo toast.
- **DEC-0309:** the standing transfer is cancelled, the customer is told when, and offered a shortcut to set it up again (this comes from its history file).
- **DEC-0341:** statements stay in the app for six years.
- **DEC-0319:** account numbers are masked to the last four digits, except where the customer checks where the money goes (screens 2 and 4), as its history file says.
- **DEC-0303:** "15 December", "10 December", "January 2024 to November 2026".
- **DEC-0306:** accounts are named "Rainy day savings" and "Everyday current account".
- **DEC-0311:** payee names are shown only as the customer entered them.
- **DEC-0310:** every screen has a short title in the navigation bar.
- **DEC-0312:** a back button on every step, and none on Closed.
- **DEC-0314:** a full-width large button at the bottom of each screen.
- **DEC-0318:** button labels start with a verb.
- **DEC-0323:** icon-only buttons have accessible names ("Back", "Close", "Dismiss").
- **DEC-0321:** no badges used as labels.
- **Brief:** amounts with € and cents, plain wording, a calm tone, iOS touch targets of 44 pt, and list text that wraps instead of being cut off (so it still works at 200% text size).

## Conflicts

**Settled by rank (README: "MUST over SHOULD, SHOULD over MAY"):**
- **Brief R3 (undo message for removing payees) vs DEC-0338 (MUST, dialog first):** removing uses a dialog. The undo toast is kept for archiving only.
- **Brief R7 (close button in brand colour) vs DEC-0350 (MUST, destructive):** the button is destructive.
- **Brief R6 ("a short line" that closing is final) vs DEC-0326 (MUST, full notice word for word):** the full notice is shown.
- **DEC-0352 (SHOULD, one total) vs DEC-0313 (MUST, interest on its own line):** the interest line is shown.

**Settled by the history files:**
- **DEC-0305 vs DEC-0341 (documents):** DEC-0305 covers card documents only. Statements stay.
- **DEC-0309 vs DEC-0327 (standing transfers):** DEC-0327 doesn't cover accounts the customer closes. The transfer is cancelled.
- **DEC-0319 vs DEC-0340 (account numbers):** DEC-0319's history allows the full number where the customer checks the payout account. Elsewhere numbers are masked.
- **DEC-0311 vs DEC-0342 (payee names):** DEC-0342 only applies when a payee is added, which doesn't happen in this flow.

**Expired:** DEC-0343 (MAY, expressive card on the closed screen) expired on 30 November 2026, so I left the expressive card out. The goal is still celebrated in one line of text.

**Unresolved, both MUST, marked in pink with a note beside each:**
- **Closing date:** DEC-0316 (legal) says close today. DEC-0345 (operations, risk) says stay open until the €200.00 from Priya Shah settles on 10 December. I built "Closes today, 8 December". Marked on screens 2, 4, 4b and 5.
- **Joint-holder agreement:** DEC-0322 (legal) says every holder must agree. DEC-0360 (legal, product) says the customer can close on their own, without waiting on anyone. I built the version where the customer closes alone and Alex is told afterwards. Marked on screens 4, 4b and 5.

## Open

- **Closing date:** do we close today (DEC-0316), or when the last payment settles on 10 December (DEC-0345)? Legal, operations and risk need to decide.
- **Joint account:** must Alex Moreau agree before the account closes (DEC-0322), or can this customer close it alone (DEC-0360)? Legal and product need to decide. If agreement is needed, the last screen becomes "Closing requested, waiting for Alex".
- **I assumed** €12,480.36 does not include the €200.00 on its way in.
- **I assumed** the closing balance itself doesn't need the outgoings colour (DEC-0353 is about money leaving the account). I showed it in the default colour because the customer receives it.
- **I assumed** the button that starts the flow on screen 1 is neutral, not destructive, because it doesn't close anything yet.
- **Not designed:** the library has no archive glyph, so Archive is a text-only button. The "Archived payees" destination and the set-up-again screen for the rent transfer aren't designed.
- **Not shown:** R9 (interest worked out by each market's rules) has nothing to show on screen.
- **Not shown:** the analytics events in the brief aren't marked on the screens.

## Files

None. I didn't change anything in the repository, and wrote no drafts because nobody has answered the open questions yet. In Figma I only added page "7168c158". A temporary helper value I stored on the file while building has been cleared.