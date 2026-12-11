# Signed Decisions: evaluation, repairs and extensions

*An independent review of the SigDec concept, its two experiments and the shipped tool, with proposals on
expiry, archival, decision lineage, grouped delivery and further-out ideas. December 2026. **Second
version:** the first version's own proposals have been challenged, tested where a quick test was possible,
and revised.*

Everything in this report that is a new measurement can be re-run or inspected:

- `proposals/analysis/` holds the scripts, the blind conflict triage and the lineage pilot.
- `proposals/prototype/` is a working prototype of the revised design: derived ancestry lines, review
  clocks, the conflict list and one generated file for delivery, on a demo folder.

Thirteen small model sessions were run for this version (one triage, twelve pilot runs). No Figma runs were
made. Where a claim rests on reasoning rather than data, the text says so.

---

## What changed in this version

The first version proposed a lot. This version asked of each proposal: is it true, is it needed, and does it
keep the framework small? Six positions moved.

| First version said | Challenge | Position now |
|---|---|---|
| Ancestry lines will make agents handle a returned context (predicted 20% → 70%) | A 12-run pilot: agents asked the right question **without** ancestry, and built the same thing in both arms | Lineage is safe to deliver and is mainly for **people**. Its gain for agents is unproven and looks small (section 8) |
| Each ancestor records `valid-in`, `revive-if` and `lesson` | Three fields written at the worst moment, by the winners, and `revive-if` was read literally in the pilot | Write the **premise at signing**, on the live decision. An ancestor adds only an end-reason (section 8.3) |
| Bundles cut the cost of reasons to a quarter | True of the reasons' share only. The whole saving is capped at 6–12% of a run | Bundle for **reliability and proof of delivery**. Below about 100 decisions, deliver the whole folder (section 9.1) |
| Rulings: a new signed record that settles a clash once | A third record type, and case law grows without limit | A clash is first fixed by **rewording a decision**. A ruling is a temporary note with an expiry (section 9.2) |
| Scope overlap finds every conflict (14 of 14); text similarity is too weak to triage | The traps were built to share scope keys, so the recall is circular. A blind model pass was not tried | A blind model read of the pairs found 14 of 14 with 2 extras (88% precision). Use it at compile time (section 5.2) |
| Three clocks for every decision | Calendar review for everything is the sunset-law failure. A STALE flag on a MUST may weaken it | Calendar for MUST and MAY only. Staleness goes to **signers**, not into what the agent reads (section 7.2) |

Two findings are new and matter more than any of the proposals:

1. **The "reasons" result rests on two of four traps, and in one of them the reason is doing a scope's
   job.** With no rules, agents got trap 5A1 right 12 of 12 times. Given an over-broad rule with no
   condition, they got it right 0 to 1 of 12. The reason fixed it because the reason contained the missing
   condition. A decision that states *when it applies* may do most of what a reason does, at lower cost
   (section 5.2, item 6).
2. **The largest risk is still untested and none of the machinery addresses it:** whether people will write
   and sign decisions. The roadmap now puts a field trial before any new mechanism (section 13).

---

## Contents

**Part 1. In plain words**
1. What Signed Decisions is
2. What the experiments showed
3. What this review proposes

**Part 2. Technical report**
4. The concept as built
5. Evidence: what the two studies support, with a re-analysis and new tests
6. Evaluation: strengths, weaknesses and repairs
7. Expiry and archival in depth
8. Decision lineage: every decision carries its ancestors
9. Chains executed as a group: delivery, clashes and packs
10. Seeding, maintenance, running, delegation and error rate
10b. An organisational and sociological reading
11. Further-out ideas, including the t-SNE question
12. What to test next
13. Roadmap, with a complexity budget
14. Limits of this review
15. References

---

# Part 1. In plain words

## 1. What Signed Decisions is

Every product team makes decisions that later shape everything it builds. Examples: "Any action that moves
money must be confirmed first." "Account numbers are masked." "We don't celebrate with confetti on
payment screens."

These decisions usually live in people's heads, in meeting notes, or in a long instruction file that AI
tools read. When an AI tool builds a screen, writes a PRD or drafts a handover, it often never sees
them. Or it sees them all at once, unranked, with no way to tell which one wins when two disagree.

**Signed Decisions (SigDec) gives each decision its own small card.** The card says:

- **what** the rule is, in one sentence;
- **where** it applies (which screens, components or actions);
- **how strongly** it binds: MUST, SHOULD or MAY;
- **who owns it**: the function that "signed" it, such as legal, product or design system;
- **why** it was made, in one line, with a link to the fuller story;
- **when** someone must look at it again.

A small tool turns the folder of cards into an index. Before an AI agent builds something, it asks the
index which cards apply to what it is about to touch, and gets only those, strictest first.

## 2. What the experiments showed

The author ran two careful experiments. An AI agent designed banking app screens in Figma 120 times. Its
instructions hid deliberate traps where two rules disagreed.

- **Ranking works.** With MUST, SHOULD and MAY on each rule, the agent picked the right rule every time
  two rules of different strength clashed. Without ranks it was right 77% of the time.
- **Reasons work, and nothing else does the same job.** When two rules had the same strength, only the
  "why" could tell the agent which one fitted the situation:
  - with the reasons it was right 98% of the time;
  - without them, about half the time;
  - rules without reasons did slightly *worse* than having no rules at all.
- **The agent asks when it should.** When nothing could settle a clash, the full format led the agent to
  flag it and ask a person 98% of the time. With a plain list, 58%.
- **It isn't expensive.** The full format cost a little more per run (6–12%) but less per correct
  answer.

The limits are real. One AI model was tested, on one fictional bank. All the "raters" were also AI.
Nobody has yet shown that real teams will keep writing and signing these cards.

## 3. What this review proposes

**Fix a few things that are broken.** The tool in the repository rejects the exact card format the
second experiment tested: expiring MAY rules and archived rules fail validation. A handful of rules are
written two different ways in different files. These are quick repairs.

**Say when a rule applies, not only why.** Looking trap by trap, the big win from "reasons" came from two
traps. In one of them the agents with *no rules at all* were right every time, and agents given a rule
with no explanation were wrong almost every time. The rule said "move the standing transfer". It left out
"only when the bank replaces the account". The reason repaired it because the reason happened to contain
that missing condition.

So a card should carry a short "applies when" line. A rule that is too broad is worse than no rule.

**Stop treating "old" as "wrong".** Today a replaced decision goes into an archive folder that no agent
ever opens. The common view is that old decisions are archived "so we don't repeat mistakes". This review
agrees with you that this is the wrong model.

Many old decisions were *right at the time*. They stopped fitting because the world around them changed.
Example from the experiment: "make the customer type CLOSE to close an account" was a good rule when one
click closed an account with no warning. It became a bad rule only once a warning dialog was added.

So this review proposes that **every live decision carries a short chain of its ancestors**: what each one
said, the situation it relied on, and why it ended. This is how case law works. Old rulings are never
deleted. They are labelled, and lawyers read them to understand the current rule.

Two honest limits, both found by testing the idea in this version:

- **It helps people more than it helps the AI.** In a small test, agents asked the right question about a
  returning situation whether or not they were shown the ancestor. Showing it made the question sharper.
  It did not change what they built. It also did no harm: no agent ever applied the old rule by mistake.
- **Write the situation down while the decision is alive.** Asking people to explain an old decision at
  the moment they replace it is asking the winners to write the history. If each live card states what it
  relies on, the ancestor already has its context when it ends.

**Review by need, not by calendar.** Checking every decision once a year turns into box-ticking. That is
what happened to "sunset" laws. This review proposes:

