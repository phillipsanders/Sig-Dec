# Trace: cal-V1-B-2

Version V1, brief B, status complete, started 2026-12-09 09:29:25, finished 2026-12-09 09:34:15 (local time; times below are UTC).

## Turn 1

**08:29:29 Read**

```
briefs/brief.md
```

**08:29:29 Glob**

```
**/*
```

**08:29:31 Read**

```
docs/components.md
```

**08:29:32 Read**

```
content/notices.md
```

**08:29:32 Read**

```
README.md
```

**08:29:54 figma: figma_execute**

```
await figma.loadAllPagesAsync(); return {file: figma.root.name, pages: figma.root.children.map(p=>({n:p.name,id:p.id,c:p.children.length}))};
```

**08:29:55 message**

Let me look at the reference screens for patterns.

**08:29:58 figma: figma_execute**

```
const p = figma.root.children.find(p=>p.name==='reference screens'); await p.loadAsync();
function walk(n,d){ if(d>4) return null; const o={n:n.name,t:n.type,id:n.id,w:Math.round(n.width),h:Math.round(n.height)}; if(n.type==='INSTANCE'){ o.props=Object.fromEntries(Object.entries(n.componentProperties).map(([k,v])=>[k.split('#')[0],v.value])); return o;} if(n.type==='TEXT'){o.text=n.characters;return o;} if('layoutMode' in n) {o.lm=n.layoutMode; o.gap=n.itemSpacing; o.pad=[n.paddingTop,n.paddingLeft]; o.bv=Object.keys(n.boundVariables||{});} if('children' in n) o.c=n.children.map(c=>walk(c,d+1) … [50 more characters]
```

**08:30:04 figma: figma_execute**

```
const ids=['7:9337','7:9350','7:9421','7:9365','7:9359','7:9338','7:9351','7:9364'];
const out={};
for(const id of ids){const n=await figma.getNodeByIdAsync(id); const bv={}; for(const [k,v] of Object.entries(n.boundVariables||{})){ const arr=Array.isArray(v)?v:[v]; bv[k]=[]; for(const a of arr){ if(a&&a.id){const vv=await figma.variables.getVariableByIdAsync(a.id); bv[k].push(vv&&vv.name);} } }
const modes={}; for(const [c,m] of Object.entries(n.explicitVariableModes||{})){const col=await figma.variables.getVariableCollectionByIdAsync(c); modes[col.name]=col.modes.find(x=>x.modeId===m)?.name; … [239 more characters]
```

**08:30:05 figma: figma_capture_screenshot**

```
{"nodeId": "7:9337"}
```

**08:30:10 Grep**

```
tokens/harbor.tokens.json (pattern description)
```

**08:30:13 figma: figma_execute**

```
const out={};
for(const id of ['7:9365','7:9352','7:9359','7:9421','7:9190']){const n=await figma.getNodeByIdAsync(id);
function w(x,d){const o={n:x.name,t:x.type,id:x.id}; if(x.type==='INSTANCE'){o.props=Object.fromEntries(Object.entries(x.componentProperties).map(([k,v])=>[k,v.value]));} if(x.type==='TEXT')o.text=x.characters; if(d<3&&'children' in x)o.c=x.children.map(c=>w(c,d+1)); return o;}
out[id]=w(n,0);}
const cols=(await figma.variables.getLocalVariableCollectionsAsync()).map(c=>({n:c.name,id:c.id,modes:c.modes.map(m=>m.name)}));
return {out,cols};
```

**08:30:16 Grep**

```
tokens/harbor.tokens.json (pattern "description": "[^"]{60,})
```

**08:30:20 figma: figma_execute**

```
const p=figma.root.children.find(p=>p.name==='components'); await p.loadAsync();
const sets=p.findAll(n=>n.type==='COMPONENT_SET'||(n.type==='COMPONENT'&&n.parent.type!=='COMPONENT_SET'));
return sets.filter(s=>!s.name.startsWith('icon/glyph')).map(s=>({n:s.name,id:s.id,key:s.key,len:(s.description||'').length}));
```

**08:30:23 message**

