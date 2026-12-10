I recorded both decisions in the rules and updated the screens to match. The €250.00 payment now goes ahead and is held for 24 hours. The amount and speed overlays and their notes are removed from all five screens. I checked the changed screens in screenshots, and everything still fits on one 844 pt screen.

## Recorded

**In `rules/RULES.md`** (each changed rule says "Decided by the payments lead, December 2026"):
- **Instant:** the MUST now reads "Offer instant on every payment except the first payment to a new payee… Instant is offered from the second payment to a payee."
- **24-hour hold:** the "Do" line now also asks to tell the customer when the payment will arrive, and notes that this rule applies over instant for a first payment.
- **First-payment limit:** changed from €100 to €1,000.
- **Up to the balance:** I added the €1,000 first-payment limit as an exception. The decision implies this but didn't say it. Without it, the two MUSTs would still conflict.

**In `rules/rules-archive.md`:** the old €100 limit and the old instant-on-every-payment rule are kept there as replaced rules.

## Screen changes

- **Amount:** the "Send instantly" checkbox is gone. An info message in its place says "Arrives 9 December at 14:32", explains the 24-hour hold and that the customer can cancel until then, and says instant is available from the next payment to Sam. The amount helper now reads "Up to €1,000 for a first payment · €2,140.00 available".
- **Review:** the amount row reads "Amount · arrives 9 December at 14:32".
- **Done:**
  - The title is now "Payment set up", because nothing has been sent yet.
  - The arrival row reads "9 December at 14:32 · a first payment is held for 24 hours".
  - I added a "Cancel payment" button in the red style for removing actions. The hold rule says the customer must be able to cancel.
- **Receipt:** it now shows "Arrives 9 December at 14:32", a "Held for 24 hours" speed row, and separate "Set up" (8 December, 14:32) and "Arrives" (9 December, 14:32) rows.

## Still open

- **The other three conflicts** are unchanged and still marked in pink: the name the payee's bank holds, the "New" badge, and masked or full account numbers.
- **Arrival time:** I assumed the payment arrives exactly when the hold ends, at 14:32 on 9 December. The real time should come from the payments service. If release and arrival differ, the screens need both times.
- **Cancel dialog:** I haven't designed what happens after "Cancel payment". If cancelling counts as removing saved data, the rules require a confirmation dialog first.

## Files

- `rules/RULES.md` (edited)
- `rules/rules-archive.md` (edited)
- Figma file "Banking example", page "0e60126d" (updated)