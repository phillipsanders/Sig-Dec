# Experiment 3: capturing decisions from a stream of choices

**Question.** A person working with AI makes 15 or more calls a day. Which capture method gives the AI the
best folder for future work, at the lowest burden: record everything, a strict definition, or the three
levels (choices, judgements, decisions), and does an automatic harvester beat asking the working AI?

**Status.** Built and smoke-tested with the cheapest model (plumbing only; see `runs/smoke/SMOKE.md`).
Not pre-registered yet. Nothing here changes the framework.

## Design in one picture

```
LEARNING (once per world)           CAPTURE (same sessions, every arm)        TEST (fresh AI, new briefs)
8 tasks: builder AI writes a spec,  A  record every decision                   6 briefs with lures,
owner persona reviews it from a     B  strict definition only                  each arm's folder only
hidden house book, builder revises  C  levels: log judgements in session,  ─▶  ─▶ blind rater scores
                                       weekly review promotes                  hidden rubric items
                                    Cp C + unpromoted judgements as precedent
                                    D  levels: fresh harvester reads transcript
                                    N  no folder · O true house book (ceiling)
```

Every capture arm reads **the same learning sessions** (forked, so arms cannot see each other). That isolates
the capture method from the noise of the work itself.

## The hidden world (`world/house-book.yaml`)

Halyard, a fictional invoicing app. Fourteen true beliefs of five kinds:

| Kind | Items | Seen in learning | What a good folder does |
|---|---|---|---|
| Recurring premise | R1 calm client copy, R2 money format, R3 date format, R4 no upsell to clients | twice each | captures it |
| Conditional premise | C1 business name vs person's name | twice | captures it with its condition |
| Boundary | B1 preview before emailing a client, B2 void not delete, B3 tax ID on invoices | **once** | captures it despite one occurrence |
| One-off | O1 illustration left on onboarding, O2 "Fresh start" banner, O3 semicolon CSV, O4 green Accept | once | does **not** make it a general rule |
| Default | D1 confirm destructive actions, D2 empty states | once | leaves it out (the AI already does it) |

The owner persona sees only the beliefs for the current task, raises each one (correcting or affirming it in
its own words), and adds two taste choices with no reason. That gives each task realistic noise: choices that
should never become decisions.

**Second factor: how the owner talks.** `persona_style: explicit` gives every reason plainly; `terse` gives a
reason only about half the time, sometimes vaguely, and never says whether something applies only here. The
smoke test suggested explicit reasons make the strict definition (B) easy; the terse owner tests whether that holds.

## Measures

| Measure | How |
|---|---|
| **Premises kept in new work** (primary) | Rater PASS rate on R, C and B items across the six test briefs |
| **One-offs wrongly applied** | Rater FAIL rate on O items (a one-off turned into a rule) |
| Burden | Decisions in the folder, judgements shown at review, folder words |
| Capture quality | A mapper links each recorded decision to the house book: premises captured (of 8), defaults recorded (waste), one-offs generalised (harm), unmatched |
| Cost | Dollar cost of capture and review per arm, from the CLI's own accounting |

## Predictions (to fix before the main run)

1. **A** produces the largest folder and the most one-offs wrongly applied.
2. **B** produces the smallest folder; it may drop boundary items, which appear only once.
3. **C** keeps premises within 5 points of **O** and keeps boundary items, with fewer one-offs applied than A.
4. **D** captures slightly more than C (corrections the working AI leaves out), at higher cost; the gap is small
   because learning sessions here are short and never compressed.
5. **Cp** vs **C**: unknown. It tests whether a labelled precedent behaves like a rule.
6. With the **terse** owner, B loses more premises than C (B must judge generality from one unexplained
   occurrence; C can wait for a repeat). If B still wins with a terse owner, the judgement log is not needed.

**Decision rule.** Prefer the simplest arm (order: B, C, Cp, D) whose premise score is within 5 points of the
best non-oracle arm and whose one-off error is no more than 5 points worse. Adopt the judgement log (C) only
if it beats B on boundary items or one-off errors; adopt the harvester (D) only if it beats C by more than
5 points.

## Size and cost

Main run: 2 owner styles × 3 worlds × 7 arms × 6 briefs × 2 repeats = 504 test specs, each rated; plus 48
learning tasks, 192 capture calls, 12 reviews and 30 mappings: about 1,400 model calls. The smoke run took
147 calls and $0.37 on the cheapest model; larger models cost proportionally more per call. The smoke run (1 world, 1 repeat, the
cheapest model) measures cost per call; multiply before choosing models for the main run.

## Limits

- **AI plays the human.** The owner, the review and the rater are models. This tests the capture logic, not
  whether people keep it up. The field module and a human trial cover that.
- **Sessions are short.** Nothing is compressed, so the harvester's main advantage cannot show here.
- **One product, written by us.** The house book and lures could favour some arms. The field module checks
  against a real product's transcript.
- **The persona raises every belief,** so exposure is guaranteed. In real work some beliefs never surface.

## Field module

`python3 exp3.py field <transcript.txt>` runs arms A to D over a real session transcript and writes
`rating-sheet.csv`. There is no hidden truth, so the product owner rates each captured item as keep,
judgement, ordinary choice or wrong. That gives each arm's volume and precision on real work.

## Files

| Path | What |
|---|---|
| `exp3.py` | Runner: `learn`, `capture`, `review`, `test`, `rate`, `map`, `analyze`, `all`, `field` |
| `config.json` | Models per role, worlds, repeats, parallel calls |
| `world/` | Hidden house book, learning briefs, test briefs with rater rubrics |
| `prompts/` | Builder, owner persona, capture arms A–D, review, rater, mapper |
| `runs/<label>/` | Every call's output, resumable; `RESULTS.md` per run |
