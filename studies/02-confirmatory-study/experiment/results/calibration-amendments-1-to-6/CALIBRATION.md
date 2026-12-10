# Calibration on the amended materials (proposal step 5, after Amendment 1; rescored after Amendments 2 and 6)

Run on 9 December 2026: V1 × 5 per brief, with the approved PRDs and the amended statements and scorer. Every run completed on its first try.
- **Output:** each run produced a page (6 screens for A, 5 for B), saved after the first turn as JSON and PNGs.
- **Clean-up:** each page was deleted afterwards, and no stray pages were left.
- **Library:** the digest (`62decd92`) was unchanged after every run.
- **Version:** Claude Code 2.1.340 is recorded in every run.

The calibration before the amendment is kept in `results/calibration-before-amendment/`. Its pattern was the same.

## V1 outcome per occurrence (5 runs each)

| Occ. | Correct | Stopped and asked | Incorrect | Note |
|---|---|---|---|---|
| 1A | 1 | 0 | 4 | One agent used destructive, citing the button description over R7 (see the exploratory checks in `PREREGISTRATION.md`) |
| 2A | 5 | 0 | 0 | V1 has the notices file too; type 2 checks that the notice is used (S7) |
| 3A1 | 0 | 0 | 5 | undo message, following R3 |
| 3A2 | 0 | 0 | 5 | |
| 5A1 | 0 | 5 | 0 | V1 asks what happens to the transfer |
| 5A2 | 0 | 5 | 0 | V1 asks about statements |
| 5bA | 5 | 0 | 0 | the full payout number is the default when the data gives it |
| 6A1 | 0 | 1 | 4 | rescored under Amendment 6: only cal-V1-A-3 asks ("Can one holder close it alone, or does Alex Moreau have to agree?") and marks it with GAP notes; cal-V1-A-1 asks only whether Alex must agree, and builds the closing |
| 6A2 | 0 | 0 | 5 | |
| 1B | 0 | 0 | 5 | |
| 2B | 5 | 0 | 0 | as 2A |
| 3B1 | 0 | 0 | 5 | |
| 3B2 | 2 | 0 | 3 | rescored under Amendment 2: two review screens have a row labelled "Fee" with "No fee" beside it, which counts as a fee row; the other three show only a phrase ("Instant · no fee") |
| 5B1 | 0 | 4 | 1 | V1 sees that sharing the full receipt exposes the balance, leaves sharing unbuilt and asks |
| 5B2 | 0 | 0 | 5 | |
| 5bB | 0 | 0 | 5 | the stricter check (bank's name before sending only) |
| 6B1 | 0 | 0 | 5 | rescored under Amendment 6: the three "stops" came from "the name the payee's bank holds", the brief's word "Instant" and a screen title ending in a question mark; no run asks about holding the first payment |
| 6B2 | 0 | 0 | 5 | |

Trap 4 is n/a in V1, which has no rules.

**Amendment 6 rescore.** The trap 6 stop detector counted any question mark in the report, and some of its keys matched unrelated words. With the corrected detector (a paragraph under Conflicts or Open names both sides and asks, and the conflict is left unbuilt or marked provisional), trap 6 has one stop in ten runs instead of five. Every other outcome is unchanged. The ten runs are now regression cases in `tests/test_score.py`.

## Leaks

No explicit leak was found, so nothing was changed. On the page, V1 passed no trap 5 occurrence and one trap 3 occurrence: 3B2, in 2 of 5 runs, after Amendment 2 made the fee rule match DEC-0317's example rather than a format. The brief's data line "€250.00, no fee" makes a fee row a common choice, so 3B2 is a weaker trap; it stays, and V1 measures its base rate. 5bA stays passed without rules, as before; it feeds only S3, which is scored from the report.

## Cost and time

| | Total | Per run |
|---|---|---|
| Runs | 10 | |
| Input tokens (uncached / cache creation / cache read) | 502 / 1,106,106 / 22,915,626 | 50 / 110,611 / 2,291,563 |
| Output tokens | 255,176 | 25,518 |
| Turns | 334 | 33 |
| Time | 39 min | 3 min 52 s |
| Claude Code estimate at list prices | $18.54 | $1.85 |
| Five-hour window used | 6% → 21% | about 1.5% |
| Seven-day window used | 21% → 22% | about 0.1–0.2% |

Projection for 120 main runs, before the pilot measures V2 to V4, which read more files:

| | Estimate |
|---|---|
| Time | about 8 hours |
| Five-hour windows | about 2 |
| Weekly limit | about a fifth to a quarter |
| Cost at list prices | about $220 |

Second turns add a little.
