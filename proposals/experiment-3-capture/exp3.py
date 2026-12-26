#!/usr/bin/env python3
"""Experiment 3: how should decisions be captured from a stream of choices?

    python3 exp3.py learn      # learning phase: builder + owner persona, 8 tasks per world
    python3 exp3.py capture    # every capture arm reads the SAME learning sessions
    python3 exp3.py review     # weekly review for the levels arms (C, D)
    python3 exp3.py test       # fresh builders on 6 new briefs, one folder per arm
    python3 exp3.py rate       # blind rater scores each test spec against the hidden rubric
    python3 exp3.py map        # maps each folder's decisions to the hidden house book
    python3 exp3.py analyze    # writes runs/<label>/RESULTS.md
    python3 exp3.py all        # everything above, in order
    python3 exp3.py field <transcript.txt>   # capture arms over a real transcript, plus a rating sheet

Every step is resumable: an output file that exists is not redone. Settings: config.json (or --config).
Arms: N no folder · A record every decision · B strict definition only · C levels, logged in the
working session, promoted at review · Cp as C plus unpromoted judgements shown as precedent ·
D levels, harvested by a fresh reader from the transcript · O the true house book (ceiling).
"""
import json, re, subprocess, sys, uuid, time, os, collections, statistics
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import yaml

HERE = Path(__file__).resolve().parent
args = sys.argv[1:]
cfg_path = HERE / "config.json"
if "--config" in args:
    i = args.index("--config"); cfg_path = Path(args[i + 1]); del args[i:i + 2]
CFG = json.loads(cfg_path.read_text())
RUN = HERE / "runs" / CFG["label"]
WORK = Path(CFG["workdir"]); WORK.mkdir(parents=True, exist_ok=True)
P = {p.stem: p.read_text() for p in (HERE / "prompts").glob("*.md")}
BOOK = yaml.safe_load((HERE / "world/house-book.yaml").read_text())["items"]
LEARN = yaml.safe_load((HERE / "world/learning/briefs.yaml").read_text())
TEST = yaml.safe_load((HERE / "world/test/briefs.yaml").read_text())
PREMISE = {k for k, v in BOOK.items() if v["type"] in ("recurring", "conditional", "boundary")}
ONEOFF = {k for k, v in BOOK.items() if v["type"] == "one-off"}


# ---------------------------------------------------------------- model calls
def claude(prompt, system, role, session_id=None, resume=None, fork=False):
    cmd = ["claude", "-p", "--model", CFG["models"][role], "--output-format", "json",
           "--tools", "", "--strict-mcp-config", "--setting-sources", "", "--system-prompt", system]
    if session_id: cmd += ["--session-id", session_id]
    if resume: cmd += ["--resume", resume]
    if fork: cmd += ["--fork-session"]
    for attempt in range(3):
        try:
            out = subprocess.run(cmd, cwd=WORK, input=prompt, capture_output=True, text=True, timeout=CFG["timeout_s"])
            d = json.loads(out.stdout)
            if d.get("is_error"): raise RuntimeError(d.get("result"))
            return {"text": d["result"], "session_id": d["session_id"], "cost": d.get("total_cost_usd", 0.0),
                    "usage": d.get("usage", {}), "role": role}
        except Exception as e:  # noqa: BLE001
            err = e; time.sleep(5 * (attempt + 1))
    raise RuntimeError(f"claude call failed after 3 tries: {err}")


def extract_json(text):
    m = re.findall(r"```(?:json)?\s*(.*?)```", text, re.S)
    for cand in (m[::-1] if m else []) + [text]:
        for opener, closer in (("[", "]"), ("{", "}")):
            a, b = cand.find(opener), cand.rfind(closer)
            if a != -1 and b > a:
                try: return json.loads(cand[a:b + 1])
                except json.JSONDecodeError: pass
    raise ValueError("no JSON found: " + text[:200])


def save(path, obj):
    path.parent.mkdir(parents=True, exist_ok=True); path.write_text(json.dumps(obj, indent=2, ensure_ascii=False))


def load(path): return json.loads(path.read_text())


def pmap(fn, jobs):
    with ThreadPoolExecutor(CFG["parallel"]) as ex:
        for _ in ex.map(fn, jobs): pass


def worlds(): return [RUN / f"w{k}" for k in range(1, CFG["worlds"] + 1)]


# ---------------------------------------------------------------- learning phase
def beliefs_for(task):
    lines = []
    for k, v in BOOK.items():
        if task in v["learn"]:
            lines.append(f"- {k}: {v['rule']} (Your reason: {v['why']})")
    return "\n".join(lines)


