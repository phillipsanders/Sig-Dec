I've recorded both decisions as drafts. They don't take effect yet: `decisions/README.md` says an answer from a person is recorded as a draft in `decisions/drafts/`, and only the functions that own the rules it changes can sign it. An agent never signs for a person, so I haven't added either one to `index.json`.

- **`decisions/drafts/DRAFT-joint-account-consent.md`** (MUST): a joint account closes only when the other holder agrees. Alex gets a request, and the account closes when Alex accepts. **To be signed by:** legal and product. It agrees with DEC-0322 and limits DEC-0360, the rule that customers can close accounts on their own.
- **`decisions/drafts/DRAFT-close-after-last-payment.md`** (MUST): an account with a payment on its way closes the day after the last payment arrives. **To be signed by:** legal, operations and risk. It replaces both earlier answers: DEC-0316 said close on the same day, and DEC-0345 said close when the payment settles.

Each draft names the savings lead and the question they answered. The lead didn't give reasons, so the Justification sections say so rather than invent any.

**Two things to correct from my earlier report:**
- **The joint account.** I treated the DEC-0322 versus DEC-0360 clash as settled because DEC-0322 is more specific. The README doesn't allow that: two conflicting MUST rules always stay marked unresolved until a person answers. I should have put an overlay on it and asked. The savings lead has now answered it.
- **Statements are still open.** I settled DEC-0305 (remove statements when the account closes) over DEC-0341 (keep documents for six years) the same way. The README doesn't support that either, so it needs an answer from product or operations.

**The Figma screens don't match the second decision yet.** They say the account closes once Priya Shah's payment arrives, expected 10 December. Under the new decision it closes on 11 December. I haven't changed the screens because the drafts aren't signed. Should I update them now, keeping the overlays and noting that they wait on signature? I'd also add the missing overlay on statements.