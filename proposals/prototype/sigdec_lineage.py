#!/usr/bin/env python3
"""Prototype for the revised proposals in proposals/REPORT.md. Not part of the tested framework.

Adds to sigdec.py:
    chain ID              the decision's lineage: each ancestor, what it relied on, why it ended
    clocks [--today D]    review clocks: calendar (MUST, MAY), premise, friction. Output is a signers' queue
    conflicts             live pairs that share a scope key, for a model or a person to read
    deliver [KEY...]      one file an agent reads once. No keys: the whole folder. With keys: every MUST,
                          plus the rest by scope. Ends with decisions that ended in scope and have no heir.

A person writes three new fields: `applies-when` and `relies-on` on a live decision, `end-reason` on an
ended one. Everything printed here is derived. Standard library only; reuses sigdec.py's record parser.
"""
import argparse
import datetime
import hashlib
import importlib.util
import itertools
import sys
from pathlib import Path

HERE = Path(__file__).resolve()
_spec = importlib.util.spec_from_file_location(
    "sigdec", HERE.parents[2] / ".claude/skills/sig-dec/scripts/sigdec.py")
sd = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(sd)

RANKS = ["MUST", "SHOULD", "MAY"]


def as_list(v):
    return v if isinstance(v, list) else ([v] if v else [])


def load_all(root):
    """Live records and ended ones, keyed by ID."""
    recs = {}
    for sub, kind in (("decisions", "live"), ("decisions/archive", "ended")):
        for p in sorted((root / sub).glob("*.md")):
            meta, body = sd.parse_record(p)
            recs[meta["id"]] = {"meta": meta, "body": body, "kind": kind, "say": sd.statement(body)}
    return recs


def is_live(r):
    return r["kind"] == "live" and r["meta"].get("status") == "accepted"


def chain(recs, rid):
    """Follow `supersedes` back to the first decision on this question."""
    out, seen = [], set()
    cur = recs[rid]["meta"].get("supersedes")
    while cur and cur in recs and cur not in seen:
        seen.add(cur)
        out.append(recs[cur])
        cur = recs[cur]["meta"].get("supersedes") or next(
            (r["meta"]["id"] for r in recs.values() if r["meta"].get("superseded-by") == cur), None)
    return out


def relied(m):
    v = m.get("relies-on")
    return ", ".join(v) if isinstance(v, list) else (v or "not recorded")


def ancestry_line(a, mark="←"):
    m, s = a["meta"], a["say"]
    line = f"  {mark} {m['id']} ({m['rank']}, {m.get('date', '?')[:7]} to {m.get('ended', '?')[:7]}): {s['say']}"
    if "because" in s:
        line += f"\n    Because: {s['because']}"
    return line + f"\n    Relied on: {relied(m)}. Ended: {m.get('end-reason', 'not recorded')}."


def clocks(recs, root, today):
    """Return (id, clock, finding, signers). Nothing is deleted and nothing here is shown to agents."""
    ym, rows = today.strftime("%Y-%m"), []
    live = {i: r for i, r in recs.items() if is_live(r)}
    for i, r in live.items():
        m, who = r["meta"], ", ".join(as_list(r["meta"].get("decision-makers")))
        # Calendar: MUST (audit) and MAY (a permission that ends). A SHOULD has no date.
        if m["rank"] == "MAY" and m.get("expires") and m["expires"] <= today.isoformat():
            rows.append((i, "calendar", f"expired {m['expires']}: no longer delivered", who))
        elif m["rank"] == "MUST" and str(m.get("review", "9999-99")) <= ym:
            rows.append((i, "calendar", f"review date {m['review']} passed: still binds; re-sign", who))
        # Premise, written: something this decision relies on changed or left.
        for dep in [d for d in as_list(m.get("relies-on")) if d.startswith("DEC-")]:
            d = recs.get(dep)
            if not d or not is_live(d):
                old = "; ".join(a["meta"]["id"] for a in chain(recs, i))
                rows.append((i, "premise", f"relies on {dep}, which is no longer live: review now"
                             + (f" (ancestors to reread: {old})" if old else ""), who))
            elif d["meta"].get("date", "") > m.get("date", ""):
                rows.append((i, "premise", f"{dep} was re-signed after this: confirm it still holds", who))
        # Premise, free: a newer live decision of the same rank was signed on an overlapping scope.
        for j, o in live.items():
            if j != i and set(o["meta"]["scope"]) & set(m["scope"]) and o["meta"].get("date", "") > m.get("date", "") \
                    and o["meta"]["rank"] == m["rank"] and j not in as_list(m.get("relies-on")) and o["meta"].get("supersedes") != i:
                rows.append((i, "premise", f"newer decision {j} overlaps its scope: read the pair", who))
    # Friction: calls logged against a decision.
    calls = root / "decisions" / "calls"
    if calls.exists():
        for p in calls.glob("*.md"):
            meta, _ = sd.parse_record(p)
            if meta.get("status") == "awaiting review":
                rows.append((meta.get("decision", "?"), "friction", f"call logged: {p.name}",
                             ", ".join(as_list(meta.get("flagged-to")))))
    return rows


