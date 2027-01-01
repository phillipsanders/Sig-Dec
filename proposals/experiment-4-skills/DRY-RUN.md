# SigDec skills: evaluation, smoke test and dry run

Goal: check that the planned skills work together, find what's missing or fragile, and simplify them so each skill is easy to call, effective, and small.

Date: 2027-01-01. Scope: SigDec alone, independent of any consulting work.

---

## 1. What was tested for real

### 1.1 The existing tool on Harbor

`validate`, `scope` and `review` all ran cleanly: 7 records valid. The scope lookup for "delete a payee" returned DEC-0004 MUST, DEC-0012 SHOULD and DEC-0044 MAY. The review queue listed 4 items.

### 1.2 Sorting statements into kinds

Twelve statements, three runs each, headless Claude, no tools. Inputs and results are in this folder.

| Version | Exact matches | Notes |
|---|---|---|
| With helpful context ("third time this week", "head of design speaking") | 12/12 in all 3 runs | The context gave the answers away |
| Bare statements, as a session would really produce them | 7, 7, 6 / 12 | Errors were **the same in every run**: systematic, not random |

What the bare run got right every time: choice, preference, first correction, a decision in a meeting, a provisional "for the beta".

What it got wrong every time, and why:

| Statement | Expected | Got | Cause |
|---|---|---|---|
| "Footers should stretch to fill the frame." (a repeat) | correction-repeat | habit | **Repetition can't be seen in one statement** |
| "Make it blue." (the third time) | habit | choice | Same cause |
| "Always left-align body text." | judgement | habit | "Always" was read as a habit |
| "Drop the shadow, we don't do shadows." | judgement | correction | Arguably right: "we don't do X" points to an **unwritten convention**, the most valuable thing to catch |
| "Red for primary is a no." | judgement | preference | A terse veto with no reason: **the reason is unknown**, so any label is a guess |

**Conclusions:**

1. A model can reliably label **what is visible in a single statement.**
2. It cannot label **what depends on history** (repeats, habits) or **on who is speaking** (authority). Those must come from the log and the owners file, computed by a script, not guessed from the text.
3. When the reason is missing, the right output is "reason unknown", which becomes one question, not a guess.

### 1.3 Turning requests into scope keys

Five Harbor requests, three runs, keys limited to `scopes.txt`.

- **The mapping was consistent and mostly right.**
- `state:destructive` was added only 1 run in 3 for "close the account" and for "make the close button red". Those rules were still found, because Harbor files them under several keys (`action:transfer`, `content:colour`) and the lookup matches on any overlap. **Filing each rule under several keys is what makes lookup robust.**
- **Gap found:** "Add an archive action to each payee row" maps to `action:archive`. The lookup then returns DEC-0012 and DEC-0044 but **not the logged call on archiving payees**, the exact judgement that applies, because calls carry no scope keys and the tool doesn't index them. DEC-0004 reaches the AI only because it's an always-on MUST. So using judgements as temporary hints doesn't work today.

---

## 2. Dry run: one week at Harbor, skill by skill

Notation: **OK** works as designed · **GAP** something missing · **FRAGILE** works, but breaks easily.