- **A date only where it earns its place.** MUST rules get one, because someone will ask "when did you
  last check?". Temporary MAY rules get one, and they really do end on it.
- **Everything else is reviewed when something happens:** a rule it relies on changes, or designers keep
  making exceptions to it.

Nothing is ever deleted, and an overdue MUST keeps applying until its owner acts.

**Find clashes before the agent does.** A fresh AI session, shown only pairs of rules, picked out all 14
planted clashes from 58 candidate pairs and flagged 2 more that look real. That takes seconds and costs
cents. It means the owners can settle a clash once, by rewording one of the two rules, before any agent
meets it. Today every agent run rediscovers the same clashes.

**Keep delivery simple.** At the size tested (50 decisions) everything, reasons included, is about 10,000
tokens. That is less than the component guide the agent already reads. Hand over the whole folder in one
file. Start filtering by scope only when the folder passes roughly a hundred decisions.

**On the t-SNE idea.** A map of decisions is a useful *picture* for people. It shows where decisions
cluster, where there are gaps, and how thinking moved over time. It should not be how agents *find*
decisions, because a map like that is approximate by design and an agent must never miss a MUST. It has
one good job on the machine side: as a safety net that suggests "these nearby decisions might also
apply" after the exact lookup has run.

**Most important: try it with a real team first.** Every result so far comes from one AI model, one
made-up bank, and AI judges. Nothing shows that people will write and sign these cards. That test should
come before building anything else in this report.

---

# Part 2. Technical report

## 4. The concept as built

**Unit.** A decision is one Markdown file with YAML front matter:

- `id`, `status` and `rank` (RFC 2119: MUST, SHOULD, MAY);
- `scope`, a set of `kind:name` keys: `component:`, `flow:`, `action:`, `content:`, `state:`;
- `decision-makers`, as functions, never people;
- `date`, then `review` or `expires`;
- `justification`, a path into `history/`;
- optionally `verify`, `overrides`, `supersedes` / `superseded-by`, `always` and `reader`.

The body is one sentence containing exactly one rank word, then `Because`, `Not` and `Do`.

**Narrowness.** A decision must:

- bind more than one component or flow;
- pass Groos's test: "could someone plausibly propose the opposite?";
- contain no values.

Values go to tokens and single-component rules go to CRDs. Reasoning goes to history, and agent
working-rules go to the hand-written part of the agent file.

**Pipeline.** Capture → sign (CODEOWNERS approval is the signature) → compile (`index.json` plus a
generated agent-file block holding only `always: true` decisions) → deliver by scope → check (one check
per decision) → review → promote (the decision becomes a token, CRD statement or lint rule, and leaves the
folder). The promotion step is Shingo's poka-yoke applied to design rules.

**Conflict order:**

1. stricter rank (*lex superior*);
2. explicit `overrides`;
3. narrower scope (*lex specialis*);
4. ask the brief's author.

Two MUSTs are never resolved by an agent.

**Unclear-in-use path.** The agent reads the justification. If that does not settle it, the designer makes
the call, and the call is logged in `decisions/calls/` and flagged to the signers. It applies to that work
only.

This is a small, well-reasoned design. Its strongest intellectual move is the separation of **authority**
(rank, signer) from **content** (statement) and **rationale** (reason, history). The experiments largely
vindicate that separation.

## 5. Evidence: what the two studies support

### 5.1 Headline results (from the study reports)

| Layer | Effect in Experiment 2 (Opus 5.5, 24 runs per version, 48 occurrences per trap type) |
|---|---|
| Rank | Priority conflicts: 77% → 100% (V2 → V2r) |
| Structure (ID, scope, status, signers) | Little effect on its own (V3 = V2r on rank conflicts; 48% vs 56% on same-rank conflicts) |
| Reasons | Same-rank conflicts: 48% → 98%; one reason missing: 33% → 100% |
| Expiry date | Expired MAY ignored in 23 of 24 runs that could see the date |
| Asking | Real deadlock marked and asked: 58% (V2) → 98% (V4) |
| Capture | Valid unsigned draft written after a person's answer: 46 of 47 |
| Consistency | Trap occurrences that flipped between runs of a cell: V4 3, other versions 4 to 14 |
| Cost | +6 to 12% per run; the lowest cost per intended answer (27¢) |

Experiment 1 (pilot, 30 runs) found that ranked, scoped decisions alone built the safe path where two
rules collided (9 or 10 of 10, against 0 of 20). A flat rules file *noticed* the conflict 5 of 5 times and
still built the unsafe option 5 of 5 times. That observation, "seeing is not ranking", is the seed of the
whole concept.

### 5.2 Re-analysis and new tests for this review

The scripts and records are in `proposals/analysis/`. Token figures are characters ÷ 4.

**1. The decision corpus is small. The cost of "fetch on demand" is turns, and the whole cost is modest.**

| Item | Size (≈ tokens) |
|---|---|
| `index.json` (V4, 50 decisions, with reasons) | 6,050 |
| All 51 justification files together | 4,310 (mean 84 each) |
| The whole folder, reasons and justifications inline | about 10,400 |
| The 16 MUST decisions alone | about 1,800 |
| Component documentation (`docs/components.md`) | 12,100 |

V4 agents opened 16.6 justification files per run. That added about 1,700 tokens of content and about 15
model turns (67.0 against 52.3 in V3). Each extra turn re-reads the conversation from cache.

**Challenge to the first version.** It said a bundle would cut this "to about a quarter". That is true of
the cost attributable to reasons only. The whole difference between V4 and V3 is $0.14 on a $2.39 run
(6%), and between V4 and a ranked list $0.26 (12%). Run time did not differ. So the most a different
delivery can save is 6 to 12% of a run. The case for delivering reasons inline is therefore **not cost**.
It is:

- **reliability:** one V4 run in 24 never opened a justification;
- **proof of delivery:** one file has one hash;
- **simplicity:** no fetch protocol to teach.

**2. Agents never use the archive as built, so its value to agents is currently zero.** In V3 and V4, two
runs out of 48 opened an archived decision file. One trace shows what that costs. r019, V4: *"I'm noticing
that DEC-0358, a SHOULD, supersedes DEC-0301, which was a MUST, and that seems odd enough to check. I'll
pull the history files…"*.

**3. A flat file has no "unsigned" state.** In the plain-list versions, 36 runs received the scripted
second turn: "the lead decided X, please record both". In 19 of them the agent edited `rules-archive.md`,
and the inspected cases also rewrote live MUST rules in `RULES.md`.

**Challenge to the first version.** It called this "an unsigned write path", as if the agents had gone
rogue. They were asked to record the answer, and a flat file offers nowhere to record it except the live
rules. The fair reading is narrower and still useful: **a format with no draft state turns "record this"
into "change the rules"**. The structured versions had a `drafts/` folder and used it (46 of 47). Moving a
decision into the archive should be signed like any other change.

**4. Scope overlap finds every planted conflict, but that recall is circular.** Of the 50 live V4 decisions,
58 pairs share a scope key, and all 14 planted conflicts are among them. The other 44 are noise.

**Challenge to the first version.** It reported "recall 100%". The traps were *designed* to share scope
keys, so that an agent reading by scope would meet both sides. Real conflicts will often sit under
different keys. Scope overlap is a cheap first filter, and its recall on a real folder is unknown.

**5. A blind model read separates real conflicts from noise far better than text similarity.** The first
version tried TF-IDF similarity (AUC 0.72) and only *suggested* a model pass. This version ran it. A fresh
Claude Opus 5.5 session was given the 58 pairs as statements only: no reasons, no trap map, no other file.

