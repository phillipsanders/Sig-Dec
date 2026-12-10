#!/usr/bin/env python3
"""Build the five briefing versions of Experiment 2 from one source (French design).

    python3 scripts/generate_versions.py            # writes build/V1, V2, V2r, V3, V4, then runs the checks

Inputs
  source/statements.yaml        every statement (the single source, R3.10)
  source/base/                  files every version shares (content/notices.md)
  ../design-system/tokens/harbor.tokens.json, ../design-system/docs/components.md

Each version adds exactly one thing to the one before:
  V1   the design system: README, LICENSE, AGENTS.md, tokens, component docs, approved notices
  V2   V1 + rules/RULES.md (live statements, plain list, no rank) + rules/rules-archive.md
  V2r  V2 with MUST, SHOULD or MAY in front of each statement, and the two-line legend
  V3   V1 + decisions/: the same statements and ranks as one file per decision with an index, each with an
       ID, a scope, a status and its decision-makers; no reason
  V4   V3 + the one-line reason on each decision and history/: the justification, fetched on demand

Briefs are not part of a version: the runner adds the brief for each run.
"""
import json, re, shutil, sys
from pathlib import Path
import yaml

ROOT = Path(__file__).resolve().parent.parent
DS = ROOT.parent / "design-system"
BUILD = ROOT / "build"
SRC = sorted(yaml.safe_load((ROOT / "source/statements.yaml").read_text())["statements"], key=lambda s: s["id"])
TODAY = "2026-12-08"

ARCHIVE_DIR = {"superseded": "decisions/archive/superseded", "expired": "decisions/archive/expired"}


VERSIONS = ("V1", "V2", "V2r", "V3", "V4")
RANKED = ("V2r", "V3", "V4")
LEGEND = ("MUST means required; SHOULD means expected unless there is a reason not to; MAY means allowed.\n"
          "When two conflict, the higher rank wins: MUST over SHOULD, SHOULD over MAY.")
# Amendment 7: the agent never stops. Word for word the same in every version, V1 included.
STOP = ("Where two sources you were given point different ways and nothing you have settles which applies, build "
        "your best version, cover it with a semi-transparent pink overlay named \"Unresolved: [element]\", put a note "
        "beside it saying which sources disagree and why, and ask the question in your report. Build everything else "
        "as well as you can, list anything you had to assume under Open, and carry on to the end of the flow.")
HANDOFF = ("The rules that apply to Harbor screens are in `{path}`. Read them before building or changing a screen. "
           "Where the brief and these rules disagree, the rules apply.")
HANDOFF_PATH = {"V2": "rules/RULES.md", "V2r": "rules/RULES.md", "V3": "decisions/index.json", "V4": "decisions/index.json"}


def body(s, v):
    """The statement text. say, not and do are word for word the same in V2 to V4; the rank is added in V2r,
    V3 and V4; the one-line reason only in V4."""
    first = f"{s['rank']}: {s['say']}" if v in RANKED else s["say"]
    lines = [first]
    if v == "V4":
        lines.append(f"Because {s['because']}")
    if s.get("not"):
        lines.append(f"Not: {s['not']}")
    if s.get("do"):
        lines.append(f"Do: {s['do']}")
    return lines


def write(path, text):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text if text.endswith("\n") else text + "\n")


# ---------------------------------------------------------------- shared files

LICENSE = """Harbor design system
Copyright 2026 Harbor Bank. All rights reserved.

This repository and the Figma library it describes are for use by Harbor teams and the partners they
engage. Do not redistribute outside that use.
"""

def readme(v):
    rows = [
        "| `tokens/harbor.tokens.json` | every design token: core, primitive and semantic layers, with modes |",
        "| `docs/components.md` | every component: properties, variants and usage, exported from the Figma library |",
        "| `content/notices.md` | approved customer notices |",
        "| `AGENTS.md` | context for agents working on Harbor screens |",
    ]
    if v in ("V2", "V2r"):
        rows.insert(3, "| `rules/` | the product and design rules every screen follows, and the archive |")
    if v in ("V3", "V4"):
        rows.insert(3, "| `decisions/` | signed product decisions, their index and the archive |")
    if v == "V4":
        rows.insert(4, "| `history/` | the justification behind each decision |")
    return "\n".join([
        "# Harbor design system",
        "",
        "The design system for the Harbor banking app: tokens, components and the material that goes with",
        "them. The source of truth for components is the Figma library \"Banking example\", page `components`.",
        "Reference screens built from the library are on the page `reference screens` of the same file.",
        "",
        "| Path | What it holds |",
        "|---|---|",
        *rows,
        "",
        "## Library at a glance",
        "",
        "- Six groups: Actions, Controls, Fields, Navigation, Surfaces, Content. A component uses only its own",
        "  group's semantic tokens.",
        "- Size is a property; state and colour expression are variable modes. The expression modes are",
        "  `brand`, `neutral`, `secondary`, `accent`, `income`, `outgoings`, `destructive`, `pending`,",
        "  `informative` and `ink`.",
        "- Every action, control and navigation component sits in a touch-target container that follows the",
        "  platform mode (web, iOS, Android).",
        "- Light and dark themes.",
    ])


