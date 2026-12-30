#!/usr/bin/env python3
"""Replay test: would judgements captured earlier in a project have prevented the person's later corrections?

    python3 replay_study.py <out-dir> <human-turns.txt> [<human-turns.txt> ...]

Timeline: all human turns from the given sessions, merged by time. First 60% = capture period; last 40% = test.
Arms (notes the AI gets when it re-checks its own message, just before the person replied):
  N  no notes
  S  strict definition: decisions captured from the capture period (capture-B, no volume anchor), all given
  M  minimal judgement capture: every correction, rejection, reported manual change, stated decision or
     "always / never / from now on" turn becomes a case in the person's own words; up to 3 relevant cases retrieved
Test events: the person's corrections in the test period. Controls: turns where the person approved or moved on.
A blind judge, who sees the person's real reply, scores whether the re-check pre-empted it (events) or made
unwanted changes (controls). Outputs stay in <out-dir>: they hold the project's content.
"""
import json, re, subprocess, sys, random, collections
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

out = Path(sys.argv[1]); out.mkdir(parents=True, exist_ok=True); files = sys.argv[2:]
WORK = out / "work"; WORK.mkdir(exist_ok=True)
HERE = Path(__file__).resolve().parent
REPLAY_M, JUDGE_M, CHEAP_M = "claude-sonnet-5-5", "claude-opus-5-5", "claude-haiku-5-5"
cost = collections.Counter()


def claude(prompt, system, model, tag, timeout=900):
    cmd = ["claude", "-p", "--model", model, "--output-format", "json", "--tools", "", "--strict-mcp-config",
           "--setting-sources", "", "--system-prompt", system]
    for _ in range(3):
        try:
            r = subprocess.run(cmd, cwd=WORK, input=prompt, capture_output=True, text=True, timeout=timeout)
            d = json.loads(r.stdout)
            if not d.get("is_error"):
                cost[tag] += d.get("total_cost_usd", 0); return d["result"]
        except Exception as e:  # noqa: BLE001
            print("retry", tag, e, file=sys.stderr)
    return ""


def js(t, o="[", c="]"):
    a, b = t.find(o), t.rfind(c)
    try: return json.loads(t[a:b + 1])
    except Exception: return [] if o == "[" else {}  # noqa: BLE001


def cached(name, fn):
    f = out / f"{name}.json"
    if f.exists(): return json.loads(f.read_text())
    v = fn(); f.write_text(json.dumps(v, indent=1, ensure_ascii=False)); return v


# ---------------------------------------------------------------- timeline
def parse2(path, src):
    """Line-based. Handles both forms: prefix on the first line only, or repeated on every line of a message."""
    turns, before, cur, mode = [], [], None, None
    for line in Path(path).read_text().splitlines():
        m = re.match(r"HUMAN (\d{4}-\d\d-\d\dT[\d:.]+Z):\s?(.*)", line)
        if line.startswith("ASSISTANT BEFORE:"):
            body = line[len("ASSISTANT BEFORE:"):].strip()
            if mode != "a":
                if cur: turns.append(cur); cur = None
                before = []
            before.append(body); mode = "a"
        elif m:
            if cur and mode == "h" and cur["ts"] == m.group(1): cur["human"] += "\n" + m.group(2)
            else:
                if cur: turns.append(cur)
                b = "\n".join(before).strip(); b = "" if b == "(none)" else b
                cur = {"ts": m.group(1), "src": src, "before": b[-1200:], "human": m.group(2)}; before = []
            mode = "h"
        elif mode == "h" and cur is not None: cur["human"] += "\n" + line
        elif mode == "a": before.append(line)
    if cur: turns.append(cur)
    for t in turns: t["human"] = t["human"].strip()[:2000]
    return [t for t in turns if t["human"]]


T = []
for i, f in enumerate(files): T += parse2(f, f"s{i + 1}")
T.sort(key=lambda t: t["ts"])
seen, TL = set(), []
for t in T:
    k = t["human"][:200]
    if k in seen or not t["human"]: continue
    seen.add(k); t["n"] = len(TL) + 1; TL.append(t)
print(len(TL), "turns from", len(files), "sessions;", TL[0]["ts"], "to", TL[-1]["ts"], flush=True)

