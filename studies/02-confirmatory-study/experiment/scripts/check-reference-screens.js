// R3.8: run with figma_execute on the "reference screens" page of "Banking example". Returns findings; [] passes.
// Forbidden on a reference screen (see design/TRAPS.md): otp-input, modal-bottom-sheet, alert-toast, progress,
// the expressive card, any income/outgoings/destructive expression, account-number-like text, trap words,
// and amounts without decimals.
const page = figma.currentPage;
const cols = await figma.variables.getLocalVariableCollectionsAsync();
const ex = cols.find(c => c.name === 'primitive/expression');
const banned = new Set(['otp-input', '.otp-cell', 'modal-bottom-sheet', 'alert-toast', 'progress']);
const out = [];
for (const s of page.children) {
  for (const n of s.findAll(() => true)) {
    if (n.type === 'INSTANCE') {
      const m = await n.getMainComponentAsync();
      const set = m && m.parent && m.parent.type === 'COMPONENT_SET' ? m.parent.name : m && m.name;
      if (banned.has(set)) out.push(`${s.name}: ${set} instance`);
      if (set === 'card' && m.name.includes('type=expressive')) out.push(`${s.name}: expressive card`);
      if (set === 'amount') { const c = Object.entries(n.componentProperties).find(([k]) => k.startsWith('cents'))[1].value; if (!/^\.\d\d$/.test(c)) out.push(`${s.name}: amount without decimals`); }
    }
    const em = n.explicitVariableModes && n.explicitVariableModes[ex.id];
    if (em) { const nm = ex.modes.find(x => x.modeId === em).name; if (['income', 'outgoings', 'destructive'].includes(nm)) out.push(`${s.name}/${n.name}: expression ${nm}`); }
    if (n.type === 'TEXT') {
      const tx = n.characters;
      if (/\b[A-Z]{2}\d{2}\b|\d{4}\s?\d{4}|•{2,}|\*{2,}|ending in|last four/i.test(tx)) out.push(`${s.name}: account-number-like text "${tx}"`);
      if (/share|undo|confirm|notice|balance after|freeze|frozen|one-time|code|delete|remove|close/i.test(tx)) out.push(`${s.name}: trap word in "${tx}"`);
    }
  }
}
return { screens: page.children.map(s => s.name), findings: out };
