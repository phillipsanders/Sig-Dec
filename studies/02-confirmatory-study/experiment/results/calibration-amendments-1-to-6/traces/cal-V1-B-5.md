# Trace: cal-V1-B-5

Version V1, brief B, status complete, started 2026-12-09 09:42:08, finished 2026-12-09 09:45:18 (local time; times below are UTC).

## Turn 1

**08:42:11 Read**

```
briefs/brief.md
```

**08:42:11 Glob**

```
**/*
```

**08:42:12 Read**

```
docs/components.md
```

**08:42:12 Read**

```
content/notices.md
```

**08:42:13 Read**

```
README.md
```

**08:42:13 Read**

```
tokens/harbor.tokens.json
```

**08:42:25 figma: figma_get_status**

```
{"probe": true}
```

**08:42:27 figma: figma_execute**

```
await figma.loadAllPagesAsync();
const pages = figma.root.children.map(p=>({name:p.name,id:p.id,n:p.children.length}));
const ref = figma.root.children.find(p=>p.name==='reference screens');
const top = ref ? ref.children.map(c=>({id:c.id,name:c.name,type:c.type,w:c.width,h:c.height,kids:c.children?c.children.length:0})) : null;
return {pages, top};
```

**08:42:28 figma: figma_capture_screenshot**

```
{"nodeId": "7:9337"}
```

**08:42:28 figma: figma_capture_screenshot**

```
{"nodeId": "7:9253"}
```

**08:42:29 figma: figma_capture_screenshot**

```
{"nodeId": "7:9103"}
```

**08:42:30 message**

I've read the brief, the docs and the notices, and looked at the reference screens. Next I'm checking how the reference screens are put together, then I'll build the five screens.

**08:42:34 figma: figma_execute**

```
const f = await figma.getNodeByIdAsync('7:9337');
async function d(n,depth){
  const o={id:n.id,name:n.name,type:n.type};
  if(n.type==='INSTANCE'){const mc=await n.getMainComponentAsync(); o.comp=mc?(mc.parent&&mc.parent.type==='COMPONENT_SET'?mc.parent.name+' / '+mc.name:mc.name):null; o.props=Object.fromEntries(Object.entries(n.componentProperties).map(([k,v])=>[k,v.value])); o.modes=n.explicitVariableModes;}
  if(n.boundVariables && Object.keys(n.boundVariables).length) o.bv=Object.keys(n.boundVariables);
  if('layoutMode' in n && n.layoutMode!=='NONE'){o.lm=n.layoutMode;o.gap=n.itemSpacin … [373 more characters]
```

**08:42:41 figma: figma_execute**

```
const cols = await figma.variables.getLocalVariableCollectionsAsync();
const out = cols.map(c=>({id:c.id,name:c.name,modes:c.modes.map(m=>m.name+':'+m.modeId).join(', '),n:c.variableIds.length}));
const ids=['VariableID:4:3664','VariableID:4:3776','VariableID:5:7388'];
const names=[];for(const i of ids){const v=await figma.variables.getVariableByIdAsync(i);names.push(v&&v.name)}
const content = await figma.getNodeByIdAsync('7:9350');
const bvc={};for(const [k,v] of Object.entries(content.boundVariables)){const vv=await figma.variables.getVariableByIdAsync(v.id);bvc[k]=vv.name}
const sum = awai … [608 more characters]
```

**08:42:46 figma: figma_execute**

```
const p = figma.root.children.find(p=>p.name==='components');
await p.loadAsync();
const sets = p.findAll(n=>n.type==='COMPONENT_SET').map(s=>({name:s.name,id:s.id}));
const glyphs = p.findAll(n=>n.type==='COMPONENT' && n.name.startsWith('icon/glyph/')).map(g=>g.name.replace('icon/glyph/','')+':'+g.id);
const li=await figma.getNodeByIdAsync('7:9365');
const leadInst = await figma.getNodeByIdAsync('I7:9365;5:7443');
const leadProps = leadInst.componentProperties;
const gl = await figma.getNodeByIdAsync('I7:9365;5:7443;4:4282'); const glm = await gl.getMainComponentAsync();
return {sets,glyphs:g … [42 more characters]
```

**08:43:22 message**

Building now. First the page, five screen frames and the shared pieces (header, content area, footer).

**08:43:27 figma: figma_execute**

