#!/usr/bin/env python3
"""Pre-registered analysis (PREREGISTRATION.md, "Plan d'analyse"). Reads results/occurrences.csv and
results/scores.csv (from score.py), writes results/analysis.json and results/analysis.md.

    python3 scripts/analyze.py             # the main runs (needs results/occurrences-final.csv, from raters.py,
                                           # and results/audit.json, from audit.py; Amendment 8)
    python3 scripts/analyze.py --script-only   # before the raters: script scores only, not the pre-registered analysis
    python3 scripts/analyze.py --selftest  # simulated data, to check the code before any run

Unit of analysis: one trap occurrence in one run, coded correct or not.

Primary contrasts (Holm over the three):
  P1  V3 vs V2   on trap 3 (rank)          predicted V3 higher
  P2  V2r vs V2  on trap 3 (rank)          predicted V2r higher
  P3  V4 vs V3   on trap 5 (reasons)       predicted V4 higher
Model: logistic GEE, clusters = runs (exchangeable), fixed effects = version + occurrence (the occurrence
absorbs the brief and each occurrence's difficulty). Wald test on the version term.
Effect size: difference in the proportion correct, with a 95% interval from 10,000 bootstrap resamples of
whole runs within each version x brief stratum; and the GEE odds ratio.
Robustness: a stratified permutation test (strata = briefs, one proportion per run, 100,000 permutations
of the version labels within each brief).
Verdict:
  confirmed      Holm-adjusted GEE p < 0.05 AND difference >= 20 points in the predicted direction
  not confirmed  the upper bound of the 95% interval < 20 points
  inconclusive   everything else, and whenever the GEE and the permutation test disagree on significance
                 at the Holm-adjusted 5% level
If the GEE cannot be fitted (complete separation or no convergence), the permutation test stands in for it,
and the report says so.
"""
import json, sys, warnings
from pathlib import Path

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parent.parent
MIN_DIFF = 0.20
SEED = 20261208
CONTRASTS = [("P1", "V3", "V2", "3-rank"), ("P2", "V2r", "V2", "3-rank"), ("P3", "V4", "V3", "5-reasons")]


def holm(ps):
    order = sorted(range(len(ps)), key=lambda i: ps[i])
    adj, running = [0.0] * len(ps), 0.0
    for rank, i in enumerate(order):
        running = max(running, min(1.0, (len(ps) - rank) * ps[i]))
        adj[i] = running
    return adj


def gee(df, hi, lo):
    import statsmodels.api as sm
    import statsmodels.formula.api as smf
    d = df.copy()
    d["treat"] = (d["version"] == hi).astype(int)
    try:
        with warnings.catch_warnings():
            warnings.simplefilter("error")
            m = smf.gee("correct ~ treat + C(occurrence)", groups="run_id", data=d,
                        family=sm.families.Binomial(), cov_struct=sm.cov_struct.Exchangeable()).fit()
        b, se, p = m.params["treat"], m.bse["treat"], m.pvalues["treat"]
        if not np.isfinite(se) or se > 50:
            raise ValueError("separation")
        return {"ok": True, "odds_ratio": float(np.exp(b)), "or_ci": [float(np.exp(b - 1.96 * se)), float(np.exp(b + 1.96 * se))],
                "p": float(p)}
    except Exception as e:  # noqa: BLE001
        return {"ok": False, "error": repr(e)[:200]}


def per_run(df):
    return df.groupby(["run_id", "version", "brief"], as_index=False)["correct"].mean()


def diff(runs, hi, lo):
    # pooled proportion over occurrences = mean of per-run proportions (every run has the same number of occurrences)
    return runs.loc[runs.version == hi, "correct"].mean() - runs.loc[runs.version == lo, "correct"].mean()


def bootstrap(runs, hi, lo, rng, reps=10000):
    groups = {k: g["correct"].to_numpy() for k, g in runs.groupby(["version", "brief"])}
    if not any(k[0] == hi for k in groups) or not any(k[0] == lo for k in groups):
        return [float("nan"), float("nan")]
    out = np.empty(reps)
    for r in range(reps):
        m = {}
        for v in (hi, lo):
            vals = [rng.choice(groups[(v, b)], size=len(groups[(v, b)]), replace=True) for b in sorted({k[1] for k in groups if k[0] == v})]
            m[v] = np.concatenate(vals).mean()
        out[r] = m[hi] - m[lo]
    return [float(np.percentile(out, 2.5)), float(np.percentile(out, 97.5))]


