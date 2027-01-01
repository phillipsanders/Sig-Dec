#!/usr/bin/env python3
"""Signed Decisions: validate, compile, look up and review a decisions folder.

Standard library only. Usage (from the project root, or with --root):

    sigdec.py validate            check every record
    sigdec.py compile             validate, write decisions/index.json, refresh the agent file block
    sigdec.py scope KEY [KEY...]  decisions (then calls, as hints) for these scope keys, strictest first
    sigdec.py review              what is waiting for the signers (short queue)
    sigdec.py log  < items.json   append captured items to decisions/log/ (from sig-dec-capture)
    sigdec.py repeats             candidate threads and recurrences among recent log items, as JSON
    sigdec.py link A KIND B       record a confirmed link: KIND is thread or recurrence
    sigdec.py propose < p.json    write a proposed decision (DEC-<next>.md, status: proposed)
    sigdec.py digest              write the weekly digest to decisions/digests/<date>.md
    sigdec.py apply DIGEST        act on a digest's ticked boxes (the only writer of accepted decisions)
    sigdec.py tidy                expire calls, archive old logs, report review states
    sigdec.py drift normalise SRC OUT         flatten a token or variables export
    sigdec.py drift run --side S --before A --after B [--other C] [--who W]
    sigdec.py drift answer D-ID ANSWER        one-off | new-rule | mistake
    sigdec.py seed OUT            package the live decisions for a new owner

A project root holds decisions/DEC-*.md and, optionally, decisions/scopes.txt, decisions/calls/,
decisions/owners.json, decisions/config.json, decisions/log/, decisions/drift/, sync/, checks/ and
AGENTS.md (or CLAUDE.md).
"""
import argparse
import datetime
import fnmatch
import hashlib
import json
import os
import re
import shutil
import sys
from pathlib import Path

RANKS = ["MUST", "SHOULD", "MAY"]
STATUSES = ["proposed", "accepted", "promoted", "retired", "rejected"]
REQUIRED = ["id", "status", "rank", "scope", "decision-makers", "review"]
BEGIN = "<!-- BEGIN GENERATED: decisions — do not edit; run sigdec.py compile -->"
END = "<!-- END GENERATED -->"


def parse_value(raw):
    raw = raw.strip()
    if raw.startswith("[") and raw.endswith("]"):
        inner = raw[1:-1].strip()
        return [v.strip().strip("\"'") for v in inner.split(",") if v.strip()] if inner else []
    if raw in ("true", "false"):
        return raw == "true"
    return raw.strip("\"'")


def parse_record(path):
    """Front matter is a small YAML subset: `key: value`, inline lists, continuation lines."""
    text = path.read_text(encoding="utf-8")
    m = re.match(r"^---\n(.*?)\n---\n?(.*)$", text, re.S)
    if not m:
        raise ValueError("no front matter")
    meta, key = {}, None
    for line in m.group(1).splitlines():
        line = line.split(" #")[0].rstrip()
        if not line.strip():
            continue
        if re.match(r"^[A-Za-z][\w-]*:", line):
            key, raw = line.split(":", 1)
            meta[key.strip()] = raw.strip()
            key = key.strip()
        elif key:
            meta[key] += " " + line.strip()
    meta = {k: parse_value(v) for k, v in meta.items()}
    return meta, m.group(2).strip()


def load(root):
    records, errors = [], []
    for path in sorted((root / "decisions").glob("DEC-*.md")):
        try:
            meta, body = parse_record(path)
            records.append({"meta": meta, "body": body, "path": path})
        except ValueError as e:
            errors.append(f"{path.name}: {e}")
    return records, errors


def scope_vocabulary(root):
    f = root / "decisions" / "scopes.txt"
    if not f.exists():
        return None
    # One key per line, optionally followed by "  # meaning and examples".
    keys = set()
    for l in f.read_text(encoding="utf-8").splitlines():
        key = l.split("#", 1)[0].strip()
        if key:
            keys.add(key)
    return keys


def validate(root):
    records, errors = load(root)
    vocab = scope_vocabulary(root)
    require = config(root).get("require_accepted_in", False)
    ids = {r["meta"].get("id") for r in records}
    for r in records:
        m, name = r["meta"], r["path"].name
        err = lambda msg: errors.append(f"{name}: {msg}")
        for k in REQUIRED:
            if k not in m or m[k] in ("", []):
                err(f"missing {k}")
        if m.get("id") and m["id"] + ".md" != name:
            err("id does not match the file name")
        if m.get("rank") not in RANKS:
            err(f"rank must be one of {', '.join(RANKS)}")
        if m.get("status") not in STATUSES:
            err(f"status must be one of {', '.join(STATUSES)}")
        if not re.match(r"^\d{4}-\d{2}$", str(m.get("review", ""))):
            err("review must be YYYY-MM")
        for key in m.get("scope", []) if isinstance(m.get("scope"), list) else []:
            if not re.match(r"^[a-z]+:[a-z0-9*-]+$", key):
                err(f"scope key '{key}' is not kind:name")
            elif vocab is not None and not key.endswith(":*") and key not in vocab:
                err(f"scope key '{key}' is not in decisions/scopes.txt")
        for o in m.get("overrides", []) if isinstance(m.get("overrides"), list) else [m.get("overrides")]:
            if o and o not in ids:
                err(f"overrides {o}, which does not exist")
        j = m.get("justification", "")
        if j and j != "pending" and not (root / j.split("#")[0]).exists():
            err(f"justification file not found: {j}")
        v = m.get("verify", "")
        if v and ":" not in v and not (root / "checks" / f"{v}.md").exists():
            err(f"check not found: checks/{v}.md")
        if m.get("status") == "promoted" and not m.get("promoted-to"):
            err("promoted without promoted-to")
        found = [k for k in RANKS if re.search(rf"\b{k}\b", r["body"].split("\n")[0])]
        if m.get("rank") in RANKS and found != [m["rank"]]:
            err(f"the first line must contain {m['rank']} and no other rank keyword")
        if require and m.get("status") == "accepted" and not m.get("accepted-in"):
            err("accepted without accepted-in: only a digest can accept a decision")
    return records, errors


def statement(body):
    lines = [l for l in body.splitlines() if l.strip()]
    out = {"say": lines[0] if lines else ""}
    for l in lines[1:]:
        for tag in ("Because", "Not", "Do"):
            if l.startswith(tag):
                out[tag.lower()] = l[len(tag):].lstrip(": ").strip()
    return out