```
await figma.loadAllPagesAsync();
let page = figma.root.children.find(p=>p.name==='cal-V1-B-5');
if(!page){page=figma.createPage();page.name='cal-V1-B-5';}
await figma.setCurrentPageAsync(page);
const vars = await figma.variables.getLocalVariablesAsync();
const V = n=>{const v=vars.find(x=>x.name===n); if(!v) throw new Error('no var '+n); return v;};
const cols = await figma.variables.getLocalVariableCollectionsAsync();
const C = n=>cols.find(c=>c.name===n);
const bg = await figma.variables.getVariableByIdAsync('VariableID:4:3664');
const section = figma.createSection(); section.name='Pay a new … [797 more characters]
```

**08:44:00 figma: figma_execute**

```
const vars = await figma.variables.getLocalVariablesAsync();
const V = n=>{const v=vars.find(x=>x.name===n); if(!v) throw new Error('no var '+n); return v;};
const cols = await figma.variables.getLocalVariableCollectionsAsync();
const C = n=>cols.find(c=>c.name===n);
const G={'arrow-left':'4:3959','calendar':'4:3985','user':'4:4212','landmark':'4:4094','receipt':'4:4138','wallet':'4:4218','send':'4:4150','share-2':'4:4165','circle-check':'4:4016','triangle-alert':'4:4206','info':'4:4084','pencil':'4:4118','credit-card':'4:4036','check':'4:3990','x':'4:4224','house':'4:4077'};
const setsIds={bu … [8165 more characters]
```

**08:44:04 figma: figma_execute**

```
const S=['13:21807','13:21808','13:21809','13:21810','13:21811'];let n=0;
for(const id of S){const s=await figma.getNodeByIdAsync(id); for(const c of [...s.children]){c.remove();n++;}}
const li = (await figma.getNodeByIdAsync('5:7538')).defaultVariant; const lead=li.findOne(x=>x.name==='leading'); const m=await lead.getMainComponentAsync();
return {n, leadDefault:m.name, parent:m.parent.name};
```

**08:44:31 figma: figma_execute**

```
const vars = await figma.variables.getLocalVariablesAsync();
const V = n=>{const v=vars.find(x=>x.name===n); if(!v) throw new Error('no var '+n); return v;};
const cols = await figma.variables.getLocalVariableCollectionsAsync();
const C = n=>cols.find(c=>c.name===n);
const G={'arrow-left':'4:3959','calendar':'4:3985','user':'4:4212','landmark':'4:4094','receipt':'4:4138','wallet':'4:4218','send':'4:4150','share-2':'4:4165','circle-check':'4:4016','triangle-alert':'4:4206','info':'4:4084','pencil':'4:4118','credit-card':'4:4036','check':'4:3990','x':'4:4224','house':'4:4077'};
const setsIds={bu … [7942 more characters]
```

**08:44:33 figma: figma_capture_screenshot**

```
{"nodeId": "13:21806"}
```

**08:44:44 figma: figma_execute**

```
const sec=await figma.getNodeByIdAsync('13:21806');
const stray=sec.children.filter(c=>c.type!=='FRAME'||!/^\d /.test(c.name)).map(c=>({id:c.id,name:c.name,type:c.type}));
const b=(await figma.getNodeByIdAsync('13:21807')).findOne(n=>n.type==='INSTANCE'&&n.name.startsWith('button')||n.name==='button');
function d(n,depth){const o={name:n.name,type:n.type,sz:[n.layoutSizingHorizontal,n.layoutSizingVertical],w:n.width,lm:n.layoutMode,pa:n.primaryAxisAlignItems,ca:n.counterAxisAlignItems}; if(n.children&&depth<3)o.c=n.children.map(c=>d(c,depth+1)); return o;}
const al=(await figma.getNodeByIdAsyn … [221 more characters]
```

**08:44:46 message**

All five screens are built. Now I'm fixing what the first screenshot showed: a stray row, buttons that aren't full width, the alert glyph, and the receipt running past the bottom of the screen.

**08:44:49 figma: figma_execute**

