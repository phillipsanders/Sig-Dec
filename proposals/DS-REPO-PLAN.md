# Design system consultancy repo plan, with SigDec

A handover document, so this work can carry on in a new conversation. It records the repo plan we settled on, the reasons behind it, the technical detail, what is built and what is only designed, and the open questions.

Status: **a plan, not yet built**, except where section 12 says "built".

---

## 0. How to use this document

- Sections 1–2 give the background: what SigDec is, and how you work as a consultant.
- Sections 3–4 give the architecture: four repos, the full folder trees, the record formats and the decision lifecycle (§4.8).
- Sections 5–8 explain how it runs: the human touchpoints, the skills, the automation and drift.
- Sections 9–11 cover regulations, handover and testing.
- Sections 12–16 give the build status, the scores, the risks, the choices already made, and a prompt for starting the next conversation.

---

## 1. Background: SigDec in brief

**SigDec (Signed Decisions)** is a folder of short, signed, ranked, scoped product and design decisions that AI agents read before they work. Each decision is one Markdown file with YAML frontmatter.

**Vocabulary.** Product calls sit on two axes:

- **Who holds it:**
  - one person: choice, habit, preference, judgement;
  - a group: convention, agreement, consensus, norm, precedent;
  - an authority: decision, rule, exception;
  - above or outside: principle, strategy, constraint (including law and the contract).
- **How firm it is:** MUST, SHOULD or MAY. Firmness is a separate axis from authority.

Some working definitions:

- A **proposal** is a draft nobody has reviewed yet, whether written by the AI or by a person.
- A **decision at one level is a constraint for the level below.** The AI always sits one level below the person it works for: it works within the decisions and proposes upwards.

**The funnel.** Measured on one real project over one week, partly counted by a model:

- **choices:** hundreds a day, which stay in the work and are never recorded;
- **judgements:** about 9 a day, logged as calls when they matter;
- **decisions:** about 2 a day, signed and with a reason.

Only about 2 corrections a week would recur. That is why a decision is born from a **repeated** correction, not from the first one.

**Evidence from controlled studies (Harbor example), without SigDec → with it:**

| Measure | Without | With |
|---|---|---|
| Planted clashes between rules caught | none | all |
| Rules followed at the right firmness | 77% | 100% |
| Answers that gave their reasons | 48% | 98% |
| Asked when it should have asked | 58% | 98% |
| Extra cost per run | | 6–12% |

**Not yet tested:**

- the cold-start case: a fresh session, months into a project;
- automatic capture of judgements;
- the drift loop;
- the solo case.

**The value, reframed:** continuity. Every new AI session, every new hire, and the client after the consultant leaves all start from what was already settled, instead of from zero.

**Crawford and Ostrom (ADICO):** SigDec records cover attributes, aim, conditions and deontic, which is a norm. The missing "or else" (O) comes from automated checks in CI. Those checks are what make a MUST a rule.

---

## 2. Operating model for a consultant

These points come from your own constraints.

- **You make about 95% of the decisions.** Clients won't sign pull requests; the method is too new to them. They decide in meetings, and you (or the AI) record those decisions with a link to the meeting.
- **Your authority comes from the contract** (`engagement/mission.md` and `obligations.md`), not from CODEOWNERS.
- **Each decision records where it came from:** `decided-by` (consultant or client), `decided-in` (the meeting file), `authority` (an OBL id) and `ratified` (true or false).
- **At handover** you generate a **seed repo** holding only the final decisions. The client ratifies the **MUSTs only**, in one session. SHOULDs and MAYs carry over with review dates spread across the first six months. From then on the client signs through CODEOWNERS.
- **SigDec is open source.** The client keeps the SigDec skill and tool. Your kit (templates, playbooks, regulations library, eval runners) stays proprietary.
- **Designers with small AI allowances never have to open an AI tool.** They receive at most a one-click question as a Figma comment or a Slack message. Automated runs use your budget or CI's.
- **A heavier repo is acceptable,** provided nobody has to read the files routinely (see section 5).

---

## 3. The architecture: four repos

| Repo | Owner | Purpose |
|---|---|---|
| 1. `<client>-ds` (engagement repo) | Client, during the engagement | The working repo: contract, decisions, sync, packages or pointers, docs |
| 2. `<client>-ds-decisions` (seed repo) | Client, after handover | The smallest set that keeps the system alive |
| 3. `ds-consultant-kit` | You | Template, plugin skills and agents, drift exporters, eval runners, regulations library, playbooks |
| 4. `sig-dec` | Open source | The spec, the skill family, the tool, schemas, examples, public evals |

A fifth, `publications/`, is personal and optional, and stays **outside** every client repo.

### 3.1 Engagement repo (client-owned during the engagement)

