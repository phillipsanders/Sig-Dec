# Proposals

An evaluation of Signed Decisions with proposals for expiry, archival, decision lineage, grouped delivery
(bundles, rulings, packs) and further-out ideas. December 2026. Not part of the tested framework.

| Path | What it holds |
|---|---|
| `REPORT.md` | The report: a plain-language part, then the technical evaluation |
| `analysis/` | Re-analysis of Experiment 2 data (standard library Python; run from anywhere) |
| `prototype/sigdec_lineage.py` | Prototype of `chain`, `clocks`, `conflicts` and `bundle` |
| `prototype/demo/` | A small decisions folder with lineage fields, an ancestor chain and a ruling |

```
python3 proposals/analysis/reading_and_sizes.py
python3 proposals/analysis/conflicts_and_bundles.py
P="python3 proposals/prototype/sigdec_lineage.py --root proposals/prototype/demo --today 2026-12-11"
$P chain DEC-0358
$P clocks
$P conflicts
$P bundle action:close-account flow:manage-payees
```