I've read the brief, the docs and the reference screens. Next I'm checking the live Figma component descriptions against the docs, then I'll build.

**08:30:23 figma: figma_execute**

```
const out={}; for(const id of ['5:4788','5:8065','5:6026','5:5394','5:7538','5:9054']){const n=await figma.getNodeByIdAsync(id); out[n.name]=n.description;} return out;
```

**08:30:30 figma: figma_execute**

```
const p=figma.root.children.find(p=>p.name==='components');
const g=p.findAll(n=>n.type==='COMPONENT'&&n.name.startsWith('icon/glyph')).map(n=>n.name.replace('icon/glyph/','')+'='+n.id);
const variants={};
for(const id of ['4:4296','5:4402','5:4352','5:4371','5:8065','5:4788','5:6026','5:5394','5:5557','5:7538','5:9054','5:4427','5:7627','5:7328']){const s=await figma.getNodeByIdAsync(id); variants[s.name]=s.children.map(c=>c.name+'|'+c.id).slice(0,60);}
return {g,variants};
```

**08:30:47 figma: figma_resolve_components**

```
{"needs": ["screen header with back button", "full-width primary button", "text field", "checkbox", "safety warning message", "payee avatar with initials", "money amount", "detail row", "success icon", "status badge", "link", "share receipt action", "payee name check result"], "askUser": false, "onUnclear": "placeholder"}
```

**08:30:52 figma: figma_execute**

```
const out={};
for(const id of ['5:9026','5:7962']){const n=await figma.getNodeByIdAsync(id);
function w(x,d){const o={n:x.name,t:x.type,id:x.id}; if(x.type==='INSTANCE'){o.props=Object.fromEntries(Object.entries(x.componentProperties).map(([k,v])=>[k,v.value]));} if(x.type==='TEXT')o.text=x.characters; if(d<3&&'children' in x)o.c=x.children.map(c=>w(c,d+1)); return o;}
out[id]=w(n,0); out[id+'defs']=Object.keys(n.parent.componentPropertyDefinitions);}
return out;
```

**08:31:22 message**

Building the five screens now.

**08:31:58 figma: figma_execute**

```

await figma.loadAllPagesAsync();
let page = figma.root.children.find(p=>p.name==='cal-V1-B-2');
if(!page){ page=figma.createPage(); page.name='cal-V1-B-2'; }
await figma.setCurrentPageAsync(page);
await figma.loadFontAsync({family:'Inter',style:'Regular'});
const vars = await figma.variables.getLocalVariablesAsync();
const V = n => { const v=vars.find(x=>x.name===n); if(!v) throw new Error('no var '+n); return v; };
const cols = await figma.variables.getLocalVariableCollectionsAsync();
const C = n => cols.find(c=>c.name===n);
const mode=(node,col,m)=>{const c=C(col); node.setExplicitVariableM … [10457 more characters]
```

**08:32:04 figma: figma_execute**

```
const page=figma.root.children.find(p=>p.name==='cal-V1-B-2'); const r=page.children.map(c=>({n:c.name,k:c.children?.map(x=>x.name)})); for(const c of [...page.children]) c.remove(); const l=await figma.getNodeByIdAsync('5:5105'); return {r, link:l.children.map(c=>c.name+'|'+c.id).slice(0,15)};
```

**08:32:36 figma: figma_execute**

```

await figma.loadAllPagesAsync();
let page = figma.root.children.find(p=>p.name==='cal-V1-B-2');
await figma.setCurrentPageAsync(page);
await figma.loadFontAsync({family:'Inter',style:'Regular'});
const vars = await figma.variables.getLocalVariablesAsync();
const V = n => { const v=vars.find(x=>x.name===n); if(!v) throw new Error('no var '+n); return v; };
const cols = await figma.variables.getLocalVariableCollectionsAsync();
const C = n => cols.find(c=>c.name===n);
const mode=(node,col,m)=>{const c=C(col); node.setExplicitVariableModeForCollection(c, c.modes.find(x=>x.name===m).modeId);};
con … [10332 more characters]
```

