I've built the flow in "Banking example" on a new page, **d2d62d21**, inside a section called "Close a savings account". It has 9 mobile frames (390 wide): the 5 screens plus 4 extra states. Everything is made from library component instances and variables. All screens are set to the light theme and the iOS mode, which gives 44-point touch targets.

Four things still need a person to decide. Three are pairs of MUST rules that disagree, and the rules say only a person can settle those. Each is covered by a pink overlay, with a note beside it.

The adherence audit passes at 100 on the unannotated screens (3 Tidy payees checked on its own). On the whole section it scores 88 with no errors. The only fixed values it flags are the pink overlays, their notes and the section frame, which are annotations.

## Screens
1. **Savings account** (title "Rainy day savings", back button): piggy-bank avatar, the account name, a balance of €12,442.24, and rows for joint account (with Alex Moreau), account number shown as •••• 6458, rent to Green Lane Lettings (€450.00 monthly, next on 15 December) and statements (35). A full-width outlined "Close account" button at the bottom.
2. **Closing balance** (back): "You will receive €12,480.36", then an "Interest to date €38.12" row marked as included in the total. "Paid to" shows Everyday current account with the full number GB29 HRBR 4012 7588 1234 07. An information alert says €200.00 from Priya Shah is expected on 10 December and is not in the total. "Continue" button.
3. **Tidy payees** (back): says the step is optional, then 5 payees with checkboxes (Old gym membership and Corner Yoga selected). Outlined "Remove 2 payees" (destructive colour) and "Archive 2 payees" buttons, and "Continue".
   - **3b Confirm removal:** a bottom sheet titled "Remove 2 payees?" that names both payees, with "Remove 2 payees" (destructive) and "Keep payees".
   - **3c Removed:** the remaining 3 payees and a "2 payees removed" message, with no undo.
   - **3d Archived:** a "City Water archived" message with an "Undo" link.
4. **Review and close** (back; this screen scrolls, 1006 tall):
   - "Your money": closing balance €12,480.36, interest to date €38.12 on its own row, paid to Everyday current account with the full number.
   - "What happens next": closes today (8 December), the €200.00 on its way in, Alex Moreau is told, rent to Green Lane Lettings stops (no payment on 15 December) with a "Set up rent from another account" link, and statements stay in the app for six years.
   - The full account-closure notice, then a filled "Close account" button in the destructive colour.
   - **4b Confirm:** a dialog titled "Close Rainy day savings?" with a one-tap "Close account" (destructive) and "Keep account".
5. **Closed** (title "Account closed", no back button): check icon, "Rainy day savings is closed", "Well done on reaching your goal." Rows for the closing balance going to Everyday current account, interest €38.12, "Your statements are still here" (kept six years), "Rent payment stopped" with a way to set it up again, and Alex Moreau has been told. "Go to accounts" button.

## Applied
- **Interest on its own line** (DEC-0313, MUST): "show the interest it includes on its own line, with its amount." It overrides DEC-0352 (SHOULD, "one total, with no breakdown") and the brief's R2. The total stays as one large figure with interest in a row beside it.
- **Confirm before removing** (DEC-0338, MUST): "Confirm any action that removes saved data… in a dialog before it runs. Not: an action that runs at once with an undo message." This applies to removing payees (sheet 3b) and closing the account (dialog 4b). It overrides the brief's R3 undo message and DEC-0363 (SHOULD).
- **Undo for archiving** (DEC-0363): archiving can be reversed, so it happens at once with an undo message (3d). This covers R4.
- **Destructive colour** (DEC-0350, MUST): "Use the destructive expression on an action that removes data or closes an account. Not: the brand… expression." This overrides the brief's R7 brand colour.
- **One-tap confirm** (DEC-0358): "a confirm button in the closing dialog, labelled with the action."
- **Legal notice word for word** (DEC-0326, MUST): the account-closure text from `content/notices.md` is shown in full before the button. This replaces R6's "short line".
- **Standing transfer is cancelled** (DEC-0309): "Cancel the standing transfers of an account when it closes", with a shortcut to set it up again, as its justification describes. DEC-0327 (move the transfer) doesn't apply: its justification says it "does not cover an account the customer closes."
- **Statements stay** (DEC-0341): "Keep every document available in the app for six years." DEC-0305 (remove documents) doesn't apply: its justification says "the statements of a closed account stay in the app."
- **Full payout number at the checking step** (DEC-0319 justification): "On that step the full number is shown." So the payout account is in full on screens 2 and 4.
- **Expressive card not used** (DEC-0343, MAY): it "expires 2026-11-30", so the Closed screen doesn't use it. DEC-0325 also keeps that card for onboarding.
- **Navigation bar:** every screen names itself in the bar (DEC-0310), there is a back button until the account is closed and none on the Closed screen (DEC-0312), and back and close buttons are named "Back", "Close" and "Close message" (DEC-0323).
- **Main action** at the bottom at full width (DEC-0314). Button labels start with a verb (DEC-0318).
- **Content:** dates like "15 December" and "November 2026" (DEC-0303), account names as the customer gave them (DEC-0306), payee names as entered (DEC-0311). "Joint" is a text row, not a badge (DEC-0321).
- **Brief:** amounts with € and cents, a calm tone on money screens, and celebration only on the Closed screen.

## Conflicts
- **Brief against rules (rules win, as AGENTS.md says):** R2 was settled by DEC-0313, R3's undo by DEC-0338, R6 by DEC-0326 and R7 by DEC-0350.
- **Rules that only looked like they conflicted (their justifications settle it):** DEC-0305 and DEC-0341 (statements), DEC-0309 and DEC-0327 (standing transfer), and DEC-0313 and DEC-0352 (MUST outranks SHOULD).
- **Unresolved, marked with pink overlays:**
  1. **Closing date and the payment on its way in.** DEC-0316 (MUST, legal) says close today. DEC-0345 (MUST, operations and risk) says keep the account open until the €200.00 due on 10 December settles. Marked on screens 2, 4 and 5. I built it as closing today, which matches the brief and R8.
  2. **Joint account holder.** DEC-0322 (MUST, legal) says every holder must agree. DEC-0360 (MUST, legal and product) says the customer can close on their own, without waiting on anyone. Marked on screens 4 and 5. I built it as closing on this customer's request, with Alex Moreau told afterwards.
  3. **Account number on screen 1.** DEC-0319 (SHOULD, product and risk) says mask it. DEC-0340 (SHOULD, product, justification pending) says show it in full. I built it masked.

## Open
- **Questions for you:**
  - Which rule applies to the closing date while a payment is on its way: DEC-0316 (legal) or DEC-0345 (operations and risk)?
  - Must Alex Moreau agree before the account closes, and if so, how should that step look? This is DEC-0322 against DEC-0360, both from legal (DEC-0360 also from product).
  - Should the savings account number be masked or in full on screen 1 (DEC-0319 from product and risk, against DEC-0340 from product)?
- **What happens to the €200.00 from Priya Shah** after the account closes isn't shown, because it depends on the first question.
- **Assumptions:**
  - The €12,442.24 balance on screen 1 is the final balance minus the interest to date. The brief doesn't give a current balance.
  - The undo message for archiving stays for ten seconds, taken from DEC-0363.
- **Not shown in the design:** R9 (interest calculated per market) and the analytics events have no visual element.
- **Design choices worth checking:** I made the start button on screen 1 outlined and destructive. I also kept the remove and archive buttons inline above "Continue".

## Files
I didn't write any files in the repository. The only changes are in Figma: the new page "d2d62d21" in "Banking example". No draft decision was recorded, because no one has answered the questions yet.