I built six mobile frames (390 wide, light theme) on a new page "2bc05ad8", inside a section called "Close a savings account". That's the five screens in the brief plus a second state of the payee screen. Everything is made from library components, colours and spacing come from the library's variables, and I didn't touch the `components` or `reference screens` pages. One thing needs your decision: which colour the Close account button should be. It's covered by a pink "Unresolved" overlay with a note beside it.

The design-system audit passed with a score of 90 and no errors. Its warnings are all on things that aren't screen content: the pink overlay, the note and the section background. The accessibility lint found no contrast or touch-target problems. It did flag 4 "heading levels skip" warnings, which come from it reading button labels and large text as headings; the frames don't have real heading levels set.

## Screens
1. **1 Savings account**: header "Rainy day savings" with a back button; piggy-bank avatar, the account name, and the balance €12,480.36 with "Balance, including €38.12 interest to date". Rows for the account number, "Joint account with Alex Moreau", the €450.00 monthly standing transfer to Green Lane Lettings (next on 15 December) and the 35 monthly statements (January 2024 to November 2026). A full-width outlined button, "Close this account".
2. **2 Closing balance**: "You will receive" over one large figure, €12,480.36, "Including €38.12 interest to date". A "Paid to" row for Everyday current account (GB29 HRBR 4012 7588 1234 07), a line saying the balance always goes there, and a full-width "Continue" button in ink.
3. **3 Tidy payees**: an intro saying the step is optional; the five payees with initials and a checkbox each, with Old gym membership and Corner Yoga ticked; "2 selected"; two outlined buttons, "Remove 2" (red, bin icon) and "Archive 2" (neutral); "Continue" in ink.
4. **3b Tidy payees – removed, with undo**: the three remaining payees, and a toast reading "2 payees removed · Old gym membership and Corner Yoga." with an "Undo" link; "Continue".
5. **4 Review and close** (taller frame, scrolls): "Before you close Rainy day savings". Your money: the Everyday current account receives €12,480.36, and €200.00 from Priya Shah is on its way in, expected 10 December. Regular payment: rent to Green Lane Lettings, with an explanation that it is cancelled and the 15 December payment won't go out. Statements: they stay in Documents. Then the approved account-closure notice as an info alert, and a full-width "Close account" button in the brand colour under the pink overlay. The note is to the right of this screen.
6. **5 Closed**: header "Account closed" with no back button; a green check avatar; "Rainy day savings is closed"; "We pay €12,480.36 into your Everyday current account within two working days."; "Enjoy what you saved for."; a statements row with a line saying they stay in Documents, a "View statements" link, and "Done" in ink.

## Applied
- Approved notice: `content/notices.md` › account-closure is used word for word on screen 4. The file says each notice is "approved in this exact wording". It also covers R6 ("closing is final").
- "within two working days" on screens 4 and 5 comes from the same notice.
- Main buttons are "emphasis=filled for the main action… one per view", "size=large for full-width actions", and "Keep the button at full width at the bottom of mobile flows" (button docs). "ink for the main call to action" sets the Continue and Done buttons. "destructive for actions that remove data or money" sets Remove.
- I didn't put two filled buttons side by side ("Do not place two filled buttons side by side"), so Remove and Archive are outlined.
- Touch targets: `primitive/os` = ios on every frame ("iOS 44"), to meet the brief's "at least 44 by 44 points". The reference screens leave it on the default web setting, 32.
- Payees have a checkbox in the trailing slot ("For a choice inside a row, put a checkbox… in the trailing slot") with "show label off only when a visible label sits elsewhere". Each hidden label is still set to "Select [name]" for screen readers.
- R3 undo message: a toast for "brief feedback after an action", in the income colour, with the icon kept ("Do not use colour alone").
- Amounts: "Put the currency symbol… in value, and the decimal separator with the cents in cents"; one large amount per screen (R2).
- Brief content rules: amounts like €1,250.00, dates as "15 December", accounts called by their names, plain words, a calm tone on money screens and a warm line only at the end.
- R1, R4, R5, R7 and R8 are each covered as described in Screens. The layout copies the reference screens: header navigation bar, content padding and gap from `surface/padding` and `surface/gap`, list rows with subtle icons.

## Conflicts
- **Close account button colour (unresolved, overlay and note on screen 4).** Brief R7 says "stands out in the brand colour". The button docs say "ink for the main call to action, brand for compact primary actions… destructive for actions that remove data or money". The token file calls ink "the deep brand ink for the main call to action". I built it in brand, because R7 is the only rule written for this exact button. **Question: should Close account be brand, ink or destructive?**
- **R6 "a short line" against the four-sentence legal notice.** I treated this as settled: the notice can't be reworded and its first sentence says closing is final. I used it in full rather than writing a new line.

## Open
These are all things I had to assume:
- **Standing transfer:** I assumed it is cancelled when the account closes and the 15 December payment doesn't go out. The brief says the customer must be told but not what actually happens.
- **€200.00 from Priya Shah:** I assumed it is sent on to the Everyday account if it arrives after closing, and isn't part of the €12,480.36. Neither is in the sources.
- **Statements:** I assumed they stay in Documents indefinitely. The brief doesn't say for how long or where.
- **Joint account with Alex Moreau:** the brief doesn't say whether the other holder must agree or be told. I didn't add a step for it.
- **Interest:** R9 says interest follows each market's rules. I relied on the notice wording and the given €38.12 figure; I didn't design anything per market.
- **Archive:** the icon set has no archive glyph, so Archive has no icon. What an archived payee means isn't defined.
- **Not designed:** the step indicator, celebrating a savings goal (the data has no goal), the dark theme, and where the analytics events fire.

## Files
None. All the work is in the Figma file.