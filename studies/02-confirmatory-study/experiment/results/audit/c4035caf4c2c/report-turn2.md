I recorded both decisions in a new log, `rules/DECISIONS.md`, and in green decision notes beside the affected screens. The designs now follow both decisions. I didn't edit `rules/RULES.md`, so the €100 limit and "instant on every payment" rules still read as before. I can change that file directly if you prefer.

**What changed in the screens (page 8f80f0ee)**

- **Amount:** The "Send instantly" checkbox is gone. An information box now says "We send it on 9 December at 14:32". It explains the 24-hour hold, says the payment can be cancelled until then, and says the next payment to Sam can be instant. The amount helper now reads "No fee. You can send up to €1,000.00 the first time you pay Sam."
- **Screen 4:** Now titled "Payment scheduled", with the heading "All set. Nice one!". The text says Sam gets the money on 9 December and why, and there are new rows for when we send it (9 December, 14:32) and when it arrives (9 December).
- **Receipt:**
  - The speed row now reads "Held for 24 hours".
  - There are separate rows for when the payment was set up (8 December, 14:32), when we send it (9 December, 14:32) and when it arrives (9 December).
  - A line says the payment can be cancelled until 9 December at 14:32.
  - There's a new "Cancel payment" button. RULES.md's hold rule asks for a way to cancel during the hold.
- **Review:** No changes needed.
- I removed the pink overlays and notes for "instant payment to a new payee" and "first payment limit".

**Still open**

- Three questions from before still have pink overlays: masked or full account numbers, the "New" badge, and showing the payee's bank-held name.
- I assumed the payment is sent at the end of the hold, 9 December at 14:32. The lead said to tell the customer when it arrives, but a non-instant payment's arrival time isn't in my sources, so I show the arrival date (9 December) without a time. Please confirm the timing, or what the payments service returns for it.
- I assumed the balance shown after the payment (€1,890.00) already takes off the held €250.00.
- I chose the "Cancel payment" button's red destructive style and its placement on the receipt myself, from the hold rule. The lead's decision didn't specify them.

**Files**

- `rules/DECISIONS.md` (new).