```text
<client>-ds/
├── CLAUDE.md                          # Lean map (<150 lines): where things are, pointer to sync/truth.yaml, commands,
│                                      #   + generated block: always-on MUSTs and how to look up the rest
├── README.md                          # For humans: what this is, who decides during the engagement, how to contribute
├── CONTRIBUTING.md                    # How product teams propose a component or change (→ decisions/proposals/)
├── CHANGELOG.md                       # Generated from changesets
├── package.json                       # lint, test, eval, verify:fast, decisions:*, drift:*, engagement:*, release, handover
├── .gitignore                         # .artifacts/, scripts/tmp/, workspace/scratchpads/, regulations/sources/ if licensed
├── .mcp.json                          # Figma, Confluence, Slack, issue tracker connectors; no secrets
├── .changeset/                        # Pending release notes
│
├── .claude/
│   ├── settings.json                  # Permissions, deny rules (no edits to amendments/, decisions/ended/, sync/ snapshots),
│   │                                  #   hooks (SessionStart, PostToolUse, PreCompact, Stop) → see §7
│   ├── skills/
│   │   ├── sig-dec/ …                 # OPEN SOURCE family, pinned version (see §6)
│   │   └── …                          # From the kit, pinned: scope-check, token-audit, brief-check, regulation-check
│   └── agents/                        # From the kit: scope-guard, decision-reviewer, a11y-reviewer, ai-readiness
├── .github/
│   ├── workflows/
│   │   ├── verify.yml                 # Every PR: verify:fast, decisions validate, compile --check, decision checks
│   │   ├── drift-nightly.yml          # Snapshot Figma + code → classify → questions → bot PRs (also on Figma publish webhook)
│   │   ├── weekly-decisions.yml       # Judgements → proposals → digest (one issue/message)
│   │   ├── apply-answers.yml          # Digest replies → write DEC files → compile
│   │   ├── meetings.yml               # On push to docs/meetings/** → sig-dec-meeting
│   │   └── release.yml                # Changesets → versions, CHANGELOG, migrations check
│   └── pull_request_template.md       # Which decisions apply? New proposal? Scope impact (OBL)?
├── .artifacts/                        # gitignored: eval runs, traces, shadow-mode logs, coverage
│
├── regulations/                       # LEVEL 0 · the law (signed by nobody in the room)
│   ├── README.md                      # "Orientation only, not legal advice. The official text prevails."
│   ├── eaa.md                         # European Accessibility Act, Directive (EU) 2019/882
│   ├── en-301-549.md                  # The standard the EAA relies on → WCAG
│   ├── wcag-2.2.md                    # Testable success criteria
│   ├── gdpr.md                        # UI-relevant articles only (consent, Art. 25, data minimisation)
│   ├── dsa-dark-patterns.md           # Digital Services Act Art. 25
│   ├── ai-act-transparency.md         # AI Act Art. 50 (if AI components exist)
│   ├── national/                      # RGAA (FR), BFSG (DE)…, only the markets this client needs
│   └── sources/                       # Optional full texts; never loaded by default; opened only to quote an article
│
├── engagement/                        # LEVEL 1 · the contract (source of the consultant's authority)
│   ├── README.md                      # "Working summary. The signed contract prevails." Where originals live
│   ├── mission.md                     # Aim, in scope, out of scope, deliverables + acceptance criteria, decision mandate
│   ├── obligations.md                 # OBL-nn, one quotable line each, with clause reference
│   ├── applicable-law.md              # Which REG apply, which markets; confirmed by the client (a meeting link is enough)
│   ├── kpis.md                        # Metric, baseline, target, source, measured by, cadence; or "None contracted"
│   ├── okrs.md                        # Client OKRs the mission serves; or "None"
│   ├── timeline.md                    # Milestones, freezes, client dependencies
│   ├── stakeholders.md                # People, roles, who attends which decision meetings; future signers
│   ├── raid.md                        # Risks, assumptions, issues, dependencies
│   └── amendments/YYYY-MM-DD-slug.md  # Change orders; never edited
│
├── decisions/                         # LEVEL 2 · the design system's rules (SigDec)
│   ├── README.md                      # Ranks, scope keys, provenance fields, exceptions, how to change a rule
│   ├── DEC-NNNN.md                    # One rule (format in §4.1)
│   ├── index.json                     # Generated by `sigdec compile`; what the AI looks up
│   ├── scopes.txt                     # Allowed keys: token:*, component:*, platform:*, flow:*, action:*, content:*, state:*
│   ├── proposals/                     # Drafts awaiting acceptance (from corrections, meetings, contributions, drift answers)
│   ├── calls/                         # One-off judgements when a decision is unclear; apply to that work only
│   ├── drift/                         # Open drift items: change, rule touched, question, recipient, answer, outcome
│   └── ended/                         # Superseded or retired, with end-reason and superseded-by
├── history/                           # The long "why" behind each decision (replaces the old ADR context)
├── checks/                            # How each decision is verified → package tests, eval rubrics, drift rules
│
├── sync/                              # Figma and code made comparable as git history
│   ├── README.md                      # What is exported, from which files, how, known limits (plan, attribution)
│   ├── truth.yaml                     # Who wins per layer (see §4.6)
│   ├── figma/
│   │   ├── variables.json             # Normalised, stable ordering so diffs are readable
│   │   ├── components.json            # Sets, props, variants, bound variables (phase 2)
│   │   └── meta.json                  # File versions covered, exported at, exporter used
│   └── code/
│       ├── tokens.json                # From tokens/source (or the client's repo)
│       └── components.json            # From component manifests
│
├── packages/                          # OPTIONAL · only if the code lives here; otherwise docs/registry/repos.yaml
│   ├── tokens/
│   │   ├── CLAUDE.md                  # Technical conventions only (product rules live in decisions/)
│   │   ├── source/                    # Edit target for the layers where truth.yaml says "code"
│   │   ├── targets/{json,xml,swift}/  # Generated
│   │   ├── tests/                     # Schema, contrast, naming collisions
│   │   └── package.json
│   ├── components/
│   │   ├── CLAUDE.md
│   │   ├── shared/                    # Specs, prop contracts, token maps, a11y notes (keyboard, screen reader)
│   │   ├── code/                      # Implementation + unit tests
│   │   ├── storybook/                 # Stories, MDX, interaction, visual, axe tests
│   │   ├── figma/                     # Code Connect, sync manifests
│   │   └── package.json
│   └── ai-readiness/
│       ├── schemas/                   # Component/prop/slot manifests for agents
│       ├── evals/
│       │   ├── datasets/              # Design system tasks + sig-dec mode tests; synthetic or approved data only
│       │   ├── rubrics/               # Follows decisions, cites correctly, trigger accuracy, nag rate, proposal precision
│       │   └── results.md             # Score history with model and date
│       └── package.json               # Runners come from the kit
│
├── docs/
│   ├── CLAUDE.md                      # Conventions, retention rules, index update rules
│   ├── glossary.md                    # Client vocabulary, including what "the MVP" means
│   ├── consumers.yaml                 # Teams × versions → adoption KPI (generated by a dependency scan)
│   ├── migrations/                    # Upgrade guides per breaking release
│   ├── meetings/YYYY-MM-DD-topic.md   # Summary, decisions-made, decisions-proposed, decisions-cited, actions
│   │                                  #   (the transcript stays at its source and is linked in sources.yaml)
│   ├── worklog/
│   │   ├── YYYY-MM-DD.md              # Written by the capture skill: work, corrections, handoff
│   │   └── YYYY-MM.md                 # Monthly roll-up by script; dailies move to archive/
│   ├── roadmap/                       # References engagement/timeline.md
│   ├── scorecards/                    # Release, readiness, KPI progress, SigDec health (see §11)
│   ├── presentations/                 # This engagement only
│   └── registry/
│       ├── sources.yaml               # Each source: owner, access, confidentiality (quote / summarise / point only)
│       └── repos.yaml                 # Client code repos governed from here
│
├── scripts/
│   ├── decisions/                     # Thin wrappers over the sigdec tool: validate, compile, review, apply-answer, audit
│   ├── drift/                         # export-figma, export-code, normalise, diff, notify, open-bot-pr
│   ├── engagement/                    # scope-check, timeline drift, stale regulations (last-checked > 6 months)
│   ├── tokens/  readiness/  docs/     # Existing + link check, frontmatter lint, retention enforcement
│   └── tmp/                           # gitignored
│
├── workspace/
│   ├── scratchpads/                   # gitignored
│   └── active/                        # WIP with owner and date; promote or delete within 14 days (a script flags it)
│
├── handover/                          # Generated at the end by sig-dec-seed
│   ├── ratification-pack.md           # MUSTs only, grouped, each with provenance and reason: the agenda for one session
│   ├── change-a-rule.md               # One page for the client
│   └── seed/                          # → becomes repo 2
│
└── archive/                           # Read-only: old ADRs + DEC mapping, superseded versions, rolled-up worklogs
```