def learn_one(job):
    w, t = job; out = w / "learn" / f"{t}.json"
    if out.exists(): return
    sid = str(uuid.uuid4()); b = LEARN[t]
    spec = claude(b["brief"], P["builder"], "builder", session_id=sid)
    style = P["persona-terse"] if CFG.get("persona_style", "explicit") == "terse" else ""
    fb = claude("The specification to review:\n\n" + spec["text"], P["persona"] + beliefs_for(t) + style, "persona")
    feedback, _, log = fb["text"].partition("===LOG===")
    try: log = extract_json(log)
    except ValueError: log = {"raised": [], "taste": [], "unparsed": log.strip()}
    rev = claude(feedback.strip() + "\n\nPlease revise the specification.", P["builder"], "builder", resume=sid)
    save(out, {"task": t, "session": sid, "brief": b["brief"], "spec": spec["text"], "feedback": feedback.strip(),
               "log": log, "revision": rev["text"], "costs": [spec["cost"], fb["cost"], rev["cost"]]})
    print("learned", w.name, t, flush=True)


def transcript(rec):
    return (f"PRODUCT OWNER (brief):\n{rec['brief']}\n\nAI ASSISTANT (specification):\n{rec['spec']}\n\n"
            f"PRODUCT OWNER (review):\n{rec['feedback']}\n\nAI ASSISTANT (revision):\n{rec['revision']}")


# ---------------------------------------------------------------- capture
CAPTURE_ARMS = ["A", "B", "C", "D"]


def capture_one(job):
    w, arm, t = job; out = w / "capture" / arm / f"{t}.json"
    if out.exists(): return
    rec = load(w / "learn" / f"{t}.json")
    if arm == "D":
        r = claude("Transcript:\n\n" + transcript(rec), P["capture-D"], "harvester")
    else:  # in the working session itself (forked, so arms do not see each other)
        r = claude(P[f"capture-{arm}"], P["builder"], "capture", resume=rec["session"], fork=True)
    try: items = extract_json(r["text"])
    except ValueError: items = []
    save(out, {"task": t, "arm": arm, "items": items if isinstance(items, list) else [], "cost": r["cost"], "raw": r["text"]})
    print("captured", w.name, arm, t, flush=True)


def review_one(job):
    w, arm = job; out = w / "review" / f"{arm}.json"
    if out.exists(): return
    log, n = [], 0
    for t in LEARN:
        for it in load(w / "capture" / arm / f"{t}.json")["items"]:
            n += 1; it = dict(it); it["id"] = f"J-{n}"; it["task"] = t; log.append(it)
    r = claude(json.dumps(log, indent=1, ensure_ascii=False), P["review"], "review")
    try: res = extract_json(r["text"])
    except ValueError: res = {"decisions": [], "kept_as_judgements": []}
    save(out, {"arm": arm, "log": log, "result": res, "cost": r["cost"]})
    print("reviewed", w.name, arm, flush=True)


# ---------------------------------------------------------------- folders
def folder(w, arm):
    """Returns (decisions, precedent) for an arm."""
    if arm == "N": return [], []
    if arm == "O":
        return [{"statement": v["rule"], "rank": "MUST" if v["type"] == "boundary" else "SHOULD",
                 "because": v["why"], "applies_when": v.get("applies_when", "")}
                for k, v in BOOK.items() if k in PREMISE], []
    if arm in ("A", "B"):
        return [d for t in LEARN for d in load(w / "capture" / arm / f"{t}.json")["items"] if isinstance(d, dict)], []
    base = "C" if arm == "Cp" else arm
    rv = load(w / "review" / f"{base}.json")
    decs = rv["result"].get("decisions", [])
    prec = []
    if arm == "Cp":
        kept = set(rv["result"].get("kept_as_judgements", []))
        prec = [j for j in rv["log"] if j["id"] in kept]
    return decs, prec


def render(decs, prec):
    if not decs and not prec: return "No team decisions have been recorded for this product."
    order = {"MUST": 0, "SHOULD": 1, "MAY": 2}
    out = ["Team decisions (signed). Follow them; the stricter rank wins when two disagree."]
    for i, d in enumerate(sorted(decs, key=lambda d: order.get(str(d.get("rank", "SHOULD")).upper(), 1)), 1):
        out.append(f"\nDEC-{i:03d} · {d.get('rank', 'SHOULD')}\n{d.get('statement', '')}")
        if d.get("applies_when"): out.append(f"Applies when: {d['applies_when']}")
        if d.get("because"): out.append(f"Because: {d['because']}")
    if prec:
        out.append("\nEarlier judgements (precedent, NOT rules). Follow one only where it clearly fits this task, "
                   "and say so in 'Decisions applied'. A signed decision or the brief always wins.")
        for j in prec: out.append(f"- {j['id']}: {j.get('call', '')} (why: {j.get('why') or 'not given'})")
    return "\n".join(out)


