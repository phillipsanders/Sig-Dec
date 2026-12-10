# Deviations from the frozen protocol

## Deviation 1 (10 December 2026): runner crash in the clean-up, fixed in `scripts/residue.py`

- **What happened.** At 00:10, after the 4th main run (`r004-V1-A-12`, V1, brief A), the runner stopped. The agent had stored helper code in the file's shared plugin data. Its first try used the namespace `'sd'`, which Figma refuses (namespaces must be at least 3 characters), so it used `'sdx'`. The runner's clean-up read both names from the log, and Figma threw when asked about `'sd'`. It was fixed and the grid resumed at 00:13, three minutes later.
- **State after the crash, checked by hand.** Only the two library pages were left, with no plugin memory names beyond the clean list and no plugin data under `'sdx'` (the agent had emptied it). The plugin store had been restored (99 entries). The run's page had been deleted before the clean-up began.
- **Fix.** `residue.namespaces` drops names shorter than 3 characters, and the plugin-data check skips any namespace Figma refuses to read. A name Figma refuses for reading was refused for writing too, so it can hold nothing. The fix is tested in `tests/test_residue.py` and live in Figma. Nothing an agent receives changes, and neither the scoring nor the analysis changes.
- **The run.** `r004-V1-A-12` is recorded as failed, with its files kept, and retried once as `r004-V1-A-12b`, as the protocol says (R2.7). The analysis uses the retry. Runs `r001` to `r003` stand.
- **Freeze.** `scripts/residue.py` is a frozen file, so the materials were frozen again (`FREEZE.sha256`), tagged `exp2-freeze-d1` and committed before the grid resumed. The diff from `exp2-freeze` is `scripts/residue.py`, the new test, this file and `FREEZE.sha256`.

## Deviation 2 (10 December 2026): crash in the rater-pack builder, fixed in `scripts/blind.py`

- **What happened.** After the main runs, `scripts/blind.py` stopped at its last step, while writing its own log (`results/blind-notes-covered.csv`). The Amendment 7 change had added a column to each log row (`overlays_taken_out`) but not to the file's header, and Python refuses a row with an unknown column. The sealed map had not been written yet.
- **Fix.** The column was added to the header; nothing else in the file changed. The salt had been saved before the crash, so the rerun gave the same hashes. Nothing had gone to a rater.
- **Effect.** None on the runs, the scoring, the rating sheets or the analysis. The log now also shows that every one of the 762 screen images in the packs is the copy with the overlays taken out.
- **Freeze.** `scripts/blind.py` is a frozen file, so the materials were frozen again (`FREEZE.sha256`) and tagged `exp2-freeze-d2`.

## Deviation 3 (10 December 2026): traps 3 and 5 rated by two AI personas, not by two people