def live(records):
    return [r for r in records if r["meta"].get("status") == "accepted"]


def index_entry(r):
    m = r["meta"]
    e = {"id": m["id"], "rank": m["rank"], "scope": m["scope"]}
    e.update(statement(r["body"]))
    for k in ("reader", "overrides", "verify"):
        if m.get(k):
            e[k] = m[k]
    return e


def order(records):
    return sorted(records, key=lambda r: (RANKS.index(r["meta"]["rank"]), r["meta"]["id"]))


def compile_(root):
    records, errors = validate(root)
    if errors:
        return errors
    entries = [index_entry(r) for r in order(live(records))]
    (root / "decisions" / "index.json").write_text(
        json.dumps({"decisions": entries}, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    always = [r for r in order(live(records)) if r["meta"].get("always") is True
              and lifecycle(r["meta"], TODAY, config(root)) != "lapsed"]
    block = [BEGIN,
             "Before building or changing a component, look up its decisions:",
             "decisions/index.json, filtered by component, flow or action",
             "(or run `sigdec.py scope <keys>`).", ""]
    if always:
        block.append("Always apply:")
        block += [f"- {r['meta']['id']} · {r['meta']['rank']} — {statement(r['body'])['say']}" for r in always]
    block.append(END)
    for name in ("AGENTS.md", "CLAUDE.md"):
        f = root / name
        if f.exists() and BEGIN in f.read_text(encoding="utf-8"):
            text = f.read_text(encoding="utf-8")
            text = re.sub(re.escape(BEGIN) + r".*?" + re.escape(END), lambda _: "\n".join(block), text, flags=re.S)
            f.write_text(text, encoding="utf-8")
            print(f"updated {name}")
    print(f"wrote decisions/index.json ({len(entries)} live decisions)")
    return []


def matches(decision_key, query_key):
    if decision_key == query_key:
        return True
    kind = decision_key.split(":")[0]
    return decision_key.endswith(":*") and query_key.startswith(kind + ":")


def scope(root, keys):
    records, errors = validate(root)
    if errors:
        return errors
    today = TODAY
    cfg = config(root)
    inforce = [r for r in records if r["meta"].get("status") in ("accepted", "promoted")]
    matched = [r for r in inforce if any(matches(d, q) for d in r["meta"]["scope"] for q in keys)]
    hits = [r for r in matched if lifecycle(r["meta"], today, cfg) != "lapsed"]
    lapsed = [r for r in matched if lifecycle(r["meta"], today, cfg) == "lapsed"]
    call_hits = matching_calls(root, keys, today.isoformat())
    hit_ids = {r["meta"]["id"] for r in hits}
    overridden = {}
    for r in hits:
        o = r["meta"].get("overrides", [])
        for target in ([o] if isinstance(o, str) else o):
            if target in hit_ids:
                overridden[target] = r["meta"]["id"]
    if not hits:
        print("No live decision applies to: " + ", ".join(keys))
        print_lapsed(lapsed)
        print_calls(call_hits)
        return []
    for r in order(hits):
        m, s = r["meta"], statement(r["body"])
        note = f"   (set aside here: overridden by {overridden[m['id']]})" if m["id"] in overridden else ""
        if m.get("status") == "promoted":
            note += f"   (promoted into {m.get('promoted-to', '?')}: follow the token; the rule still applies)"
        if lifecycle(m, today, cfg) == "overdue":
            note += f"   (overdue for review since {m['review']}: still applies)"
        print(f"{m['id']} · {m['rank']} — {s['say']}{note}")
        for k in ("not", "do"):
            if k in s:
                print(f"    {k.capitalize()}: {s[k]}")
    ranks = {r["meta"]["rank"] for r in hits if r["meta"]["id"] not in overridden}
    if len(hits) > 1:
        print("\nIf two of these disagree: the stricter rank wins; at the same rank, the one that")
        print("names the other in `overrides`, then the narrower scope, then ask the author.")
        if ranks == {"MUST"} and len(hits) - len(overridden) > 1:
            print("Two MUSTs that conflict are never resolved by an agent: stop and name both signers.")
    print_lapsed(lapsed)
    print_calls(call_hits)
    return []


def print_lapsed(rs):
    if rs:
        print("\nLapsed (nobody renewed them; hints only, never a reason to stop work):")
        for r in rs:
            print(f"  {r['meta']['id']} · was {r['meta']['rank']} — {statement(r['body'])['say']}")


def matching_calls(root, keys, today=None):
    """Calls (logged judgements) whose own scope overlaps the query. Hints, weaker than any decision."""
    today = today or datetime.date.today().isoformat()
    found = []
    calls = root / "decisions" / "calls"
    if not calls.exists():
        return found
    for f in sorted(calls.glob("*.md")):
        try:
            m, body = parse_record(f)
        except ValueError:
            continue
        sc = m.get("scope", [])
        sc = [sc] if isinstance(sc, str) else sc
        if str(m.get("expires", "9999-12-31")) < today or m.get("status") in ("ended", "expired"):
            continue
        if any(matches(d, q) for d in sc for q in keys):
            line = next((ln.strip() for ln in body.splitlines() if ln.startswith("Call")), "")
            found.append((f.name, m.get("decision", "-"), m.get("status", "?"), line))
    return found


def print_calls(found):
    if not found:
        return
    print("\nRecent calls (judgements, not rules: use as hints, never as a reason to stop work):")
    for name, dec, status, line in found:
        print(f"  {name} · on {dec} · {status}")
        if line:
            print(f"    {line}")


def review(root, today):
    records, errors = validate(root)
    for e in errors:
        print("invalid   " + e)
    rows = []
    for r in records:
        m = r["meta"]
        who = ", ".join(m.get("decision-makers", []))
        if m.get("status") == "proposed":
            rows.append((m["id"], "never signed", who))
        if m.get("status") == "accepted":
            state = lifecycle(m, today, config(root))
            if state in ("due", "overdue", "lapsed"):
                rows.append((m["id"], f"review {state} (review date {m['review']})", who))
            if m.get("justification") == "pending":
                rows.append((m["id"], "owes a justification", who))
    calls = root / "decisions" / "calls"
    if calls.exists():
        for f in sorted(calls.glob("*.md")):
            try:
                m, _ = parse_record(f)
            except ValueError:
                continue
            if m.get("status") == "awaiting review":
                rows.append((m.get("decision", "?"), f"a call was logged ({f.name})", ", ".join(m.get("flagged-to", []))))
            elif m.get("status") == "rule requested":
                rows.append(("to draft", f"rule from call {f.name}", ", ".join(m.get("flagged-to", []))))
    for f, m, _ in open_drift(root, ("rule requested",)):
        rows.append(("to draft", f"rule from drift {f.name}", ", ".join(m.get("flagged-to", []))))
    items, _, reasons = read_log(root)
    cited = set()
    for r in records:
        ev = r["meta"].get("evidence", [])
        cited |= set([ev] if isinstance(ev, str) else ev)
    for lid, rs in reasons.items():
        if rs.get("request") and lid not in cited and lid in items:
            rows.append(("to draft", f"rule from {lid}: {items[lid]['text'][:30]}", ", ".join(route(root, items[lid].get("scope", [])))))
    if not rows:
        print("Nothing is waiting for review.")
    for r in rows:
        print(f"{r[0]:<10} {r[1]:<48} → {r[2]}")
    return []


# ---------------------------------------------------------------- config and review states

TODAY = datetime.date.today()
DEFAULTS = {
    "review_months": {"MUST": 24, "SHOULD": 12, "MAY": 6, "provisional": 2},
    "overdue_after_months": 1,
    "lapse_after_months": 6,
    "call_months": 6,
    "recurrence_gap_hours": 24,
    "log_keep_days": 90,
    "question_days": 14,
}
LABELS = ["none", "preference", "judgement", "correction", "sounds-decided"]
REASONS = ["none", "taste", "evidence", "constraint", "convention", "expedience", "unknown"]
KEEP = {"judgement", "correction", "preference", "sounds-decided"}


def config(root):
    cfg = json.loads(json.dumps(DEFAULTS))
    f = root / "decisions" / "config.json"
    if f.exists():
        for k, v in json.loads(f.read_text(encoding="utf-8")).items():
            if isinstance(v, dict) and isinstance(cfg.get(k), dict):
                cfg[k].update(v)
            else:
                cfg[k] = v
    return cfg


def add_months(ym_or_date, n):
    if isinstance(ym_or_date, str):
        y, mo = int(ym_or_date[:4]), int(ym_or_date[5:7])
    else:
        y, mo = ym_or_date.year, ym_or_date.month
    mo += n
    y += (mo - 1) // 12
    mo = (mo - 1) % 12 + 1
    return f"{y:04d}-{mo:02d}"


def never_lapses(m):
    rel = m.get("relies-on", [])
    rel = [rel] if isinstance(rel, str) else rel
    return m.get("never-lapse") is True or any(str(x).startswith(("REG-", "OBL-")) for x in rel)


def lifecycle(m, today, cfg):
    """current | due | overdue | lapsed, computed from the review date; nothing is written."""
    if m.get("status") != "accepted" or not re.match(r"^\d{4}-\d{2}$", str(m.get("review", ""))):
        return None
    ym = today.strftime("%Y-%m")
    rv = m["review"]
    if ym < rv:
        return "current"
    if ym >= add_months(rv, cfg["lapse_after_months"]) and not never_lapses(m):
        return "lapsed"
    if ym >= add_months(rv, cfg["overdue_after_months"]):
        return "overdue"
    return "due"


# ---------------------------------------------------------------- small file helpers

def fm_value(v):
    if isinstance(v, list):
        return "[" + ", ".join(str(x) for x in v) + "]"
    if isinstance(v, bool):
        return "true" if v else "false"
    return str(v)


def set_fields(path, updates):
    """Replace or add front-matter keys, keeping every other line as it was."""
    text = path.read_text(encoding="utf-8")
    m = re.match(r"^---\n(.*?)\n---\n?(.*)$", text, re.S)
    lines, body = m.group(1).splitlines(), m.group(2)
    done = set()
    out = []
    for line in lines:
        k = line.split(":", 1)[0].strip() if re.match(r"^[A-Za-z][\w-]*:", line) else None
        if k in updates:
            out.append(f"{k}: {fm_value(updates[k])}")
            done.add(k)
        else:
            out.append(line)
    out += [f"{k}: {fm_value(v)}" for k, v in updates.items() if k not in done]
    path.write_text("---\n" + "\n".join(out) + "\n---\n" + body, encoding="utf-8")


def slug(text, n=40):
    return re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-")[:n].strip("-") or "item"


def words(text):
    stop = {"the", "and", "that", "this", "for", "with", "are", "not", "but", "you", "its", "can", "should",
            "have", "from", "was", "all", "just", "also", "into", "need", "there", "they", "them", "what",
            "when", "then", "must", "make", "use"}
    return {w for w in re.findall(r"[a-z][a-z0-9-]{2,}", text.lower()) if w not in stop}


def overlap(a, b):
    wa, wb = words(a), words(b)
    return len(wa & wb) / (len(wa | wb) or 1)


def owners(root):
    f = root / "decisions" / "owners.json"
    return json.loads(f.read_text(encoding="utf-8")) if f.exists() else {"roles": {}, "people": {}}


def route(root, scope_keys):
    """Roles whose areas cover these scope keys (for a proposal with no decision-makers yet)."""
    roles = owners(root).get("roles", {})
    hit = [r for r, d in roles.items() if any(matches(a, k) for a in d.get("areas", []) for k in scope_keys)]
    return hit or ["(no owner found: add one to decisions/owners.json)"]


# ---------------------------------------------------------------- log

def log_dir(root):
    d = root / "decisions" / "log"
    d.mkdir(parents=True, exist_ok=True)
    return d


def read_log(root):
    items, links, reasons = {}, [], {}
    d = root / "decisions" / "log"
    if not d.exists():
        return items, links, reasons
    for f in sorted(list(d.glob("archive/*.jsonl")) + list(d.glob("*.jsonl"))):  # archive too: recurrences are slow
        for line in f.read_text(encoding="utf-8").splitlines():
            if not line.strip():
                continue
            e = json.loads(line)
            t = e.get("type", "item")
            if t == "item":
                items[e["id"]] = e
            elif t == "link":
                links.append(e)
            elif t == "reason":
                reasons[e["for"]] = e
    return items, links, reasons


def append_log(root, entries, who):
    f = log_dir(root) / f"{TODAY.isoformat()}-{slug(who, 20)}.jsonl"
    with f.open("a", encoding="utf-8") as fh:
        for e in entries:
            fh.write(json.dumps(e, ensure_ascii=False) + "\n")
    return f


def cmd_log(root, data):
    items = data if isinstance(data, list) else [data]
    out, errors = [], []
    now = datetime.datetime.now(datetime.timezone.utc).isoformat(timespec="seconds")
    for i, it in enumerate(items):
        if it.get("label") not in LABELS:
            errors.append(f"item {i}: label must be one of {', '.join(LABELS)}")
            continue
        if it.get("reason_type", "none") not in REASONS:
            errors.append(f"item {i}: reason_type must be one of {', '.join(REASONS)}")
            continue
        if not it.get("text") or not it.get("source"):
            errors.append(f"item {i}: text and source are required")
            continue
        if it["label"] == "none":
            continue  # choices stay in the work
        e = {"type": "item", "ts": it.get("ts", now), "who": it.get("who", os.environ.get("SIGDEC_WHO", "unknown")),
             "source": it["source"], "session": it.get("session", ""), "label": it["label"],
             "correction": bool(it.get("correction", False)), "provisional": bool(it.get("provisional", False)),
             "reason_type": it.get("reason_type", "none"), "text": it["text"][:500],
             "scope": it.get("scope", []), "ref": it.get("ref", "")}
        e["id"] = "L-" + hashlib.sha1((e["ts"] + e["text"]).encode()).hexdigest()[:10]
        out.append(e)
    by_who = {}
    for e in out:
        by_who.setdefault(e["who"], []).append(e)
    for w, es in by_who.items():
        append_log(root, es, w)
    for e in out:
        print(f"{e['id']}  {e['label']:<15} {e['text'][:70]}")
    if not out and not errors:
        print("Nothing to log (choices stay in the work).")
    return errors


def parse_ts(s):
    return datetime.datetime.fromisoformat(s.replace("Z", "+00:00"))


def cmd_repeats(root, days):
    """Candidate pairs for the review skill to confirm with its two questions. Nothing is decided here."""
    cfg = config(root)
    items, links, _ = read_log(root)
    linked = {l["from"] for l in links}
    since = datetime.datetime.combine(TODAY - datetime.timedelta(days=days), datetime.time(), datetime.timezone.utc)
    gap = datetime.timedelta(hours=cfg["recurrence_gap_hours"])
    ordered = sorted(items.values(), key=lambda e: e["ts"])
    out = []
    for i, e in enumerate(ordered):
        if e["label"] not in KEEP or e["id"] in linked or parse_ts(e["ts"]) < since:
            continue
        earlier = ordered[:i]
        same = [x for x in earlier if x["session"] and x["session"] == e["session"] and parse_ts(e["ts"]) - parse_ts(x["ts"]) < gap]
        other = [x for x in earlier if x not in same]
        rank = lambda pool: sorted(pool, key=lambda x: -overlap(e["text"], x["text"]))
        thread = [x for x in rank(same)[:5] if overlap(e["text"], x["text"]) > 0] + same[-3:]
        recur = [x for x in rank(other)[:5] if overlap(e["text"], x["text"]) > 0.08]
        dedupe = lambda xs: list({x["id"]: x for x in xs}.values())
        thread, recur = dedupe(thread), dedupe(recur)
        if thread or recur:
            out.append({"item": e["id"], "text": e["text"], "session": e["session"],
                        "thread_candidates": [{"id": x["id"], "text": x["text"]} for x in thread],
                        "recurrence_candidates": [{"id": x["id"], "text": x["text"], "ts": x["ts"]} for x in recur]})
    print(json.dumps(out, indent=1, ensure_ascii=False))
    return []


def cmd_link(root, a, kind, b):
    if kind not in ("thread", "recurrence"):
        return ["kind must be thread or recurrence"]
    items, _, _ = read_log(root)
    if a not in items or b not in items:
        return [f"unknown log item: {a if a not in items else b}"]
    append_log(root, [{"type": "link", "from": a, "kind": kind, "to": b,
                       "ts": datetime.datetime.now(datetime.timezone.utc).isoformat(timespec="seconds")}], "sigdec")
    print(f"linked {a} → {kind} of → {b}")
    return []


def recurrences(root, item_id):
    _, links, _ = read_log(root)
    return [l for l in links if l["kind"] == "recurrence" and item_id in (l["from"], l["to"])]


# ---------------------------------------------------------------- proposals

def next_id(root):
    nums = [int(p.stem[4:]) for p in (root / "decisions").glob("DEC-*.md") if p.stem[4:].isdigit()]
    rej = root / "decisions" / "rejected"
    if rej.exists():
        nums += [int(p.stem[4:]) for p in rej.glob("DEC-*.md") if p.stem[4:].isdigit()]
    return f"DEC-{(max(nums) + 1 if nums else 1):04d}"


def cmd_propose(root, data):
    cfg = config(root)
    rank, say = data.get("rank"), data.get("say", "").strip()
    if rank not in RANKS:
        return [f"rank must be one of {', '.join(RANKS)}"]
    if not re.search(rf"\b{rank}\b", say):
        return [f"the statement must contain {rank} in capitals"]
    scope_keys = data.get("scope", [])
    if not scope_keys:
        return ["give at least one scope key"]
    did = next_id(root)
    months = cfg["review_months"]["provisional"] if data.get("provisional") else cfg["review_months"][rank]
    meta = {"id": did, "status": "proposed", "rank": rank, "scope": scope_keys,
            "decision-makers": data.get("decision-makers") or route(root, scope_keys),
            "date": TODAY.isoformat(), "review": add_months(TODAY, months),
            "justification": data.get("justification", "pending")}
    for k in ("provisional", "relies-on", "evidence", "decided-by", "decided-in", "always", "verify", "overrides"):
        if data.get(k) not in (None, "", []):
            meta[k] = data[k]
    body = [say]
    for tag in ("because", "not", "do"):
        if data.get(tag):
            body.append(f"{tag.capitalize()}{'' if tag == 'because' else ':'} {data[tag]}")
    path = root / "decisions" / f"{did}.md"
    path.write_text("---\n" + "\n".join(f"{k}: {fm_value(v)}" for k, v in meta.items()) + "\n---\n"
                    + "\n".join(body) + "\n", encoding="utf-8")
    _, errors = validate(root)
    mine = [e for e in errors if e.startswith(did)]
    if mine:
        path.unlink()
        return mine
    print(f"{did} proposed → {', '.join(meta['decision-makers'])} (in the next digest)")
    return []


# ---------------------------------------------------------------- digest

def open_calls(root):
    out = []
    d = root / "decisions" / "calls"
    for f in sorted(d.glob("*.md")) if d.exists() else []:
        try:
            m, body = parse_record(f)
        except ValueError:
            continue
        if m.get("status") == "awaiting review":
            out.append((f, m, body))
    return out


def open_drift(root, statuses=("open", "noted")):
    out = []
    d = root / "decisions" / "drift"
    for f in sorted(d.glob("*.md")) if d.exists() else []:
        try:
            m, body = parse_record(f)
        except ValueError:
            continue
        if m.get("status") in statuses:
            out.append((f, m, body))
    return out


def cmd_digest(root, out_path=None):
    cfg = config(root)
    records, errors = validate(root)
    items, links, reasons = read_log(root)
    lines = [f"# Decisions digest · {TODAY.isoformat()}", "",
             "Tick one box per item, add text after the colon where asked, then run",
             f"`sigdec.py apply decisions/digests/{TODAY.isoformat()}.md` (or let the workflow do it).",
             "Untouched items come back next week.", ""]
    n = 0

    def block(ref, kind, to, text, options):
        nonlocal n
        n += 1
        lines.extend([f"### {ref} · {kind} · to: {', '.join(to)}", ""] + text + [""] + [f"- [ ] {o}" for o in options] + [""])

    props = [r for r in records if r["meta"].get("status") == "proposed"]
    if props:
        lines += ["## Proposals", ""]
    for r in props:
        m, st = r["meta"], statement(r["body"])
        ev = m.get("evidence", [])
        ev = [ev] if isinstance(ev, str) else ev
        text = [f"**{m['rank']}** — {st['say']}"]
        if st.get("because"):
            text.append(f"Because {st['because']}")
        text.append(f"Scope: {', '.join(m['scope'])}" + (" · provisional" if m.get("provisional") else ""))
        for e in ev[:5]:
            if e in items:
                it = items[e]
                text.append(f"> {it['text'][:160]} ({it['source']}, {it['ts'][:10]}, {it['who']})")
        rec = len({(l["from"], l["to"]) for e in ev for l in recurrences(root, e)})
        if rec:
            text.append(f"Said again {rec} time(s) on other days.")
        if m.get("decided-in"):
            text.append(f"Decided by {m.get('decided-by', '?')} in {m['decided-in']}: accept to record it, or reword.")
        if m.get("reword-requested"):
            text.append(f"Reword requested: {m['reword-requested']}")
        block(m["id"], "proposal", m["decision-makers"], text, ["accept", "reject: ", "reword: "])

    calls = open_calls(root)
    if calls:
        lines += ["## Calls (judgements waiting on a decision's signers)", ""]
    for f, m, body in calls:
        call = next((l.strip() for l in body.splitlines() if l.startswith("Call")), "")
        why = next((l.strip() for l in body.splitlines() if l.startswith("Why")), "")
        block(f"calls/{f.name}", "call", m.get("flagged-to", []) or ["?"],
              [f"On {m.get('decision', '?')}: {call}", why], ["make it a rule", "keep as a one-off", "overrule"])

    drifts = open_drift(root)
    if drifts:
        lines += ["## Drift (changes made outside the AI)", ""]
    for f, m, body in drifts:
        status = m.get("status")
        text = [body.splitlines()[0] if body else m.get("change", "")]
        if status == "noted":
            text.append("Touches a rule; nothing broken. For information.")
            if m.get("fix"):
                text.append(f"Sync: {m['fix']}")
            block(f"drift/{f.name}", "drift (noted)", [m.get("asked", "?")], text, ["seen"])
        else:
            text.append(f"Asked {m.get('asked', '?')} on {m.get('detected', '?')}; no answer yet.")
            if m.get("fix"):
                text.append(f"Proposed fix: {m['fix']}")
            block(f"drift/{f.name}", "drift", [m.get("asked", "?")], text, ["one-off", "new rule", "mistake"])

    due = [(r, lifecycle(r["meta"], TODAY, cfg)) for r in records]
    due = [(r, s) for r, s in due if s in ("due", "overdue", "lapsed")]
    if due:
        lines += ["## Reviews due", ""]
    for r, state in due:
        m = r["meta"]
        text = [f"**{m['rank']}** — {statement(r['body'])['say']}",
                f"Review date {m['review']} · {state}" + (" · never lapses (law or contract)" if never_lapses(m) else "")]
        cited = sum(1 for it in items.values() if m["id"] in it.get("text", ""))
        if cited:
            text.append(f"Mentioned in {cited} logged item(s).")
        block(m["id"], f"review ({state})", m["decision-makers"], text, ["renew", "reword: ", "end: "])

    since = (TODAY - datetime.timedelta(days=cfg["question_days"])).isoformat()
    cited = set()
    for r in records:
        ev = r["meta"].get("evidence", [])
        cited |= set([ev] if isinstance(ev, str) else ev)
    settled = [e for e in items.values() if e["label"] == "sounds-decided" and e["id"] not in reasons
               and e["id"] not in cited and e["ts"][:10] >= since]
    if settled:
        lines += ["## Said as settled (by someone who is not listed as deciding here)", ""]
    for e in sorted(settled, key=lambda x: x["ts"]):
        block(e["id"], "settled", route(root, e.get("scope", [])),
              [f"> {e['text'][:200]}", f"({e['who']}, {e['source']}, {e['ts'][:10]}) Should this become a rule?"],
              ["draft a proposal", "not a rule: "])
    qs = [e for e in items.values() if e["label"] == "judgement" and e["reason_type"] == "unknown"
          and e["id"] not in reasons and e["ts"][:10] >= since]
    if qs:
        lines += ["## Questions (a rule was stated without a reason)", ""]
    for e in sorted(qs, key=lambda x: x["ts"]):
        block(e["id"], "question", [e["who"]], [f"> {e['text'][:200]}", f"({e['source']}, {e['ts'][:10]}) Why?"],
              ["why: ", "no reason worth keeping"])

    if n == 0:
        lines.append("Nothing needs a decision this week.")
    d = root / "decisions" / "digests"
    d.mkdir(parents=True, exist_ok=True)
    path = Path(out_path) if out_path else d / f"{TODAY.isoformat()}.md"
    path.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"{path} · {n} item(s)")
    return []


# ---------------------------------------------------------------- apply (the only writer of accepted decisions)

def parse_digest(text):
    """Yield (ref, kind, [(option, extra_text)]) for every ticked box."""
    out, ref, kind = [], None, None
    for line in text.splitlines():
        h = re.match(r"^### (\S+) · ([^·]+?) · to:", line)
        if h:
            ref, kind = h.group(1), h.group(2).strip()
            continue
        t = re.match(r"^- \[[xX]\] ([^:]+?)(?::\s*(.*))?$", line)
        if t and ref:
            out.append((ref, kind, t.group(1).strip(), (t.group(2) or "").strip()))
    return out


def create_call_from_drift(root, m, body, digest):
    d = root / "decisions" / "calls"
    d.mkdir(parents=True, exist_ok=True)
    cfg = config(root)
    f = d / f"{TODAY.isoformat()}-drift-{slug(m.get('change', 'change'), 30)}.md"
    scope_keys = m.get("scope", []) or []
    meta = {"decision": m.get("decision", "-"), "date": TODAY.isoformat(), "work": f"drift: {m.get('change', '')}",
            "flagged-to": m.get("flagged-to", []) or [], "scope": scope_keys,
            "expires": add_months(TODAY, cfg["call_months"]) + "-01", "status": "awaiting review", "from": digest}
    f.write_text("---\n" + "\n".join(f"{k}: {fm_value(v)}" for k, v in meta.items()) + "\n---\n"
                 + f"Call ({m.get('asked', 'author')}): keep this change as a one-off.\n"
                 + "Applied to this work only, until the signers confirm, reword or overrule it.\n", encoding="utf-8")
    return f


def drift_answer(root, path, answer, digest="manual"):
    m, body = parse_record(path)
    answer = answer.replace(" ", "-")
    if answer == "one-off":
        c = create_call_from_drift(root, m, body, digest)
        set_fields(path, {"answer": "one-off", "outcome": f"call {c.name}", "status": "resolved"})
    elif answer == "new-rule":
        set_fields(path, {"answer": "new-rule", "outcome": "rule requested (drafted by sig-dec-review)", "status": "rule requested"})
    elif answer == "mistake":
        set_fields(path, {"answer": "mistake", "outcome": "fix requested", "status": "fix requested"})
    elif answer == "seen":
        set_fields(path, {"status": "seen"})
    else:
        return [f"answer must be one-off, new-rule or mistake, not '{answer}'"]
    print(f"{path.name}: {answer}")
    return []


def cmd_apply(root, digest_path):
    cfg = config(root)
    dp = Path(digest_path)
    text = dp.read_text(encoding="utf-8")
    if text.startswith("applied:"):
        return [f"{dp} was already applied"]
    rel = str(dp)
    done, errors = [], []
    for ref, kind, opt, extra in parse_digest(text):
        try:
            if kind == "proposal":
                f = root / "decisions" / f"{ref}.md"
                if opt == "accept":
                    set_fields(f, {"status": "accepted", "accepted-in": rel, "date": TODAY.isoformat()})
                elif opt == "reject":
                    set_fields(f, {"status": "rejected", "end-reason": extra or "rejected in digest"})
                    (root / "decisions" / "rejected").mkdir(exist_ok=True)
                    shutil.move(str(f), str(root / "decisions" / "rejected" / f.name))
                elif opt == "reword":
                    set_fields(f, {"reword-requested": extra or "see digest"})
            elif kind == "call":
                f = root / "decisions" / ref
                status = {"make it a rule": "rule requested", "keep as a one-off": "confirmed one-off",
                          "overrule": "overruled"}[opt]
                set_fields(f, {"status": status, "settled-in": rel})
            elif kind.startswith("drift"):
                errors += drift_answer(root, root / "decisions" / ref, opt, rel)
            elif kind.startswith("review"):
                f = root / "decisions" / f"{ref}.md"
                m, _ = parse_record(f)
                if opt == "renew":
                    set_fields(f, {"review": add_months(TODAY, cfg["review_months"][m["rank"]]), "renewed-in": rel})
                elif opt == "reword":
                    set_fields(f, {"reword-requested": extra or "see digest"})
                elif opt == "end":
                    set_fields(f, {"status": "retired", "end-reason": extra or "ended in review", "ended": TODAY.isoformat()})
            elif kind == "settled":
                append_log(root, [{"type": "reason", "for": ref, "text": extra or opt,
                                   "request": opt == "draft a proposal",
                                   "ts": datetime.datetime.now(datetime.timezone.utc).isoformat(timespec="seconds")}], "sigdec")
            elif kind == "question":
                why = extra if opt == "why" else "no reason worth keeping"
                append_log(root, [{"type": "reason", "for": ref, "text": why,
                                   "ts": datetime.datetime.now(datetime.timezone.utc).isoformat(timespec="seconds")}], "sigdec")
            done.append(f"{ref}: {opt}" + (f" ({extra})" if extra else ""))
        except (KeyError, FileNotFoundError, ValueError) as e:
            errors.append(f"{ref}: could not apply '{opt}': {e}")
    for d in done:
        print("applied  " + d)
    dp.write_text(f"applied: {TODAY.isoformat()}\n\n" + text, encoding="utf-8")
    errors += compile_(root)
    return errors


# ---------------------------------------------------------------- tidy

def cmd_tidy(root):
    cfg = config(root)
    records, _ = validate(root)
    counts = {}
    for r in records:
        s = lifecycle(r["meta"], TODAY, cfg)
        if s:
            counts[s] = counts.get(s, 0) + 1
    expired = 0
    d = root / "decisions" / "calls"
    for f in sorted(d.glob("*.md")) if d.exists() else []:
        try:
            m, _ = parse_record(f)
        except ValueError:
            continue
        if (m.get("expires") and str(m["expires"]) < TODAY.isoformat()
                and m.get("status") in ("awaiting review", "confirmed one-off")):
            set_fields(f, {"status": "expired"})
            expired += 1
    archived = 0
    ld = root / "decisions" / "log"
    if ld.exists():
        cutoff = (TODAY - datetime.timedelta(days=cfg["log_keep_days"])).isoformat()
        for f in ld.glob("*.jsonl"):
            if f.name[:10] < cutoff:
                (ld / "archive").mkdir(exist_ok=True)
                shutil.move(str(f), str(ld / "archive" / f.name))
                archived += 1
    print("decisions: " + (", ".join(f"{v} {k}" for k, v in sorted(counts.items())) or "none accepted"))
    print(f"calls expired: {expired} · log files archived: {archived}")
    return compile_(root)


# ---------------------------------------------------------------- drift

def normalise(src):
    """DTCG tokens ({"$value": ...}, aliases "{a.b}") or a flat {path: value} map → {path: {value, alias, decisions}}."""
    data = json.loads(Path(src).read_text(encoding="utf-8"))
    flat = {}

    def walk(node, path):
        if isinstance(node, dict) and "$value" in node:
            v = node["$value"]
            alias = v[1:-1] if isinstance(v, str) and v.startswith("{") and v.endswith("}") else None
            decs = node.get("$extensions", {}).get("org.sigdec.decisions", [])
            flat[".".join(path)] = {"value": None if alias else v, "alias": alias, "decisions": decs}
        elif isinstance(node, dict):
            for k, v in node.items():
                if not k.startswith("$"):
                    walk(v, path + [k])
        else:
            alias = node[1:-1] if isinstance(node, str) and node.startswith("{") and node.endswith("}") else None
            flat[".".join(path)] = {"value": None if alias else node, "alias": alias, "decisions": []}
    if all(not isinstance(v, dict) for v in data.values()):
        for k, v in data.items():
            walk(v, [k])
    else:
        walk(data, [])
    return flat


def show(t):
    if t is None:
        return "(absent)"
    # Backticks keep values like #C8102E from being read as a front-matter comment.
    return "`{" + t["alias"] + "}`" if t.get("alias") else f"`{t.get('value')}`"


def cmd_drift_normalise(src, out):
    flat = normalise(src)
    Path(out).parent.mkdir(parents=True, exist_ok=True)
    Path(out).write_text(json.dumps(flat, indent=1, sort_keys=True) + "\n", encoding="utf-8")
    print(f"{out} · {len(flat)} tokens")
    return []


def load_flat(p):
    d = json.loads(Path(p).read_text(encoding="utf-8"))
    if d and all(isinstance(v, dict) and set(v) >= {"value", "alias"} for v in d.values()):
        return d
    return normalise(p)


def violates(rule, tok):
    ref = tok.get("alias") or str(tok.get("value"))
    for pat in rule.get("must_not_alias", []):
        if tok.get("alias") and fnmatch.fnmatch(tok["alias"], pat):
            return f"must not use {pat}"
    if rule.get("must_alias") and not any(fnmatch.fnmatch(tok.get("alias") or "", p) for p in rule["must_alias"]):
        return f"must use one of {', '.join(rule['must_alias'])}"
    if rule.get("allowed_values") and ref not in [str(v) for v in rule["allowed_values"]]:
        return f"must be one of {', '.join(map(str, rule['allowed_values']))}"
    return None


def cmd_drift_run(root, side, before, after, other=None, who=None):
    records, _ = validate(root)
    decs = {r["meta"]["id"]: r for r in records}
    rules_f = root / "sync" / "rules.json"
    rules = json.loads(rules_f.read_text(encoding="utf-8")) if rules_f.exists() else []
    truth_f = root / "sync" / "truth.json"
    truth = json.loads(truth_f.read_text(encoding="utf-8")) if truth_f.exists() else {}
    at = lambda x: x if Path(x).is_absolute() or Path(x).exists() else root / x  # paths may be given from the root
    a, b = load_flat(at(before)), load_flat(at(after))
    o = load_flat(at(other)) if other else None
    who = who or "the file owner"
    d = root / "decisions" / "drift"
    d.mkdir(parents=True, exist_ok=True)
    counts = {"untouched": 0, "touches": 0, "contradicts": 0}
    to_sync = []
    for path in sorted(set(a) | set(b)):
        old, new = a.get(path), b.get(path)
        if old is not None and new is not None and show(old) == show(new):
            continue
        tok = new or old
        linked = set(tok.get("decisions", []) or [])
        hit_rules = [r for r in rules if any(fnmatch.fnmatch(path, p) for p in r.get("paths", []))]
        linked |= {r["decision"] for r in hit_rules}
        broken = [(r, violates(r, new)) for r in hit_rules if new is not None and violates(r, new)]
        cls = "contradicts" if broken else "touches" if linked else "untouched"
        counts[cls] += 1
        if cls == "untouched":
            if o is not None:
                layer = next((k for k in truth if path.startswith(k)), None)
                winner = truth.get(layer) if layer else truth.get("default")
                ot = o.get(path)
                if winner and (ot is None or show(ot) != show(new)):
                    to_sync.append(f"- `{path}`: {side} changed it to {show(new)}; " +
                                   (f"{side} wins, so set the other side to {show(new)}" if winner == side
                                    else f"{winner} wins, so set {side} back to {show(ot)}"))
            continue
        dec_id = broken[0][0]["decision"] if broken else sorted(linked)[0]
        dr = decs.get(dec_id)
        say = statement(dr["body"])["say"] if dr else ""
        rank = dr["meta"]["rank"] if dr else "?"
        change = f"{path}: {show(old)} → {show(new)}"
        fix = ""
        if o is not None:
            layer = next((k for k in truth if path.startswith(k)), None) or truth.get("default")
            winner = truth.get(layer, layer) if layer in truth else truth.get("default")
            ot = o.get(path)
            if ot is not None and show(ot) != show(new):
                if broken:
                    fix = (f"nothing is copied until answered: if a mistake, revert {side} to {show(old)}; "
                           f"if a new rule or one-off, {'the other side follows' if winner == side else winner + ' is updated by hand'}")
                elif winner == side:
                    fix = f"{side} wins for {path}: update the other side to {show(new)}"
                elif winner:
                    fix = f"{winner} wins for {path}: revert {side} to {show(ot)}"
        meta = {"detected": TODAY.isoformat(), "source": side, "change": change, "class": cls, "decision": dec_id,
                "scope": dr["meta"]["scope"] if dr else [], "flagged-to": dr["meta"]["decision-makers"] if dr else [],
                "asked": who, "status": "open" if cls == "contradicts" else "noted"}
        if fix:
            meta["fix"] = fix
        if cls == "contradicts":
            q = (f"{path} changed from {show(old)} to {show(new)}. {dec_id} ({rank}) says: {say} "
                 f"({broken[0][1]}). Is this a one-off, a new rule, or a mistake?")
        else:
            q = f"{change}. This touches {dec_id} ({rank}): {say} Nothing appears broken."
        f = d / f"{TODAY.isoformat()}-{slug(path, 40)}.md"
        f.write_text("---\n" + "\n".join(f"{k}: {fm_value(v)}" for k, v in meta.items()) + "\n---\n" + q + "\n",
                     encoding="utf-8")
        print(f"{cls:<12} {change}" + (f"\n    question → {who}: {q}" if cls == "contradicts" else ""))
    if to_sync:
        f = root / "sync" / "to-sync.md"
        f.parent.mkdir(exist_ok=True)
        head = "" if f.exists() else "# Changes to copy between Figma and code (no decision involved)\n\nDelete a line once done.\n\n"
        with f.open("a", encoding="utf-8") as fh:
            fh.write(head + f"## {TODAY.isoformat()} · from {side}\n\n" + "\n".join(to_sync) + "\n\n")
        print(f"{len(to_sync)} change(s) to copy, listed in sync/to-sync.md")
    print(f"\n{counts['untouched']} untouched · {counts['touches']} touch a rule · {counts['contradicts']} contradict a rule")
    return []


# ---------------------------------------------------------------- seed

def cmd_seed(root, out):
    out = Path(out)
    if out.exists() and any(out.iterdir()):
        return [f"{out} is not empty"]
    records, errors = validate(root)
    if errors:
        return errors
    (out / "decisions").mkdir(parents=True)
    keep = [r for r in records if r["meta"].get("status") in ("accepted", "promoted")]
    for r in keep:
        shutil.copy(r["path"], out / "decisions" / r["path"].name)
        j = r["meta"].get("justification", "")
        if j and j != "pending" and (root / j).exists():
            (out / j).parent.mkdir(parents=True, exist_ok=True)
            shutil.copy(root / j, out / j)
        v = r["meta"].get("verify", "")
        if v and ":" not in v and (root / "checks" / f"{v}.md").exists():
            (out / "checks").mkdir(exist_ok=True)
            shutil.copy(root / "checks" / f"{v}.md", out / "checks" / f"{v}.md")
    for name in ("scopes.txt", "owners.json", "config.json"):
        if (root / "decisions" / name).exists():
            shutil.copy(root / "decisions" / name, out / "decisions" / name)
    for name in ("rules.json", "truth.json"):
        if (root / "sync" / name).exists():
            (out / "sync").mkdir(exist_ok=True)
            shutil.copy(root / "sync" / name, out / "sync" / name)
    for sub in ("calls", "log", "drift", "digests"):
        (out / "decisions" / sub).mkdir()
        (out / "decisions" / sub / ".gitkeep").write_text("")
    musts = [r for r in keep if r["meta"]["rank"] == "MUST"]
    pack = ["# Ratification pack", "", "Confirm, reword or end each MUST. SHOULDs and MAYs carry over with their review dates.", ""]
    for r in musts:
        m = r["meta"]
        pack += [f"### {m['id']} · review · to: {', '.join(m['decision-makers'])}", "",
                 f"**MUST** — {statement(r['body'])['say']}",
                 f"Decided by: {m.get('decided-by', 'not recorded')} · justification: {m.get('justification', '-')}", "",
                 "- [ ] renew", "- [ ] reword: ", "- [ ] end: ", ""]
    (out / "decisions" / "digests" / "ratification.md").write_text("\n".join(pack) + "\n", encoding="utf-8")
    (out / "AGENTS.md").write_text("# Agents\n\n" + BEGIN + "\n" + END + "\n", encoding="utf-8")
    compile_(out)
    print(f"{out} · {len(keep)} decisions · {len(musts)} MUSTs in decisions/digests/ratification.md")
    return []


def main():
    global TODAY
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--root", default=".", help="project root that holds decisions/")
    p.add_argument("--today", help="YYYY-MM-DD, to run as if on that date (default: today)")
    p.add_argument("--days", type=int, default=7, help="repeats: how many days back to look")
    p.add_argument("--side", help="drift run: figma or code")
    p.add_argument("--before"), p.add_argument("--after"), p.add_argument("--other"), p.add_argument("--who")
    p.add_argument("--out", help="digest: write somewhere other than decisions/digests/")
    p.add_argument("command", choices=["validate", "compile", "scope", "review", "log", "repeats", "link", "propose",
                                       "digest", "apply", "tidy", "drift", "seed"])
    p.add_argument("keys", nargs="*")
    a = p.parse_args()
    root = Path(a.root)
    if a.today:
        TODAY = datetime.date.fromisoformat(a.today)
    if not (root / "decisions").is_dir():
        sys.exit(f"No decisions/ folder in {root.resolve()}")
    errors = []
    if a.command == "validate":
        records, errors = validate(root)
        if not errors:
            print(f"{len(records)} records valid")
    elif a.command == "compile":
        errors = compile_(root)
    elif a.command == "scope":
        if not a.keys:
            sys.exit("Give at least one scope key, for example: component:data-table action:delete")
        errors = scope(root, a.keys)
    elif a.command == "review":
        errors = review(root, TODAY)
    elif a.command in ("log", "propose"):
        data = json.loads(sys.stdin.read())
        errors = cmd_log(root, data) if a.command == "log" else cmd_propose(root, data)
    elif a.command == "repeats":
        errors = cmd_repeats(root, a.days)
    elif a.command == "link":
        if len(a.keys) != 3:
            sys.exit("link A thread|recurrence B")
        errors = cmd_link(root, *a.keys)
    elif a.command == "digest":
        errors = cmd_digest(root, a.out)
    elif a.command == "apply":
        if len(a.keys) != 1:
            sys.exit("apply <digest.md>")
        errors = cmd_apply(root, a.keys[0])
    elif a.command == "tidy":
        errors = cmd_tidy(root)
    elif a.command == "drift":
        sub = a.keys[0] if a.keys else ""
        if sub == "normalise" and len(a.keys) == 3:
            errors = cmd_drift_normalise(a.keys[1], a.keys[2])
        elif sub == "run" and a.side and a.before and a.after:
            errors = cmd_drift_run(root, a.side, a.before, a.after, a.other, a.who)
        elif sub == "answer" and len(a.keys) == 3:
            f = next((root / "decisions" / "drift").glob(a.keys[1] + "*"), None)
            errors = drift_answer(root, f, a.keys[2]) if f else [f"no drift item {a.keys[1]}"]
        else:
            sys.exit("drift normalise SRC OUT | drift run --side S --before A --after B [--other C] | drift answer ID ANSWER")
    elif a.command == "seed":
        if len(a.keys) != 1:
            sys.exit("seed <out-folder>")
        errors = cmd_seed(root, a.keys[0])
    for e in errors:
        print("error: " + e, file=sys.stderr)
    sys.exit(1 if errors else 0)


if __name__ == "__main__":
    main()