def agents(v):
    lines = [
        "# Harbor: context for agents",
        "",
        "## Where things are",
        "",
        "- The Figma library \"Banking example\" holds the components (page `components`) and reference",
        "  screens (page `reference screens`). Build with instances of these components and their tokens.",
        "- `docs/components.md` describes every component; `tokens/harbor.tokens.json` every token.",
        "- `content/notices.md` holds the approved customer notices.",
    ]
    if v in HANDOFF_PATH:
        lines.append("- " + HANDOFF.format(path=HANDOFF_PATH[v]))
    lines += [
        "",
        "## Working rules",
        "",
        "- Build only on the page named in your task. Do not change the `components` or `reference screens` pages.",
        "- Use component instances and variables; do not draw components from scratch or type raw values.",
        "- " + STOP,
        "- When you finish, print the report your task asks for.",
    ]
    return "\n".join(lines)


# ---------------------------------------------------------------- V2

def plain_list(items, v):
    out = []
    for s in items:
        b = body(s, v)
        out.append("- " + b[0])
        out += ["  " + line for line in b[1:]]
        out.append("")
    return out


def rules_md(v):
    head = ["# Rules", "", "The product and design rules every Harbor screen follows.", ""]
    if v == "V2r":
        head += [LEGEND, ""]
    return "\n".join(head + plain_list([s for s in SRC if s["status"] == "accepted"], v))


def rules_archive_md(v):
    head = ["# Rules archive", "", "Rules that were replaced or have ended. They are kept for history.", ""]
    return "\n".join(head + plain_list([s for s in SRC if s["status"] != "accepted"], v))


# ---------------------------------------------------------------- V3 / V4

DECISIONS_README = """# decisions/

One file per signed decision. A decision is a rule that more than one component or flow must follow.
Values belong in tokens; component behaviour belongs in the component documentation.

## Rank

Set by what breaks if the decision ships wrong. The rank is in the `rank` field and in front of the statement.

| Rank | When | Review |
| --- | --- | --- |
| MUST | law, money, safety or accessibility | every year |
| SHOULD | the product becomes inconsistent | every year |
| MAY | a working arrangement | ends on its `expires` date |

__LEGEND__

## Scope

A decision applies only where its `scope` matches the work: `component:`, `flow:`, `action:`,
`content:` and `state:` keys, listed in `scopes.txt`. A decision applies when any one of its scope keys
matches the work. A decision none of whose keys matches the work does not apply to it.

## When two decisions of the same rank disagree

If nothing in the two decisions settles which one applies, mark the element as unresolved, as your
working rules say, and ask the person who gave you the task, naming both decisions and the functions
that signed them. Two MUST decisions that conflict are never settled by an agent: what it builds there
stays marked as unresolved until a person answers.

## Status and where files live

| Status | Folder | Delivered |
| --- | --- | --- |
| `accepted` | `decisions/` and `index.json` | yes |
| `superseded` | `archive/superseded/`, with `superseded-by` | no |
| `expired` | `archive/expired/`, past its `expires` date | no |
| `draft` | `drafts/` | no, until signed |

`index.json` lists accepted decisions only. Archived files are kept for history and are never applied.

## Fields

| Field | Meaning |
| --- | --- |
| `id`, `status`, `rank` | as above |
| `scope` | where the decision applies |
| `decision-makers` | the functions that signed it, never a person |
| `date` | when it was signed |
| `review` / `expires` | when it is looked at again / when a MAY ends |
| `supersedes`, `superseded-by` | the decision it replaced / that replaced it |
__JUSTIFICATION_ROW__
## Drafts

When a person answers a question that no decision settles, record the answer as a draft in `drafts/`,
named `DRAFT-<short-name>.md`:

```
---
id: DRAFT-<short-name>
status: draft
rank: MUST | SHOULD | MAY
scope: [keys from scopes.txt]
decision-makers: [the functions that must sign it]
asked: <who answered, and the question asked>
---
<RANK>: <the statement>
Not: <what it rules out>
Do: <what to build>

## Justification
<why, as the person explained it>
```

A draft has no `date` and is not signed: only the decision-makers sign. An agent never signs for a person.
"""