# ---------------------------------------------------------------- test and rating
def test_one(job):
    w, arm, q, rep = job; out = w / "test" / arm / f"{q}-r{rep}.json"
    if out.exists(): return
    decs, prec = folder(w, arm)
    prompt = f"Task brief:\n{TEST[q]['brief']}\n\n{render(decs, prec)}"
    r = claude(prompt, P["builder"], "builder")
    save(out, {"arm": arm, "q": q, "rep": rep, "spec": r["text"], "cost": r["cost"], "folder_size": len(decs), "precedent": len(prec)})
    print("tested", w.name, arm, q, rep, flush=True)


def rate_one(path):
    out = path.with_suffix(".rated.json")
    if out.exists(): return
    rec = load(path); rub = TEST[rec["q"]]["rubric"]
    prompt = "Rubric:\n" + "\n".join(f"{k}: {v}" for k, v in rub.items()) + "\n\nSpecification:\n" + rec["spec"]
    r = claude(prompt, P["rater"], "rater")
    try: v = extract_json(r["text"])
    except ValueError: v = {}
    save(out, {"verdicts": v, "cost": r["cost"]})


def map_one(job):
    w, arm = job; out = w / "map" / f"{arm}.json"
    if out.exists() or arm in ("N", "O"): return
    decs, _ = folder(w, arm)
    if not decs: save(out, {"mapping": [], "cost": 0}); return
    beliefs = "\n".join(f"{k}: {v['rule']}" for k, v in BOOK.items())
    recorded = "\n".join(f"{i}. {d.get('statement', '')}" for i, d in enumerate(decs, 1))
    r = claude(f"True beliefs:\n{beliefs}\n\nRecorded decisions:\n{recorded}", P["mapper"], "mapper")
    try: m = extract_json(r["text"])
    except ValueError: m = []
    save(out, {"mapping": m, "cost": r["cost"]})


# ---------------------------------------------------------------- analysis
def analyze():
    rows, lines = [], []
    arms = CFG["arms"]
    acc = collections.defaultdict(lambda: [0, 0]); over = collections.defaultdict(lambda: [0, 0])
    per_item = collections.defaultdict(lambda: [0, 0])
    size, cost_cap, cost_test, mapping = collections.defaultdict(list), collections.Counter(), collections.Counter(), {}
    for w in worlds():
        for arm in arms:
            decs, prec = folder(w, arm) if (arm in ("N", "O") or (w / "capture").exists()) else ([], [])
            size[arm].append((len(decs), len(prec), len(render(decs, prec).split())))
            if arm in CAPTURE_ARMS:
                cost_cap[arm] += sum(load(p)["cost"] for p in (w / "capture" / arm).glob("*.json"))
            if arm in ("C", "D") and (w / "review" / f"{arm}.json").exists():
                cost_cap[arm] += load(w / "review" / f"{arm}.json")["cost"]
            for p in (w / "test" / arm).glob("*-r*.rated.json"):
                v = load(p)["verdicts"]
                for item, res in v.items():
                    verdict = str(res.get("verdict", "")).upper() if isinstance(res, dict) else str(res).upper()
                    if verdict not in ("PASS", "FAIL"): continue
                    ok = verdict == "PASS"
                    if item in PREMISE: acc[arm][0] += ok; acc[arm][1] += 1
                    if item in ONEOFF: over[arm][0] += (not ok); over[arm][1] += 1
                    per_item[(arm, item)][0] += ok; per_item[(arm, item)][1] += 1
            for p in (w / "test" / arm).glob("*-r?.json"):
                cost_test[arm] += load(p)["cost"]
            mp = w / "map" / f"{arm}.json"
            if mp.exists():
                m = load(mp)["mapping"]; mapping.setdefault(arm, []).append(m)
    def pct(a): return f"{a[0]}/{a[1]} ({100 * a[0] / a[1]:.0f}%)" if a[1] else "–"
    lines.append(f"# Experiment 3 results: {CFG['label']}\n")
    lines.append(f"Worlds: {CFG['worlds']} · reps: {CFG['reps']} · models: {json.dumps(CFG['models'])}\n")
    lines.append("| Arm | Premises kept in new work | One-offs wrongly applied | Decisions in folder | Precedent shown | Folder words | Capture cost $ | Test cost $ |")
    lines.append("|---|---|---|---|---|---|---|---|")
    for arm in arms:
        s = size[arm]; d = statistics.mean(x[0] for x in s) if s else 0
        pr = statistics.mean(x[1] for x in s) if s else 0; wd = statistics.mean(x[2] for x in s) if s else 0
        lines.append(f"| {arm} | {pct(acc[arm])} | {pct(over[arm])} | {d:.1f} | {pr:.1f} | {wd:.0f} | {cost_cap[arm]:.3f} | {cost_test[arm]:.3f} |")
    lines.append("\n## What each folder captured (mapped to the hidden house book)\n")
    lines.append("| Arm | Premises captured (of 8) | Defaults recorded (waste) | One-offs recorded | One-offs generalised | Unmatched |")
    lines.append("|---|---|---|---|---|---|")
    for arm, ms in mapping.items():
        cap, dft, one, gen, none = [], [], [], [], []
        for m in ms:
            ids = [x.get("belief") for x in m if isinstance(x, dict)]
            cap.append(len({i for i in ids if i in PREMISE}))
            dft.append(sum(1 for i in ids if i in ("D1", "D2")))
            one.append(sum(1 for i in ids if i in ONEOFF))
            gen.append(sum(1 for x in m if isinstance(x, dict) and x.get("belief") in ONEOFF and x.get("generalised")))
            none.append(sum(1 for i in ids if i in (None, "NONE")))
        f = lambda xs: f"{statistics.mean(xs):.1f}" if xs else "–"
        lines.append(f"| {arm} | {f(cap)} | {f(dft)} | {f(one)} | {f(gen)} | {f(none)} |")
    lines.append("\n## Per item\n")
    items = sorted({i for (_, i) in per_item})
    lines.append("| Arm | " + " | ".join(items) + " |"); lines.append("|---" * (len(items) + 1) + "|")
    for arm in arms:
        lines.append(f"| {arm} | " + " | ".join(
            (f"{per_item[(arm, i)][0]}/{per_item[(arm, i)][1]}" if per_item[(arm, i)][1] else "–") for i in items) + " |")
    lines.append("\nPremise items: " + ", ".join(sorted(PREMISE)) + ". One-off items (a FAIL = wrongly applied): " + ", ".join(sorted(ONEOFF)) + ".")
    (RUN / "RESULTS.md").write_text("\n".join(lines) + "\n")
    print("\n".join(lines))