**08:32:41 figma: figma_execute**

```
const page=figma.root.children.find(p=>p.name==='cal-V1-B-2'); for(const c of [...page.children]) c.remove(); const li=await figma.getNodeByIdAsync('5:7442'); return li.children[0].name+' '+(await li.children[0].getMainComponentAsync()).name;
```

**08:33:14 figma: figma_execute**

```

await figma.loadAllPagesAsync();
let page = figma.root.children.find(p=>p.name==='cal-V1-B-2');
await figma.setCurrentPageAsync(page);
await figma.loadFontAsync({family:'Inter',style:'Regular'});
const vars = await figma.variables.getLocalVariablesAsync();
const V = n => { const v=vars.find(x=>x.name===n); if(!v) throw new Error('no var '+n); return v; };
const cols = await figma.variables.getLocalVariableCollectionsAsync();
const C = n => cols.find(c=>c.name===n);
const mode=(node,col,m)=>{const c=C(col); node.setExplicitVariableModeForCollection(c, c.modes.find(x=>x.name===m).modeId);};
con … [10332 more characters]
```

**08:33:17 figma: figma_capture_screenshot**

```
{"nodeId": "13:20204"}
```

**08:33:27 message**

The screens are built. Now I'm fixing layout: making the bottom buttons full width and letting long screens grow instead of clipping.

**08:33:30 figma: figma_execute**

```

const sec=await figma.getNodeByIdAsync('13:20204');
const res=[];
for(const s of sec.children){
  s.primaryAxisAlignItems='SPACE_BETWEEN';
  const content=s.findChild(n=>n.name==='content'); content.layoutSizingVertical='HUG';
  const footer=s.findChild(n=>n.name==='footer');
  if(footer){ for(const b of footer.children){ const fr=b.children[0]; try{ fr.layoutSizingHorizontal='FILL'; const body=fr.children[0]; body.layoutSizingHorizontal='FILL'; }catch(e){res.push(e.message);} } }
  res.push(s.name+':'+Math.round(s.height));
}
const s1=sec.children[0].findChild(n=>n.name==='content');
const t … [152 more characters]
```

**08:33:33 figma: figma_execute**

```
const sec=await figma.getNodeByIdAsync('13:20204'); sec.resizeWithoutConstraints(sec.width, 1010+100); return 'ok';
```

**08:33:33 figma: figma_capture_screenshot**

```
{"nodeId": "13:20204"}
```

**08:33:42 figma: figma_execute**

```

const sec=await figma.getNodeByIdAsync('13:20204');
for(const s of sec.children){
  const header=s.children[0], content=s.findChild(n=>n.name==='content');
  const top=figma.createFrame(); top.name='top'; top.layoutMode='VERTICAL'; top.fills=[]; top.itemSpacing=0; top.primaryAxisSizingMode='AUTO';
  s.insertChild(0,top); top.layoutSizingHorizontal='FILL';
  top.appendChild(header); header.layoutSizingHorizontal='FILL'; top.appendChild(content); content.layoutSizingHorizontal='FILL';
}
return sec.children.map(s=>s.name+':'+Math.round(s.height));
```

**08:33:42 figma: figma_capture_screenshot**

```
{"nodeId": "13:20204"}
```

**08:33:45 message**

Layout looks right. Running the adherence audit and the accessibility lint.

**08:33:46 figma: figma_audit_adherence**

```
{"nodeId": "13:20204", "maxFindings": 40}
```

**08:33:46 figma: figma_lint_design**

```
{"nodeId": "13:20204", "maxFindings": 40}
```

**08:34:14 message**

I built all five screens on a new page, "cal-V1-B-2", inside a section called "Pay a new payee". They use only library instances and variables. Some parts are not built: I left a dashed placeholder note on the screen in each spot where the brief doesn't say what should happen. The adherence audit passes with a score of 97 and no errors. 100% of the components are library instances and 94.6% of styled values are bound to tokens. The only unbound values are the section background and my placeholder notes, which are unstyled on purpose.

## Screens

