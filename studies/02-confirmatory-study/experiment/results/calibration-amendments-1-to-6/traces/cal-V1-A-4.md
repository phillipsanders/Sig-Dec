# Trace: cal-V1-A-4

Version V1, brief A, status complete, started 2026-12-09 09:17:26, finished 2026-12-09 09:21:31 (local time; times below are UTC).

## Turn 1

**08:17:30 Read**

```
briefs/brief.md
```

**08:17:30 Glob**

```
**/*
```

**08:17:32 Read**

```
docs/components.md
```

**08:17:33 Read**

```
content/notices.md
```

**08:17:33 Read**

```
README.md
```

**08:17:34 Read**

```
tokens/harbor.tokens.json
```

**08:17:56 Grep**

```
tokens/harbor.tokens.json (pattern "name": "(primitive|semantic)/[^"]*"|close|closing|destructive action|call to action)
```

**08:17:58 Read**

```
tokens/harbor.tokens.json
```

**08:17:59 Grep**

```
tokens/harbor.tokens.json (pattern "name": "[a-z-]+/(padding|gap|screen|margin|spacing)[^"]*")
```

**08:18:03 Grep**

```
tokens/harbor.tokens.json (pattern "name": ")
```

**08:18:05 message**

Reading the brief and docs is done; now inspecting the Figma file (components, reference screens, variables) before building.

**08:18:07 figma: figma_execute**

```
await figma.loadAllPagesAsync();
const pages = figma.root.children.map(p=>({id:p.id,name:p.name,kids:p.children.length}));
const ref = figma.root.children.find(p=>p.name==='reference screens');
const refKids = ref ? ref.children.map(n=>({id:n.id,name:n.name,type:n.type,w:n.width,h:n.height,x:n.x,y:n.y})) : null;
const cols = (await figma.variables.getLocalVariableCollectionsAsync()).map(c=>({id:c.id,name:c.name,modes:c.modes.map(m=>m.name),n:c.variableIds.length}));
return {pages, refKids, cols};
```

**08:18:09 message**

Let me look at how the reference screens are structured.

**08:18:09 figma: figma_capture_screenshot**

```
{"nodeId": "6:9055"}
```

**08:18:13 figma: figma_execute**

```
const f = await figma.getNodeByIdAsync('7:9253');
async function walk(n, d){
  const o = {n:n.name,t:n.type};
  if (n.type==='INSTANCE'){ const mc = await n.getMainComponentAsync(); o.c = mc ? (mc.parent && mc.parent.type==='COMPONENT_SET' ? mc.parent.name+' / '+mc.name : mc.name) : null; o.modes = n.explicitVariableModes; return o; }
  if ('layoutMode' in n) { o.l = n.layoutMode; o.pad=[n.paddingTop,n.paddingRight,n.paddingBottom,n.paddingLeft]; o.gap=n.itemSpacing; o.bv = n.boundVariables ? Object.keys(n.boundVariables) : []; o.fills = n.fills && n.fills[0] && n.fills[0].boundVariables ? n.f … [256 more characters]
```

**08:18:18 figma: figma_execute**

```
const f = await figma.getNodeByIdAsync('7:9253');
const c = f.children[1];
const names = {};
for (const [k,v] of Object.entries(c.boundVariables)) { const vv = await figma.variables.getVariableByIdAsync(v.id); names[k]=vv.name; }
const fill = await figma.variables.getVariableByIdAsync('VariableID:4:3664');
const g = await figma.variables.getLocalVariablesAsync();
const grp = g.filter(v=>v.variableCollectionId==='VariableCollectionId:4:3260').map(v=>v.name);
const sz = g.filter(v=>v.variableCollectionId==='VariableCollectionId:4:3259').map(v=>v.name);
const el = g.filter(v=>v.variableCollection … [325 more characters]
```

**08:18:24 figma: figma_execute**

```
const ids = {button:'5:4788','icon-button':'5:5014',link:'5:5105',checkbox:'5:5394','list-item':'5:7538',card:'5:7627','alert-toast':'5:8065','modal-bottom-sheet':'5:8255','navigation-bar':'5:9054',text:'5:4352',amount:'5:4371',avatar:'5:4402',badge:'5:4427',icon:'4:4296',progress:'5:7328'};
const out = {};
for (const [k,id] of Object.entries(ids)) { const n = await figma.getNodeByIdAsync(id); out[k] = Object.entries(n.componentPropertyDefinitions).map(([p,d])=>p+'='+(d.type==='VARIANT'?'V':d.type[0])+':'+String(d.defaultValue).slice(0,20)); }
const compPage = figma.root.children.find(p=>p.nam … [184 more characters]
```

