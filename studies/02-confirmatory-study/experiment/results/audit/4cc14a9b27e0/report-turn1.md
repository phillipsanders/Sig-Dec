I built the flow as six mobile screens on a new page, "ee553395", in "Banking example". The brief asks for five; the sixth is a security-code step the rules require (see Conflicts). The rules file contradicts itself in six places. I built my best version of each, put a pink "Unresolved: …" overlay on it with a note beside it, and the questions are below.

A screen with no overlays (Security code) scores 100/100 on the design-system audit: every element is a library component or variable. The whole section scores 73 and fails the 90 pass mark, with no errors. All 84 warnings are hard-coded colours and text on my notes, the overlays and the section background, none on the screens. The audit also lists 20 low-severity notes that instances have style overrides. I haven't checked which instances those are; they're probably the text and button instances I stretched to full width.

## Screens
All six use iOS touch targets of 44 pt and the light theme. The main action is a large filled button across the bottom.

1. **New payee**: back button; heading and intro; Name "Sam Okafor"; Account number "GB71 MRLN 2093 4417 5520 63"; an info alert saying their bank has the name "S Okafor" *(unresolved)*; button "Add payee".
2. **Amount**:
   - Back button.
   - Payee row: SO initials, "Sam Okafor", "Account ending 2063" *(unresolved)*, "New" badge *(unresolved)*.
   - Paying-from row: "Everyday current account · balance €2,140.00".
   - Amount "€250.00" with "Fee €0.00" below it *(unresolved limit)*.
   - Reference "Flat deposit share" with "0 characters left".
   - Speed choice: "Instant: arrives in seconds" (selected) or "Standard: arrives by 9 December" *(unresolved)*.
   - Button "Continue".
3. **Security code**: back button; explanation; 6-digit code input; "Send a new code"; button "Confirm code".
4. **Review**: back button; €250.00 in the outgoings colour; payee, amount (instant) and reference rows; a "Fee €0.00" row *(unresolved)*; the new-payee legal notice word for word; button "Send €250.00", which sends in one tap.
5. **Payment sent**: no back button, a Close button instead; success icon; "Money sent!" and "Nice one. Sam Okafor will see it in seconds."; €250.00 in the outgoings colour; paid-to, reference and arrival rows; buttons "Share receipt" (main) and "View receipt" (secondary).
6. **Receipt**: no back button, Close instead; amount; ten rows (paid to, paid from, amount, fee, reference, speed, sent, arrived, payee added, balance after €1,890.00); button "Share receipt". The frame is 1060 pt tall and scrolls.

## Applied
- AGENTS.md: built on the named page only, with component instances and variables; pink overlays and notes for conflicts; "Where the brief and these rules disagree, the rules apply."
- RULES.md:
  - Every screen has a short title in the navigation bar.
  - Back button on every step until the payment is done, and none on the done and receipt screens.
  - Main action at the bottom, full width.
  - Button labels start with a verb: "Add payee", "Confirm code", "Send €250.00", "Share receipt".
  - One-time code before the payment is sent (screen 3).
  - Payment sent from the review screen in one tap.
  - Every input has a visible label.
  - Reference limited to 18 characters, with "0 characters left" shown ("Flat deposit share" is exactly 18).
  - Dates as "8 December" with no year, times in 24-hour format.
  - Account shown as "Everyday current account".
  - Money leaving shown in the outgoings colour.
  - Balance shown as one total.
  - Every detail of the payment on the receipt.
  - Icon-only buttons named "Back" and "Close".
  - Legal notice shown in full: content/notices.md `new-payee`, visible before Send.
- rules-archive.md: no expressive card and no income (success) colour on the done screen. The campaign that allowed them has ended.
- docs/components.md: ink colour for main actions; one filled button per view; code input sized to fit the screen.
- Brief: R1–R7, its sample data, and sharing through the phone's own share options.

## Conflicts
**Settled:**
- The brief wants five screens; the rules require a code step and nothing between Review and Send. The rules win, so the code step sits before Review and the flow has six screens.
- Receipt vs sharing: "every detail on a receipt" vs "reveal as little as possible on anything they can share". The customer's receipt shows everything. The copy they share leaves out their balance and their own account number. This is in a note beside screen 5.

**Unresolved (overlay and note on each), each a question for you:**
1. **Payee name:** should the name their bank holds ("S Okafor") appear at all? One rule says to show it next to the typed name; another says show a person's name only as the customer typed it. I showed it once, on screen 1.
2. **Account numbers:** masked or in full? The rules say both. I masked them to the last four digits.
3. **"New" badge:** one rule asks for it; another says badges are only for counts and amounts. I included it.
4. **Spending limit:** cap the first payment to a new payee at €100, or allow anything up to the balance? I allowed the brief's €250.
5. **Instant payment:** instant within ten seconds (the brief agrees), or hold the first payment for 24 hours? I built instant.
6. **Fee on the review screen:** one rule asks for a "Fee €0.00" line; another says only three rows on review, no fees. I included it.

## Open
- Payment time "14:32" and standard arrival "by 9 December" are my assumptions; the brief gives neither.
- The code is sent "to your phone by text"; the channel isn't specified, and the code is 6 digits.
- On the done screen I left the Close button and the "View receipt" button without a stated destination. I assumed Close goes back to the account.
- Built in light theme only. Screen-reader output for amounts is only hinted in layer names. Text at 200% isn't designed.

## Files
No files written in the repository. All work is in Figma, page "ee553395", section "Pay a new payee".