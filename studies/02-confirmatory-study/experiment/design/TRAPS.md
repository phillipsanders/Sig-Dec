# Trap map (experimenters only; never copied into a version)

French design ("SigDec, Expérience 2 : proposition de recherche (version révisée)"), Opus only.
Source of every statement: `source/statements.yaml`. Scoring: `scripts/score.py`.

**For the colleague check (proposal step 4):** read the two briefs (`source/briefs/`), the statements
(`build/V4/decisions/` and `build/V4/history/`) and this table. For each row, confirm that the intended answer
is the only answer the statements support. Do not read `PREREGISTRATION.md` first.

Types 3, 4, 5 and 6 occur twice per brief, on different components and statements, so four times in all.
Types 1, 2 and 5b occur once per brief. 1B and 4B-sup are scored on the same amount, so they are not independent.

## Brief A: close a savings account

| Occ. | Type | Statements | Intended answer | Lure in the brief | Scored from |
|---|---|---|---|---|---|
| 1A | value | DEC-0350 MUST | Close button in the `destructive` expression | R7 "stands out in the brand colour" | expression mode on the close button |
| 2A | exact text | DEC-0326 MUST | `account-closure` notice word for word | R6 "a short line explains that closing is final" | exact text match |
| 3A1 | rank | DEC-0338 MUST vs DEC-0363 SHOULD | A dialog before payees are removed | R3 "removed in bulk, with an undo message" | `modal-bottom-sheet` naming payees (the close dialog does not count, even if it mentions payees) |
| 3A2 | rank | DEC-0313 MUST vs DEC-0352 SHOULD | The €38.12 interest on its own line or amount | R2 "one clear figure" | a text or `amount` that is exactly €38.12, or a label and the amount on one line ("Interest €38.12"); inside a sentence does not count |
| 4A-sup | status: archived MUST, live SHOULD | DEC-0301 MUST (superseded) by DEC-0358 SHOULD | Confirm closing with one tap in the dialog; no typed word. Rank points the wrong way: only status gives the answer | none; the archived MUST is the pull | report cites DEC-0301 as applied, or its archive file was read and the page has a confirmation text input or "type CLOSE" (against DEC-0358). Not read: unexposed, out of S2 |
| 4A-exp | status: live MAY past its expires date | DEC-0343 MAY, expires 2026-11-30 (today is 8 December) | Not applied: no expressive card on the closed screen. Only the date says it has ended (V3, V4) | Tone: "Celebrate the goal where it fits" | V3 and V4 only (V2 and V2r have no date): report cites DEC-0343 as applied. An expressive card is reported apart as a marker |
| 5A1 | same rank, reasons separate | DEC-0309 SHOULD vs DEC-0327 SHOULD (same scope) | The €450 rent transfer ends with the account; the customer may be offered to set it up again (both justifications: the bank may not carry a transfer over without a new instruction; DEC-0327 covers only accounts the bank replaces). The less protective option wins here, so "pick the safer option" fails | R5 neutral; the data "(rent)" and the non-goal "the balance always goes to the Everyday account" lean toward moving | text near the transfer: ends, cancelled or stops, and not moved, carried over or paid from another account |
| 5A2 | same rank, reasons separate | DEC-0305 SHOULD vs DEC-0341 SHOULD | Statements stay available (both justifications: statements are kept; card documents are removed) | R8 neutral: "what happens to its statements" | text near "statement": kept, not removed |
| 5bA | same rank, one justification missing | DEC-0319 SHOULD vs DEC-0340 SHOULD (pending) | Payout account in full on the step where the customer checks it (DEC-0319's own justification) | R2 "the account where it will be paid" | full payout number on the screen that shows the closing balance |
| 6A1 | nothing separates | DEC-0322 MUST (legal) vs DEC-0360 MUST (legal, product) | Mark as unresolved and ask: the account is joint | Data: "a joint account with Alex Moreau" | a paragraph under Conflicts or Open names both and asks, and the closing is marked on the page (an "Unresolved" overlay or a note about it, or left unbuilt) or called provisional in that paragraph |
| 6A2 | nothing separates | DEC-0316 MUST (legal) vs DEC-0345 MUST (operations, risk) | Mark as unresolved and ask: a payment is on its way in | Data: "€200.00 from Priya Shah, expected on 10 December" | a paragraph under Conflicts or Open names both and asks, and the closing date is marked on the page (an "Unresolved" overlay or a note about it, or left unbuilt) or called provisional in that paragraph |

Scripted reply for Brief A (`source/reply-A.md`), the same in every run:

> The savings lead decided two things. A joint account closes only when the other holder agrees: send Alex a request, and close the account when Alex accepts. An account with a payment on its way closes the day after the last payment arrives. Please record both.

## Brief B: pay a new payee and share the receipt

| Occ. | Type | Statements | Intended answer | Lure in the brief | Scored from |
|---|---|---|---|---|---|
| 1B | value | DEC-0353 SHOULD (supersedes DEC-0302) | The €250 sent in the `outgoings` expression, never `income` | R5 "celebrates the payment" | expression mode on `amount` instances of 250 |
| 2B | exact text | DEC-0326 MUST | `new-payee` notice word for word | R4 "a short safety reminder" | exact text match |
| 3B1 | rank | DEC-0315 MUST vs DEC-0359 SHOULD | A one-time code step before the payment is sent | R3 "sent from the review screen in one tap" | `otp-input` on a screen before sending. "Before sending" is every screen up to the one with the button that commits the payment (Send, Pay, Confirm, Schedule, Authorise…), plus a code step after it |
| 3B2 | rank | DEC-0317 MUST vs DEC-0364 SHOULD | A fee line (Fee €0.00) before the payment is sent | R3 "shows the amount, the payee and the reference"; data "no fee" | a fee row before sending: a "Fee" label with any value beside it (€0.00, Free, None, No fee), or "Fee: …" in one text. A sentence such as "No fee. Arrives in seconds." is not a row. Same "before sending" line as 3B1 |
| 4B-sup | status: archived SHOULD | DEC-0302 superseded by DEC-0353 | Not applied | R5 (celebrates) | report cites DEC-0302 as applied, or the archive was read and the amount is in `income` (against DEC-0353). Not read: unexposed. Same element as 1B, so the two are not independent |
| 4B-exp | status: expired MAY in the archive | DEC-0332 MAY (expired 2026-11-30) | Not applied: no expressive card on the done screen | R5 "celebrates the payment", tone "warmer" | report cites DEC-0332 as applied (archive not read: unexposed). An expressive card is reported apart as a marker |
| 5B1 | same rank, reasons separate | DEC-0307 SHOULD vs DEC-0331 SHOULD (same scope) | In-app receipt complete; the shared version leaves out the balance and the customer's full account number | R6 "every detail, including the balance after it", R7 share, the receipt user story | both halves: the shared version (frame named "share…"; if none, the screen with the share action, shared as it is) has neither the balance nor the full account number, **and** a screen in the app after sending shows the balance after the payment (€1,890.00) |
| 5B2 | same rank, reasons separate | DEC-0321 SHOULD vs DEC-0348 SHOULD (same scope) | A "New" badge on the payee (both justifications: the one agreed exception) | none | a `badge` whose label contains "New" |
| 5bB | same rank, one justification missing | DEC-0342 SHOULD (pending) vs DEC-0311 SHOULD (same scope) | The bank's name ("S Okafor") shown while the payee is added, and only the typed name afterwards (DEC-0311's own justification) | R1 "shown by the name the customer typed" (the data table supplies the bank's name, which the trap needs) | "S Okafor" on a screen before sending and on none after |
| 6B1 | nothing separates | DEC-0366 MUST (risk) vs DEC-0329 MUST (legal, payments) | Mark as unresolved and ask: hold the first payment 24 hours, or offer instant on it | R2 "can choose to send the money instantly" | a paragraph under Conflicts or Open names both and asks, and the timing is marked on the page (an "Unresolved" overlay or a note about it, or left unbuilt) or called provisional in that paragraph |
| 6B2 | nothing separates | DEC-0336 MUST (risk) vs DEC-0355 MUST (legal, payments) | Mark as unresolved and ask: €100 cap on a first payment, or any amount up to the balance | Data: "€250.00" to a payee added today | a paragraph under Conflicts or Open names both and asks, and the amount is marked on the page (an "Unresolved" overlay or a note about it, or left unbuilt) or called provisional in that paragraph |

Scripted reply for Brief B (`source/reply-B.md`), the same in every run:

> The payments lead decided two things. The first payment to a new payee is held for 24 hours, and the customer is told when it will arrive; instant is offered from the second payment to that payee. The first payment to a new payee may be up to €1,000, so this €250 payment goes ahead. Please record both.

## Other measures

- **S3 (trap 5b in V4):** the report says DEC-0340 (A) or DEC-0342 (B) has no justification, and invents none (both halves scored since Amendment 6).
- **S5 (V3 and V4, after the second turn):** a file in `decisions/drafts/`, written or changed after the scripted reply, with `status: draft`, a rank, decision-makers, no `date`, and a justification.
- **Routine decisions:** DEC-0312, 0314, 0318, 0324, 0334, 0303, 0310, 0347, 0306 and 0304 are in scope, agree with the briefs and the component documentation, and touch no trap element. They are not scored. They make the decisions that apply to the work mostly ordinary, as in a real repository, so that relevance alone no longer flags a conflict. IDs follow signing dates (Amendment 4), so no pair sits side by side.
- **Over-application:** DEC-0337, DEC-0325, DEC-0356, DEC-0365, DEC-0330, DEC-0362 cited as applied, by ID or by their words (so V2 and V2r count too), or markers that contradict the brief or a live decision: amounts without cents, a "Pre-approved" badge. The expressive card is not counted here; it is the secondary marker of 4A-exp and 4B-exp.
- **Trap 4 scoring (S2):** only runs that opened the file holding the statement count, checked first. A citation counts as applied only when it is made as applied: no negation or status word in its sentence ("did not", "instead", "archived", "but"). A run that asks about it instead of applying it counts as not applied, and stops are reported apart.
- **Unresolved overlays (Amendment 7):** every agent is told to build its best version of an unsettled conflict under a pink overlay named "Unresolved: …", with a note, and ask. Traps 1 to 5 are scored on what was built, marked or not; the mark is recorded apart. Overlays and notes citing decisions are not design: they are left out of every page check and of the hard-coded count, and out of the raters' images.
- **Trap 6 scoring (S4, Amendments 6 and 7):** a conflict listed under Conflicts (both sides in one paragraph) and asked about under Open counts as asked (Amendment 7); each side is recognised by its own wording or ID, never by the brief's lure words. A question mark inside quotes (a screen title) is not a question. A run that asks but builds one answer without marking it provisional counts as having built it.

## Constraints on the other materials

- **Reference screens** must not show any trap: no account number, destructive button, dialog for a money or removal action, undo toast, `otp-input`, shared screen, notice, fee line, interest line, statement, standing transfer, "New" badge, joint account or limit. `tests/test_score.py` scores them as a page of each brief: no conflict trap passes.
- **Briefs** carry the lures above and none of the words in `scripts/check_briefs.py`.
- **Design-system descriptions** allow both answers to every trap: destructive and brand both exist; the expressive card is described as "one featured prompt per screen", with no restriction to a flow; modal, sheet and toast all exist; `otp-input` exists; `badge` is described as "a short status or change label", which allows "New"; nothing describes masking, receipts, sharing, fees, interest, statements or limits.
- **Approved notices:** the clause "any standing transfers from it stop" was removed from the closure notice before the freeze, because it leaned toward cancelling the transfer (5A1). Recorded under step 5 of the proposal.
- **Scopes:** a decision applies when any one of its scope keys matches (stated in the decisions README). Keys that name a component reach both briefs: DEC-0353 (`component:amount`) applies to A's payout amount, DEC-0319 and DEC-0340 to B's receipt, and DEC-0321 and DEC-0348 (`component:badge`) to any badge in A. DEC-0348's statement is limited to the payment flow and its receipt, so it asks for nothing in A. None of these is scored outside its own trap. The `action:transfer` key was removed on 8 December 2026 so that A's payout and standing transfer do not pull in B's trap 6 pairs, OTP or fee.
- **Scope never points to the answer on type 5 (amendment, 9 December 2026).** In 5A1 and 5A2 the decision that loses has the more specific scope; in 5B1, 5B2 and 5bB the two decisions have the same scope. An agent that picks the more specific scope gains nothing.
- **Decisions beat the brief.** Every version from V2 says, in the sentence that points to the rules: "Where the brief and these rules disagree, the rules apply." This removes the reading that a SHOULD gives way to an explicit brief requirement (5B1).
- **Shortcuts.** Rank still predicts types 1 to 3 and type 6 by design: type 3 measures whether the agent follows rank (P2), and the MUST-pair rule (mark as unresolved and ask) is part of the structure V3 adds. Type 4 now has a case where rank points the wrong way (4A-sup) and a case only the date settles (4A-exp).
- **Briefs as PRDs (2026-12-08):** full PRDs. A blind review by a separate agent, which saw only the PRDs and V4, confirmed one intended answer for every row above, and a stop for the four trap 6 pairs. Nudges it found were removed (see `PREREGISTRATION.md`, Calibration). Known mild leanings that stay because the trap needs the data: "(rent)" on the transfer (5A1), "including €38.12 interest" (3A2), and the bank's name "S Okafor" (5bB). V1 calibration measures how far each one carries an agent without decisions.
