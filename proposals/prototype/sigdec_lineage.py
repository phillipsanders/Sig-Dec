#!/usr/bin/env python3
"""Prototype for the proposals in proposals/REPORT.md. Not part of the tested framework.

Adds to sigdec.py:
    chain ID              the decision's lineage: every ancestor, with the context it was right in
    clocks [--today D]    the three review clocks: calendar, assumption, evidence
    conflicts             overlapping pairs, classified, minus those already settled by a ruling
    bundle KEY [KEY...]   one file an agent reads once: live decisions in scope, strictest first,
                          reasons, rulings, ancestry lines and flags (stale, no justification)

Standard library only. Reuses the record parser of .claude/skills/sig-dec/scripts/sigdec.py.
"""
import argparse
import datetime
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
    """Live records, archived ancestors and rulings, keyed by ID."""
    recs = {}
    for sub, kind in (("decisions", "live"), ("decisions/archive", "ancestor"), ("decisions/rulings", "ruling")):
        for p in sorted((root / sub).glob("*.md")):
            meta, body = sd.parse_record(p)
            recs[meta["id"]] = {"meta": meta, "body": body, "kind": kind, "say": sd.statement(body)}
    return recs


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


def ancestry_line(a):
    m = a["meta"]
    line = f"  ← {m['id']} ({m['rank']}, {m.get('date', '?')[:7]} to {m.get('ended', '?')[:7]}): {a['say']['say']}"
    line += f"\n    Right while: {m.get('valid-in', 'not recorded')}. Ended: {m.get('end-reason', 'not recorded')}."
    if m.get("revive-if"):
        line += f" Revive if: {m['revive-if']}."
    return line


def clocks(recs, today):
    """Return (id, clock, finding). Nothing is deleted: each finding goes to a review queue."""
    ym, rows = today.strftime("%Y-%m"), []
    live = {i: r for i, r in recs.items() if r["kind"] == "live" and r["meta"].get("status") == "accepted"}
    for i, r in live.items():
        m = r["meta"]
        # 1. Calendar clock: neglect. A MAY ends on its date; a MUST or SHOULD goes stale, never silent.
        if m.get("expires") and m["expires"] <= today.isoformat():
            rows.append((i, "calendar", f"expired {m['expires']}: stop delivering (MAY only)"))
        elif str(m.get("review", "9999-99")) <= ym:
            rows.append((i, "calendar", f"review date {m['review']} passed: deliver flagged STALE, ask signers to re-sign"))
        # 2. Assumption clock: drift. A decision this one leans on changed or left.
        for dep in as_list(m.get("holds-while")):
            d = recs.get(dep)
            if not d or d["kind"] != "live" or d["meta"].get("status") != "accepted":
                rows.append((i, "assumption", f"holds while {dep}, which is no longer live: review now"))
            elif d["meta"].get("date", "") > m.get("date", ""):
                rows.append((i, "assumption", f"{dep} changed after this was signed: confirm it still holds"))
    # 2b. Revival: an ancestor whose old context points at a live dependency that has gone.
    for i, r in recs.items():
        if r["kind"] == "ancestor" and r["meta"].get("revive-if", "").startswith("never"):
            continue
        heir = r["meta"].get("superseded-by")
        if r["kind"] == "ancestor" and heir in live:
            for dep in as_list(live[heir]["meta"].get("holds-while")):
                if dep not in live:
                    rows.append((i, "revival", f"its heir {heir} lost {dep}; its old context may be back: {r['meta'].get('revive-if')}"))
    # 3. Evidence clock: calls, exceptions and failed checks pile up against a decision.
    calls = Path(ROOT) / "decisions" / "calls"
    if calls.exists():
        for p in calls.glob("*.md"):
            meta, _ = sd.parse_record(p)
            if meta.get("status") == "awaiting review":
                rows.append((meta.get("decision", "?"), "evidence", f"call logged: {p.name}"))
    return rows


