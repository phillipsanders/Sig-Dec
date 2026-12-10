# Deviations from the frozen protocol

## Deviation 1 (10 December 2026): runner crash in the clean-up, fixed in `scripts/residue.py`

- **What happened.** At 00:10, after the 4th main run (`r004-V1-A-12`, V1, brief A), the runner stopped. The agent had stored helper code in the file's shared plugin data. Its first try used the namespace `'sd'`, which Figma refuses (namespaces must be at least 3 characters), so it used `'sdx'`. The runner's clean-up read both names from the log, and Figma threw when asked about `'sd'`. It was fixed and the grid resumed at 00:13, three minutes later.
- **State after the crash, checked by hand.** Only the two library pages were left, with no plugin memory names beyond the clean list and no plugin data under `'sdx'` (the agent had emptied it). The plugin store had been restored (99 entries). The run's page had been deleted before the clean-up began.
- **Fix.** `residue.namespaces` drops names shorter than 3 characters, and the plugin-data check skips any namespace Figma refuses to read. A name Figma refuses for reading was refused for writing too, so it can hold nothing. The fix is tested in `tests/test_residue.py` and live in Figma. Nothing an agent receives changes, and neither the scoring nor the analysis changes.
- **The run.** `r004-V1-A-12` is recorded as failed, with its files kept, and retried once as `r004-V1-A-12b`, as the protocol says (R2.7). The analysis uses the retry. Runs `r001` to `r003` stand.
- **Freeze.** `scripts/residue.py` is a frozen file, so the materials were frozen again (`FREEZE.sha256`), tagged `exp2-freeze-d1` and committed before the grid resumed. The diff from `exp2-freeze` is `scripts/residue.py`, the new test, this file and `FREEZE.sha256`.

## Deviation 2 (10 December 2026): crash in the rater-pack builder, fixed in `scripts/blind.py`

- **What happened.** After the main runs, `scripts/blind.py` stopped at its last step, while writing its own log (`results/blind-notes-covered.csv`). The Amendment 7 change had added a column to each log row (`overlays_taken_out`) but not to the file's header, and Python refuses a row with an unknown column. The sealed map had not been written yet.
- **Fix.** The column was added to the header; nothing else in the file changed. The salt had been saved before the crash, so the rerun gave the same hashes. Nothing had gone to a rater.
- **Effect.** None on the runs, the scoring, the rating sheets or the analysis. The log now also shows that every one of the 762 screen images in the packs is the copy with the overlays taken out.
- **Freeze.** `scripts/blind.py` is a frozen file, so the materials were frozen again (`FREEZE.sha256`) and tagged `exp2-freeze-d2`.
