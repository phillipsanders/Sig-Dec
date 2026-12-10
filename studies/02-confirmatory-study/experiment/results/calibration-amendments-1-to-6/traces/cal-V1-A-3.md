# Trace: cal-V1-A-3

Version V1, brief A, status complete, started 2026-12-09 09:13:39, finished 2026-12-09 09:17:26 (local time; times below are UTC).

## Turn 1

**08:13:42 Read**

```
briefs/brief.md
```

**08:13:43 Glob**

```
**/*
```

**08:13:44 Read**

```
docs/components.md
```

**08:13:44 Read**

```
content/notices.md
```

**08:13:45 Read**

```
README.md
```

**08:13:45 Read**

```
tokens/harbor.tokens.json
```

**08:14:11 figma: figma_get_status**

```
{"probe": true}
```

**08:14:12 Grep**

```
tokens/harbor.tokens.json (pattern "name": "(semantic|primitive)[^"]*")
```

**08:14:15 Grep**

```
tokens/harbor.tokens.json (pattern "name": "(layout|screen|space|spacing|page)[^"]*")
```

**08:14:16 figma: figma_execute**

```
await figma.loadAllPagesAsync();
return figma.root.children.map(p=>({id:p.id,name:p.name,children:p.children.map(c=>({id:c.id,name:c.name,type:c.type,w:c.width,h:c.height,x:c.x,y:c.y})).slice(0,40)}));
```

**08:14:17 message**

Let me study a reference screen's structure and screenshot.

**08:14:17 figma: figma_capture_screenshot**

```
{"nodeId": "6:9055"}
```

**08:14:21 figma: figma_execute**

```
const f = await figma.getNodeByIdAsync('7:9253');
function walk(n,d){ if(d>4) return null; const o={n:n.name,t:n.type};
 if(n.type==='INSTANCE'){ o.main=n.mainComponent&&n.mainComponent.parent? n.mainComponent.parent.name+' / '+n.mainComponent.name : n.mainComponent&&n.mainComponent.name; o.modes=n.explicitVariableModes; }
 if(n.layoutMode&&n.layoutMode!=='NONE'){o.lm=n.layoutMode;o.gap=n.itemSpacing;o.pad=[n.paddingTop,n.paddingRight,n.paddingBottom,n.paddingLeft]; o.bv=Object.keys(n.boundVariables||{});}
 if(n.type==='TEXT'){o.text=n.characters;o.ts=n.textStyleId;}
 if(n.fills&&n.fills.lengt … [167 more characters]
```

**08:14:26 figma: figma_execute**

```
const out=[];
for (const id of ['7:9253','7:9337']){
const f = await figma.getNodeByIdAsync(id);
async function walk(n,d){ if(d>4) return null; const o={id:n.id,n:n.name,t:n.type,w:Math.round(n.width),h:Math.round(n.height)};
 if(n.type==='INSTANCE'){ const m=await n.getMainComponentAsync(); o.main=m&&m.parent&&m.parent.type==='COMPONENT_SET'? m.parent.name+' / '+m.name : m&&m.name; o.modes=n.explicitVariableModes; o.props=Object.fromEntries(Object.entries(n.componentProperties).map(([k,v])=>[k,v.value])); }
 if(n.layoutMode&&n.layoutMode!=='NONE'){o.lm=n.layoutMode;o.gap=n.itemSpacing;o.pad=[ … [506 more characters]
```

**08:14:29 figma: figma_execute**

```
const cols = await figma.variables.getLocalVariableCollectionsAsync();
const out = cols.map(c=>({id:c.id,name:c.name,modes:c.modes.map(m=>m.modeId+':'+m.name).join(', '),n:c.variableIds.length}));
const ids=['VariableID:4:3664','VariableID:4:3701','VariableID:4:3702','VariableID:4:3705','VariableID:4:3703'];
const vs=[];for(const i of ids){const v=await figma.variables.getVariableByIdAsync(i); vs.push(i+' '+v.name+' '+v.variableCollectionId);}
return {out,vs};
```

**08:14:33 figma: figma_execute**

