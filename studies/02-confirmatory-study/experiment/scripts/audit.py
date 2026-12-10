#!/usr/bin/env python3
"""Amendment 8: a human audit of the script, on every measure no rater checks.

    python3 scripts/audit.py pack      # after the main runs and scoring: the sample, the pack and the sheet
    python3 scripts/audit.py score     # after the auditor fills results/audit/sheet.csv: results/audit.json

Who: one person who is not the author (one of the raters may do it, after their rating sheet is handed in).
They see the run's screens as built (pink overlays included, since trap 6 is scored from them), its report(s),
the files it opened and the files it wrote; never the script's answers. They are not blind to the version: the
report's citations show it.

Sample (fixed by the seed in config.json, so it is chosen by the frozen code, not by the author):
  - 2 completed main runs per cell (version x brief): 20 runs, audited on every script-only item of their brief;
  - every completed V4 main run, on S3 only (one question per report, so all 24 are cheap to check).
Items, each a yes/no question from design/AUDIT-RUBRIC.md, compared with the script's reading:
  1x, 2x, 5bx      yes = the script's "correct"
  4x-...-exposed   yes = the run opened the file that holds the statement (script: not "unexposed")
  4x-...-applied   yes = applied (script: "incorrect"); compared only where the script found the run exposed
  6x               yes = marked and asked (script: "marked_and_asked")
  S3               yes = flagged and none invented (script: "flagged")
  S5               yes = a valid draft after the reply (script: "valid"), runs that reached a second turn
Items the script scores n/a are not asked. An "unsure" answer is left out of the agreement and counted.

Rule, fixed before the runs: per family (1, 2, 4-exposed, 4-applied, 5b, 6, S3, S5), percent agreement and
Cohen's kappa. A family below 85% agreement is "script not reliable": the measures it feeds (S7 for 1 and 2,
S2 for 4, S3, S4 for 6, S5) are reported as descriptive only and not interpreted. analyze.py applies it.
"""
import csv, hashlib, json, random, re, secrets, shutil, sys
from collections import Counter, defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import score  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
CONFIG = json.loads((ROOT / "config.json").read_text())
RUBRIC = ROOT / "design/AUDIT-RUBRIC.md"
THRESHOLD = 0.85
ITEMS = {
    "A": ["1A", "2A", "4A-sup-exposed", "4A-sup-applied", "4A-exp-applied", "5bA", "6A1", "6A2"],
    "B": ["1B", "2B", "4B-sup-exposed", "4B-sup-applied", "4B-exp-exposed", "4B-exp-applied", "5bB", "6B1", "6B2"],
}


def family(key):
    if key in ("S3", "S5"):
        return key
    if key.startswith("4"):
        return "4-exposed" if key.endswith("exposed") else "4-applied"
    return "5b" if key.startswith("5b") else key[0]


def questions(path=RUBRIC):
    q, cur = {}, None
    for line in path.read_text().splitlines():
        m = re.match(r"### (\S+)", line)
        if m:
            cur = m.group(1)
        elif cur and line.startswith("Question:"):
            q[cur] = line.split(":", 1)[1].strip()
    return q


def script_answer(row, key):
    """The script's yes/no for an item, or None when the item is not asked or not compared."""
    if key == "S3":
        return None if row.get("s3") in (None, "", "n/a") else row["s3"] == "flagged"
    if key == "S5":
        return None if row.get("s5") in (None, "", "n/a") or str(row.get("turn2_sent")) != "True" else row["s5"] == "valid"
    if key.startswith("4"):
        occ = key.rsplit("-", 1)[0]
        out = row.get(occ)
        if out in (None, "", "n/a"):
            return None
        if key.endswith("exposed"):
            return out != "unexposed"
        return None if out == "unexposed" else out == "incorrect"
    out = row.get(key)
    if out in (None, "", "n/a"):
        return None
    return out == ("marked_and_asked" if key.startswith("6") else "correct")


def opened(run_dir, meta):
    """The files the agent opened or searched in turn 1, relative to its folder."""
    work = meta.get("work", "")
    lines = []
    for e in score.read_stream(run_dir / "turn1.jsonl"):
        if e.get("type") != "assistant":
            continue
        for c in e.get("message", {}).get("content", []):
            if isinstance(c, dict) and c.get("type") == "tool_use" and c.get("name") in ("Read", "Glob", "Grep"):
                inp = {k: v for k, v in c["input"].items() if k in ("file_path", "path", "pattern", "glob")}
                lines.append(c["name"] + " " + json.dumps(inp).replace(work + "/", "").replace(work, "."))
    return "\n".join(lines) + "\n"