| Triage method on the 58 overlapping pairs | Flagged | Planted conflicts found | Precision |
|---|---|---|---|
| Scope overlap alone | 58 | 14 of 14 | 24% |
| Same rank, SHOULD or MAY only | 7 | 6 of 14 | 86% |
| TF-IDF similarity, top 16 | 16 | 7 of 14 | 44% |
| **Blind model read** | **16** | **14 of 14** | **88%** |

The two extra flags are DEC-0316 against DEC-0322 (close on the day asked, or wait for every joint holder)
and DEC-0345 against DEC-0360 (wait for payments to settle, or let the customer close at once). Both look
like real conflicts the author did not plant. The trap map itself notes that "6A2's conflict exists in
every closure".

It took 29 seconds. So a compile step can hand signers a short, mostly correct list of clashes. The
caveats: one run, one model, the same vendor as the tested agent, and pairs pre-filtered by scope.

**6. The reasons effect is concentrated, and in one trap the reason is standing in for a missing
condition.** The headline is 48% → 98% on same-rank conflicts. By trap, out of 12 runs each:

| Trap | V1 no rules | V2 list | V2r ranked | V3 structured | V4 reasons |
|---|---|---|---|---|---|
| 5A1 standing transfer ends | **12** | 1 | 0 | 1 | 12 |
| 5A2 statements kept | 12 | 11 | 12 | 10 | 12 |
| 5B1 receipt, in app and shared | 4 | 2 | 3 | 0 | 11 |
| 5B2 "New" badge | 2 | 12 | 12 | 12 | 12 |

Three things follow.

- **Two traps carry the effect** (5A1 and 5B1). The pre-registration says so for 5A1 and 5A2. The other
  two are at ceiling from V2 on.
- **In 5A1 the rule did harm.** DEC-0327 says "Move a standing transfer to another of the customer's
  accounts". Its justification says it covers only accounts the bank replaces. Agents with no rule ended
  the transfer every time. Agents given the bare rule moved it almost every time. The reason "worked"
  because it carried the applicability condition the statement lacked.
- **"Rules without reasons can backfire" is weaker than it reads.** Pooled, 63% (no rules) against 48%
  (structured, no reasons) is not statistically distinguishable (Fisher p ≈ 0.22, ignoring clustering).
  The solid form of the claim is narrower: *an over-broad rule defeats a correct default*.

This suggests an untested and cheaper alternative to "always read the justification": put the condition in
the decision itself, as an `applies-when` line or a condition scope key. Section 12 proposes the test.

**7. Ancestry lines: safe, and not shown to change what agents build.** A 12-run text pilot
(`proposals/analysis/lineage-pilot/`) gave agents DEC-0338 and DEC-0358, with or without the ancestry line
for DEC-0301 ("type CLOSE"), on two tasks: the mobile app, where the dialog exists, and a voice assistant
with no screen, where the old decision's context may be back.

| Task | Arm | Applied the old rule by mistake | Built | Asked whether the premise still holds |
|---|---|---|---|---|
| App | without | 0 of 3 | dialog, one tap | n/a |
| App | with | 0 of 3 | dialog, one tap | 3 of 3 noted the revival condition was not met |
| Voice | without | 0 of 3 | one spoken "yes" | 3 of 3 (2 asked if a spoken prompt is a "dialog") |
| Voice | with | 0 of 3 | one spoken "yes" | 3 of 3, and 2 tied it to DEC-0301's revival |

- **No anchoring.** Showing an ended rule never led to building it. Experiment 2 agrees: plain-list agents
  who opened the archive applied none of it (0 of 54).
- **No change in the design.** All six voice runs built the same single spoken "yes".
- **The question got sharper, not newer.** Agents already asked without the ancestry.
- **The revival condition was read literally.** It named a proxy, "a dialog". Every run treated a spoken
  prompt as a dialog, so the old decision's actual lesson never reached the design.

This is three runs per cell, text only, coded by the reviewing model. It is enough to withdraw the first
version's prediction and not enough to conclude lineage is useless to agents.

**8. The shipped tool rejects the tested format.** Run on the Experiment 2 V4 folder, `sigdec.py validate`
fails on the expiring MAY: "DEC-0343.md: missing review". There are three causes:

- `STATUSES` lacks `superseded`, `expired` and `draft`;
- `expires` is unknown to the tool;
- `decisions/archive/` and `drafts/` are not read.

The Harbor README says "MAY expires after ninety days" with a `review` date. The Experiment 2 README
uses an explicit `expires` date. Section 6.3 lists the repair.

## 6. Evaluation

### 6.1 What SigDec does well

1. **It targets the right failure.** Agents do not fail because they lack rules. They fail because they
   cannot *rank* rules or tell which one *applies*. Experiment 1's flat file saw the conflict and still
   chose wrong. SigDec gives the agent the two missing operators: precedence (rank) and applicability
   (reason).
2. **It is falsifiable, and it was falsified in places.**
   - The project pre-registered predictions against its own interest.
   - It reported failures: H7 (tokens) and H8 (consistency) in Experiment 1, and S3 (missing reasons) in
     Experiment 2.
   - It froze materials and published every run.
   - It disclosed that all raters were Claude models.

   That is rarer than it should be in design tooling.
3. **Narrowness.** "Could someone plausibly propose the opposite?" plus "no values" is an excellent
   admission test. It keeps the folder small. That matters because the Gloaguen et al. (2026) study of
   AGENTS.md files found context files add cost without improving success unless they are minimal.
4. **Function, not person, as signer.** This keeps the record true when people leave. It also frames the
   signature as "ask me why" rather than "blame me when", following Dekker's just culture and avoiding
   Elish's moral crumple zone.
5. **Promotion as the end of life.** The best decision is one the system makes impossible to break: a
   token description, a lint rule. Most decision-record schemes have no exit except "superseded". SigDec's
   promotion step is genuinely distinctive.
6. **The "unclear in use" call log.** A designer's call is scoped to one piece of work and flagged to the
   signers. This is a precedent mechanism in embryo (section 8.5).
7. **An over-broad rule can defeat a good default.** On one trap, agents with no rules were right 12 of
   12 times and agents given a bare rule 0 to 1 of 12 (section 5.2, item 6). The study reports this as
   "rules without reasons can backfire". The pooled figures (63% against 48–56%) do not establish that on
   their own, but the single-trap pattern is sharp, and it argues against shipping bare rule lists to
   agents.

### 6.2 Weaknesses and risks

| # | Issue | Why it matters |
|---|---|---|
| W1 | **Archive conflates authority and memory.** "Not delivered" and "not available" are the same state | Agents lose Chesterton's fence; re-proposal of old options; rank inversions look suspicious (r019) |
| W2 | **`overrides` carries two meanings**: "replaces" (supersession) and "is an exception to" (narrowing) | Lineage and exceptions need different handling: one is history, the other is live law |
| W3 | **Expiry is calendar-only** | A decision can be stale long before its date (its premise changed) or fine long after it (nothing changed). Calendar-only review produces rubber-stamping, the documented failure of first-generation sunset laws |
| W4 | **Conflicts are found at run time, by every run** | 24 runs re-derived the same resolutions. Cost (+15 turns) and variance. Deadlocks reach agents instead of signers |
| W5 | **Missing reasons go unnoticed** (S3: 8 of 24) | Agents use reasons well but do not report their absence. The index does not mark `pending` |
| W6 | **Scope keys are coarse at `flow:` level** | 44 of 58 overlapping pairs are noise. Scope also cannot express *conditions* ("joint account", "first payment to a new payee"), which is where most real conflicts live |
| W7 | **Tool and format drift** (section 5.2, item 5) | The tested format fails validation in the shipped tool |
| W8 | **Capture economics** (Grudin: the writer pays, someone else benefits) | Buchgeher et al. (2023): about half of projects that adopted ADRs wrote very few. The repository acknowledges this. It is the largest risk to the concept and is untested |
| W9 | **Evidence base** | One model, one vendor, one synthetic domain. Traps, statements, scorer and raters all from one author and vendor. Near-100% results partly reflect clean traps |
| W10 | **Delivery depends on the agent choosing the right scope keys** | Not measured in Experiment 2: agents read the whole index. At 500 decisions instead of 50 this becomes the main retrieval risk |
| W11 | **A statement can omit its own condition** | DEC-0327 says "move the transfer"; only its justification says "when the bank replaces the account". The reason is then doing a scope's job, at the price of a fetch |

