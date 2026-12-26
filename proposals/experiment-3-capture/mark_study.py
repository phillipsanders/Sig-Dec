#!/usr/bin/env python3
"""Blind persona marking of a sample of classified human turns, then agreement with the model's verdicts.

    python3 mark_study.py <turns.json> <context.md> <out-dir> [--n 30] [--model MODEL]

Each persona labels every sampled turn WITHOUT seeing the model's verdict. Agreement is computed afterwards.
"""
import json, random, subprocess, sys, collections, itertools
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

turns_f, ctx_f, out = Path(sys.argv[1]), Path(sys.argv[2]), Path(sys.argv[3]); out.mkdir(parents=True, exist_ok=True)
N = int(sys.argv[sys.argv.index("--n") + 1]) if "--n" in sys.argv else 30
MODEL = sys.argv[sys.argv.index("--model") + 1] if "--model" in sys.argv else "claude-opus-5-5"
WORK = out / "work"; WORK.mkdir(exist_ok=True)
turns = json.loads(turns_f.read_text()); ctx = ctx_f.read_text()[:6000]

# stratified sample: corrections and rejections, stated decisions, other judgements, requests, the rest
random.seed(11)
strata = [lambda t: t.get("act") in ("correction of AI work", "rejection of AI proposal", "manual change reported"),
          lambda t: t.get("act") == "decision stated",
          lambda t: t.get("judgement") is True,
          lambda t: t.get("act") == "request",
          lambda t: True]
quota = [7, 4, 6, 7, 6]
picked, used = [], set()
for f, q in zip(strata, quota):
    pool = [t for t in turns if f(t) and t["n"] not in used]
    for t in random.sample(pool, min(q, len(pool))): picked.append(t); used.add(t["n"])
picked = sorted(picked[:N], key=lambda t: t["n"])
(out / "sample.json").write_text(json.dumps(picked, indent=1, ensure_ascii=False))

PERSONAS = {
 "practitioner": "You are the design system manager who did this work with the AI. Pragmatic. You know what you meant. "
                 "You would only want something recorded if it would save you from correcting the AI again.",
 "client-owner": "You are the client's design system owner. You care about authority: nothing is a decision for the "
                 "product unless the right person could sign it, and agency-side working habits are not product decisions.",
 "researcher":   "You are an organisational decision researcher (Simon, March, Luhmann). You are strict about definitions: "
                 "a judgement is a call that nothing settled, that could have gone otherwise, and that later work will rest on. "
                 "A one-off instruction or a status request is not one, however firmly worded.",
 "tool-builder": "You are the engineer building the tool that will capture judgements automatically. False positives cost "
                 "people time in review; false negatives lose knowledge. You label what the tool SHOULD flag.",
}
SCHEMA = """For each numbered turn (the AI's previous message is given for context), answer with a JSON array only:
{"n": <number>,
 "act": "request" | "correction of AI work" | "rejection of AI proposal" | "approval" | "preference or taste" |
        "decision stated" | "manual change reported" | "information given" | "question or status" | "process instruction",
 "judgement": true | false   (a call nothing already settled, someone could have made differently, that will come up again),
 "kind": "constraint" | "convention" | "trade-off" | "preference" | "correction" | "request" | "working rule" | "none",
 "reach": "this task only" | "future work",
 "record_as": "nothing" | "judgement log" | "decision to sign" | "agent working rule",
 "note": "<one short sentence, only if the case is borderline>"}"""

items_txt = "\n\n".join(f"TURN {t['n']}\nAI BEFORE: {t['before']}\nPERSON: {t['human']}" for t in picked)


def label(name):
    f = out / f"labels-{name}.json"
    if f.exists(): return json.loads(f.read_text())
    system = (PERSONAS[name] + "\n\nContext about the mission (for understanding only):\n" + ctx + "\n\n" + SCHEMA)
    cmd = ["claude", "-p", "--model", MODEL, "--output-format", "json", "--tools", "", "--strict-mcp-config",
           "--setting-sources", "", "--system-prompt", system]
    for _ in range(3):
        try:
            r = subprocess.run(cmd, cwd=WORK, input=items_txt, capture_output=True, text=True, timeout=900)
            d = json.loads(r.stdout); t = d["result"]; a, b = t.find("["), t.rfind("]")
            labs = json.loads(t[a:b + 1]); f.write_text(json.dumps(labs, indent=1, ensure_ascii=False))
            (out / f"cost-{name}.txt").write_text(str(d.get("total_cost_usd", 0))); return labs
        except Exception as e:  # noqa: BLE001
            print("retry", name, e, file=sys.stderr)
    return []