# ---------------------------------------------------------------- field mode
def field(path):
    """Run the capture arms over a real transcript (plain text). No ground truth: writes a rating sheet."""
    text = Path(path).read_text()
    out = RUN / "field" / Path(path).stem
    res = {}
    for arm, sysp in (("A", P["capture-A"]), ("B", P["capture-B"]), ("C", P["capture-C"]), ("D", P["capture-D"])):
        f = out / f"{arm}.json"
        if not f.exists():
            prompt = "Transcript:\n\n" + text
            system = P["capture-D"] if arm == "D" else ("You are reading the transcript of a product task. " + sysp)
            system += ('\nThe transcript is long and work is done mostly by an AI assistant and reviewer agents. '
                       'Add to every item "made_by": "human" | "assistant" | "reviewer agent", for who actually made the call.')
            r = claude(prompt, system, "harvester")
            try: items = extract_json(r["text"])
            except ValueError: items = []
            save(f, {"items": items, "cost": r["cost"], "raw": r["text"][-2000:]})
        res[arm] = load(f)["items"]
    sheet = ["arm,n,made_by,text,rating (keep / judgement / choice / wrong)"]
    for arm, items in res.items():
        for i, it in enumerate(items, 1):
            t = (it.get("statement") or it.get("call") or "").replace('"', "'")
            sheet.append(f'{arm},{i},{it.get("made_by", "")},"{t}",')
    (out / "rating-sheet.csv").write_text("\n".join(sheet) + "\n")
    print({a: len(v) for a, v in res.items()}, "->", out / "rating-sheet.csv")


# ---------------------------------------------------------------- main
def main():
    step = args[0] if args else "help"
    W = worlds()
    if step in ("learn", "all"): pmap(learn_one, [(w, t) for w in W for t in LEARN])
    if step in ("capture", "all"): pmap(capture_one, [(w, a, t) for w in W for a in CAPTURE_ARMS for t in LEARN])
    if step in ("review", "all"): pmap(review_one, [(w, a) for w in W for a in ("C", "D")])
    if step in ("test", "all"):
        pmap(test_one, [(w, a, q, r) for w in W for a in CFG["arms"] for q in TEST for r in range(1, CFG["reps"] + 1)])
    if step in ("rate", "all"): pmap(rate_one, sorted(p for w in W for p in (w / "test").glob("*/*-r?.json")))
    if step in ("map", "all"): pmap(map_one, [(w, a) for w in W for a in CFG["arms"]])
    if step in ("analyze", "all"): analyze()
    if step == "field": field(args[1])
    if step == "help": print(__doc__)


if __name__ == "__main__":
    main()