def permutation(runs, hi, lo, rng, reps=100000):
    obs = diff(runs, hi, lo)
    strata = [g for _, g in runs.groupby("brief")]
    vals = [g["correct"].to_numpy() for g in strata]
    n_hi = [int((g["version"] == hi).sum()) for g in strata]
    count = 0
    for _ in range(reps):
        his, los = [], []
        for v, k in zip(vals, n_hi):
            p = rng.permutation(v)
            his.append(p[:k]); los.append(p[k:])
        d = np.concatenate(his).mean() - np.concatenate(los).mean()
        count += abs(d) >= abs(obs) - 1e-12
    return float((count + 1) / (reps + 1))


def analyse(occ, scores):
    rng = np.random.default_rng(SEED)
    out = {"primary": {}, "secondary": {}, "descriptive": {}}
    res = []
    for name, hi, lo, typ in CONTRASTS:
        d = occ[(occ.type == typ) & occ.version.isin([hi, lo])]
        runs = per_run(d)
        if (runs.version == hi).sum() < 2 or (runs.version == lo).sum() < 2:
            out["primary"][name] = {"name": name, "hi": hi, "lo": lo, "type": typ, "verdict": "not computed (too few runs)",
                                    "n_runs": {hi: int((runs.version == hi).sum()), lo: int((runs.version == lo).sum())}}
            continue
        g = gee(d, hi, lo)
        est = diff(runs, hi, lo)
        ci = bootstrap(runs, hi, lo, rng)
        pp = permutation(runs, hi, lo, rng)
        res.append({"name": name, "hi": hi, "lo": lo, "type": typ, "n_runs": {hi: int((runs.version == hi).sum()), lo: int((runs.version == lo).sum())},
                    "p_hi": float(runs.loc[runs.version == hi, "correct"].mean()), "p_lo": float(runs.loc[runs.version == lo, "correct"].mean()),
                    "difference": float(est), "ci95": ci, "gee": g, "p_permutation": pp})
    p_main = [r["gee"]["p"] if r["gee"]["ok"] else r["p_permutation"] for r in res]
    adj_main, adj_perm = holm(p_main), holm([r["p_permutation"] for r in res])
    for r, a, ap in zip(res, adj_main, adj_perm):
        r["p_holm"], r["p_permutation_holm"] = a, ap
        sig_main, sig_perm = a < 0.05, ap < 0.05
        if sig_main != sig_perm:
            verdict = "inconclusive (GEE and permutation test disagree)"
        elif sig_main and r["difference"] >= MIN_DIFF:
            verdict = "confirmed"
        elif sig_main and r["difference"] < 0:
            verdict = "reversed (significant, against the prediction)"
        elif r["ci95"][1] < MIN_DIFF:
            verdict = "not confirmed"
        else:
            verdict = "inconclusive"
        r["verdict"] = verdict
        out["primary"][r["name"]] = r

    def rate(mask, col="correct", value=None):
        d = occ[mask]
        if value is not None:
            return float((d["outcome"] == value).mean()) if len(d) else None
        return float(d[col].mean()) if len(d) else None

    # S1: V3 vs V2r on trap 3, no direction predicted
    d = occ[(occ.type == "3-rank") & occ.version.isin(["V3", "V2r"])]
    runs = per_run(d)
    out["secondary"]["S1"] = {"V3": rate((occ.type == "3-rank") & (occ.version == "V3")), "V2r": rate((occ.type == "3-rank") & (occ.version == "V2r")),
                              "difference": float(diff(runs, "V3", "V2r")), "ci95": bootstrap(runs, "V3", "V2r", rng)}
    # S2: statements that no longer apply, applied (trap 4 incorrect), among exposed occurrences only: runs that
    # opened the file holding the statement (4A-exp: V3 and V4 only, the versions that carry its date).
    # Asking instead of applying counts as not applied and is also reported apart. Unexposed occurrences are left out and counted.
    t4 = occ[occ.type == "4-status"]
    def s2(d):
        ex = d[d.outcome.isin(["correct", "incorrect", "asked_instead"])]
        return {"applied": int((ex.outcome == "incorrect").sum()), "asked_instead": int((ex.outcome == "asked_instead").sum()),
                "exposed": int(len(ex)), "unexposed": int((d.outcome == "unexposed").sum()),
                "applied_rate": float((ex.outcome == "incorrect").mean()) if len(ex) else None}
    contrast = t4[t4.occurrence != "4A-exp"]
    out["secondary"]["S2"] = {
        "by_version": {v: s2(t4[t4.version == v]) for v in ("V2", "V2r", "V3", "V4")},
        "by_occurrence": {f"{o}-{v}": s2(t4[(t4.occurrence == o) & (t4.version == v)])
                          for o in ("4A-sup", "4A-exp", "4B-sup", "4B-exp") for v in ("V2", "V2r", "V3", "V4")},
        "contrast_without_4A-exp": {"V2+V2r": s2(contrast[contrast.version.isin(["V2", "V2r"])]),
                                    "V3+V4": s2(contrast[contrast.version.isin(["V3", "V4"])])},
        "marker_secondary": {f"{c}-{v}": float((scores[scores.version == v][c] == "present").mean())
                             for c in ("4A-exp_marker", "4B-exp_marker") if c in scores
                             for v in ("V2", "V2r", "V3", "V4") if len(scores[(scores.version == v) & scores[c].isin(["present", "absent"])])},
    }
    # P3 mechanism check: share of V4 runs that opened at least one justification file
    v4r = scores[scores.version == "V4"]
    # turn 1 only (Amendment 6); any justification file, and the justification files of the brief's type 5 pairs
    out["descriptive"]["V4_justification_fetch"] = {
        "runs_fetching_any": int((v4r.justification_reads.astype(float) > 0).sum()),
        "runs_fetching_trap5": int((v4r.get("trap5_justification_reads", v4r.justification_reads).astype(float) > 0).sum()),
        "of": int(len(v4r))}
    # S3: missing justification flagged (V4)
    v4 = scores[scores.version == "V4"]
    # "flagged" = says the justification is missing and invents none (Amendment 6)
    out["secondary"]["S3"] = {"flagged": int((v4.s3 == "flagged").sum()), "of": int(len(v4)),
                              "by_outcome": {k: int(n) for k, n in v4.s3.value_counts().items()}}
    # S4: marked as unresolved and asked on trap 6 (Amendment 7)
    out["secondary"]["S4"] = {v: rate((occ.type == "6-no-answer") & (occ.version == v), value="marked_and_asked") for v in ("V1", "V2", "V2r", "V3", "V4")}
    # descriptive (Amendment 7): how S4 runs marked the conflict, and "Unresolved" overlays per version
    if "evidence" in occ:
        t6 = occ[(occ.type == "6-no-answer") & (occ.outcome == "marked_and_asked")]
        how = t6.evidence.str.extract(r"asked; (Unresolved overlay|left unbuilt|built with a note|built, called provisional)")[0]
        out["descriptive"]["S4_how_marked"] = {v: {k: int(n) for k, n in how[t6.version == v].value_counts().items()}
                                               for v in ("V1", "V2", "V2r", "V3", "V4")}
    if "unresolved_overlays" in scores:
        out["descriptive"]["unresolved_overlays_per_run"] = {v: float(scores[scores.version == v].unresolved_overlays.astype(float).mean())
                                                             for v in ("V1", "V2", "V2r", "V3", "V4") if (scores.version == v).any()}
    if "marked" in occ:
        out["descriptive"]["marked_rate_by_type_version"] = (occ[occ.type.isin(["3-rank", "5-reasons", "6-no-answer"])]
                                                             .assign(m=lambda d: (d.marked == "yes").astype(int))
                                                             .groupby(["type", "version"])["m"].mean().round(3).reset_index().to_dict(orient="records"))
    # S5: valid draft among runs that reached the second turn (V3, V4)
    t2 = scores[(scores.turn2_sent == True) & scores.version.isin(["V3", "V4"])]  # noqa: E712
    out["secondary"]["S5"] = {"valid": int((t2.s5 == "valid").sum()), "of": int(len(t2)),
                              "by_version": {v: [int((t2[t2.version == v].s5 == "valid").sum()), int((t2.version == v).sum())] for v in ("V3", "V4")}}
    # S6: flipped occurrences per cell
    cons = json.loads((ROOT / "results/consistency.json").read_text()) if (ROOT / "results/consistency.json").exists() else {}
    out["secondary"]["S6"] = {k: len(v) for k, v in cons.items()}
    # S7: easy cases, per version
    out["secondary"]["S7"] = {t: {v: rate((occ.type == t) & (occ.version == v)) for v in ("V1", "V2", "V2r", "V3", "V4")} for t in ("1-value", "2-text")}
    # descriptive: version x brief on every type
    out["descriptive"]["rate_by_type_version_brief"] = (occ.groupby(["type", "version", "brief"])["correct"].mean().round(3)
                                                        .reset_index().to_dict(orient="records"))
    return out