with ThreadPoolExecutor(4) as ex: L = dict(zip(PERSONAS, ex.map(label, PERSONAS)))
L = {k: {int(x["n"]): x for x in v if isinstance(x, dict) and "n" in x} for k, v in L.items()}
M = {t["n"]: {"act": t.get("act"), "judgement": t.get("judgement"), "kind": t.get("judgement_kind"), "reach": t.get("reach")}
     for t in picked}


def norm_kind(x, j):
    return "none" if not j else str(x or "none").split(":")[0].strip()


def agree(a, b, field):
    ok = n = 0
    for k in M:
        if k in a and k in b:
            va, vb = a[k].get(field), b[k].get(field)
            if field == "kind": va, vb = norm_kind(va, a[k].get("judgement")), norm_kind(vb, b[k].get("judgement"))
            n += 1; ok += (va == vb)
    return round(ok / n, 2) if n else None


fields = ["judgement", "act", "kind", "reach"]
res = {"sample": len(picked), "model": MODEL,
       "model_vs_persona": {p: {f: agree(M, L[p], f) for f in fields} for p in L},
       "persona_vs_persona": {f"{a}~{b}": {f: agree(L[a], L[b], f) for f in fields} for a, b in itertools.combinations(L, 2)}}
# majority of personas, and the model against it
maj = {}
for k in M:
    votes = [L[p][k] for p in L if k in L[p]]
    if not votes: continue
    m = {}
    for f in fields + ["record_as"]:
        vals = [norm_kind(v.get("kind"), v.get("judgement")) if f == "kind" else v.get(f) for v in votes]
        m[f] = collections.Counter(map(str, vals)).most_common(1)[0][0]
        m[f + "_votes"] = dict(collections.Counter(map(str, vals)))
    maj[k] = m
res["model_vs_majority"] = {f: round(sum(1 for k in maj if str(M[k][f] if f != "kind" else norm_kind(M[k]["kind"], M[k]["judgement"])) == maj[k][f]) / len(maj), 2) for f in fields}
res["majority_record_as"] = dict(collections.Counter(m["record_as"] for m in maj.values()))
res["unanimous_judgement"] = sum(1 for m in maj.values() if len(m["judgement_votes"]) == 1)
res["cost_usd"] = round(sum(float((out / f"cost-{p}.txt").read_text()) for p in PERSONAS if (out / f"cost-{p}.txt").exists()), 3)
(out / "agreement.json").write_text(json.dumps(res, indent=1))
# the sheet
rows = ["n,person_said,model_act,model_judgement,model_kind,model_reach," + ",".join(f"{p}_judgement,{p}_kind,{p}_record_as" for p in PERSONAS) + ",majority_judgement,majority_record_as,model_agrees_with_majority"]
for t in picked:
    k = t["n"]; m = M[k]; q = lambda s: '"' + str(s).replace('"', "'").replace("\n", " ")[:300] + '"'
    per = ",".join(f"{L[p].get(k, {}).get('judgement')},{norm_kind(L[p].get(k, {}).get('kind'), L[p].get(k, {}).get('judgement'))},{L[p].get(k, {}).get('record_as')}" for p in PERSONAS)
    mj = maj.get(k, {})
    rows.append(f"{k},{q(t['human'])},{m['act']},{m['judgement']},{norm_kind(m['kind'], m['judgement'])},{m['reach']},{per},{mj.get('judgement')},{mj.get('record_as')},{str(m['judgement']) == mj.get('judgement')}")
(out / "marking-sheet.csv").write_text("\n".join(rows) + "\n")
print(json.dumps(res, indent=1))