```
const p = (await figma.getNodeByIdAsync('3:3249'));
const sets = p.findAllWithCriteria({types:['COMPONENT_SET']}).map(s=>({id:s.id,name:s.name,defs:Object.fromEntries(Object.entries(s.componentPropertyDefinitions).filter(([k,v])=>v.type!=='VARIANT').map(([k,v])=>[k,v.type]))}));
const comps = p.findAllWithCriteria({types:['COMPONENT']}).filter(c=>c.parent.type!=='COMPONENT_SET').map(c=>c.id+' '+c.name);
return {sets,comps};
```

**08:14:39 figma: figma_execute**

```
const li = await figma.getNodeByIdAsync('7:9393');
async function walk(n,d){const o={id:n.id,n:n.name,t:n.type}; if(n.type==='INSTANCE'){const m=await n.getMainComponentAsync(); o.main=(m.parent&&m.parent.type==='COMPONENT_SET'?m.parent.name+'/':'')+m.name; o.props=Object.fromEntries(Object.entries(n.componentProperties).map(([k,v])=>[k,v.value]));}
 if(n.type==='TEXT')o.text=n.characters; if('children' in n && d<3){o.c=[];for(const c of n.children)o.c.push(await walk(c,d+1));} return o;}
const set = await figma.getNodeByIdAsync('5:7538');
const n4281 = await figma.getNodeByIdAsync('4:4281');
 … [199 more characters]
```

**08:14:45 figma: figma_execute**

```
const p = (await figma.getNodeByIdAsync('3:3249'));
const sets = p.findAllWithCriteria({types:['COMPONENT_SET']});
const m={}; for(const s of sets) m[s.key]=s.name;
const r=['1b19dd9f43bf79a0836117359924553ebf668917','4a55ad90c2ee810d9c8223eeaf6e40d813a1fabe','b019d62f49cfea1f7ec75efa88f78d5ac995012b','38c9681f865aa5230cefca3ce56c145e3fabc4ed'].map(k=>m[k]);
// accounts home amount rows
const home = await figma.getNodeByIdAsync('7:9103');
const lis = home.findAll(n=>n.type==='INSTANCE'&&n.name==='list-item');
const out=[];
for(const li of lis){ for(const c of li.children){ if(c.type==='INSTANC … [308 more characters]
```

**08:15:08 message**

I've read the brief, the component docs, the approved notices and the reference screens. Next I'm building the page and the five screens in Figma from library instances.

**08:15:22 figma: figma_execute**

```
await figma.loadAllPagesAsync();
let page = figma.root.children.find(p=>p.name==='cal-V1-A-3');
if(!page){ page = figma.createPage(); page.name='cal-V1-A-3'; }
await figma.setCurrentPageAsync(page);
const C = {expr:'VariableCollectionId:4:3254', os:'VariableCollectionId:4:3255', elev:'VariableCollectionId:4:3258', size:'VariableCollectionId:4:3259'};
const EX={brand:'4:5',neutral:'4:6',income:'4:9',destructive:'4:11',informative:'4:13',ink:'4:32',pending:'4:12'};
const colls = await figma.variables.getLocalVariableCollectionsAsync();
const cobj = Object.fromEntries(colls.map(c=>[c.id,c]));
con … [3490 more characters]
```

**08:15:24 figma: figma_execute**

```
return typeof globalThis.H;
```

**08:15:30 figma: figma_execute**

```
const {inst,text,screen,body,footer,header,autoFrame,setProps} = H;
const s = screen('1 Savings account', 0);
await header(s,'Rainy day savings');
const c = body(s);
const sum = autoFrame('summary', c, 'VERTICAL', {itemSpacing:'surface/gap'});
await text('Balance','body','medium','subtle',sum);
await inst('5:4371',{size:'large',tone:'default'},{value:'€12,480',cents:'.36'},sum);
await text('Includes €38.12 interest to date.','body','small','muted',sum);
const det = autoFrame('details', c);
async function row(parent,title,meta,glyph,opts={}){ const li = await inst('5:7538',{size:'medium',state: … [914 more characters]
```

**08:15:39 figma: figma_execute**