**Removed from your original template:**

- `docs/adr/` was replaced by `decisions/` plus `history/` and moved to `archive/adr/`.
- `docs/publications/` moved out of client repos.
- `docs/readiness/` was renamed `docs/scorecards/`, to avoid confusion with `packages/ai-readiness/`.
- `citations.md` was dropped as low value with no automation (restore it if needed).

### 3.2 Seed repo (client-owned after handover)

```text
<client>-ds-decisions/
├── README.md                          # What this is; how to look up, propose, change a rule
├── CLAUDE.md                          # Generated decisions block + pointer to decisions/
├── CODEOWNERS                         # Generated from stakeholders: now the client signs
├── .claude/skills/sig-dec/            # Open source, pinned
├── .github/workflows/
│   ├── verify.yml                     # validate, compile --check
│   ├── drift-nightly.yml              # Kept if the client keeps the Figma export
│   └── weekly-decisions.yml           # Digest goes to the client's design system lead
├── regulations/                       # Only the REG files that apply, last-checked dates intact
├── decisions/
│   ├── DEC-NNNN.md                    # Final accepted set; provenance kept; MUSTs ratified; reviews staggered over 6 months
│   ├── index.json  scopes.txt
│   ├── proposals/  calls/  drift/     # Empty, ready
│   └── ended/                         # Empty: engagement history is not carried over
├── history/                           # Reasons for the decisions that remain
├── checks/
└── sync/truth.yaml                    # Plus exporters, if kept
```

### 3.3 Consultant kit (yours)

```text
ds-consultant-kit/
├── README.md                          # What it installs, versioning, licence terms for clients
├── template/                          # Skeleton of repo 1, with empty engagement/ and starter proposals
├── scripts/new-engagement             # Creates a client repo, picks regulations, installs sig-dec + kit at pinned versions
├── plugin/
│   ├── skills/                        # engagement-setup, scope-check, regulation-check, adr-migration, token-audit,
│   │                                  #   brief-check, sig-dec-eval
│   └── agents/                        # scope-guard, decision-reviewer, a11y-reviewer, ai-readiness
├── drift/                             # Figma exporters (REST, plugin, Tokens Studio, MCP), normaliser, classifier
├── evals/
│   ├── runners/                       # Deterministic and LLM-as-judge
│   └── sig-dec-suite/                 # Shadow-mode logger + marking sheet; baseline datasets (Harbor, synthetic)
├── regulations-library/               # Master REG files, lawyer-reviewed once, refreshed twice a year
├── starter-decisions/                 # Common proposals (WCAG AA, one token source…) to accept or reject
└── playbooks/                         # Kickoff, ADR → DEC migration, shadow mode, ratification session, handover
```

### 3.4 SigDec (open source)

```text
sig-dec/
├── LICENSE                            # Apache 2.0 or MIT
├── README.md  SPEC.md                 # Record format, ranks, scope, provenance, call and drift item formats
├── skills/                            # sig-dec, sig-dec-capture, sig-dec-meeting, sig-dec-drift, sig-dec-review, sig-dec-seed
├── tool/sigdec.py                     # Standard library only
├── schemas/                           # JSON schemas: DEC, call, drift item, truth.yaml
├── examples/harbor/
└── evals/                             # Public test suite for the skills
```

### 3.5 How authority flows

```text
regulations/ ─► engagement/ ─► decisions/ ─► work (Figma · code · client repos) ─► the AI
   (law)         (contract)     (rules)                                          (works within, proposes up)

          ▲ proposals come up from: corrections · meetings · contributions · drift answers · calls
```

Every link can be checked:

- a decision's `relies-on` names a REG or OBL id;
- its `verify` names a check;
- the check is a test run in CI, which supplies the "or else".

---

## 4. Record formats

### 4.1 Decision (`decisions/DEC-NNNN.md`)

Fields that **exist today** in the sigdec tool:
`id, status, rank, reader, always, scope, decision-makers, date, review, justification, verify`.

