---
name: sig-dec-review
description: Run the weekly SigDec digest and apply the answers. Use when asked for "the weekly digest", "what needs a decision", "review the decisions", "what's due for review", "process the digest", "apply the answers", or when the weekly workflow runs. Confirms which corrections are repeats, drafts proposals from real repeats and from rules stated without a reason, builds one checklist for the people who decide, and then applies their ticks. Do not use to look up rules (sig-dec) or to label a session (sig-dec-capture).
---

# Weekly review: digest, then answers

The tool is `../sig-dec/scripts/sigdec.py`. Two prompts, tested on real sessions, are in `prompts/`.
Only `sigdec.py apply` turns a proposal into an accepted decision, and only from a ticked digest.

## A. Build the digest (weekly, or when asked)

1. **Repeats.** Run `sigdec.py repeats --days 7`. For each item it lists:
   - ask `prompts/thread.txt` of the **thread candidates** (same session, under a day apart). If it names
     one, run `sigdec.py link <item> thread <earlier>`. A thread is one conversation, not a repeat.
   - ask `prompts/recurrence.txt` of the **recurrence candidates** (another session or a day or more
     apart). If it names one, run `sigdec.py link <item> recurrence <earlier>`.
   Ask each question on its own, one item at a time. If unsure, do not link.
2. **Draft proposals** with `sigdec.py propose`:
   - a correction or judgement **said again on another day** (a recurrence): draft a rule from the
     repeated need, citing every log id as `evidence`. SHOULD unless the need is legal, safety or access.
   - every **"to draft"** row in `sigdec.py review` (a call or drift item answered "new rule", or a line
     said as settled that the owners asked to turn into a proposal): draft the rule it implies, citing the
     log id or file as `evidence`.
   Check the rule is not already covered: run `sigdec.py scope` with its keys first, and prefer a reword of
   the existing decision.
3. **Tidy**, then **build**: `sigdec.py tidy`, then `sigdec.py digest`. The digest holds proposals,
   calls, open drift, reviews that are due, overdue or lapsed, and questions where a rule was stated without
   a reason.
4. **Send it.** Open a GitHub issue (or post where the team reads it) with the digest as the body, and
   tag each item's decision-makers. One digest a week; unanswered items come back next week.

## B. Apply the answers

1. Copy the ticked checklist back into `decisions/digests/<date>.md` (from the issue, or the people tick
   the file in a pull request).
2. Run `sigdec.py apply decisions/digests/<date>.md`. It accepts, rejects, renews, ends, settles calls and
   drift items, records answers to "why?", then compiles. It refuses a digest it has already applied.
3. For every **reword**, redraft that decision's statement as asked (`status` stays proposed) so it
   returns next week.
4. For every drift item answered **mistake**, open the fix the item proposes on the losing side.
5. Report what changed in one short list. Commit through a pull request with the digest linked, so the
   change log shows who answered.

## Rules

- Never accept, reject, renew or end anything yourself. Draft and ask.
- A lapsed decision is never renewed by silence. An overdue one still applies until someone answers.
- MUSTs based on law or a contract (`relies-on: [REG-…]` or `[OBL-…]`) never lapse; they stay overdue.
- Keep the digest short: if it has more than 15 items, put the MUSTs and the drift first and say how many
  items wait for next week.
