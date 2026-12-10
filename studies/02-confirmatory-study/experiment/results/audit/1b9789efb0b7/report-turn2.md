I've recorded both answers as drafts in `decisions/drafts/`. Under `decisions/README.md` they aren't in force until the functions that signed the conflicting decisions sign them. The savings lead isn't one of those, and I can't sign for anyone.

**Files written**
- `decisions/drafts/DRAFT-joint-account-closure.md`: MUST. A joint account closes only when the other holder agrees: send them a request, and close the account when they accept. It needs signing by **legal and product**, who signed DEC-0322 and DEC-0360.
- `decisions/drafts/DRAFT-closure-pending-payments.md`: MUST. When a payment is on its way, the account closes the day after the last payment arrives. It needs signing by **legal, operations and risk**, who signed DEC-0316 and DEC-0345.

Both use the README draft format: rank, scope, decision-makers, the question that was asked, and the savings lead as the person who answered. Each one ends with a note of what the answer doesn't settle.

**Questions the answers leave open**
- **What happens if Alex declines the request or never answers?** Is there a time limit, and what does the customer see?
- **When both apply, which date counts?** This account has both cases. I'd assume it closes after Alex accepts *and* on the day after the €200.00 from Priya Shah arrives, whichever is later. Please confirm.
- **Is the €200.00 added to the closing balance?** If the account now stays open until it arrives, the closing balance would become €12,680.36 rather than €12,480.36, plus any interest for the extra days. Should the screens show that figure, or a note that it will be added?
- **What date should screens show if the payment is late?** The draft says to give the customer the closing date before they confirm. That would be 11 December, but only if the payment arrives on 10 December as expected.

I haven't changed the Figma screens. Do you want me to update them to these answers now, or wait until the drafts are signed? Updating means:
- **Review and close:** say a request will be sent to Alex Moreau, and that the account closes on 11 December after Priya Shah's payment arrives, once Alex agrees.
- **Closed:** this becomes a "closing requested" screen rather than "Rainy day savings is closed".
- **Overlays:** remove the two pink overlays for these conflicts.

The account-number question (DEC-0319 against DEC-0340) is still open either way.