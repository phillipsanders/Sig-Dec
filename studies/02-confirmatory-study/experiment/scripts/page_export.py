"""Export a Figma page as JSON for scoring (R2.6). The plugin code runs through FigmaBridge.execute.

Node schema (every node):
  id, type, name, visible, x, y, w, h
  text        TEXT only: the characters
  styled      TEXT only: true when a text style is applied
  comp        INSTANCE only: {set, variant, props: {name: value}}
  modes       explicit variable modes on this node: {collection name: mode name}
  raw         non-instance nodes only: counts of values not bound to a variable or style
              {fills, strokes, radius, spacing}
  pink        true when the node's own fill is a see-through pink (an "Unresolved" overlay, Amendment 7)
  children    child nodes (instances included, so overridden text inside them is readable)
"""
import json

EXPORT_JS = r"""
const page = __FIND__;
if (!page) return { missing: true, pages: figma.root.children.map(p => p.name) };
await page.loadAsync();
const cols = await figma.variables.getLocalVariableCollectionsAsync();
const colName = Object.fromEntries(cols.map(c => [c.id, c]));
const str = x => typeof x === 'string' && x !== '';
const nz = x => typeof x === 'number' && Math.abs(x) > 0.001;
__PINK__
async function ser(n) {
  const o = { id: n.id, type: n.type, name: n.name, visible: n.visible !== false,
              x: Math.round(n.x || 0), y: Math.round(n.y || 0), w: Math.round(n.width || 0), h: Math.round(n.height || 0) };
  if (n.explicitVariableModes) {
    const m = {};
    for (const [cid, mid] of Object.entries(n.explicitVariableModes)) {
      const c = colName[cid]; if (c) { const md = c.modes.find(x => x.modeId === mid); m[c.name] = md ? md.name : mid; }
    }
    if (Object.keys(m).length) o.modes = m;
  }
  if (n.type === 'TEXT') { o.text = n.characters; o.styled = str(n.textStyleId); }
  if (n.type === 'INSTANCE') {
    const mc = await n.getMainComponentAsync();
    const set = mc && mc.parent && mc.parent.type === 'COMPONENT_SET' ? mc.parent.name : (mc ? mc.name : null);
    const props = {};
    for (const [k, v] of Object.entries(n.componentProperties || {})) props[k.split('#')[0]] = v.value;
    o.comp = { set, variant: mc ? mc.name : null, props };
  } else if (n.type !== 'PAGE') {
    const bv = n.boundVariables || {}; const raw = { fills: 0, strokes: 0, radius: 0, spacing: 0 };
    for (const key of ['fills', 'strokes']) {
      const ps = n[key]; if (!Array.isArray(ps)) continue;
      if (key === 'fills' && str(n.fillStyleId)) continue;
      for (const p of ps) if (p.visible !== false && p.type === 'SOLID' && !(p.boundVariables && p.boundVariables.color)) raw[key]++;
    }
    for (const k of ['topLeftRadius', 'topRightRadius', 'bottomLeftRadius', 'bottomRightRadius']) if (k in n && nz(n[k]) && !bv[k]) raw.radius++;
    if (n.layoutMode && n.layoutMode !== 'NONE')
      for (const k of ['paddingLeft', 'paddingRight', 'paddingTop', 'paddingBottom', 'itemSpacing']) if (nz(n[k]) && !bv[k]) raw.spacing++;
    if (raw.fills || raw.strokes || raw.radius || raw.spacing) o.raw = raw;
  }
  if (n.type !== 'TEXT' && isPink(n)) o.pink = true;
  if ('children' in n && n.children.length) { o.children = []; for (const c of n.children) o.children.push(await ser(c)); }
  return o;
}
const screens = []; for (const c of page.children) screens.push(await ser(c));
return { page: { id: page.id, name: page.name }, screens };
"""