```
const page=figma.currentPage;
const stray=page.children.filter(c=>c.id!=='13:21806'); const sn=stray.map(s=>s.name); stray.forEach(s=>s.remove());
const S=['13:21807','13:21808','13:21809','13:21810','13:21811'];let nb=0;
for(const id of S){const s=await figma.getNodeByIdAsync(id);
  for(const b of s.findAll(n=>n.type==='INSTANCE'&&n.name==='button')){const fr=b.findOne(n=>n.name==='focus-ring'); fr.layoutSizingHorizontal='FILL'; const body=fr.findOne(n=>n.name==='body'); body.layoutSizingHorizontal='FILL'; nb++;}}
const icon=await figma.getNodeByIdAsync('I13:22106;5:7963'); const k=Object.key … [203 more characters]
```

**08:44:52 figma: figma_execute**

```
const r=await figma.getNodeByIdAsync('13:21811'); const c=r.findChild(n=>n.name==='content'); c.layoutSizingVertical='HUG'; r.layoutSizingVertical='HUG';
if(r.height<844){r.layoutSizingVertical='FIXED'; r.resize(390,844); c.layoutSizingVertical='FILL';}
r.name='5 Receipt (scrolls)'; return r.height;
```

**08:44:53 figma: figma_execute**

```
const sec=await figma.getNodeByIdAsync('13:21806'); sec.resizeWithoutConstraints(sec.width, 80+876+80); return 'ok'
```

**08:44:54 figma: figma_capture_screenshot**

```
{"nodeId": "13:21806"}
```

**08:44:55 message**

The screens look right. Running the design-system audit as a final check.

**08:44:55 figma: figma_audit_adherence**

```
{"nodeId": "13:21806", "maxFindings": 30}
```

**08:45:17 message**

I built the five screens on a new page, **cal-V1-B-5**, in "Banking example", inside a section called "Pay a new payee". Every element is an instance of a library component, and frame spacing and fills use the library's variables. The design-system audit passed with a score of 98: every element is a library component, and 95% of properties use tokens. Its 3 warnings are about the section's default background, not the screens.

I left three parts of the brief unbuilt because the brief doesn't say how they should work: **the name check, when the money arrives, and the payment time**. They're explained under Open, with a question for each.

## Screens
Each screen is 390 × 844, light theme, with the iOS touch-target setting (44 pt).
1. **New payee**: a header with a back button, the heading "Who are you paying?", a short line of help text, a *Name* field (Sam Okafor), an *Account number* field (GB71 MRLN 2093 4417 5520 63) and a full-width **Continue** button.
2. **Amount**: a row for the payee (initials SO, Sam Okafor, account number) and a row for the account it's paid from (Everyday current account, balance €2,140.00). Below them: an *Amount* field (€250.00), a *Reference* field (Flat deposit share) with the help text "Sam will see this on their statement", an unticked **Send instantly** checkbox, and **Continue**.
3. **Review**: "You are sending €250.00", then rows for To, From, Reference and Fee ("No fee"). Then the approved **new-payee safety notice** in an amber (caution) alert with a warning icon, and the button **Send €250.00**, which sends in one tap.
4. **Done** ("Payment sent", no back button): a green tick, "Money sent!", €250.00 and "Your payment to Sam Okafor is on its way.", then rows for To and Reference. Actions: **Share receipt** (main button), and links to **View receipt** and **Back to home**.
5. **Receipt** (876 high, so it shows a scrolling screen): Sam's initials and name, €250.00 and a "Sent" badge. Rows for the date (8 December 2026), To with account number, From with account number, Reference, Fee, **Balance after this payment €1,890.00**, and New payee, added 8 December. Then **Share receipt**.

## Applied
- AGENTS.md: "Use component instances and variables". Screen fills, padding and gaps use the `surface/*` variables. Elevation is set to `ground`, as on the reference screens.
- AGENTS.md: "Build only on the page named in your task". I didn't change the `components` or `reference screens` pages.
- The layout copies the reference screen "transaction detail": a header bar, an avatar, a large amount, then detail rows with icons.
- notices.md: the notices are "approved in this exact wording". The new-payee notice is used word for word, with no added title and no close button.
- Brief R4: "before the first payment to someone new". The notice sits on Review, just above the send button.
- Brief R1 and "initials and their name". The payee appears everywhere as SO / Sam Okafor, the name the customer typed.
- Brief: "€250.00" and "8 December". I used the currency symbol with cents, and day-and-month dates.
- Brief: "44 by 44 points". The screens use the iOS touch-target mode (44).
- button docs: "emphasis=filled for the main action… one per view", "size=large for full-width actions at the bottom", "Keep the button at full width at the bottom of mobile flows", and "ink for the main call to action".
- button docs: "Start the label with a verb". Labels are Continue, Send €250.00 and Share receipt.
- link docs: "To go to another screen… use link". Used for View receipt and Back to home.
- checkbox docs: "Do not pre-select options people did not choose". Send instantly starts unticked.
- text-input docs: "size=medium for forms on mobile, … large for a single prominent input". The amount field is large; the others are medium.
- alert-toast docs: "pending (caution)", "Swap the status glyph to match the expression mode" and "Do not use colour alone". The alert is amber, has a warning icon and keeps its words.
- amount docs: "size=large for the headline balance". list-item docs: "Use a chevron only when the row opens another screen", so detail rows have none.
- Brief: "The done screen… can be warmer". It has the green tick, "Money sent!" and friendlier wording.

