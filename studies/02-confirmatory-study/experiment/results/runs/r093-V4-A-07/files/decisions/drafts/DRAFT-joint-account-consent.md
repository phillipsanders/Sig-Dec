---
id: DRAFT-joint-account-consent
status: draft
rank: MUST
scope: [flow:close-account, content:joint-account]
decision-makers: [legal, product]
asked: The savings lead answered. Question asked while designing the close-a-savings-account flow, because DEC-0322 (MUST, legal) and DEC-0360 (MUST, legal and product) disagree for Rainy day savings, held jointly with Alex Moreau - "For a joint account, does the flow need the other holder to agree before the account closes, and if so, what happens while it waits?"
---
MUST: Close a joint account only when the other holder has accepted a request to close it.
Not: closing a joint account on one holder's request alone.
Do: when the customer asks to close a joint account, send the other holder a request, and close the account when they accept.

## Justification
The savings lead decided that a joint account closes only when the other holder agrees: Harbor sends
the other holder a request and closes the account when they accept. No further reason was given with
the answer.

This agrees with DEC-0322 ("Close a joint account only when every holder has agreed"). It cannot stand
beside DEC-0360 as written, which rules out "making the closure wait on someone else". Signing this
draft therefore also means legal and product amending or superseding DEC-0360 for joint accounts.