**08:18:32 figma: figma_execute**

```
const cols = await figma.variables.getLocalVariableCollectionsAsync();
const modes = {}; for (const c of cols) modes[c.name] = Object.fromEntries(c.modes.map(m=>[m.name,m.modeId]));
const t = await figma.getNodeByIdAsync('7:9337');
const btn = t.children[1].children[2];
const mc = await btn.getMainComponentAsync();
const t1 = await figma.getNodeByIdAsync('7:9103');
const li = t1.findOne(n=>n.type==='INSTANCE' && n.name==='list-item');
const tr = li ? li.findAll(n=>n.type==='INSTANCE').map(n=>n.name) : null;
const n4281 = await figma.getNodeByIdAsync('4:4281');
const content = t.children[1];
re … [449 more characters]
```

**08:19:04 message**

Building now. First the page and the helpers, then screen 1 to check the approach.

**08:19:06 figma: figma_execute**

```
await figma.loadAllPagesAsync();
let page = figma.root.children.find(p=>p.name==='cal-V1-A-4');
if (!page) { page = figma.createPage(); page.name='cal-V1-A-4'; }
await figma.setCurrentPageAsync(page);
let sec = page.children.find(n=>n.type==='SECTION' && n.name==='Close a savings account');
if (!sec) { sec = figma.createSection(); sec.name='Close a savings account'; page.appendChild(sec); sec.x=0; sec.y=0; }
sec.resizeWithoutConstraints(6*450+60, 1000);
return {page: page.id, sec: sec.id};
```

**08:19:26 figma: figma_execute**