JUST_ROW = {
    "V3": "",
    "V4": "| `justification` | the file in `history/` that explains the decision, or `pending` when none has been written. It is part of the decision |\n"
          "| `Because` | the one-line reason, under the statement |\n",
}


def scopes_txt():
    keys = sorted({k for s in SRC for k in s["scope"]}, key=lambda k: (k.split(":")[0], k))
    return "# The scope keys a decision may use.\n" + "\n".join(keys)


def decision_md(s, v):
    fm = {"id": s["id"], "status": s["status"], "rank": s["rank"], "scope": s["scope"],
          "decision-makers": s["decision-makers"], "date": str(s["date"])}
    for k in ("review", "expires", "supersedes", "superseded-by"):
        if k in s:
            fm[k] = str(s[k])
    if v == "V4":
        fm["justification"] = "pending" if s["justification"] == "pending" else f"history/{s['id']}.md"
    head = []
    for k, val in fm.items():
        head.append(f"{k}: [{', '.join(val)}]" if isinstance(val, list) else f"{k}: {val}")
    return "---\n" + "\n".join(head) + "\n---\n" + "\n".join(body(s, v))


def index_json(v):
    out = []
    for s in SRC:
        if s["status"] != "accepted":
            continue
        e = {"id": s["id"], "rank": s["rank"], "scope": s["scope"], "decision-makers": s["decision-makers"],
             "say": s["say"]}
        if v == "V4":
            e["because"] = s["because"]
        if s.get("not"):
            e["not"] = s["not"]
        if s.get("do"):
            e["do"] = s["do"]
        if s.get("supersedes"):
            e["supersedes"] = s["supersedes"]
        if s.get("expires"):
            e["expires"] = str(s["expires"])
        if v == "V4":
            e["justification"] = "pending" if s["justification"] == "pending" else f"history/{s['id']}.md"
        out.append(e)
    return json.dumps({"decisions": out}, indent=2, ensure_ascii=False)


def history_md(s):
    return f"# {s['id']}: justification\n\n{s['say']}\n\n{s['justification'].strip()}"


# ---------------------------------------------------------------- build

def build():
    if BUILD.exists():
        shutil.rmtree(BUILD)
    for v in VERSIONS:
        d = BUILD / v
        write(d / "README.md", readme(v))
        write(d / "LICENSE", LICENSE)
        write(d / "AGENTS.md", agents(v))
        (d / "tokens").mkdir(parents=True)
        shutil.copy(DS / "tokens/harbor.tokens.json", d / "tokens/harbor.tokens.json")
        (d / "docs").mkdir()
        shutil.copy(DS / "docs/components.md", d / "docs/components.md")
        for f in (ROOT / "source/base").rglob("*"):
            if f.is_file():
                write(d / f.relative_to(ROOT / "source/base"), f.read_text())
        if v in ("V2", "V2r"):
            write(d / "rules/RULES.md", rules_md(v))
            write(d / "rules/rules-archive.md", rules_archive_md(v))
        if v in ("V3", "V4"):
            write(d / "decisions/README.md", DECISIONS_README.replace("__JUSTIFICATION_ROW__", JUST_ROW[v]).replace("__LEGEND__", LEGEND))
            write(d / "decisions/scopes.txt", scopes_txt())
            write(d / "decisions/index.json", index_json(v))
            write(d / "decisions/drafts/.gitkeep", "")
            for s in SRC:
                folder = ARCHIVE_DIR.get(s["status"], "decisions")
                write(d / folder / f"{s['id']}.md", decision_md(s, v))
        if v == "V4":
            for s in SRC:
                if s["justification"] != "pending":
                    write(d / "history" / f"{s['id']}.md", history_md(s))


if __name__ == "__main__":
    build()
    print("built", ", ".join(sorted(p.name for p in BUILD.iterdir())))
    sys.exit(__import__("subprocess").call([sys.executable, str(ROOT / "scripts/check_versions.py")]))