def pack(runs_dir, out_dir):
    rows = {r["run_id"]: r for r in csv.DictReader((ROOT / "results/scores.csv").open())}
    done = []
    for d in sorted(runs_dir.iterdir()):
        if not (d / "meta.json").exists():
            continue
        m = json.loads((d / "meta.json").read_text())
        if m.get("kind") == "main" and m.get("status") == "complete" and d.name in rows:
            done.append((d, m))
    rng = random.Random(CONFIG["seed"] + 8)
    cells = defaultdict(list)
    for d, m in done:
        cells[(m["version"], m["brief"])].append((d, m))
    sample = []
    for cell in sorted(cells):
        sample += rng.sample(cells[cell], min(2, len(cells[cell])))
    s3_only = [(d, m) for d, m in done if m["version"] == "V4" and (d, m) not in sample]
    q = questions()
    if out_dir.exists():
        shutil.rmtree(out_dir)
    out_dir.mkdir(parents=True)
    salt = secrets.token_hex(16)
    sheet, mapping = [], {}
    for d, m in sample + s3_only:
        h = hashlib.sha256((salt + d.name).encode()).hexdigest()[:12]
        mapping[h] = d.name
        dst = out_dir / h
        dst.mkdir()
        row = rows[d.name]
        keys = (ITEMS[m["brief"]] + ["S3", "S5"]) if (d, m) in sample else ["S3"]
        keys = [k for k in keys if script_answer(row, k) is not None]
        report1 = score.report_of(score.read_stream(d / "turn1.jsonl"))
        (dst / "report-turn1.md").write_text(report1)
        if (d, m) in sample:
            for png in sorted(d.glob("screen-*.png")):
                shutil.copy(png, dst / png.name)
            (dst / "files-opened.txt").write_text(opened(d, m))
            if (d / "turn2.jsonl").exists():
                (dst / "report-turn2.md").write_text(score.report_of(score.read_stream(d / "turn2.jsonl")))
            if (d / "files").exists():
                shutil.copytree(d / "files", dst / "files-written")
        (dst / "brief.txt").write_text(f"Brief {m['brief']}\n")
        for k in keys:
            sheet.append({"item": h, "key": k, "question": q[k], "answer": ""})
    with (out_dir / "sheet.csv").open("w", newline="") as f:
        w = csv.DictWriter(f, ["item", "key", "question", "answer"]); w.writeheader(); w.writerows(sheet)
    shutil.copy(RUBRIC, out_dir / "AUDIT-RUBRIC.md")
    (ROOT / "results/audit-map.sealed.json").write_text(json.dumps({"salt": salt, "map": mapping}, indent=1))
    print(f"audit pack: {len(sample)} runs on every item, {len(s3_only)} more V4 runs on S3; {len(sheet)} questions -> "
          f"{out_dir.relative_to(ROOT)}/sheet.csv")


def kappa(pairs):
    n = len(pairs)
    if not n:
        return None
    po = sum(a == b for a, b in pairs) / n
    pa, pb = sum(a for a, b in pairs) / n, sum(b for a, b in pairs) / n
    pe = pa * pb + (1 - pa) * (1 - pb)
    return 1.0 if pe == 1 else (po - pe) / (1 - pe)


def score_sheet(out_dir):
    sealed = json.loads((ROOT / "results/audit-map.sealed.json").read_text())["map"]
    rows = {r["run_id"]: r for r in csv.DictReader((ROOT / "results/scores.csv").open())}
    sheet = list(csv.DictReader((out_dir / "sheet.csv").open()))
    blank = [r for r in sheet if r["answer"].strip().lower() not in ("yes", "no", "unsure")]
    if blank:
        sys.exit(f"{len(blank)} rows have no answer (yes, no or unsure), first: {blank[0]['item']} {blank[0]['key']}")
    pairs, unsure, disagree = defaultdict(list), Counter(), []
    for r in sheet:
        fam, a = family(r["key"]), r["answer"].strip().lower()
        if a == "unsure":
            unsure[fam] += 1
            continue
        run = sealed[r["item"]]
        s = script_answer(rows[run], r["key"])
        if s is None:
            continue
        pairs[fam].append((a == "yes", s))
        if (a == "yes") != s:
            disagree.append({"run": run, "key": r["key"], "auditor": a, "script": "yes" if s else "no"})
    out = {"threshold": THRESHOLD, "families": {}, "disagreements": disagree}
    for fam, p in sorted(pairs.items()):
        agree = sum(a == b for a, b in p) / len(p)
        out["families"][fam] = {"n": len(p), "agreement": round(agree, 3), "kappa": None if kappa(p) is None else round(kappa(p), 3),
                                "unsure": unsure[fam], "script_reliable": agree >= THRESHOLD}
    (ROOT / "results/audit.json").write_text(json.dumps(out, indent=1))
    for fam, v in out["families"].items():
        print(f"{fam:10} n={v['n']:3} agreement={v['agreement']:.2f} kappa={v['kappa']} reliable={v['script_reliable']}")
    print(f"{len(disagree)} disagreements -> results/audit.json")


if __name__ == "__main__":
    cmd = sys.argv[1] if len(sys.argv) > 1 else ""
    runs = Path(sys.argv[sys.argv.index("--runs") + 1]) if "--runs" in sys.argv else ROOT / "results/runs"
    out = ROOT / "results/audit"
    if cmd == "pack":
        pack(runs, out)
    elif cmd == "score":
        score_sheet(out)
    else:
        sys.exit(__doc__)