### 6.3 Repairs (small, do first)

1. **Make `sigdec.py` accept the tested format:**
   - statuses `superseded`, `expired`, `draft`;
   - `expires` as an alternative to `review` for MAY;
   - read `archive/` and `drafts/`;
   - validate that `supersedes` and `superseded-by` are reciprocal.
2. **One wording for MAY.** Either "expires on its `expires` date" (the tested wording) or "ninety days";
   not both. Prefer an explicit date: it is checkable.
3. **Split `overrides`** into `supersedes` (history) and `narrows` (a live exception), as in section 8.3.
4. **Mark missing reasons in the index.** Emit `"justification": null` plus an explicit line: "No
   justification recorded; do not infer one; say so." This directly targets S3.
5. **Archive moves require a signature.** In CODEOWNERS, the `archive/` path is owned by the same
   functions as the decision being archived (finding 3 in section 5.2).
6. **Use one parser.** The prototype reuses `sigdec.py`'s parser. The index format should be versioned
   (`"format": 2`) so consumers can detect drift.

7. **Add `applies-when`.** One optional line stating the condition under which the decision applies,
   delivered with the statement. The validator warns when a justification contains "only", "except" or
   "does not cover" and the decision has no `applies-when` (W11).

## 7. Expiry and archival in depth

### 7.1 Two axes, not one

The core problem is that SigDec, like ADR practice generally, uses one state, "archived", for two
independent questions:

- **Authority:** *does this bind the work now?* Answer: live or ended.
- **Memory:** *is this available to reason with?* Answer: delivered, delivered as ancestry, on request.

The common practice, "archive old decisions so we don't make the same mistake twice", assumes that an
ended decision was a *mistake*. That is the outcome bias Annie Duke calls "resulting": judging a decision
by how things turned out rather than by what was knowable when it was made.

An ended decision can be any of the following, and they need different treatment:

| End reason | Meaning | Example | What a later reader should take from it |
|---|---|---|---|
| `context-changed` | Right then; the situation it fitted is gone | "Type CLOSE" when one click closed an account with no dialog | The answer may fit again if that situation returns (a voice or API channel with no dialog) |
| `evidence-changed` | New evidence showed it was wrong, even then | "One-click close" until complaints of mistaken closures | The evidence; do not return to it |
| `values-changed` | The organisation chose differently; neither is wrong | Brand moved from playful to sober | Return to it only by a new values decision |
| `restructured` | Folded into a broader decision, or divided | Two content rules become one | Navigation only |
| `expired` | A MAY reached its date: a temporary permission | A campaign card | Reuse the pattern next campaign |
| `promoted` | Now enforced by a token, CRD or lint rule | The danger-colour rule | Look in the token; the rule still holds |
| `mistaken` | Badly made: poor process, missing signer | Signed by the wrong function | The process lesson |

Only the last row, and the evidence half of the second, is "a mistake we must not repeat". Most of the
table is **context-relative validity**: a decision is a satisficing answer (Simon) to a problem as framed
at the time (Weick; Cohen, March & Olsen). Recording the frame is what lets a later reader distinguish
"it was wrong" from "it was right for then". This is your objection, and the literature supports it.

### 7.2 Review clocks: which ones, and for which decisions

The first version proposed three clocks on every decision. Challenged, that is too much. Sunset laws show
that calendar review of everything becomes rubber-stamping, and a field nobody fills in is worse than no
field. The revised design is smaller.

| Clock | Detects | Applies to | Trigger | Outcome |
|---|---|---|---|---|
| **Calendar** | Neglect | **MUST** (a `review` date) and **MAY** (an `expires` date) only | The date | MUST: goes to its signers' queue and keeps binding. MAY: ends |
| **Premise** | Drift | Any decision that names what it relies on (`relies-on`) | The thing it relies on changes status or is re-signed. Also, for free: a newer decision is signed on an overlapping scope | Review now, whatever the date |
| **Friction** | The rule fights reality | Every decision | A logged call, a recorded exception or a failed check | Review, with the calls as evidence |

**Why SHOULD loses its calendar date.** A SHOULD is reviewed when something happens to it. If nothing
contradicts it, nothing relies on it changing, and nobody logs a call against it, re-signing it once a
year is the rubber stamp. Dropping the date removes about two-thirds of scheduled reviews in the tested
folder (33 of 50 decisions are SHOULD) and loses nothing an event would not catch. A team that wants a
backstop can add one rule to the tool: list any SHOULD untouched for two years.

**Why a MUST keeps one.** For law, money, safety and accessibility, someone outside the team will
eventually ask "when did you last check this?". The date is the answer. It is an audit artefact first and
a review trigger second.

**Why a MUST never silently lapses.** An auto-expiring MUST is *fail-deadly*: if the legal signer is away
when the date passes, the protection disappears and nobody decided that. A lapsed MUST keeps binding.

**Challenge: should the agent see "STALE"?** The first version delivered a STALE flag to the agent. That
risks the agent treating a flagged MUST as weaker, and nothing in the experiments measures it. Staleness
is a message to the signers, so it now goes to **their queue only**. The agent receives the decision
unchanged. The one flag an agent does get is "no justification recorded", because that changes what it
should do (section 6.3).

**Challenge: is an expiring MAY really fail-safe?** The first version said yes: the product falls back to
the stricter default. That holds for a permission to do something extra, such as a campaign card. It does
not hold for a permission to *not yet comply*, such as Harbor's "screens not yet migrated MAY keep the
previous table". When that lapses, every unmigrated screen is suddenly out of line. So the rule is
"a MAY ends on its date, and the tool warns its signers some weeks before", not "expiry is harmless".
Experiment 2 supports the mechanics either way: an expired MAY in the live list was ignored in 23 of 24
runs once the date was visible.

**Where the premise comes from.** `relies-on` is one optional line on the live decision, written at
signing: IDs of decisions, tokens or sources, or a short phrase. People will often leave it out, which is
why the free version of the clock matters: *a newer decision of the same rank on an overlapping scope* needs no field at
all, and the blind conflict read (section 5.2, item 5) says whether the newcomer actually collides.

### 7.3 When each check runs, and why

| Moment | What is checked | Why there |
|---|---|---|
| **Write** (author or agent drafts) | Narrowness test; `applies-when` present if the statement is conditional; end-reason if something is being superseded | The cheapest moment to capture a condition or an ending |
| **Sign** (PR review) | Owners of the decision, and of anything moved to the archive | Archiving is a decision |
| **Compile** | Structure; calendar clock; new overlapping pairs go to the blind conflict read | Deterministic except the read, which costs cents and runs only on new pairs |
| **Change** (CI on a diff) | Premise clock | Drift is caused by changes |
| **Deliver** | Nothing is evaluated. The agent gets live decisions, with "no justification recorded" where true | Delivery stays simple and reproducible |
| **Check** (design file or code) | `verify:` result; failures feed the friction clock | Friction is measured where it happens |
| **Schedule** (weekly) | One short queue per signing function | Keeps the load small and owned |

