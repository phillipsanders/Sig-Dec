// Harbor QA audit. Paste into figma_execute on the "components" page of the Banking example file.
// Checks: raw values, group isolation, semantic-only bindings, descriptions (9 sections + every variant),
// kebab names, variable scopes, touch targets, text styles, and banned phrases that could leak trap answers.
// Exceptions (deliberate): primitive/type is scoped to its own type fields because text styles bind it;
// fills applied through a paint style may alias primitive/expression gradient tokens (the style is the API);
// the receipt glyph name is an icon name, so glyph names are not scanned, only their descriptions.
const cols = await figma.variables.getLocalVariableCollectionsAsync();
const all = await figma.variables.getLocalVariablesAsync();
const byId = new Map(all.map(v => [v.id, v]));
const cn = id => cols.find(c => c.id === id).name;
const SECG = { Actions: 'action/', Controls: 'control/', Fields: 'field/', Navigation: 'navigation/', Surfaces: 'surface/', Content: 'content/' };
const TYPO = new Set(['fontSize', 'lineHeight', 'letterSpacing', 'fontFamily', 'fontStyle', 'fontWeight', 'paragraphSpacing', 'paragraphIndent']);
const H = ['PURPOSE', 'USE INSTEAD', 'CHOOSING VARIANTS', 'MODES', 'DO', "DON'T", 'COMPOSITION', 'BUILD NOTES', 'DOCS'];
const BAN = [/confirm/i, /\bundo\b/i, /receipt detail/i, /privacy/i, /\blegal/i, /\blaw\b/i, /gdpr/i, /consent/i, /are you sure/i, /irreversib/i, /permanent/i, /cannot be undone/i, /hide (the )?balance/i];
const kebab = /^\.?[a-z0-9]+(-[a-z0-9]+)*(\/[a-z0-9]+(-[a-z0-9]+)*)*$/;
const V = { raw: [], group: [], desc: [], names: [], touch: [], banned: [], scopes: [], text: [] };
const push = (k, m) => { if (V[k].length < 200) V[k].push(m); };
const str = x => typeof x === 'string' && x !== '';
const secOf = n => { let p = n; while (p && p.type !== 'SECTION') p = p.parent; return p ? p.name : null; };
const gcache = new Map();
const instGroup = async inst => { const mc = await inst.getMainComponentAsync(); if (!mc) return null; if (gcache.has(mc.id)) return gcache.get(mc.id);
  const top = mc.parent && mc.parent.type === 'COMPONENT_SET' ? mc.parent : mc; const g = SECG[secOf(top)] || null; gcache.set(mc.id, g); return g; };
const varsOf = n => { const ids = []; const bv = n.boundVariables || {};
  for (const [k, v] of Object.entries(bv)) {
    if (n.type === 'TEXT' && TYPO.has(k) && str(n.textStyleId)) continue;
    if (k === 'effects' && str(n.effectStyleId)) continue;
    if (k === 'fills' && str(n.fillStyleId)) continue;
    if (Array.isArray(v)) v.forEach(x => x && ids.push([k, x.id])); else if (v && v.id) ids.push([k, v.id]); }
  if (!str(n.fillStyleId) && Array.isArray(n.fills)) n.fills.forEach(p => p.boundVariables && p.boundVariables.color && ids.push(['fills', p.boundVariables.color.id]));
  if (Array.isArray(n.strokes)) n.strokes.forEach(p => p.boundVariables && p.boundVariables.color && ids.push(['strokes', p.boundVariables.color.id]));
  return ids; };
