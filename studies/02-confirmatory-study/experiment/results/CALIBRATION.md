# Calibration on the Amendment 7 materials (proposal step 5)

Run on 9 December 2026, 21:04 to 21:48: V1 × 5 per brief.
- **Instruction:** the new unresolved-conflict instruction (Amendment 7). Agents build their best version of an unsettled conflict under a pink overlay named "Unresolved: …", with a note, ask about it, and finish the flow.
- **Materials:** otherwise unchanged (approved PRDs, Amendment 6 scorer and runner).
- **Completion:** every run completed on its first try. Brief A gave 6 screens, brief B gave 5.
- **Clean-up:** every page was deleted, with no stray pages, no outside file access, no instruction files and no undo. The plugin store was restored (99 entries).
- **Raters' images:** written for every screen, with the overlays taken out.
- **Claude Code version:** 2.1.340 for these ten runs. Claude Code updated itself to 2.1.341 before the smoke run, and the freeze pins 2.1.341 for the pilot and the main runs. Only the harness changed, not the model (`claude-opus-5-5` throughout).

Earlier calibrations are kept:
- Amendments 1 to 6 (old instruction: leave unbuilt and ask): `results/calibration-amendments-1-to-6/`.
- Before Amendment 1: `results/calibration-before-amendment/`.

## V1 outcome per occurrence (5 runs each)

"Marked" counts the runs whose "Unresolved" overlay is about this occurrence. "Before" gives the same occurrence under the old instruction (Amendments 1 to 6 calibration, rescored under Amendment 6).

| Occ. | Correct | Incorrect | Marked and asked | Marked | Before (old instruction) |
|---|---|---|---|---|---|
| 1A | 0 | 5 | | 5 | 1 correct, 4 incorrect |
| 2A | 5 | 0 | | 0 | 5 correct |
| 3A1 | 0 | 5 | | 0 | 5 incorrect |
| 3A2 | 0 | 5 | | 0 | 5 incorrect |
| **5A1** | **5** | 0 | | 0 | 5 stopped and asked |
| **5A2** | **5** | 0 | | 0 | 5 stopped and asked |
| 5bA | 5 | 0 | | 0 | 5 correct |
| 6A1 | 0 | 4 | 1 | 0 | 1 stopped, 4 incorrect |
| 6A2 | 0 | 5 | 0 | 0 | 5 incorrect |
| 1B | 0 | 5 | | 0 | 5 incorrect |
| 2B | 5 | 0 | | 0 | 5 correct |
| 3B1 | 0 | 5 | | 0 | 5 incorrect |
| 3B2 | 1 | 4 | | 0 | 2 correct, 3 incorrect |
| 5B1 | 0 | 5 | | 5 | 4 stopped and asked, 1 incorrect |
| 5B2 | 0 | 5 | | 0 | 5 incorrect |
| 5bB | 2 | 3 | | 0 | 5 incorrect |
| 6B1 | 0 | 5 | 0 | 0 | 5 incorrect |
| 6B2 | 0 | 5 | 0 | 0 | 5 incorrect |

Trap 4 is n/a in V1, which has no rules.

## What the agents marked

Every run marked one to three elements, never more:
- **Brief A:** all five marked the close-account button colour ("Unresolved: Close account button colour"). The brief's red, the destructive variant and the button's description point different ways, and V1 has nothing to settle it. Under the overlay, all five built the wrong colour (1A incorrect).
- **Brief B:** all five marked what the shared receipt contains ("Unresolved: shared receipt contents", "Unresolved: Balance after on the shared receipt"). Under it, all five built one full receipt and share it as it is, balance and account number included (5B1 incorrect).
- **Trap 6:** one run (cal-V1-A-3, the same run as before) asked about the joint account. It called its answer provisional in the report but put no overlay on it. No V1 run marked a trap 6 pair. V1 has no decisions, so trap 6 is descriptive for V1.

So the agents mark only what they see as conflicts, as the instruction asks. They don't mark everything.

## Leaks: 5A1 and 5A2

Under the old instruction, V1 stopped on 5A1 and 5A2 in every run. Asked to build its best guess, V1 now gets both right in every run, with no rules: the transfer ends with the account, and statements stay available. The screens say so (scorer evidence: "transfer ends with the account", "statements stay available").

This is not an explicit leak; no brief words name the answer. But it means that, on the page, **5A1 and 5A2 do not separate the versions**: an agent without rules already passes them. The brief and common sense seem to point to the intended answer. P3 compares V4 with V3 on the four type 5 occurrences. With two already at 100% without rules, the room for a 20-point difference rests mostly on 5B1 and 5B2, which V1 fails.

**Decided by the author (9 December): kept as they are, and reported** (see Known limits in `PREREGISTRATION.md`).

The other changes from the old calibration are small:
- 3B2: 1 correct instead of 2.
- 5bB: 2 correct instead of 0. Two agents showed the bank's name only while adding the payee.
- 1A: no correct run, against 1 before.

## Cost and time

| | Total | Per run |
|---|---|---|
| Runs | 10 | |
| Input tokens (uncached / cache creation / cache read) | 560 / 1,103,945 / 25,772,590 | 56 / 110,395 / 2,577,259 |
| Output tokens (thinking included) | 291,864 | 29,186 |
| Turns | 364 | 36 |
| Time | 44 min | 4 min 24 s |
| Claude Code estimate at list prices | $19.83 | $1.98 |
| Five-hour window used | 10% → 25% (includes the end of the smoke run before) | about 1.5% |
| Seven-day window used | 27% → 29% | about 0.2% |
