#!/usr/bin/env python3
"""Per-collection FNV-1a digests of harbor.tokens.json, matching the JS digest run in Figma.
Canonical row: name|type|scopes(sorted,comma)|description|web|v1;v2;...  rows sorted by name, joined by newline.
"""
import json
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
doc = json.loads((ROOT / "tokens/harbor.tokens.json").read_text())
def num(x): return ("%.3f" % x).rstrip("0").rstrip(".")
def web(coll, name):
    p = name.replace("/", "-")
    return f"var(--{p})" if coll.startswith("semantic/") else f"var(--{coll.replace('/', '-')}-{p})"
def val(v, t):
    if isinstance(v, dict) and "alias" in v: return "@" + v["alias"]
    if t == "COLOR":
        return v["hex"].upper() + f"{round(v['alpha'] * 255):02X}"
    if t == "FLOAT": return num(v)
    return str(v)
def fnv(s):
    h = 0x811c9dc5
    for ch in s:
        h ^= ord(ch); h = (h * 0x01000193) & 0xffffffff
    return f"{h:08x}"
for c in doc["collections"]:
    rows = sorted(f"{v['name']}|{v['type']}|{','.join(sorted(v['scopes']))}|{v['description']}|{web(c['name'], v['name'])}|" +
                  ";".join(val(v["values"][m], v["type"]) for m in c["modes"]) for v in c["variables"])
    print(c["name"], len(rows), fnv("\n".join(rows)))
