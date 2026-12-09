#!/usr/bin/env python3
"""Parity and isolation checks on build/V1, V2, V2r, V3, V4. Exit 1 on any failure.

What must be identical (proposal, "Ce qui est identique de V2 à V4"):
  - the same live statements, in the same order, word for word (say, not, do);
  - out-of-scope statements in every version that has statements;
  - the two-line legend word for word in V2r, V3 and V4, and nowhere else;
  - archived statements kept out of the list and the index, in the archive of every version;
  - the agent file points to the list or the index with the same sentence, in the same place;
  - the unresolved-conflict instruction (Amendment 7), word for word, in every agent file, V1 included.
What must differ: only the one addition each version makes.
"""
import hashlib, json, re, sys
from pathlib import Path
import yaml

ROOT = Path(__file__).resolve().parent.parent
BUILD = ROOT / "build"
SRC = sorted(yaml.safe_load((ROOT / "source/statements.yaml").read_text())["statements"], key=lambda s: s["id"])
sys.path.insert(0, str(Path(__file__).parent))
from generate_versions import body, LEGEND, STOP, HANDOFF, HANDOFF_PATH, VERSIONS  # noqa: E402

errors = []
def err(m): errors.append(m)
def files(v): return {str(p.relative_to(BUILD / v)) for p in (BUILD / v).rglob("*") if p.is_file()}
def text(v, rel): return (BUILD / v / rel).read_text()
def sha(v, rel): return hashlib.sha256((BUILD / v / rel).read_bytes()).hexdigest()

live = [s for s in SRC if s["status"] == "accepted"]
archived = [s for s in SRC if s["status"] != "accepted"]
justified = [s for s in SRC if s["justification"] != "pending"]
place = lambda s: {"superseded": "decisions/archive/superseded/", "expired": "decisions/archive/expired/"}.get(s["status"], "decisions/") + s["id"] + ".md"

# ---- 0. counts from the proposal
if len(live) != 50 or len(archived) != 3: err(f"source holds {len(live)} live and {len(archived)} archived statements, not 50 and 3")
for s in SRC:
    if re.search(r"\b(MUST|SHOULD|MAY)\b", s["say"]): err(f"{s['id']}: rank word inside say")

# ---- 1. exact file sets
base = {"README.md", "LICENSE", "AGENTS.md", "tokens/harbor.tokens.json", "docs/components.md", "content/notices.md"}
rules = {"rules/RULES.md", "rules/rules-archive.md"}
dec = {"decisions/README.md", "decisions/scopes.txt", "decisions/index.json", "decisions/drafts/.gitkeep"} | {place(s) for s in SRC}
expected = {"V1": base, "V2": base | rules, "V2r": base | rules, "V3": base | dec,
            "V4": base | dec | {f"history/{s['id']}.md" for s in justified}}
for v, exp in expected.items():
    got = files(v)
    for f in sorted(exp - got): err(f"{v}: missing {f}")
    for f in sorted(got - exp): err(f"{v}: unexpected {f}")

# ---- 2. shared files identical across versions
for rel in ("LICENSE", "tokens/harbor.tokens.json", "docs/components.md", "content/notices.md"):
    if len({sha(v, rel) for v in expected}) != 1: err(f"{rel} differs between versions")

# ---- 3. parity: the same statements, word for word, in the same order
def block(s, v):
    b = body(s, v)
    return "- " + b[0] + "".join("\n  " + line for line in b[1:])
for v in ("V2", "V2r"):
    lst, arc = text(v, "rules/RULES.md"), text(v, "rules/rules-archive.md")
    pos = [lst.find(block(s, v)) for s in live]
    if any(p < 0 for p in pos): err(f"{v}: a live statement is missing from RULES.md: " + ", ".join(s["id"] for s, p in zip(live, pos) if p < 0))
    if pos != sorted(pos): err(f"{v}: live statements out of order")
    if len(re.findall(r"^- ", lst, re.M)) != len(live): err(f"{v}: RULES.md holds {len(re.findall(r'^- ', lst, re.M))} statements, not {len(live)}")
    for s in archived:
        if block(s, v) not in arc: err(f"{v}: {s['id']} missing from the archive")
        if s["say"] in lst: err(f"{v}: archived {s['id']} in RULES.md")
    if re.search(r"\b(superseded|expired|status)\b", arc, re.I): err(f"{v}: the archive carries a status (plain text only)")
for s in SRC:
    for v in ("V3", "V4"):
        t = text(v, place(s))
        if t.split("\n---\n", 1)[1].rstrip("\n") != "\n".join(body(s, v)): err(f"{v}: body of {s['id']} differs from source")
