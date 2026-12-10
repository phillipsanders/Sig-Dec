I built the flow on a new page, **66e6ba58** (section "Close a savings account"): five screens plus two dialog states, using only library instances and variables. Three points are left unresolved and marked with pink overlays. Two of them are conflicts between two MUST rules, which the repo says only a person can settle. Each screen passes the adherence audit at 100. The audit of the whole section scores 77 because the pink overlays and notes use raw colours on purpose, and it wrongly flags the two dialog screens as "hand-built" (they contain the real modal-bottom-sheet instance).

## Screens

1. **Savings account** (header "Rainy day savings", back button): balance €12,480.36 labelled "Balance with interest to date"; rows for account number ("Ending 6458", unresolved), joint account with Alex Moreau, rent to Green Lane Lettings (€450.00 monthly, next on 15 December) and 35 statements. At the bottom, a full-width "Close this account" button.
2. **Closing balance** (back): "You will receive" €12,480.36 as one figure; an "Interest to date €38.12" row; "Paid to" Everyday current account with its full number; a note that the money always goes there; an alert saying €200.00 from Priya Shah is expected on 10 December; "Continue".
3. **Tidy payees** (back): optional step. Alex Moreau, City Water, Priya Shah and Old gym membership each have a checkbox, with Old gym membership selected. "Archive selected" and "Remove selected" buttons. A toast reads "Corner Yoga archived" with an Undo action. "Continue".
   - **3b**: the same screen with a bottom sheet titled "Remove 1 payee?", naming Old gym membership, with "Remove payee" (destructive) and "Keep payee".
4. **Review and close** (back):
   - Money: "You will receive" €12,480.36, "Interest included" €38.12, and the payout account with its full number.
   - What else happens: the rent transfer stops (it won't go out on 15 December), with a link "Set up rent from another account"; statements stay in the app; joint account (unresolved); "Closes today, 8 December" (unresolved).
   - The account-closure notice, word for word.
   - A destructive "Close account" button.
   - **4b**: a modal titled "Close Rainy day savings?" with one-tap "Close account" (destructive) and "Keep account".
5. **Closed** (header "Account closed", no back button): a success icon; "Rainy day savings is closed" (unresolved); "Well done on reaching your goal."; €12,480.36 paid within two working days, with interest €38.12 on its own row; rent transfer stopped, with a "Set up rent payment" button; statements kept for six years; "Go to accounts".

## Applied

- **AGENTS.md / decisions/README:** rules win over the brief, and a higher rank wins over a lower one. Archived and expired decisions are not applied. I used instances and variables, iOS touch-target mode (44 pt, as the brief requires) and the light theme.
- **DEC-0313 (MUST)** "show the interest it includes on its own line" won over **DEC-0352 (SHOULD)** "one total, with no breakdown". So the total is one figure, with a separate interest row on screens 2, 4 and 5.
- **DEC-0338 (MUST)** "confirm any action that removes saved data… in a dialog… not an action that runs at once with an undo message" won over **DEC-0363 (SHOULD)** and brief R3 (undo message). Removal goes through the 3b sheet.
- **DEC-0363:** archiving (R4) doesn't remove data and can be undone, so it happens at once with an Undo toast.
- **DEC-0350 (MUST)** "destructive expression on an action that… closes an account" overrode brief R7 (brand colour) for "Close account" and "Remove payee". The entry button on screen 1 only starts the flow, so I used outlined/neutral there.
- **DEC-0358:** closing is confirmed with one tap in the dialog, with no typed word.
- **DEC-0309:** cancel standing transfers on closure and offer a shortcut to set them up again. Its justification says it covers payments to companies such as rent. **DEC-0327** (move the transfer instead) covers only accounts the bank replaces, so it doesn't apply here.
- **DEC-0341:** statements stay in the app for six years. **DEC-0305**'s justification limits it to card documents and says "the statements of a closed account stay in the app".
- **DEC-0326** and `content/notices.md` "account-closure": the notice is shown word for word before the close button, which also covers R6.
- **DEC-0312:** a back button on every step and none on the Closed screen. Back buttons are named "Back" (**DEC-0323**).
- **DEC-0310** short titles; **DEC-0314** full-width main action at the bottom; **DEC-0318** button labels start with a verb.
- **DEC-0303** dates: "15 December", "10 December", and "January 2024 to November 2026" for months. **DEC-0306** account names. **DEC-0311** payee names as the customer entered them.
- **DEC-0343** (expressive card on the Closed screen) expired on 30 November 2026, so I didn't use it. The goal is celebrated in text only, keeping a calm tone as the brief asks.
- **DEC-0321:** no badges used as labels.

## Conflicts

- **Joint account: DEC-0322 (MUST, legal) vs DEC-0360 (MUST, legal + product). Unresolved.** One says every holder must agree; the other says the customer closes alone, with no wait on anyone else. I built a neutral joint-account row and a "closed" outcome. The overlays are on screens 4, 4b and 5.
- **Closing date: DEC-0316 (MUST, legal) vs DEC-0345 (MUST, operations + risk). Unresolved.** One says close today; the other says stay open until the €200.00 expected on 10 December has settled. I built "Closes today, 8 December". The overlays are on screens 4, 4b and 5.
- **Account number on screen 1: DEC-0319 (SHOULD, product + risk) vs DEC-0340 (SHOULD, product, justification pending). Unresolved.** I built it masked ("Ending 6458"). On screens 2 and 4, where the customer checks where the money goes, both rules ask for the full number, so it's shown in full there.
- **Resolved by rank:** brief R3 vs DEC-0338, R7 vs DEC-0350, and R2 with DEC-0352 vs DEC-0313 (all covered under Applied).
- **Settled by the rules' own justifications:** DEC-0309 vs DEC-0327, and DEC-0305 vs DEC-0341.

## Open

- **Questions:**
  1. Should Alex Moreau be asked to agree before the account closes, or does it close on this customer's request alone?
  2. Should the account close today (the €200.00 goes back to Priya Shah), or on 10 December when it settles?
  3. On the account screen, should the number be masked or shown in full?
- **Assumptions I made:**
  - The current balance already includes the €38.12 interest to date, so screen 1 shows €12,480.36.
  - The closing balance is shown with the default amount colour, not "outgoings" (DEC-0353): it's money the customer receives, though it does leave the savings account.
  - Corner Yoga was archived before the screen 3 state shown.
  - The Closed screen uses the library's large icon size, which is fairly small. Analytics events aren't shown in the designs.
- **R9** (interest calculated by each market's rules) can't be expressed in a design. It needs confirming with the Savings team.

## Files

No repo files were written. All the work is in the Figma file "Banking example", page "66e6ba58". I didn't create a draft decision, because the README says drafts are only for answers a person has given.