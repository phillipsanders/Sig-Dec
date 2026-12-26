#!/usr/bin/env python3
"""Classify the human turns of a real AI session: where are the corrections, and do they hide judgements?

    python3 turns_study.py <human-turns.txt> <out-dir> [--model MODEL]

Input: a file of "ASSISTANT BEFORE:" / "HUMAN <time>:" pairs. Output: turns.json and summary.json in <out-dir>.
"""
import json, re, subprocess, sys, collections
from pathlib import Path

src, out = Path(sys.argv[1]), Path(sys.argv[2]); out.mkdir(parents=True, exist_ok=True)
MODEL = sys.argv[sys.argv.index("--model") + 1] if "--model" in sys.argv else "claude-sonnet-5-5"
WORK = out / "work"; WORK.mkdir(exist_ok=True)

text = src.read_text()
pairs, before = [], ""
for block in re.split(r"\n(?=ASSISTANT BEFORE:|HUMAN )", text):
    if block.startswith("ASSISTANT BEFORE:"): before = block[len("ASSISTANT BEFORE:"):].strip()
    elif block.startswith("HUMAN "):
        pairs.append({"n": len(pairs) + 1, "before": before[-500:], "human": block.split(":", 1)[1].strip()[:1500]})
        before = ""
print(len(pairs), "human turns")

SYS = """You classify what a person said to an AI assistant during design-system work. For each numbered turn (the AI's
previous message is given for context), answer with a JSON array only, one object per turn:
{"n": <number>,
 "act": "request" | "correction of AI work" | "rejection of AI proposal" | "approval" | "preference or taste" |
        "decision stated" | "manual change reported" | "information given" | "question or status" | "process instruction",
 "reason_given": true | false,
 "reach": "this task only" | "future work" | "unclear",
 "judgement": true | false   (true if it contains a call that nothing already settled, someone could have made
                              differently, and that will come up again),
 "judgement_kind": "constraint" | "request" | "trade-off" | "convention" | "preference" | "correction" | "deferral" |
                   "working rule" | "none" | "other: <name>",
 "how_visible": "<what in the words shows it is a correction or a judgement, or empty>",
 "summary": "<the call in one short sentence, or empty>"}"""


def claude(prompt):
    cmd = ["claude", "-p", "--model", MODEL, "--output-format", "json", "--tools", "", "--strict-mcp-config",
           "--setting-sources", "", "--system-prompt", SYS]
    for _ in range(3):
        try:
            r = subprocess.run(cmd, cwd=WORK, input=prompt, capture_output=True, text=True, timeout=900)
            d = json.loads(r.stdout)
            if not d.get("is_error"): return d["result"], d.get("total_cost_usd", 0)
        except Exception as e:  # noqa: BLE001
            print("retry", e, file=sys.stderr)
    raise RuntimeError("failed")


def js(t):
    a, b = t.find("["), t.rfind("]")
    try: return json.loads(t[a:b + 1])
    except Exception: return []  # noqa: BLE001


res, cost = [], 0
for s in range(0, len(pairs), 20):
    f = out / f"batch-{s}.json"
    if f.exists(): got = json.loads(f.read_text())
    else:
        prompt = "\n\n".join(f"TURN {p['n']}\nAI BEFORE: {p['before']}\nPERSON: {p['human']}" for p in pairs[s:s + 20])
        r, c = claude(prompt); cost += c; got = js(r); f.write_text(json.dumps(got, ensure_ascii=False))
    res += [g for g in got if isinstance(g, dict)]
by = {g["n"]: g for g in res if "n" in g}
turns = [dict(p, **by.get(p["n"], {})) for p in pairs]
(out / "turns.json").write_text(json.dumps(turns, indent=1, ensure_ascii=False))
C = lambda f, lst=turns: dict(collections.Counter(str(t.get(f, "?")) for t in lst).most_common())
j = [t for t in turns if t.get("judgement") is True]
corr = [t for t in turns if t.get("act") in ("correction of AI work", "rejection of AI proposal", "manual change reported")]
summary = {"turns": len(turns), "act": C("act"), "reason_given": C("reason_given"), "reach": C("reach"),
           "judgements": len(j), "judgement_kind": C("judgement_kind", j), "judgement_reach": C("reach", j),
           "judgement_reason_given": C("reason_given", j), "corrections_and_rejections": len(corr),
           "corrections_that_are_judgements": sum(1 for t in corr if t.get("judgement") is True),
           "correction_reach": C("reach", corr), "cost_usd": round(cost, 3)}
(out / "summary.json").write_text(json.dumps(summary, indent=1, ensure_ascii=False))
print(json.dumps(summary, indent=1))
