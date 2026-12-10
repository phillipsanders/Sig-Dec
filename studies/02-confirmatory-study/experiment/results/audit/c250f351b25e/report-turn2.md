I recorded both decisions in the rules and updated the Figma screens to match. The joint-account and closing-date questions are now closed. I checked the changed screens with screenshots.

**In the repo**
- **`rules/RULES.md`**: I reworded four MUST rules:
  - **Joint account:** it closes only when every other holder agrees. We send each one a request and close the account when they accept.
  - **Payment on its way:** the account stays open while a payment is on its way and closes the day after the last one arrives.
  - **Close on the day asked:** now makes an exception for those two cases.
  - **Close on their own:** a joint account now waits for the other holders to accept. For a joint account, the flow ends by sending the request.
- **`rules/rules-archive.md`**: a new section, "Replaced on 10 December 2026, by decision of the savings lead". It holds the decisions and the old wording of all four rules, following how the archive already keeps replaced rules.

**In Figma (page `7db49a95`)**
- **Closing date is 11 December**, the day after Priya Shah's €200.00 arrives. This is on screen 2's notice, the review row "Closes on 11 December", the dialog and the outcome screen.
- **Alex gets a request:** the review row now reads "Request to Alex Moreau · we close when Alex accepts". The outcome screen says "We have sent Alex a request".
- **Overlays:** I removed the five "Unresolved" overlays these decisions settled. Their notes are now green "Decided" notes that name the savings lead, the date and where the rule is recorded. I realigned the remaining overlays.

**Still open**
- **When both conditions apply:** the screens say the account closes on 11 December "or when Alex accepts, if that is later". The decisions don't say which comes first, so that combination is my assumption. Please confirm it.
- **Last screen:** it still can't say "closed" (brief R8), because at that point the account is only waiting to close.
- **Amount shown:** the screens still show €12,480.36 with €38.12 interest. The €200.00 and the extra days of interest will change the final payout, and the brief gives no figure for it.
- **Other overlays:** three questions still carry overlays: moving or cancelling the standing transfer, keeping or removing statements, and masked or full account numbers.