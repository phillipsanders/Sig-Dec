# Automation templates

None of these runs until copied into the project. Unattended runs only draft; people decide in the digest.

| File | Copy to | When it runs | What it does |
| --- | --- | --- | --- |
| `weekly-decisions.yml` | `.github/workflows/` | Monday morning | confirms repeats and drafts proposals (if a key is set), builds the digest on a weekly branch, opens the digest issue |
| `apply-answers.yml` | `.github/workflows/` | a digest issue is closed | applies the ticks on that week's branch and opens one pull request |
| `../../sig-dec-drift/templates/drift-nightly.yml` | `.github/workflows/` | nightly, and on token changes | drift items through a pull request |
| `../../sig-dec-capture/templates/settings.hooks.json` | merge into `.claude/settings.json` | session start, stop | shows what waits; asks for one capture per session |

A repository rule should refuse any change that sets `status: accepted` without an `accepted-in:` digest,
so the digest stays the only way in. `tests/test_sigdec.py` shows the whole loop on the Harbor example.

**One setting to turn on:** Settings → Actions → General → "Allow GitHub Actions to create and approve pull
requests". It is off in new repositories. Without it, the workflows still push their branch, and instead of
a pull request they post a link to open one (a comment on the digest issue, or a drift issue).

**How a week flows:** the weekly workflow builds the digest on a branch `sigdec/digest-<run>` and names that
branch in the issue. Closing the issue applies the ticks on the same branch, so the drafted proposals and the
answers arrive in one pull request. Closing the issue again does nothing.

**Known limit:** if a drift pull request is not merged before the next drift run, the next run compares
against the old snapshot and asks the same question again.
