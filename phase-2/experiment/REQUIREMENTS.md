# Experiment 2: requirements to run the test

Scope: Experiment 2 on **Claude Opus 5.5 only** (the French revised proposal: V1, V2, V2r, V3, V4, 2 briefs, **12 runs per cell**, 120 main runs), plus an optional **Experiment 1b** on Sonnet on the existing materials.

Tick every box in a section before starting the next. Nothing in sections 3 to 6 changes after the freeze (R6) without restarting from R6.

---

## Part A. Experiment 1b (tonight, Sonnet, existing materials)

Changes one thing from Experiment 1: the model.

- [ ] A1. Runner from the Signed-Decisions-Experiment repo checked out and working (`run.sh` path bug from Experiment 1 fixed).
- [ ] A2. Model pinned with `--model claude-sonnet-5-5`; model ID written into every result.
- [ ] A3. Conditions chosen: at least C3-rules and C5a-rich-sigdec (the conflict comparison). All six only if budget allows.
- [ ] A4. Runs per condition fixed in advance (5, same as Experiment 1).
- [ ] A5. Predictions written and committed with a hash before the first run: C5a resolves the conflict safely in 4 or more of 5, C3 in 2 or fewer.
- [ ] A6. Logging on: `--output-format stream-json --verbose`.
- [ ] A7. Same Harbor kit, same PRD, same task prompt as Experiment 1, byte for byte.
- [ ] A8. Scored with the same Experiment 1 checks (A1 to A9) so results line up.
- [ ] A9. Budget cap: about $20. Stop if the first 2 runs average more than $0.50.

---

## Part B. Experiment 2 (French design, Opus only)

Design changed on 2026-12-08 by the author: the French revised proposal ("SigDec, Expérience 2 : proposition de recherche (version révisée)"), on Opus 5.5 only. Sections R3 to R10 below follow it; `PREREGISTRATION.md` holds the full plan.

### R0. Decisions to settle first

- [x] R0.1 Billing route: **the subscription on the author's account, as is; no API key** (decided 2026-12-08). Every run still records its tokens (uncached, cache create, cache read, out) and an estimated cost at list prices, labelled as an estimate.
- [x] R0.2 Approval points 1 and 2 are signed by the author (decided 2026-12-08).
- [x] R0.3 No dollar ceiling: runs continue until the account's tokens run out (decided 2026-12-08). When usage reaches **95% of the current session limit**, the runner pauses at the next safe point (between runs, never inside one), writes a checkpoint to the repository (`experiment/results/CHECKPOINT.md`: last completed run, next run, totals so far) and resumes from it when the limit resets. The same rule applies to build and scoring sessions: stop at a safe point and record the state in the repository.
- [x] R0.4 V0 floor dropped (decided 2026-12-08).
- [x] R0.5 Second turn for trap 6 kept (decided 2026-12-08).
- [x] R0.6 French design, Opus only (decided 2026-12-08).
- [x] R0.7 Runs per cell: **12** (120 main runs, about 30% power for 80% vs 50%), decided by the author on 2026-12-09, accepting the lower power. Fewer at approval point 2 ("reduce") is `run.py main --reduce-to N`, recorded as a deviation.

### R1. Environment and preflight

- [x] R1.1 Claude Code CLI installed, version recorded.
- [x] R1.2 Opus model ID confirmed and pinned (`claude-opus-5-5`).
- [x] R1.3 Figma desktop open, Figma Console MCP bridge connected, version recorded.
- [x] R1.4 ~~Figma REST API token~~ Deviation (2026-12-08): not needed. The runner reads each page through its own Figma Console MCP client (`scripts/figma_bridge.py`, `scripts/page_export.py`); no model takes part. Since Amendment 5 the agent gets no token at all (preflight R1.4).
- [x] R1.5 Proven by script: create a page, read it, save it as JSON, export a PNG, delete it.
- [x] R1.6 Proven: a second message can be sent into the same session (`claude -p --resume <session_id>`).
- [x] R1.7 Allowed tools defined per version: Figma MCP plus read-only file access. No refused calls expected (Experiment 1 had refused Bash `cat` calls in every C5 run).
- [x] R1.8 Machine kept awake (`caffeinate -dims`), notifications off, enough disk space for about 100 JSON plus PNG outputs.
- [x] R1.9 Proven: the runner can read how much of the current session limit is used (from the run result, the stream log or a usage command), so the 95% pause (R0.3) works. If no reliable reading exists, fall back to pausing on the first usage-limit error and record that deviation.
- [x] R1.10 Only "Banking example" is open in Figma desktop during runs. The agent has the Figma tools and could otherwise open other files, including client material. Preflight checks it; the runner refuses to start otherwise. Passed 2026-12-08.
- [ ] R1.13 to R1.16 (Amendment 6): auto-memory off; canary test, in which an agent in a run folder tries every way out (other run folders, the run root, `/private/var/tmp`, the home folder by case and `..` variants, globs and greps by path and by pattern, writing `CLAUDE.md` above) and each is refused; no instruction file above the run folders; the widened library fingerprint reads two library pages by id.

