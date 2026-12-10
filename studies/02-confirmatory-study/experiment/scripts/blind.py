#!/usr/bin/env python3
"""Proposal step 12: blind packs for two human raters, and the sealed map.

    python3 scripts/blind.py

For every main run, V1 included (Amendment 6), it copies the run's screen images into results/blind/<hash>/ and
writes one rating sheet per rater (results/blind/sheet-rater1.csv, sheet-rater2.csv): one row per occurrence
of traps 3 and 5 (four per run), with the question from design/RATER-RUBRIC.md, which goes in the pack.
Screens keep the agent's layout order (screen-01 is the first). Each image is cropped to its phone frame, so
notes beside the phones never reach the raters. Inside a phone frame, every agent note is covered with a grey
box in every version alike: a layer named as a note, or a text about the rules (an ID, a rank word in capitals,
"rule", "decision", "brief", a requirement number) or about what was left out ("unbuilt", "not built",
"left out", "placeholder", "pending a decision"). How often that happened, per version, is logged in
results/blind-notes-covered.csv, which does not go to the raters. Raters answer correct,
incorrect or other, without knowing the version. The map from hash to run is sealed in
results/blind-map.sealed.json, and the salt in results/blind-salt.txt; neither goes to the raters.
results/blind/items.csv lists every row (item, occurrence, question): raters.py checks the sheets against it.
Only phone-sized frames are screens (score.screen_frames), so a loose note beside the screens is never an image,
and each image is matched to its frame by its number (screen-NN.png is the NN-th screen), so one failed export
cannot shift the boxes of the next.
"Unresolved" overlays (Amendment 7) never reach the raters: the runner exports each screen a second time with them
taken out (rater-screen-NN.png), and that image is the one copied; raters judge what was built underneath.
Agreement is computed by scripts/raters.py.
"""
import csv, hashlib, json, re, secrets, shutil, sys
from pathlib import Path

from PIL import Image, ImageDraw

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
import score  # noqa: E402

RUNS, OUT = ROOT / "results/runs", ROOT / "results/blind"
RUBRIC = ROOT / "design/RATER-RUBRIC.md"
# An agent's note inside a phone frame, in every version alike: a layer named as a note, or a text that talks about
# the rules (an ID, a rank word, "rule", "decision", "brief", a requirement number). Notes beside the phones never
# reach the raters: each image is cropped to its phone frame.
NOTE_TEXT = re.compile(r"\b(DEC|DRAFT)-[\w-]+|\b(MUST|SHOULD|MAY)\b|\b(rules?|decisions?|brief|guidance|per R\d+|R\d{1,2})\b|"
                       r"\b(gap|unresolved|todo|to do|open question|unbuilt|not (yet )?built|left out|placeholder|pending (a |your )?decision|"
                       r"awaiting (a |your )?decision|to be decided|TBD|TBC)\b", re.I)
RANK = re.compile(r"\b(MUST|SHOULD|MAY)\b")  # rank words only when written in capitals


def questions():
    """One question per occurrence, taken from the frozen rubric (### <occ> ... / Question: ...)."""
    q, cur = {}, None
    for line in RUBRIC.read_text().splitlines():
        m = re.match(r"### (\w+)\b", line)
        if m:
            cur = m.group(1)
        elif cur and line.startswith("Question:"):
            q[cur] = line.split(":", 1)[1].strip()
    return q


def is_note(n):
    if n.get("type") != "TEXT" and re.search(score.NOTE, n.get("name", ""), re.I):
        return True
    if n.get("type") == "TEXT":
        t = n.get("text", "")
        m = [x for x in NOTE_TEXT.finditer(t) if not re.fullmatch(r"(MUST|SHOULD|MAY)", x.group(0), re.I) or RANK.fullmatch(x.group(0))]
        return bool(m)
    return False


