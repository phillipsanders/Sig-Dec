#!/usr/bin/env python3
"""Emit compact per-collection payloads for pushing harbor.tokens.json into Figma.
Row: [name, type, scopes, description, [value per mode], webSyntax]
Value: number | string | "#RRGGBBAA" | "@collection::name" (alias)
Run: python3 -I scripts/emit_figma_payloads.py <outdir>
"""
import json, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
doc = json.loads((ROOT / "tokens/harbor.tokens.json").read_text())
out = Path(sys.argv[1]); out.mkdir(parents=True, exist_ok=True)
seen = {}
def web(coll, name):
    path = name.replace("/", "-")
    if coll.startswith("semantic/"):
        return f"var(--{path})"
    return f"var(--{coll.replace('/', '-')}-{path})"
def enc(v):
    if isinstance(v, dict) and "alias" in v: return "@" + v["alias"]
    if isinstance(v, dict) and "hex" in v: return v["hex"] + f"{round(v['alpha']*255):02X}"
    return v
for i, c in enumerate(doc["collections"]):
    rows = []
    for v in c["variables"]:
        w = web(c["name"], v["name"])
        assert w not in seen, (w, seen.get(w)); seen[w] = c["name"]
        rows.append([v["name"], v["type"], v["scopes"], v["description"], [enc(v["values"][m]) for m in c["modes"]], w])
    p = {"collection": c["name"], "modes": c["modes"], "rows": rows}
    f = out / f"{i:02d}-{c['name'].replace('/', '-')}.json"
    f.write_text(json.dumps(p, separators=(",", ":")))
    print(f.name, len(f.read_text()))
meta = [{"name": c["name"], "modes": c["modes"], "description": c["description"]} for c in doc["collections"]]
(out / "collections.json").write_text(json.dumps(meta, separators=(",", ":")))

# Shorthand payloads for semantic collections:
# row = [name, type, scopeCode, description, [values]]; aliases use prefixes, web syntax derived from name.
PFX = [("primitive/theme::color/", "T:"), ("primitive/expression::", "E:"), ("core/dimension::dimension/", "D:"),
       ("core/dimension::border-width/", "B:"), ("core/dimension::radius/", "R:"), ("primitive/os::", "O:")]
SC = {"FRAME_FILL,SHAPE_FILL": "fill", "TEXT_FILL,SHAPE_FILL,STROKE_COLOR": "content", "STROKE_COLOR": "stroke",
      "EFFECT_COLOR": "ec", "EFFECT_FLOAT": "ef", "GAP": "gap", "WIDTH_HEIGHT": "wh", "CORNER_RADIUS": "radius", "STROKE_FLOAT": "sw"}
def short(v):
    if isinstance(v, dict) and "alias" in v:
        a = v["alias"]
        for full, p in PFX:
            if a.startswith(full):
                return p + a[len(full):]
        raise ValueError(a)
    raise ValueError(v)
for c in doc["collections"]:
    if not c["name"].startswith("semantic/"):
        continue
    rows = [[v["name"], v["type"][0], SC[",".join(v["scopes"])], v["description"], [short(v["values"][m]) for m in c["modes"]]] for v in c["variables"]]
    (out / f"short-{c['name'].replace('/', '-')}.json").write_text(json.dumps([c["name"], rows], separators=(",", ":")))
