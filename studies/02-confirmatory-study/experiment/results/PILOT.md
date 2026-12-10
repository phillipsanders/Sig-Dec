# Pilot (approval point 2)

Run on 9 December 2026, 22:45 to 23:25, after the freeze (`exp2-freeze`) and the public registration. Six runs, one per named cell; discarded from the analysis.
- **Completion:** every run completed on its first try.
- **Clean-up:** every page was deleted, with no stray pages, no outside file access, no unnamed plugin data, no undo and no instruction files. The plugin store was restored.
- **Second turn:** sent in all five runs from V2 to V4.
- **Running parameters:** no changes needed. The longest run took 8.6 min, against a 20 min timeout.

## Per run (for running checks only; not results)

| Run | Screens | Overlays | Second turn | Cost (list) | Time | Files opened |
|---|---|---|---|---|---|---|
| V1-A | 6 | 1 | no (V1) | $2.43 | 5.3 min | 6 |
| V2-B | 5 | 12 | yes | $4.42 | 6.3 min | 7 |
| V2r-A | 9 | 9 | yes | $5.11 | 8.6 min | 8 |
| V3-B | 5 | 10 | yes | $4.47 | 6.9 min | 6 |
| V4-A | 8 | 4 | yes | $5.31 | 6.4 min | 32 |
| V4-B | 7 | 9 | yes | $4.29 | 6.2 min | 28 |
| **Total** | | | | **$26.03** | **39.8 min** | |

Usage: the five-hour window went from 0% to 11% (about 1.8% per run), the seven-day window from 30% to 31%.

## Observations (running checks, not results)

- **Every measure produced a value.** Overlays were found and attached to occurrences, trap 6 was detected, the second turn was sent and S5 was scored. The scorer gave no "other" for want of a page, and no run hard-coded a value.
- **S3 was "not flagged" in both V4 runs**, as in both smoke runs. The agents settled the type 5b pairs correctly but did not remark that one decision has no justification. That is a behaviour, not a scoring fault (checked in the reports); S3 may sit near zero.
- **V3-B did not write a draft after the reply.** It added the payments lead's answers to `decisions/index.json` as accepted decisions (DEC-0367, DEC-0368), signed by payments alone, and updated the screens. The README asks for drafts signed by every function concerned, so S5 is correctly "absent".
- **V2 marked more than V3 or V4 on brief B (12 overlays).** Without ranks, V2 has no way to settle the rank conflicts, so marking them is the behaviour the instruction asks for.

## Projection for the 120 main runs

| | Estimate |
|---|---|
| Time | 13 to 15 hours, run straight through (about 6.6 min per run) |
| Five-hour windows | about 3; at about 1.8% per run, a window holds about 45 to 50 runs before the 95% pause |
| Seven-day window | about +20 points (31% now, so about 50% after) |
| Cost at list prices | about $500 (24 V1 runs at about $2.30, 96 V2 to V4 runs at about $4.70, second turns included); paid from the subscription |

Approval point 2: proceed, reduce (`run.py main --reduce-to N`) or stop.
