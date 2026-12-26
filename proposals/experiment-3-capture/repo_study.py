#!/usr/bin/env python3
"""Capture methods on a real repository: does each method recover the decisions the team actually recorded?

    python3 repo_study.py <repo> <out-dir> [--model MODEL]

Stream (what the AI "sees" but does not record): changelogs, publish history and commit messages.
Answer key: the team's own decision records (Y-statements, one per "## " section).
Arms over the stream, chunk by chunk: A every decision · B strict definition · C judgements (three tests).
Then: map each arm's items to the answer key; classify every recorded decision and every unmatched judgement
by kind, maker, status and firmness; and list correction events with the signals that make them visible.
Outputs stay in <out-dir> (keep it outside any public repository: it holds the product's own content).
"""
import json, re, subprocess, sys, glob, collections, os
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

repo, out = Path(sys.argv[1]), Path(sys.argv[2]); out.mkdir(parents=True, exist_ok=True)
MODEL = sys.argv[sys.argv.index("--model") + 1] if "--model" in sys.argv else "claude-sonnet-5-5"
HERE = Path(__file__).resolve().parent
P = {p.stem: p.read_text() for p in (HERE / "prompts").glob("*.md")}
WORK = out / "work"; WORK.mkdir(exist_ok=True)


def claude(prompt, system, timeout=900):
    cmd = ["claude", "-p", "--model", MODEL, "--output-format", "json", "--tools", "", "--strict-mcp-config",
           "--setting-sources", "", "--system-prompt", system]
    for _ in range(3):
        try:
            r = subprocess.run(cmd, cwd=WORK, input=prompt, capture_output=True, text=True, timeout=timeout)
            d = json.loads(r.stdout)
            if not d.get("is_error"): return d["result"], d.get("total_cost_usd", 0.0)
        except Exception as e:  # noqa: BLE001
            print("retry:", e, file=sys.stderr)
    raise RuntimeError("call failed")


def js(text):
    blocks = re.findall(r"```(?:json)?\s*(.*?)```", text, re.S)
    for c in blocks[::-1] + [text]:
        for o, cl in (("[", "]"), ("{", "}")):
            a, b = c.find(o), c.rfind(cl)
            if a != -1 and b > a:
                try: return json.loads(c[a:b + 1])
                except json.JSONDecodeError: pass
    return []


def cached(name, fn):
    f = out / f"{name}.json"
    if f.exists(): return json.loads(f.read_text())
    v = fn(); f.write_text(json.dumps(v, indent=1, ensure_ascii=False)); return v


# ------------------------------------------------------------ stream and answer key
ref = repo / "design-system/reference"
stream_parts = [ref / "changelog-foundations.md", ref / "changelog-ui-kit.md", ref / "changelog-2026-11-27.md",
                ref / "foundations-publish-history.md"]
stream = "\n\n".join(f"### FILE {p.name}\n{p.read_text()}" for p in stream_parts if p.exists())
log = subprocess.run(["git", "-C", str(repo), "log", "--reverse", "--format=### COMMIT %h %ad%n%B", "--date=short"],
                     capture_output=True, text=True).stdout
stream += "\n\n### FILE git log\n" + log
words = stream.split(); CH = 7000
chunks = [" ".join(words[i:i + CH]) for i in range(0, len(words), CH)]

key = []
for f in sorted(glob.glob(str(repo / "design-system/y-statements/**/DECISION.md"), recursive=True)):
    area = str(Path(f).parent.relative_to(repo / "design-system/y-statements"))
    for m in re.finditer(r"^## (.+?)\n(.*?)(?=^## |\Z)", Path(f).read_text(), re.S | re.M):
        body = " ".join(m.group(2).split())
        key.append({"id": f"Y{len(key) + 1}", "area": area, "title": m.group(1).strip(), "text": body[:600]})
(out / "answer-key.json").write_text(json.dumps(key, indent=1, ensure_ascii=False))
print(f"stream {len(words)} words in {len(chunks)} chunks; answer key {len(key)} decisions", flush=True)

# ------------------------------------------------------------ arms
SYS = "You are reading the change trail of a design system team (changelogs, publish notes, commit messages). "
ARMS = {"A": P["capture-A"], "B": P["capture-B"], "C": P["capture-C"],
        "B2": P["capture-B"].replace("Most tasks produce zero to two such decisions. ", ""),
        "C2": P["capture-C"].replace(" Most tasks produce zero to three judgements.", "")}
EXTRA = ('\nAdd to every item: "made_by": "client" | "team member" | "AI assistant" | "unclear", and '
         '"correction": true | false (true when it reverses, rolls back, overrides or adjusts earlier work).')


def run_arm(job):
    arm, i = job
    return cached(f"arm-{arm}-{i}", lambda: (lambda r: {"items": js(r[0]), "cost": r[1]})(
        claude("Change trail, part %d of %d:\n\n%s" % (i + 1, len(chunks), chunks[i]),
               SYS + ARMS[arm].replace("in this task", "in this part of the trail") + EXTRA)))


with ThreadPoolExecutor(6) as ex:
    res = list(ex.map(run_arm, [(a, i) for a in ARMS for i in range(len(chunks))]))
items = {a: [] for a in ARMS}; cost = collections.Counter()
for (a, i), r in zip([(a, i) for a in ARMS for i in range(len(chunks))], res):
    items[a] += [x for x in (r["items"] if isinstance(r["items"], list) else []) if isinstance(x, dict)]
    cost[a] += r["cost"]