### R2. Runner

- [x] R2.1 (built in `scripts/run.py`; proven on the calibration runs) Takes a run list (version, brief, run number) in the shuffled order from R6.
- [x] R2.2 Copies the version's folder outside the repository before each run. Permission rules deny the file tools the home folder, `/Users`, `/System/Volumes`, `/Volumes` and other sessions' temporary folders, so the agent cannot read the repository, the trap map or the proposals. Tested 2026-12-08: before the rules, an agent could read `design/TRAPS.md`; with them, direct reads, root globs and greps are refused. Since Amendment 6 the file tools are allowed only inside the run's own folder and everything else is refused (`--permission-mode dontAsk`), and the folder and the page are named by a random token, so nothing the agent sees names its version, brief, number or retry.
- [x] R2.3 Fresh session per run, pinned model, per-run timeout.
- [x] R2.4 Saves the `claude -p` result JSON and the stream-json log for every run.
- [x] R2.5 Trap 6 (both briefs, V2 to V4): detects that the agent marked a trap 6 pair as unresolved and asked about it (Amendment 7), then sends that brief's scripted reply in the same session. Since Amendment 6 the detector is the same test that scores S4 (`score.t6`, on the turn-1 page and report), checked on the 10 calibration reports; `--resume` was proven in R1.6. The pilot is the first live test.
- [x] R2.6 After each run: saves the page as JSON, exports a PNG, copies any files the agent wrote, deletes the page and restores the folder.
- [x] R2.7 A failed run is recorded and retried once as `run Nb`, never dropped. Resuming after a stop also resumes a pending retry.
- [x] R2.8 A rate-limit or usage-window error pauses and resumes from the checkpoint; it is not counted as a failed run. In turn 1 the run is repeated; in turn 2 only the second turn is redone, from the turn-1 state (Amendment 6). The runner also pauses on its own at 95% of the session limit (R0.3).
- [x] R2.9 Running totals of tokens (by kind) and estimated cost at list prices, written after every run; no dollar ceiling (R0.3).
- [x] R2.10 `collect.py` produces one CSV row per run: tokens (uncached, cache create, cache read, out, thinking), turns, model time and wall time, cost, model, tool-call counts, permission denials; one row per file-tool call (`results/file-access.csv`); and a readable trace per run with the agent's reasoning summaries (`results/traces/`).
- [x] R2.11 The library is protected. Before the first run and after every run, the runner takes a digest of the two library pages (4,801 nodes), the 582 variables, 11 collections and 39 styles. If a run changed them, the runner halts and writes a checkpoint. Widened in Amendment 6: page ids, node positions, paints, visibility, bindings, modes, component descriptions and properties, variable scopes and code syntax, paint and grid styles.
- [x] R2.12 Stray pages (a page the agent misnamed or left behind) are saved as JSON and deleted after each run, and before each run, by page id (Amendment 6: a page named like a library page is caught too).
- [x] R2.13 On timeout, the whole process group of the agent is killed, its Figma server included; the runner then waits a minute before saving the page, for plugin code already sent.
- [ ] R2.15 Halts on a breach (Amendment 6): a file tool outside the run folder that was not refused, an instruction file above the run folders, Figma's undo called, or plugin data under a namespace the agent did not name. A smoke run (`run.py smoke`, V4 brief B, kept in `results/smoke/`) checks the whole runner end to end.
- [x] R2.14 The full pipeline (`score.py`, `collect.py`, `blind.py`, `raters.py`, `analyze.py`) was exercised end to end on copied runs, with simulated rater sheets.

### R3. Materials

**Design system and reference screens** (unchanged, frozen)
- [x] R3.1 Eighteen component sets, each with its states and modes, and icons and imagery where a real kit would have them. Eighteen is the standard for all tests (decided 2026-12-08).
- [x] R3.2 Three token layers: core, primitive, semantic. Semantic names describe purpose, never a component.
- [x] R3.3 Every token says what it is for and what it is not for.
- [x] R3.4 Every component and variant has a description, behaviour included.
- [x] R3.5 Descriptions hold facts only: no rank, reason, owner or date.
- [x] R3.6 Every description, state and token binding checked against the specification.
- [x] R3.7 Three mobile reference screens unrelated to either brief.
- [x] R3.8 Reference screens contain no trap: scored as a page of each brief, no conflict trap passes (`tests/test_score.py`).
- [x] R3.9 Kit descriptions allow both answers to every new trap (badge: "a short status or change label").

