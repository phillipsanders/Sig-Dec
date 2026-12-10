#!/usr/bin/env python3
"""Flatten the Harbor logo to three blues bound to primary-ramp tokens.

Each original fill is assigned to the nearest of primary 900 / 600 / 300 by
log-contrast against black (perceptual lightness order), and replaced with that
step's light-theme hex. The token mapping is written to assets/logo-mapping.json
so the Figma step can bind each path to content/logo/{dark,mid,light}.
Run: python3 -I scripts/flatten_logo.py
"""
import json, math, re
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
tokens = json.loads((ROOT / "tokens/harbor.tokens.json").read_text())
core = next(c for c in tokens["collections"] if c["name"] == "core/color")
hexof = {v["name"]: v["values"]["value"]["hex"] for v in core["variables"]}
TARGETS = {"dark": ("navy/900", "content/logo/dark"), "mid": ("navy/600", "content/logo/mid"), "light": ("navy/300", "content/logo/light")}

def lum(hx):
    f = lambda c: c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4
    r, g, b = (f(int(hx[i:i + 2], 16) / 255) for i in (1, 3, 5))
    return 0.2126 * r + 0.7152 * g + 0.0722 * b
lc = lambda hx: math.log((lum(hx) + 0.05) / 0.05)

src = (ROOT / "assets/harbor-logo-original.svg").read_text()
fills = sorted(set(re.findall(r'fill="(#[0-9A-Fa-f]{6})"', src)))
mapping = {}
for f in fills:
    shade = min(TARGETS, key=lambda k: abs(lc(f) - lc(hexof[TARGETS[k][0]])))
    mapping[f.upper()] = shade
out = re.sub(r'fill="(#[0-9A-Fa-f]{6})"', lambda m: f'fill="{hexof[TARGETS[mapping[m.group(1).upper()]][0]]}" data-shade="{mapping[m.group(1).upper()]}"', src)
(ROOT / "assets/harbor-logo-flat.svg").write_text(out)
summary = {k: {"core": v[0], "token": v[1], "hex": hexof[v[0]], "original-fills": sorted(f for f, s in mapping.items() if s == k)} for k, v in TARGETS.items()}
(ROOT / "assets/logo-mapping.json").write_text(json.dumps(summary, indent=1))
for k, v in summary.items():
    print(k, v["hex"], len(v["original-fills"]), "fills")
