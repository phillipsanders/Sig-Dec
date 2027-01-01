---
name: sig-dec-check
description: Check existing work against Signed Decisions and recent calls. Use when asked to "check this PRD", "check the brief", "review this spec", "check this screen / frame / Figma file", "does this design follow our decisions", "check this pull request", or when a brief, CRD, design or pull request is handed off in a project with a decisions/ folder. Decisions give hard flags graded by rank; recent calls (judgements) give soft questions only. Do not use to look up decisions before building (use sig-dec) or to note new judgements (use sig-dec-capture).
---

# Check work against the decisions

The tool is `../sig-dec/scripts/sigdec.py` (from this skill's folder). Find the project root (the folder
with `decisions/`) and pass `--root` if needed.

## Rules for every check

- **Read only.** Never change the brief, the design or the code. A failure is a finding, not a fix.
- **Map every requirement, screen or change to scope keys** using each key's meaning in
  `decisions/scopes.txt`, then run `sigdec.py scope <keys>`. Use every key that fits, and list them.
- **Grade by rank.** MUST: stop. SHOULD or MAY: a question. A **call** (listed under "Recent calls"): a
  soft question only ("this differs from a recent call on …: intended?"). A lapsed decision: a hint only.
- **Measure what can be measured** (bound tokens, contrast, text present, a confirmation step present).
  Say when something is judged by eye. Report a check you could not run as **not run**, never as passed.
- Name functions, not people. Offer to draft the message to the decision's signers.

## 1. A brief or PRD

Use when a product brief is written or changed, before design starts.

1. Read the brief. Split it into requirements.
2. For each requirement, work out its scope keys and run `scope`.
3. Sort every requirement into one of five results:

| Result | Meaning | What you write |
| --- | --- | --- |
| **Pinned** | A decision applies and the brief agrees | The ID, to carry into design |
| **Question** | The brief contradicts a SHOULD or MAY | One question for the author, naming the ID |
| **Stop** | The brief contradicts a MUST, or two records disagree | Who must decide, by function |
| **Gap** | Nothing covers it and it looks like law, money, safety or accessibility | Which function to ask |
| **CRD** | A single-component rule | The CRD statement to cite |

4. Report as a table, one row per requirement, then a one-line count. Do not rewrite the brief.

Add one more column, **Hint**, when a recent call (judgement) covers a requirement: say what it suggests,
as a question, never as a stop.

Try it on `examples/harbor/briefs/close-savings-account.md`.


## 2. A CRD (component record)

Use when a CRD is written or changed.

1. Read the record. For each numbered statement, find the decisions in its scope.
2. Mark each statement: **cite** (it restates a decision: keep it and add the ID), **close** (an `[open]`
   statement a decision already settles), **contradiction**, or **consistent**.
3. Check the record's `decisions:` list matches the IDs cited in its statements.
4. Report the contradictions first. A contradiction is corrected in the record, or raised with the
   decision's signers. Never change the decision to fit the record.


## 3. A design (Figma frame, file or built screen)

Use when the design file is published, or when asked whether a file follows the decisions.

1. Ask for the Figma file or frame if none is linked. Confirm you will read only.
2. Run `validate`, then list every accepted or promoted decision that has a `verify:` field.
3. For each one:
   - `verify: <name>` → open `checks/<name>.md` and follow its steps against the file;
   - `verify: axe:<rule>` or `lint:<rule>` → this is a code check. Report it as "runs in code, not run
     here" unless you can run that tool.
4. Limit the test to the frames or components the user named. Say what you left out.
5. Report one row per decision: ID, rank, pass / fail / not run, the evidence (frame and layer names,
   counts), and the functions to send a failure to.
6. A failure is a finding, not a fix. Do not change the file. Offer to draft the message to the signers.

A check file states what to read and what counts as a pass. If a decision has no check, propose one in
`checks/` in the same shape as the existing ones.


## 4. A pull request

1. List the changed files. Map each change to scope keys (components touched, flows, actions, tokens).
2. Run `scope` and, for any token file, compare the change with `sync/rules.json` if it exists
   (the same rules the drift check uses).
3. Report: decisions that apply, pass / fail / not run for each `verify:` check you can run, and calls that
   suggest otherwise (as questions).
4. Post nothing unless asked. If asked to comment, one comment, with the findings ranked MUST first.