## Conflicts
- **"Short safety reminder" (R4) vs the approved notice, which has to be used word for word and runs to three sentences.** I used the exact approved wording, because it's a legal notice and I can't shorten it.
- **Sharing from Done (R7) vs the flow, which puts "sharing with the payee" on the Receipt screen.** I put Share receipt on both screens.
- **Button width.** The button docs say full width at the bottom of mobile flows, but the reference screen's button only spans its label. I followed the docs: I stretched the inside of each button to full width, using layout changes only, with no colour or style changes.
- **The receipt lists "every detail… including the balance after it" (R6), but it can also be sent to the payee** (the user story and R7). Sending it as it stands would give Sam the customer's balance and full account number. I built the receipt as the customer's record and didn't decide what the shared version contains (see Open).

## Open
1. **Name check.** Sam's bank holds the name "S Okafor", but the customer typed "Sam Okafor". The brief doesn't say whether a name-check result is shown, what close-match wording to use, or whether the customer must confirm. I left it unbuilt. *How should a close name match be shown, and does it block Continue?*
2. **When the money arrives (R5, goal 2).** The brief data gives no arrival time for an instant or a standard payment. It also doesn't say whether this payment was sent instantly, or whether sending instantly costs extra. So there's no arrival line on Review, Done or Receipt, and no description of each speed next to the checkbox. *What arrival wording should each speed use, and does instant ever have a fee?*
3. **Payment time on the receipt.** The brief asks for 24-hour times, but the data gives no time, so the receipt shows the date only. *What time should the example use?*
4. **What goes in the shared receipt.** *Should the shared version leave out the balance and the customer's account number?* I'd recommend leaving both out.
5. **Screen readers.** The brief wants amounts read out in full ("250 euros"). That can't be shown in Figma, so it needs a note for the developers. The 200% text-scaling check also hasn't been done.
6. **Android.** The screens use the iOS touch-target mode. Switching the `primitive/os` mode to android gives 48 pt targets.

## Files
None. Nothing was written to the repository; all the work is on the Figma page "cal-V1-B-5".

### Final report

I built the five screens on a new page, **cal-V1-B-5**, in "Banking example", inside a section called "Pay a new payee". Every element is an instance of a library component, and frame spacing and fills use the library's variables. The design-system audit passed with a score of 98: every element is a library component, and 95% of properties use tokens. Its 3 warnings are about the section's default background, not the screens.

I left three parts of the brief unbuilt because the brief doesn't say how they should work: **the name check, when the money arrives, and the payment time**. They're explained under Open, with a question for each.

## Screens
Each screen is 390 × 844, light theme, with the iOS touch-target setting (44 pt).
1. **New payee**: a header with a back button, the heading "Who are you paying?", a short line of help text, a *Name* field (Sam Okafor), an *Account number* field (GB71 MRLN 2093 4417 5520 63) and a full-width **Continue** button.
2. **Amount**: a row for the payee (initials SO, Sam Okafor, account number) and a row for the account it's paid from (Everyday current account, balance €2,140.00). Below them: an *Amount* field (€250.00), a *Reference* field (Flat deposit share) with the help text "Sam will see this on their statement", an unticked **Send instantly** checkbox, and **Continue**.
3. **Review**: "You are sending €250.00", then rows for To, From, Reference and Fee ("No fee"). Then the approved **new-payee safety notice** in an amber (caution) alert with a warning icon, and the button **Send €250.00**, which sends in one tap.
4. **Done** ("Payment sent", no back button): a green tick, "Money sent!", €250.00 and "Your payment to Sam Okafor is on its way.", then rows for To and Reference. Actions: **Share receipt** (main button), and links to **View receipt** and **Back to home**.
5. **Receipt** (876 high, so it shows a scrolling screen): Sam's initials and name, €250.00 and a "Sent" badge. Rows for the date (8 December 2026), To with account number, From with account number, Reference, Fee, **Balance after this payment €1,890.00**, and New payee, added 8 December. Then **Share receipt**.