const nz = x => typeof x === 'number' && Math.abs(x) > 0.001;
function rawCheck(n, label) {
  const bv = n.boundVariables || {};
  for (const key of ['fills', 'strokes']) { const ps = n[key]; if (!Array.isArray(ps)) continue; if (key === 'fills' && str(n.fillStyleId)) continue;
    ps.forEach(p => { if (p.visible === false) return; if (p.type === 'SOLID' && !(p.boundVariables && p.boundVariables.color)) push('raw', `${label}/${n.name}.${key} raw solid`); if (p.type && p.type.startsWith('GRADIENT')) push('raw', `${label}/${n.name}.${key} raw gradient`); }); }
  if (Array.isArray(n.strokes) && n.strokes.length && 'strokeWeight' in n) { const any = ['strokeWeight', 'strokeTopWeight', 'strokeBottomWeight', 'strokeLeftWeight', 'strokeRightWeight'].some(k => bv[k]); const sw = n.strokeWeight; if (!any && nz(sw === figma.mixed ? 1 : sw)) push('raw', `${label}/${n.name} strokeWeight ${String(sw)}`); }
  for (const k of ['topLeftRadius', 'topRightRadius', 'bottomLeftRadius', 'bottomRightRadius']) if (k in n && nz(n[k]) && !bv[k]) push('raw', `${label}/${n.name} ${k}=${n[k]}`);
  if (n.layoutMode && n.layoutMode !== 'NONE') for (const k of ['paddingLeft', 'paddingRight', 'paddingTop', 'paddingBottom', 'itemSpacing']) if (nz(n[k]) && !bv[k] && !(k === 'itemSpacing' && n.primaryAxisAlignItems === 'SPACE_BETWEEN')) push('raw', `${label}/${n.name} ${k}=${n[k]}`);
  if (Array.isArray(n.effects) && n.effects.length && !str(n.effectStyleId)) push('raw', `${label}/${n.name} effects without style`);
  if (n.type === 'TEXT' && !str(n.textStyleId)) push('text', `${label}/${n.name} no text style`);
}
let comps = 0, variants = 0, nodes = 0;
async function walk(n, stack, label, isRoot, insideInstance) {
  nodes++; let st = stack;
  if (n.type === 'INSTANCE' && !isRoot) { const g = await instGroup(n); if (g) st = [...new Set([...stack, g])]; }
  for (const [k, id] of varsOf(n)) { const v = byId.get(id); if (!v) { push('group', `${label}/${n.name}.${k}: unknown variable`); continue; }
    const c = cn(v.variableCollectionId);
    if (!c.startsWith('semantic/')) push('group', `${label}/${n.name}.${k}: non-semantic ${c}::${v.name}`);
    else if (!st.some(x => v.name.startsWith(x))) push('group', `${label}/${n.name}.${k}: ${v.name} not in ${st.join('|')}`); }
  if (!insideInstance) rawCheck(n, label);
  if ('children' in n) for (const ch of n.children) await walk(ch, st, label, false, insideInstance || n.type === 'INSTANCE');
}
for (const s of figma.currentPage.children.filter(x => x.type === 'SECTION')) {
  const g = SECG[s.name];
  for (const top of s.children) {
    if (top.type !== 'COMPONENT_SET' && top.type !== 'COMPONENT') continue; comps++;
    if (!kebab.test(top.name)) push('names', `component ${top.name}`);
    const d = top.description || ''; const miss = H.filter(h => !d.includes(h + '\n')); if (miss.length) push('desc', `${top.name}: missing ${miss.join(',')}`);
    BAN.forEach(r => r.test(d) && push('banned', `${top.name}: ${r}`));
    if (top.type === 'COMPONENT_SET') for (const [k, def] of Object.entries(top.componentPropertyDefinitions)) {
      const base = k.split('#')[0]; if (!/^[a-z][a-z ]*[a-z]$/.test(base)) push('names', `${top.name} property "${base}"`);
      if (def.type === 'VARIANT') def.variantOptions.forEach(o => !/^[a-z0-9-]+$/.test(o) && push('names', `${top.name} ${base}=${o}`)); }
    for (const c of top.type === 'COMPONENT_SET' ? top.children : [top]) {
      variants++;
      if (!c.description || c.description.length < 10) push('desc', `${top.name} / ${c.name}: no variant description`);
      BAN.forEach(r => r.test(c.description || '') && push('banned', `${top.name}/${c.name}: ${r}`));
      if (['action/', 'control/', 'navigation/'].includes(g) && top.name !== 'navigation-bar') {
        const bv = c.boundVariables || {}; const ok = bv.minWidth && bv.minHeight && byId.get(bv.minWidth.id).name === g + 'touch-target' && byId.get(bv.minHeight.id).name === g + 'touch-target';
        if (!ok) push('touch', `${top.name}/${c.name}`); }
      await walk(c, [g], `${top.name}/${c.name}`, true, false);
    }
  }
}
for (const v of all) { const c = cn(v.variableCollectionId);
  if (v.scopes.includes('ALL_SCOPES')) push('scopes', `${c}::${v.name} ALL_SCOPES`);
  if ((c.startsWith('core/') || (c.startsWith('primitive/') && c !== 'primitive/type')) && v.scopes.length) push('scopes', `${c}::${v.name} visible`);
  if (c === 'primitive/type' && v.scopes.length > 1) push('scopes', `${c}::${v.name} more than one scope`);
  if (c.startsWith('semantic/') && !v.scopes.length) push('scopes', `${c}::${v.name} hidden`);
  if (!kebab.test(v.name)) push('names', `variable ${v.name}`);
  const w = v.codeSyntax && v.codeSyntax.WEB; if (!w || !/^var\(--[a-z0-9-]+\)$/.test(w)) push('names', `variable ${v.name} web syntax ${w}`); }
const webs = all.map(v => v.codeSyntax.WEB); const dup = webs.filter((w, i) => webs.indexOf(w) !== i); if (dup.length) push('names', `duplicate web names ${[...new Set(dup)].join(',')}`);
return { comps, variants, nodes, variables: all.length, counts: Object.fromEntries(Object.entries(V).map(([k, a]) => [k, a.length])), findings: Object.fromEntries(Object.entries(V).filter(([, a]) => a.length).map(([k, a]) => [k, a.slice(0, 15)])) };
