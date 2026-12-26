# Smoke test, 26 December 2026 (plumbing check, not results)

One world, one repeat, every role on the cheapest model. 147 model calls, $0.37 in all.
`RESULTS.md` holds the final table; numbers from n = 1 decide nothing.

## The pipeline works

Learning sessions, owner persona (with its hidden log), forked capture in the working session, fresh
harvester, weekly review, test builders, blind rater and mapper all ran end to end and resume cleanly.

## Two prompt faults found and fixed (first pass discarded)

1. **The boundary test was too wide.** "Anything sent to a client" made 43 of 63 judgements boundary items, and
   the review promoted 33 decisions. In an invoicing app nearly everything reaches a client. Now: a boundary is
   something that could break a law or contract, move money wrongly, expose personal data, or send something
   in someone's name unseen. Lesson for the design: the boundary list has to be tuned to the product.
2. **The judgement log had no sense of scale** (about 8 per task). Now: "most tasks produce zero to three".

## What the second pass showed (to be tested at scale, not concluded)

- **Record everything (A):** 142 decisions from 8 tasks, 111 matching nothing true. That reproduces the trial's
  complaint.
- **Strict definition (B):** 13 decisions, all 8 true premises captured, no defaults, no one-offs.
- **Levels (C, D):** 8 and 13 decisions, but only 3 and 4 of the 8 premises. Three mechanisms, visible in the logs:
  1. The owner's affirmations ("good, we keep clients for years") are never logged: nothing was contested.
  2. Promotion by recurrence needs the same premise logged in both tasks; one miss loses it.
  3. Boundary promotion turned the AI's own unreviewed calls into MUSTs ("MUST NOT show tax by default").
- **Precedent (Cp)** recovered some ground over C (13/14 against 11/14) with no one-off errors.
- The test briefs are near ceiling once any folder is given; the main run needs harder tests or more items.

## Caveat that may favour B

The persona states its reasons plainly, and the reasons reveal whether a belief is general ("we keep these
clients for years") or one-off ("one customer's accountant asked"). Real people are often less explicit,
which would make B's single-occurrence judgement harder. A persona variant that gives reasons only half the time
would test this.
