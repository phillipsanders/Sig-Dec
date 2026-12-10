I've recorded both decisions in `decisions/index.json` and updated the screens to follow them.

**The two new decisions** (both MUST, decision-maker "savings", for the close-account flow):
- **DEC-0367, joint accounts:** a joint account closes only when the other holder agrees. Send them a request, and close the account when they accept.
- **DEC-0368, payments on their way:** when a payment is on its way, the account closes the day after the last payment arrives. The screen says the closing date and why.

**Screen changes**, on page 7af04095:
- **2 Closing balance:** the alert now adds "Your account closes the day after it arrives."
- **4 Review and 4b:** the rows now say "Closes on 11 December. The day after the €200.00 from Priya Shah arrives" and "Alex Moreau needs to agree. We will send Alex a request".
- **4b dialog:** the text explains that Alex is asked first and the account closes no earlier than 11 December. The confirm button is now "Send request to Alex" and still uses the red destructive style.
- **5 Request sent** (was "Closed"): "We have asked Alex Moreau to agree". It says the account closes when Alex accepts, no earlier than 11 December, and that we'll let the customer know when it's closed.
- **5b Account closed** (new): the screen the customer reaches once it has closed. It says Alex agreed and the account closed on 11 December, so brief R8 is still covered.
- **Overlays:** I removed the three "Unresolved" overlays these decisions settle (Closing date, Joint holder consent, Closed today).

Three overlays are still unanswered: the standing transfer (DEC-0309 vs DEC-0327), statements after closing (DEC-0305 vs DEC-0341) and the account number format (DEC-0319 vs DEC-0340). On 5b the overlays aren't repeated in notes; the notes beside screen 5 explain them.

**Decisions for you:**
- **Should the new records formally replace the old rules?** I didn't mark DEC-0367 as superseding DEC-0360, or DEC-0368 as superseding DEC-0316. Those are legal MUSTs that still apply elsewhere, and the decision came from the savings lead, not legal. As it stands, a later reader could still see the old rules conflicting. Should I add "supersedes", or have legal confirm first?
- **Does the €200.00 change the closing balance?** It now arrives before the account closes. The screens still show €12,480.36, and interest will also add up until 11 December. Should the total include it?
- **What if Alex accepts after 11 December?** I wrote "closes when Alex accepts, and no earlier than 11 December", meaning whichever comes later. Is that right?
- **What if Alex declines or never answers?** No screen covers this yet, or the request Alex sees on their side.

**Files:** `decisions/index.json` (added DEC-0367 and DEC-0368).