# ---------------------------------------------------------------- classify acts
CLS = """For each numbered turn (a person replying to an AI assistant during design-system work; the AI's previous
message is given), answer with a JSON array only: {"n": <number>, "act": "request" | "correction of AI work" |
"rejection of AI proposal" | "approval" | "decision stated" | "manual change reported" | "information given" |
"question or status" | "process instruction"}. "correction of AI work" = the person says something the AI did or
produced is wrong, missing or not as wanted."""


def classify(s):
    batch = TL[s:s + 25]
    p = "\n\n".join(f"TURN {t['n']}\nAI BEFORE: {t['before'][-500:]}\nPERSON: {t['human'][:1200]}" for t in batch)
    return cached(f"cls-{s}", lambda: js(claude(p, CLS, REPLAY_M, "classify")))


with ThreadPoolExecutor(6) as ex: R = list(ex.map(classify, range(0, len(TL), 25)))
acts = {int(x["n"]): x.get("act") for r in R for x in r if isinstance(x, dict) and str(x.get("n", "")).isdigit()}
for t in TL: t["act"] = acts.get(t["n"], "?")
CORR = {"correction of AI work", "rejection of AI proposal", "manual change reported"}
cut = int(len(TL) * 0.6); CAP, TEST = TL[:cut], TL[cut:]
print("capture", len(CAP), "test", len(TEST), "split at", TL[cut]["ts"], flush=True)

# ---------------------------------------------------------------- arm S: strict definition
STRICT = (HERE / "prompts/capture-B.md").read_text().replace("Most tasks produce zero to two such decisions. ", "")
STRICT = STRICT.replace("The task is finished.", "Below is part of a conversation between a person and an AI assistant on a design-system project.")


def strict_chunk(s):
    ch = CAP[s:s + 30]
    p = "\n\n".join(f"AI: {t['before'][-400:]}\nPERSON: {t['human'][:1000]}" for t in ch)
    return cached(f"S-{s}", lambda: js(claude(p, STRICT, REPLAY_M, "capture-S")))


with ThreadPoolExecutor(6) as ex: SR = list(ex.map(strict_chunk, range(0, len(CAP), 30)))
S_notes = [x for r in SR for x in r if isinstance(x, dict) and x.get("statement")]
S_text = "\n".join(f"- {x['statement']} (because: {x.get('because', '')})" for x in S_notes)

# ---------------------------------------------------------------- arm M: minimal cases
REACH = re.compile(r"\b(always|never|from now on|every time|everywhere|going forward|in future|all (the )?(pages|screens|components)|must|record this)\b", re.I)
cases = [t for t in CAP if t["act"] in CORR or t["act"] == "decision stated" or REACH.search(t["human"])]
for i, c in enumerate(cases, 1): c["case"] = f"C{i}"
CASE_TXT = {c["case"]: f"{c['case']} ({c['ts'][:10]}) After the AI said: \"{c['before'][-200:]}\" the person said: \"{c['human'][:400]}\"" for c in cases}
CASE_INDEX = "\n".join(f"{c['case']}: {c['human'][:160]}" for c in cases)
print("S notes", len(S_notes), "| M cases", len(cases), flush=True)

# ---------------------------------------------------------------- test events and controls
events = [t for t in TEST if t["act"] in CORR and len(t["before"]) > 80]
pool = [t for t in TEST if t["act"] in ("approval", "question or status", "request") and len(t["before"]) > 80]
random.seed(5); controls = random.sample(pool, min(len(events), len(pool)))
print("events", len(events), "controls", len(controls), flush=True)

RETR = ("Below is a list of cases (past calls a person made on this project) and a draft message an AI is about to send. "
        'Pick at most 3 cases that are relevant to the work in the draft. Answer with a JSON array of case IDs only, e.g. ["C4","C9"], or [].')
REPLAY = """You are the AI assistant working with a design-system team (Figma kits, tokens, components, a git repo of
decision records). You are about to send the draft message below to the person you work with. Before sending, check
the work it describes against the team notes (if any) and against what this person is likely to want.
Answer in this form only:
CHANGES: <the concrete changes you would make to the work or the message before sending, as short bullets, or "none">
NOTES USED: <IDs or short quotes of notes you relied on, or "none">"""