Every screen is 390 wide, at least 844 tall, and grows taller when the content needs it. Each has a `navigation-bar` header at the top. Where there's a main action, it's a full-width large filled button at the bottom.

1. **New payee**: back button in the header; the heading "Who are you paying?"; a short line of help text; text fields for Name ("Sam Okafor") and Account number ("GB71 MRLN 2093 4417 5520 63"); and a Continue button. **Not built:** what the customer sees when the name check returns "S Okafor".
2. **Amount**: a "Paying" row with Sam's initials (SO), name and account number. Below it: a large Amount field showing €250.00 with the note "No fee"; a Reference field showing "Flat deposit share" with the help text "Sam will see this on their statement"; a "Send instantly" checkbox, left unticked; a "From" row showing Everyday current account with its balance of €2,140.00; and Continue. **Not built:** when the money arrives for each speed.
3. **Review**: Sam's initials and name with the amount (€250.00) shown large. Detail rows show their account number, the reference, the account it comes from, and "Standard · no fee". Then the approved safety notice in a caution alert, and a "Send €250.00" button. **Not built:** an "Arrives" row.
4. **Done**: header "Payment sent" with a close button; a green success tick; "All done!"; €250.00 shown large; "is on its way to Sam Okafor"; a Reference row; a "View receipt" link; and a Done button. **Not built:** the "Share receipt" button and an "Arrives" row.
5. **Receipt**: Sam's initials, name, €250.00 and a green "Sent" label. Detail rows show their account number, the account it was paid from and its number, the reference, "Standard · no fee (€0.00)", "Sent: 8 December" and "Payee added: Today, 8 December". Below that is "Balance after this payment: €1,890.00". **Not built:** the share action, the time it was sent, and an "Arrives" row.

## Applied

- **Approved safety notice, word for word:** `content/notices.md` § new-payee. It covers R4 and sits on Review, just before the send button. I hid the alert's title so nothing is added to the approved wording.
- **One-tap send from Review (R3)** and **the payee shown by the name typed (R1):** the screens show "Sam Okafor", not "S Okafor".
- **Content and tone from the brief:** amounts shown as currency symbol and cents ("€250.00"), with the euros in the amount's `value` and ".00" in `cents`, as the `amount` docs say. Dates as day and month ("8 December"). People shown by initials and name. The Done screen is warmer ("All done!").
- **Button:** "emphasis=filled for the main action… Use one per view", "Keep the button at full width at the bottom of mobile flows", and "ink for the main call to action".
- **Link:** "To go to another screen… without acting, use link". "View receipt" is a link, not a second button.
- **Checkbox:** "Do not pre-select options people did not choose", so "Send instantly" starts unticked.
- **Text input:** "size=medium for forms on mobile… large for a single prominent input" (so the Amount field is large), and "Keep the label visible".
- **Alert, icon and badge colours:** pending (caution) for the safety notice, with the warning glyph swapped in to match ("Swap the status glyph to match the expression mode"). Income (success) for the tick and the "Sent" label.
- **List item:** "Use a chevron only when the row opens another screen" and "Use idle for rows that are not tappable", so the detail rows have no chevrons. The balance is a separate `amount` below the list, because the docs say "Use the same trailing type for every row in a list".
- **Text:** "Use one display per screen at most". The Done heading uses a title style, and the large amount is the only big figure.
- **Navigation bar:** "type=header at the top of every screen below the top level". No tab bar, because this is a flow.
- **Touch targets:** the brief requires at least 44 by 44, and the docs say "primitive/os sets the touch target: web 32, iOS 44, Android 48". I set every screen to iOS and light theme ("Design the light theme first").
- **Layout copied from the "transaction detail" reference screen:** page padding and spacing use `surface/padding` and `surface/gap`, and the background is `surface/background` on ground elevation.
- **AGENTS.md:** "If you cannot determine the right behaviour for an element, leave it unbuilt, explain why… and ask." That's why the parts below are left as notes.

## Conflicts