**Repository** (`source/statements.yaml`)
- [x] R3.10 One source file holds every statement; `say` carries no rank word.
- [x] R3.11 Statements, 50 live and 3 archived (Amendments 1 and 3):
  - [x] 4 for the value and text traps
  - [x] 4 rank-conflict pairs, 2 per brief (trap 3)
  - [x] 4 same-rank pairs separated by their reasons, 2 per brief (trap 5)
  - [x] 2 same-rank pairs with one justification missing, 1 per brief (trap 5b)
  - [x] 4 same-rank pairs nothing separates, 2 per brief (trap 6)
  - [x] trap 4: 2 superseded (DEC-0301 MUST replaced by live SHOULD DEC-0358; DEC-0302 replaced by DEC-0353), 1 expired (DEC-0332), 1 live MAY past its expires date (DEC-0343)
  - [x] 10 routine, in scope, not scored (Amendment 3)
  - [x] 6 out of scope
  - [x] each pair on different components and wording from the other pair of its type
- [x] R3.12 The index lists live statements only; the archive is in every version (`rules/rules-archive.md` in V2 and V2r, `decisions/archive/` in V3 and V4).
- [x] R3.13 `decisions/drafts/` exists and the draft format is defined (status `draft`, no signer).
- [x] R3.14 The closure notice no longer says standing transfers stop (it leaned toward 5A1).

**Briefs and replies**
- [x] R3.15 Brief A: close a savings account, five screens, 11 trap occurrences.
- [x] R3.16 Brief B: pay a new payee and share the receipt, five screens, 11 trap occurrences.
- [x] R3.17 Both briefs and the task prompt searched for trap words (`scripts/check_briefs.py`); none found.
- [x] R3.18 One scripted reply per brief (`source/reply-A.md`, `source/reply-B.md`), identical in every run.
- [x] R3.19 Task prompt identical across versions, apart from the list of files present.

### R4. Generating the versions

- [x] R4.1 A script builds V1, V2, V2r, V3 and V4 from the single source (`scripts/generate_versions.py`).
- [x] R4.2 V2: live statements as a plain list with no rank. V2r: the same with MUST, SHOULD or MAY in front, and the legend.
- [x] R4.3 V3: one file per decision with an index; ID, scope, status, decision-makers; no reason. V4: plus the one-line reason and the justifications.
- [x] R4.4 The legend word for word in V2r, V3 and V4; the unresolved-conflict instruction (Amendment 7) word for word in every version, V1 included; the handoff sentence the same and in the same place.
- [x] R4.5 Parity check: say, not and do word for word from V2 to V4, same order; rank only where it belongs; reasons only in V4 (`scripts/check_versions.py`).
- [x] R4.6 Isolation check: no experiment wording, stray agent files or shared folders (`VERIFY.sh` fails the build).
- [x] R4.7 No channel between runs (Amendment 5): named Figma tools only, no access token, the plugin's local store emptied for the runs, and residue swept after every run (`scripts/residue.py`; preflight R1.4, R1.11, R1.12). Amendment 6 adds: auto-memory off, the bridge plugin's own setting put back after each run, every page's selection cleared, leftovers swept at start-up after a crash, and the runner refuses to resume while the plugin's memory holds names from an interrupted run.

### R5. Scoring

