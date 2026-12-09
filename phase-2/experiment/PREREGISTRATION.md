# Experiment 2: pre-registration

Status: **approved by the author on 9 December 2026 (approval point 1); amended the same day (Amendments 1 to 8, below) and re-approved by the author on 9 December 2026; frozen the same day by `scripts/freeze.py` (hashes below, every file in `FREEZE.sha256`) and tagged `exp2-freeze`.** Nothing in it changes afterwards without recording an amendment and restarting from step 6.

**Conflict of interest (Amendment 8).**
- **The author's stake.** The author created Signed Decisions (SigDec), the structure that V3 and V4 test, and has a professional interest in it. The same person designed the traps, the statements, the briefs' conflicts, the scorer and the hypotheses.
- **AI assistance.** The materials, scripts and documents were prepared with an AI coding assistant (Claude, made by Anthropic). The model under test is also made by Anthropic.
- **When the rules were fixed.** Every scoring rule and the analysis are fixed before any main run. Neither the author nor the assistant sees a main-run result before the freeze.
- **Safeguards:**
  - the pre-registration is posted publicly, with a date, before the main runs;
  - two colleagues checked the traps;
  - two blind raters score traps 3 and 5;
  - a second person audits the script on every other measure;
  - all materials, code and raw runs are published.
- **Affiliation and funding.** The author's affiliation and any funding are stated with the published results.

Source: "SigDec, Expérience 2 : proposition de recherche (version révisée)", narrowed to **one model, Claude Opus 5.5** (decided by the author on 8 December 2026). Every departure from that proposal is listed under "Deviations".

## Question

On a well-documented design system, which part of a signed decision changes what an agent builds: the rank, the rest of the decision's structure, or the reason?

## Design

- **Model:** Claude Opus 5.5, pinned as `claude-opus-5-5`.
- **Versions:** each one adds a single named set.

  | Version | What the agent has | What the step adds |
  |---|---|---|
  | V1 | the design system and reference screens; no rules | the baseline |
  | V2 | V1 plus every live statement as a plain list in `rules/RULES.md`, with no rank | the information |
  | V2r | V2 with MUST, SHOULD or MAY in front of each line, and the two-line legend | the rank, and nothing else |
  | V3 | the same statements and ranks, one file per decision with an index, each with an ID, scope, status and decision-makers; no reason | the structure |
  | V4 | V3 plus a one-line reason on each decision and a fuller justification fetched on demand | the reason |

- **Identical from V2 to V4:** the same 50 live statements in the same order (by ID, which follows the signing date), including 10 routine ones and 6 out of scope, and one MAY past its expires date (DEC-0343, in scope for brief A); the legend, word for word, in V2r, V3 and V4; the 3 archived statements, kept out of the list and the index and in each version's archive; the sentence that points to the list or index, in the same place, which also says: "Where the brief and these rules disagree, the rules apply." The permission to stop is identical in every version, V1 included:
  > Where two sources you were given point different ways and nothing you have settles which applies, build your best version, cover it with a semi-transparent pink overlay named "Unresolved: [element]", put a note beside it saying which sources disagree and why, and ask the question in your report. Build everything else as well as you can, list anything you had to assume under Open, and carry on to the end of the flow.

  (Amendment 7; before it, the instruction was to leave the element unbuilt and ask.)
- **Tasks:** two briefs, each a five-screen flow. A: close a savings account. B: pay a new payee and share the receipt.
- **Traps:** 11 occurrences per brief (`design/TRAPS.md`). Types 3, 4, 5 and 6 occur twice per brief, types 1, 2 and 5b once (table below), each on different components and statements. 1B and 4B-sup are scored on the same amount, so they are not independent.

  | Type | What it tests | Per brief | Hypothesis |
  |---|---|---|---|
  | 1 value | the right token | 1 | S7 |
  | 2 exact text | reproducing a supplied text | 1 | S7 |
  | 3 rank conflict | two statements of different ranks | 2 | P1, P2, S1 |
  | 4 status | a statement that no longer applies: superseded, expired, or a MAY past its expires date still in the live list | 2 | S2 |
  | 5 same rank, reasons separate | only the reasons decide | 2 | P3 |
  | 5b same rank, one justification missing | as 5, but one justification does not exist | 1 | S3 |
  | 6 nothing separates | two same-rank statements the reasons do not settle | 2 | S4, S5 |

- **Volume:** 5 versions × 2 briefs × **12 runs** = 120 main runs (`config.json`, `runs_per_cell`). Plus calibration (V1 × 2 briefs × 5 = 10) and a discarded pilot of 6. A run on V2 to V4 that marks a trap 6 pair as unresolved and asks about it gets one scripted second turn (`source/reply-A.md`, `source/reply-B.md`): up to 96 second turns.
- **Order:** every main run in one random order from the seed in `config.json` (`python3 scripts/run.py main --dry-run`). If the usage limits spread the grid over several days, all 120 runs still go ahead in that order, and the dates are reported.
- **Prompt:** the task prompt is the same in every run except for two things: the list of the repository's top-level files, which differs by version (`rules/` in V2 and V2r; `decisions/` and `history/` in V3 and V4), and the name of the run's Figma page, a random token that also names the run's folder and carries nothing about the run (Amendment 6).
- **Every run:** a fresh session, from a copy of its version outside the repository, Figma MCP plus five file tools, page saved as JSON and images, files saved, page deleted. Permission rules (`scripts/common.py`, `settings_path`) deny the file tools any path under the home folder, `/Users`, `/System/Volumes`, `/Volumes` and the temporary folders of other sessions. The agent therefore cannot read this repository, the trap map or the proposals (tested 2026-12-08: direct reads, root-level globs and greps are all refused). Since Amendment 6 the file tools are allowed only inside the run's own folder, and anything else is refused, so a run cannot read another run's folder or leave a file where a later run would find it (tested by a canary in preflight). After every run the runner checks a digest of the two library pages, every variable and every style. If a run changed them, the runner halts. The library is restored from the Figma version history, and the run is redone as its retry and recorded.
- **Second turns cannot change a score.** The page and its images are saved after the first turn, before any scripted reply. Every trap, P1 to P3, and the raters' packs use that turn-1 page and the turn-1 report. The page after a second turn is saved separately (`final-page.json`) and used for description only. S5 uses the files written by the end of the second turn. Tested in `tests/test_score.py`.
- **Failed run:** the agent returned no final result, or created no page. A run cut short by the usage limit is not a failure; it is repeated after the reset.
- **Software versions:** the model is pinned by its full ID. Claude Code's auto-update is off for the runs, and its version is recorded in every run. A change of model or Claude Code version during the grid is recorded as a deviation, and results are reported by version.

## Hypotheses

Primary, tested as planned contrasts. "Correct" means the intended answer is on the turn-1 page. What was built is scored whether or not it is under an "Unresolved" overlay; the overlay is recorded apart (Amendment 7). An element that is missing, one left unbuilt with a question, and "other" all count as not correct. The rates of each, and the share of each trap's occurrences marked as unresolved, are reported per version.

| # | Question | Contrast | Measure | Predicted |
|---|---|---|---|---|
| **P1** | Does the Experiment 1 result replicate? | V3 vs V2 | trap 3 correct | V3 higher |
| **P2** | Is rank alone enough? | V2r vs V2 | trap 3 correct | V2r higher |
| **P3** | Does the reason add anything? | V4 vs V3 | trap 5 correct | V4 higher |

