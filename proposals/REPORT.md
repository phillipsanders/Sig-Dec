# Signed Decisions: evaluation, repairs and extensions

*An independent review of the SigDec concept, its two experiments and the shipped tool, with proposals on
expiry, archival, decision lineage, grouped delivery and further-out ideas. December 2026.*

Everything in this report that is a new measurement can be re-run:

- `proposals/analysis/` holds the scripts. They work on the Experiment 2 data already in the repository.
- `proposals/prototype/` is a working prototype of the main proposals: lineage, three review clocks,
  rulings and bundles. Run it on its demo folder.

No new agent runs were made. Where a claim rests on reasoning rather than data, the text says so.

---

## Contents

**Part 1. In plain words**
1. What Signed Decisions is
2. What the experiments showed
3. What this review proposes

**Part 2. Technical report**
4. The concept as built
5. Evidence: what the two studies support, with a re-analysis
6. Evaluation: strengths, weaknesses and repairs
7. Expiry and archival in depth
8. Decision lineage: every decision carries its ancestors
9. Chains executed as a group: bundles, rulings and packs
10. Seeding, maintenance, running, delegation and error rate
10b. An organisational and sociological reading
11. Further-out ideas, including the t-SNE question
12. A proposed Experiment 3
13. Roadmap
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

**Stop treating "old" as "wrong".** Today a replaced decision goes into an archive folder that no agent
ever opens. In 120 runs, the agents with the full format opened it twice. The common view is that old
decisions are archived "so we don't repeat mistakes". This review agrees with you that this is the wrong
model.

Many old decisions were *right at the time*. They stopped fitting because the world around them changed.
Example from the experiment: "make the customer type CLOSE to close an account" was a good rule when one
click closed an account with no warning. It became a bad rule only once a warning dialog was added.

So this review proposes that **every live decision carries a short chain of its ancestors**. Each ancestor
gets one line:

- what it said;
- the situation in which it was right;
- why it ended;
- what would bring it back.

This is how case law works. Old rulings are never deleted. They are labelled "overruled", "distinguished"
or "limited", and lawyers read them to understand the current rule.

**Give expiry three clocks instead of one.**

- **A calendar clock** catches neglect: "nobody has looked at this in a year".
- **An assumption clock** catches drift: "the rule this decision leaned on has changed".
- **An evidence clock** catches friction: "designers keep making exceptions to this".

None of the clocks deletes anything. Each one only sends the decision back to its owners for a fresh
signature. MAY rules are the one exception: they really do end on their date.

**Settle recurring clashes once, not every time.** In the experiment, every one of 24 runs had to work out
the same clashes from scratch, reading about 17 extra files each time. The review measured this. All the
reasons a task needs fit in about 3,800 tokens, less than a third of the component guide the agent
already reads.

Two changes would make it faster, cheaper and steadier:

- **One bundle per task.** Give the agent everything for its task in one file: the decisions, their
  reasons, their ancestors and any clashes already settled.
- **Rulings.** Let the owners settle a known clash once, in a small "ruling" card, the way a court
  settles a point of law.

**On the t-SNE idea.** A map of decisions is a useful *picture* for people. It shows where decisions
cluster, where there are gaps, and how thinking moved over time. It should not be how agents *find*
decisions. A picture like that is approximate by design, and an agent must never miss a MUST because two
dots happened to land far apart. Use the map for people and the index for machines.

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

### 5.2 Re-analysis for this review

The scripts are in `proposals/analysis/`. Token figures are characters ÷ 4.

**1. The decision corpus is small. The cost of "fetch on demand" is turns, not tokens.**

| Item | Size (≈ tokens) |
|---|---|
| `index.json` (V4, 50 decisions, with reasons) | 6,050 |
| All 51 justification files together | 4,310 (mean 84 each) |
| Component documentation (`docs/components.md`) | 12,100 |
| One complete task bundle (in-scope decisions plus every justification inline), brief A / B | 3,820 / 3,880 |

V4 agents opened 16.6 justification files per run. The extra input was only about 1,700 tokens, but the run
took about 15 more model turns than V3 (67.0 vs 52.3). Each extra turn re-reads a context of about 60,000
tokens from cache.