Fields **proposed** in this plan, not yet in the tool:
`decided-by, decided-in, authority, ratified, relies-on, end-reason, superseded-by`.

```yaml
---
id: DEC-0031
status: accepted              # proposed | accepted | overdue | lapsed | ended   (overdue, lapsed proposed; see §4.8)
rank: MUST                    # MUST | SHOULD | MAY
always: false                 # true → copied into the CLAUDE.md block for every session
scope: [action:transfer, state:confirmation]
decided-by: consultant        # consultant | client        (proposed)
decided-in: docs/meetings/2027-01-14-tokens.md              # required if decided-by: client (proposed)
authority: OBL-02             # the contract clause that allows this decision (proposed)
ratified: false               # true after a client meeting or the handover session (proposed)
relies-on: [REG-EAA-01, OBL-07]                              # (proposed)
decision-makers: [product, legal]   # after handover: the signing roles
date: 2027-01-14
review: 2027-06               # tie review dates to timeline milestones
justification: history/confirmations.md
verify: confirm-shows-amount  # → checks/
---
A confirmation that moves money MUST show the amount.
Because people confirm what they see.
Not: a generic "Are you sure?".
Do: "Send €450 to J. Martin?"
```

Example of a real, existing record (Harbor, DEC-0004):

```yaml
id: DEC-0004
status: accepted
rank: MUST
reader: product
always: true
scope: [action:delete, action:transfer, state:destructive]
decision-makers: [product, legal]
date: 2026-09-14
review: 2027-09
justification: history/destructive-actions.md
verify: confirm-before-destructive
```
> Any action that removes data or moves money MUST confirm first. Because in shared accounts the harm falls on the person who did not act. Not: immediate action with an undo message. Do: a dialog that names the consequence.

**Resolution rule:** when decisions clash, the stricter rank wins (MUST over SHOULD over MAY), and the clash is flagged for a person. If two MUSTs conflict, the AI stops and names both signers.

### 4.2 Call (`decisions/calls/YYYY-MM-DD-slug.md`)

```yaml
---
decision: DEC-0004
date: 2026-11-15
work: Manage payees, archive action
flagged-to: [product, legal]
status: awaiting review
---
Conflict: DEC-0004 doesn't say whether archiving removes data; DEC-0012 says table row actions are immediate with undo.
Call (designer): no dialog; an undo message.
Why: an archived payee can be restored, so nothing is removed.
Applied to this work only, until the signers confirm, reword or overrule it.
```

### 4.3 Obligation (`engagement/obligations.md`)

```text
OBL-02  The consultant decides design system rules within the mission scope.          (SOW §1.4)
OBL-03  Tokens delivered for web, Android and iOS from one source.                    (SOW §2.1)
OBL-07  Accessibility: WCAG 2.2 AA for all core components.                           (SOW §4.3)
```

Frontmatter for `engagement/mission.md`:

```yaml
client: <client>
contract-ref: SOW-2027-014     # pointer to the original, not the original
start: 2027-01-12
end: 2027-06-30
signed-by: [client sponsor role, consultant]
status: active                 # active | amended | closed
```

### 4.4 Regulation (`regulations/*.md`)

```yaml
id: REG-EAA
title: European Accessibility Act
official: Directive (EU) 2019/882, CELEX 32019L0882
applies-from: 2025-06-28
applies-to: listed products and services; micro-enterprise service providers exempt
relies-on-standard: EN 301 549 (→ WCAG 2.1 AA today; watch for a move to 2.2)
last-checked: 2026-12-31
```

The body then lists obligations relevant to a design system, one id each:

```text
REG-EAA-01  Perceivable, operable, understandable, robust (Annex I) → via EN 301 549 / WCAG AA
REG-EAA-02  Accessibility statement required for services → a doc template, not a component
```

### 4.5 Drift item (`decisions/drift/YYYY-MM-DD-slug.md`)

```yaml
---
detected: 2027-02-03
source: figma                  # figma | code | figma-vs-code
change: "Button/Primary fill: color.action.primary → brand.red"
class: contradicts             # untouched | touches | contradicts
decision: DEC-0043
asked: designer (Figma comment on Button/Primary)   # or file owner if the author is unknown
answer: null                   # one-off | new-rule | mistake
outcome: null                  # call | proposal | fix | escalated-to-queue
---
```

### 4.6 Truth table (`sync/truth.yaml`)

```yaml
primitives:  code     # pushed to Figma; Figma edits are reported as drift
semantic:    figma    # designers author them; a bot PR updates tokens/source
components:  code     # Figma components are checked against code manifests
```

### 4.7 Meeting note frontmatter (`docs/meetings/*.md`)

```yaml
date: 2027-01-14
topic: token naming
attendees: [head of design, DS lead, consultant]
transcript: granola://…          # stays at its source
decisions-made: [DEC-0031]       # decided-by: client, decided-in: this file
decisions-proposed: [proposals/spacing-scale.md]
decisions-cited: [DEC-0004]
actions: [...]
```

### 4.8 Decision lifecycle: nothing is permanent

Every kind of call expires. What differs is how long it lasts and who must renew it. A decision is the longest-lived stage, not the last one.

```text
choice ──► judgement ──► proposal ──► decision ──► review ──► renewed / reworded / ended
(gone)     (days–weeks)  (until reviewed)  (months–years)
```

**Default lifetimes** (starting points; each record carries its own `review` date):

| Kind | Default lifetime | When time is up |
|---|---|---|
| Temporary judgement (call) | Days to weeks, or until the work ships | Fades unless promoted |
| Provisional decision (`provisional: true`) | Weeks to a few months | Back in the digest: keep, change, drop |
| MAY | About 3–6 months | Review |
| SHOULD | About 6–12 months | Review |
| MUST | About 1–2 years | Review |
| MUST that `relies-on` a REG or OBL | Tied to its source, with a long backstop date | Review when the source changes, or at the backstop |

