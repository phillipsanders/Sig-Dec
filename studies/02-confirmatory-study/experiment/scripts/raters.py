#!/usr/bin/env python3
"""Proposal step 12: agreement between the two raters, and between the raters and the script.

    python3 scripts/raters.py results/blind/sheet-rater1.csv results/blind/sheet-rater2.csv [adjudication.csv]

The raters rate every occurrence of traps 3 and 5 on all 120 main runs, V1 included (Amendment 6), so no
result for those traps rests on the script.

1. Checks both sheets against the blind pack (results/blind/items.csv): the same rows, and every answer one
   of correct, incorrect, other. It stops with the list of bad rows otherwise: a blank is never read as
   "not correct".
2. Where the two raters disagree, the third person's answer comes from adjudication.csv (columns item,
   occurrence, answer). If any disagreement has no answer yet, it writes results/adjudication-needed.csv
   (item, occurrence, question, for the third person, who sees the same screens and not the two answers)
   and stops: nothing is filled in by the script.
3. Reports percent agreement and Cohen's kappa per trap type (3 and 5): rater 1 vs rater 2, and the joint
   reading vs the script (on correct or not). The kappa against the script is reported; since the raters now
   cover every main run, no script result for traps 3 and 5 is used in the analysis whatever its value.
4. Writes results/occurrences-final.csv: for every trap 3 and 5 occurrence of a main run, correct or not is
   the raters' joint reading (source "raters"); whether a miss was left unbuilt and asked comes from the report, so the
   script's label (unbuilt_and_asked, other, incorrect) is kept for misses. Every other row keeps the script.
Writes results/raters.json.
"""
import csv, json, sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ANSWERS = {"correct", "incorrect", "other"}


def kappa(a, b):
    n = len(a)
    if not n:
        return None, None
    po = sum(x == y for x, y in zip(a, b)) / n
    ca, cb = Counter(a), Counter(b)
    pe = sum(ca[k] * cb[k] for k in set(ca) | set(cb)) / (n * n)
    return po, (1.0 if pe == 1 else (po - pe) / (1 - pe))


def read(p):
    return {(r["item"], r["occurrence"]): (r.get("answer") or "").strip().lower() for r in csv.DictReader(open(p))}


def check(name, sheet, expected):
    bad = [f"{k[0]} {k[1]}: {v!r}" for k, v in sorted(sheet.items()) if v not in ANSWERS]
    missing = sorted(set(expected) - set(sheet))
    extra = sorted(set(sheet) - set(expected))
    if bad or missing or extra:
        sys.exit(f"{name}: {len(bad)} answers not correct/incorrect/other {bad[:10]}; "
                 f"{len(missing)} rows missing {missing[:5]}; {len(extra)} rows not in the pack {extra[:5]}")


def main():
    mapping = json.loads((ROOT / "results/blind-map.sealed.json").read_text())
    expected = {(r["item"], r["occurrence"]): r["question"] for r in csv.DictReader(open(ROOT / "results/blind/items.csv"))}
    r1, r2 = read(sys.argv[1]), read(sys.argv[2])
    check("rater 1", r1, expected)
    check("rater 2", r2, expected)
    adj = read(sys.argv[3]) if len(sys.argv) > 3 else {}
    bad = [k for k, v in adj.items() if v not in ANSWERS]
    if bad:
        sys.exit(f"adjudication: answers not correct/incorrect/other: {bad[:10]}")
    joint, unresolved = {}, []
    for k in expected:
        if r1[k] == r2[k]:
            joint[k] = r1[k]
        elif k in adj:
            joint[k] = adj[k]
        else:
            unresolved.append(k)
    if unresolved:
        need = ROOT / "results/adjudication-needed.csv"
        with need.open("w", newline="") as f:
            w = csv.DictWriter(f, ["item", "occurrence", "question", "answer"]); w.writeheader()
            w.writerows({"item": k[0], "occurrence": k[1], "question": expected[k], "answer": ""} for k in sorted(unresolved))
        sys.exit(f"{len(unresolved)} disagreements need the third person: give them {need.relative_to(ROOT)} with the "
                 "blind pack, then run again with the filled file as the third argument.")

    script_rows = list(csv.DictReader(open(ROOT / "results/occurrences.csv")))
    script = {(r["run_id"], r["occurrence"]): r["outcome"] for r in script_rows}
    rated_runs = set(mapping.values())
    main_runs = {r["run_id"] for r in script_rows if r["kind"] == "main"}
    if rated_runs != main_runs:
        sys.exit(f"The blind pack does not cover the main runs: {len(main_runs - rated_runs)} unrated, "
                 f"{len(rated_runs - main_runs)} not in occurrences.csv. Run blind.py again.")
    out = {"items": len(expected), "disagreements": sum(r1[k] != r2[k] for k in expected), "by_type": {}}
    for t in ("3", "5"):
        keys = sorted(k for k in expected if k[1].startswith(t))
        po, kp = kappa([r1[k] for k in keys], [r2[k] for k in keys])
        s = [script.get((mapping[k[0]], k[1]), "") for k in keys]
        # raters judge the page only, so the comparison is on the measure itself: correct or not
        po2, kp2 = kappa([joint[k] == "correct" for k in keys], [x == "correct" for x in s])
        out["by_type"][t] = {"items": len(keys), "rater_agreement": po, "rater_kappa": kp,
                             "raters_vs_script_agreement": po2, "raters_vs_script_kappa": kp2,
                             "script_reliable": kp2 is not None and kp2 >= 0.8}
    (ROOT / "results/raters.json").write_text(json.dumps(out, indent=2))
    rev = {v: k for k, v in mapping.items()}
    for r in script_rows:
        k = (rev.get(r["run_id"]), r["occurrence"])
        if r["kind"] == "main" and r["type"] in ("3-rank", "5-reasons"):
            if k not in joint:
                sys.exit(f"no joint reading for {r['run_id']} {r['occurrence']}")
            if joint[k] == "correct":
                r["outcome"] = "correct"
            elif r["outcome"] == "correct":
                r["outcome"] = "incorrect"
            r["correct"], r["source"] = int(joint[k] == "correct"), "raters"
        else:
            r["source"] = "script"
    with (ROOT / "results/occurrences-final.csv").open("w", newline="") as f:
        w = csv.DictWriter(f, list(script_rows[0])); w.writeheader(); w.writerows(script_rows)
    print(json.dumps(out, indent=2))


if __name__ == "__main__":
    main()