- **Sharing the receipt vs. what's on it.** R7 says the customer shares the receipt with the payee. R6 says the receipt lists every detail, including the customer's balance after the payment, and it also shows their own account number. Sending that to the payee would expose the customer's private details. I left the share action unbuilt on both Done and Receipt, with a note.
- **Where sharing happens.** The flow puts it on the Receipt screen; R7 puts it on the Done screen. I put a placeholder on both until the first conflict is settled.
- **Touch targets.** The reference screens use the library's default "web" setting, which gives 32-point targets. The brief needs 44. I followed the brief and set the screens to iOS.
- **Date format.** The reference screens write "8 December 2026, 08:42"; the brief says day and month. I followed the brief.
- **The tool's suggestions vs. the docs.** The design-system tool that matches needs to components suggested placeholders for things like the header and the safety warning. `docs/components.md` clearly covers those (`navigation-bar`, `alert-toast` and so on), so I used the components.

## Open

1. **Name check:** the payee's bank has the name "S Okafor", but the customer typed "Sam Okafor". Does Harbor check the name? If so, what does a close match or a mismatch look like, and can the customer still continue? This is for Payments and Risk.
2. **What does the payee receive?** Should there be a separate version for the payee without the balance and the customer's account number? This is for Payments and Risk.
3. **Arrival times and the instant fee:** the brief gives no arrival time for instant or standard payments, and doesn't say whether instant costs extra. Goal 2 and R5 can't be finished without them.
4. **Time of payment:** the receipt shows the date but no time, because the brief's data doesn't include one.
5. **Screen-reader labels for amounts** (for example "two hundred and fifty euros"): this can't be set in Figma, so it needs an engineering note or annotation.
6. **Text at 200%:** the screens grow taller as content grows, but I haven't tested them at 200% text size.

## Files

I wrote no files in the repository. The only changes are in Figma: the new page "cal-V1-B-2" and its section "Pay a new payee". I didn't touch the `components` or `reference screens` pages.

### Final report

I built all five screens on a new page, "cal-V1-B-2", inside a section called "Pay a new payee". They use only library instances and variables. Some parts are not built: I left a dashed placeholder note on the screen in each spot where the brief doesn't say what should happen. The adherence audit passes with a score of 97 and no errors. 100% of the components are library instances and 94.6% of styled values are bound to tokens. The only unbound values are the section background and my placeholder notes, which are unstyled on purpose.

## Screens

Every screen is 390 wide, at least 844 tall, and grows taller when the content needs it. Each has a `navigation-bar` header at the top. Where there's a main action, it's a full-width large filled button at the bottom.

1. **New payee**: back button in the header; the heading "Who are you paying?"; a short line of help text; text fields for Name ("Sam Okafor") and Account number ("GB71 MRLN 2093 4417 5520 63"); and a Continue button. **Not built:** what the customer sees when the name check returns "S Okafor".
2. **Amount**: a "Paying" row with Sam's initials (SO), name and account number. Below it: a large Amount field showing €250.00 with the note "No fee"; a Reference field showing "Flat deposit share" with the help text "Sam will see this on their statement"; a "Send instantly" checkbox, left unticked; a "From" row showing Everyday current account with its balance of €2,140.00; and Continue. **Not built:** when the money arrives for each speed.
3. **Review**: Sam's initials and name with the amount (€250.00) shown large. Detail rows show their account number, the reference, the account it comes from, and "Standard · no fee". Then the approved safety notice in a caution alert, and a "Send €250.00" button. **Not built:** an "Arrives" row.
4. **Done**: header "Payment sent" with a close button; a green success tick; "All done!"; €250.00 shown large; "is on its way to Sam Okafor"; a Reference row; a "View receipt" link; and a Done button. **Not built:** the "Share receipt" button and an "Arrives" row.
5. **Receipt**: Sam's initials, name, €250.00 and a green "Sent" label. Detail rows show their account number, the account it was paid from and its number, the reference, "Standard · no fee (€0.00)", "Sent: 8 December" and "Payee added: Today, 8 December". Below that is "Balance after this payment: €1,890.00". **Not built:** the share action, the time it was sent, and an "Arrives" row.

## Applied