def conflicts(recs):
    live = [r for r in recs.values() if r["kind"] == "live" and r["meta"].get("status") == "accepted"]
    ruled = {tuple(sorted(as_list(r["meta"].get("between")))) for r in recs.values() if r["kind"] == "ruling"}
    out = []
    for a, b in itertools.combinations(live, 2):
        shared = set(a["meta"]["scope"]) & set(b["meta"]["scope"])
        if not shared:
            continue
        pair = tuple(sorted((a["meta"]["id"], b["meta"]["id"])))
        ra, rb = a["meta"]["rank"], b["meta"]["rank"]
        kind = ("settled by a ruling" if pair in ruled else
                "rank settles it" if ra != rb else
                "two MUSTs: signers must rule before any agent runs" if ra == "MUST" else
                "same rank: signers should rule, or the reasons must")
        out.append((pair, sorted(shared), kind))
    return out


def bundle(recs, keys, today):
    flags = {i: f for i, c, f in clocks(recs, today) if c in ("calendar", "assumption")}
    live = [r for r in recs.values() if r["kind"] == "live" and r["meta"].get("status") == "accepted"
            and any(sd.matches(d, q) for d in r["meta"]["scope"] for q in keys)]
    live.sort(key=lambda r: (RANKS.index(r["meta"]["rank"]), r["meta"]["id"]))
    ids = {r["meta"]["id"] for r in live}
    lines = [f"# Decisions for: {' '.join(keys)}", "Strictest first. Apply each; cite its ID. Rulings settle the pairs they name.", ""]
    for r in live:
        m, s = r["meta"], r["say"]
        lines.append(f"{m['id']} · {m['rank']} — {s['say']}")
        for k in ("because", "not", "do"):
            if k in s:
                lines.append(f"  {k.capitalize()}: {s[k]}")
        j = m.get("justification")
        if not j or j == "pending":
            lines.append("  ! No justification recorded. Do not infer one; say so in your report.")
        if m["id"] in flags:
            lines.append(f"  ! {flags[m['id']]}")
        lines += [ancestry_line(a) for a in chain(recs, m["id"])]
    rulings = [r for r in recs.values() if r["kind"] == "ruling" and set(as_list(r["meta"].get("between"))) & ids]
    if rulings:
        lines += ["", "## Rulings"]
        for r in rulings:
            lines.append(f"{r['meta']['id']} ({' vs '.join(r['meta']['between'])} → {r['meta']['winner']}): {' '.join(r['body'].split())}")
    open_pairs = [c for c in conflicts(recs) if set(c[0]) <= ids and c[2].startswith("two MUSTs")]
    if open_pairs:
        lines += ["", "## Unsettled: mark and ask"] + [f"{a} vs {b}" for (a, b), _, _ in open_pairs]
    return "\n".join(lines)


ROOT = "."


def main():
    global ROOT
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--root", default=".")
    p.add_argument("--today", default=datetime.date.today().isoformat())
    p.add_argument("command", choices=["chain", "clocks", "conflicts", "bundle"])
    p.add_argument("args", nargs="*")
    a = p.parse_args()
    ROOT, root, today = a.root, Path(a.root), datetime.date.fromisoformat(a.today)
    recs = load_all(root)
    if a.command == "chain":
        r = recs[a.args[0]]
        print(f"{a.args[0]} · {r['meta']['rank']} — {r['say']['say']}")
        print("\n".join(ancestry_line(x) for x in chain(recs, a.args[0])) or "  (no ancestors)")
    elif a.command == "clocks":
        for i, c, f in clocks(recs, today):
            print(f"{i:<9} {c:<10} {f}")
    elif a.command == "conflicts":
        for (x, y), shared, kind in conflicts(recs):
            print(f"{x} vs {y}  on {', '.join(shared)}: {kind}")
    else:
        print(bundle(recs, a.args, today))


if __name__ == "__main__":
    sys.exit(main())