### 7.4 What the mechanics are worth

- **To people:** expiry is how a signature stays meaningful. A two-year-old signature from a function
  that has since reorganised is a weak claim. The value is accountability, not tidiness.
- **To the organisation:** the premise and friction clocks break competency traps (Levitt & March), where
  a working-but-inferior rule is never revisited. Recorded ancestors counter the opposite failure,
  re-litigating settled questions.
- **To agents: little, directly.** This is a correction to the first version. Agents respect a status or a
  date they can see, and that is already tested. Everything else in this section acts on the *folder* an
  agent reads, not on the agent. That is the right place for it: an agent should receive decisions that
  are already in good order, not be asked to judge their freshness.

### 7.5 The states, as one picture

```
           sign                    MUST: review date passes
 draft ───────────▶ live ───────────────────────────────────▶ in its signers' queue (still binds, agent sees no change)
   │                 │  ▲                                                │
   │ decline         │  └───────────────────── re-sign ──────────────────┘
   ▼                 │
 rejected/           ├── something it relies on changes, or a newer decision overlaps ──▶ review now
 (with reason)       ├── calls or failed checks pile up ───────────────────────────────▶ review now
                     │                                   review ends in: keep | reword | narrow | supersede | retire
                     ├── superseded ──▶ ancestor of its heir   (authority ended, memory kept, end-reason recorded)
                     ├── retired, no heir ──▶ ended, listed under its scope
                     ├── promoted ────▶ lives in a token, CRD or lint rule (still binds there)
                     └── MAY only: expires date ──▶ ended (signers warned beforehand)
```

Only a signature ends authority, except for a MAY reaching its date. Memory is never ended.

## 8. Decision lineage: every decision carries its ancestors

### 8.1 Concept

Replace "one big archive" with **a chain per question**. Each live decision is the current head of a
lineage: the answers the organisation has given to the same question over time. Ancestors keep their full
records. What travels with the head is one compressed **ancestry line** per ancestor:

```
DEC-0358 · SHOULD — Confirm the closing of an account with one tap on the confirm button of its dialog.
  ← DEC-0301 (MUST, 2025-10 to 2026-09): Ask the customer to type the word CLOSE.
    Relied on: one click closed an account with no dialog. Ended: context changed.
  ← DEC-0290 (SHOULD, 2024-03 to 2025-10): Close an account from the app with one click.
    Relied on: closures happened in branches. Ended: evidence changed.
```

About 30 tokens per ancestor. In the Experiment 2 corpus only 2 of the 50 live decisions had ancestors.