The tool already flags "review date reached" (`sigdec review`). Harbor's DEC-0004, a MUST, is dated 2026-09 with review 2027-09.

**Two triggers bring a review forward:**

1. **Calendar:** the `review` date arrives. Tie it to milestones where there are any.
2. **Evidence,** found by the tidy skill, regardless of the date:
   - often contradicted (by drift or overrides);
   - never cited in six months;
   - scope points at components that no longer exist;
   - a `relies-on` source has changed;
   - clashes repeatedly with another decision.

**Outcomes of a review,** offered in the owner's digest with the evidence (times cited, times broken, what changed):

- **Renew:** a new `review` date.
- **Reword:** the old record ends (`end-reason`, `superseded-by`) and a new one replaces it.
- **End:** it moves to `decisions/ended/` with an `end-reason`. The AI stops following it; the record remains for history.

**If nobody answers** (the default escalation; configurable per team):

| Step | When | Effect |
|---|---|---|
| `accepted` → due | Review date reached | Goes into the digest; **still applies** |
| `overdue` | About a month with no answer | Still applies; the AI says it is overdue whenever it cites it; top of the digest |
| `lapsed` | A longer grace period, still no answer | No longer a rule: treated like a temporary judgement (a hint, never a reason to stop work) |
| Exception | A MUST that `relies-on` law or contract | **Never lapses through silence.** Stays in force and keeps escalating, because the obligation exists whether or not the rule is reviewed |

Some teams will want lapsed MUSTs to keep applying, so the grace periods and the lapse behaviour are settings, not fixed rules.

**Fields involved:** `review` (exists today); `status` values `overdue` and `lapsed`, a per-rank default review period in the config, `provisional`, `end-reason` and `superseded-by` (proposed).

**Skills involved:**

- **sig-dec-tidy** (the gardener: a new skill in the SigDec-only plan) moves records through due, overdue and lapsed, raises early reviews from evidence, and expires temporary judgements. Until it exists, `sig-dec-review` covers this.
- **sig-dec-review** shows due decisions with their evidence and the three answers.
- **sig-dec (core)** tells the AI when a decision is overdue or lapsed, so it weighs it accordingly.

---

## 5. The human touchpoints (the practical test)

The principle: **the files are the system's memory, not anyone's reading list.** People meet the system in three places only.

| When | What | Time |
|---|---|---|
| End of a session | One prompt from the capture skill: "1 correction looks like a rule. Draft it? y/n" | Under 1 minute, only when there's something to ask |
| Weekly | **One digest** (Slack, email or a GitHub issue) with one-click answers: accept, reword or reject proposals; settle unanswered drift items; renew or retire stale rules | 15–30 minutes |
| When it happens | A drift question as a Figma comment (designers); a MUST contradiction mid-session | Seconds each |

**Rule: if it isn't in the digest, nobody needs to look at it.**

Only MUST contradictions interrupt. Everything else waits for the weekly digest.

**Health metric:** minutes you spend on the digest each week. Above 30 means the thresholds are wrong, not the person.

**Who maintains each folder:**

| Folder | Written by | Human effort |
|---|---|---|
| CLAUDE.md block, index.json, CODEOWNERS, CHANGELOG | Scripts | None |
| sync/ snapshots | Nightly job | None |
| decisions/drift/ | Nightly job; answers arrive from Figma or Slack | Answering only |
| decisions/proposals/, calls/ | AI (capture, meeting, drift) | Accept or reject in the digest |
| DEC-*.md, history/ | AI drafts; your accept writes the file | None beyond accepting |
| decisions/ended/ | Script, on retire or supersede | None |
| docs/worklog/ | Capture skill; roll-up by script | None |
| docs/meetings/ | Meeting skill, from the transcript | Confirm in the digest |
| docs/scorecards/ | Scripts | A monthly glance |
| archive/, retention, WIP expiry | Scripts | None |
| handover/ | Seed skill | One ratification session |
| engagement/ | AI drafts from the statement of work and kickoff; you correct it | About half a day at setup; amendments as they happen |
| stakeholders.md, raid.md | AI proposes updates from meetings | Through the digest |
| regulations/ | Copied from the kit library | Twice a year, in the kit (not per client) |
| consumers.yaml | Dependency scan | None, *if* built |

**Remaining manual work:** engagement setup, amendments, the twice-yearly regulations review (once, in the kit), the weekly digest, and the handover session.

---

## 6. Skills

**Rule: skills for judgement, scripts for everything deterministic.** The SigDec family is split into focused skills that share one tool, because a skill triggers on its description and one description covering nine jobs triggers badly.

### 6.1 Open source: the SigDec family

| # | Skill | Job | Runs when | Status |
|---|---|---|---|---|
| 1 | `sig-dec` (core) | Looks up applicable decisions, cites them, resolves clashes by rank, logs calls when a rule is unclear, checks briefs and specs against decisions, audits agent files for unsigned rules | On requests touching components, tokens, flows or briefs (description match) | **Built** |
| 2 | `sig-dec-capture` | Spots corrections; drafts a proposal on the second match; "add this decision for review"; looks back over a day ("find the judgements I made today"); writes the worklog and handoff | `Stop` and `PreCompact` hooks; mid-session; on request | Designed. Small |
| 3 | `sig-dec-meeting` | Transcript or notes → decisions made (client, with provenance), proposals, citations, actions | On push to `docs/meetings/**`; on request | Designed. Medium |
| 4 | `sig-dec-drift` | Reads the script's classified diffs; writes the one-question message for contradictions; interprets answers (one-off → call, new rule → proposal, mistake → fix) | Nightly or on a Figma publish webhook (headless); on answer events | Designed. Largest |
| 5 | `sig-dec-review` | Builds the **weekly digest**; groups repeats across the week; applies your answers (accept writes the DEC, end moves it to `ended/`, renew updates the review date) | Weekly schedule; on digest replies | Designed. Medium. **Build first** |
| 6 | `sig-dec-seed` | Seed repo, ratification pack (MUSTs only), "change a rule" page | Manual, at handover | Designed. Small |

