# Proposals

An evaluation of Signed Decisions with proposals for expiry, archival, decision lineage, grouped delivery
and further-out ideas. December 2026, second version: the first version's proposals were challenged,
tested where a quick test was possible, and revised. Not part of the tested framework.

| Path | What it holds |
|---|---|
| `REPORT.md` | The report: what changed, a plain-language part, then the technical evaluation |
| `DECISION-VOLUME.md` | Choices, judgements and decisions: vocabulary, the AI's position, prior work, evidence and current position |
| `experiment-3-capture/` | Capture experiment: protocol and scripts, smoke results, real-data studies (aggregates only) |
| `explainer/` | Plain-language pages: the explainer and the choices, judgements and decisions guide |
| `analysis/*.py` | Re-analysis of Experiment 2 data (standard library Python; run from anywhere) |
| `analysis/blind-triage/` | The 58 overlapping pairs given to a blind model session, and what it flagged |
| `analysis/lineage-pilot/` | A 12-run pilot of ancestry lines: the four prompts and the coded results |
| `prototype/sigdec_lineage.py` | Prototype of `chain`, `clocks`, `conflicts` and `deliver` |
| `prototype/demo/` | A small decisions folder with `applies-when`, `relies-on`, ancestors and an ended decision with no heir |

```
python3 proposals/analysis/reading_and_sizes.py
python3 proposals/analysis/conflicts_and_bundles.py
P="python3 proposals/prototype/sigdec_lineage.py --root proposals/prototype/demo --today 2026-12-11"
$P chain DEC-0358
$P clocks
$P conflicts
$P deliver
$P deliver flow:manage-payees
```