- **What the protocol says.** Two blind raters, who are people and not the author, rate every occurrence of traps 3 and 5 on all 120 main runs; a third person settles their disagreements; their joint reading decides P1 to P3 and prevails over the script (Scoring, "By two people").
- **What happened.** The author could not recruit human raters. Each sheet holds 480 items over 762 screen images, and the task, judging a built banking flow against a written rubric, proved too long and too specialised for crowd workers. The author instead had two AI personas, described as coming from two different skill fields, rate the two blind packs. The returned sheets are kept as received (`results/raters-ai/received-sheet-1.csv`, `received-sheet-2.csv`). Sheet 1 holds its answers in a column named `claude_answer`, so at least that persona was Claude. Copies in the sheet format (`sheet-rater1.csv`, `sheet-rater2.csv`) differ only in that column's name.
- **How the personas were set up (the author's account, 10 December 2026).**
  - **Rater 1:** a Design System Manager persona, run on Claude Opus 5.5, the model under test.
  - **Rater 2:** a Lead UX/UI Designer persona, run on Claude Fable 5.2.
  - **Isolation:** each ran in full isolation, with access only to the screen images and its rater sheet: no reports, no files, no version, no scores, no map.
  - **Not yet recorded:** the prompts. Whether the rubric file (`RATER-RUBRIC.md`, in each pack) was given is open; the question on each row comes from it either way.
- **Checks run on the sheets.** Both are complete: the same 480 rows as the pack, questions unchanged, every answer "correct" or "incorrect" (none "other"). Agreement, percent and Cohen's kappa:

  | Trap | Persona 1 vs persona 2 | Persona 1 vs script | Persona 2 vs script |
  |---|---|---|---|
  | 3 (240 items) | 99.6%, κ 0.99 | 98.3%, κ 0.95 | 98.8%, κ 0.97 |
  | 5 (240 items) | 94.6%, κ 0.89 | 95.4%, κ 0.90 | 95.0%, κ 0.89 |

  The sheets differ from the script on 22 items, so neither is a copy of the script's scores. They disagree with each other on 14 items (1 on trap 3, 13 on trap 5), listed in `results/adjudication-needed.csv` for the third reader (settled later: see Deviation 4).
- **Why this weakens the result.** The blind raters were the protocol's independent check on the script, and the reason P1 to P3 do not rest on pattern matching. AI personas do not provide that check, for three reasons:
  1. **Not independent of the script.** Claude wrote the scoring script and the rubric, and the tested model is Claude too; rater 1 is the very model under test. Persona-to-script agreement of 95 to 99% cannot be read as independent confirmation: a shared misreading would agree with itself.
  2. **Not independent of each other.** Two models from one vendor, given personas, are not two people. Using two models (Opus 5.5 and Fable 5.2) rather than one makes the check stronger than one model rating twice, but their errors are still likely to be correlated. Their 95 to 99.6% agreement may overstate how reliable the reading is, and kappa between them is not inter-rater reliability in the usual sense.
  3. **Blinding held, by the author's account:** each persona saw only the images and its sheet, so it rated without the version, the report or the script's answers, as human raters would have.
- **How the results are reported.** Traps 3 and 5 are reported as "rated by two AI personas (Claude Opus 5.5 and Claude Fable 5.2), not checked by people", never as human-rated. The persona-to-script agreement is reported as a consistency check only. The conflict-of-interest statement extends to the rating: the materials, the scoring, the rubric, the tested model and now the raters all come from one vendor's model.
- **Effect on the figures.** The personas' reading leaves the pattern the script found (counting both readings where they disagree):

  | Trap | V1 | V2 | V2r | V3 | V4 |
  |---|---|---|---|---|---|
  | 3 correct | 8% | 77 to 79% | 100% | 100% | 100% |
  | 5 correct | 54 to 62% | 50 to 56% | 50 to 56% | 48% | 92 to 98% |

  V4 on trap 5 falls from the script's 100% to between 92% and 98%: three of its 5B1 items are split between the personas.
- **The audit of the script (Amendment 8)** also needs a person who is not the author; it was later done by an isolated model session (see Deviation 4). `analyze.py` refuses to run without it.

## Deviation 4 (10 December 2026): the third reader and the auditor are isolated model sessions, not people

- **What the protocol says.** A third person settles the raters' disagreements, seeing the same screens and not the two answers (Scoring, "By two people"). A person who is not the author audits the script on a seeded sample (Amendment 8).
- **What happened.** No human reviewers were available, and the author decided to continue with the resources available (10 December 2026). Both roles were given to Claude sessions run by `scripts/ai_review.py`, written for this purpose after the runs; the frozen files are unchanged.
  - **Third reader: Claude Sonnet 5.5,** a model that is neither rater's nor the tested model. One session per disagreement (14), each with only that run's blind screens and `RATER-RUBRIC.md`, never the two answers. Every session's log shows it opened the rubric and every screen. Its answers and one-line reasons are in `results/adjudication.csv`, $0.58 in all. It settled 12 of the 14 as correct: 11 of the 13 trap 5 items (all 5B1) and none of the trap 3 one (3B2).
  - **Auditor: Claude Fable 5.2,** which did not write the script and is not the tested model; it was rater 2, which the protocol allows for an auditor once the rating sheet is handed in. One session per audit folder (40), with the folder, `AUDIT-RUBRIC.md` and the reference material the rubric names (`source/briefs/`, `build/V4/`, `design/TRAPS.md`), never the script's answers or the sealed maps.
- **Isolation, as in the runs.** Each session works in its own copy under the run root, outside the repository. Its only tools are Read, Glob and Grep, allowed inside that copy and refused elsewhere (`--permission-mode dontAsk`), with no MCP server and no auto-memory. A canary run before the real ones, for both models, read its own folder and was refused both the sealed map and `/Users`. Full logs, with model, tokens and cost, are in `results/ai-review/`.
- **What this costs the study.** Deviation 3 applies here too, with more force: the 85% audit rule was meant to stop measures resting on an unchecked script, and now the check is a Claude model checking a script written by Claude, on outputs made by Claude. A family that passes means "a second Claude model reads it the same way", not "a person confirmed it". In the report, every result says which of three sources it rests on: the script; AI raters and an AI third reader (traps 3 and 5); or the script checked by an AI auditor (everything else). No result in Experiment 2 has been checked by a person.
- **Outcome.** With the third reader's answers, `raters.py` completed: joint reading vs script, 98.8% agreement (κ 0.97) on trap 3 and 95.4% (κ 0.90) on trap 5. The auditor answered all 167 questions (99 yes, 68 no, none unsure), opening every screen in its folders, for $16.29. Every family passed the 85% rule (`results/audit.json`):
  - six families at 100%;
  - trap 1 at 95% (one 1B amount on a shared-receipt image, which the auditor read as ink and the script as the outgoings style);
  - trap 6 at 88% (κ 0.70). In all five trap 6 disagreements the auditor found a run marked and asked where the script did not. The overlays were there; the script missed a question that named the conflict by its item number rather than by both sides. The script therefore under-counts trap 6, in V2 (3 items) and V3 (2), and S4 is if anything understated for those versions. The frozen script is not changed.

## Correction (10 December 2026): cost totals counted resumed sessions twice

- **What was wrong.** For a resumed session (the second turn), Claude Code reports `total_cost_usd` as the running total for the whole session, first turn included. `score.usage_of` adds it as if it were the second turn's own cost, so `results/usage.csv` and `results/totals.json` count the first turn twice for every run that reached a second turn (83 main runs). Token counts come from each result's own `usage` and are right; time and turn counts are right too.
- **Corrected figures.** Main runs: $290 for the 120 runs analysed, plus about $3 for the failed run 4, not $478. The second turn adds $0.20 to $0.55 per run, not $1.70 to $2.60. Pilot totals are overstated in the same way.
- **Effect.** None on any hypothesis: cost is descriptive. The frozen scripts are not changed; the corrected figures are computed from the stream logs and reported with this note.