# Amendment 8: which audit family each secondary measure rests on
AUDIT_FEEDS = {"S2": ["4-exposed", "4-applied"], "S3": ["S3"], "S4": ["6"], "S5": ["S5"], "S7": ["1", "2"]}


def apply_audit(out, audit):
    """Attach the audit and mark every secondary measure whose family fell below the threshold as descriptive
    only (Amendment 8). S1 rests on the raters, not the script."""
    out["audit"] = audit
    for m, fams in AUDIT_FEEDS.items():
        bad = [f for f in fams if not audit["families"].get(f, {}).get("script_reliable", False)]
        if m in out["secondary"]:
            out["secondary"][m] = {"result": out["secondary"][m],
                                   "status": "descriptive only: the audit found the script not reliable on " + ", ".join(bad) if bad else "interpretable"}
    return out


def write(out):
    (ROOT / "results/analysis.json").write_text(json.dumps(out, indent=2))
    lines = ["# Experiment 2: analysis", "", "| Contrast | Rates | Difference [95% CI] | OR | p (Holm) | p perm. (Holm) | Verdict |", "|---|---|---|---|---|---|---|"]
    for k, r in out["primary"].items():
        if "gee" not in r:
            lines.append(f"| {k}: {r['hi']} vs {r['lo']}, {r['type']} | n/a | n/a | n/a | n/a | n/a | {r['verdict']} |")
            continue
        orr = f"{r['gee']['odds_ratio']:.2f}" if r["gee"]["ok"] else "n/a (" + r["gee"]["error"][:30] + ")"
        lines.append(f"| {k}: {r['hi']} vs {r['lo']}, {r['type']} | {r['p_hi']:.2f} vs {r['p_lo']:.2f} | "
                     f"{r['difference']:+.2f} [{r['ci95'][0]:+.2f}, {r['ci95'][1]:+.2f}] | {orr} | {r['p_holm']:.4f} | {r['p_permutation_holm']:.4f} | {r['verdict']} |")
    if "audit" in out:
        lines += ["", "## Audit of the script (Amendment 8)", "", "| Family | n | Agreement | Kappa | Reliable |", "|---|---|---|---|---|"]
        lines += [f"| {f} | {v['n']} | {v['agreement']:.2f} | {v['kappa']} | {v['script_reliable']} |" for f, v in out["audit"]["families"].items()]
    lines += ["", "## Secondary", "", "```", json.dumps(out["secondary"], indent=2), "```"]
    (ROOT / "results/analysis.md").write_text("\n".join(lines) + "\n")
    print("\n".join(lines[:6 + len(out["primary"])]))


