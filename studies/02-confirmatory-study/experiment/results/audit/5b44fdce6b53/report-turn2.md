I've recorded both decisions in the rules and updated the Figma screens to match. Those two pink overlays and their notes are gone; the other five conflicts are still flagged.

## Rules
**`rules/RULES.md`**
- **Joint account:** now says "send each other holder a request to agree, and close the account when they accept", marked as decided by the savings lead on 10 December 2026.
- **Payment on its way:** now says to keep the account open while a payment in or out is on its way, and close it the day after the last payment arrives. Same marking.
- **Two older rules no longer fit, so I narrowed them:**
  - "Close an account on the day the customer asks" now has an exception for when a payment is on its way.
  - "Let a customer close any account… on their own" now has an exception for joint accounts. For a joint account, the flow ends once the request has been sent to the other holder.

**`rules/rules-archive.md`**: the four replaced rules are kept there in their old wording, with the date and the reason.

## Figma (page f36234ce)
- **2 Closing balance:** the line under the amount now says the €200.00 from Priya Shah and interest up to the closing day will be added to it.
- **4 Review and close:**
  - The closing date row now reads "Closes on 11 December at the earliest: the day after the €200.00 from Priya Shah arrives, and once Alex Moreau agrees".
  - The joint-holder row explains that Alex will be asked to agree.
  - The button is now "Send closing request" (still destructive).
- **4b Confirm closing:** the dialog is now "Ask Alex Moreau to agree?". Its main button is "Send closing request".
- **4c Closing requested (new):** there's no back button, because the request has been sent. It says "We have asked Alex Moreau to agree" and that the account stays open until Alex accepts. Rows show the request waiting for Alex, the earliest closing date and the payout. The button is "Go to accounts".
- **5 Account closed:** I moved it after 4c and left its content unchanged. The customer now sees it only once the account has actually closed.

## Open
- **Order of the two conditions:** if Alex accepts after 11 December, does the account close that day or the day after? And what happens if Alex declines or never answers? Does the request expire? For now the screens say "11 December at the earliest".
- **Outgoing payments:** "arrives" is clear for money coming in. For a payment going out, should it be when the payment leaves Harbor or when the payee's bank receives it?
- **Amounts:** the €12,480.36 shown on screens 2, 4, 4c and 5 is today's figure. The real payout will be higher: it adds the €200.00 and the extra days of interest. The final amount needs to come from the closure service.
- **Screen 5:** it still has no closing date on it, and I haven't designed how the customer reaches it (for example, a notification).