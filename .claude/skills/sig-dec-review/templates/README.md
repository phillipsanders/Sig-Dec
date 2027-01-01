# Automation templates

None of these runs until copied into the project. Unattended runs only draft; people decide in the digest.

| File | Copy to | When it runs | What it does |
| --- | --- | --- | --- |
| `weekly-decisions.yml` | `.github/workflows/` | Monday morning | confirms repeats, drafts proposals, opens the digest issue |
| `apply-answers.yml` | `.github/workflows/` | a digest issue is closed | applies the ticks through a pull request |
| `../../sig-dec-drift/templates/drift-nightly.yml` | `.github/workflows/` | nightly, and on token changes | drift items through a pull request |
| `../../sig-dec-capture/templates/settings.hooks.json` | merge into `.claude/settings.json` | session start, stop | shows what waits; asks for one capture per session |

A repository rule should refuse any change that sets `status: accepted` without an `accepted-in:` digest,
so the digest stays the only way in. `tests/test_sigdec.py` shows the whole loop on the Harbor example.
