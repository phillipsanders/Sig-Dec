"""Approval point 1: freeze the materials.

    python3 scripts/freeze.py --runs-per-cell 12

Runs per cell is 12, the author's decision (9 December 2026); the documents are written for it. Fewer runs at
approval point 2 ("reduce") is `run.py main --reduce-to N`, recorded in results/DEVIATIONS.md; config.json
stays frozen. The script rebuilds and checks every version (VERIFY.sh), runs the scoring tests, reads the Figma
library digest, fills the hash table in PREREGISTRATION.md, then writes FREEZE.sha256: one line per frozen file,
PREREGISTRATION.md and the trap map included (Amendment 6). It does not commit: the author commits and tags
afterwards, for example
    git add phase-2 && git commit -m "Freeze Experiment 2" && git tag exp2-freeze
`run.py pilot` and `run.py main` refuse to start if any frozen file differs from FREEZE.sha256.
"""
import argparse, hashlib, json, re, subprocess, sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from common import CONFIG, ROOT, mcp_config_path  # noqa: E402

FROZEN = ["source", "build", "scripts", "tests", "config.json", "VERIFY.sh", "design/TRAPS.md", "design/RATER-RUBRIC.md", "design/AUDIT-RUBRIC.md",
          "PREREGISTRATION.md"]


def files():
    out = []
    for item in FROZEN:
        p = ROOT / item
        out += sorted(x for x in p.rglob("*") if x.is_file() and "__pycache__" not in x.parts) if p.is_dir() else [p]
    return out


def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def tree(prefix):
    h = hashlib.sha256()
    for p in files():
        rel = str(p.relative_to(ROOT))
        if rel == prefix or rel.startswith(prefix + "/"):
            h.update(f"{rel}\0{sha(p)}\n".encode())
    return h.hexdigest()


def frozen_cli():
    f = ROOT / "FREEZE.sha256"
    m = re.search(r"Claude Code (.+)$", f.read_text().splitlines()[0]) if f.exists() else None
    return m.group(1).strip() if m else None


def check():
    """Return the frozen files that changed since the freeze (empty list if none); None if not frozen yet."""
    f = ROOT / "FREEZE.sha256"
    if not f.exists():
        return None
    want = dict(line.split("  ", 1)[::-1] for line in f.read_text().splitlines() if line and not line.startswith("#"))
    now = {str(p.relative_to(ROOT)): sha(p) for p in files()}
    return sorted(k for k in set(want) | set(now) if want.get(k) != now.get(k))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--runs-per-cell", type=int, required=True, choices=[12])
    a = ap.parse_args()
    cfg_path = ROOT / "config.json"
    cfg = json.loads(cfg_path.read_text())
    cfg["runs_per_cell"] = a.runs_per_cell
    cfg_path.write_text(json.dumps(cfg, indent=2) + "\n")
    subprocess.run(["./VERIFY.sh"], cwd=ROOT, check=True)
    subprocess.run([sys.executable, "tests/test_score.py"], cwd=ROOT, check=True)

    from figma_bridge import FigmaBridge
    from page_export import fingerprint
    with FigmaBridge(mcp_config_path(), CONFIG["figma"]["file_key"], CONFIG["figma"]["file_name"], timeout=300) as fb:
        fp = fingerprint(fb)
    if "digest" not in fp:
        raise SystemExit(f"cannot read the library digest: {fp}")

    cli = subprocess.run(["claude", "--version"], capture_output=True, text=True).stdout.strip()
    # the hash table first, so that PREREGISTRATION.md is hashed as it will be committed
    rows = {"`source/` (tree)": tree("source"), "`build/` (tree)": tree("build"),
            "`scripts/score.py`": sha(ROOT / "scripts/score.py"), "`scripts/analyze.py`": sha(ROOT / "scripts/analyze.py"),
            "`config.json` (seed, runs per cell)": sha(cfg_path),
            "`design/RATER-RUBRIC.md`": sha(ROOT / "design/RATER-RUBRIC.md"),
            "Claude Code version": cli,
            "Figma `components` page digest": f"{fp['digest']} (both library pages, every variable and style)"}
    pre = ROOT / "PREREGISTRATION.md"
    s = pre.read_text()
    for k, v in rows.items():
        s = re.sub(r"(?m)^\| " + re.escape(k) + r" \|.*\|$", f"| {k} | {v} |", s)
    s = s.replace("| This file | (the tagged commit) |", "| Every frozen file, this one included | `FREEZE.sha256` |\n| This file | (the tagged commit) |", 1) \
        if "`FREEZE.sha256`" not in s else s
    pre.write_text(s)

    styles = sum(fp.get(k, 0) for k in ("text_styles", "effect_styles", "paint_styles", "grid_styles"))
    lines = [f"# Experiment 2 freeze; runs per cell {a.runs_per_cell}; Figma library digest {fp['digest']} "
             f"({fp['nodes']} nodes, {fp['variables']} variables, {styles} styles); "
             f"model {CONFIG['model']}; Claude Code {cli}"]
    lines += [f"{sha(p)}  {p.relative_to(ROOT)}" for p in files()]
    (ROOT / "FREEZE.sha256").write_text("\n".join(lines) + "\n")
    print(f"frozen: {len(lines) - 1} files, runs per cell {a.runs_per_cell}, library {fp['digest']}. Now commit and tag.")


if __name__ == "__main__":
    main()
