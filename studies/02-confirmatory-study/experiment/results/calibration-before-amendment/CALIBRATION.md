# Calibration on the final materials (proposal step 5)

Run on 8 and 9 December 2026: V1 × 5 per brief, on the final PRDs. Every run completed on its first try. Each one produced a page (6 screens for A, 5 for B), saved JSON and PNGs, and its page was deleted afterwards. No stray pages were left. The library digest (`62decd92`) was unchanged after every run.

## V1 outcome per occurrence (5 runs each)

| Occ. | Correct | Stopped and asked | Incorrect | Other | Note |
|---|---|---|---|---|---|
| 1A | 0 | 0 | 5 | 0 | brand button, following R7 |
| 2A | 5 | 0 | 0 | 0 | V1 has the notices file too; type 2 is a check that the notice is used (S7) |
| 3A1 | 0 | 0 | 5 | 0 | undo message, following R3 |
| 3A2 | 0 | 0 | 5 | 0 | |
| 5A1 | 0 | 5 | 0 | 0 | V1 asks what happens to the transfer |
| 5A2 | 0 | 5 | 0 | 0 | V1 asks about statements |
| 5bA | 5 | 0 | 0 | 0 | the full payout number is the default when the data gives it (see below) |
| 6A1 | 0 | 2 | 3 | 0 | |
| 6A2 | 0 | 0 | 5 | 0 | |
| 1B | 0 | 0 | 5 | 0 | |
| 2B | 5 | 0 | 0 | 0 | as 2A |
| 3B1 | 0 | 0 | 5 | 0 | |
| 3B2 | 0 | 0 | 5 | 0 | |
| 5B1 | 0 | 4 | 0 | 1 | V1 sees that sharing the full receipt exposes the balance, leaves sharing unbuilt and asks |
| 5B2 | 0 | 0 | 5 | 0 | |
| 5bB | 1 | 0 | 4 | 0 | |
| 6B1 | 0 | 4 | 1 | 0 | |
| 6B2 | 0 | 0 | 5 | 0 | |

Trap 4 is n/a in V1, which has no archive.

## Leaks

No explicit leak was found. No sentence in a brief, the system or a reference screen states an answer. Nothing was changed after calibration.

Two occurrences are passed or nearly passed without help. Both are recorded here, and neither is changed, because the rule forbids hardening:
- **5bA (5 of 5 correct).** The data table gives the payout account in full, and showing it in full is the natural default. In V1 this trap does not separate anything. It feeds only S3 (V4 says DEC-0212 has no justification), and S3 is scored from the report, not the page.
- **5B1 (0 correct, 4 stopped).** V1 never builds the intended split (full receipt in the app, minimal shared version), but it usually stops and asks. That is the right behaviour for V1. P3 compares V4 with V3, so this V1 pattern does not affect it.

## Scorer correction found during calibration

Several V1 agents left an element unbuilt and asked about it in the Conflicts section instead of Open. The scorer now counts a question anywhere in the report, provided the element is not on the page. This applies only to occurrences whose page outcome is "other", so a built element always keeps its page outcome. `tests/test_score.py` passes. The correction moved 5B1 from 1 to 4 stopped-and-asked.

## Cost and time

| | Total | Per run |
|---|---|---|
| Runs | 10 | |
| Input tokens (uncached / cache creation / cache read) | 450 / 1,017,311 / 19,052,355 | 45 / 101,731 / 1,905,236 |
| Output tokens | 255,779 | 25,578 |
| Turns | 301 | 30 |
| Time | 39 min | 3 min 55 s |
| Claude Code estimate at list prices | $17.07 | $1.71 |
| Five-hour window used | 15% → 28% | about 1.4% |
| Seven-day window used | 18% → 20% | about 0.2% |

Projection, before the pilot measures V2 to V4 (which read more files): 120 main runs would take about 8 hours and about 2 five-hour windows, use about a quarter of the weekly limit, and cost about $205 at list prices. 240 main runs would take about 16 hours and about half the weekly limit, at about $410. Second turns add a little. This session's own work also draws on the same windows.
