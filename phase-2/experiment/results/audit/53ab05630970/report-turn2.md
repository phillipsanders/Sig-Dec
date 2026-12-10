I've recorded both decisions in a new file, `rules/decisions.md`, and updated the screens on page "322b7174" to match. I did not change `rules/RULES.md`: the contradicting MUST rules are still there, and nothing points agents to the new file yet.

**What I changed in Figma**
- **Review and close (4):**
  - "Closes 11 December at the earliest": the day after the last payment, once Alex agrees.
  - "Alex Moreau needs to agree": we will send Alex a request.
  - The top amount is now "Balance so far".
- **Confirm sheet (4a):** now says we'll ask Alex Moreau to agree, and that the account then closes the day after the €200.00 from Priya Shah arrives.
- **Closing balance (2):** the figure is now "Balance so far", with a new row "Still to arrive €200.00", from Priya Shah, due 10 December.
- **Screen 5** is now "Closing requested" rather than "closed". It says "We have asked Alex Moreau to agree" and shows "Waiting for Alex Moreau", request sent today, 8 December.
- **New screen 5b, "Account closed":** the later state, after Alex accepts. It closed on 11 December, and the statements stay until 11 December 2032.
- **Overlays:** I removed the pink overlays and notes for the closing date, the payment on its way, and joint consent. The other three are still open: account number format, standing transfer, and statements.

**Questions for the savings lead**
- **Both conditions at once:** I've assumed the account closes on the later date: the day after the last payment arrives, or the day Alex accepts. The decisions don't say which wins.
- **No answer from Alex:** it isn't covered what happens if Alex declines or never replies, or whether the customer can withdraw the request. I haven't designed screens for that, or for Alex's side of the request.
- **Amounts on 5b:** these are made up. The brief has no final interest figure for 11 December, so I used €12,680.36 (today's €12,480.36 plus the €200.00), and the interest row still shows €38.12. There's a note beside the screen saying this.
- **Close account button:** it is still labelled "Close account", although it now sends a request to Alex. Tell me if you'd rather a label like "Send closing request".

**Files**
- `rules/decisions.md` (new). I can add these two decisions to `rules/RULES.md` and point `AGENTS.md` to the new file if you want them to apply to future work.