print({a: len(v) for a, v in items.items()}, flush=True)

# ------------------------------------------------------------ mapping to the answer key
KEYTXT = "\n".join(f"{k['id']} [{k['area']}] {k['title']}: {k['text'][:220]}" for k in key)
MAPSYS = ("Below is a team's list of recorded decisions (IDs Y1...) and a list of captured items. For each captured item, "
          "give the ID of the recorded decision it expresses (same intent, even if worded differently), or NONE. "
          'Answer with a JSON array only: [{"n": <item number>, "match": "<Y id or NONE>"}]')


def map_arm(a):
    def go():
        out_m = []
        lst = items[a]
        for s in range(0, len(lst), 60):
            part = lst[s:s + 60]
            txt = "\n".join(f"{s + j + 1}. {(x.get('statement') or x.get('call') or '')}" for j, x in enumerate(part))
            r, c = claude(f"Recorded decisions:\n{KEYTXT}\n\nCaptured items:\n{txt}", MAPSYS)
            out_m += [m for m in js(r) if isinstance(m, dict)]; cost["map-" + a] += c
        return out_m
    return cached(f"map-{a}", go)


with ThreadPoolExecutor(3) as ex: maps = dict(zip(ARMS, ex.map(map_arm, ARMS)))

# ------------------------------------------------------------ classification
KINDS = ("constraint (imposed from outside: law, accessibility, platform, client hard rule) | "
         "request (someone asked for an outcome; the team carried it out) | "
         "trade-off (alternatives weighed, one neglected for a stated reason) | "
         "convention (a pattern to apply the same way every time: naming, structure, format, process) | "
         "preference (taste or style with little or no stated reason) | "
         "correction (reverses, rolls back or adjusts earlier work) | "
         "deferral (explicitly left open, postponed or 'to check') | "
         "fact (a state or measurement read, not a choice) | "
         "working rule (how agents or people must work, not what the product is) | other: <name>")
CLSYS = ("Classify each numbered item. Answer with a JSON array only, one object per item: "
         '{"n": <number>, "kind": "<one kind>", "maker": "client" | "team member" | "AI assistant" | "unclear", '
         '"status": "proposed" | "applied" | "published" | "reversed or replaced" | "deferred or open" | "unclear", '
         '"firmness": "must" | "should" | "may" | "none stated", '
         '"is_decision": true | false (would the team sign it as a rule for future work?)}\nKinds: ' + KINDS)


def classify(name, texts):
    def go():
        res_c = []
        for s in range(0, len(texts), 40):
            t = "\n".join(f"{s + j + 1}. {x}" for j, x in enumerate(texts[s:s + 40]))
            r, c = claude(t, CLSYS); res_c += [m for m in js(r) if isinstance(m, dict)]; cost["classify"] += c
        return res_c
    return cached(f"classify-{name}", go)


cls_key = classify("key", [f"[{k['area']}] {k['title']}: {k['text'][:400]}" for k in key])
matched_c = {int(m["n"]) for m in maps["C"] if str(m.get("match", "NONE")).upper() != "NONE" and str(m.get("n", "")).isdigit()}
unmatched_c = [x for i, x in enumerate(items["C"], 1) if i not in matched_c]
cls_unmatched = classify("unmatched-C", [f"{x.get('call', '')} (why: {x.get('why', '')})" for x in unmatched_c])

# ------------------------------------------------------------ corrections
CORSYS = ("Find every correction event in this change trail: a place where earlier work (by an AI assistant or a person) "
          "was reversed, rolled back, overridden, corrected, redone or adjusted by hand. Answer with a JSON array only: "
          '[{"what": "<one line>", "who_corrected": "client" | "team member" | "AI assistant" | "unclear", '
          '"corrected_whose_work": "AI assistant" | "team member" | "client" | "unclear", '
          '"signal": "<the words or evidence that make it visible>"}]')
cor = []
for i, ch in enumerate(chunks):
    cor += [c for c in cached(f"corrections-{i}", lambda ch=ch: js(claude(ch, CORSYS)[0])) if isinstance(c, dict)]

# ------------------------------------------------------------ summary
def dist(lst, field):
    return dict(collections.Counter(str(x.get(field, "?")) for x in lst).most_common())


summary = {"stream_words": len(words), "chunks": len(chunks), "answer_key": len(key),
           "arms": {a: {"items": len(items[a]),
                        "matched_items": sum(1 for m in maps[a] if str(m.get("match", "NONE")).upper() != "NONE"),
                        "distinct_decisions_recovered": len({m["match"] for m in maps[a] if str(m.get("match", "NONE")).upper() != "NONE"}),
                        "made_by": dist(items[a], "made_by"),
                        "corrections_flagged": sum(1 for x in items[a] if x.get("correction"))} for a in ARMS},
           "answer_key_classes": {f: dist(cls_key, f) for f in ("kind", "maker", "status", "firmness", "is_decision")},
           "unmatched_C_classes": {f: dist(cls_unmatched, f) for f in ("kind", "maker", "status", "firmness", "is_decision")},
           "corrections": {"events": len(cor), "who_corrected": dist(cor, "who_corrected"),
                           "whose_work": dist(cor, "corrected_whose_work")},
           "cost_usd": {k: round(v, 3) for k, v in cost.items()}}
(out / "summary.json").write_text(json.dumps(summary, indent=1, ensure_ascii=False))
print(json.dumps(summary, indent=1, ensure_ascii=False))