| # | Event | Skill | Result |
|---|---|---|---|
| 1 | Designer: "Design the delete-payee screen" | apply | **OK.** Keys mapped, the 3 rules found, the MUST wins, the clash flagged |
| 2 | The same AI generates the Figma frame | apply (before and after generation) | **OK in principle.** **FRAGILE:** the after-check depends on reading the frame through Figma access; if that's missing, it must say "not checked" |
| 3 | Designer: "Add archive to rows" | apply | **GAP:** the archive call isn't returned (§1.3) |
| 4 | Designer: "No, show the amount in the confirmation" | capture | **OK:** labelled a correction. **GAP:** is it a repeat? That needs a look-up in the log, not the model's guess |
| 5 | Six days later: "Footers should stretch to fill the frame" | capture | **FRAGILE:** the model says "habit". A script must match it against the log (same target, same scope, similar wording) to find the earlier thread. Matching different wordings of the same point is the weakest link |
| 6 | "Tighter. I prefer it tighter." | capture | **OK:** preference. **GAP:** whose? Needs the current person's identity (git user or handle) |
| 7 | PM pastes a PRD: "check it" | check | **OK** (the brief check exists in core) |
| 8 | Teams meeting: "OK let's go with the left nav" | capture (meeting input) | **FRAGILE:** the model calls it a decision without knowing who spoke. **GAP:** no owners file saying who may decide what, at which level |
| 9 | Slack: "@sigdec log this: red for primary is a no" | capture (chat input) | **OK** mechanically. Reason unknown, so it should ask once: "Why: brand, accessibility or legal?" |
| 10 | Nightly: a developer changed a token directly | drift | **OK** by design; still unbuilt. **FRAGILE:** who made the change, and Figma plan limits |
| 11 | Nightly: tidy | tidy | **OK.** Expiry, overdue, lapsed, index rebuild and log roll-up are all deterministic, so a **tool command is enough, not a skill** |
| 12 | Friday: the digest | review | **OK** by design. **GAP:** how answers come back. Slack buttons need a Slack app (a big build). A GitHub issue with checkboxes and a workflow that reads them is much simpler to start with |
| 13 | Accepting writes DEC-0046 | review, apply-answer | **FRAGILE:** several skills writing files at once cause git conflicts. **GAP:** nothing stops someone hand-editing `status: accepted` and bypassing the review |
| 14 | A new team starts with an empty folder | — | **GAP:** no way to start from existing material (agent files, ADRs, design docs). The core can audit agent files but doesn't turn what it finds into proposals |
| 15 | A review date is reached for a MUST based on law | review, tidy | **OK** (the lifecycle in the plan, §4.8) |

---

## 3. What was missing

1. **An owners file** (`decisions/owners.yaml`): roles, levels, areas, and who may decide what. Capture needs it for authority; review needs it for routing.
2. **Scope keys on calls, proposals and preferences,** with the tool indexing them, so lookups return judgements as hints.
3. **A repeat matcher**: a tool command that groups log items by scope and target, with the model only confirming candidate pairs. This produces habits and repeat corrections.
4. **Identity**: which person is working, for preferences and attribution.
5. **"Reason unknown"** as an explicit output, which becomes one question.
6. **One writer for decision files.** Only the apply-answer step writes `DEC-*.md`. Every other skill writes new, uniquely named files in `log/` or `proposals/`, so nothing conflicts.
7. **A guard against tampering**: CI rejects a change to `status: accepted` unless it carries a digest reference.
8. **A cold-start import**: turn existing agent files, ADRs and docs into proposals.
9. **A simple answer channel**: start the digest as a GitHub issue or pull request checklist; Slack buttons later.
10. **Consent and privacy for meeting and chat input**: invited channels only, summaries only, personal content ignored.

---

## 4. What was fragile, and how to make it sturdier

| Fragile point | Reinforcement |
|---|---|
| History-based kinds (repeat, habit) | A script computes them from the log; the model never guesses |
| Authority from text | Taken from `owners.yaml` plus the speaker's identity; the text only says "sounds decided" |
| Request → scope keys | File rules under several keys; always echo the keys used; propose a new key when nothing fits; test recall in evals |
| Matching different wordings | Group by scope and target first; the model confirms pairs; a person resolves doubtful pairs in the digest |
| Checking designs | Measurable checks run as code; judged checks are labelled as judged; missing access → "not checked" |
| Terse statements | "Reason unknown" → one question, never a guess |
| Drift attribution and Figma plans | Fall back to the file owner; export fallbacks (plugin, Tokens Studio, MCP) |
| Concurrent writes | A single writer for DEC files; unique file names elsewhere |

---

## 5. The simplified skill set

**Before:** ten skills. **After:** five skills plus tool commands. The rule: **a skill only where judgement is needed; everything deterministic is a tool command.**

| Skill | One job | Called by | Writes |
|---|---|---|---|
| **sig-dec** (apply) | Before creating or changing anything: map the request to keys, fetch decisions, then calls, then preferences, apply them strictest first. After generating: self-check and label what was followed | Automatically, on work touching components, flows or briefs | Nothing (reports only) |
| **sig-dec-check** | Check a PRD, brief, spec, design or pull request against decisions (hard flags) and calls (soft questions) | "Check this…", pull requests, handoffs | A report |
| **sig-dec-capture** | Label **visible** statements from sessions, meetings and chat: choice, preference, judgement, correction, "sounds decided"; with provisional, reason type (including unknown) and "appeals to an unwritten convention" flags | End of session, before compaction, "log this", "what did I decide today", meeting and chat input | New files in `log/` only |
| **sig-dec-drift** | Phrase the one question about a contradicting change; interpret the answer | After the nightly or publish-triggered diff script | New files in `drift/` |
| **sig-dec-review** | Build the digest: confirm repeat candidates, draft proposals, show due decisions with evidence, route each to its owner; interpret answers | Weekly; on answers | New files in `proposals/`; hands accepted items to `apply-answer` |