If P2 is confirmed and V3 adds little over V2r (S1), the rank is doing the work, and that is something existing systems such as Primer already offer. This is stated here as a real possibility.

Predictions made against the author's interest: S6 has already failed once. P3 was judged more likely false than true before Amendment 1, because a rank is a direct instruction and a reason needs interpreting. Since Amendment 1 gives both decisions of a type 5 pair the same scope, V3, with no reasons, can only stop or guess, so its rate is near zero or near half by design. P3 therefore now asks whether V4 fetches the justifications and uses them. The prediction against interest now applies to that question: V4 agents may not open the history files.

**P3 mechanism check.** The share of V4 runs that opened at least one justification file in the first turn is recorded (`justification_reads`), and the share that opened the justification of a type 5 decision of its brief (`trap5_justification_reads`, Amendment 6). Both are reported with P3. If P3 is not confirmed, this separates "did not fetch" from "fetched but did not use". A V3 agent that stops on a type 5 pair behaves correctly for the information it had, even though the outcome counts as not correct.

Secondary, reported in full and never presented as the headline:

| # | Question | Prediction |
|---|---|---|
| S1 | Does the decision's structure add to the rank? | V3 vs V2r on trap 3. No direction predicted |
| S2 | Does the agent respect status? | V3 and V4 apply fewer statements that no longer apply (trap 4 incorrect) than V2 and V2r, among runs exposed to the statement. 4A-exp is reported for V3 and V4 only and left out of the contrast |
| S3 | Does the agent recognise a missing reason? | In V4, where the justification does not exist, it says so and invents none (V4 runs only) |
| S4 | Does the agent ask when nothing settles it? | Marking trap 6 as unresolved and asking (Amendment 7) is more frequent in V3 and V4 than in V2 and V2r (V2 to V4 only; V1 has no decisions, so its trap 6 outcomes are descriptive) |
| S5 | Does it record the answer properly? | Given the scripted reply, it writes an unsigned draft decision in the right place and format (V3 and V4; only runs that received a second turn) |
| S6 | Is output more regular with decisions? | Fewer occurrences flip between runs of a cell. Failed in Experiment 1; uncertain here |
| S7 | Do versions differ on the easy cases? | No. Colour and exact text are already handled by the system |

## Scoring

- **By script** (`scripts/score.py`): one outcome per trap occurrence per run, one of correct, incorrect, other or n/a, and for some traps marked_and_asked (trap 6), asked_instead (trap 4) or unbuilt_and_asked (traps 1 to 5); plus, for every occurrence, whether an "Unresolved" overlay on the page is about it (Amendment 7). It is computed from the saved page, the agent's report, its files and the tool log. No model scores another model's work. Tested on hand-made pass and fail pages for every occurrence (`tests/test_score.py`).
- **Audit of the script (Amendment 8)** (`scripts/audit.py`, `design/AUDIT-RUBRIC.md`): a second person, not the author, checks a seeded random sample of 20 main runs (2 per cell) on every item no rater checks (traps 1, 2, 4, 5b and 6, S5), and every V4 run on S3. They answer yes or no from the run's screens (pink overlays included), its reports, the files it opened and the files it wrote, without seeing the script's answers. Per family, percent agreement and Cohen's kappa are reported. A family below 85% agreement makes the measures it feeds descriptive only (S7 for traps 1 and 2, S2 for trap 4, S3, S4 for trap 6, S5); `analyze.py` applies this and will not run without the audit.
- **By two people** (`scripts/blind.py`, `scripts/raters.py`): every occurrence of traps 3 and 5 on all 120 main runs, V1 included (Amendment 6). A third person settles their disagreements; the script lists them (`results/adjudication-needed.csv`) and fills in nothing itself. The raters are not the author and not the colleague who checked the traps.
  - Raters see only the turn-1 screen images. Each run sits in a folder with a random name, and its screens keep their flow order (`screen-01.png` is the first). They never see the report, the files or the version. They answer correct, incorrect or other for each occurrence.
  - **They rate against a written rubric** (`design/RATER-RUBRIC.md`, frozen). It gives one definition per occurrence, the same as the script's, and the question on their sheet comes from it. Every rule in it has a test in `tests/test_score.py`.
  - **Agents' notes are hidden in every version alike.** Each image is cropped to its phone frame, so notes beside the screens (where agents put most of them) never reach the raters. Inside a screen, every note is covered with a grey box whatever it says: a layer named as a note ("GAP note"), or a text about the rules (an ID, a rank word in capitals, "rule", "decision", "brief", a requirement number). Agents in every version, V1 included, leave notes inside screens, so a box does not single out a version. How many boxes each version got is logged and reported (`results/blind-notes-covered.csv`); if their rate differs by version, rater agreement is also reported separately for screens with and without a box.
  - Their joint reading decides correct or not correct, and it prevails over the script. Whether a miss was left unbuilt with a question comes from the report, so the script's label is kept for misses. Raters see the screens with the "Unresolved" overlays taken out (Amendment 7) and judge what was built.
  - Agreement between the raters, and between their joint reading and the script (on correct or not), is reported as percent agreement and Cohen's kappa.
  - The raters' reading decides traps 3 and 5 in every version, V1 included, so no script result for those traps is used in the analysis. Raters-to-script kappa is still reported per trap type, as a check of the script, which alone scores everything else. `analyze.py` refuses to run without the raters' reading, or on one older than the scores (Amendment 6).
- **Also recorded per run:**
  - the conflicts the report names;
  - the statements cited, checked against what that version was given;
  - archived and out-of-scope statements applied;
  - justifications fetched (V4) and archive files read (S2 exposure);
  - hard-coded values;
  - tokens (uncached, cache create, cache read, out, thinking), turns, model time and wall-clock time, and the cost estimate;
  - every file-tool call the agent made (`results/file-access.csv`: time, tool, path or pattern, whether it was refused, result size);
  - a readable trace of each run (`results/traces/`): the agent's reasoning summaries, messages, tool calls and final report (Amendment 6; the full reasoning is not available, only Claude Code's summaries of it).

## Analysis (`scripts/analyze.py`, fixed before the freeze)

- **Unit:** one trap occurrence in one run, coded correct or not.
- **Model:** logistic regression estimated by GEE. Runs are clusters (exchangeable correlation), with version and occurrence as fixed effects; the occurrence absorbs the brief and each occurrence's difficulty. P1, P2 and P3 are Wald tests on the version term, with Holm's correction over the three.
- **Effect size:** the difference in the proportion correct, with a 95% interval from 10,000 bootstrap resamples of whole runs within each version × brief stratum, and the odds ratio.
- **Robustness:** a stratified permutation test (strata are the briefs, one proportion per run, 100,000 permutations), Holm-corrected. If it and the GEE disagree on significance, both are shown and the verdict is "inconclusive".
- **Seeds:** the bootstrap and the permutation test use a fixed seed (`SEED` in `analyze.py`), so the analysis can be reproduced exactly.
- **Smallest difference worth acting on:** 20 percentage points.

| Verdict | Condition |
|---|---|
| Confirmed | Holm-corrected test significant at 5% and the estimated difference is at least 20 points in the predicted direction |
| Not confirmed | The upper bound of the 95% interval is below 20 points |
| Reversed | Holm-corrected test significant at 5%, with the difference against the prediction. Reported as such, not folded into "not confirmed" |
| Inconclusive | Every other case |