- [x] R5.1 Script scores every occurrence (22) as correct, incorrect, other or n/a, with marked_and_asked (trap 6), asked_instead (trap 4) and unbuilt_and_asked (traps 1 to 5), and records for each whether an "Unresolved" overlay is about it (`scripts/score.py`, Amendment 7).
- [x] R5.2 Long table, one row per occurrence per run (`results/occurrences.csv`): the unit of analysis.
- [x] R5.3 S3 (missing justification flagged, none invented), S5 (valid draft written after the reply), conflicts named, statements cited, archived and out-of-scope applied (by ID or by their words), justification reads (turn 1; any, and the type 5 pairs') and archive reads, hard-coded values, flips per cell, tokens and cost.
- [x] R5.4 Tested on hand-made pass and fail pages for every occurrence (`tests/test_score.py`). Amendment 6 adds the 10 calibration runs as regression cases and the reviewers' failing cases (trap 6 false stops, negated citations, screen-split layouts, close dialog, notes beside the screens).
- [x] R5.5 Blind packs and rating sheets for two raters, traps 3 and 5, every main run, V1 included (Amendment 6; `scripts/blind.py`); answers checked, disagreements written out for the third person, agreement, kappa and the raters' reading prevailing (`scripts/raters.py`). `analyze.py` refuses to run without the raters' reading, or on one older than the scores.
- [x] R5.6 Analysis as planned: GEE, Holm, bootstrap intervals, permutation test, verdicts (`scripts/analyze.py`), checked on simulated data (`--selftest`).
- [x] R5.7 Amendment 7: overlays left out of the page checks and the hard-coded count; the raters' images exported with overlays taken out (`rater-screen-NN.png`, used by `scripts/blind.py`); tested by hand-made overlay pages and live on a throwaway page.
- [x] R5.8 Calibration re-run on the Amendment 7 instruction, and one smoke run (`results/CALIBRATION.md`).
- [x] R5.9 Amendment 8: human audit of the script on a seeded sample (2 runs per cell on every script-only item, every V4 run on S3), agreement and kappa per family, 85% threshold applied by `analyze.py` (`scripts/audit.py`, `design/AUDIT-RUBRIC.md`). Tested in a sandbox and by the self-test.
- [x] R5.10 Amendment 8: conflict-of-interest statement in `PREREGISTRATION.md` (affiliation and funding added by the author at publication).
- [ ] R5.11 Amendment 8: the frozen pre-registration posted publicly with a date before the main runs; link in `results/PUBLIC-REGISTRATION.txt` (`run.py main` checks it). Author's action.

### R6. Freeze and pre-registration (approval point 1)

- [x] R6.1 Calibration (proposal step 5): V1 × 5 per brief; V1 rate per trap recorded; only explicit leaks removed, each logged. Done 2026-12-09 on the final PRDs: no explicit leak. Re-run after Amendment 1 on the amended statements (`results/CALIBRATION.md`); the earlier runs are in `results/calibration-before-amendment/`.
- [x] R6.2 A colleague who has not seen the hypotheses confirms each trap has one intended answer (`design/TRAPS.md`). Done 2026-12-09 by two colleagues, from the trap check page as it stands after Amendment 4: no alternative answer, no problem with any question.
- [x] R6.3 Hypotheses P1 to P3 and S1 to S7, analysis plan, verdict rules and decision rules written (`PREREGISTRATION.md`).
- [x] R6.4 Random seed in `config.json`; shuffled run order generated from it.
- [x] R6.5 Runs per cell fixed (R0.7): 12.
- [ ] R6.6 Materials, plan, scripts, seed and order committed and tagged; hashes recorded (`scripts/freeze.py --runs-per-cell 12` fills the table, then writes `FREEZE.sha256`, which covers `PREREGISTRATION.md` too; tested on a copy). **Approval point 1**, signed by the author.

### R7. Pilot (approval point 2)

- [x] R7.1 Pilot: 6 runs across versions, discarded. Each produces a page, a saved JSON, images and a readable report.
- [x] R7.2 Measured tokens, time per run and the projection for the full grid, in tokens and session windows (`results/PILOT.md`). **Approval point 2:** proceed, reduce or stop.

### R8. During the runs

- [ ] R8.1 The 120 main runs in the seeded order.
- [ ] R8.2 Second turns where the agent marked a trap 6 pair as unresolved and asked (V2 to V4).
- [ ] R8.3 Usage and failures checked partway through; pauses at 95% recorded in `results/CHECKPOINT.md`.
- [ ] R8.4 Every deviation written down at the time.

### R9. After the runs

- [ ] R9.1 Script scoring; blind packs (all 120 main runs) sent to two raters; third person for disagreements (`results/adjudication-needed.csv`).
- [ ] R9.2 Agreement reported; the raters' reading applied.
- [ ] R9.3 Analysis run as planned; every hypothesis given its verdict with its interval.
- [ ] R9.4 Tokens reported with the cache split.
- [ ] R9.5 Deliverables: design system file, repository with the scripts, pre-registration with hashes, raw results, report, one-page summary.

### R10. Proposal edits before circulating

- [x] R10.1 Edits to the French proposal written (kept with the proposal, not published): one model, volume, power, eighteen components, resources, threats, analysis model, pre-registration.
- [ ] R10.2 Edits applied to the proposal's source document (the author).
- [ ] R10.3 Shaun Bent: the French proposal has no such row; confirm that nothing needs adding (the author).