**Merged or demoted:**
- The "designer's brief" is now part of **sig-dec** (before and after generation).
- The "minute-taker" is now part of **capture**; Teams, Slack and transcripts are input adapters (scripts).
- The "gardener" (tidy), "handover" (seed) and "referee" (evals) are **tool commands or a test harness,** not runtime skills.

**Tool commands** (deterministic, no model):

```text
validate · compile · scope · queue            (exist; `review` renamed `queue`)
repeats      group log items into candidate threads and habits
tidy         expire calls, move due → overdue → lapsed, roll up logs, rebuild index
apply-answer the only writer of DEC files; checks the digest reference
import       turn agent files / ADRs / docs into proposals (cold start)
seed         package live decisions for a new owner
export, diff  Figma and code snapshots (for drift)
```

**Keeping each skill small:**
- one job and one output format;
- a description listing the phrases that should trigger it and the cases that shouldn't;
- under about 80 lines;
- everything mechanical handed to the tool;
- never a number in a prompt that anchors how many items to expect.

---

## 6. Revised flow

```text
work / meetings / chat ──► capture (labels what is visible) ──► log/
                                                           │
                          tool: repeats (history) ◄─────────┘
                                   │
nightly: tool diff ──► drift (question) ──► answers ──► log/
                                   │
weekly: review ──► digest (one place) ──► person answers ──► tool: apply-answer ──► DEC files ──► compile
                                   ▲
                 tool: tidy (expiry, lapses, evidence for early review)

any new work ──► sig-dec (apply): decisions > calls > preferences ──► generation ──► self-check
any document/design ──► sig-dec-check
```

---

## 7. Next tests before building on top

1. **Bare-statement labelling with the reduced label set** (visible kinds only), on real session text marked by two people. Target: agreement at least as high as between the two people.
2. **The repeat matcher** on the Edenred correction threads (27 corrections, 4 true repeats): does it find the 4 without inventing others?
3. **Scope recall**: 30 requests × the Harbor keys; measure missed rules with and without filing under several keys.
4. **Calls in lookup**: add scope keys to the Harbor call and confirm `scope action:archive` returns it.

---

## 8. Results of the four tests (run 2027-01-01)

Client content stays outside the repo; only totals are recorded here. Files: `labels-results.json`, `scope-requests.json`, `scope-keys-run*.json`, `scope-results.json`.

### 8.1 Simpler labels on real session turns

- **Data:** the 30 Edenred turns from the earlier persona marking. The **markers were four model personas, not people,** so their near-perfect agreement with each other (97–100%) is inflated, and human marking is still needed.
- **Labels:** none, preference, judgement, correction, sounds-decided, plus provisional and reason type.