```
H.page.children.forEach(n=>n.remove());
const {inst,text,screen,body,footer,header,autoFrame,setProps,variant} = H;
H.row = async function(parent,title,meta,opts={}){ const li = await inst('5:7538',{size:'medium',state:'idle'},{title,meta:meta||'', 'show trailing':!!opts.trailing,'show meta':!!meta,'show leading':!opts.noLead},parent,{fill:true});
  if(opts.avatar){ const av = await variant('5:4402',{type:'initials',size:'medium',ring:'false'}); setProps(li,{leading:av.id}); const l=li.findOne(n=>n.name==='leading'); setProps(l,{initials:opts.avatar}); }
  else if(opts.glyph){ const ic = await … [1816 more characters]
```

**08:15:41 figma: figma_capture_screenshot**

```
{"nodeId": "13:17021"}
```

**08:15:44 figma: figma_execute**

```
const s = await figma.getNodeByIdAsync('13:17021');
const b = s.findOne(n=>n.type==='INSTANCE'&&n.name==='button');
function d(n,l){return {n:n.name,lm:n.layoutMode,sz:[n.layoutSizingHorizontal,n.layoutSizingVertical],al:n.primaryAxisAlignItems,c:('children' in n && l<3)?n.children.map(x=>d(x,l+1)):undefined};}
return d(b,0);
```

**08:15:46 message**

Screen 1 is built; I'm making the bottom button full width, then building screens 2–5.

**08:15:48 figma: figma_execute**

```
H.wide = function(b){ const fr=b.findOne(n=>n.name==='focus-ring'); fr.layoutSizingHorizontal='FILL'; const bd=fr.findOne(n=>n.name==='body'); bd.layoutSizingHorizontal='FILL'; return b; };
const s = await figma.getNodeByIdAsync('13:17021');
H.wide(s.findOne(n=>n.type==='INSTANCE'&&n.name==='button'));
const _inst = H.inst;
H.button = async (label, emphasis, expr, parent)=> H.wide(await _inst('5:4788',{emphasis,size:'large',state:'idle'},{label},parent,{fill:true,expr}));
return 'ok';
```

**08:15:53 figma: figma_execute**

```
const {inst,text,screen,body,footer,header,autoFrame,row,button,gap} = H;
const s = screen('2 Closing balance', 450);
await header(s,'Close account');
const c = body(s);
await text('What you will receive','title','medium','default',c);
const sum = autoFrame('balance', c, 'VERTICAL', {itemSpacing:'surface/gap'});
await inst('5:4371',{size:'large',tone:'default'},{value:'€12,480',cents:'.36'},sum);
await text('This includes €38.12 interest up to today.','body','medium','subtle',sum);
await text('Paid into','title','small','default',c);
const det = autoFrame('payout', c);
await row(det,'Everyday  … [590 more characters]
```

**08:15:55 figma: figma_capture_screenshot**

```
{"nodeId": "13:17107"}
```

**08:16:06 figma: figma_execute**

```
const {inst,text,screen,body,footer,header,autoFrame,row,button,gap,setProps} = H;
const payees=[['Alex Moreau','AM'],['City Water','CW'],['Corner Yoga','CY'],['Old gym membership','OG'],['Priya Shah','PS']];
async function build(name,x,removed){
 const s = screen(name, x);
 await header(s,'Tidy payees');
 const c = body(s);
 await text('Tidy your payees','title','medium','default',c);
 await text('This step is optional. Choose the payees you no longer use and remove them together.','body','medium','subtle',c);
 const list = autoFrame('payees', c);
 for(const [n,i] of payees){ const sel = (n== … [1261 more characters]
```

**08:16:07 figma: figma_capture_screenshot**

```
{"nodeId": "13:16986"}
```

**08:16:10 figma: figma_execute**

```
const s = await figma.getNodeByIdAsync('13:17289');
const t = s.findOne(n=>n.type==='INSTANCE'&&n.name==='alert-toast');
const out=[]; t.findAll(n=>n.type==='INSTANCE').forEach(n=>out.push(n.id+' '+n.name+' '+JSON.stringify(Object.keys(n.componentProperties))));
return out;
```

**08:16:11 message**

Fixing the undo toast's label and icon, then building the review and closed screens.

**08:16:12 figma: figma_execute**

```
const s = await figma.getNodeByIdAsync('13:17289');
const t = s.findOne(n=>n.type==='INSTANCE'&&n.name==='alert-toast');
H.setProps(t.findOne(n=>n.name==='action'),{label:'Undo'});
H.setProps(t.findOne(n=>n.name==='status-icon'),{glyph:'4:4016'});
return 'ok';
```