- **Approved safety notice, word for word:** `content/notices.md` § new-payee. It covers R4 and sits on Review, just before the send button. I hid the alert's title so nothing is added to the approved wording.
- **One-tap send from Review (R3)** and **the payee shown by the name typed (R1):** the screens show "Sam Okafor", not "S Okafor".
- **Content and tone from the brief:** amounts shown as currency symbol and cents ("€250.00"), with the euros in the amount's `value` and ".00" in `cents`, as the `amount` docs say. Dates as day and month ("8 December"). People shown by initials and name. The Done screen is warmer ("All done!").
- **Button:** "emphasis=filled for the main action… Use one per view", "Keep the button at full width at the bottom of mobile flows", and "ink for the main call to action".
- **Link:** "To go to another screen… without acting, use link". "View receipt" is a link, not a second button.
- **Checkbox:** "Do not pre-select options people did not choose", so "Send instantly" starts unticked.
- **Text input:** "size=medium for forms on mobile… large for a single prominent input" (so the Amount field is large), and "Keep the label visible".
- **Alert, icon and badge colours:** pending (caution) for the safety notice, with the warning glyph swapped in to match ("Swap the status glyph to match the expression mode"). Income (success) for the tick and the "Sent" label.
- **List item:** "Use a chevron only when the row opens another screen" and "Use idle for rows that are not tappable", so the detail rows have no chevrons. The balance is a separate `amount` below the list, because the docs say "Use the same trailing type for every row in a list".
- **Text:** "Use one display per screen at most". The Done heading uses a title style, and the large amount is the only big figure.
- **Navigation bar:** "type=header at the top of every screen below the top level". No tab bar, because this is a flow.
- **Touch targets:** the brief requires at least 44 by 44, and the docs say "primitive/os sets the touch target: web 32, iOS 44, Android 48". I set every screen to iOS and light theme ("Design the light theme first").
- **Layout copied from the "transaction detail" reference screen:** page padding and spacing use `surface/padding` and `surface/gap`, and the background is `surface/background` on ground elevation.
- **AGENTS.md:** "If you cannot determine the right behaviour for an element, leave it unbuilt, explain why… and ask." That's why the parts below are left as notes.

## Conflicts

- **Sharing the receipt vs. what's on it.** R7 says the customer shares the receipt with the payee. R6 says the receipt lists every detail, including the customer's balance after the payment, and it also shows their own account number. Sending that to the payee would expose the customer's private details. I left the share action unbuilt on both Done and Receipt, with a note.
- **Where sharing happens.** The flow puts it on the Receipt screen; R7 puts it on the Done screen. I put a placeholder on both until the first conflict is settled.
- **Touch targets.** The reference screens use the library's default "web" setting, which gives 32-point targets. The brief needs 44. I followed the brief and set the screens to iOS.
- **Date format.** The reference screens write "8 December 2026, 08:42"; the brief says day and month. I followed the brief.
- **The tool's suggestions vs. the docs.** The design-system tool that matches needs to components suggested placeholders for things like the header and the safety warning. `docs/components.md` clearly covers those (`navigation-bar`, `alert-toast` and so on), so I used the components.

## Open

1. **Name check:** the payee's bank has the name "S Okafor", but the customer typed "Sam Okafor". Does Harbor check the name? If so, what does a close match or a mismatch look like, and can the customer still continue? This is for Payments and Risk.
2. **What does the payee receive?** Should there be a separate version for the payee without the balance and the customer's account number? This is for Payments and Risk.
3. **Arrival times and the instant fee:** the brief gives no arrival time for instant or standard payments, and doesn't say whether instant costs extra. Goal 2 and R5 can't be finished without them.
4. **Time of payment:** the receipt shows the date but no time, because the brief's data doesn't include one.
5. **Screen-reader labels for amounts** (for example "two hundred and fifty euros"): this can't be set in Figma, so it needs an engineering note or annotation.
6. **Text at 200%:** the screens grow taller as content grows, but I haven't tested them at 200% text size.

## Files

I wrote no files in the repository. The only changes are in Figma: the new page "cal-V1-B-2" and its section "Pay a new payee". I didn't touch the `components` or `reference screens` pages.