| Measure | Result |
|---|---|
| "Is there a judgement here?" against the marker majority | **80%** in all 3 runs (the earlier study on the same sample: 80%) |
| Same label in all 3 runs | 27 of 30 turns |
| Extra flags (model says judgement, majority doesn't) | 1–2 |
| Misses (majority says judgement, model doesn't) | 4–5 of 11 |
| If a correction **that carries a reason** also counts as a judgement | 77–80%; misses fall to 2–3, extras rise to 4 |

**Reading:**
- Accuracy is unchanged, but the errors **changed direction**: the earlier version over-flagged, while the simpler labels under-flag.
- The misses are mostly corrections that carry a reason, labelled "correction" and so losing the judgement inside them.
- **Change adopted:** a correction with a reason type other than none also counts as a judgement. It's better to keep a little too much in the log (cheap) than to lose judgements (unrecoverable).

### 8.2 The repeat matcher on the Edenred corrections

- **Data:** 27 corrections across 338 turns.
- **Known repeats:** 4, labelled earlier by a model judge, not by people.
- **Method:** a script picks candidates (the 3 previous turns plus the 5 most similar earlier turns by word overlap); the model confirms one or none; 3 runs.

| Measure | Result |
|---|---|
| Known repeat among the candidates | 3 of 4 |
| Found (majority of runs) | 3 of 4 |
| Runs fully agreeing | 26 of 27 |
| Pairs claimed beyond the known 4 | 4 |

Reading the pairs shows the real lesson. **Almost every match is a clarification of the message just before**, between 0 and 31 minutes later in the same session: "the issue is the profile button, not the avatar specifically", following the message that raised it. The one cross-day match (2 days apart) is a reference ("the article about the testing"), not the same need coming back. **In this greenfield week, no correction came back on a later day.** That agrees with the earlier replay test, which found no effect.

**Change adopted:** separate a **thread** (the same point refined within one session) from a **recurrence** (the same need coming back in a different session or after a gap, for example a day or more).
- Threads are merged into one log item.
- **Only recurrences count toward promotion.**

Without this rule, the matcher would have proposed rules from ordinary back-and-forth.

### 8.3 How often lookup misses a rule

- **Data:** 30 Harbor requests, with the rules that should apply written by me (so the answer key may be biased).
- **Method:** the model mapped each request to scope keys (3 runs); the tool's matching found the rules.

| Filing | Rules missed (always-on MUSTs ignored) | With the always-on MUSTs counted | Extra rules returned per request |
|---|---|---|---|
| **Several keys per rule** (as Harbor does) | **8%** | **4%** | about 0.5 |
| One key per rule | 31% | 8% | about 0.1 |

**Reading:**
- Filing each rule under several keys cuts missed rules by about three quarters, at the cost of about one extra (harmless) rule every two requests.
- Keeping the most serious MUSTs always on halves what's left.
- The remaining misses come from keys whose meaning wasn't obvious. "Show the amount on the cash withdrawal screen" wasn't read as `action:transfer`; "error banner" wasn't read as `content:colour`.

**Change adopted:** give every key in `scopes.txt` a one-line meaning with examples (for example, `action:transfer`: anything that moves money: payments, top-ups, withdrawals, refunds).

### 8.4 Logged judgements in lookup (built)

- **Tool change:** `sigdec scope` now also lists **calls** whose own `scope` overlaps the request, as hints after the decisions. It hides calls past their `expires` date and calls marked ended or expired.
- **Skill change:** calls gain `scope` and `expires`. The core skill treats returned calls as hints, weaker than any decision, and never as a reason to stop work.
- **Check:**
  - "Add archive to each payee row" now returns the archive-payee call under DEC-0012 and DEC-0044.
  - "Delete a payee" doesn't return it.
  - With a date after expiry, it disappears.
  - `validate` still passes.
- **Watch:** a call filed under a broad key (a whole flow) will surface on most work in that flow. Keep call scopes narrow (action-level).

### 8.5 What this changes in the simplified design

1. **Capture** labels only what's visible. A correction with a reason counts as a judgement.
2. **The repeat tool** merges threads within a session and counts only recurrences across sessions.
3. **Keys** get one-line meanings. Rules are filed under several keys. The most serious MUSTs stay always on.
4. **Calls** carry scope and expiry, and lookup returns them as hints (done).
5. **The honest gap:** every answer key here was made by models or by me. The next step has to be **human marking** of real session text, about 50 turns by two people, before capture is trusted unattended.

---

## 9. Adjustments applied and tests rerun (2027-01-01)

### 9.1 Keys with meanings

- **Applied:**
  - `scopes.txt` now allows `key  # meaning, with examples`, and the tool reads it;
  - Harbor's 13 keys have meanings;
  - the core skill tells the agent to use every key whose meaning fits.
- **Rerun** (same 30 requests, 3 runs; `scope-results-meanings.json`):

| Filing | Before meanings | With meanings |
|---|---|---|
| Several keys per rule, always-on ignored | 8% missed | **2% missed** |
| Several keys per rule, always-on counted | 4% | **2%** |
| One key per rule, always-on ignored | 31% | 25% |
| Extra rules per request (several keys) | about 0.5 | about 0.7 |

The one remaining miss is "add an error banner when a transfer fails" not being read as a colour decision; the request never mentions colour. **Confirmed.**

### 9.2 Capture labels

- **First attempt:** telling the model "a correction with a reason is a judgement" made things **worse** (70–73%): misses stayed at 4–5 and extras rose.
- **Why:** reading the disagreements showed two causes.
  1. The extras were corrections with a stated reason, for example an accessibility failure. The new rule is *meant* to keep those; the markers used the older definitions and marked them "none".
  2. The misses were **general instructions with no reason** ("should not… only…", "for all the chips"). The markers counted them as judgements because they set a rule for many places. The labels had no way to say that.
- **Second adjustment:** an instruction that sets a rule for many places is a judgement, with reason unknown. The final prompt is in `capture-labels-prompt.txt`.

| Measure (30 turns, 3 runs) | Original labels | Final labels |
|---|---|---|
| Agreement with marker majority (old definitions) | 80% | 77–80% |
| **Misses** (of 11 judgements) | 4–5 | **1** |
| Extra flags | 1–2 | 5–6, of which 3–4 are corrections with a stated reason (wanted under the new rule) |
| Same label in all 3 runs | 27/30 | 28/30 |
| "Reason unknown" (becomes one question, in the digest) | 1 | 6–7 |

**Reading:**
- Judgements are now rarely lost: 1 of 11 missed.
- The headline agreement doesn't move, because the markers' definitions and the new rule disagree on corrections that give a reason.
- About a quarter of turns now end with "reason unknown". Those questions must go to the **weekly digest, not mid-session**, or they'll nag.
- **Confirmed,** with one caveat: the answer key should be remade by people using the new definitions.

### 9.3 Threads and recurrences

**Applied:** two pools and two questions (both prompts are in this folder).
- **Thread:** same session and less than 24 hours apart. "Same need, including a clarification or a reference back?"
- **Recurrence:** another session, or 24 hours or more apart. "Is the person saying the same correction, rule or requirement **again** because it was forgotten or not followed? Follow-up work, refinements and references don't count."

**Rerun on the 27 Edenred corrections, 3 runs each:**

| Version | Threads | Recurrences claimed |
|---|---|---|
| One loose question for both pools | 18 | 4, all wrong on reading: two refinements of a feature asked for 2 days earlier, one unrelated, one reference |
| **Separate strict recurrence question** | 19 | **0** |

The known pairs: 3 are classed as threads (correct: 0–154 minutes apart, same session). The reference two days later is correctly not counted as a recurrence.

**Control with planted cases** (synthetic, written for the test; `repeats-controls.json`): **4 of 4** genuine recurrences found in every run, and **0 of 4** look-alike decoys flagged (follow-ups, refinements, references). The planted cases are cleaner than real speech, so this shows the question *can* say yes, not how often it will on messy text.

**Confirmed:** threads are merged and recurrences are detected strictly. This greenfield week had none, which matches the earlier replay test.

### 9.4 What now stands

| Adjustment | Status |
|---|---|
| Logged calls returned as hints in lookup, with scope and expiry | Built and checked |
| Keys with meanings | Built; missed rules 8% → 2% |
| Capture: correction with a reason = judgement; a rule for many places = judgement with reason unknown | Prompt written; misses 4–5 → 1 of 11 |
| Threads and recurrences separated, with a strict recurrence question | Prompts written; false recurrences 4 → 0; planted recurrences 4/4 |

**Still open:**
1. People marking about 50 real turns with the new definitions.
2. Real (not planted) recurrences, which need a longer-running project than a greenfield week.
3. Whether the "reason unknown" questions stay tolerable in the weekly digest.

## 10. The build (January 2027)

All five skills are built, sharing one tool (`.claude/skills/sig-dec/scripts/sigdec.py`, standard library
only).

| Skill | Job | Tool commands it uses |
| --- | --- | --- |
| `sig-dec` | look up and apply before building or generating; propose one decision by hand; compile | `scope`, `propose`, `compile`, `validate` |
| `sig-dec-check` | check a PRD, CRD, design or pull request; decisions give flags by rank, calls give soft questions | `scope` |
| `sig-dec-capture` | label a session, meeting or chat thread; log what matters, drop choices; import mode | `log`, `propose` |
| `sig-dec-review` | weekly: confirm repeats, draft proposals, build the digest; then apply the ticked answers | `repeats`, `link`, `propose`, `tidy`, `digest`, `apply`, `review` |
| `sig-dec-drift` | compare Figma and code snapshots; one question per breaking change; sync list for the rest | `drift normalise`, `drift run`, `drift answer` |

**What the tool now covers:**

- **Review states** (current, due, overdue, lapsed) are computed from the review date and the grace
  periods in `decisions/config.json`; nothing is written. Overdue decisions still apply, with a flag.
  Lapsed decisions come back only as hints. MUSTs that rely on a law or contract (`relies-on: [REG-…]` or
  `[OBL-…]`) never lapse.
- **Routing** uses `decisions/owners.json`: roles, their areas as scope keys, and who may decide in
  meetings.
- **`apply`** is the only writer of accepted decisions. It refuses a digest it has already applied. An
  optional tamper guard (`require_accepted_in`) makes `validate` refuse an accepted decision that no digest
  accepted.
- **Drift** uses `sync/rules.json` (which token paths a decision governs and what breaks it) and
  `sync/truth.json` (which side wins). Changes are sorted into untouched, touches and contradicts.
- **`seed`** packages the live decisions and a ratification checklist of the MUSTs for a new owner.

**Automation templates** (not active until copied): a weekly digest workflow, an apply-answers workflow
triggered when the digest issue is closed, a nightly drift workflow, and hooks (session start shows what is
waiting; the Stop hook asks for one capture per session).

### Tests

`tests/test_sigdec.py` has 15 tests on a copy of Harbor, covering: lookup, calls, review states,
law-based MUSTs, the log, the thread and recurrence pools, proposals, the digest and apply round trip,
questions, lines said as settled, drift, tidy, seed, the tamper guard and promoted decisions. All pass.

### Live runs (headless Claude with the skills, on a copy of Harbor and an invented session)

| Skill | Result | What it found that we fixed |
| --- | --- | --- |
| capture | 6 lines: 1 choice dropped. The other 5 labelled as intended: a correction with a reason became a judgement, a rule for every table got reason unknown, a preference stayed personal, and a designer's "from now on" was logged but not proposed (the owners file says designers don't decide). | — |
| review | Told a same-session clarification (thread) apart from a repeat on another day (recurrence). Drafted one proposal from the recurrence after checking existing decisions. Built a 5-item digest. | A "from now on" line from someone not listed as deciding reached nobody. **Fixed:** a new digest section, "said as settled", sent to the owners of that area. |
| drift | 1 untouched, 1 touches, 1 contradicts. One question asked; nothing copied; snapshot moved on. | Untouched changes that needed copying were reported but not stored, so they were lost once the snapshot moved. **Fixed:** they go to `sync/to-sync.md`. |
| check | On the Harbor PRD: 2 pinned, 2 stops, 2 questions, 1 gap, the open call as a hint, design checks marked not run. | Lookup skipped a decision promoted into a token. **Fixed:** promoted decisions come back, marked "follow the token". |

Bugs found and fixed while building:

- colour values starting with `#` were cut off, because `#` starts a comment in front matter;
- drift file paths were not resolved from the project root;
- tidy expired calls that were waiting to become a rule;
- repeat detection ignored archived logs, where slow recurrences live;
- a `Stop` hook that only prints text never reaches the agent.

**Still not tested:**

- the GitHub workflows running on a real repository;
- a real Figma variables export;
- recurrences over weeks of real work;
- how often people answer the "why?" questions.

## 11. The workflows on a real GitHub repository

I tested the three workflow templates in a private test repository holding the Harbor example and the
skills. The Claude step of the weekly workflow was switched off (no API key). Everything else ran for
real: schedules started by hand, issues ticked and closed, and token changes pushed.

| Test | Result |
| --- | --- |
| Weekly digest, started by hand | First run **failed**: `git add … CLAUDE.md` adds nothing when that file is missing. **Fixed.** Second run: digest built (3 items), weekly branch pushed, label created, issue opened. |
| Boxes ticked in the issue, issue closed | Apply ran on the weekly branch: DEC-0045 got its reword request, DEC-0044 was renewed to 2027-07, and the call became a confirmed one-off. Each change records which digest made it. |
| Opening the pull request | **Refused**: new repositories don't let Actions open pull requests. The fallback worked: a comment on the issue with a one-click link. |
| Issue closed a second time | Nothing applied twice. The run was first marked failed (the pull request step still ran). **Fixed:** the run now succeeds and does nothing. |
| A token change breaking DEC-0043, pushed to main | Drift started on the push. It caught the breaking change, wrote the question, listed the harmless spacing change in `sync/to-sync.md` and pushed a branch. |
| Drift when no pull request can be opened | At first only a warning in the run log, which nobody reads. **Fixed:** drift now opens an issue with the question and a link. |
| Node.js 20 warning | Moved to `actions/checkout@v5`; the warning is gone. |

**Design change made while testing:**

- **Before:** drafted proposals sat in a separate pull request, and the apply step ran on main, where they
  didn't exist yet.
- **Now:** the weekly workflow names its branch in the issue, and apply works on that same branch, so a
  week's drafts and answers arrive together in one pull request.

**Still untested:**

- the Claude step in CI (it needs an API key);
- a real Figma export step;
- branch protection with required reviews (CODEOWNERS teams don't exist in the test repository).