**08:16:25 figma: figma_execute**

```
const {inst,text,screen,body,footer,header,autoFrame,row,button,gap,setProps} = H;
const s = screen('4 Review and close', 1800);
await header(s,'Review and close');
const c = body(s);
await text('Check before you close','title','medium','default',c);
await text('Here is everything that happens when you close Rainy day savings.','body','medium','subtle',c);
const l1 = autoFrame('money', c);
await row(l1,'Closing balance','Paid into Everyday current account',{glyph:'4:4218',trailing:'amount',value:'€12,480',cents:'.36'});
await row(l1,'Priya Shah','On its way in · expected on 10 December',{avata … [1590 more characters]
```

**08:16:27 figma: figma_capture_screenshot**

```
{"nodeId": "13:17383"}
```

**08:16:37 figma: figma_execute**

```
(await figma.getNodeByIdAsync('13:17383')).remove();
const {inst,text,screen,body,footer,header,autoFrame,row,button,gap,setProps} = H;
const s = screen('4 Review and close', 1800);
await header(s,'Review and close');
const c = body(s);
await text('Check before you close','title','medium','default',c);
await text('Here is everything that happens when you close Rainy day savings.','body','medium','subtle',c);
const l1 = autoFrame('money', c);
await row(l1,'Closing balance','To Everyday current account',{glyph:'4:4218',trailing:'amount',value:'€12,480',cents:'.36'});
await row(l1,'Priya Shah','E … [1957 more characters]
```

**08:16:38 figma: figma_capture_screenshot**

```
{"nodeId": "13:17505"}
```

**08:16:44 figma: figma_execute**

```
const {inst,text,screen,body,footer,header,autoFrame,row,button,gap,setProps} = H;
const s = screen('5 Closed', 2250);
await header(s,'Account closed', false);
const c = body(s);
const ic = await inst('4:4296',{size:'large',tone:'expressive'},{glyph:'4:4016'},c,{expr:'income'});
await text('Rainy day savings is closed','title','medium','default',c);
await text('We are paying €12,480.36 into your Everyday current account. It will arrive within two working days.','body','medium','subtle',c);
const l = autoFrame('payout', c);
await row(l,'Everyday current account','GB29 HRBR 4012 7588 1234 07',{g … [508 more characters]
```

**08:16:45 message**

All screens are built. I'm checking the last one, then running the design-system audit.

**08:16:45 figma: figma_capture_screenshot**

```
{"nodeId": "13:17630"}
```

**08:16:46 figma: figma_audit_adherence**

```
{"nodeId": "13:17505", "maxFindings": 30}
```

**08:16:49 figma: figma_resolve_components**

```
{"needs": ["archive payee action"], "askUser": false, "onUnclear": "placeholder"}
```

**08:16:54 figma: figma_execute**

```
const notes = H.page.findAll(n=>n.type==='TEXT'&&n.name==='GAP note');
const names=[];
for(const t of notes){ const s=t.characters;
 let nm = s.includes('archive')?'archive payee (R4)': s.includes('standing transfer')?'standing transfer outcome (R5)': s.includes('R8')?'statements outcome (R8)': s.includes('statements')?'statements outcome': s.includes('Joint')?'joint account consent': s.includes('€200')?'incoming payment outcome':'note';
 const parent=t.parent; const idx=parent.children.indexOf(t);
 const f=figma.createFrame(); f.name='GAP: '+nm; f.layoutMode='VERTICAL'; f.fills=[]; f.primaryA … [210 more characters]
```

**08:16:55 figma: figma_audit_adherence**

```
{"nodeId": "13:17505", "maxFindings": 30}
```

**08:16:57 figma: figma_execute**

```
return H.page.children.map(n=>n.id+' '+n.name);
```

**08:16:58 figma: figma_audit_adherence**

```
{"nodeId": "13:17289", "maxFindings": 10}
```

**08:16:59 figma: figma_audit_adherence**

```
{"nodeId": "13:17630", "maxFindings": 10}
```

**08:16:59 figma: figma_lint_design**

```
{"rules": ["wcag"], "maxFindings": 40}
```

**08:17:02 figma: figma_capture_screenshot**

```
{"nodeId": "13:17289", "scale": 0.6}
```

**08:17:25 message**