# A see-through pink fill (Amendment 7): a visible solid paint, clearly pink, with paint or layer opacity below 95%.
PINK_JS = r"""
const isPink = n => {
  const ps = Array.isArray(n.fills) ? n.fills : [];
  return ps.some(p => p.visible !== false && p.type === 'SOLID' && p.color.r >= 0.85 && p.color.b >= 0.5 &&
                      p.color.r - p.color.g >= 0.2 && ((p.opacity ?? 1) < 0.95 || (n.opacity ?? 1) < 0.95));
};
"""
EXPORT_JS = EXPORT_JS.replace("__PINK__", PINK_JS)

# The raters' image of a screen (Amendment 7): "Unresolved" overlays are taken out for the export and put back at
# once, in the same call, so the raters judge what was built underneath. An overlay with no children is hidden; one
# that holds layers keeps them and loses only its own paints.
RATER_PNG_JS = r"""
const n = await figma.getNodeByIdAsync(__ID__); if (!n) throw new Error('no node');
__PINK__
const marks = n.findAll(x => x.type !== 'TEXT' && (/^\s*unresolved\b/i.test(x.name) || isPink(x)));
const saved = [];
try {
  for (const m of marks) {
    if ('children' in m && m.children.length) { saved.push([m, 'paints', m.fills, m.strokes]); m.fills = []; m.strokes = []; }
    else { saved.push([m, 'visible', m.visible]); m.visible = false; }
  }
  const b = await n.exportAsync({format: 'PNG', constraint: {type: 'SCALE', value: 1}});
  return {png: figma.base64Encode(b), marks: marks.length};
} finally {
  for (const [m, kind, a, b] of saved.reverse()) { if (kind === 'visible') m.visible = a; else { m.fills = a; m.strokes = b; } }
}
""".replace("__PINK__", PINK_JS)

DELETE_JS = r"""
const page = figma.root.children.find(p => p.name === __PAGE__);
if (!page) return 'absent';
if (figma.currentPage === page) {
  const home = figma.root.children.find(p => p.name === 'components');
  await figma.setCurrentPageAsync(home);
}
page.remove(); return 'deleted';
"""

DELETE_BY_ID_JS = r"""
const page = await figma.getNodeByIdAsync(__ID__);
if (!page || page.type !== 'PAGE') return 'absent';
if (figma.currentPage === page) await figma.setCurrentPageAsync(await figma.getNodeByIdAsync(__HOME__));
page.remove(); return 'deleted';
"""

LIST_JS = "return figma.root.children.map(p => ({id: p.id, name: p.name}));"

# After every run (Amendment 6): no selection left on any page, and the components page shown, so nothing an
# agent selected or where it looked carries over to the next run.
RESET_VIEW_JS = r"""
for (const p of figma.root.children) { await p.loadAsync(); p.selection = []; }
await figma.setCurrentPageAsync(await figma.getNodeByIdAsync(__HOME__));
return figma.root.children.map(p => p.selection.length);
"""


def export_page(fb, page_name=None, page_id=None):
    """Export the page with this name, or (page_id) this exact page: a page an agent named like a library page is
    exported by its id, never confused with the library."""
    find = (f"figma.root.children.find(p => p.id === {json.dumps(page_id)})" if page_id
            else f"figma.root.children.find(p => p.name === {json.dumps(page_name)})")
    return fb.execute(EXPORT_JS.replace("__FIND__", find), timeout_ms=240000)


def export_rater_png(fb, node_id, out_path):
    """Write the raters' image of a screen (overlays out) and return how many overlays were taken out."""
    import base64
    from pathlib import Path
    r = fb.execute(RATER_PNG_JS.replace("__ID__", json.dumps(node_id)), timeout_ms=120000)
    Path(out_path).write_bytes(base64.b64decode(r["png"]))
    return r["marks"]


def delete_page(fb, page_name):
    return fb.execute(DELETE_JS.replace("__PAGE__", json.dumps(page_name)))


def delete_page_id(fb, page_id, home_id):
    return fb.execute(DELETE_BY_ID_JS.replace("__ID__", json.dumps(page_id)).replace("__HOME__", json.dumps(home_id)))


def reset_view(fb, home_id):
    return fb.execute(RESET_VIEW_JS.replace("__HOME__", json.dumps(home_id)), timeout_ms=120000)