### 6.2 Consultant kit

| # | Skill or agent | Job | Runs when | Status |
|---|---|---|---|---|
| 7 | `engagement-setup` | Drafts `engagement/` from the statement of work and kickoff notes; picks regulations | Once, at kickoff | New |
| 8 | `scope-guard` (agent) | Checks requests and pull requests against scope; flags timeline risk; drafts an amendment note rather than refusing | On new tasks and pull requests | New |
| 9 | `regulation-check` | Legal-line questions answered with REG ids and quotes, never opinions; flags applicability gaps | Tasks touching consent, accessibility, dark patterns, AI disclosure | New |
| 10 | `adr-migration` | ADR → DEC plus history, with a mapping table | Once per client | New (replaces adr-writer) |
| 11 | `token-audit` | Existing; now cites decisions | On demand or token pull requests | Update |
| 12 | `a11y-reviewer` (agent) | Existing; now cites REG and DEC ids | Component pull requests | Update |
| 13 | `ai-readiness` (agent) | Runs and interprets design system evals | On release or demand | Exists |
| 14 | `sig-dec-eval` | Shadow-mode logging and marking; computes the health metrics | Shadow weeks, then monthly | New (may later go open source) |

### 6.3 Writing descriptions for natural-language triggering

Claude always sees every installed skill's name and description, and loads a skill when a request matches. Descriptions must therefore list the phrases people actually use, and say when *not* to run. Each skill also has a slash command as an explicit fallback.

```yaml
---
name: sig-dec-capture
description: >
  Find judgements, corrections and choices in recent work and turn the ones worth keeping into
  proposals for review. Use when the user says things like "add this decision for review",
  "log this as a decision", "remember this rule", "find the judgements I made today",
  "check my work today", "what did I decide this week", or at the end of a session.
  Do not use to look up existing decisions (use sig-dec) or to accept them (use sig-dec-review).
---
```

**Looking back over a day** ("check my work today with the MVP and find the judgements I made"). The skill reads today's commits and diffs, worklog and handoff notes, the Figma snapshot diff, the decisions, and the MVP scope. It returns four lists: judgements matching decisions, judgements contradicting them, judgements not yet covered (with an offer to propose them), and work outside the MVP scope.

"The MVP" must be defined once in `docs/glossary.md` or `mission.md`.

Session transcripts are stored on the machine where they ran. This is why the capture skill writes the worklog into the repo at `Stop`.

### 6.4 Scripts (not skills)

- **The sigdec tool:**
  - **built:** `validate`, `compile`, `scope`, `review`;
  - **to add:** `apply-answer`, `seed`, `drift-classify`, plus the new fields.
- **Drift:** `export-figma` (REST, plugin, Tokens Studio and MCP variants), `export-code`, `normalise`, `diff`, `notify` (Figma comment or Slack), `open-bot-pr`.
- **Housekeeping:** retention (worklog roll-up, WIP expiry, archiving), consumers scan, changelog and release.
- **Engagement:** scope-check, timeline drift, stale regulations.

Existing tool usage:

```bash
python3 .claude/skills/sig-dec/scripts/sigdec.py validate
python3 .claude/skills/sig-dec/scripts/sigdec.py compile        # writes index.json, refreshes the CLAUDE.md/AGENTS.md block
python3 .claude/skills/sig-dec/scripts/sigdec.py scope component:data-table action:delete
python3 .claude/skills/sig-dec/scripts/sigdec.py review         # what is waiting for the signers
# --root <project> to point at another folder, --today YYYY-MM-DD for testing
```

---

## 7. Automation mechanics

A skill never starts itself. **Something starts Claude, and the skill does the work.** There are three kinds of starter.

### 7.1 Hooks (inside a session), in `.claude/settings.json`

| Hook | Use |
|---|---|
| `SessionStart` | Load "what changed since your last session" (new decisions, open drift items) |
| `UserPromptSubmit` | If the prompt names a component or flow, add a reminder to check decisions |
| `PostToolUse` (edits to tokens/ or components/) | Run `sigdec scope` for the touched area; warn on a MUST conflict |
| `PreCompact` | Harvest judgements before the context is compressed |
| `Stop` / `SessionEnd` | Capture: worklog, handoff, "draft it?" prompt |

```json
{
  "hooks": {
    "Stop":       [{ "hooks": [{ "type": "command", "command": "scripts/decisions/handoff.sh" }] }],
    "PreCompact": [{ "hooks": [{ "type": "command", "command": "scripts/decisions/harvest.sh" }] }]
  }
}
```

### 7.2 Schedules (no session needed)

Claude Code runs headless with `claude -p`. Start it from GitHub Actions cron, a Claude Code scheduled task, or a local scheduler.

```yaml
# .github/workflows/weekly-decisions.yml
on:
  schedule: [{ cron: "0 14 * * 5" }]        # Fridays 14:00 UTC
jobs:
  weekly:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - run: npm i -g @anthropic-ai/claude-code
      - run: >
          claude -p "Run sig-dec-review weekly: gather this week's calls, captured corrections,
          meeting proposals and drift answers; group repeats; draft proposals for anything seen
          twice or decided in a meeting; build the digest; open it as one issue."
          --allowedTools "Read,Write,Bash(python3 scripts/*),Bash(gh issue create:*)"
        env: { ANTHROPIC_API_KEY: "${{ secrets.ANTHROPIC_API_KEY }}" }
```

**The weekly judgements-to-decisions run:**
1. Collect the week's calls, worklog corrections, meeting proposals and drift answers.
2. Group repeats. Anything seen twice, or decided in a meeting, becomes a proposal.
3. Keep one-offs in the log, with no proposal.
4. Send one digest.