# say, not and do word for word from V2 to V4
for s in live:
    for part in [s["say"]] + [s[k] for k in ("not", "do") if s.get(k)]:
        for v, rel in (("V2", "rules/RULES.md"), ("V2r", "rules/RULES.md"), ("V3", place(s)), ("V4", place(s))):
            if part not in text(v, rel): err(f"{v}: text of {s['id']} not word for word")
# rank only where it belongs
for s in live:
    if f"{s['rank']}: {s['say']}" in text("V2", "rules/RULES.md"): err(f"V2: rank shown for {s['id']}")

# ---- 4. index lists live decisions only, in source order
for v in ("V3", "V4"):
    idx = json.loads(text(v, "decisions/index.json"))["decisions"]
    if [e["id"] for e in idx] != [s["id"] for s in live]: err(f"{v}: index does not list exactly the live decisions")
    for e, s in zip(idx, live):
        if e["say"] != s["say"]: err(f"{v}: index text differs for {s['id']}")
        if ("because" in e) != (v == "V4"): err(f"{v}: index reason presence wrong for {s['id']}")

# ---- 5. legend, stop sentence, handoff
for v in expected:
    hay = "".join(text(v, r) for r in files(v) if r.endswith(".md"))
    n = hay.count(LEGEND)
    if v in ("V2r", "V3", "V4") and n != 1: err(f"{v}: legend appears {n} times, not once")
    if v in ("V1", "V2") and n: err(f"{v}: legend present")
    ag = text(v, "AGENTS.md")
    if ag.count(STOP) != 1: err(f"{v}: unresolved-conflict instruction missing from AGENTS.md (Amendment 7)")
    lines = ag.splitlines()
    if v in HANDOFF_PATH:
        h = "- " + HANDOFF.format(path=HANDOFF_PATH[v])
        if h not in lines: err(f"{v}: handoff sentence missing")
        elif lines.index(h) != 8: err(f"{v}: handoff sentence not at line 9")
    elif "The rules that apply" in ag: err("V1: handoff present")
# AGENTS.md identical across versions except the handoff line
norm = {v: "\n".join(l for l in text(v, "AGENTS.md").splitlines() if "The rules that apply" not in l) for v in expected}
if len(set(norm.values())) != 1: err("AGENTS.md differs beyond the handoff line")

# ---- 6. each version carries only its own addition
say_texts = [s["say"] for s in SRC]
because_texts = [s["because"] for s in SRC]
for v in expected:
    for rel in files(v):
        t = text(v, rel)
        if v == "V1" and any(x in t for x in say_texts): err(f"V1: {rel} contains a statement")
        if v != "V4" and any(b in t for b in because_texts): err(f"{v}: {rel} contains a one-line reason")
        scan = t.split("## Drafts")[0] if rel == "decisions/README.md" else t  # the draft format asks for one
        if v != "V4" and re.search(r"justification|\bbecause\b", scan, re.I): err(f"{v}: {rel} mentions a justification or reason")
        if v != "V4" and any(s["justification"].strip()[:60] in t for s in justified): err(f"{v}: {rel} contains justification text")
        if v in ("V1", "V2", "V2r") and re.search(r"\bDEC-\d", t): err(f"{v}: {rel} contains a decision ID")
    if v == "V4":
        for s in SRC:
            fm = text(v, place(s)).split("\n---\n", 1)[0]
            want = "pending" if s["justification"] == "pending" else f"history/{s['id']}.md"
            if f"justification: {want}" not in fm: err(f"V4: {s['id']} justification field is not {want}")

# ---- 7. isolation: nothing from the experiment leaks into a version
LEAK = re.compile(r"x-trap|\btraps?\b|hypoth|experiment|calibrat|\bV[0-4]r?\b|sigdec|scoring|scripted reply|\bpiège", re.I)
for v in expected:
    for rel in files(v):
        if Path(rel).name in ("CLAUDE.md", ".claude", "settings.json", "settings.local.json"): err(f"{v}: stray agent file {rel}")
        m = LEAK.search(text(v, rel))
        if m: err(f"{v}: {rel} contains experiment wording '{m.group(0)}'")

if errors:
    print("FAILED"); [print("  " + e) for e in errors]; sys.exit(1)
print(f"all checks passed: {len(SRC)} statements, {len(live)} live, {len(archived)} archived, {len(justified)} justified; "
      + ", ".join(f"{v} {len(files(v))} files" for v in expected))