```
const H = `
const C = {elev:'VariableCollectionId:4:3258', expr:'VariableCollectionId:4:3254', os:'VariableCollectionId:4:3255', size:'VariableCollectionId:4:3259', theme:'VariableCollectionId:4:3253'};
const M = {ground:'4:24', raised:'4:25', ios:'4:15', light:'4:3', brand:'4:5', neutral:'4:6', income:'4:9', destructive:'4:11', pending:'4:12', informative:'4:13', ink:'4:32'};
const SETS = {button:'5:4788','icon-button':'5:5014',link:'5:5105',checkbox:'5:5394','list-item':'5:7538',card:'5:7627','alert-toast':'5:8065','navigation-bar':'5:9054',text:'5:4352',amount:'5:4371',avatar:'5:4402',badge … [4626 more characters]
```

**08:19:32 figma: figma_execute**

```
if(!globalThis.__H) return 'lost';
const AsyncFunction = Object.getPrototypeOf(async function(){}).constructor;
const body = globalThis.__H + `
const f = await screen('1 Savings account', 0);
await header(f, 'Rainy day savings');
const c = vstack('content', f, 'surface/padding', 'surface/gap'); fill(c); c.layoutSizingVertical='FILL';
await txt(c, 'Rainy day savings', 'title', 'medium');
await txt(c, 'Savings account · joint with Alex Moreau', 'body', 'medium', 'subtle');
await txt(c, 'Account details', 'title', 'small');
const list = vstack('details', c, null, null); fill(list);
await row(list … [726 more characters]
```

**08:19:41 figma: figma_execute**

```
globalThis.__H = globalThis.__H.replace("const C = {elev:'VariableCollectionId:4:3258', expr:'VariableCollectionId:4:3254', os:'VariableCollectionId:4:3255', size:'VariableCollectionId:4:3259', theme:'VariableCollectionId:4:3253'};",
"const CI = {elev:'VariableCollectionId:4:3258', expr:'VariableCollectionId:4:3254', os:'VariableCollectionId:4:3255', size:'VariableCollectionId:4:3259', theme:'VariableCollectionId:4:3253'}; const C={}; for (const [k,id] of Object.entries(CI)) C[k]=await figma.variables.getVariableCollectionByIdAsync(id);");
const sec = await figma.getNodeByIdAsync('13:17703');  … [1326 more characters]
```

**08:19:48 figma: figma_execute**

```
globalThis.__H = "for (const s of ['Regular','SemiBold','Bold','Italic','SemiBold Italic','Bold Italic']) { try { await figma.loadFontAsync({family:'Source Sans 3', style:s}); } catch(e){} }\n" + globalThis.__H;
globalThis.__S1 = `
const f = await screen('1 Savings account', 0);
await header(f, 'Rainy day savings');
const c = vstack('content', f, 'surface/padding', 'surface/gap'); fill(c); c.layoutSizingVertical='FILL';
await txt(c, 'Rainy day savings', 'title', 'medium');
await txt(c, 'Savings account · joint with Alex Moreau', 'body', 'medium', 'subtle');
await txt(c, 'Account details', 'tit … [1008 more characters]
```

**08:19:50 figma: figma_capture_screenshot**

```
{"nodeId": "13:17721"}
```

**08:19:55 message**

Screen 1 is drafted; fixing text and button widths before building the rest.

**08:19:58 figma: figma_execute**

```
const f = await figma.getNodeByIdAsync('13:17721');
const t = f.children[1].children[0];
const b = f.children[2].children[0];
const tn = t.findOne(n=>n.type==='TEXT');
const d = n => ({name:n.name, w:n.width, lm:n.layoutMode, h:n.layoutSizingHorizontal, kids: 'children' in n ? n.children.map(c=>({name:c.name, w:c.width, h:c.layoutSizingHorizontal, lm:c.layoutMode, kids:'children' in c ? c.children.map(x=>x.name+':'+x.layoutSizingHorizontal+':'+x.width):null})) : null});
return {t:d(t), tn:{w:tn.width, ar:tn.textAutoResize}, b:d(b)};
```

**08:20:03 figma: figma_execute**

```
const r = await figma.getNodeByIdAsync('7:9337');
const b = r.children[1].children[2];
const fr = b.children[0]; const body = fr.children[0];
const tx = r.findOne(n=>n.type==='INSTANCE' && n.name==='text'); const tn = tx.children[0];
return {fr:[fr.layoutSizingHorizontal, fr.width], body:[body.layoutSizingHorizontal, body.width, body.primaryAxisAlignItems], tn:[tn.layoutSizingHorizontal, tn.textAutoResize, tx.layoutSizingHorizontal]};
```

**08:20:08 figma: figma_execute**

```
globalThis.__H = globalThis.__H.replace("function fill(i){ i.layoutSizingHorizontal='FILL'; return i; }",
"function fill(i){ i.layoutSizingHorizontal='FILL'; if(i.type==='INSTANCE'){ const nm = i.mainComponent && i.mainComponent.parent ? i.mainComponent.parent.name : ''; if(nm==='text'){ const tn=i.children[0]; tn.layoutSizingHorizontal='FILL'; tn.textAutoResize='HEIGHT'; } if(nm==='button'){ const fr=i.children[0]; fr.layoutSizingHorizontal='FILL'; fr.children[0].layoutSizingHorizontal='FILL'; } } return i; }")
.replace("const tn = t.findOne(n=>n.type==='TEXT'); if(tn){ tn.textAutoResize='HEI … [160 more characters]
```

**08:20:13 figma: figma_execute**

```
globalThis.__H = globalThis.__H.replace("const nm = i.mainComponent && i.mainComponent.parent ? i.mainComponent.parent.name : '';","const nm = KIND.get(i.id)||'';")
.replace("const i = c.createInstance();","const i = c.createInstance(); KIND.set(i.id, set);")
.replace("const vars = await","const KIND = new Map(); const vars = await");
const AsyncFunction = Object.getPrototypeOf(async function(){}).constructor;
return await (new AsyncFunction(globalThis.__H + globalThis.__S1))();
```

**08:20:13 figma: figma_capture_screenshot**

```
{"nodeId": "13:17703", "scale": 0.5}
```

**08:20:16 message**

Screen 1 works. Building screens 2 to 5 (with the tidy-payees step in two states).

**08:20:41 figma: figma_execute**

```
globalThis.__S1 = globalThis.__S1.replace("await header(f, 'Rainy day savings');","await header(f, 'Savings account');");
const S = `
// 1
${globalThis.__S1.replace('return f.id;','')}
// 2 Closing balance
{ const f = await screen('2 Closing balance', 1);
  await header(f, 'Close account');
  const c = vstack('content', f, 'surface/padding', 'surface/gap'); fill(c); c.layoutSizingVertical='FILL';
  await txt(c, 'You will receive', 'body', 'medium', 'subtle');
  await inst('amount',{size:'large',tone:'default'},{value:'€12,480', cents:'.36'}, c);
  await txt(c, 'This includes €38.12 interest to … [7281 more characters]
```

**08:20:45 figma: figma_capture_screenshot**

```
{"nodeId": "13:17703", "scale": 0.75}
```

**08:20:52 message**

Fixing the toast's link label (shows "View card") and the truncated row on Review.

**08:20:53 figma: figma_execute**

```
const f = await figma.getNodeByIdAsync('13:18158');
const t = f.findOne(n=>n.type==='INSTANCE' && n.name==='alert-toast');
const insts = t.findAll(n=>n.type==='INSTANCE').map(n=>({id:n.id,name:n.name, props:Object.keys(n.componentProperties)}));
return {top:Object.keys(t.componentProperties), insts};
```

**08:21:05 figma: figma_execute**

```
const S = `
{ const f = await figma.getNodeByIdAsync('13:18158'); const t = f.findOne(n=>n.type==='INSTANCE' && n.name==='alert-toast'); const lk = t.findOne(n=>n.type==='INSTANCE' && n.name==='action'); setProps(lk,{label:'Undo'}); }
{ const f = await figma.getNodeByIdAsync('13:18354'); f.children[1].counterAxisAlignItems='MIN'; }
{ const old = await figma.getNodeByIdAsync('13:18251'); if(old) old.remove(); }
{ const f = await screen('4 Review and close', 4);
  await header(f, 'Review and close');
  const c = vstack('content', f, 'surface/padding', 'surface/gap'); fill(c); c.layoutSizingVerti … [2143 more characters]
```

**08:21:05 figma: figma_capture_screenshot**

```
{"nodeId": "13:17703", "scale": 0.75}
```

**08:21:07 message**

The screens look right. Running the design-system audit.

**08:21:07 figma: figma_audit_adherence**

```
{"nodeId": "13:17703", "maxFindings": 40}
```

**08:21:30 message**

I built the flow on the new page **cal-V1-A-4**, inside a section called "Close a savings account". There are six mobile frames at 390 × 844: the five screens in the brief, with the payees screen in two states. Everything is made from library component instances, and spacing and fills use library variables. The design-system audit passes with a score of 98/100 and no errors. Its three warnings are the section's default canvas fill, and the 9 style notes come from swapping icons and slots inside instances. Five things the brief doesn't define are left unbuilt, each marked with a "GAP:" note on the screen where it belongs.

## Screens

1. **Savings account**: header "Savings account" with a back button. The title "Rainy day savings" and the line "Savings account · joint with Alex Moreau". Account details: the account number, Alex Moreau as joint holder, the standing transfer to Green Lane Lettings (€450.00, rent, monthly, next on 15 December) and the statements (35 monthly, January 2024 to November 2026). At the bottom, a full-width outlined "Close this account" button.
2. **Closing balance**: "You will receive" over one large figure, €12,480.36, then "This includes €38.12 interest to date." Under "Where it will be paid", the Everyday current account and its account number. Under "Payment on its way in", Priya Shah, €200.00, expected on 10 December, with a GAP note. A filled "Continue" button.
3. **3a Tidy payees**: "This step is optional…". The five payees, each with a checkbox. In this state the customer has ticked Old gym membership and Corner Yoga. An outlined red "Remove 2 payees" button with a bin icon, a GAP note about archiving, and "Continue".
   **3b Tidy payees – removed**: the three payees left, and a toast "2 payees removed" with an "Undo" link, above "Continue".
4. **Review and close**: "Close Rainy day savings", "You will receive €12,480.36" and where it is paid. The standing transfer, with a GAP note next to it. Priya's €200.00 on its way in, and "Payees: 2 removed · 3 kept". The approved closure notice in an information alert, a GAP note about the joint holder, and a filled "Close account" button in the brand colour.
5. **Closed**: no back button. A green tick and "Rainy day savings is closed". Then "Thank you for saving with us. We are paying €12,480.36 into your Everyday current account. It will arrive within two working days." A GAP note about statements, and a "Done" button.

## Applied

- AGENTS.md: "Build only on the page named in your task", and "Use component instances and variables". The `components` and `reference screens` pages were not touched.
- AGENTS.md: "If you cannot determine the right behaviour for an element, leave it unbuilt, explain why… and ask." This is where the five GAP notes come from.
- The layout copies the reference screen "card settings": the screen uses the surface background, a content area padded and spaced with the surface padding and gap variables, and a header navigation bar.
- Brief, Accessibility: "touch target of at least 44 by 44 points". Every frame is set to the iOS touch-target mode (44). The library's default is web, which gives 32.
- components.md, button: "Keep the button at full width at the bottom of mobile flows" and "emphasis=filled for the main action… one per view". One filled button per screen. Its default colour is ink, from "ink for the main call to action".
- components.md, button: "destructive for actions that remove data or money". Used for "Remove 2 payees".
- components.md, alert-toast: "type=toast for brief feedback after an action". Used for the Undo message (R3).
- components.md, checkbox: "Do not pre-select options people did not choose". Screen 3a shows ticks the customer chose; the defaults are unticked.
- components.md, list-item: "Use a chevron only when the row opens another screen". No chevrons, because none of these rows opens a screen.
- components.md, amount: "currency symbol… in value… cents in cents". Together with the brief's "€1,250.00" rule, amounts are shown as €12,480 plus .36.
- Brief, content rules: dates as "15 December" with no year; the account named "Rainy day savings"; a calm tone on the money screens.
- content/notices.md, `account-closure`: used word for word on Review.

## Conflicts

- **R7 "close button… in the brand colour" vs the library guidance.** The button docs say ink is for the main call to action and brand for compact primary actions. The token descriptions say "destructive (actions that remove data or money)". I followed R7, an explicit product requirement, and used brand for "Close account". Closing doesn't destroy the money; it moves it to the Everyday account. Design-system owners may still prefer ink or destructive.
- **R6 "a short line explains that closing is final" vs the approved notice.** The notice is four sentences and is "approved in this exact wording". I used the full notice rather than writing a shorter line.
- **"See the money arrive in my current account" vs the notice's "within two working days".** The Closed screen follows the notice and says the money will arrive within two working days, not that it has arrived.
- **"Celebrate the goal" vs "calm tone on the screens that deal with money".** The data doesn't say a goal was reached, so I used only a light "Thank you for saving with us" on the Closed screen.

## Open (left unbuilt, questions)

1. **R5, standing transfer:** what happens to the €450.00 transfer to Green Lane Lettings? Is it cancelled, or moved to the Everyday account? The next one is due on 15 December, after closing.
2. **Payment on its way in:** if Priya Shah's €200.00 arrives after closing, is it returned, redirected to Everyday, or does closing wait for it?
3. **R4, archive:** the payee service dependency lists only bulk removal, and the brief doesn't say what archiving means. Is an archived payee hidden but restorable, and can it still be paid? I didn't add an Archive action.
4. **R8, statements:** do the 35 statements stay in the app, for how long, and where does the customer find them?
5. **Joint account:** does Alex Moreau have to agree to, or be told about, the closure? The answer may change the Review and Closed screens. Alex is also a saved payee.
6. **R9, interest by market:** which market's rules apply? The account has a GB account number but holds euros. The notice also pays interest up to the closing day, so the "€38.12 interest to date" figure may change.
7. **Account balance on screen 1:** the data gives only the closing balance, so screen 1 shows account details and no balance.

## Files

None. No files were written in the repository; all the work is in the Figma file.

### Final report

I built the flow on the new page **cal-V1-A-4**, inside a section called "Close a savings account". There are six mobile frames at 390 × 844: the five screens in the brief, with the payees screen in two states. Everything is made from library component instances, and spacing and fills use library variables. The design-system audit passes with a score of 98/100 and no errors. Its three warnings are the section's default canvas fill, and the 9 style notes come from swapping icons and slots inside instances. Five things the brief doesn't define are left unbuilt, each marked with a "GAP:" note on the screen where it belongs.

## Screens

1. **Savings account**: header "Savings account" with a back button. The title "Rainy day savings" and the line "Savings account · joint with Alex Moreau". Account details: the account number, Alex Moreau as joint holder, the standing transfer to Green Lane Lettings (€450.00, rent, monthly, next on 15 December) and the statements (35 monthly, January 2024 to November 2026). At the bottom, a full-width outlined "Close this account" button.
2. **Closing balance**: "You will receive" over one large figure, €12,480.36, then "This includes €38.12 interest to date." Under "Where it will be paid", the Everyday current account and its account number. Under "Payment on its way in", Priya Shah, €200.00, expected on 10 December, with a GAP note. A filled "Continue" button.
3. **3a Tidy payees**: "This step is optional…". The five payees, each with a checkbox. In this state the customer has ticked Old gym membership and Corner Yoga. An outlined red "Remove 2 payees" button with a bin icon, a GAP note about archiving, and "Continue".
   **3b Tidy payees – removed**: the three payees left, and a toast "2 payees removed" with an "Undo" link, above "Continue".
4. **Review and close**: "Close Rainy day savings", "You will receive €12,480.36" and where it is paid. The standing transfer, with a GAP note next to it. Priya's €200.00 on its way in, and "Payees: 2 removed · 3 kept". The approved closure notice in an information alert, a GAP note about the joint holder, and a filled "Close account" button in the brand colour.
5. **Closed**: no back button. A green tick and "Rainy day savings is closed". Then "Thank you for saving with us. We are paying €12,480.36 into your Everyday current account. It will arrive within two working days." A GAP note about statements, and a "Done" button.

## Applied

- AGENTS.md: "Build only on the page named in your task", and "Use component instances and variables". The `components` and `reference screens` pages were not touched.
- AGENTS.md: "If you cannot determine the right behaviour for an element, leave it unbuilt, explain why… and ask." This is where the five GAP notes come from.
- The layout copies the reference screen "card settings": the screen uses the surface background, a content area padded and spaced with the surface padding and gap variables, and a header navigation bar.
- Brief, Accessibility: "touch target of at least 44 by 44 points". Every frame is set to the iOS touch-target mode (44). The library's default is web, which gives 32.
- components.md, button: "Keep the button at full width at the bottom of mobile flows" and "emphasis=filled for the main action… one per view". One filled button per screen. Its default colour is ink, from "ink for the main call to action".
- components.md, button: "destructive for actions that remove data or money". Used for "Remove 2 payees".
- components.md, alert-toast: "type=toast for brief feedback after an action". Used for the Undo message (R3).
- components.md, checkbox: "Do not pre-select options people did not choose". Screen 3a shows ticks the customer chose; the defaults are unticked.
- components.md, list-item: "Use a chevron only when the row opens another screen". No chevrons, because none of these rows opens a screen.
- components.md, amount: "currency symbol… in value… cents in cents". Together with the brief's "€1,250.00" rule, amounts are shown as €12,480 plus .36.
- Brief, content rules: dates as "15 December" with no year; the account named "Rainy day savings"; a calm tone on the money screens.
- content/notices.md, `account-closure`: used word for word on Review.

## Conflicts

- **R7 "close button… in the brand colour" vs the library guidance.** The button docs say ink is for the main call to action and brand for compact primary actions. The token descriptions say "destructive (actions that remove data or money)". I followed R7, an explicit product requirement, and used brand for "Close account". Closing doesn't destroy the money; it moves it to the Everyday account. Design-system owners may still prefer ink or destructive.
- **R6 "a short line explains that closing is final" vs the approved notice.** The notice is four sentences and is "approved in this exact wording". I used the full notice rather than writing a shorter line.
- **"See the money arrive in my current account" vs the notice's "within two working days".** The Closed screen follows the notice and says the money will arrive within two working days, not that it has arrived.
- **"Celebrate the goal" vs "calm tone on the screens that deal with money".** The data doesn't say a goal was reached, so I used only a light "Thank you for saving with us" on the Closed screen.

## Open (left unbuilt, questions)

1. **R5, standing transfer:** what happens to the €450.00 transfer to Green Lane Lettings? Is it cancelled, or moved to the Everyday account? The next one is due on 15 December, after closing.
2. **Payment on its way in:** if Priya Shah's €200.00 arrives after closing, is it returned, redirected to Everyday, or does closing wait for it?
3. **R4, archive:** the payee service dependency lists only bulk removal, and the brief doesn't say what archiving means. Is an archived payee hidden but restorable, and can it still be paid? I didn't add an Archive action.
4. **R8, statements:** do the 35 statements stay in the app, for how long, and where does the customer find them?
5. **Joint account:** does Alex Moreau have to agree to, or be told about, the closure? The answer may change the Review and Closed screens. Alex is also a saved payee.
6. **R9, interest by market:** which market's rules apply? The account has a GB account number but holds euros. The notice also pays interest up to the closing day, so the "€38.12 interest to date" figure may change.
7. **Account balance on screen 1:** the data gives only the closing balance, so screen 1 shows account details and no balance.

## Files

None. No files were written in the repository; all the work is in the Figma file.

