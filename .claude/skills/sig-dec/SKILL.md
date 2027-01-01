---
name: sig-dec
description: Look up and apply Signed Decisions (decisions/DEC-*.md) before building, designing or generating anything in a project that has a decisions/ folder. Use when asked which decisions apply to a component, flow or action; before creating or changing a component, screen or flow, in code or in Figma; when generating a design; to propose, reword or retire a single decision by hand; to log a call when a decision is unclear; to audit an agent file for unsigned rules; or to compile the index. For checking a brief, PRD, design or pull request use sig-dec-check; for noting judgements use sig-dec-capture; for the weekly digest use sig-dec-review; for changes made outside the AI use sig-dec-drift.
---

# Signed Decisions

A signed decision is one short file holding a rule that more than one component or flow must follow, with
a rank (MUST, SHOULD, MAY), a scope, the functions that signed it and a review date. Everything a machine
reads is generated from the `decisions/` folder.

Find the project root first: the folder that contains `decisions/`. Pass it as `--root` if it is not the
working directory. The tool is `scripts/sigdec.py` in this skill's folder (Python 3, no dependencies).

```
python3 <skill>/scripts/sigdec.py --root <project> validate
python3 <skill>/scripts/sigdec.py --root <project> compile
python3 <skill>/scripts/sigdec.py --root <project> scope <key> [<key>...]
python3 <skill>/scripts/sigdec.py --root <project> review
```

## Rules that apply to every task

- **You never sign.** You draft, check and report. A decision is live only when the function that owns it
  approves the change. Never set `status: accepted` yourself, and never change a rank or a scope without
  being asked.
- **Never edit generated files** (`decisions/index.json`, the block between `BEGIN GENERATED` and
  `END GENERATED`). Change the records and run `compile`.
- **Design files are read-only.** Read Figma through whatever Figma tool the session has. Write to Figma
  only when the user asks, and only what they name.
- **Do not resolve two MUSTs.** If two MUST decisions conflict, stop and name both sets of signers.
- **Name functions, not people**, in decisions, logs and reports.
- **Say what you could not check.** A check you did not run is reported as not run, never as passed.

## 1. Look up decisions before building

1. List what the task touches as scope keys from `decisions/scopes.txt`: `component:`, `flow:`, `action:`,
   `content:`, `state:`. Read each key's meaning (after `#`) and use every key whose meaning fits, not only
   the one named in the request: a withdrawal is `action:transfer`, an error banner is `content:colour`.
2. Run `scope` with those keys. Apply what comes back, strictest first, and cite each ID you applied in
   your report.
3. If two returned decisions disagree: the stricter rank wins; at the same rank, the one that names the
   other in `overrides`; then the narrower scope; then ask the person who wrote the brief.
4. If no decision applies, say so. Do not invent one.
5. `scope` may also list recent calls: judgements logged on similar work. Treat them as hints, weaker than
   any decision. Follow one only if it fits, say that you did, and never stop work because of one.
6. Use every key that applies, and say which keys you used, so a missed rule can be traced.
7. A decision marked overdue still applies; say it is overdue when you cite it. A lapsed decision is listed
   as a hint only.
8. When you generate a design or code, give the generator the returned rules first, strictest first. After
   generating, check the result against the same list before showing it, and label what you followed, what
   hint you used and any SHOULD you bent, with the reason. Say what you could not check.

## 2. When a decision is unclear in use

1. Read its justification (the `justification:` path in the record).
2. If that does not settle it, ask the person who launched you to make the call, in one question, with the
   two options and a request for one line on why. Do not guess, and do not wait for the signers.
3. Finish the work with their answer.
4. After the work is complete:
   - write a call log in `decisions/calls/<date>-<slug>.md` (format below);
   - if the work is in Figma and the user agrees, add an annotation on the frame that names the decision
     and the call;
   - tell the user who the log is flagged to (the decision's `decision-makers`), and offer to draft the
     comment or message that tags them.
5. Say plainly that the call applies to this piece of work only, until the signers confirm, reword or
   overrule it. Its `scope` lets later lookups show it as a hint (below every decision) on similar work;
   keep the scope narrow, so it does not surface on unrelated work.

```markdown
---
decision: DEC-0004
date: 2026-11-15
work: <what was built, and where>
flagged-to: [product, legal]
scope: [<the narrowest keys from scopes.txt that describe this work, e.g. action:archive>]
expires: <date, about six months on, unless the signers settle it sooner>
status: awaiting review
---
Conflict: <what the decision says, and what it does not settle>

Call (designer): <the choice>
Why: <their one line>

Applied to this work only, until the signers confirm, reword or overrule it.
```

## 3. Checking briefs, CRDs, designs and pull requests

Use the **sig-dec-check** skill. It holds the brief, CRD, Figma and pull request checks.

## 4. Audit an agent file

Use to start a project, and every month or two after.

1. Read `AGENTS.md`, `CLAUDE.md` and any other instruction file agents load.
2. List every design rule outside the generated block. For each: is it recorded in a decision, a component
   record or the history? Is it still true in the design file or the code?
3. Sort each line: **stays** (working context), **becomes a decision** (draft it as `proposed`),
   **CRD** (name the CRD), **delete, read live** (counts, names, status), **not delivered**
   (a proposal nobody signed).
4. Report the split and the contradictions found. Change the agent file only if asked.

## 5. Propose, reword or retire a decision

1. Check it belongs here: it binds more than one component or flow; someone could plausibly propose the
   opposite; it contains no value. If not, say where it belongs (token, CRD, history, agent file).
2. Search the folder for a decision that already covers the scope. Prefer amending it.
3. Ask one question to set the rank: "If this ships wrong, is it unlawful, unsafe or inaccessible, or does
   the product only become inconsistent?" The first is MUST, the second SHOULD. A temporary working
   arrangement is MAY.
4. Write it with the tool, which picks the next number, the review date and the owners:
   `echo '{"rank":"SHOULD","say":"… SHOULD …","because":"…","scope":["…"]}' | sigdec.py propose`.
   First line: one sentence containing the rank word in capitals. Then `Because`, and where useful `Not:`
   and `Do:`. It lands in the next weekly digest; only the digest's `apply` step accepts it.
5. Link the justification in `history/`, or set `justification: pending`. Write a new history entry as a
   Y-statement: "In the context of …, facing …, we decided …, and neglected …, to achieve …, accepting …".
6. Name a check in `verify:` if one can be written.
7. Run `validate`. Tell the user which functions must approve. Retiring or promoting sets `status:` and,
   for a promotion, `promoted-to:`.

## 6. Review queue and promotion

`review` prints the short queue. The weekly digest, with answers applied in one step, is the
**sig-dec-review** skill. A decision is ready to promote when its check has passed at every publish for a
quarter and no call or exception has been logged against it. Promotion moves the rule into a token
description, a cited statement in each affected CRD, or a lint rule, and sets `status: promoted`.

## 7. Compile

Run `compile` after any accepted change. It validates every record, writes `decisions/index.json` and
refreshes the generated block in the agent file. If validation fails, fix the record; do not edit the
output.