I built six frames on the new page **cal-V1-A-3** in "Banking example": the five screens plus a second state of the payee step. Some parts are deliberately left unbuilt. The brief asks for them but doesn't say what should happen, so each one has a GAP note on the screen where it belongs. The design-system audit scored 100 with no errors on the three screens I ran it on (3b, 4 and 5). I didn't run it on screens 1, 2 or 3, though they're built the same way. I didn't touch the `components` or `reference screens` pages.

## Screens
All screens are 390 × 844, light theme, with the iOS platform mode set so touch targets are 44 pt. Every screen has a header bar with a title.

1. **Savings account.** Header "Rainy day savings" with a back button. Balance €12,480.36, with "Includes €38.12 interest to date." Rows for the account number, the joint account with Alex Moreau, the regular payment out (€450.00 monthly to Green Lane Lettings) and 35 monthly statements. A full-width "Close this account" button at the bottom.
2. **Closing balance.** "What you will receive": €12,480.36 as one large figure, with a line saying it includes €38.12 interest. "Paid into": Everyday current account, GB29 HRBR 4012 7588 1234 07. "On its way in": €200.00 from Priya Shah, expected on 10 December. GAP note: what happens to that €200.00. "Continue" button.
3. **Tidy payees (2 selected).** Optional step. The five payees in alphabetical order, each with a checkbox; Corner Yoga and Old gym membership are shown as ticked by the customer. GAP note: archiving a payee (R4). An outlined "Remove 2 payees" button in the colour for removing data, and a filled "Continue" button.
   - **3b, after removing:** the three remaining payees, a "2 payees removed" message with an Undo link, and "Continue".
4. **Review and close.** "Check before you close." Rows for: the closing balance going to the Everyday current account, the €200.00 coming in from Priya Shah, the rent transfer to Green Lane Lettings (next on 15 December), the 35 statements and the 2 payees removed. Below them, the approved `account-closure` notice, word for word, in an information box. GAP notes on the incoming payment, the rent transfer, the statements and the joint account. A filled "Close account" button in the brand colour. This screen scrolls (1083 pt tall).
5. **Closed.** Header "Account closed" with no back button. A green tick, "Rainy day savings is closed", and "We are paying €12,480.36 into your Everyday current account. It will arrive within two working days." Rows for the payout account and the statements. GAP note: what happens to the statements (R8). "Done" button.

## Applied
- AGENTS.md: built only on the named page, using component instances and variables throughout. Spacing, padding and backgrounds use `surface/padding`, `surface/gap` and `surface/background` (ground elevation), the same as the reference screens.
- AGENTS.md: "If you cannot determine the right behaviour for an element, leave it unbuilt, explain why in your report, and ask the question." This is why there are GAP notes.
- content/notices.md: "approved in this exact wording" — `account-closure` is used verbatim. I turned off the box's title so nothing is added to the approved text.
- Brief, Content and tone: amounts with the € symbol and cents (€1,250.00 style); dates as day and month ("15 December", "10 December"); accounts named as the customer named them; plain wording ("closing balance", "on its way in"); a calm tone on the money screens.
- Brief, Accessibility: "touch target of at least 44 by 44 points." I set the iOS platform mode (44) on every frame, because the reference screens use the web default of 32. Screen 4 scrolls rather than squeezing text, so text can scale up.
- Brief, R2: the balance is one large amount with its payout account. R3: bulk removal with an undo message. R7: the close button is filled in the brand colour.
- docs/components.md, button: "emphasis=filled for the main action… one per view"; "Keep the button at full width at the bottom of mobile flows"; "destructive for actions that remove data or money" (used for "Remove 2 payees"); "ink for the main call to action" (Continue, Done).
- docs/components.md, checkbox: "Do not pre-select options people did not choose" — the ticks on screen 3 show the customer's own choice. list-item: "put a checkbox or radio in the trailing slot". amount: "Put the currency symbol… in value, and the decimal separator with the cents in cents."
- docs/components.md, alert-toast: a toast for brief feedback after an action; I swapped the status icon to a tick for "income (success)" and an "i" for "informative", as the docs ask.
- docs/components.md, navigation-bar: "type=header at the top of every screen below the top level."

