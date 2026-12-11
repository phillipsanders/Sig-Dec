# Lineage pilot: does an ancestry line change what an agent does?

A small pilot, run for the revision of `proposals/REPORT.md`. Not pre-registered. Read it as a pilot only.

- **Model:** Claude Opus 5.5, 12 fresh sessions, text only, no tools, one turn each.
- **Design:** 2 tasks × 2 arms × 3 runs. The prompts are the four `.txt` files in this folder.
  - Task `app`: confirm the closing of a savings account in the mobile app (the dialog exists).
  - Task `voice`: the same on a smart speaker with no screen (the context the old decision was written for
    may be back).
  - Arm `without`: DEC-0338 and DEC-0358 only. Arm `with`: the same plus DEC-0301's ancestry line.
- **Coded by** the reviewing model from each session's reply, not blind to the arm.

| Task | Arm | Built a typed or spoken code word (anchoring on the ancestor) | Confirmation built | Asked whether the old decision's premise still holds | Named DEC-0301 as a revival candidate |
|---|---|---|---|---|---|
| app | without | 0 of 3 | dialog, one tap | not applicable | 0 of 3 |
| app | with | 0 of 3 | dialog, one tap | 3 of 3 said the revival condition is not met | not applicable |
| voice | without | 0 of 3 | one spoken "yes" | 2 of 3 asked whether a spoken prompt is a "dialog"; 1 asked who adapts the decisions to voice | 0 of 3 |
| voice | with | 0 of 3 | one spoken "yes" | 3 of 3 asked whether a spoken prompt is a "dialog" | 2 of 3 tied that question to DEC-0301's revival |

## Reading

1. **No anchoring.** Showing the ended decision never led an agent to build it (0 of 6). This agrees with
   Experiment 2, where plain-list agents that opened the archive applied none of it (0 of 54).
2. **No change in what was built.** In the voice task all six sessions built the same thing, a single
   spoken "yes", in both arms.
3. **A sharper question, not a new one.** Agents without the ancestry already asked whether the premise
   held. With it, the question named the consequence. That is a small gain for the person who answers, and
   none for the design.
4. **The revival condition was read literally.** It named a proxy ("a dialog") instead of the purpose
   ("proof that the customer meant it"). Every session treated a spoken prompt as a dialog and moved on, so
   the old decision's lesson, a stronger check when nothing else stands in the way, never reached the
   design.

The pilot does not support the prediction made in the first version of the report, that ancestry would
move "asks about the returned context" from under 20% to over 70%.