**Precedent in law.** Courts do not delete overruled cases. Citators (KeyCite, Shepard's) label every
case with its *treatment*: overruled, distinguished, limited, questioned. Lawyers read the chain because
the current rule is only fully understood through what it replaced and why.

**Precedent in agent memory.** Zep's Graphiti (Rasmussen et al., 2025) invalidates a contradicted fact
edge by setting `invalid_at` instead of deleting it. The live view is a query, not a deletion.

### 8.2 Four challenges to the first version, and what changed

**1. Who is lineage for?** The first version argued it would change agent behaviour and predicted a large
effect. The pilot (section 5.2, item 7) found no change in what agents built and only a sharper question.
It also found no harm. So:

- lineage is **safe to deliver**: an ended rule shown as ended was never applied (0 of 6 here, 0 of 54 in
  Experiment 2);
- its **value to agents is unproven** and probably small where the live decision already states what it
  relies on;
- its **value to people** is the real case: reviewers, new joiners and anyone about to re-propose an old
  option. That case rests on argument and on the legal precedent, not on data in this repository.

**2. Too many fields, written at the wrong time.** The first version put `valid-in`, `revive-if` and
`lesson` on each ancestor, to be written when it is replaced. Three problems:

- It adds capture cost at the moment people least want to write, and capture cost is the concept's
  biggest risk (Grudin).
- The context is written by the people who just overturned the decision. That is retrospective
  sense-making (Weick): the account will favour the new answer.
- `revive-if` asks the author to predict the future, and in the pilot it was read literally. It named a
  proxy ("a dialog") and every agent satisfied the proxy.

The fix is to **write the premise while the decision is alive**: one optional `relies-on` line at signing
(section 7.2). When the decision ends, its ancestry line already has its context, written by the people
who believed in it. The ancestor then needs one new field, the end-reason.

**3. A chain is not always a chain.** Decisions merge and split, so lineage is a graph. And some decisions
end with **no heir**: a retired rule, an expired MAY (DEC-0332 in the experiment). A chain hung only on
heirs loses them, which recreates the archive nobody reads. So an ended decision with no heir is listed
under its **scope**: a lookup for `flow:send-money` returns the live decisions and, on request, "ended
here: DEC-0332, the launch campaign card, expired 2026-11".

**4. A purpose survives a change of context better than a trigger.** DEC-0301's own reason was "a typed
word proves the customer meant to close the account". That purpose is what should have reached the voice
design, and it is already in the record as `Because`. The ancestry line should therefore carry the
ancestor's **reason**, not a revival rule. Whether a purpose line changes what agents build is the next
thing to test (section 12).

### 8.3 Fields, after the cut

On a live decision, two optional lines:

```yaml
applies-when: the bank replaces the account      # the condition, if the statement has one (section 5.2, item 6)
relies-on: [DEC-0338]                            # what must stay true; an ID, a token, a source, or a phrase
```

On an ended decision, one required line beyond what Experiment 2 already tested (`superseded-by`,
`expires`):

```yaml
end-reason: context-changed    # context-changed | evidence-changed | values-changed | restructured | expired | promoted | mistaken
```

Everything else is derived by the tool: the chain (from `supersedes`), the ancestry line (statement,
dates, `relies-on`, `Because`, `end-reason`), the ended-here list (from scope).

The first version's seven edge types reduce to three that people write:

| Written | Meaning | Replaces |
|---|---|---|
| `supersedes` | Same question, new answer. The old one loses authority | Half of today's `overrides` |
| `narrows` | A live exception inside a live rule. Both are delivered; the narrower wins in its scope | The other half of `overrides` |
| `relies-on` | A premise. If it changes, review | New |

Read formally, `supersedes` and `narrows` are *attacks* in Dung's (1995) argumentation sense, and the set
of decisions that bind a piece of work is a computed extension of the graph. SigDec's conflict order is
the classical one: rank is *lex superior*, `narrows` and scope are *lex specialis*, `supersedes` is
*lex posterior*. This is a way to reason about the design. It is not something a team needs to know.

### 8.4 What lineage buys, restated

1. **Fewer re-proposals** (argued, not tested). The "Not:" line now has its history beside it. This is
   Chesterton's fence with the reason for the fence kept next to it.
2. **Fair review.** An ancestor is judged by what it relied on, not by hindsight. This is the distinction
   between decision quality and outcome quality (Duke), and it is your objection to the usual archive.
3. **Rank inversions explained.** A SHOULD replacing a MUST looks alarming (r019). One line explains it.
4. **Memory with an address.** Walsh and Ungson's organisational memory mostly sits in people and
   culture, which leave. A lineage survives turnover.
5. **A premise check that needs no prediction.** When DEC-0338 is retired, the tool flags DEC-0358 because
   it relies on it, and shows DEC-0358's ancestors beside the flag. The signers decide whether the old
   answer is relevant again. Nobody had to foresee it.

### 8.5 Calls become precedent

Today a designer's call applies "to this work only until the signers confirm". A *confirmed* call should
change the folder: usually by rewording the decision it interpreted, or by a `narrows` exception. Harbor's
archive-payee call ("archiving is reversible, so it removes no data") is a textbook *distinguishing* of
DEC-0004. Once signed, DEC-0004's statement or scope should say so. Unconfirmed calls stay as evidence on
the friction clock.

## 9. Chains executed as a group: delivery, clashes and packs

The idea that decisions should be fetched and applied as a group holds up. The first version's three
mechanisms do not all survive scrutiny.

### 9.1 Delivery: the whole folder first, bundles later

**Challenge.** The first version proposed a scoped bundle per task. Three problems:

- **The saving is small.** At most 6 to 12% of a run (section 5.2, item 1).
- **Scoping adds the risk SigDec exists to remove.** A bundle built from the wrong scope keys silently
  omits a MUST. In Experiment 2 no agent filtered by scope: every run read the whole index. "Delivery by
  scope" was exercised only in the pilot study, with nine decisions.
- **My own bundle sizes were biased.** I chose the scope keys knowing the briefs.

**Revised rule, by folder size:**

| Folder | What the agent gets | Why |
|---|---|---|
| Up to about 100 decisions (≈ 20k tokens with reasons) | **Everything, in one generated file**, strictest first | Smaller than two component guides. Nothing can be missed. No scope judgement needed |
| Beyond that | **Every MUST**, plus SHOULD and MAY by scope, plus a similarity net (section 11.1) | MUSTs are few (16 of 50 here, about 1,800 tokens) and are the ones that must never be missed |

The threshold is an estimate, from the measured 207 tokens per decision with its justification. It should
be tested, not trusted.

**What the one file contains.** Live decisions, strictest first, each with `Because`, `Not`, `Do`,
`applies-when`, and its justification inline or the line "No justification recorded. Do not infer one; say
so." Ancestry lines sit under their head. Known unsettled MUST pairs are listed last. The file's hash goes
in its header, and the agent reports it, so "which decisions did it have" is verifiable. Experiment 1 asked
for exactly this.

**Order matters more than size.** MUST first and the unsettled list last puts the two things that must not
be missed where models attend best (Liu et al.).

### 9.2 Clashes: fix the decisions, and keep a ruling as a stopgap

**Challenge.** The first version added a third record type, the *ruling*: a signed resolution of a
recurring conflict. Three objections:

- **It grows the framework.** A new file type, a new folder, new review dates.
- **Case law accumulates.** Legal systems that rule case by case end up needing codification. A ledger of
  rulings is a second rule set sitting on top of the first.
- **Most clashes are a drafting fault.** Section 5.2 item 6 shows the pattern: DEC-0327 collided with
  DEC-0309 because its statement left out its condition. The fix belongs in DEC-0327.

**Revised mechanism.**

1. **Detect at compile time.** New overlapping pairs go to the blind model read (14 of 14 found, 88%
   precision, section 5.2 item 5). The output is a short list for the signers of both decisions.
2. **Fix by rewording.** In order of preference:
   - add `applies-when` to the over-broad one;
   - split its scope, or add a `narrows` exception;
   - change a rank.

   After the fix there is no conflict left to rule on.
3. **Stopgap only.** Where the signers cannot agree yet, they record a dated note on both decisions
   (`unsettled-with: DEC-0345`, or `yields-to: DEC-0338 in flow:manage-payees`) with a review date. Agents
   receive it. It is a field, not a new record type, and it is meant to disappear.
4. **True deadlocks reach signers first.** The four planted MUST–MUST pairs, and the two the blind read
   added, would have been on a signer's list before any agent ran, instead of under pink overlays in 24
   design files.

**What this is worth.** Agents in V4 already settled same-rank conflicts 98% of the time by reading
reasons. So the gain is not accuracy on this benchmark. It is:

- conflicts settled by the owners of both rules instead of by each agent run;
- less variance between runs;
- fewer "Unresolved" marks on things that are not deadlocks (the over-flagging Experiment 2 reports).

### 9.3 Packs: deferred

A pack was a signed, ordered list of decisions for a recurring flow, compiled into a bundle, a review
checklist and a PRD section. **Challenge:** below about 100 decisions the whole folder is the bundle, so a
pack saves nothing at delivery. It is also a fourth artefact to keep in step with the decisions.

Two parts of the idea are worth keeping, and neither needs a new record:

- **A generated "Decisions this is built on" section** for PRDs and handovers, listing the IDs the agent
  reports having applied. This gives the reverse index (which artefacts depend on which decision) from
  data the agent already produces.
- **One check pass per flow.** The checker walks the applied decisions' `verify` steps in flow order, in
  one read of the design file.

**For delegation.** An orchestrating agent gives every sub-agent the same generated file and its hash.
Sub-agents then cannot disagree about which decisions existed. Conflicts settled in the folder are settled
for all of them.

## 10. Seeding, maintenance, running, delegation and error rate

**Seeding: the largest practical risk (W8).** Proposals, in order of leverage:

1. **Harvest, don't author.** Seed from material that already exists:
   - the current agent file (the skill's audit, section 6);
   - PR review comments that say "we decided…";
   - meeting transcripts and Slack threads where someone says "let's always…";
   - CRDs' ruled-out options.

   An agent drafts `proposed` records with the source quoted. The signer's job shrinks from writing to
   approving, rewording or rejecting. This inverts Grudin's asymmetry: the beneficiary, the agent, does
   the writing.
2. **Conflict-first seeding.** Do not try to write the whole folder. Run the compile-time conflict ledger
   and the brief check on two or three real briefs. Write decisions only where a real conflict or gap
   appears. Experiment 2's 63% baseline (no rules) on same-rank traps says the agent's defaults are often
   fine. Rules earn their place where defaults fail.
3. **Seed lineage cheaply.** When an old rule is found to be already dead, record it as an ended
   decision with its `end-reason` and one line on what it relied on. Do not go looking for more.
4. **The six-week stop rule is right.** Keep it. Add one measure: *calls per decision*. A folder whose
   decisions attract calls is alive.

**Maintenance.**
- The review clocks (section 7.2) replace a bulk annual review with a small queue per function.
- Make **re-signing a one-click action** when no premise moved and no calls were logged. Most reviews
  should be that.
- Track **decision debt**: overdue MUSTs, plus unsettled MUST–MUST pairs, plus `pending`
  justifications. Report it beside design-system health metrics.

**Running.**
- Replace "read `index.json`, filter yourself" with one generated file (or an MCP resource that serves it by
  key), so the agent gets exactly the decisions it needs in one call.
- Expose `scope`, the generated file and `chain` as MCP tools. The MCP resource annotations (`priority`,
  `lastModified`) map naturally onto rank and date.

**Scope (W6, W10).**
- Add **condition keys** for the situations where real conflicts live: `when:joint-account`,
  `when:first-payment-new-payee`. Experiment 2's deadlocks were all conditional.
- Test **scope selection** explicitly. Give the agent only the decisions it chose its own keys for, and score
  misses. This is untested and becomes the main risk at scale.

**Error rate.**
- Mark **no justification recorded** in what the agent reads (S3).
- Move deadlocks to compile time (section 9.2).
- **Narrow the "Unresolved" instruction.** Experiment 2 notes over-flagging driven by the instruction's
  wording. With known deadlocks listed, the instruction can say "mark only the pairs listed as Unsettled".
- **Keep checks out of the generating session.** A separate checker that runs the `verify:` steps of the
  applied decisions on the output catches what the generator missed. That is cheap independence.

## 10b. An organisational and sociological reading

A decision record is also a social object. Four observations shape how it should be introduced.

1. **Signatures move decision rights into the open.** In most product organisations decision rights are
   informal. The loudest function, or whoever wrote the last PRD, effectively decides. Naming a signing
   function per decision is a lightweight form of RAPID or DACI applied rule by rule. Expect friction where
   it formalises a right that was contested. That friction is information: the contested decisions are the
   ones agents most need settled. The review queue grouped by function makes the distribution of decision
   rights visible, which some leaders will welcome and some will not. Introduce it with a sponsor who
   owns the cross-functional outcome, not inside one function.
2. **Who writes and who benefits (Grudin).** Product managers and lawyers make the decisions, designers
   and engineers suffer when they are missing, and now agents consume them. Harvest-first seeding moves
   the writing to the consumer. The signer's cost becomes approval, which matches how those functions
   already work (they review, they do not draft).
3. **Records change behaviour, not only memory.** Once decisions are written and cited by ID, people start
   arguing *with* the record ("DEC-0338 says…") instead of with each other. This is the intended effect and
   also a risk: a record can become a shield ("the decision says so") and suppress the exploration March
   warns about. The friction clock and the premise check are the counterweights. They make challenging a
   decision a normal, logged act, not insubordination.
4. **Just culture for agents and designers.** A designer's call logged against a decision must never read
   as a violation. The call is evidence the decision needs work, and the signer, not the designer, owns the
   gap (Dekker; Elish's moral crumple zone). The same applies to agents: an agent that marks and asks is
   doing the job well, so over-flagging should be tuned by better inputs (conflicts settled in the folder), not by discouraging
   asking.

For a product organisation, the practical consequence is to measure the practice socially as well as
technically:

- calls per decision;
- time from call to signer response;
- share of decisions re-signed without change;
- share of reviews that changed something.

A healthy folder has some of each. A folder where nothing ever changes is a museum, and one where
everything changes is a battleground.

## 11. Further-out ideas

### 11.1 The t-SNE question

**As a store or a primary lookup: no.** t-SNE is a visualisation method. It preserves *local*
neighbourhoods and distorts *global* distances, it is stochastic, and it has no stable mapping for new
points. More generally, any similarity-based retrieval is probabilistic, and a MUST that lands far from a
task's embedding is not fetched. The experiments show that explicit rank and explicit applicability do the
work.

**Challenge to the first version.** It stopped there and assigned embeddings to "maintenance only". That
undersells them in two places.

1. **As a recall net at delivery.** Exact scope lookup has its own failure: the agent picks the wrong
   keys (W10), and that failure is silent. Past the whole-folder threshold, the safe design is layered:
   every MUST always; SHOULD and MAY by scope; then the nearest few decisions by embedding, labelled
   "possibly relevant, not matched by scope". The net can only add decisions, never remove one. Used this
   way, approximate retrieval reduces misses instead of causing them.
2. **As a model of how decisions generalise.** Behind the t-SNE idea is a real alternative to rules:
   *case-based reasoning*. A new situation is settled by its nearest decided cases, not by a matching
   rule. That is how designers work, and how common law works. The trap-by-trap results fit it: agents
   with no rules got 5A1 right from general sense, and a bare rule dragged them off it. The practical form
   of this is not a map. It is **examples**: each decision carries one or two decided cases (the `Do:` and
   `Not:` lines already are), and confirmed calls become further cases. A principles layer (11.2) is the
   same idea made explicit, with named axes instead of learned ones.

**Where a map helps people.**

- **Duplicates at capture:** "this draft resembles DEC-0338".
- **Scope suggestion** for a new decision, from its neighbours' keys.
- **A picture of the folder.** Use UMAP rather than t-SNE: it keeps global structure better and can place
  new points. Colour by signing function, size by rank, and draw **lineage as arrows** from ancestor to
  heir. The map then shows where thinking has moved, where it oscillates, and where nothing has been
  decided at all.

Text similarity is not good enough for conflict triage (TF-IDF found 7 of 14 in its top 16; a model
reading the pairs found 14 of 14). So for that job, read the pairs; do not measure their distance.

Recommendation: **rank and applicability decide; embeddings widen the net and draw the picture.**

### 11.2 A principles layer

Reasons in Experiment 2 often appeal to the same few values:

- protect the person who did not act;
- the customer's instruction is theirs;
- reveal as little as possible.

Recording a handful of **principles**, each signed and ranked, and having reasons cite them
(`because-principle: P-02`) gives a three-level structure: principle → decision → decided case. It lets an
agent generalise to *uncovered* cases, the case Experiment 1 could not test because of the brief leak. It
also gives reviewers a way to spot decisions whose reason cites no principle. This is the design-system
version of a constitution with case law beneath it.

### 11.3 Counterfactual replay

Because runs and decisions are versioned, a proposed decision change can be *replayed*: re-run
the last N briefs with the changed folder and diff the outputs before signing. This is decision testing as
regression testing. It turns "what will this change break?" from opinion into evidence, at the cost of
some agent runs per change. Use it for MUST changes only.

### 11.4 Decision weather

A dashboard of the review clocks across the folder:

- staleness by function;
- premises recently changed;
- calls per decision;
- unsettled pairs;
- lineage churn.

This is the organisational-sociology instrument. It shows where decision-making is healthy (re-signed,
low friction), where it has ossified (old, never challenged, maybe a competency trap) and where it is
contested (high calls, frequent revivals).

### 11.5 Cross-organisation federation

Some decisions are not the team's own: regulation, platform guidelines, accessibility standards. A
**vendored decision** (`source: wcag-2.2#4.1.2`, `signed-by: external`) can sit in the lineage like any
other. When the upstream changes, the premise clock fires on every local decision that `relies-on`
it.

### 11.6 Signatures that verify

Approval through CODEOWNERS is a social signature. For regulated products, the compile step can attach
the approving review's ID and commit hash to each record in the index, making the signature auditable
from the agent's output back to the approval.

## 12. What to test next

The first version proposed one more agent experiment with four versions. Challenged, that is the wrong
first test. It would add precision to the part of SigDec that already has the most evidence, and none to
the part that has none.

### 12.1 First: a field trial (the untested risk)

Six weeks, one real team, one real design system. The unit of evidence is people, not agent runs.

| Question | Measure | Stop signal |
|---|---|---|
| Will people sign? | Decisions accepted, by function; time from draft to signature | Fewer than 10 signed in six weeks |
| Does harvest-first seeding work? | Share of agent-drafted decisions approved, reworded, rejected | Most are rejected as not real decisions |
| Do real folders contain conflicts? | Pairs flagged by the blind read; share the signers confirm | None confirmed: the conflict machinery is solving a rare problem |
| Is it alive? | Calls logged; decisions changed after week 2 | No change after week 2 (the README's own stop rule) |
| What does it cost? | Signer minutes per decision | — |

This also yields what every later experiment lacks: **naturally occurring** conflicts, written by people
who are not the author.

### 12.2 Then: one agent experiment, three questions

Same Harbor materials and scorer, 12 runs × 2 briefs per version.

| Version | What the agent has | Question |
|---|---|---|
| V4 | As Experiment 2: index, reasons, justifications on demand | Baseline |
| V4c | V3 (no reasons) plus `applies-when` on the decisions that have a condition | Do conditions do the work of reasons? |
| V5 | One generated file: everything inline, missing justifications marked | Does simple delivery match V4, and fix S3? |
| V5s | V5 at 300 decisions (250 added distractors), whole file | Where does whole-folder delivery break? |
| V5m | 300 decisions: every MUST, the rest by scope the agent chooses | Does scoping lose decisions? |

**Predictions to pre-register**, with the uncertainty stated:

- **V4c against V4, trap 5.** If conditions carry the effect, V4c reaches at least 80% on 5A1 and 5B1.
  If it stays near V3 (under 30%), reasons do something conditions cannot, and the report's challenge is
  wrong. I put this near even.
- **V5 against V4.** Trap 5 within 5 points; turns down by 10 or more; S3 (missing reason reported) at
  least 18 of 24, from 8.
- **V5s.** Trap 3 and 5 within 10 points of V5. If it drops more, the whole-folder threshold is below 300.
- **V5m against V5s.** At least one planted MUST or SHOULD missed in 10% or more of runs. This is the
  cost of scoping, and it has never been measured.

**Lineage** gets a smaller, cheaper test first, because the pilot lowered the odds: 24 text-only runs of
the voice task, ancestry line with the ancestor's *reason* against no ancestry. Scored on one thing:
whether the design adds a deliberate-intent check beyond a single "yes". Only if that moves is a Figma
arm worth its cost.

Fix Experiment 2's known weaknesses in the same round:

- **one human rater** on a 40–60-item sample;
- **one non-Claude model** as a second generator;
- **traps written by someone other than the author**, ideally taken from the field trial.

## 13. Roadmap, with a complexity budget

SigDec's first promise is that it is small. The first version of this report added seven edge types, eight
end-reasons, five ancestor fields, rulings, packs and a principles layer. That is not small. This version
sets a budget: **at most three new things a person writes**, with everything else derived by the tool.

**What a person writes, in total, after this report:**

| New field | On | Required | Why it earns its place |
|---|---|---|---|
| `applies-when` | A live decision whose statement has a condition | When conditional | An over-broad rule turned a 12-of-12 default into 0–1 of 12 |
| `relies-on` | A live decision | Optional | Feeds the premise clock and gives the future ancestor its context |
| `end-reason` | An ended decision | Yes | Separates "right for then" from "wrong", which is the point of keeping it |

`overrides` splits into `supersedes` and `narrows`. That is a rename, not an addition.

**Order of work:**

| Priority | Item | Effort | Evidence behind it |
|---|---|---|---|
| 1 | Tool and format repairs (section 6.3) | Hours | Measured: the tool rejects the tested format |
| 2 | Mark missing justifications; sign archive moves | Hours | Measured: S3 is 8 of 24; flat files have no draft state |
| 3 | **Field trial** (section 12.1) | Six weeks | Addresses the only untested, concept-ending risk |
| 4 | `applies-when`, and one generated file for delivery | A day | Measured pattern, untested fix |
| 5 | Compile-time blind conflict read, to a signer list | A day | Measured once: 14 of 14, 88% precision |
| 6 | Harvest-first seeding | Weeks | Argued (Grudin); the trial tests it |
| 7 | `relies-on`, `end-reason`, derived ancestry lines, ended-here lists | Days | Argued for people; safe for agents; gain for agents unproven |
| 8 | Review clocks as revised (calendar for MUST and MAY; premise; friction) | Days | Argued from sunset-law experience; untested here |
| 9 | Agent experiment (section 12.2) | About $350 of runs and a rater-day | — |
| Later | Similarity net beyond 100 decisions; UMAP map; principles layer; decision weather | — | Speculative |
| Dropped | Rulings as a record type; packs as a record type; `revive-if`; STALE shown to agents | — | Did not survive challenge |

## 14. Limits of this review

- **The new tests are small.** The blind triage is one session. The lineage pilot is three runs per cell,
  text only, coded by the reviewing model and not blind. Both use the same vendor's models as everything
  else in the repository. They are enough to change a prediction and not enough to settle a question.
- **The trap-by-trap reading (section 5.2, item 6) is post hoc.** It was not pre-registered, and with 12
  runs per cell it describes a pattern. The condition-versus-reason question is a hypothesis.
- **No Figma runs were made.** Delivery, threshold and cost figures are estimates from Experiment 2's logs.
- **The re-analysis inherits every limit of Experiment 2:** one model, synthetic traps by the author, AI
  raters.
- **The value of lineage to people is argued,** from law and organisational memory research. Nothing in
  the repository measures it.
- **Literature.** Items marked "to verify" in `REFERENCES.md` were partly resolved:
  - Gloaguen et al. is arXiv:2602.11988.
  - Buchgeher et al.'s title is "Using Architecture Decision Records in Open Source Projects — An MSR
    Study on GitHub" (IEEE Access 11, 2023). Its figures were taken from secondary summaries.
  - The rubber-stamping claim about sunset laws rests on policy commentary, not a quantified study.
- **This review, and its challenge to itself, were written by Claude models.** A challenge from the same
  source shares that source's blind spots. The field trial and a human reader are the real check.

## 15. References

Beyond `REFERENCES.md`:

- Argyris, C. & Schön, D. (1978). *Organizational Learning: A Theory of Action Perspective*.
- Brand, S. (1999). *The Clock of the Long Now* (pace layers); "Pace Layering", *Journal of Design and
  Science* (2018).
- Buchgeher, G. et al. (2023). "Using Architecture Decision Records in Open Source Projects — An MSR Study
  on GitHub." *IEEE Access* 11: 63725–63740.
- Chesterton, G. K. (1929). *The Thing*, "The Drift from Domesticity".
- Cohen, M., March, J. & Olsen, J. (1972). "A Garbage Can Model of Organizational Choice." *ASQ* 17(1).
- Duke, A. (2018). *Thinking in Bets*.
- Dung, P. M. (1995). "On the acceptability of arguments…" *Artificial Intelligence* 77(2): 321–357.
- Edge, D. et al. (2024). "From Local to Global: A Graph RAG Approach…" arXiv:2404.16130.
- Gloaguen, T. et al. (2026). "Evaluating AGENTS.md: Are Repository-Level Context Files Helpful for Coding
  Agents?" arXiv:2602.11988.
- Kahneman, D., Sibony, O. & Sunstein, C. (2021). *Noise*.
- Legal citators:
  - KeyCite status flags (Thomson Reuters);
  - Shepard's Signal Indicators (LexisNexis).
- Levitt, B. & March, J. (1988). "Organizational Learning." *Annual Review of Sociology* 14.
- Lindblom, C. (1959). "The Science of 'Muddling Through'." *Public Administration Review* 19(2).
- March, J. (1991). "Exploration and Exploitation in Organizational Learning." *Organization Science* 2(1).
- Prakken, H. & Sartor, G. (1996). "A dialectical model of assessing conflicting arguments in legal
  reasoning." *AI and Law* 4.
- Rasmussen, P. et al. (2025). "Zep: A Temporal Knowledge Graph Architecture for Agent Memory."
  arXiv:2501.13956.
- Simon, H. (1955). "A Behavioral Model of Rational Choice." *QJE* 69(1).
- Sunset laws: March, M. (1982), *Review of Policy Research* 1(3); CRS RL31455, "Federal Sunset
  Proposals".
- Walsh, J. & Ungson, G. (1991). "Organizational Memory." *Academy of Management Review* 16(1).
- Weick, K. (1995). *Sensemaking in Organizations*.
- Anthropic prompt-caching documentation (platform.claude.com, cache pricing and minimum lengths).

