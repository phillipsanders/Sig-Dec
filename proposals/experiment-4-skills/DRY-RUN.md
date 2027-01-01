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