def conflicts(recs):
    live = [r for r in recs.values() if is_live(r)]
    out = []
    for a, b in itertools.combinations(live, 2):
        shared = set(a["meta"]["scope"]) & set(b["meta"]["scope"])
        if shared:
            ra, rb = a["meta"]["rank"], b["meta"]["rank"]
            kind = ("rank settles it" if ra != rb else
                    "two MUSTs: signers decide before any agent runs" if ra == "MUST" else
                    "same rank: read the pair; reword one if they collide")
            out.append(((a["meta"]["id"], b["meta"]["id"]), sorted(shared), kind))
    return out


def deliver(recs, keys, today):
    hit = lambda r: any(sd.matches(d, q) for d in r["meta"]["scope"] for q in keys)
    expired = lambda m: m["rank"] == "MAY" and m.get("expires", "9999") <= today.isoformat()
    live = [r for r in recs.values() if is_live(r) and not expired(r["meta"])
            and (not keys or r["meta"]["rank"] == "MUST" or hit(r))]
    live.sort(key=lambda r: (RANKS.index(r["meta"]["rank"]), r["meta"]["id"]))
    ids = {r["meta"]["id"] for r in live}
    lines = ["Strictest first. Apply each; cite its ID in your report." +
             (" Every MUST is included; the rest match: " + " ".join(keys) if keys else " This is the whole folder."), ""]
    for r in live:
        m, s = r["meta"], r["say"]
        lines.append(f"{m['id']} · {m['rank']} — {s['say']}")
        if m.get("applies-when"):
            lines.append(f"  Applies when: {m['applies-when']}")
        for k in ("because", "not", "do"):
            if k in s:
                lines.append(f"  {k.capitalize()}: {s[k]}")
        if m.get("justification", "pending") == "pending":
            lines.append("  No justification recorded. Do not infer one; say so in your report.")
        lines += [ancestry_line(a) for a in chain(recs, m["id"])]
    heirless = [r for r in recs.values() if r["kind"] == "ended" and not r["meta"].get("superseded-by")
                and (not keys or hit(r))]
    if heirless:
        lines += ["", "Ended here, with nothing in their place (not in force):"] + [ancestry_line(a, "×") for a in heirless]
    unsettled = [p for p, _, kind in conflicts(recs) if kind.startswith("two MUSTs") and set(p) <= ids]
    if unsettled:
        lines += ["", "Unsettled pairs: build your best version, mark it, and ask."] + [f"{a} and {b}" for a, b in unsettled]
    body = "\n".join(lines)
    return f"# Decisions (hash {hashlib.sha256(body.encode()).hexdigest()[:12]}; report this hash)\n" + body


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--root", default=".")
    p.add_argument("--today", default=datetime.date.today().isoformat())
    p.add_argument("command", choices=["chain", "clocks", "conflicts", "deliver"])
    p.add_argument("args", nargs="*")
    a = p.parse_args()
    root, today = Path(a.root), datetime.date.fromisoformat(a.today)
    recs = load_all(root)
    if a.command == "chain":
        r = recs[a.args[0]]
        print(f"{a.args[0]} · {r['meta']['rank']} — {r['say']['say']}")
        print("\n".join(ancestry_line(x) for x in chain(recs, a.args[0])) or "  (no ancestors)")
    elif a.command == "clocks":
        for i, c, f, who in clocks(recs, root, today):
            print(f"{i:<9} {c:<9} {f}  → {who}")
    elif a.command == "conflicts":
        for (x, y), shared, kind in conflicts(recs):
            print(f"{x} and {y}  on {', '.join(shared)}: {kind}")
    else:
        print(deliver(recs, a.args, today))


if __name__ == "__main__":
    sys.exit(main())
