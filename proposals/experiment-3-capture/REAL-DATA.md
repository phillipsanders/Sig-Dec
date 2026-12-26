# Experiment 3, real data: a design-system repository and one of its AI sessions (26 December 2026)

Aggregate numbers only. The repository and session belong to a client mission; their content, the captured
items and the classifications stay outside this repository. Mid-sized model for every pass; about $3.50 in all.

## Sources

| Source | Size | Role in the study |
|---|---|---|
| Change trail: changelogs, publish history, 87 commit messages | 25,600 words | The stream of choices the AI "sees" |
| Decision records (Y-statements), one per section | 154 decisions over about 11 weeks | Answer key: what the team chose to record |
| One AI working session linked from the commits | 205 human turns over 7 days | Where people correct the AI |

77 of the 87 commits are co-authored by the AI: the person works through it, so authorship cannot tell a human
adjustment from an AI change.

## 1. Capture methods over the change trail

| Method | Items | Recorded decisions recovered (of 154) | Items that hit a recorded decision |
|---|---|---|---|
| A record everything | 195 | 71 | 36% |
| B strict definition, with "zero to two per task" | 11 | 8 | 5% of key |
| C judgements, with "zero to three per task" | 17 | 11 | 7% of key |
| B2 strict definition, no volume anchor | 49 | 31 | 63% |
| C2 judgements, no volume anchor | 55 | 25 | 45% |

- **A volume anchor in the prompt sets the count, not the content.** It fitted the made-up world and was 5 to 10
  times too strict on real work. Remove it.
- **The strict definition is the most efficient filter**: 44% of what "record everything" recovers, from a quarter
  of the items.
- **Half the recorded decisions never appear in the change trail.** Even recording everything recovers 71 of 154:
  the rest were made in conversation.

## 2. The recorded decisions themselves

| | |
|---|---|
| Kind | trade-off 61 · convention 36 · request 22 · correction 10 · deferral 8 · fact 5 · working rule 5 · constraint 4 · other 3 |
| Who decided | team member 109 · client 44 |
| Firmness stated | none 104 · must 46 · should 3 · may 1 |
| Would the team sign it as a rule? | yes 128 · no 26 (facts, deferrals, working rules) |

## 3. Human turns in the AI session

| | |
|---|---|
| What the person did | request 104 · question or status 25 · correction 17 · decision stated 14 · process instruction 14 · information 14 · approval 11 · rejection 3 · manual change reported 2 |
| Turns holding a judgement | 63 of 205 (31%), about 9 a day; 36 reach future work; 32 give no reason |
| Kinds of judgement | constraint 22 · working rule 12 · convention 9 · trade-off 6 · correction 6 · request 3 · preference 2 |
| Corrections and rejections | 22; 14 of them hold a judgement; 10 reach future work |
| Manual changes reported | 2 in 205 turns |

- **Decisions stated in conversation: 14 in 7 days, about 2 a day.** The recorded decisions run at about 2 a day too.
- **People state constraints and working rules; records hold trade-offs and conventions.** Writing a decision up
  turns a terse limit into a reasoned trade-off with the alternative rejected.
- **Manual adjustments are almost invisible.** They happen in the design tool and are mentioned twice in a week.

## Limits

One repository, one session, one team. Every classification is a model's, not yet checked by a person. The
answer key was written by the team with an AI, so it is a good record, not ground truth. Who made a call is
weakly attributed in the change trail.

## 4. Checking the classifier: four persona agents, blind (`mark_study.py`)

30 human turns, sampled by stratum (corrections, stated decisions, other judgements, requests, the rest). Four
personas, each on the largest model, labelled every turn without seeing the classifier's verdict: the practitioner
who did the work, the client's design system owner, a decision researcher, and the engineer building the capture
tool. $0.73.

| | Judgement yes/no | Act | Kind | Reach |
|---|---|---|---|---|
| Classifier vs persona majority | 80% | 83% | 60% | 97% |
| Personas with each other | 97–100% | 87–93% | 83–93% | 93–100% |

- The classifier flagged 16 judgements; the personas agreed on 11 and found one it missed: precision about 69%,
  recall about 92%.
- Its five false alarms were of two sorts: a scope limit for this one task phrased as "must", and feedback on
  throwaway work (a demo frame to be removed). Its one miss was a manual change the person reported.
- Of 9 corrections in the sample, the personas would log 4 as judgements, 1 as an agent working rule and 4 as
  nothing (plain defect fixes). A correction is not a judgement by default; a reported manual change usually is.
- Of 4 stated decisions, the personas would put 2 up for signature and 2 in the judgement log.
- **Limit:** the personas are one model playing four roles. Their near-perfect agreement with each other shows
  consistency, not independence. A person still needs to mark a sample.