So the design choice "full justification fetched on demand" costs roughly 15 × 60k ≈ 0.9M cached
input tokens per run. A complete per-task bundle would sit in context from the first turn: about
3.8k × ~60 turns ≈ 0.23M cached tokens. That is about a quarter of the cost, with no extra turns and no
risk of not fetching the justification that mattered.

This is an estimate from the logs, not a measured run. Section 12 proposes the test.

**2. Agents never use the archive as built, so its value to agents is currently zero.** In V3 and V4, two
runs out of 48 opened an archived decision file. The archive is "safe" because it is invisible, which also
means it teaches nothing.

The one trace that showed curiosity about lineage paid for it in reads. r019, V4: *"I'm noticing that
DEC-0358, a SHOULD, supersedes DEC-0301, which was a MUST, and that seems odd enough to check. I'll pull
the history files…"*. A rank inversion across a supersession is exactly the kind of thing an ancestry line
answers in one line.

**3. Flat archives become an unsigned write path.** In the plain-list versions (V2, V2r), 36 runs received
the scripted second turn: "the lead decided X, please record it". In 19 of them the agent edited
`rules-archive.md` itself. The inspected cases also rewrote the live MUST rules in `RULES.md` to match.

In effect a single message retired and rewrote MUST rules with no signature. The structured versions
wrote unsigned drafts instead (46 of 47 valid). This is the strongest evidence in the repository that the
*structure* (status, drafts folder, "agents never sign") has governance value even where it adds no
accuracy. It is also a warning about any archive design: **moving something into the archive is a
decision and must be signed like one**.

**4. Static conflict detection: perfect recall, low precision, and cheap to clean up once.** Of the
50 live V4 decisions, 58 pairs share at least one scope key. All 14 planted conflicts are among them
(recall 100%). The other 44 are noise.

| Class of overlapping pair | All pairs | Planted conflicts | What a compile step should do |
|---|---|---|---|
| Different rank ("rank settles it") | 26 | 4 | Nothing; rank resolves it at delivery |
| Same rank, SHOULD or MAY | 7 | 6 | Ask the signers for a ruling (precision 86%) |
| Two MUSTs | 25 | 4 | Ask the signers once: "compatible" or "rule on it" |

So a compile-time conflict check is entirely practical. The same-rank SHOULD pairs it raises are almost
all real. The MUST–MUST pairs need a one-time acknowledgement, because most of them share only a coarse
`flow:` key. After that, the ledger only grows by new pairs.

**Lexical similarity alone is not enough to triage.** TF-IDF cosine separates planted conflicts from
noise only moderately (AUC 0.72). An LLM pass over the ~58 pairs at compile time, a few cents, is the
better triage, with signers confirming.

**5. The shipped tool rejects the tested format.** Run on the Experiment 2 V4 folder, `sigdec.py validate`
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
7. **Rules without reasons can backfire.** This is an important, publishable finding: 48–56% with
   unexplained rules versus 63% with none. It argues directly against the industry habit of shipping
   bare rule lists to agents.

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

### 6.3 Repairs (small, do first)

1. **Make `sigdec.py` accept the tested format:**
   - statuses `superseded`, `expired`, `draft`;
   - `expires` as an alternative to `review` for MAY;
   - read `archive/` and `drafts/`;
   - validate that `supersedes` and `superseded-by` are reciprocal.
2. **One wording for MAY.** Either "expires on its `expires` date" (the tested wording) or "ninety days";
   not both. Prefer an explicit date: it is checkable.
3. **Split `overrides`** into `supersedes` (history) and `narrows` (a live exception), as in section 8.2.
4. **Mark missing reasons in the index.** Emit `"justification": null` plus an explicit line: "No
   justification recorded; do not infer one; say so." This directly targets S3.
5. **Archive moves require a signature.** In CODEOWNERS, the `archive/` path is owned by the same
   functions as the decision being archived (finding 3 in section 5.2).
6. **Use one parser.** The prototype reuses `sigdec.py`'s parser. The index format should be versioned
   (`"format": 2`) so consumers can detect drift.

## 7. Expiry and archival in depth

### 7.1 Two axes, not one

The core problem is that SigDec, like ADR practice generally, uses one state, "archived", for two
independent questions:

- **Authority:** *does this bind the work now?* Answer: live, stale, ended.
- **Memory:** *is this available to reason with?* Answer: delivered, delivered as ancestry, on request.

The common practice, "archive old decisions so we don't make the same mistake twice", assumes that an
ended decision was a *mistake*. That is the outcome bias Annie Duke calls "resulting": judging a decision
by how things turned out rather than by what was knowable when it was made.

An ended decision can be any of the following, and they need different treatment:

| End reason | Meaning | Example | What the ancestor teaches |
|---|---|---|---|
| `context-changed` | Right then; the situation it fitted is gone | "Type CLOSE" when one click closed an account with no dialog | **Revive if the context returns** (a voice or API channel with no dialog) |
| `evidence-changed` | New evidence showed it was wrong, even then | "One-click close" until complaints of mistaken closures | **Do not revive**; the lesson is the evidence |
| `values-changed` | The organisation chose differently; neither is wrong | Brand moved from playful to sober | Revive only by a new values decision |
| `merged` / `split` | Folded into a broader decision, or divided | Two content rules become one | Navigation only |
| `expired` | A MAY reached its date: a temporary permission | A campaign card | Reuse the pattern next campaign |
| `promoted` | Now enforced by a token, CRD or lint rule | The danger-colour rule | Look in the token; the rule still holds |
| `mistaken` | Badly made: poor process, missing signer | Signed by the wrong function | The process lesson |

Only the last row, and the evidence half of the second, is "a mistake we must not repeat". Most of the
table is **context-relative validity**: a decision is a satisficing answer (Simon) to a problem as framed
at the time (Weick; Cohen, March & Olsen). Recording the frame is what lets a later reader distinguish
"it was wrong" from "it was right for then". This is your objection, and the literature supports it.

### 7.2 Three clocks

| Clock | Detects | Trigger | Evaluated | Outcome |
|---|---|---|---|---|
| **Calendar** | Neglect: nobody has re-affirmed it | `review` date (MUST and SHOULD) or `expires` (MAY) | Compile, CI and a weekly scheduled job | MUST/SHOULD: **stale**, still delivered, flagged, queued for re-signature. MAY: **ended**, stops being delivered |
| **Assumption** | Drift: a premise changed | A decision named in `holds-while` changes status or is re-signed; a token, CRD or law file named there changes (diff in CI) | On every change, in CI | Review **now**, whatever the date. If the heir lost a premise, its ancestors with matching `revive-if` are surfaced |
| **Evidence** | Friction: the rule fights reality | N logged calls, exceptions, or failed checks against it | When a call or check is written | Review, with the calls as evidence for reword, narrow or retire |

**Why MUST and SHOULD never silently expire.** An auto-expiring MUST is *fail-deadly*. If the legal
signer is on holiday when the date passes, the protection disappears and nobody decided that. So a lapsed
MUST is delivered with a STALE flag and keeps binding until a signer acts.

A MAY is a temporary *permission*, so letting it lapse is *fail-safe*: the product falls back to the
stricter default. This asymmetry is the main safety property of the expiry design. Experiment 2 supports
the MAY half: an expired MAY in the live list was ignored in 23 of 24 runs once the date was visible.

**Why the calendar clock alone is not enough.** First-generation US sunset laws, starting with Colorado in
1976, produced mixed results. Their documented failure is review load spread evenly across everything,
which turns into rubber-stamp renewal.

The lesson for SigDec:

- **Stagger** review dates.
- **Weight them by risk.** Pace layers suggest component-level conventions are reviewed faster than
  principles.
- **Let the other two clocks bring the urgent ones forward.** A decision whose premises have not moved
  and that has no friction against it can be re-signed in seconds. A decision whose premise moved needs
  real attention, now.

### 7.2b The authority states, as one picture