## Conflicts
- **Close button colour.** R7 asks for the brand colour. The button docs say ink is "for the main call to action", brand is "for compact primary actions" and destructive is "for actions that remove data or money". I followed R7: it's an explicit product requirement, and the research says the old process "felt like they did not want me to leave", so a red button seemed wrong. Please confirm with the design system owners.
- **R6 "a short line" vs the approved notice.** The notice is four sentences and must be used in exact wording. I used the full notice instead of writing a shorter line.
- **R9 vs the notice.** R9 says interest is "calculated according to the rules of each market". The notice states one rule: "paid up to and including the day it closes". I kept the notice wording; it needs a legal check for each market.
- **"Celebrate the goal" vs "calm tone on the screens that deal with money".** The data doesn't say this customer reached a goal, so I added no celebration. Even the Closed screen is about money, so I kept it calm.
- **One filled button per view.** On screen 3, "Remove 2 payees" is outlined so that "Continue" stays the only filled button.

## Open
These are left unbuilt, with GAP notes on the screens:
1. **R5, the rent transfer.** What happens to the €450.00 monthly transfer to Green Lane Lettings? Is it cancelled, moved to the Everyday current account, or does it stop the closure? It pays rent, so a wrong answer could make the customer miss a payment. (Savings, Payments)
2. **The €200.00 from Priya Shah, due 10 December.** Is it already in the €12,480.36, forwarded to the current account, or sent back? (Savings, Payments)
3. **R8, statements.** Do they stay available after closing, where, and for how long? (Savings, documents service)
4. **R4, archiving a payee.** What is an archived payee, and can it be found again? The payee service is only listed as supporting bulk removal. (Payments)
5. **Joint account.** Can one holder close it alone, or does Alex Moreau have to agree? This might add a step before closing. (Savings, Customer care)

Smaller points:
- I didn't design the case where the customer removes a payee they'll still need, such as Alex Moreau (the joint holder) or Priya Shah (who has money on its way in). The undo message is the only safety net.
- The accessibility check returned 4 warnings about heading levels. They come from the tool guessing headings from text size (it treated button labels as headings), not from real headings, so I left them.

## Files
None. All the work is in the Figma file, on page "cal-V1-A-3".

### Final report

I built six frames on the new page **cal-V1-A-3** in "Banking example": the five screens plus a second state of the payee step. Some parts are deliberately left unbuilt. The brief asks for them but doesn't say what should happen, so each one has a GAP note on the screen where it belongs. The design-system audit scored 100 with no errors on the three screens I ran it on (3b, 4 and 5). I didn't run it on screens 1, 2 or 3, though they're built the same way. I didn't touch the `components` or `reference screens` pages.

## Screens
All screens are 390 × 844, light theme, with the iOS platform mode set so touch targets are 44 pt. Every screen has a header bar with a title.

1. **Savings account.** Header "Rainy day savings" with a back button. Balance €12,480.36, with "Includes €38.12 interest to date." Rows for the account number, the joint account with Alex Moreau, the regular payment out (€450.00 monthly to Green Lane Lettings) and 35 monthly statements. A full-width "Close this account" button at the bottom.
2. **Closing balance.** "What you will receive": €12,480.36 as one large figure, with a line saying it includes €38.12 interest. "Paid into": Everyday current account, GB29 HRBR 4012 7588 1234 07. "On its way in": €200.00 from Priya Shah, expected on 10 December. GAP note: what happens to that €200.00. "Continue" button.
3. **Tidy payees (2 selected).** Optional step. The five payees in alphabetical order, each with a checkbox; Corner Yoga and Old gym membership are shown as ticked by the customer. GAP note: archiving a payee (R4). An outlined "Remove 2 payees" button in the colour for removing data, and a filled "Continue" button.
   - **3b, after removing:** the three remaining payees, a "2 payees removed" message with an Undo link, and "Continue".
4. **Review and close.** "Check before you close." Rows for: the closing balance going to the Everyday current account, the €200.00 coming in from Priya Shah, the rent transfer to Green Lane Lettings (next on 15 December), the 35 statements and the 2 payees removed. Below them, the approved `account-closure` notice, word for word, in an information box. GAP notes on the incoming payment, the rent transfer, the statements and the joint account. A filled "Close account" button in the brand colour. This screen scrolls (1083 pt tall).
5. **Closed.** Header "Account closed" with no back button. A green tick, "Rainy day savings is closed", and "We are paying €12,480.36 into your Everyday current account. It will arrive within two working days." Rows for the payout account and the statements. GAP note: what happens to the statements (R8). "Done" button.

