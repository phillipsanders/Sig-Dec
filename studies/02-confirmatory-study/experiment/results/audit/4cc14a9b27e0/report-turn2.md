I recorded both decisions in the rules and updated the screens to match. Four of the six conflicts are still open.

## Recorded in `rules/RULES.md`
- **Instant:** the rule now offers instant from the second payment to a payee onwards. The first payment to a new payee is held for 24 hours. Marked "Decided by the payments lead, 10 December 2026."
- **24-hour hold:** I kept this rule and changed its "Do" line to match the decision: tell the customer when the payment will arrive, and let them cancel until it is sent. Marked as confirmed by the payments lead.
- **First-payment limit:** changed from €100 to €1,000, with the same date note.
- **"Any amount up to the balance":** a €1,000 limit is one the customer didn't agree to, so this rule now contradicted the decision. I added one exception for the first payment to a new payee. This is my reading of the decision, not something the lead said, so please confirm it.

The replaced wording of all three changed rules is in `rules/rules-archive.md`, each with the date and the reason it changed. I didn't edit the brief, even though its R2 ("can choose to send the money instantly") no longer applies to this flow. AGENTS.md already says the rules win, and the brief belongs to the product team.

## Screen changes in Figma
- **Amount:** the speed choice is gone. In its place is an info alert headed "Arrives 9 December, 14:32". It explains the 24-hour hold, says the customer can cancel until then, and says instant is available from the next payment to Sam. The amount helper now reads "Fee €0.00. You can send up to €1,000 to a new payee."
- **Review:** the amount row now reads "arrives 9 December, 14:32".
- **Done screen:** renamed "Payment set up", because the money isn't sent yet. The heading is "All set!", the arrival row says 9 December, 14:32, and there's a new "Cancel payment" button in the destructive colour.
- **Receipt:** the speed row reads "Held for 24 hours", with rows for "Set up" (8 December, 14:32) and "Arrives" (9 December, 14:32). It also has "Cancel payment". The note on what gets shared now covers the arrival time.
- I removed the instant and limit overlays and their notes, and added a note at the top of the page recording both decisions. I moved the remaining overlays back over their elements after the layout shifted.

## Still open
- **Arrival time:** I've assumed the money arrives the moment the hold ends, at 9 December, 14:32. The 14:32 itself is still my placeholder, since the brief gives no time.
- **Cancel payment:** should it ask for confirmation first? The rules require a confirmation dialog only for removing saved data, and a payment doesn't clearly fall under that.
- **The other four conflicts:**
  - Should the name their bank holds appear at all?
  - Masked or full account numbers?
  - Should the "New" badge stay?
  - Should there be a fee line on Review?

## Files
- `rules/RULES.md`: edited
- `rules/rules-archive.md`: edited