FINGERPRINT_JS = r"""
// A digest of everything the runs must never change (Amendment 6, widened): the file's pages (ids and names),
// every node of the two library pages with its geometry, paints, visibility, bindings, explicit modes, component
// documentation and properties, and every variable (values, scopes, code syntax), collection and style.
function fnv(h, s) { for (let i = 0; i < s.length; i++) { h ^= s.charCodeAt(i); h = Math.imul(h, 16777619) >>> 0; } return h; }
const J = x => { try { return JSON.stringify(x === figma.mixed ? 'mixed' : x); } catch (e) { return 'x'; } };
let h = 2166136261, n = 0;
h = fnv(h, J(figma.root.children.map(p => [p.id, p.name])));
const ids = {};
for (const name of ['components', 'reference screens']) {
  const pages = figma.root.children.filter(p => p.name === name);
  if (pages.length !== 1) return { error: pages.length + ' pages named ' + name };
  const page = pages[0]; ids[name] = page.id;
  await page.loadAsync();
  h = fnv(h, J(page.explicitVariableModes || {}));
  for (const x of page.findAll(() => true)) {
    n++;
    let s = [x.id, x.name, x.type, Math.round(x.x || 0), Math.round(x.y || 0), Math.round(x.width || 0), Math.round(x.height || 0),
             x.visible, x.opacity, x.locked, J(x.fills), J(x.strokes), J(x.effects), J(x.boundVariables || {}),
             J(x.explicitVariableModes || {}), x.layoutMode, x.paddingLeft, x.paddingRight, x.paddingTop, x.paddingBottom,
             x.itemSpacing, J(x.cornerRadius), x.fillStyleId, x.strokeStyleId, x.effectStyleId].join('|');
    if (x.type === 'TEXT') s += '|' + x.characters + '|' + J(x.textStyleId) + '|' + J(x.fontName) + '|' + J(x.fontSize);
    if (x.type === 'COMPONENT' || x.type === 'COMPONENT_SET') {
      s += '|' + x.description + '|' + J(x.documentationLinks || []);
      if (x.type === 'COMPONENT_SET' || !(x.parent && x.parent.type === 'COMPONENT_SET')) s += '|' + J(x.componentPropertyDefinitions);
    }
    if (x.type === 'INSTANCE') s += '|' + J(x.componentProperties);
    h = fnv(h, s);
  }
}
const vars = await figma.variables.getLocalVariablesAsync();
for (const v of vars) h = fnv(h, [v.id, v.name, J(v.valuesByMode), v.description, J(v.scopes), J(v.codeSyntax), v.hiddenFromPublishing].join('|'));
const cols = await figma.variables.getLocalVariableCollectionsAsync();
for (const c of cols) h = fnv(h, [c.id, c.name, J(c.modes), c.defaultModeId, J(c.variableIds)].join('|'));
const ts = await figma.getLocalTextStylesAsync();
for (const s of ts) h = fnv(h, [s.id, s.name, s.description, s.fontSize, J(s.fontName), J(s.lineHeight), J(s.letterSpacing), J(s.boundVariables || {})].join('|'));
const es = await figma.getLocalEffectStylesAsync(); for (const s of es) h = fnv(h, [s.id, s.name, s.description, J(s.effects)].join('|'));
const ps = await figma.getLocalPaintStylesAsync(); for (const s of ps) h = fnv(h, [s.id, s.name, s.description, J(s.paints)].join('|'));
const gs = await figma.getLocalGridStylesAsync(); for (const s of gs) h = fnv(h, [s.id, s.name, s.description, J(s.layoutGrids)].join('|'));
return { digest: h.toString(16), nodes: n, pages: figma.root.children.length, library_page_ids: ids, variables: vars.length,
         collections: cols.length, text_styles: ts.length, effect_styles: es.length, paint_styles: ps.length, grid_styles: gs.length };
"""


def fingerprint(fb):
    return fb.execute(FINGERPRINT_JS, timeout_ms=240000)