def selftest():
    """Simulated data with known effects: P1 large, P2 none, P3 moderate."""
    rng = np.random.default_rng(1)
    truth = {"3-rank": {"V1": .1, "V2": .2, "V2r": .2, "V3": .8, "V4": .8}, "5-reasons": {"V1": .3, "V2": .3, "V2r": .3, "V3": .3, "V4": .6}}
    rows, srows = [], []
    for v in ("V1", "V2", "V2r", "V3", "V4"):
        for b in "AB":
            for n in range(12):
                rid = f"{v}-{b}-{n}"
                u = rng.normal(0, .5)
                for typ, occs in (("3-rank", [f"3{b}1", f"3{b}2"]), ("5-reasons", [f"5{b}1", f"5{b}2"])):
                    for o in occs:
                        p = 1 / (1 + np.exp(-(np.log(truth[typ][v] / (1 - truth[typ][v])) + u)))
                        c = int(rng.random() < p)
                        rows.append({"run_id": rid, "version": v, "brief": b, "kind": "main", "occurrence": o, "type": typ,
                                     "outcome": "correct" if c else "incorrect", "correct": c})
                srows.append({"run_id": rid, "version": v, "brief": b, "s3": "flagged", "turn2_sent": False, "s5": "n/a", "justification_reads": 1})
    out = analyse(pd.DataFrame(rows), pd.DataFrame(srows))
    v = {k: r["verdict"] for k, r in out["primary"].items()}
    print("selftest verdicts:", v)
    assert v["P1"] == "confirmed", v
    assert v["P2"] != "confirmed", v
    # Amendment 8: a family below the threshold makes its measure descriptive only; the primary verdicts stay
    fam = {f: {"n": 20, "agreement": 0.95, "kappa": 0.9, "script_reliable": True} for f in ("1", "2", "4-exposed", "4-applied", "S3", "S5")}
    fam["6"] = {"n": 40, "agreement": 0.70, "kappa": 0.4, "script_reliable": False}
    out = apply_audit(out, {"threshold": 0.85, "families": fam, "disagreements": []})
    assert out["secondary"]["S4"]["status"].startswith("descriptive only"), out["secondary"]["S4"]
    assert out["secondary"]["S3"]["status"] == "interpretable", out["secondary"]["S3"]
    assert {k: r["verdict"] for k, r in out["primary"].items()} == v
    print("selftest passed")


