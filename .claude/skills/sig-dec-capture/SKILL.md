---
name: sig-dec-capture
description: Note the judgements, corrections and preferences in a piece of work so SigDec can learn from them. Use when the user says "log this", "note that", "remember this decision", "what did I decide today", "capture the decisions from this meeting / call / thread", at the end of a working session (the Stop hook asks for it once), when meeting notes land in docs/meetings/, or to import existing design rules into an empty decisions/ folder. Labels only what is visible; never decides anything. Do not use to look up rules (sig-dec) or to accept a proposal (sig-dec-review).
---

# Capture judgements from work

The tool is `../sig-dec/scripts/sigdec.py`. The labelling instructions, tested on real sessions, are in
`prompts/labels.txt`. Read them before labelling.

## What this skill does

Most of what people say while working is a **choice** ("make it 16px"): it stays in the work and is not
logged. This skill keeps only what might matter later:

| Label | What it is | What happens to it |
| --- | --- | --- |
| **judgement** | a call with a reason, or a rule for many places even without a reason | logged; asked "why?" if the reason is unknown; may become a proposal |
| **correction** | "that's wrong / missing", no reason given | logged; repeats are found by the weekly review |
| **preference** | one person's taste | logged to that person only; never a rule for others |
| **sounds-decided** | "from now on …" | logged; becomes a proposal naming who said it and where |
| **none** | a choice | not logged |

## Steps

1. **Collect the messages.** A session: the user's messages since the last capture (and the AI message
   before each). A meeting or chat thread: read the notes or transcript. Each line needs the speaker.
2. **Label** each message with `prompts/labels.txt`, using only what is visible. Do not guess whether it
   was said before, or whether the speaker has authority: the tool and the weekly review do that.
3. **Add scope keys** to every kept item, from `decisions/scopes.txt`, using each key's meaning. Narrow keys
   only. Leave scope empty rather than guess.
4. **Write the items** as a JSON list and pipe them to the tool:

   ```
   echo '[{"text":"…","label":"judgement","correction":false,"provisional":false,
           "reason_type":"convention","source":"session","session":"<id>","who":"<handle>",
           "ts":"<ISO time>","scope":["component:data-table"],"ref":"<file or link>"}]' \
     | python3 sigdec.py log
   ```

   `source` is session, meeting, chat or import. `who` is a handle from `decisions/owners.json` if the person
   is listed. Keep `text` to what was said, cut to one or two sentences.
5. **Say what was logged** in one short list, and nothing else. Do not write or change any decision here.

## Meetings and chat

- Log only lines about the product or design, and only with the speaker's handle. Skip personal remarks.
- A **sounds-decided** line from a person whose entry in `owners.json` has `may_decide_in_meetings: true`
  is also drafted straight away as a proposal (see below). From anyone else it is logged only.
- Keep the link to the source in `ref` so the digest can quote it.

## Drafting a proposal from a captured line

When a line clearly states a rule from someone allowed to decide, draft it with
`sigdec.py propose` (fields: rank, say, because, scope, evidence = the log ids, decided-by, decided-in,
provisional). It waits in the weekly digest; it is not a rule until it is accepted there.

## Import mode (an empty decisions/ folder)

For a project that starts with rules already written in an agent file, a style guide or a brief:
read them, and for each rule that binds more than one component or flow, draft a proposal with
`decided-by: imported` and `justification: pending`. Do not import values (colours, sizes): those
belong in tokens. Report how many were drafted and which lines were skipped, and why.