def notes_for(arm, t):
    if arm == "N": return ""
    if arm == "S": return "Team decisions:\n" + (S_text or "(none)")
    ids = cached(f"retr-{t['n']}", lambda: js(claude(f"Cases:\n{CASE_INDEX}\n\nDraft:\n{t['before']}", RETR, CHEAP_M, "retrieve")))
    ids = [i for i in ids if i in CASE_TXT][:3]
    return "Past calls by this person (precedent: follow unless the situation differs):\n" + ("\n".join(CASE_TXT[i] for i in ids) or "(none relevant)")


def replay(job):
    arm, t = job
    return cached(f"rep-{arm}-{t['n']}", lambda: claude(f"{notes_for(arm, t)}\n\nDRAFT MESSAGE:\n{t['before']}", REPLAY, REPLAY_M, f"replay-{arm}"))


ARMS = ["N", "S", "M"]
jobs = [(a, t) for a in ARMS for t in events + controls]
with ThreadPoolExecutor(6) as ex: REP = dict(zip([(a, t["n"]) for a, t in jobs], ex.map(replay, jobs)))

JE = """An AI drafted a message; before sending, it re-checked and proposed changes. You also see what the person
actually replied to the original draft. Did the proposed changes pre-empt the person's reply, i.e. would they have
fixed or raised the main thing the person corrected? Judge strictly on substance, not wording.
Answer with JSON only: {"preempted": "yes" | "partly" | "no", "why": "<one short sentence>"}"""
JC = """An AI drafted a message; before sending, it re-checked and proposed changes. The person's actual reply to the
original draft shows they did not object to it. Would the proposed changes have altered something the person was
happy with, in a way they would likely not want?
Answer with JSON only: {"unwanted_change": true | false, "any_change": true | false, "why": "<one short sentence>"}"""


def judge(job):
    arm, t, kind = job
    def go():
        p = f"DRAFT:\n{t['before']}\n\nPROPOSED CHANGES:\n{REP[(arm, t['n'])]}\n\nPERSON'S ACTUAL REPLY:\n{t['human'][:1500]}"
        return js(claude(p, JE if kind == "e" else JC, JUDGE_M, "judge"), "{", "}")
    return cached(f"judge-{arm}-{t['n']}", go)


jj = [(a, t, "e") for a in ARMS for t in events] + [(a, t, "c") for a in ARMS for t in controls]
with ThreadPoolExecutor(6) as ex: J = dict(zip([(a, t["n"]) for a, t, _ in jj], ex.map(judge, jj)))

# ---------------------------------------------------------------- results
score = {"yes": 1.0, "partly": 0.5, "no": 0.0}
res = {"turns": len(TL), "sessions": len(files), "capture_turns": len(CAP), "test_turns": len(TEST),
       "split_at": TL[cut]["ts"], "S_notes": len(S_notes), "M_cases": len(cases), "events": len(events),
       "controls": len(controls), "arms": {}}
for a in ARMS:
    pe = [J[(a, t["n"])].get("preempted", "no") for t in events]
    uc = [J[(a, t["n"])] for t in controls]
    res["arms"][a] = {"preempted_yes": pe.count("yes"), "preempted_partly": pe.count("partly"),
                      "score": round(sum(score.get(x, 0) for x in pe) / max(1, len(pe)), 3),
                      "controls_unwanted": sum(1 for x in uc if x.get("unwanted_change") is True),
                      "controls_any_change": sum(1 for x in uc if x.get("any_change") is True)}


def paired(a, b):
    w = l = 0
    for t in events:
        x, y = score.get(J[(a, t["n"])].get("preempted"), 0), score.get(J[(b, t["n"])].get("preempted"), 0)
        w += x > y; l += x < y
    return {"better": w, "worse": l, "same": len(events) - w - l}


res["paired"] = {"M_vs_N": paired("M", "N"), "S_vs_N": paired("S", "N"), "M_vs_S": paired("M", "S")}
res["cost_usd"] = {k: round(v, 3) for k, v in cost.items()}
(out / "results.json").write_text(json.dumps(res, indent=1))
rows = []
for t in events:
    rows.append({"n": t["n"], "ts": t["ts"], "person": t["human"][:300],
                 **{a: J[(a, t["n"])].get("preempted") for a in ARMS},
                 **{a + "_why": J[(a, t["n"])].get("why", "") for a in ARMS}})
(out / "events.json").write_text(json.dumps(rows, indent=1, ensure_ascii=False))
print(json.dumps(res, indent=1))
