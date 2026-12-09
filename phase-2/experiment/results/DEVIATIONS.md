# Deviations from the frozen protocol

## Deviation 1 (10 December 2026): runner crash in the clean-up, fixed in `scripts/residue.py`

- **What happened.** At 00:10, after the 4th main run (`r004-V1-A-12`, V1, brief A), the runner stopped. The agent had stored helper code in the file's shared plugin data. Its first try used the namespace `'sd'`, which Figma refuses (namespaces must be at least 3 characters), so it used `'sdx'`. The runner's clean-up read both names from the log, and Figma threw when asked about `'sd'`. It was fixed and the grid resumed at 00:13, three minutes later.
- **State after the crash, checked by hand.** Only the two library pages were left, with no plugin memory names beyond the clean list and no plugin data under `'sdx'` (the agent had emptied it). The plugin store had been restored (99 entries). The run's page had been deleted before the clean-up began.
- **Fix.** `residue.namespaces` drops names shorter than 3 characters, and the plugin-data check skips any namespace Figma refuses to read. A name Figma refuses for reading was refused for writing too, so it can hold nothing. The fix is tested in `tests/test_residue.py` and live in Figma. Nothing an agent receives changes, and neither the scoring nor the analysis changes.
- **The run.** `r004-V1-A-12` is recorded as failed, with its files kept, and retried once as `r004-V1-A-12b`, as the protocol says (R2.7). The analysis uses the retry. Runs `r001` to `r003` stand.
- **Freeze.** `scripts/residue.py` is a frozen file, so the materials were frozen again (`FREEZE.sha256`), tagged `exp2-freeze-d1` and committed before the grid resumed. The diff from `exp2-freeze` is `scripts/residue.py`, the new test, this file and `FREEZE.sha256`.