Replies start `apply-answers.yml`.

### 7.3 Events

| Event | Starts |
|---|---|
| Push to `docs/meetings/**` | sig-dec-meeting |
| Pull request opened | validate and compile checks, scope-guard, a11y-reviewer and token-audit where relevant |
| Figma library published (webhook) | sig-dec-drift, instead of waiting for the nightly run |
| Reply to a drift question | sig-dec-drift interprets it |
| Reply to the digest | sig-dec-review applies it |

### 7.4 Rules for unattended runs

- **They can't ask questions,** so they only draft and queue; you decide in the digest.
- **Set permissions in advance** with `--allowedTools`. Deny writes to `decisions/DEC-*` except from `apply-answers`.
- **Each headless run uses an API key.** Cap the spend, record the weekly cost in the scorecards, and price it into the engagement.
- **Figma webhooks and API access depend on the plan.** Nightly export is the fallback.

### 7.5 What triggers what

| Trigger | Runs |
|---|---|
| Task starts | sig-dec, scope-guard, regulation-check if relevant |
| Correction in a session | sig-dec-capture |
| Session ends / context compacts | sig-dec-capture |
| Meeting file lands | sig-dec-meeting |
| Nightly or Figma publish | export/diff scripts → sig-dec-drift → notify and bot pull requests |
| Weekly | sig-dec-review → digest |
| Digest answered | sig-dec-review → files → compile |
| Every pull request | checks, scope-guard, reviewers |
| Kickoff / handover | engagement-setup (+ adr-migration) / sig-dec-seed |

---

## 8. Drift and the Figma seam

The problem: changes to design and code that nobody logs knock the decisions out of step. Designers with small AI allowances don't work through AI. You didn't want to add another human check.

The principle: **don't ask people to log changes. Make every change visible as a diff, and ask one question only when a rule is touched.**

1. **Turn Figma into git history.** A nightly export, or one triggered by a library publish, writes normalised `sync/figma/*.json` files. Figma changes then become commits, so history, blame and checks all apply.
2. **Compare automatically:**
   - Figma today against yesterday;
   - code today against yesterday;
   - Figma against code.
3. **Classify each difference:**
   - **untouched** (for example, a renamed layer): log only;
   - **touches a rule:** goes to the weekly digest;
   - **contradicts a rule:** one question.
4. **Send one question where people already work:** a Figma comment on the component, or Slack. For example:

   > "This button's fill changed to `brand.red`. DEC-0043 reserves red for destructive actions. Is this **a one-off**, **a new rule**, or **a mistake**?"

   - one-off → a call;
   - new rule → a proposal;
   - mistake → a fix.

   No answer within N days → your digest. This runs on your budget or CI's, not on designers' allowances.
5. **The winning side corrects the loser automatically.** When the two sides differ, `truth.yaml` decides. A bot pull request goes to the code side, or a comment or plugin sync to the Figma side. Pull request review already exists, so this adds no new process.

**Staleness based on evidence:**

- contradicted by drift three times in a month → review;
- scope points at components that no longer exist → flag;
- a `relies-on` regulation has changed → review;
- not cited in six months → possible dead weight;
- calendar review dates are only the backstop, tied to timeline milestones;
- the full lifecycle (review, overdue, lapsed, ended) is in §4.8.

**Limits:**

- Reading variables through Figma's REST API is limited to some plans (Enterprise, as far as known). Fallbacks: a Figma plugin export, Tokens Studio git sync, or the Figma MCP server run from your side.
- Figma version history doesn't always say who changed a particular property. The question may go to the file owner instead.
- Comparing components is harder than comparing variables. **Start with variables.**

---

## 9. Regulations policy

- **Don't include full copies** of the EAA, GDPR and so on in the working context. They add noise for the AI, laws don't specify UI (standards do), directives differ by country, interpreting them is the client legal team's call, and copies go stale.
- **Do keep a curated library:** short REG files with official references, dates, the standard relied on, design-system-relevant obligation ids and `last-checked`. Full texts are optional in `regulations/sources/`, loaded only to quote. (EU law on EUR-Lex is reusable, and WCAG and EN 301 549 are free; never copy paywalled ISO standards.)
- **Per engagement, `engagement/applicable-law.md`** states which REG apply, in which markets, confirmed by the client. A meeting link is enough.
- **How the AI uses it:**
  - it works from decisions that `relies-on` a REG;
  - on a possible legal line, it cites the REG id and asks, giving no opinion;
  - it quotes only from the sources;
  - it says so when the applicability file doesn't cover a market.
- **Upkeep:**
  - review the kit library twice a year, and have a lawyer review it once;
  - a script flags any `last-checked` older than six months;
  - watch EN 301 549 for a move to WCAG 2.2, and national laws for changes.

---

## 10. Handover and ratification

1. `sig-dec-seed` generates `handover/seed/`: final accepted decisions only, with provenance kept and engagement history stripped.
2. `ratification-pack.md` covers the MUSTs only (usually 10–20), each with its reason and provenance. It is the agenda for **one session**.
3. SHOULDs and MAYs are accepted as they are, with review dates staggered over six months.
4. CODEOWNERS is generated from `stakeholders.md`; the client signs from then on.
5. The weekly digest goes to the client's design system lead.
6. `change-a-rule.md` is a single page explaining how to change a rule.

**Risk:** decisions the client never owned lose their standing. The ratification session and the visible provenance are what counter that.

---

## 11. Testing

**Three stages:**

1. **Offline evals** on Harbor plus synthetic cases: planted conflicts, planted drift, correction sequences.
2. **Shadow mode** on a real engagement, about two weeks. Skills log what they *would* have said and never interrupt. You mark each item useful, noise or missed, and the thresholds are tuned. (Edenred showed that real volumes differ widely from guesses.)
3. **Live,** with metrics reported weekly in `docs/scorecards/`.

**Metrics, with the skill each applies to:**

