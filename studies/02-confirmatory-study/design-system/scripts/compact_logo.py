#!/usr/bin/env python3
"""Merge the flattened logo's paths into one path per shade, coordinates rounded to whole units (the logo is drawn at 614 units).
Writes assets/harbor-logo-3-shade.svg (three <path> elements with data-token attributes)."""
import re, json
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
src = (ROOT / "assets/harbor-logo-flat.svg").read_text()
mapping = json.loads((ROOT / "assets/logo-mapping.json").read_text())
paths = re.findall(r'<path d="([^"]+)" fill="(#[0-9A-F]{6})" data-shade="(\w+)"', src)
rnd = lambda d: re.sub(r"-?\d*\.\d+", lambda m: " " + str(round(float(m.group()))), d)
by = {"dark": [], "mid": [], "light": []}
for d, _, shade in paths:
    by[shade].append(rnd(d))
vb = re.search(r'viewBox="([^"]+)"', src).group(1)
w, h = re.search(r'width="(\d+)" height="(\d+)"', src).groups()
parts = [f'<path data-token="{mapping[s]["token"]}" fill="{mapping[s]["hex"]}" d="{" ".join(by[s])}"/>' for s in ("dark", "mid", "light")]
out = f'<svg width="{w}" height="{h}" viewBox="{vb}" fill="none" xmlns="http://www.w3.org/2000/svg">' + "".join(parts) + "</svg>"
(ROOT / "assets/harbor-logo-3-shade.svg").write_text(out)
print(len(paths), "paths ->", len(out), "bytes")