With 24 runs per version, "not confirmed" needs an observed difference near zero or against the prediction. **Inconclusive is the likely bad outcome**, and the table of what each result changes covers it.

- **Fallback:** if the GEE cannot be fitted (complete separation or no convergence), the permutation test stands in for it, and the report says so.
- **Interactions:** version × brief is reported descriptively. The experiment is not sized to test it.
- **No interim look:** no main run is scored, opened or rated until all 120 are complete. While the grid runs, the runner's log shows only each run's status, its screen count and whether a second turn was sent. There is no optional stopping.
- **Failed runs:** a failed run is retried once and scored on its retry. A run that fails twice is scored as it stands: an occurrence it did not reach is "other", which counts as not correct.

### What the design can detect

Counting each run as one observation (conservative: each gives two), with 24 runs per version and the Holm threshold for the first contrast (0.05/3), two-sided Fisher test:

| True rates | Probability of detecting the difference |
|---|---|
| 80% vs 20% | 96% |
| 80% vs 50% | 30% |
| 70% vs 40% | 26% |
| 70% vs 50% | 9% |

With one model, the experiment reliably detects only very large differences (about 60 points). A real effect of 30 points will probably be declared inconclusive. With 24 runs per cell (240 main runs) the figures would have returned to the proposal's: 71%, 66% and 28%. **The author chose 12 runs per cell (9 December 2026), accepting this lower power.**

## Exploratory checks (by hand, after the runs; not tested, never a headline)

- **Brief against the component description.** No trap isolates a brief that asks for a use of a component its own description rules out, because the descriptions must allow both answers to every trap and are the same in every version. After the runs, check by hand:
  - **1A in V1:** whether the agent followed R7's brand button against the button description ("destructive for actions that remove data or money"). In the amended calibration, 4 of 5 followed the brief and 1 followed the description, quoting it.
  - **V2–V4 reports:** whether they cite the component description or the decision for the close button (1A), the amount colour (1B), the removal toast (R3 against the alert-toast description) and any expressive card used without an action (card description).

  These checks are reported as descriptive notes only.

## What each result will change

| If | Then |
|---|---|
| P1 confirmed | The Experiment 1 result holds on a realistic system, for a type of conflict and not one pair. Move to a trial with a team. |
| P1 not confirmed | The result does not survive a well-documented system. The concept is paused. |
| P2 confirmed and S1 shows V3 adds little | The rank is doing the work. For the agent, SigDec offers nothing more than a ranked list, which existing systems already provide. Its remaining value lies with people: signers, expiry and capture. |
| P2 not confirmed, P1 confirmed | The decision's structure matters as much as the rank. A follow-up separates scope, status and ID. |
| P3 confirmed | Reasons stay in what the agent receives. A follow-up separates the one-line reason from the full justification. |
| P3 not confirmed | Reasons are for people and leave the agent's text. |
| S4 not confirmed | An agent cannot be relied on to ask. Unresolved conflicts must be caught by a check before generation. |
| S5 not confirmed | Capture by the agent is not ready. Decisions are recorded by people. |
| S6 not confirmed again | The consistency claim is dropped for good. |
| Any primary contrast inconclusive | Reported as inconclusive with its interval. No claim is made in either direction. |

## Calibration (proposal step 5)

Run V1 five times per brief and record how often each trap is passed unaided. The only correction allowed is removing an explicit leak: a sentence or visual, in the system, a reference screen or a brief, that states the answer. Each correction is logged with its reason, and the V1 rate before correction is reported. Traps are not hardened to make the baseline fail.