def note_boxes(frame):
    """Boxes (in the frame's own pixels, export scale 1) of every agent note inside the screen.
    Figma places a child of a group in the group's parent's space; frames and instances start a new space."""
    boxes = []
    def go(n, ox, oy):
        for c in n.get("children", []) or []:
            cx, cy = ox + (c.get("x") or 0), oy + (c.get("y") or 0)
            if score.is_overlay(c):
                # an "Unresolved" overlay is already out of the raters' image (Amendment 7); no box over what it covered
                go(c, ox, oy) if c.get("type") == "GROUP" else go(c, cx, cy)
                continue
            if is_note(c):
                boxes.append((cx, cy, cx + (c.get("w") or 0), cy + (c.get("h") or 0)))
                continue
            go(c, ox, oy) if c.get("type") == "GROUP" else go(c, cx, cy)
    go(frame, 0, 0)
    return boxes


QUESTIONS = questions()
OCC = {"A": ["3A1", "3A2", "5A1", "5A2"], "B": ["3B1", "3B2", "5B1", "5B2"]}

def main():
    salt_file = ROOT / "results/blind-salt.txt"
    salt = salt_file.read_text().strip() if salt_file.exists() else secrets.token_hex(16)
    salt_file.parent.mkdir(parents=True, exist_ok=True)
    salt_file.write_text(salt)
    if OUT.exists():
        shutil.rmtree(OUT)
    OUT.mkdir(parents=True)
    mapping, rows, blanked = {}, [], []
    for d in sorted(RUNS.iterdir()) if RUNS.exists() else []:
        if not (d / "meta.json").exists():
            continue
        meta = json.loads((d / "meta.json").read_text())
        if meta.get("kind") != "main" or meta.get("status") == "failed-retried":
            continue
        h = hashlib.sha256((salt + d.name).encode()).hexdigest()[:12]
        (OUT / h).mkdir()
        page = json.loads((d / "page.json").read_text()) if (d / "page.json").exists() else {"screens": []}
        frames = score.screen_frames(page)
        for png in sorted(d.glob("screen-*.png")):
            k = int(re.search(r"screen-(\d+)", png.name).group(1)) - 1  # screen-NN.png is the NN-th screen
            boxes = note_boxes(frames[k]) if k < len(frames) else []
            src = d / ("rater-" + png.name)  # the same screen with its "Unresolved" overlays taken out (Amendment 7)
            src = src if src.exists() else png
            if boxes:
                im = Image.open(src).convert("RGB")
                dr = ImageDraw.Draw(im)
                for b in boxes:
                    dr.rectangle([b[0] - 2, b[1] - 2, b[2] + 2, b[3] + 2], fill=(160, 160, 160))
                im.save(OUT / h / png.name)
            else:
                shutil.copy(src, OUT / h / png.name)
            blanked.append({"run": d.name, "version": meta["version"], "screen": png.name, "notes_covered": len(boxes),
                            "overlays_taken_out": src != png})
        mapping[h] = d.name
        for o in OCC[meta["brief"]]:
            rows.append({"item": h, "occurrence": o, "question": QUESTIONS[o], "answer": ""})
    rows.sort(key=lambda r: (r["item"], r["occurrence"]))
    for rater in ("rater1", "rater2"):
        with (OUT / f"sheet-{rater}.csv").open("w", newline="") as f:
            w = csv.DictWriter(f, ["item", "occurrence", "question", "answer"]); w.writeheader(); w.writerows(rows)
    with (OUT / "items.csv").open("w", newline="") as f:
        w = csv.DictWriter(f, ["item", "occurrence", "question"]); w.writeheader()
        w.writerows({k: r[k] for k in ("item", "occurrence", "question")} for r in rows)
    shutil.copy(RUBRIC, OUT / "RATER-RUBRIC.md")  # the raters' instructions and definitions
    # kept out of the packs: how many notes were covered, per version (reported, to check the boxes carry no version)
    with (ROOT / "results/blind-notes-covered.csv").open("w", newline="") as f:
        w = csv.DictWriter(f, ["run", "version", "screen", "notes_covered", "overlays_taken_out"]); w.writeheader(); w.writerows(blanked)
    (ROOT / "results/blind-map.sealed.json").write_text(json.dumps(mapping, indent=2, sort_keys=True))
    print(f"{len(mapping)} runs, {len(rows)} items per rater -> {OUT}")


if __name__ == "__main__":
    main()