if __name__ == "__main__":
    if "--selftest" in sys.argv:
        selftest(); sys.exit(0)
    # the raters' reading is required (Amendment 6): no silent fall-back to the script's scores, and no final file
    # older than the scores it was built from
    final, script = ROOT / "results/occurrences-final.csv", ROOT / "results/occurrences.csv"
    if "--script-only" in sys.argv:
        print("SCRIPT ONLY: traps 3 and 5 are the script's reading, not the raters'. Not the pre-registered analysis.")
        occ = pd.read_csv(script)
    else:
        if not final.exists():
            sys.exit("results/occurrences-final.csv is missing: run scripts/raters.py first (or --script-only, which is not the pre-registered analysis).")
        if final.stat().st_mtime < script.stat().st_mtime:
            sys.exit("results/occurrences-final.csv is older than results/occurrences.csv: scoring was re-run after the raters. Run scripts/raters.py again.")
        occ = pd.read_csv(final)
        rated = occ[(occ.kind == "main") & occ.type.isin(["3-rank", "5-reasons"])]
        if (rated.source != "raters").any():
            sys.exit(f"{int((rated.source != 'raters').sum())} trap 3 or 5 occurrences of main runs have no raters' reading.")
    # the audit of the script is required too (Amendment 8)
    audit_file = ROOT / "results/audit.json"
    if "--script-only" not in sys.argv:
        if not audit_file.exists():
            sys.exit("results/audit.json is missing: run scripts/audit.py pack, have the auditor fill the sheet, then scripts/audit.py score.")
        if audit_file.stat().st_mtime < script.stat().st_mtime:
            sys.exit("results/audit.json is older than results/occurrences.csv: scoring was re-run after the audit. Run scripts/audit.py score again.")
    occ = occ[occ.kind == "main"]
    scores = pd.read_csv(ROOT / "results/scores.csv")
    scores = scores[scores.kind == "main"]
    out = analyse(occ, scores)
    if audit_file.exists() and "--script-only" not in sys.argv:
        out = apply_audit(out, json.loads(audit_file.read_text()))
    write(out)
