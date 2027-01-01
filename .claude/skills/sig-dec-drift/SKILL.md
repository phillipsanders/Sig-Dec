---
name: sig-dec-drift
description: Find changes made outside the AI (in Figma, in code or in a token file) and ask about the ones that break or touch a Signed Decision. Use when asked "what changed in Figma", "check for drift", "did anyone change the tokens", "compare Figma and code", when a Figma library is published, when a token file changes in a pull request, or when the nightly drift workflow runs. Reads only; asks one question per breaking change; never copies a breaking change to the other side. Do not use to check a whole design against the decisions (sig-dec-check).
---

# Drift: changes made outside the AI

The tool is `../sig-dec/scripts/sigdec.py`. It needs, in the project:

- `sync/rules.json`: which token paths each decision governs, and what breaks it (`must_not_alias`,
  `must_alias`, `allowed_values`). Token `$extensions` `org.sigdec.decisions` links count too.
- `sync/truth.json`: which side wins, per token group, when Figma and code disagree.
- `sync/<side>/previous.json`: the last snapshot of each side.

## Steps

1. **Get the new state.** Code: `sigdec.py drift normalise tokens/<file>.tokens.json sync/code/new.json`.
   Figma: export the variables (Figma Variables API, or a variables export plugin) as DTCG or a flat
   `{path: value}` map, then normalise it the same way into `sync/figma/new.json`. Read only: never write to
   Figma.
2. **Compare** with the last snapshot, giving the other side so a fix can be proposed:

   ```
   sigdec.py drift run --side figma --before sync/figma/previous.json --after sync/figma/new.json \
     --other sync/code/tokens.json --who <handle of the person who published>
   ```

   Every change is sorted into **untouched** (no rule governs it: ignored), **touches** (a rule governs it,
   nothing broken: noted in the digest) or **contradicts** (breaks a rule: one question).
3. **Ask** the person who made the change the question the tool printed, where they work (a Figma comment on
   the node, or a message). The answers are: **one-off** (becomes a call with an expiry), **new rule** (the
   weekly review drafts a proposal), **mistake** (the fix is opened on the side that changed).
   Record an answer with `sigdec.py drift answer <file name without .md> <answer>`. Unanswered items go
   into the weekly digest.
4. **Keep sides in step.** Untouched changes that need copying are appended to `sync/to-sync.md`, using
   `sync/truth.json` to say which side wins; a touching change carries its sync line in its drift item.
   A contradicting change is never copied until answered.
5. **Move the snapshot on**: replace `previous.json` with `new.json` once the report is written.
6. **Report** the three counts and the questions asked, and nothing else.

## Writing rules for sync/rules.json

Add a rule when a decision can be checked on a token: "destructive actions must use `color.feedback.danger`"
becomes `{"decision": "DEC-0043", "paths": ["color.action.destructive*"], "must_alias": ["color.feedback.danger*"]}`.
A decision that cannot be checked on a token stays with sig-dec-check.