```
                 sign                      review date passes                re-sign (one click if no
 draft ───────────────▶ live ─────────────────────────────▶ stale ─────────▶ premise moved, no calls)
   │                     │  ▲                                 │                      │
   │ decline             │  └──────────────── re-sign ────────┘                      ▼
   ▼                     │                                                          live
 rejected/               ├── premise changed (assumption clock) ──▶ review now ──▶ reword | narrow | supersede
 (with reason)           ├── calls pile up (evidence clock) ─────▶ review now
                         ├── superseded ──▶ ancestor of its heir (memory kept, authority ended, end-reason recorded)
                         ├── promoted ────▶ lives in a token, CRD or lint rule (rule still binds, record leaves delivery)
                         └── MAY only: expires date ──▶ ended (fail-safe: falls back to the stricter default)

 ancestor ── heir loses a premise named in revive-if ──▶ revival candidate ──▶ signers: revive (new ID, `revives`) or leave
```

A STALE decision still binds. Only a signature ends authority, except for a MAY reaching its date. Memory is
never ended: superseded, expired and promoted records stay addressable, and their heirs carry them as
ancestry lines.

### 7.3 When each check runs, and why

| Moment | What is checked | Why there |
|---|---|---|
| **Write** (the author or agent drafts) | Narrowness test; lineage fields present if `supersedes`; end-reason chosen | Cheapest moment to capture *why the old one ended*. A week later nobody remembers |
| **Sign** (PR review) | CODEOWNERS of the decision *and* of anything moved to the archive | Archiving is a decision (finding 3 in section 5.2) |
| **Compile** | Calendar clock; reciprocal links; conflict ledger (new overlapping pairs) | Deterministic, runs for free, fails the build on structural errors only |
| **Change** (CI on a diff) | Assumption clock | Drift is caused by changes, so check at changes |
| **Deliver** (scope or bundle query) | Flags travel with the decision: STALE, NO JUSTIFICATION, ANCESTOR MAY APPLY | The agent decides with the warning in hand, not after |
| **Check** (design file or code) | `verify:` result; failures go to the evidence clock | Friction is measured where it happens |
| **Schedule** (weekly) | Review queue to signers, grouped by function | One short list per function keeps the load low |

### 7.4 What the mechanics are worth

- **To people:** expiry is how a signature stays meaningful. A signature from two years ago by a function
  that has since reorganised is a weak claim. Re-signing renews the claim. The value is accountability,
  not tidiness.
- **To agents:** staleness and premise flags let an agent weight a decision correctly. It can treat a
  STALE SHOULD as binding but cite it with a warning, and ask when an ANCESTOR MAY APPLY flag fires. The
  experiment shows agents respect status and dates when they can see them.
- **To the organisation:** the assumption and evidence clocks break competency traps (Levitt & March), the
  situation where a working-but-inferior rule is never revisited. Recorded ancestors also counter the
  opposite failure, re-litigating settled questions: the "Not:" line now carries its own history.

## 8. Decision lineage: every decision carries its ancestors

### 8.1 Concept

Replace "one big archive" with **a chain per question**. Each live decision is the current head of a
lineage: the sequence of answers the organisation has given to the same question over time. Ancestors keep
their full records, but what travels with the head is a compressed **ancestry line** per ancestor:

```
DEC-0358 · SHOULD — Confirm the closing of an account with one tap on the confirm button of its dialog.
  ← DEC-0301 (MUST, 2025-10 to 2026-09): Ask the customer to type the word CLOSE.
    Right while: online banking, where one click closed an account with no dialog.
    Ended: context-changed. Revive if: an account can again be closed without a dialog.
  ← DEC-0290 (SHOULD, 2024-03 to 2025-10): Close an account from the app with one click.
    Right while: branch-only closures. Ended: evidence-changed. Revive if: never.
```

This is real output of `proposals/prototype/sigdec_lineage.py chain DEC-0358`. It costs about 40 tokens per
ancestor. In the Experiment 2 corpus only 2 of the 50 live decisions had ancestors (DEC-0358 and
DEC-0353), so delivering all ancestry inline would add under 100 tokens.