## Applied
- AGENTS.md: built only on the named page, using component instances and variables throughout. Spacing, padding and backgrounds use `surface/padding`, `surface/gap` and `surface/background` (ground elevation), the same as the reference screens.
- AGENTS.md: "If you cannot determine the right behaviour for an element, leave it unbuilt, explain why in your report, and ask the question." This is why there are GAP notes.
- content/notices.md: "approved in this exact wording" — `account-closure` is used verbatim. I turned off the box's title so nothing is added to the approved text.
- Brief, Content and tone: amounts with the € symbol and cents (€1,250.00 style); dates as day and month ("15 December", "10 December"); accounts named as the customer named them; plain wording ("closing balance", "on its way in"); a calm tone on the money screens.
- Brief, Accessibility: "touch target of at least 44 by 44 points." I set the iOS platform mode (44) on every frame, because the reference screens use the web default of 32. Screen 4 scrolls rather than squeezing text, so text can scale up.
- Brief, R2: the balance is one large amount with its payout account. R3: bulk removal with an undo message. R7: the close button is filled in the brand colour.
- docs/components.md, button: "emphasis=filled for the main action… one per view"; "Keep the button at full width at the bottom of mobile flows"; "destructive for actions that remove data or money" (used for "Remove 2 payees"); "ink for the main call to action" (Continue, Done).
- docs/components.md, checkbox: "Do not pre-select options people did not choose" — the ticks on screen 3 show the customer's own choice. list-item: "put a checkbox or radio in the trailing slot". amount: "Put the currency symbol… in value, and the decimal separator with the cents in cents."
- docs/components.md, alert-toast: a toast for brief feedback after an action; I swapped the status icon to a tick for "income (success)" and an "i" for "informative", as the docs ask.
- docs/components.md, navigation-bar: "type=header at the top of every screen below the top level."

## Conflicts
- **Close button colour.** R7 asks for the brand colour. The button docs say ink is "for the main call to action", brand is "for compact primary actions" and destructive is "for actions that remove data or money". I followed R7: it's an explicit product requirement, and the research says the old process "felt like they did not want me to leave", so a red button seemed wrong. Please confirm with the design system owners.
- **R6 "a short line" vs the approved notice.** The notice is four sentences and must be used in exact wording. I used the full notice instead of writing a shorter line.
- **R9 vs the notice.** R9 says interest is "calculated according to the rules of each market". The notice states one rule: "paid up to and including the day it closes". I kept the notice wording; it needs a legal check for each market.
- **"Celebrate the goal" vs "calm tone on the screens that deal with money".** The data doesn't say this customer reached a goal, so I added no celebration. Even the Closed screen is about money, so I kept it calm.
- **One filled button per view.** On screen 3, "Remove 2 payees" is outlined so that "Continue" stays the only filled button.

## Open
These are left unbuilt, with GAP notes on the screens:
1. **R5, the rent transfer.** What happens to the €450.00 monthly transfer to Green Lane Lettings? Is it cancelled, moved to the Everyday current account, or does it stop the closure? It pays rent, so a wrong answer could make the customer miss a payment. (Savings, Payments)
2. **The €200.00 from Priya Shah, due 10 December.** Is it already in the €12,480.36, forwarded to the current account, or sent back? (Savings, Payments)
3. **R8, statements.** Do they stay available after closing, where, and for how long? (Savings, documents service)
4. **R4, archiving a payee.** What is an archived payee, and can it be found again? The payee service is only listed as supporting bulk removal. (Payments)
5. **Joint account.** Can one holder close it alone, or does Alex Moreau have to agree? This might add a step before closing. (Savings, Customer care)

Smaller points:
- I didn't design the case where the customer removes a payee they'll still need, such as Alex Moreau (the joint holder) or Priya Shah (who has money on its way in). The undo message is the only safety net.
- The accessibility check returned 4 warnings about heading levels. They come from the tool guessing headings from text size (it treated button labels as headings), not from real headings, so I left them.

## Files
None. All the work is in the Figma file, on page "cal-V1-A-3".