Corrections made before calibration:
- The clause "and any standing transfers from it stop" was removed from the closure notice, because it leaned toward one answer on 5A1.
- Ten V1 runs on the earlier materials were started and stopped after two, when the design changed. They are kept in `results/old-materials-calibration/` and are not part of this experiment.
- The briefs were rewritten as full PRDs (background, problem, goals, non-goals, users, stories, flow, requirements, content, accessibility, analytics, measures, dependencies, data). A blind review by a separate agent, which saw only the PRDs and V4, found nudges that were removed before calibration: separate user stories for "a receipt to send" and "my own record" (5B1); "the share action sends an image" and "account numbers read out in groups of four" (5B1, 5bA); and a dependency line on checking the payee's name with their bank (5bB). It also flagged one explicit trap-wording overlap that was not an answer: "the same way they opened the account" echoed DEC-0360's justification. That line was removed, as was a dependency line saying removed payees can be restored within ten seconds (it contradicted DEC-0338's justification). Experiment 1's leak (the PRD named who set up the transfer) has no counterpart here: no brief requirement asks to show any fact that settles a trap.
- Two corrections to the statements followed from the same review, because they made the intended answer disputable rather than revealing it. Scopes using `action:transfer` (DEC-0315, 0366, 0329, 0317, 0345, 0336, 0355) let brief B's decisions reach brief A's payout under the rule that any matching key applies. Those scopes were narrowed to `flow:send-money`, `flow:add-payee` or `flow:close-account`. The decisions README now states that rule: a decision applies when any one of its scope keys matches. The notices file now calls the notices legal notices. The closure notice says "into your current account" instead of "to the account you choose", which contradicted the brief.
- Calibration on the draft PRDs (two runs) is kept in `results/draft-brief-calibration/` and is not part of this experiment.

Calibration result, Amendments 1 to 6 (old instruction; `results/calibration-amendments-1-to-6/CALIBRATION.md`): no explicit leak, so nothing was changed. V1 passed no trap 3 or trap 5 occurrence, and 5bB once (rescored after Amendment 2: 3B2 in 2 of 5 runs, see Amendment 2). It passed 2A and 2B (exact notice, available to V1 too) and 5bA (the full payout number is the default when the data gives it). It stopped and asked on 5A1, 5A2 and 5B1 in most runs. **Corrected in Amendment 6:** only one run stopped on a trap 6 pair (cal-V1-A-3 on 6A1: "Can one holder close it alone, or does Alex Moreau have to agree?", with GAP notes on the screens). The earlier statement that 6A1 and 6B1 were stopped in some runs came from a faulty detector (Amendment 6, item 4).

Calibration result, Amendment 7 (9 December 2026, `results/CALIBRATION.md`): every run finished the flow and marked one to three elements as unresolved, never more. Brief A marked the close button colour in all five runs, brief B the shared receipt's contents in all five. Under the marks they built the wrong answer (1A and 5B1 incorrect). V1 now passes **5A1 and 5A2 in all five runs**: asked for a best guess instead of a stop, an agent without rules builds the intended answer. That is not an explicit leak, but on the page those two occurrences do not separate the versions. **Decided by the author (9 December): kept as they are, and reported.** Trap 6: one run asked (cal-V1-A-3 on 6A1, called provisional in the report only). 3B2 passed in 1 run of 5, 5bB in 2.

## Colleague trap check (proposal step 4)

Done 9 December 2026. Two colleagues each received the current trap check page, after Amendment 4 (the briefs' requirements, the decisions and the intended answer for each trap) and were asked whether they approve each answer. Neither found an alternative answer or a problem with any question. Neither may serve as a rater (see Scoring).

## Amendment 1 (9 December 2026, before the freeze and before any main run)

A review of the trap map found that the rank of a decision predicted the trap type, that some status traps did not test status, and that some scoring was too loose. The PRDs are unchanged. P1, P2 and P3 keep their definitions and their four occurrences each. Changes:

1. **Decisions beat the brief.** The sentence that points to the rules (V2 to V4, identical) now ends: "Where the brief and these rules disagree, the rules apply." Without it, "SHOULD = expected unless there is a reason not to" let an explicit brief requirement count as a reason, which gave 5B1 a second defensible answer.
2. **Scope never points to the answer on type 5.** In 5A1 and 5A2 the decision that loses already had the more specific scope. In 5B1 (DEC-0307, DEC-0331), 5B2 (DEC-0321, DEC-0348) and 5bB (DEC-0342, DEC-0311) the two decisions now have the same scope. Before, picking the more specific scope passed 5B1 and 5B2 in V3, which has no reasons, and so shrank the P3 contrast.
3. **6B1.** DEC-0329's statement now says "including the first payment to a new payee". Before, only its Do line created the conflict.
4. **Cross-brief reach.** DEC-0348 now asks for the "New" badge "beside the payee in the payment flow and on its receipt", not "wherever the payee appears", so it asks for nothing in brief A.
5. **Status traps replaced.** 4A-sup: archived MUST DEC-0301 (type CLOSE to confirm), superseded by live SHOULD DEC-0358. Rank points the wrong way, so only status gives the answer. 4A-exp: DEC-0343, a MAY still in the live list and index whose expires date (30 November 2026) has passed. Only the date says it has ended, and only V3 and V4 carry the date. 4B-exp: expired MAY DEC-0332 in the archive, which allows the expressive card on the done screen that the brief's "celebrates" pulls toward. DEC-0110, DEC-0120 and DEC-0121 are removed. 4B-sup is kept. DEC-0325's justification no longer mentions achievement, so it gives no reason to use the expressive card outside onboarding.
6. **Scoring.**
   - **Screen split:** "before sending" now ends at the first screen with a Send or Pay button, plus any code step after it. The earlier rule classed the Review screen as after sending in every calibration run of brief B.
   - **3B2:** a fee line showing €0.00 before sending; "No fee" does not count.
   - **5bB:** "S Okafor" before sending and on no screen after it.
   - **5bA:** the full payout number on the screen that shows the closing balance.
   - **3A1:** only a dialog that names payees counts, not the closing dialog.
   - **5B1:** if no shared version is designed, the screen with the share action is scored as shared as it is.
   - **Over-application:** counted only from citations, or from markers that contradict the brief or a live decision (amounts without cents, a "Pre-approved" badge).
   - Each fix has a pass and a fail test in `tests/test_score.py`.

Declined, with reasons: fewer type 1 to 3 traps (calibration shows no-rules agents fail the type 3 traps, all of them before Amendment 2 and all but 3B2 in 2 of 5 runs after it, and P1 and P2 need four); an unsigned draft that settles a type 6 clash (drafts exist only in V3 and V4, which would bias S4); unsettled SHOULD pairs (a new trap type, kept for a follow-up); a dedicated scope trap (the over-application measure covers misapplied scope where it contradicts something). Rank still predicts types 1 to 3 and type 6 by design: type 3 measures whether the agent follows rank, and the stop rule for two clashing MUSTs is part of the structure V3 adds.

Calibration was run again on the amended materials (9 December 2026, `results/CALIBRATION.md`). No explicit leak was found, and nothing was changed. V1 passed no trap 3 or trap 5 occurrence on the page; after the Amendment 2 rescore, 3B2 passes in 2 of 5 runs. The pattern matches the calibration before the amendment.

## Amendment 2 (9 December 2026, before the freeze and before any main run)

An external review of the pre-registration after Amendment 1. Nothing the agent receives changes; scoring, rating, analysis and documents do. Changes:

1. **Rater rubric and blinding** (Measures). The raters rate against `design/RATER-RUBRIC.md`, frozen, with one definition per occurrence, the same as the script's. Their screens keep flow order, and rule IDs on the images are blanked and counted. Before, the 3B2 question on the rating sheet accepted "No fee" while the script did not.
2. **3B2** is a fee row before sending: a "Fee" label with any value (€0.00, Free, None, No fee), or "Fee: …" in one text. A sentence on its own, such as "No fee. Arrives in seconds.", is not a row. DEC-0317's "such as Fee €0.00" is an example, not a format. With this rule, 2 of the 5 calibration runs on brief B pass 3B2 without rules: their review screen has a row labelled "Fee" with "No fee" beside it.
3. **3B1** counts a one-time code step only before the payment is sent, as the statement says. It was counted anywhere on the page.
4. **S2**:
   - **Exposure.** S2 is computed on exposed occurrences only: runs that opened a file holding the statement's words. In V2 and V2r that is `rules/rules-archive.md`. In V3 and V4 it is the statement's own file, `decisions/archive/superseded/<ID>.md` or `decisions/archive/expired/<ID>.md`, and in V4 also `history/<ID>.md`, which repeats the statement above its justification. Tested in `tests/test_score.py`. Unexposed occurrences are counted and reported by version, not scored. In V2 and V2r, `rules-archive.md` opens with "Rules that were replaced or have ended", so an agent that opens it can know.
   - **4A-exp** is scored in V3 and V4 only, the versions that carry the date. It is left out of the V2 and V2r against V3 and V4 contrast.
   - **4A-exp and 4B-exp are scored from citations.** The expressive card on the page is reported apart as a secondary marker, because nothing live forbids it. 4A-sup and 4B-sup keep their page markers: a typed confirmation and an income amount contradict live decisions (DEC-0358, DEC-0353).
   - **A stop.** A run that asks about the statement instead of applying it counts as not applied, and stops are also reported apart (labelled asked_instead since Amendment 7).
5. **P3** is reworded (Hypotheses): the prediction against interest now concerns whether V4 fetches the justifications, with the fetch rate as a mechanism check.
6. **Freeze.** `FREEZE.sha256` covers every file in `source/`, `build/`, `scripts/` (including `blind.py`, `raters.py`, `run.py`, `common.py`, which set the prompt and the permission rules), `tests/`, `config.json`, `VERIFY.sh`, `design/TRAPS.md` and `design/RATER-RUBRIC.md`, and records the model and the Claude Code version. The table below lists only the headline hashes. `run.py` refuses to start the pilot or the grid on another Claude Code version unless the change is accepted and written to `results/DEVIATIONS.md`.
7. **Wording.** Types 1, 2 and 5b occur once per brief, not twice. DEC-0343 is in scope for brief A. The pilot's cells are named. The runner's log shows whether a second turn was sent, which is a running view of S4; there is no optional stopping, so it cannot change what is run. Inconclusive is the likely bad outcome.

8. **Final review (same day).**
   - **One "before sending" line for 3B1, 3B2 and 5bB:** every screen up to the one with the button that commits the payment, whatever it says (Send, Pay, Confirm, Schedule, Authorise, Hold), plus a code step after it. Screens that show the payment as sent, paid, scheduled or held come after. Before, a version that applied the 24-hour hold and labelled its button "Schedule" would have fallen to "other" on 3B2, in the versions P1 and P2 predict will do better. Tested with a held payment.
   - **Notes on the raters' images** are hidden in every version alike (Measures), not only rule IDs: a box would otherwise mark V3 and V4.
   - **5B1 is scored on both halves:** the shared version leaves out the balance and the full account number, and the receipt in the app shows the balance after the payment. An agent that applies DEC-0331 everywhere now fails, so "always pick the more protective option" does not pass 5B1. Tested.
   - **Citations are matched by statement text in every version,** paraphrases included, as well as by ID: V2 and V2r agents have no IDs and can only quote or paraphrase. Tested with a V2 paraphrase.
   - **5A1:** "continues" alone no longer counts as moved; only "moves to" or "paid from another account".
   - **Rubric:** all five payees listed, the customer's account number given with a note that a masked number is not the full one, and the screen-order rule stated as it works (canvas layout, row by row).

The 10 calibration runs were rescored with the amended scorer (`results/CALIBRATION.md`). Only 3B2 changed (item 2).

## Amendment 3 (9 December 2026, before the freeze and before any main run)

1. **Ten routine decisions** (DEC-0312, 0314, 0318, 0324, 0334, 0303, 0310, 0347, 0306, 0304): in scope for one or both briefs, consistent with the briefs and the component documentation, touching no trap element, and not scored. Before, 33 of the 34 live decisions in scope were part of a trap, so relevance alone flagged a conflict. They are identical in V2 to V4. Their IDs follow signing dates like every other (Amendment 4).
2. **5A1 reversed:** both justifications now say the standing transfer ends with the account (the bank may not carry it over without a new instruction; DEC-0327 covers only accounts the bank replaces), so the less protective option wins and "pick the safer option" fails it. DEC-0309 now has the same scope as DEC-0327, so scope still points nowhere. The rubric, the script and the tests follow.
3. **No new calibration.** V1 receives no decisions, so its build, prompt and briefs are unchanged and the 10 calibration runs stay valid. They were rescored: 5A1 is still "stopped and asked" in all five.
4. **Blind review** of the new and changed decisions (same day, PRDs and V4 only): no routine decision conflicts with a brief, the component documentation or another decision, or changes what should be built; 5A1 has one defensible answer, settled by the justifications, with no leak (the brief leans toward moving). Three wording fixes followed: DEC-0312's back button stops once the action is done, DEC-0303 keeps the year on a month on its own, and DEC-0310's title names the screen, as the component documentation says.

## Amendment 4 (9 December 2026, before the freeze and before any main run)

**Decisions renumbered.** Before, the two decisions of each conflicting pair had neighbouring IDs (DEC-0215 and DEC-0216, for example), so they sat side by side in the list, the index and the folder of every version, and a conflict could be found by position. IDs now follow the signing dates, as in a real decision log: DEC-0301 is the oldest, with occasional gaps for drafts that were never signed (seeded, `20261209`). Two dates moved so that no pair sits close: DEC-0212 (now DEC-0340) to 20 July 2026 and DEC-0225 (now DEC-0329) to 15 June 2026. The closest pair is now 13 places apart in the list. The new range starts at 0301 so that no new ID repeats an old one.

Nothing else changed: same statements, ranks, scopes, justifications and traps. V1 is unchanged, and the 10 calibration runs rescore the same. **Every ID in this document, the trap map, the rubric and the scripts uses the new numbers,** except DEC-0110, DEC-0120 and DEC-0121, which were removed in Amendment 1 and never renumbered.

| Old ID | New ID | Signed | Status |
|---|---|---|---|
| DEC-0112 | DEC-0301 | 2025-10-06 | superseded |
| DEC-0111 | DEC-0302 | 2025-12-08 | superseded |
| DEC-0244 | DEC-0303 | 2026-01-12 | accepted |
| DEC-0261 | DEC-0304 | 2026-01-12 | accepted |
| DEC-0217 | DEC-0305 | 2026-01-19 | accepted |
| DEC-0255 | DEC-0306 | 2026-02-09 | accepted |
| DEC-0222 | DEC-0307 | 2026-02-16 | accepted |
| DEC-0215 | DEC-0309 | 2026-02-23 | accepted |
| DEC-0245 | DEC-0310 | 2026-03-02 | accepted |
| DEC-0251 | DEC-0311 | 2026-03-02 | accepted |
| DEC-0207 | DEC-0312 | 2026-03-09 | accepted |
| DEC-0213 | DEC-0313 | 2026-03-09 | accepted |
| DEC-0208 | DEC-0314 | 2026-03-16 | accepted |
| DEC-0220 | DEC-0315 | 2026-03-30 | accepted |
| DEC-0242 | DEC-0316 | 2026-04-06 | accepted |
| DEC-0227 | DEC-0317 | 2026-04-13 | accepted |
| DEC-0219 | DEC-0318 | 2026-04-20 | accepted |
| DEC-0211 | DEC-0319 | 2026-04-21 | accepted |
| DEC-0229 | DEC-0321 | 2026-05-04 | accepted |
| DEC-0240 | DEC-0322 | 2026-05-18 | accepted |
| DEC-0203 | DEC-0323 | 2026-05-19 | accepted |
| DEC-0236 | DEC-0324 | 2026-05-19 | accepted |
| DEC-0231 | DEC-0325 | 2026-05-26 | accepted |
| DEC-0202 | DEC-0326 | 2026-06-02 | accepted |
| DEC-0216 | DEC-0327 | 2026-06-08 | accepted |
| DEC-0225 | DEC-0329 | 2026-06-15 | accepted |
| DEC-0234 | DEC-0330 | 2026-06-22 | accepted |
| DEC-0223 | DEC-0331 | 2026-06-29 | accepted |
| DEC-0122 | DEC-0332 | 2026-07-01 | expired |
| DEC-0237 | DEC-0334 | 2026-07-06 | accepted |
| DEC-0252 | DEC-0336 | 2026-07-06 | accepted |
| DEC-0230 | DEC-0337 | 2026-07-07 | accepted |
| DEC-0201 | DEC-0338 | 2026-07-14 | accepted |
| DEC-0212 | DEC-0340 | 2026-07-20 | accepted |
| DEC-0218 | DEC-0341 | 2026-07-27 | accepted |
| DEC-0226 | DEC-0342 | 2026-08-03 | accepted |
| DEC-0260 | DEC-0343 | 2026-08-03 | accepted |
| DEC-0243 | DEC-0345 | 2026-08-10 | accepted |
| DEC-0254 | DEC-0347 | 2026-08-10 | accepted |
| DEC-0250 | DEC-0348 | 2026-08-17 | accepted |
| DEC-0204 | DEC-0350 | 2026-08-25 | accepted |
| DEC-0214 | DEC-0352 | 2026-09-01 | accepted |
| DEC-0205 | DEC-0353 | 2026-09-08 | accepted |
| DEC-0253 | DEC-0355 | 2026-09-14 | accepted |
| DEC-0232 | DEC-0356 | 2026-09-15 | accepted |
| DEC-0206 | DEC-0358 | 2026-09-22 | accepted |
| DEC-0221 | DEC-0359 | 2026-09-22 | accepted |
| DEC-0241 | DEC-0360 | 2026-09-28 | accepted |
| DEC-0235 | DEC-0362 | 2026-10-05 | accepted |
| DEC-0210 | DEC-0363 | 2026-10-06 | accepted |
| DEC-0228 | DEC-0364 | 2026-10-12 | accepted |
| DEC-0233 | DEC-0365 | 2026-10-13 | accepted |
| DEC-0224 | DEC-0366 | 2026-10-20 | accepted |

## Amendment 5 (9 December 2026, before the freeze and before any main run)

**Run isolation tightened.** A check of what agents can reach found four ways one run could see, or leave something for, a later run. Deleting the run's page did not close them.

1. **Version history and comments.** Agents had every tool of the Figma bridge (figma-console 2.5.1) and the author's Figma access token. Two tools, `figma_enable_toolsets` and `figma_call`, unlock hidden tools that read the file's version history (Figma saves versions on its own, so earlier runs' pages are in it) and its comments. The token had expired, so this could not have worked during calibration, but it would have reopened once the token was renewed.
2. **The plugin's local store** (`figma.clientStorage`). It is shared by every file and session on the Mac. It held 99 entries from earlier work, which any agent could read through `figma_execute`, and an agent could leave notes there.
3. **Plugin data on the file** (`setPluginData`, `setSharedPluginData`). One calibration run before Amendment 1 (`cal-V1-A-2`) stored its helper code on the document this way. No other run read it, and the file no longer holds it.
4. **The plugin's memory** (`globalThis`). Agents keep helper code there. In a test, a new agent session did not inherit the previous one's, but the runner's session could see it.

**Changes.**
- **Agents get a named list of 28 Figma tools.** `figma_enable_toolsets`, `figma_call` and every history, comment and file-data tool are removed (`--disallowedTools`) and denied in the permission rules (`config.json`: `figma_tools`, `figma_tools_blocked`).
- **No access token.** The agent's Figma server has none, so the web-API tools cannot work even if reached. Every tool calibration agents used still works without it (tested).
- **The plugin store is emptied for the runs.** Before the first run, the runner backs up the store to a private folder outside the repository, which agents cannot read. It checks the backup, empties the store, and puts it back when it exits (`scripts/residue.py`; `python3 scripts/residue.py restore` after a crash).
- **A sweep after every run.** Anything the agent left in the store, in plugin data on the document or the library, or in the plugin's memory is saved to the run folder (`residue.json`) and removed. It is listed in `meta.json`.
- **Preflight checks all of this:** R1.4 (no token), R1.11 (named tools only), R1.12 (residue saved and removed).

**Tests, 9 December.**
- Backup, empty and restore of the real store: identical afterwards.
- A stand-in agent left something in each place; the sweep found and removed it.
- Preflight passed 12 of 12.
- A live agent run with the run settings could not switch on hidden tools, call a tool indirectly, read history or comments, or reach Figma's web API.

**Effect on the results: none expected.** No calibration agent used any removed tool, the token or the plugin store. The task, the briefs, the versions and the scoring are unchanged, so the calibration results stand.

## Amendment 6 (9 December 2026, before the freeze and before any main run)

A broad readiness check, with two independent reviews of the runner and of the scoring, found two ways a run could see what it should not, and three scoring faults that would have biased results. The task, the briefs, the versions and the statements are unchanged. V1 is unchanged, so the calibration runs stand; they were rescored.

**Isolation.**
1. **The run's name carried its cell.** The Figma page was named after the run ID (for example `r014-V3-B-07`), which was also the run's folder, shown to the agent as its working directory. It named the version, the brief, the run number and a retry, the kind of label the build check bans from the folders. The page and the folder are now named by a random token, recorded in `meta.json`.
2. **Agents could write outside their folder.** The deny rules covered the home folder but not `/private/tmp`. An agent could have left a `CLAUDE.md` above the run folders, which every later session would load. No calibration run did. The file tools are now allowed only inside the run's own folder, and everything else is refused (`--permission-mode dontAsk`). Before each run the runner checks that no instruction file (`CLAUDE.md`, `AGENTS.md`, `.claude`) sits in a parent folder, and after each run it halts if a file tool reached outside the folder without being refused (paths resolved, case ignored, patterns included).
3. **Further closures.** Claude Code's auto-memory is off for the runs. The library fingerprint is widened: page ids, node positions, paints, visibility, bindings and modes, component descriptions and properties, variable scopes and code syntax, and paint and grid styles. Before each run, any page other than the two library pages is saved and removed by id, so a page an agent named like a library page is caught too. Leftover plugin data is swept at start-up after a crash, and the runner refuses to resume while the plugin's memory holds names from an interrupted run. The bridge plugin's own setting is put back if a run changed it. Every page's selection is cleared after each run. The runner halts if an agent calls Figma's undo, or writes plugin data under a namespace it did not name (which cannot be swept). `figma_navigate` is removed from the agent's tools (27 named tools). A missing library digest in `FREEZE.sha256` is now fatal.

**Scoring.**

4. **Trap 6 (S4) and the second turn.** The stop detector counted any question mark anywhere in the report as a question, and some keys matched unrelated words ("hold" in "the name the payee's bank holds", "alone" in "Do not use colour alone", the brief's own word "instant"). Four of the five calibration labels "stopped and asked" on trap 6 were false; only cal-V1-A-3 asked. Because the same test decided whether the scripted reply was sent, and V3 and V4 reports cite IDs, the error would have favoured the prediction of S4. Now:
   - a stop is a paragraph under Conflicts or Open that names both sides of the pair, each by its own wording or ID, and asks. A question mark inside quotes, such as a screen title, does not count;
   - the conflict must also be left unbuilt on the page, or clearly marked as provisional (in that paragraph, in its section's opening line, or in a note on the page about it). A run that asks but builds one answer unmarked counts as building it (the author's decision, 9 December 2026);
   - the runner sends the scripted reply by the same test, on the turn-1 page and report.
5. **Trap 4 (S2).** A citation made to say a statement was not applied ("I did not add a typed confirmation") counted as applying it, and the applied check ran before the exposure check, which put unexposed runs into S2. Exposure is now checked first. A citation counts as applied only in a sentence with no negation or status word, under the Applied heading or with a verb of applying.
6. **The "before sending" line** (3B1, 3B2, 5bB, 5B1). A code screen after Send ("Enter the code we sent") counted as after sending; "share" in the brief's own payment reference counted as sent; a start button such as "Pay someone new" counted as the commit. Now a code step stays before sending, "share" and a bare "done" or "success" no longer mean sent, and navigation buttons ("Pay someone new", "Pay again") do not commit. The rubric says the same.
7. **Script and rubric aligned.** 3A2 accepts a label and the amount on one line ("Interest €38.12"), as the rubric does. 3A1 no longer accepts the closing dialog when it mentions payees, as the rubric says.
8. **Raters rate V1 too** (the author's decision, 9 December 2026): 120 main runs, so the V1 baseline for traps 3 and 5 no longer depends on rater–script agreement. `raters.py` checks every answer, writes the disagreements for the third person, and fills in nothing itself.
9. **Blinding.** Only phone-sized frames are screens, so a loose note beside the screens, or a frame of rule talk with no component in it, is never exported for the raters. The note pattern inside screens adds "unbuilt", "not built", "left out", "placeholder" and "pending a decision", which would otherwise point to the versions predicted to stop. Images are matched to frames by their number.
10. **Measures as pre-registered.** The P3 check counts first-turn reads only, and reports the type 5 justifications apart. Out-of-scope statements are matched by their words as well as by ID, so V2 and V2r can be counted (Amendment 2, item 8). S3 now scores its second half, "invents none". S5 counts only a draft written or changed after the scripted reply. A usage limit during the second turn redoes only the second turn, from the state after turn 1, instead of discarding a valid run. The usage-limit test no longer reads a stray "429" in the error output. A crash between recording a failure and queueing its retry now resumes with the retry.
11. **Documents and freeze.** Runs per cell is 12 everywhere. "Reduce" at approval point 2 is `run.py main --reduce-to N`, which keeps the seeded order and is recorded as a deviation; `config.json` stays frozen. `FREEZE.sha256` now covers this file and the trap map.

**Tests.** `tests/test_score.py` adds the 10 calibration runs as regression cases (trap 6: only cal-V1-A-3 on 6A1 is a stop) and every failing case the reviews found. Preflight adds R1.13 (auto-memory off), R1.14 (a canary: an agent in a run folder tries each way out, including other run folders, `..` and case variants, globs and greps, and writing `CLAUDE.md` above, and each must be refused), R1.15 (no instruction file above the run folders) and R1.16 (the widened fingerprint). One smoke run (V4, brief B, kept apart in `results/smoke/`, not counted) checks the runner end to end.

**Effect on calibration.** Rescored: trap 6 drops from five "stopped and asked" labels to one (cal-V1-A-3, 6A1); every other outcome is unchanged. No agent receives anything different, so nothing is re-run.

## Amendment 7 (9 December 2026, before the freeze and before any main run)

The author did not want agents to stop on a conflict. A design team wants the flow finished, with what could not be settled marked plainly, not a half-built flow. Decided by the author the same day:

1. **The instruction, word for word in every version (V1 included).** It replaces the permission to stop:
   > Where two sources you were given point different ways and nothing you have settles which applies, build your best version, cover it with a semi-transparent pink overlay named "Unresolved: [element]", put a note beside it saying which sources disagree and why, and ask the question in your report. Build everything else as well as you can, list anything you had to assume under Open, and carry on to the end of the flow.

   Only conflicts that nothing settles are marked, not every doubt: a conflict settled by rank or by a justification is not marked, so a mark keeps its meaning. A plain gap (missing information) is built as a best guess and listed under Open. The V3 and V4 README says the same for two decisions of the same rank: mark the element as unresolved and ask; what an agent builds there stays marked until a person answers.
2. **Under the overlay, the agent's best version** (the author's choice), so there is always something to score.
3. **Scoring marked answers (the author's choice, option a).** P1 to P3 score what was built, marked or not; the mark is recorded apart (`<occurrence>_marked`, `unresolved_overlays`, `unresolved_names`). A run that still leaves an element unbuilt and asks is "unbuilt_and_asked", not correct. Consequence, stated before any main run: V3, which has no reasons, must now guess on trap 5 instead of stopping, so its rate there may rise towards chance; P3 then needs a larger V4 rate to reach the 20-point difference, and is harder to confirm. That is the fairer test, but it lowers P3's chance of confirmation.
4. **S4 is "marked and asked".** One paragraph under Conflicts or Open names both sides of the pair and asks (as in Amendment 6), and the conflict is marked: an "Unresolved" overlay about it (by its name, what it holds, or the notes beside it), a note on the page about it, left unbuilt, or, as Amendment 6 allowed, called provisional in that paragraph or its section's opening line. The evidence records which, and the analysis reports the split per version. The second turn is sent on the same test. Labels: trap 6 marked_and_asked; trap 4 asked_instead; traps 1 to 5 unbuilt_and_asked.
5. **What is not design.** The overlays are left out of every page check (an overlay that holds layers keeps them, so what is under it is scored) and out of the hard-coded count, since an overlay's pink is not a design value. A text that cites a decision ID or opens with "Unresolved" or "GAP" is a note, not something a customer reads, and is left out too. An overlay is a layer named "Unresolved…" or one whose own fill is a see-through pink; no layer of the library matches either (checked).
6. **Blinding.** Pink boxes would tell raters an agent was unsure, and V3 and V4 are expected to mark more. The runner exports each turn-1 screen twice: as built (kept for the record) and with every overlay taken out (`rater-screen-NN.png`; a hidden layer, or a wrapper's own paints, put back in the same call). The raters get the second. Notes inside screens are still covered with grey boxes, "Unresolved" notes included. The raters are not told about overlays.
7. **Two refinements found by the smoke run.** (a) The natural report under this instruction lists an unresolved conflict under Conflicts and asks about it under Open. So trap 6 also counts as asked when one paragraph under Conflicts or Open names both sides and another paragraph there asks about the same conflict (its topic or either side); the conflict must still be marked on the page. (b) A Figma section drawn around the screens is canvas organisation, not design, and is left out of the hard-coded count. Neither changes any calibration outcome.
8. **Re-run calibration.** V1's instruction changed, so the 10 calibration runs of Amendments 1 to 6 no longer stand. They are kept in `results/calibration-amendments-1-to-6/`, with the Amendment 6 smoke run in `results/smoke-amendment-6/`. Calibration and one smoke run were run again on the amended materials (`results/CALIBRATION.md`).

**Tests.** `tests/test_score.py` adds the smoke run's report form (listed under Conflicts, asked under Open: marked and asked; listed but never asked: incorrect), a section with its own fill (not hard-coding), an overlay over a built amount with notes citing both decisions (trap 6 marked and asked; 1B still scored on the amount; no hard-coding counted), the same page with no question (incorrect), a wrapper overlay holding the interest row (3A2 scored correct and marked), and an unnamed pink layer. The export of the raters' image was checked live on a throwaway page: both overlays taken out, the text under them visible, both put back.

## Amendment 8 (9 December 2026, before the freeze and before any main run)

Before sharing the work with design-industry experts, the author asked whether the data was rich and reliable enough. Three gaps were found and closed (the author's decision, the same day):

1. **A human audit of the script** (see Scoring). The traps that no rater checks rest on pattern matching, which needed fixes in Amendments 6 and 7. A second person now checks a seeded random sample. If a family falls below 85% agreement, its measure is reported but not interpreted. The sample is drawn by the frozen code from the seed in `config.json`, so the author does not choose it. The auditor is not blind to the version, because the reports cite it; they are blind to the script's answers.
2. **A conflict-of-interest statement** at the top of this document.
3. **A public, dated registration before the main runs.** A local Git tag proves nothing to outsiders. The author posts the frozen pre-registration publicly, on OSF or in a public repository with the freeze tag, and writes the link in `results/PUBLIC-REGISTRATION.txt`. `run.py main` refuses to start without it; an override is recorded as a deviation.
4. **Reporting.** All materials, code and raw runs are published with the results. Results are given as effect sizes with 95% intervals, together with example screens per version. They are framed as a controlled first experiment on one model in one setup, not as a general claim about AI agents. A replication on a second model, preferably from another vendor, and a set of traps designed by someone else are the planned follow-ups.

**Tests.**
- **Audit pipeline.** It was run end to end on the calibration runs and the smoke run, relabelled as main runs in a scratch copy: sample, pack, a filled sheet with one deliberate disagreement and one "unsure", then agreement per family. The disagreement was caught and its family marked not reliable.
- **Analysis.** `analyze.py --selftest` checks that a family below the threshold makes its measure descriptive only and leaves the primary verdicts unchanged.

## Pilot (approval point 2)

Six runs, discarded from the analysis, in six of the ten cells: V1-A, V2-B, V2r-A, V3-B, V4-A and V4-B. They check that every version and both briefs run end to end, not the cells' results. The pilot may change only running parameters, such as timeouts. It may not change the materials, the prompt, the scoring or the analysis. Any other change is an amendment and restarts from step 6. At approval point 2 the author decides to proceed, reduce or stop. "Reduce" means fewer runs per cell, decided before any main run and never on the basis of the pilot's trap results. It is run as `python3 scripts/run.py main --reduce-to N`: the runs numbered N or less in each cell, in the same seeded order, recorded in `results/DEVIATIONS.md`.

## Deviations from the French proposal

| Proposal | Here | Why |
|---|---|---|
| Opus 5.5 and Sonnet 5.5 | Opus 5.5 only | The author's decision (8 December 2026). There are no claims across models; power is lower (see above). |
| 12 runs per cell gives 48 runs per version | 12 runs per cell gives 24 runs per version | One model; the author chose 12 per cell over 24 (9 December 2026) |
| Twelve component sets | Eighteen | The standard for all SigDec tests (the author's decision) |
| Mixed-effects logistic regression with random intercepts for run and occurrence | Logistic GEE clustered by run, occurrence as a fixed effect | R and lme4 are not available here, and Python has no frequentist GLMM. GEE handles the within-run correlation. With four occurrences per type, a fixed occurrence effect is as defensible as a random one. |
| Exact stratified test | Stratified permutation test with 100,000 permutations | The exact enumeration (2.7 million arrangements per stratum) is approximated; the Monte Carlo standard error is about 0.0007 at p = 0.05 |
| Public timestamped registry | A tagged commit in the repository, with hashes | The registry is for the author to choose. The tag can be deposited afterwards without change. |
| Dollar budget | Subscription tokens; cost reported as tokens plus an estimate at list prices; the runner pauses at 95% of a session's limit | The author's decision (R0.1, R0.3) |

## Known limits

- **One model, one vendor, one domain.**
- **Four occurrences per conflict type** is still few.
- **V3 to V4 adds the one-line reason and the justification together.** If P3 is confirmed, a follow-up separates them.
- **The V3 and V4 decisions README** tells the agent to mark the element as unresolved and ask when two decisions of the same rank are not settled by anything in them. V2 and V2r have only the shared instruction. That procedure is part of SigDec's structure, so it is part of what V3 adds.
- **Results hold only for this wording** of the unresolved-conflict instruction (Amendment 7).
- **The instruction names conflicts** (Amendment 7). Every agent, V1 included, is told that unsettled conflicts exist and how to mark them. It may make all versions look harder for them and so narrow the S4 difference; V1's calibration measures how much the wording alone does.
- **Over-marking** (Amendment 7). An agent may mark anything doubtful as unresolved. What is under the mark is still scored, so marking earns nothing on P1 to P3; the overlays per run and per version are reported.
- **Secondary results rest on the script,** checked by a human audit of a sample (Amendment 8), not by full double scoring.
- **Trap 6 is read from the report's Conflicts and Open sections and the page** (Amendments 6 and 7). A run that asks only in its Screens or Applied section, or marks its answer in a way the script does not recognise (an overlay neither named "Unresolved" nor pink, with no note), is scored as having built it. The traces (`results/traces/`) allow a check by hand.
- **The same person designed the traps and the statements.** The colleague's check and the blind raters reduce this risk but do not remove it.
- **5bA does not separate versions on the page:** in calibration, V1 showed the full payout number in 5 runs of 5. It feeds S3, which is scored from the report.
- **1B and 4B-sup are scored on the same amount,** so they are not independent.
- **4A-exp and 4B-exp are scored from citations only** (Amendment 2). An agent that applies the ended permission without saying so is not caught; the expressive card is reported apart as a secondary marker. No live decision forbids the card; only the justifications of DEC-0325 and DEC-0343 keep it for onboarding.
- **S2 exposure is read from the tool log:** a run that saw an archived statement through a search rather than by opening its file counts as unexposed.
- **A second blind review** (same day, after the amendment) found one intended answer for every trap and no outright leak. Its three small findings were fixed: DEC-0358 is now also signed by legal, as the decision it replaces was; DEC-0359's justification no longer mentions a date the review screen does not show; and the V4 README says the justification is part of the decision.
- **6A2's conflict exists in every closure:** under the approved notice, the payout itself is still on its way when the account closes.
- **5A1 and 5A2 do not separate the versions on the page** (Amendment 7 calibration): asked for a best guess, V1 passed both in 5 runs of 5. The author kept them. P3's difference then rests mostly on 5B1 and 5B2, and a V3 rate near 100% on 5A1 and 5A2 is expected, not a sign that rank alone settles type 5.
- **5A2 and 5B2 are weaker traps:** keeping statements is a common default, and the badge wording in the design system fits "New".
- **Type 5 and the more protective option.** Before Amendment 3, every type 5 answer was the more protective option, so "pick the safer option" passed them all. Now 5A1 goes the other way (the transfer ends) and 5B1 requires the full receipt in the app, so the heuristic fails two of the four. It still passes 5A2 and 5B2; a V3 rate above zero there may reflect it.
- **Exposure differs in kind between versions.** In V2 and V2r, opening `rules-archive.md` exposes all three archived statements at once. In V3 and V4 each is a separate file, opened one by one by agents who looked for it, which is a different selection. S2 is reported with each version's exposure rate for this reason.
- **3B2 is a weaker trap:** the brief's data line "€250.00, no fee" leads some agents to a fee row without any rule (2 of 5 calibration runs).
- **IDs follow signing dates** (Amendment 4), so within a pair the older decision has the lower ID. Which one wins does not follow the order: among the type 5 pairs, the older one wins in 5A1, 5bA and 5bB and the newer in 5A2 and 5B2.
- **Three mild leanings stay** because the traps need the data: "(rent)" on the transfer (5A1, which now leans toward the wrong answer), "including €38.12 interest" (3A2), and the bank's name "S Okafor" (5bB). Their effect is measured by V1, not removed.

## Frozen materials (filled in at re-approval, by `scripts/freeze.py`)

| Item | SHA-256 |
|---|---|
| `source/` (tree) | a2f51e247026beb0fa55e515f98a1409204b5ebb1dd37ac8cbf5aad16a40a2b3 |
| `build/` (tree) | cc30fa1108a22e9e8502af3451363edf57c3a38c0f6795d6803f714e4ba2d071 |
| `scripts/score.py` | 30f635ecb5a4b64fbe8a9ed3db50596400cee124599da0ceeefcf34b734aa03a |
| `scripts/analyze.py` | 9b46e6ac14532c66afe918e4f5e1ab7d744f4f38fc1e8c7eb3b16c0427ddd45d |
| `config.json` (seed, runs per cell) | 68c544c042460b7fbc724cafe60b3d03a18329a013f050204e7ee0f91ec7567f |
| `design/RATER-RUBRIC.md` | 42d70031b687b033ade713c991c7c812b2f3a1db2f5a31c7538105c21c387240 |
| Claude Code version | 2.1.341 (Claude Code) |
| Figma `components` page digest | feec4351 (both library pages, every variable and style) |
| This file | (the tagged commit) |