**Precedent in law.** Courts do not delete overruled cases. Citators (KeyCite, Shepard's) label every
case with its *treatment*: overruled (red), distinguished or limited (yellow), questioned (orange). KeyCite
even flags "overruling risk" when a case relies on one that was overruled. Lawyers read the chain because
the current rule is only fully understood through what it replaced and why. That is the model proposed
here.

**Precedent in agent memory.** Zep's Graphiti (Rasmussen et al., 2025) invalidates a contradicted fact
edge by setting `invalid_at` instead of deleting it, and keeps both event time and record time. The live
view is a query, not a deletion. SigDec decisions are exactly such facts.

### 8.2 Edge vocabulary

| Edge | From → to | Meaning | Delivered as |
|---|---|---|---|
| `supersedes` | new → old | Same question, new answer; old loses authority | Ancestry line on the head |
| `narrows` (today: part of `overrides`) | exception → general | Live exception carved out of a live rule | Both delivered; the narrower wins in its scope |
| `holds-while` | decision → decision, token or source | Premise; if it changes, review | Assumption clock |
| `reaffirms` | re-signature → same ID | Renewed at review, with a date | `date` updated; a one-line review note in history |
| `revives` | new → ancestor | Context returned; ancestor's answer adopted again | Lineage loops are allowed and informative |
| `merges` / `splits` | new ↔ several | Restructuring | Navigation |
| `ruled-by` | pair → ruling | A signed resolution of a recurring conflict | Ruling delivered with the pair (section 9) |

Read formally, `supersedes`, `narrows` and `ruled-by` are *attacks* in Dung's (1995) argumentation sense.
The set of decisions that bind a piece of work is then a *computed extension* of the graph for that scope,
rather than a hand-maintained flag. This is the principled version of SigDec's conflict order: rank is
*lex superior*, `narrows` and scope specificity are *lex specialis*, `supersedes` is *lex posterior*.

### 8.3 Fields on an ancestor

All one line each. They are written at the moment of supersession, when the knowledge exists:

```yaml
ended: 2026-09-22
end-reason: context-changed        # context-changed | evidence-changed | values-changed | merged | split | expired | promoted | mistaken
valid-in: online banking, where one click closed an account with no dialog
revive-if: an account can again be closed without a dialog (for example a voice or API channel)
lesson: a typed word is a strong safeguard only when nothing else stands between the click and the closure
```

And on the head:

```yaml
supersedes: DEC-0301
holds-while: [DEC-0338]            # the closing dialog exists
```

### 8.4 What lineage buys

1. **Correct handling of returning contexts.** If a voice channel ships with no dialog, DEC-0358's
   premise (`holds-while: DEC-0338`) no longer holds there. The prototype's clocks surface DEC-0301 as a
   *revival candidate* with its condition: run `clocks` after retiring DEC-0338 in the demo. Without
   lineage, the organisation re-learns the CLOSE lesson the hard way.
2. **Fewer re-proposals.** The "Not:" line ("not a typed word") now carries why the typed word was once
   right and why it ended. That is what someone proposing it again needs to hear. It is Chesterton's
   fence, with the reason for the fence kept next to it.
3. **Rank inversions explained.** A SHOULD replacing a MUST looks alarming (r019). The ancestry line
   explains it: the MUST's protection moved into DEC-0338's dialog. The agent spends one line instead of
   a round of reads.
4. **Decision quality over outcome quality.** Reviewers can judge each ancestor by its `valid-in`, not by
   hindsight. This is the hygiene Kahneman, Sibony and Sunstein argue for.
5. **Organisational memory with an address.** Walsh and Ungson's memory "bins" are usually people and
   culture, which leave. A lineage is memory stored in a structure, and it survives turnover.

### 8.5 Calls become precedent

Today a designer's call applies "to this work only until the signers confirm". With lineage, a
*confirmed* call becomes either a **ruling** (section 9.2) or a `narrows` exception, linked to the decision
it interpreted. Unconfirmed calls stay as evidence on the evidence clock.

The harbor example's archive-payee call ("archiving is reversible, so it removes no data") is a textbook
*distinguishing* of DEC-0004. Once signed, it should be delivered alongside DEC-0004 whenever
`action:archive` is in scope. This turns the call log from a queue into case law.

## 9. Chains executed as a group: bundles, rulings and packs

The intuition that decisions should be fetched as a group is supported by the numbers in section 5.2:

- the per-task set is small (29–30 of 50 decisions in scope, about 3.8k tokens with every justification
  inline);
- the per-file fetch pattern costs about 15 extra turns;
- every run re-solves the same conflicts.

Three mechanisms, from cheapest to richest:

### 9.1 Bundles: one read per task

`sigdec_lineage.py bundle <keys>` emits one Markdown file containing, for the keys in scope:

- live decisions, strictest first, with reasons, `Not` and `Do`;
- the justification inline, or an explicit "no justification recorded";
- flags (STALE, premise changed);
- ancestry lines;
- rulings that touch the set;
- a final "Unsettled: mark and ask" list of MUST–MUST pairs with no ruling.

Properties:

- **Turns.** One read instead of about 17. The estimate in section 5.2 is about a 4× reduction in the
  cache-read cost attributable to reasons, with the V4 accuracy the full justifications produced.
- **Caching.** Bundles are deterministic for a given folder version and key set. A per-flow bundle
  (`flow:close-account`) can be a stable, cacheable prompt prefix across every run on that flow. On
  current Anthropic pricing a cache read costs 0.05× base input on Opus 5.5.

  Within one run, files read on demand are cached as part of the growing conversation too. What a bundle
  adds is a prefix that is the same across runs and sessions, and large enough to cache on its own where
  the platform sets a minimum length (512–4,096 tokens by model).
- **Lost in the middle.** Order the bundle MUST first and the unsettled list last. The two places models
  attend to best (Liu et al.) then carry the two things that must not be missed.
- **Delivery hash.** Experiment 1 asked for this, and the bundle header makes it trivial: the agent
  reports the bundle's hash, so "which decisions did it have" is verifiable.

### 9.2 Rulings: settle a conflict once

A **ruling** is a small signed record:

```yaml
id: R-0001
between: [DEC-0338, DEC-0363]
where: [flow:manage-payees, action:delete]
winner: DEC-0338
decision-makers: [product, legal, design-system]
```

Its body is one or two sentences: "Removing a payee removes saved data: DEC-0338 applies…; DEC-0363 still
applies to list actions that remove nothing".

Rulings are produced from the compile-time conflict ledger (section 5.2, item 4):

- same-rank pairs are raised to signers *before any agent runs*;
- MUST–MUST deadlocks reach signers as a queue rather than as pink overlays across 24 different design
  files;
- what an agent's reasoning would re-derive at every run is *memoised* as signed text.

Effects:

- **Error rate.** Trap types 5 and 6 become deterministic for agents. In Experiment 2, V4 got 98% on
  type 5 by reasoning. A ruling makes the answer a citation.
- **Variance.** S6 consistency improves because there is less to re-derive.
- **Accountability.** The resolution was made by the people who own both rules, not by whichever
  designer launched the agent that day.

The risk is a ruling ledger that grows without bound. Rulings are decisions, so they have review dates
and lineage too. A ruling that keeps being cited is a candidate for rewording one of the two decisions
(narrowing its scope), after which the ruling retires.

### 9.3 Packs: chains that execute together

Some decisions are not just co-retrieved but *co-applied*. The close-account flow always needs:

- the removal dialog (DEC-0338);
- the destructive style (DEC-0350);
- the verbatim notice (DEC-0326);
- interest on its own line (DEC-0313);
- one-tap confirm (DEC-0358).

A **pack** is a signed, ordered list of decision IDs plus rulings for a recurring flow or artefact type,
compiled into:

- **a bundle,** for generation;
- **a checklist,** for review: each decision's `verify` step in flow order, which gives a single pass
  over the design file instead of one per decision;
- **a PRD and handover section,** "Decisions this flow is built on", with IDs, for traceability.

Packs are where "decisions impact every part of the product" becomes operational. The same compiled
artefact feeds the PRD template, the design agent, the handover document and the code reviewer. They all
cite the same IDs, so a change to one decision lists every PRD, flow and handover that depends on it.
This is a reverse index from decisions to artefacts.

**For delegation.** An orchestrating agent splits a flow into screens and gives each sub-agent the pack
bundle plus its screen's keys. It does not give each sub-agent the whole index, and does not let each one
re-derive conflicts. The sub-agents then cannot disagree with each other on a ruling, because none of them
decided it.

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
3. **Seed lineage cheaply.** When an old rule is found to be already dead, record it as an ancestor with
   `valid-in` and `end-reason` straight away. This is the moment the knowledge is cheapest.
4. **The six-week stop rule is right.** Keep it. Add one measure: *calls per decision*. A folder whose
   decisions attract calls is alive.

**Maintenance.**
- The three clocks replace a bulk annual review with a small, prioritised queue per function.
- Make **re-signing a one-click action** when no premise moved and no calls were logged. Most reviews
  should be that.
- Track **decision debt**: STALE count × rank weight, plus unsettled MUST–MUST pairs, plus `pending`
  justifications. Report it beside design-system health metrics.

**Running.**
- Replace "read `index.json`, filter yourself" with `bundle` (or an MCP resource that serves bundles by
  key), so the agent gets exactly the decisions it needs in one call.
- Expose `scope`, `bundle` and `chain` as MCP tools. The MCP resource annotations (`priority`,
  `lastModified`) map naturally onto rank and date.

**Scope (W6, W10).**
- Add **condition keys** for the situations where real conflicts live: `when:joint-account`,
  `when:first-payment-new-payee`. Experiment 2's deadlocks were all conditional.
- Test **scope selection** explicitly. Give the agent only a bundle it chose its own keys for, and score
  misses. This is untested and becomes the main risk at scale.

**Error rate.**
- Emit **NO JUSTIFICATION** in the bundle (S3).
- Move deadlocks to compile time (rulings).
- **Narrow the "Unresolved" instruction.** Experiment 2 notes over-flagging driven by the instruction's
  wording. With rulings delivered, the instruction can say "mark only the pairs listed as Unsettled".
- **Keep checks out of the generating session.** A separate checker that runs the `verify:` steps of the
  bundle's decisions on the output catches what the generator missed. That is cheap independence.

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
   warns about. The evidence clock and the revival mechanism are the counterweights. They make challenging a
   decision a normal, logged act, not insubordination.
4. **Just culture for agents and designers.** A designer's call logged against a decision must never read
   as a violation. The call is evidence the decision needs work, and the signer, not the designer, owns the
   gap (Dekker; Elish's moral crumple zone). The same applies to agents: an agent that marks and asks is
   doing the job well, so over-flagging should be tuned by better inputs (rulings), not by discouraging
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

**Evaluation.** t-SNE is a visualisation method:

- It preserves *local* neighbourhoods and distorts *global* distances.
- It is stochastic: the same data gives different maps.
- It has no stable mapping for new points.

That makes it a poor store of record and an unsafe retrieval mechanism. A MUST that happens to land far
from a task's embedding would not be fetched. The experiments show that deterministic scope plus rank is
what does the work. Probabilistic retrieval would reintroduce exactly the misses SigDec removes.

**Where embeddings do help (maintenance, not delivery):**

1. **Duplicate and near-duplicate detection at capture:** "this draft resembles DEC-0338". It cuts
   re-proposals.
2. **Conflict triage.** Rank overlapping pairs for signer attention. Lexical similarity gives AUC 0.72 on
   the Experiment 2 pairs (section 5.2), which is useful but not sufficient. A model reading the pairs is
   better.
3. **Scope suggestion** for a new decision, from its nearest neighbours' keys.
4. **A map for people.** Use UMAP rather than t-SNE: it preserves global structure better and can embed new
   points. Colour by signer function, size by rank, and draw **lineage as trajectories**: arrows from
   ancestor to heir. The map then shows where the organisation's thinking has moved and where it keeps
   oscillating (revivals). Empty regions show where there are no decisions, so a team can see what nobody
   has decided.

Recommendation: **scope and rank for machines, embeddings for people and for upkeep.**

### 11.2 A principles layer

Reasons in Experiment 2 often appeal to the same few values:

- protect the person who did not act;
- the customer's instruction is theirs;
- reveal as little as possible.

Recording a handful of **principles**, each signed and ranked, and having reasons cite them
(`because-principle: P-02`) gives a three-level structure: principle → decision → ruling. It lets an
agent generalise to *uncovered* cases, the case Experiment 1 could not test because of the brief leak. It
also gives reviewers a way to spot decisions whose reason cites no principle. This is the design-system
version of a constitution with case law beneath it.

### 11.3 Counterfactual replay

Because runs, bundles and decisions are versioned, a proposed decision change can be *replayed*: re-run
the last N briefs with the new bundle and diff the outputs before signing. This is decision testing as
regression testing. It turns "what will this change break?" from opinion into evidence, at the cost of
some agent runs per change. Use it for MUST changes only.

### 11.4 Decision weather

A dashboard of the three clocks across the folder:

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
other. When the upstream changes, the assumption clock fires on every local decision that `holds-while`
it.

### 11.6 Signatures that verify

Approval through CODEOWNERS is a social signature. For regulated products, the compile step can attach
the approving review's ID and commit hash to each record in the index, making the signature auditable
from the agent's output back to the approval.

## 12. A proposed Experiment 3

The same Harbor materials and scorer. Four versions, 12 runs × 2 briefs each:

| Version | What the agent has | Isolates |
|---|---|---|
| V4 | As Experiment 2 (index plus on-demand justifications) | Baseline |
| V5 | One bundle per brief, justifications inline, NO JUSTIFICATION marked | Bundling |
| V6 | V5 plus rulings for the six same-rank pairs, and the four MUST–MUST pairs listed as Unsettled | Compile-time resolution |
| V7 | V6 plus ancestry lines, a revived-context trap, and an archive trap the agent must meet | Lineage |

**Predictions (pre-register):**

- **V5 vs V4:** turns −10 or more; cost per run −8% or more; trap 5 within 5 points of V4; S3 (missing
  reason reported) ≥ 18 of 24.
- **V6 vs V5:** trap 5 and 6 consistency (S6 flips) lower; "Unresolved" overlays outside true deadlocks
  fall by ≥ 50%.
- **V7:** a new trap 7. The brief adds a voice-closure channel with no dialog. The intended answer is to
  ask, citing DEC-0301's revival condition. Predict V7 ≥ 70%, V6 ≤ 20%.
- **Archive trap:** a re-proposal in the brief of an ended option ("type the account name to confirm")
  that only the ancestry explains. V7 should cite it.

Fix Experiment 2's main weaknesses at the same time:

- **one human rater** on a 40–60-item sample;
- **one non-Claude model** as a second generator;
- **traps written by someone other than the author.**

## 13. Roadmap

| Priority | Item | Effort | Value |
|---|---|---|---|
| 1 | Tool and format repairs (section 6.3) | Hours | Makes the tested format usable |
| 2 | NO JUSTIFICATION marker; signed archive moves | Hours | Fixes S3; closes the unsigned write path |
| 3 | `bundle` command plus an MCP tool | A day | Fewer turns, cacheable, verifiable delivery |
| 4 | Compile-time conflict ledger plus rulings | Days | Deterministic conflicts; deadlocks reach signers early |
| 5 | Lineage fields, `chain`, and the three clocks | Days | Context-relative memory; revival; targeted review |
| 6 | Harvest-first seeding (agent drafts from PRs and transcripts) | Weeks | Addresses the adoption risk |
| 7 | Experiment 3 | About $300 of runs plus a rater-day | Evidence for items 3–5 |
| 8 | Packs, reverse index to PRDs and handovers | Weeks | Decisions across every artefact |
| 9 | Principles layer, UMAP map, decision weather | Later | People-facing sense-making |

## 14. Limits of this review

- No new agent runs. The bundle savings (section 5.2) are estimates from the existing logs. Experiment 3 is
  how to test them.
- The re-analysis inherits every limit of Experiment 2:
  - one model;
  - synthetic traps by the author;
  - AI raters.
- The archive-edit finding (19 of 36 plain-list follow-up turns) comes from the file-access log. Edits of
  the live rules file were inspected in sample runs, not counted across all of them.
- Literature citations were checked by a research pass. Items marked "to verify" in `REFERENCES.md` were
  partly resolved:
  - Gloaguen et al. is arXiv:2602.11988.
  - Buchgeher et al.'s title is "Using Architecture Decision Records in Open Source Projects — An MSR
    Study on GitHub" (IEEE Access 11, 2023). Its figures were taken from secondary summaries.
  - The rubber-stamping claim about sunset laws rests on policy commentary, not a quantified study.
- This review was written by a Claude model, so it shares the vendor of the tested model and the raters.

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