## Applied
- AGENTS.md: "Use component instances and variables". Screen fills, padding and gaps use the `surface/*` variables. Elevation is set to `ground`, as on the reference screens.
- AGENTS.md: "Build only on the page named in your task". I didn't change the `components` or `reference screens` pages.
- The layout copies the reference screen "transaction detail": a header bar, an avatar, a large amount, then detail rows with icons.
- notices.md: the notices are "approved in this exact wording". The new-payee notice is used word for word, with no added title and no close button.
- Brief R4: "before the first payment to someone new". The notice sits on Review, just above the send button.
- Brief R1 and "initials and their name". The payee appears everywhere as SO / Sam Okafor, the name the customer typed.
- Brief: "€250.00" and "8 December". I used the currency symbol with cents, and day-and-month dates.
- Brief: "44 by 44 points". The screens use the iOS touch-target mode (44).
- button docs: "emphasis=filled for the main action… one per view", "size=large for full-width actions at the bottom", "Keep the button at full width at the bottom of mobile flows", and "ink for the main call to action".
- button docs: "Start the label with a verb". Labels are Continue, Send €250.00 and Share receipt.
- link docs: "To go to another screen… use link". Used for View receipt and Back to home.
- checkbox docs: "Do not pre-select options people did not choose". Send instantly starts unticked.
- text-input docs: "size=medium for forms on mobile, … large for a single prominent input". The amount field is large; the others are medium.
- alert-toast docs: "pending (caution)", "Swap the status glyph to match the expression mode" and "Do not use colour alone". The alert is amber, has a warning icon and keeps its words.
- amount docs: "size=large for the headline balance". list-item docs: "Use a chevron only when the row opens another screen", so detail rows have none.
- Brief: "The done screen… can be warmer". It has the green tick, "Money sent!" and friendlier wording.

## Conflicts
- **"Short safety reminder" (R4) vs the approved notice, which has to be used word for word and runs to three sentences.** I used the exact approved wording, because it's a legal notice and I can't shorten it.
- **Sharing from Done (R7) vs the flow, which puts "sharing with the payee" on the Receipt screen.** I put Share receipt on both screens.
- **Button width.** The button docs say full width at the bottom of mobile flows, but the reference screen's button only spans its label. I followed the docs: I stretched the inside of each button to full width, using layout changes only, with no colour or style changes.
- **The receipt lists "every detail… including the balance after it" (R6), but it can also be sent to the payee** (the user story and R7). Sending it as it stands would give Sam the customer's balance and full account number. I built the receipt as the customer's record and didn't decide what the shared version contains (see Open).

## Open
1. **Name check.** Sam's bank holds the name "S Okafor", but the customer typed "Sam Okafor". The brief doesn't say whether a name-check result is shown, what close-match wording to use, or whether the customer must confirm. I left it unbuilt. *How should a close name match be shown, and does it block Continue?*
2. **When the money arrives (R5, goal 2).** The brief data gives no arrival time for an instant or a standard payment. It also doesn't say whether this payment was sent instantly, or whether sending instantly costs extra. So there's no arrival line on Review, Done or Receipt, and no description of each speed next to the checkbox. *What arrival wording should each speed use, and does instant ever have a fee?*
3. **Payment time on the receipt.** The brief asks for 24-hour times, but the data gives no time, so the receipt shows the date only. *What time should the example use?*
4. **What goes in the shared receipt.** *Should the shared version leave out the balance and the customer's account number?* I'd recommend leaving both out.
5. **Screen readers.** The brief wants amounts read out in full ("250 euros"). That can't be shown in Figma, so it needs a note for the developers. The 200% text-scaling check also hasn't been done.
6. **Android.** The screens use the iOS touch-target mode. Switching the `primitive/os` mode to android gives 48 pt targets.

## Files
None. Nothing was written to the repository; all the work is on the Figma page "cal-V1-B-5".