| Metric | Skill |
|---|---|
| Trigger accuracy (runs when it should, silent when it shouldn't) | all |
| Citation accuracy (right decisions, right rank) | sig-dec |
| Proposal precision (share you would accept) | capture, meeting, review |
| Nag rate (unnecessary questions) | capture, drift |
| Drift classification accuracy | drift |
| Drift answer rate | drift |
| False scope flags | scope-guard |
| **Digest minutes per week** (target 15–30) | review (system health) |
| Weekly API cost | all headless runs |

Build the scaffolding with the skill-creator and plugin-eval tooling. Datasets go in `packages/ai-readiness/evals/` and in the kit's `sig-dec-suite/`.

---

## 12. Build status and order

| Part | Status |
|---|---|
| sigdec.py `validate`, `compile`, `scope`, `review`; agent-file block; index | **Built** (Sig-Dec repo, `.claude/skills/sig-dec/`) |
| sig-dec core skill, Harbor example | **Built** |
| New DEC fields (provenance, relies-on, end) | To add |
| Lifecycle: overdue/lapsed statuses, per-rank review defaults, evidence-based early review (§4.8) | Designed; `review` date flagging is built |
| sig-dec-capture + Stop/PreCompact hooks | Designed, small |
| sig-dec-review + digest + apply-answers | Designed, medium: **first priority** |
| sig-dec-drift + exporters + classifier + notify + bot PRs | Designed, largest |
| sig-dec-meeting | Designed, medium |
| engagement-setup, scope-guard, regulation-check | Designed, small to medium |
| sig-dec-seed, ratification pack | Designed, small |
| adr-migration | Designed, small |
| consumers scan, retention scripts | Designed, small |
| sig-dec-eval (shadow mode) | Designed, small |

**Build order:**

1. **sig-dec-review and the digest.** It is the single inbox; without it, everything else creates reading work.
2. **sig-dec-capture and its hooks.** Cheap, and it feeds the queue from your own work.
3. **sig-dec-drift on variables only.** This removes the Figma fragility.
4. **sig-dec-meeting.** It brings client decisions in with provenance.
5. **engagement-setup and scope-guard.**
6. **sig-dec-eval.** Run it from step 2 onwards, in shadow mode.
7. **sig-dec-seed, adr-migration and regulation-check,** each when its moment comes.

**What to prove first:**

1. The drift loop on variables, in shadow mode: classification accuracy and answer rate.
2. Capture on your own work: proposal precision and nag rate.
3. The ratification session at the first handover: how many MUSTs are accepted, reworded or rejected.

---

## 13. Evaluation rubric and scores

| Area | Original template | After round 1 | Current plan |
|---|---|---|---|
| AI context and engineering | 8 | 9 | 9 |
| Authority and governance | 3 | 8 | 8.5 |
| Engagement fit | 4 | 8 | 9 |
| Ownership and IP | 3 | 8 | 9 |
| Design system lifecycle | 4 | 8 | 8 |
| Compliance | 2 | 7 | 7 |
| Verification | 7 | 9 | 9.5 |
| Drift and staleness | — | 3 | 7.5 |
| Works for low-AI users | — | 2 | 7 |
| **Overall** | **~5** | **~8** | **~8.5** |

**Strengths of the original template that were kept:**

- lean root CLAUDE.md with a CLAUDE.md per package;
- one place to edit tokens, with targets generated;
- CI and Claude running the same scripts;
- the ai-readiness evals package;
- the cross-surface component structure with Code Connect;
- the workspace/archive housekeeping.

**What holds the scores back:**

- Figma plan limits and attribution (drift);
- answer rates (low-AI users);
- no client ownership until ratification (authority);
- client legal teams that often lack maturity (compliance).

---

## 14. Open risks and questions

1. **Digest volume.** It must settle at about 10–20 items a week, or it becomes daily reading again. Tune in shadow mode.
2. **Drift answer rate.** Unanswered questions fall back to you.
3. **Decisions made without transcripts** (corridor decisions). These still need one line typed by you.
4. **Figma access** (plan, webhooks, attribution). Check it per client at kickoff.
5. **The ratification session.** It is the only transfer of ownership, and is unproven until the first handover.
6. **Headless cost.** Budget it per engagement.
7. **Kit upkeep across clients.** Pin versions and write migration notes.
8. **Cold start and solo use** are still untested in SigDec generally.

---

## 15. Choices already made (don't reopen without reason)

- A heavier repo is acceptable; automation carries the weight.
- Clients don't sign during the engagement. They decide in meetings, the decisions are recorded with provenance, and the consultant makes about 95% of decisions under contract authority.
- Handover uses a generated seed repo, with ratification of the MUSTs only.
- SigDec is open source; the kit is proprietary.
- No new human process for drift. Drift is found automatically, with one question only on a contradiction and automatic correction of the losing side.
- Three human touchpoints only: session end, the weekly digest, questions as they arise.
- Skills are called by natural language, backed by hooks, schedules and events. Unattended runs draft and never decide.
- Full legal texts are not loaded. A curated, cited library is used, with applicability confirmed per engagement.
- Publications stay outside client repos.
- ADRs are replaced by SigDec; the old ADRs are archived with a mapping.
- Nothing is permanent: every decision, MUSTs included, has a review date and can lapse; only MUSTs based on law or contract never lapse through silence (§4.8).

---

## 16. Prompt to start the next conversation

> I'm continuing work on my design system consultancy repo template with SigDec. The full plan is in `proposals/DS-REPO-PLAN.md` in the Sig-Dec repo (branch `claude/dreamy-fermi-xj5pht`); read it first. The existing sigdec tool and skill are in `.claude/skills/sig-dec/`, and the Harbor example is in `examples/harbor/`. Don't reopen the choices in section 15. Next step: build `sig-dec-review` and the weekly digest (section 12, priority 1), including the new DEC provenance fields in the tool (section 4.1), with evals (section 11).
