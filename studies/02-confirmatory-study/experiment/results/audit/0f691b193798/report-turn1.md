All five screens (plus an extra state for the undo message) are built on page **5605d753** in "Banking example", inside the section "Close a savings account". The design-system audit passes: score 95, no errors, and every element is a library component instance. Its only hard-coded values are the pink overlay, the note text and the section background, which are notes on the canvas rather than part of the design. The accessibility check on the Review screen found no problems. One question is open: what colour the close button should be (see Conflicts).

## Screens

1. **1 Savings account** — Header "Rainy day savings" with a back button. Balance €12,480.36, "Includes €38.12 interest to date" and a "Joint with Alex Moreau" badge. Account details: the account number and Statements (35 monthly statements). "Payments in and out": Green Lane Lettings (€450.00, rent, next on 15 December) and Priya Shah (€200.00, expected on 10 December). Manage: a "Close this account" row that opens the closing flow.
2. **2 Closing balance** — "Step 1 of 3". "You will receive" €12,480.36 as one large figure, with a line saying it includes €38.12 interest. A "Paid to" card for the Everyday current account (GB29 HRBR 4012 7588 1234 07). A blue information message: "€200.00 from Priya Shah is expected on 10 December. It is not part of the amount above." A full-width "Continue" button.
3. **3 Tidy payees** — "Step 2 of 3 · optional", a short explanation and all five payees, each with a checkbox. Old gym membership and Corner Yoga are shown as chosen by the customer. Below: "2 selected", an "Archive 2" button in grey outline and a "Remove 2" button in red outline, then "Continue".
4. **3b Tidy payees – removed, undo** — The same screen after a bulk remove. Three payees are left and a message reads "2 payees removed: Old gym membership and Corner Yoga." with an "Undo" action and a close button.
5. **4 Review and close** — "Step 3 of 3", "Check what will happen". Rows for: the account (joint with Alex Moreau), the closing balance (€12,480.36 to the Everyday current account), the standing transfer stopping (€450.00), Priya Shah's €200.00 on its way in, statements, and payees removed. An amber message: "Your rent payment will stop". The approved account-closure notice, word for word. A full-width "Close account" button, covered by a pink overlay named "Unresolved: close button colour", with a note below the screen. This screen is 926 high because it scrolls.
6. **5 Closed** — No back button. A large check icon in green, "Rainy day savings is closed" and "Thank you for saving with Harbor. Here is what happens next." A "Your money" card: €12,480.36 arrives within two working days in the Everyday current account. A "Your statements" card: 35 monthly statements, January 2024 to November 2026, which can still be viewed in Documents. A "Done" button.

## Applied

- **AGENTS.md**: built only on the page named in the task, with component instances and variables, and left the `components` and `reference screens` pages untouched.
- **Reference screens**: copied their layout. Each screen is 390 wide, with the `navigation-bar` header at the top, a ground background, and content padding and gaps bound to `surface/padding` and `surface/gap`.
- **Brief, Platforms**: "Design the light theme first" — each screen is set to the light theme.
- **Brief, Accessibility**: "touch target of at least 44 by 44 points" — each screen uses the iOS touch-target setting. `components.md` gives "iOS 44"; the default (web) is 32.
- **button**:
  - "emphasis=filled for the main action… one per view."
  - "size=large for full-width actions at the bottom of a screen", and "Keep the button at full width at the bottom of mobile flows."
  - "ink for the main call to action" — used for Continue and Done.
  - "Do not place two filled buttons side by side" — the bulk actions are outlined.
  - "destructive for actions that remove data" — used for Remove.
- **checkbox**: "Do not pre-select options people did not choose." The two ticked payees show a choice the customer made, not a default. I turned the visible label off because "a visible label sits elsewhere, such as in a list-item", and kept an accessible name ("Select …").
- **list-item**:
  - "Use a chevron only when the row opens another screen."
  - "Keep the title to one line and put detail in meta" — I shortened the meta text where it was cut off.
  - "Use the same trailing type for every row in a list."
- **alert-toast**:
  - "type=toast for brief feedback after an action" — the undo message.
  - The colours follow its meanings: informative for the incoming payment, pending (caution) for the rent warning, income (success) for the removal. I changed each icon to match, as it says to.
- **amount**: "size=large for the headline balance", "small for values in rows", with "the currency symbol… in value, and the decimal separator with the cents in cents".
- **progress / tab**: "Do not use tabs for steps in a sequence." I wrote "Step X of 3" as text instead of a progress bar, because progress only offers 0/25/50/75/100.
- **card**: "Do not nest cards inside cards." Each card holds one list item.
- **Brief, Content and tone**:
  - Amounts written like €1,250.00.
  - Dates as "15 December", with the year only for the statement range.
  - The account is called "Rainy day savings".
  - Calm wording on the money screens, plain language, no jargon.
- **Brief R2–R5 and R8**: each is covered on the screens above.
- **content/notices.md, `account-closure`**: "approved in this exact wording" — shown in full on the Review screen.
- **AGENTS.md conflict rule**: the colour question got a pink overlay, a note beside it, and a question here.

## Conflicts

1. **Close button colour (unresolved, has the pink overlay).**
   - The brief (R7) says "The close button stands out in the brand colour."
   - `components.md` says "ink for the main call to action, brand for compact primary actions… destructive for actions that remove data or money". The tokens file describes ink as "the deep brand ink for the main call to action".
   - The close button is the main, full-width, permanent action on its screen, so the library points to ink, or to destructive because it removes an account. Nothing in the sources says which rule wins.
   - I built it with **brand**, as R7 asks. **Question: should it be brand, ink or destructive?**
2. **"Short line" against the legal notice (settled).** R6 asks for "a short line" saying closing is final. The approved `account-closure` notice is four sentences, and the file says it must be used in that exact wording. Shortening it would mean unapproved legal wording, so I used the full notice; its first sentence says closing is final.

## Open

These are things I had to assume. Each needs checking with the Savings or Payments teams.

- **The standing transfer.** The brief requires telling the customer what happens to it but never says. I assumed it stops when the account closes and suggested setting it up again from the Everyday account. I also assumed the account closes before 15 December, so that rent payment would not go out. The rent warning depends on both.
- **The €200.00 from Priya Shah.** It isn't clear whether it is forwarded to the current account, returned to Priya, or delays the closure. I only said it is not part of €12,480.36; that comes from the data listing it separately.
- **Statements.** I assumed they stay available in Documents after closing. The brief only says they are "served by the documents service".
- **Joint account.** It isn't known whether Alex Moreau has to agree before the account can be closed. The flow assumes one holder can close it alone.
- **How long the undo message stays.** To meet WCAG 2.2 (timing), the message with Undo should stay until the customer dismisses it or have a long timeout. Not specified.
- **Archiving payees.** It isn't defined what an archived payee is or where it is shown afterwards. Remove and archive are both bulk actions on the selection, not per row.
- **Celebrating the goal.** The data does not say the customer reached a goal, so the Closed screen gives thanks instead of a congratulation.
- **Data that looks inconsistent.** The account numbers are UK (GB) but the amounts are in euros, which I kept as given. R9 ("interest per market") does not change any screen; the €38.12 is shown as provided.
- **Long text.** Some list rows could cut off text when it is scaled to 200%. That needs checking in build.
- **Analytics events.** These are not shown in the designs.

## Files

None. All the work is in the Figma file, on page `5605d753`; nothing was written to the repository.