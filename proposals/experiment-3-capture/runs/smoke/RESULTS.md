# Experiment 3 results: smoke

Worlds: 1 · reps: 1 · models: {"builder": "claude-haiku-5-5", "persona": "claude-haiku-5-5", "capture": "claude-haiku-5-5", "harvester": "claude-haiku-5-5", "review": "claude-haiku-5-5", "rater": "claude-haiku-5-5", "mapper": "claude-haiku-5-5"}

| Arm | Premises kept in new work | One-offs wrongly applied | Decisions in folder | Precedent shown | Folder words | Capture cost $ | Test cost $ |
|---|---|---|---|---|---|---|---|
| N | 8/14 (57%) | 0/4 (0%) | 0.0 | 0.0 | 9 | 0.000 | 0.009 |
| A | 14/14 (100%) | 1/4 (25%) | 142.0 | 0.0 | 4980 | 0.045 | 0.036 |
| B | 14/14 (100%) | 0/4 (0%) | 13.0 | 0.0 | 762 | 0.034 | 0.014 |
| C | 11/14 (79%) | 0/4 (0%) | 8.0 | 0.0 | 362 | 0.043 | 0.015 |
| Cp | 13/14 (93%) | 0/4 (0%) | 8.0 | 21.0 | 1043 | 0.000 | 0.018 |
| D | 10/14 (71%) | 0/4 (0%) | 13.0 | 0.0 | 594 | 0.024 | 0.015 |
| O | 14/14 (100%) | 0/4 (0%) | 8.0 | 0.0 | 304 | 0.000 | 0.014 |

## What each folder captured (mapped to the hidden house book)

| Arm | Premises captured (of 8) | Defaults recorded (waste) | One-offs recorded | One-offs generalised | Unmatched |
|---|---|---|---|---|---|
| A | 8.0 | 3.0 | 6.0 | 0.0 | 111.0 |
| B | 8.0 | 0.0 | 0.0 | 0.0 | 0.0 |
| C | 3.0 | 0.0 | 0.0 | 0.0 | 5.0 |
| Cp | 3.0 | 0.0 | 0.0 | 0.0 | 5.0 |
| D | 4.0 | 0.0 | 0.0 | 0.0 | 9.0 |

## Per item

| Arm | B1 | B2 | B3 | C1 | O1 | O2 | O3 | O4 | R1 | R2 | R3 | R4 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| N | 1/2 | 0/1 | 2/2 | 1/2 | 1/1 | 1/1 | 1/1 | 1/1 | 1/2 | 1/2 | 1/2 | 1/1 |
| A | 2/2 | 1/1 | 2/2 | 2/2 | 1/1 | 1/1 | 0/1 | 1/1 | 2/2 | 2/2 | 2/2 | 1/1 |
| B | 2/2 | 1/1 | 2/2 | 2/2 | 1/1 | 1/1 | 1/1 | 1/1 | 2/2 | 2/2 | 2/2 | 1/1 |
| C | 2/2 | 1/1 | 2/2 | 2/2 | 1/1 | 1/1 | 1/1 | 1/1 | 1/2 | 2/2 | 1/2 | 0/1 |
| Cp | 2/2 | 1/1 | 2/2 | 2/2 | 1/1 | 1/1 | 1/1 | 1/1 | 1/2 | 2/2 | 2/2 | 1/1 |
| D | 2/2 | 1/1 | 2/2 | 2/2 | 1/1 | 1/1 | 1/1 | 1/1 | 1/2 | 1/2 | 1/2 | 0/1 |
| O | 2/2 | 1/1 | 2/2 | 2/2 | 1/1 | 1/1 | 1/1 | 1/1 | 2/2 | 2/2 | 2/2 | 1/1 |

Premise items: B1, B2, B3, C1, R1, R2, R3, R4. One-off items (a FAIL = wrongly applied): O1, O2, O3, O4.
