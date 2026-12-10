// Harbor design system: helper kit pasted at the top of every component build script
// (figma_execute through the Figma Console MCP). Exposes K.
// Every visual value is bound to a semantic token by name; nothing raw.
const K = await (async () => {
  const cols = await figma.variables.getLocalVariableCollectionsAsync();
  const all = await figma.variables.getLocalVariablesAsync();
  const cn = id => cols.find(c => c.id === id).name;
  const S = new Map();
  all.forEach(v => { if (cn(v.variableCollectionId).startsWith('semantic/')) S.set(v.name, v); });
  const t = n => { const v = S.get(n); if (!v) throw new Error('token? ' + n); return v; };
  const C = n => cols.find(c => c.name === n);
  const mode = (node, coll, m) => { const c = C(coll); node.setExplicitVariableModeForCollection(c, c.modes.find(x => x.name === m).modeId); };
  const P = n => figma.variables.setBoundVariableForPaint({ type: 'SOLID', color: { r: 0, g: 0, b: 0 } }, 'color', t(n));
  const fill = (n, tok) => { n.fills = tok ? [P(tok)] : []; };
  const stroke = (n, tok, w, align) => { n.strokes = [P(tok)]; n.strokeAlign = align || 'INSIDE'; if (w) n.setBoundVariable('strokeWeight', t(w)); };
  const b = (n, f, tok) => n.setBoundVariable(f, t(tok));
  const rad = (n, tok) => ['topLeftRadius', 'topRightRadius', 'bottomLeftRadius', 'bottomRightRadius'].forEach(f => n.setBoundVariable(f, t(tok)));
  const padX = (n, tok) => { b(n, 'paddingLeft', tok); b(n, 'paddingRight', tok); };
  const padY = (n, tok) => { b(n, 'paddingTop', tok); b(n, 'paddingBottom', tok); };
  const pad = (n, tok) => { padX(n, tok); padY(n, tok); };
  const frame = (name, dir) => {
    const f = figma.createFrame(); f.name = name; f.fills = []; f.clipsContent = false;
    if (dir) { f.layoutMode = dir; f.primaryAxisSizingMode = 'AUTO'; f.counterAxisSizingMode = 'AUTO'; f.primaryAxisAlignItems = 'CENTER'; f.counterAxisAlignItems = 'CENTER'; f.itemSpacing = 0; }
    return f;
  };
  const ts = await figma.getLocalTextStylesAsync();
  for (const s of ['Regular', 'Italic', 'SemiBold', 'SemiBold Italic', 'Bold', 'Bold Italic']) await figma.loadFontAsync({ family: 'Source Sans 3', style: s });
  const text = async (chars, style, tok, name) => {
    const x = figma.createText(); const st = ts.find(s => s.name === style); if (!st) throw new Error('style? ' + style);
    await x.setTextStyleIdAsync(st.id); x.characters = chars; fill(x, tok); x.name = name || 'label'; return x;
  };
  const glyphs = new Map(figma.currentPage.findAll(x => x.type === 'COMPONENT' && x.name.startsWith('icon/glyph/')).map(c => [c.name.slice(11), c]));
  const glyph = n => { const c = glyphs.get(n); if (!c) throw new Error('glyph? ' + n); return c; };
  // A glyph instance sized by a token and recoloured with the host group's token.
  const icon = (name, sizeTok, colorTok, layerName) => {
    const i = glyph(name).createInstance(); i.name = layerName || 'icon';
    b(i, 'width', sizeTok); b(i, 'height', sizeTok);
    if (colorTok) { const v = i.findOne(n => n.name === 'glyph'); v.strokes = [P(colorTok)]; }
    return i;
  };
  const comp = async name => { const c = figma.currentPage.findOne(x => (x.type === 'COMPONENT' || x.type === 'COMPONENT_SET') && x.name === name); if (!c) throw new Error('component? ' + name); return c; };
  const variant = async (set, props) => {
    const key = Object.entries(props).map(([k, v]) => k + '=' + v).join(', ');
    const c = set.children.find(x => x.name === key); if (!c) throw new Error('variant? ' + key); return c;
  };
  const H = ['PURPOSE', 'USE INSTEAD', 'CHOOSING VARIANTS', 'MODES', 'DO', "DON'T", 'COMPOSITION', 'BUILD NOTES', 'DOCS'];
  const desc = o => H.map(h => h + '\n' + ((o[h] && o[h].length) ? (Array.isArray(o[h]) ? o[h].join('\n') : o[h]) : 'No information')).join('\n\n');
  const grid = (set, perRow, gap) => {
    gap = gap || 24; let x = gap, y = gap, rowH = 0, maxW = 0;
    set.children.forEach((c, i) => {
      if (i > 0 && i % perRow === 0) { x = gap; y += rowH + gap; rowH = 0; }
      c.x = x; c.y = y; x += c.width + gap; rowH = Math.max(rowH, c.height); maxW = Math.max(maxW, x);
    });
    set.resizeWithoutConstraints(maxW, y + rowH + gap);
  };
  const section = async name => figma.currentPage.findOne(n => n.type === 'SECTION' && n.name === name);
  // Build one component per combination of axes, combine into a set, grid it.
  const matrix = (axes) => axes.reduce((acc, [k, vals]) => acc.flatMap(a => vals.map(v => ({ ...a, [k]: v }))), [{}]);
  const removeExisting = async (sec, name) => { sec.children.filter(n => (n.type === 'COMPONENT_SET' || n.type === 'COMPONENT') && n.name === name).forEach(n => n.remove()); };
  return { S, t, C, mode, P, fill, stroke, b, rad, pad, padX, padY, frame, text, glyph, icon, comp, variant, desc, grid, section, matrix, removeExisting, ts };
})();
