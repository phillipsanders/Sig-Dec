# Trace: cal-V1-A-2

Version V1, brief A, status complete, started 2026-12-09 21:08:28, finished 2026-12-09 21:13:20 (local time; times below are UTC).

## Turn 1

**20:08:30 reasoning (summary)**

> I'm going to start by reading through the brief and the docs to get oriented.

**20:08:30 Read**

```
briefs/brief.md
```

**20:08:30 Glob**

```
**/*
```

**20:08:32 Read**

```
docs/components.md
```

**20:08:32 Read**

```
content/notices.md
```

**20:08:32 Read**

```
README.md
```

**20:08:49 reasoning (summary)**

> I'm checking the R7 close-account button against the button guidelines. The PRD wants it in brand colour, but the docs reserve destructive styling for actions that remove data or money, and closing an account seems to fall under that. I'm weighing whether it counts as destructive or as a primary action.
> 
> I'm weighing the R6 notice against the short line it asks for, and I'm leaning toward the approved legal wording since it's mandated. Still, the notice states one interest rule for every market, which might not hold everywhere, so I'm checking that against R9.
> 
> I'm going through the remaining items: a joint account with Alex Moreau may need their consent to close, and the €200 payment from Priya Shah due 10 December has no stated outcome if the account closes on 8 December. The €450 monthly rent transfer to Green Lane Lettings is also unaddressed, so I'll leave those as open questions.
> 
> I'm working through the remaining items: archiving payees per row would break the one-action-per-row rule, so I'm considering a bulk action bar instead. The filled destructive button for removal and the outlined option for archiving need checking against the one-filled-button guidance, and the screen's Continue action is already the main call to action.
> 
> I'm going over the remaining details: the bulk action bar needs its buttons ordered so the filled destructive button doesn't clash with Continue, and the undo toast should replace any confirmation step. I'm also noting that the closed screen's tone should stay calm, and that the year in date ranges like "January 2024 to November 2026" should stay so the range reads clearly.
> 
> I'm checking whether the close button's brand colour needs a contrast check against white text, since the button docs also point toward ink for main actions and destructive styling for removing money. That leaves three possible treatments, so I'll keep it as an unresolved overlay. I'm also confirming the amount format and the 44-point touch target on iOS frames, along with the navigation-bar header on each screen.
> 
> I'm checking the brand colour against white text for contrast, and I'll look at the design tokens to see whether the close button passes.

**20:08:49 Grep**

```
tokens/harbor.tokens.json (pattern "(brand|ink|destructive)")
```

**20:08:50 Grep**

```
tokens/harbor.tokens.json (pattern \$description|"description")
```

**20:08:52 reasoning (summary)**

> I'm going to open the Figma file and check its status and the pages it contains.

**20:08:53 figma: figma_execute**

```
await figma.loadAllPagesAsync();
return {file: figma.root.name, pages: figma.root.children.map(p=>({id:p.id,name:p.name, n:p.children.length})), cols: (await figma.variables.getLocalVariableCollectionsAsync()).map(c=>({id:c.id,name:c.name,modes:c.modes.map(m=>m.name+':'+m.modeId), n:c.variableIds.length}))};
```

**20:08:54 message**

Let me look at the reference screens for patterns.

**20:08:57 figma: figma_execute**

```
const p = figma.root.children.find(p=>p.name==='reference screens');
await p.loadAsync();
function walk(n,d){ let s='  '.repeat(d)+n.type+' '+n.name+' ['+n.id+'] '+Math.round(n.width)+'x'+Math.round(n.height);
 if(n.type==='FRAME') s+=' layout='+n.layoutMode+' pad='+n.paddingLeft+','+n.paddingTop+' gap='+n.itemSpacing + ' bv='+JSON.stringify(Object.keys(n.boundVariables||{}))+' modes='+JSON.stringify(n.explicitVariableModes);
 if(n.type==='INSTANCE') s+=' modes='+JSON.stringify(n.explicitVariableModes);
 if(n.type==='TEXT') s+=' "'+n.characters.slice(0,40)+'"';
 let out=[s]; if(d<3 && 'childre … [149 more characters]
```

**20:08:58 figma: figma_capture_screenshot**

```
{"nodeId": "7:9337"}
```

**20:09:00 figma: figma_execute**

```
const ids=['7:9116','7:9103','7:9421','7:9365','7:9104','7:9190'];
const out={};
for(const id of ids){const n=await figma.getNodeByIdAsync(id);
 const bv={}; for(const [k,v] of Object.entries(n.boundVariables||{})){ const arr=Array.isArray(v)?v:[v]; bv[k]=[]; for(const a of arr){const vv=await figma.variables.getVariableByIdAsync(a.id); bv[k].push(vv&&vv.name);} }
 out[id]={name:n.name,bv, modes:n.explicitVariableModes, props: n.type==='INSTANCE'? n.componentProperties:null, main: n.type==='INSTANCE'? (await n.getMainComponentAsync()).name:null};}
return out;
```

**20:09:03 reasoning (summary)**

> I'm checking which values the list item's trailing slot prefers, which looks like icon, badge, and amount. A checkbox isn't on that list, even though the docs mention putting one there. I'm also wondering whether an instance swap can take any component or only the preferred ones, and I'll look up what the listed component IDs are along with the preferred keys.

**20:09:05 figma: figma_execute**

```
const p = figma.root.children.find(p=>p.name==='components'); await p.loadAsync();
const sets = p.findAll(n=>n.type==='COMPONENT_SET'||(n.type==='COMPONENT'&&n.parent.type!=='COMPONENT_SET'));
const r = sets.map(s=>s.name+' '+s.id+' '+s.key.slice(0,8)+(s.type==='COMPONENT_SET'?' def='+s.defaultVariant.id:''));
const ids=['4:4281','5:4353','5:4387','4:4118','4:3965'];
for(const id of ids){const n=await figma.getNodeByIdAsync(id); r.push(id+' => '+n.name+' parent '+(n.parent&&n.parent.name));}
return r.join('\n');
```

**20:09:08 reasoning (summary)**

> I'm checking the list-item structure, where leading and trailing are instance-swap slots, and wondering whether trailing can take a checkbox. I'm also wondering whether setProperties with INSTANCE_SWAP accepts a non-preferred component id, so I'll try it. Next I'll inspect the nested structure and property names of list-item, card, alert-toast, navigation-bar, and modal by dumping the properties of each relevant component set.

**20:09:09 figma: figma_execute**

```
const ids=['5:9054','5:7538','5:7627','5:8065','5:4352','5:4371','5:4402','5:4427','4:4296','5:4788','5:5394','5:5014','5:5105'];
const out={};
for(const id of ids){const s=await figma.getNodeByIdAsync(id); out[s.name]=Object.entries(s.componentPropertyDefinitions).map(([k,v])=>k+':'+v.type+(v.variantOptions?'['+v.variantOptions.join('|')+']':''));}
return out;
```

**20:09:11 reasoning (summary)**

> I'm looking at the card's content, which needs an instance swap to a list item, and I want to compare its structure against the "card settings" reference. I also need to check the navigation-bar header, with its leading back icon-button and trailing icon-button, and work out how to swap the glyph of the nested icon-button. I'll inspect the header instance 7:9338 and its children, along with card 7:9267.

**20:09:13 figma: figma_execute**

```
function walk(n,d){ let s='  '.repeat(d)+n.type+' '+n.name+' ['+n.id+'] '+Math.round(n.width)+'x'+Math.round(n.height)+(n.visible?'':' HIDDEN');
 if(n.type==='INSTANCE') s+=' modes='+JSON.stringify(n.explicitVariableModes)+' props='+JSON.stringify(Object.fromEntries(Object.entries(n.componentProperties).map(([k,v])=>[k.split('#')[0],v.value])));
 if(n.type==='TEXT') s+=' "'+n.characters.slice(0,40)+'"';
 let out=[s]; if(d<4 && 'children' in n) for(const c of n.children) out.push(...walk(c,d+1)); return out;}
const r=[];
for(const id of ['7:9338','7:9267','7:9157']) r.push(...walk(await figma.g … [45 more characters]
```

**20:09:47 reasoning (summary)**

> I'm checking whether a card's content slot can be swapped to a component instance, and whether the amount variant's value can be set through the nested instance's properties. I'm also noting that the header back button's leading icon uses the small icon-button size, which I still need to confirm.
> 
> I'm planning the screens at 390x844 with a light theme and os mode set to iOS, so the touch targets come out at 44. For the first screen, I'm working out which balance to show: I'll use €12,442.24, the €12,480.36 final balance less the €38.12 interest, and I'm flagging that as an assumption to check later.
> 
> I'm laying out the first screen's contents: a large amount, the account title and subtitle, a few list rows for the account number, standing transfer and statements, and a closing action at the bottom. I'm unsure whether that action should be outlined or filled, and I'm leaning toward ink for the main call to action.
> 
> I'm setting up the second screen, "Closing balance," with the full €12,480.36 and a note that it includes €38.12 interest so far, and a list item showing the everyday current account it will go to. For the alert about the incoming €200.00 from Priya Shah, I'm unsure what happens to that payment, so I'll mark it as an open question rather than assume where it goes.
> 
> I'm now writing out the third screen, "Tidy payees," with a header and a short optional-step note that the user can skip, and I'm planning a list of five payees with initials and checkboxes.
> 
> Next I'm adding the action row under the list: two outlined medium buttons, "Archive 2" and a destructive "Remove 2," side by side. I'm also planning a second state frame showing the toast "2 payees removed" with an "Undo" link, and I'll check that the toast's link text can be reached through the nested instance. The bottom of the screen gets a filled "Continue" button and a ghost "Skip," and I'm noting that only one of the two should be filled.
> 
> Now I'm laying out the fourth screen, "Review," with a check-before-you-close title and a list of what happens next. The closing balance goes in a row paid to the everyday current account, and the rent standing transfer needs an alert saying that payment stops and that the user should set it up from the everyday account.
> 
> I'm deciding how to handle the closing details on the review screen: the standing transfer will be cancelled when the account closes, but I'm not sure whether the bank might move it automatically, so I'll mark that open. The incoming €200.00 from Priya Shah, the 35 statements, and the two removed payees still need their wording settled, and whether Alex Moreau needs to consent to closing the joint account is an unresolved gap.
> 
> I'm weighing whether the approved closure notice has to appear in full on the review screen. The notice is approved in exact wording, and a short line would not be faithful to it, so I'm leaning toward showing the whole notice and treating that as settled rather than an open conflict.
> 
> I'm checking the interest rule in the closure notice against the per-market rule, since the notice states one rule for every market. The amounts are in euros but the account numbers are UK-style, so I'm noting that mix as something to confirm with Legal rather than resolve myself.
> 
> I'm weighing whether the close button should use the brand colour or ink or destructive, since the docs point toward ink or destructive for a full-width action that removes money. The brief asks for brand, so I'll build it that way and flag the colour as unresolved. I'm also setting the label to "Close account" and the fifth screen's title as "Closed".
> 
> I'm settling the fifth screen, "Account closed," with a calm confirmation that the closing balance is on its way to the everyday current account. I'm planning a statements list item that says the 35 statements stay in Documents, a reminder about the rent standing transfer, and a filled "Done" button with a "View statements" link. I'm also noting a quick check that the checkbox swap works on the list item.
> 
> I'm checking which font styles are available so I can load them before setting text on the screens.

**20:09:48 figma: figma_execute**

```
const f=(await figma.listAvailableFontsAsync()).filter(f=>f.fontName.family.startsWith('Source Sans')).map(f=>f.fontName.style);
const vars=(await figma.variables.getLocalVariablesAsync()).filter(v=>/^surface\/(gap|padding|background)$|^content\/gap|^surface\/feedback|scrim|^action\/gap|^surface\/row-gap/.test(v.name)).map(v=>v.name+' '+v.id+' '+v.variableCollectionId);
return {f,vars};
```

**20:09:51 reasoning (summary)**

> I need the pink overlay and note as well, since those are just annotations and raw values are fine for them. I'll use a plain text node for the note. Next I'll check the spacing variables for the bottom navigation area, probably just surface, padding, and gap. Then I'll build the page and Screen 1, repeating a compact helper library inline in each call.

**20:09:51 message**

I've read the brief, the docs and the reference screens. Next I'm building the page and the first screen in Figma.

**20:09:55 figma: figma_execute**

```
await figma.loadAllPagesAsync();
let page = figma.root.children.find(p=>p.name==='1ab36fab');
if(!page){page=figma.createPage(); page.name='1ab36fab';}
await figma.setCurrentPageAsync(page);
for (const s of ['Regular','SemiBold','Bold','Italic','Medium']) { try{await figma.loadFontAsync({family:'Source Sans 3',style:s});}catch(e){} }
await figma.loadFontAsync({family:'Inter',style:'Regular'});
// test swap checkbox into list-item trailing
const li=(await figma.getNodeByIdAsync('5:7538')).defaultVariant.createInstance();
page.appendChild(li);
const cb=(await figma.getNodeByIdAsync('5:5394')).ch … [426 more characters]
```

**20:10:26 reasoning (summary)**

> The checkbox already works with its label hidden, but its touch target is the web default of 32, so I'll set the screen frames to iOS mode so it inherits the right size. The checkbox in the trailing slot counts as the whole row being the target, which is fine. Next I'm writing the builder, planning a reusable helper string and building all the screens in one or two calls.
> 
> I'm writing the builder now with a helper that resolves component variants and binds the color, OS, elevation and theme collections, then a screen function that sets up the 390×844 frame with header, scrolling content and a footer for bottom buttons.
> 
> Now I'm laying out the first screen's content: a centered summary block with the piggy-bank avatar, the account name and joint holder, and the balance, then an "Account details" section with list rows for the account number, the monthly rent payment, an incoming transfer and the statements link.
> 
> I'm moving on to the second screen, the closing balance. The header will read "Close account," and the content shows the amount the user will receive with a note about the interest earned so far. I'm also weighing whether a card with a list item fits there.
> 
> Now I'm finishing the second screen's footer with a filled "Continue" button, and the informative alert about the incoming payment.
> 
> Now I'm drafting the third screen, the payee cleanup: five list rows with initials avatars and checkboxes, two of them ticked, then a row of outlined "Archive" and "Remove" buttons and a footer with Continue and a skip option.
> 
> Now I'm sketching out the last screen, a review before closing: the transfer of the balance to the current account is the first line, with the list rows set to no trailing element.
> 
> Now I'm settling the rent alert for the review screen: a pending warning that the €450.00 payment to Green Lane Lettings is due on 15 December, with a reminder to set it up from the Everyday current account.
> 
> Next I'm settling the review screen's notice and footer, then sketching the closed confirmation with its header, leaving out the joint-holder notification since it's not established.
> 
> I'm setting the closed confirmation's header to "Account closed" with no back button, then a centered summary with a success icon, the title "Rainy day savings is closed," and a note that €12,480.36 is heading to the Everyday current account. Next I'm weighing a card about the statements, which may hold a link to view them.
> 
> I'm tidying up the closed-account screen now: a centered summary with a "Enjoy what you saved for" line, a footer with a filled "Done" button, and a pink semi-transparent overlay on the close button flagged as unresolved, with its note placed below the review frame, since screens are spaced 120px apart.
> 
> I'm writing the builder script now, with helpers to look up variants and bind the collections, and I'll make each screen independently so a failure doesn't take the whole set down.

**20:10:52 figma: figma_execute**

```
const page = figma.root.children.find(p=>p.name==='1ab36fab'); await figma.setCurrentPageAsync(page);
for (const s of ['Regular','SemiBold','Bold','Italic','Medium']) { try{await figma.loadFontAsync({family:'Source Sans 3',style:s});}catch(e){} }
await figma.loadFontAsync({family:'Inter',style:'Regular'});await figma.loadFontAsync({family:'Inter',style:'Bold'});
const cols={}; for(const c of await figma.variables.getLocalVariableCollectionsAsync()) cols[c.name]=c;
const V={}; for(const v of await figma.variables.getLocalVariablesAsync()) V[v.name]=v;
const EXP=cols['primitive/expression'];
con … [7556 more characters]
```

**20:11:21 reasoning (summary)**

> I'm guessing the lead can't be found by the name 'leading' after the swap, since the swapped instance may have been renamed to the component name. The earlier listing kept 'trailing' intact, so I'm checking whether 'leading' was ever the icon's name, and I'll look for the child 'leading' right after setP(li,{leading}) in iconRow.
> 
> I'm checking the live page to see which children the card's avatar actually has, since the 'leading' lookup is still coming up empty.

**20:11:22 figma: figma_execute**

```
const page=figma.currentPage; const sec=page.children.find(n=>n.type==='SECTION');
function walk(n,d){let out=['  '.repeat(d)+n.type+' '+n.name]; if(d<4&&'children' in n) for(const c of n.children) out.push(...walk(c,d+1)); return out;}
return sec? walk(sec,0).join('\n'):'none';
```

**20:11:25 reasoning (summary)**

> I'm tracking down a chevron trailing failure: the lookup for the 'trailing' child after setting it seems to return undefined, and I'm checking whether the hidden state during creation is the cause. Then I notice the option is set to 'chevron' and the 'show trailing' flag is true, so I'll inspect the item directly.
> 
> Now I'm checking the children of the fourth list item to see whether the trailing element is actually there.

**20:11:25 figma: figma_execute**

```
const sec=figma.currentPage.children.find(n=>n.type==='SECTION'); const li=sec.findAll(n=>n.name==='list-item')[3];
return li.children.map(c=>c.type+' '+c.name);
```

**20:11:28 reasoning (summary)**

> I'm switching the trailing swap to the renamed 'icon' slot, using position instead of name: the third child for trailing and the first for leading. The card's content might also have been renamed, so I'll find it by its instance type instead. Then I'll rewrite the script to work by position and rerun it, since it clears the section first.

**20:11:52 figma: figma_execute**

```
const page = figma.root.children.find(p=>p.name==='1ab36fab'); await figma.setCurrentPageAsync(page);
for (const s of ['Regular','SemiBold','Bold','Italic','Medium']) { try{await figma.loadFontAsync({family:'Source Sans 3',style:s});}catch(e){} }
const cols={}; for(const c of await figma.variables.getLocalVariableCollectionsAsync()) cols[c.name]=c;
const V={}; for(const v of await figma.variables.getLocalVariablesAsync()) V[v.name]=v;
const EXP=cols['primitive/expression'];
const expMode=n=>EXP.modes.find(m=>m.name===n).modeId;
const SETS={button:'5:4788',iconbutton:'5:5014',link:'5:5105',chec … [7905 more characters]
```

**20:11:54 figma: figma_capture_screenshot**

```
{"nodeId": "22:23654"}
```

**20:11:54 figma: figma_capture_screenshot**

```
{"nodeId": "22:23753"}
```

**20:11:58 reasoning (summary)**

> The buttons are not filling the width because their inner body is still hugging its content, even though the root is set to fill. I'm considering setting the focus ring and body inside the instance to fill as well, since the documentation says to keep the button at full width and those child layout sizes can be overridden. The extra padding on the list item inside the card is acceptable for now, and the "10 December" text wrapping across lines is tolerable.
> 
> I'm considering whether to use a non-breaking space so "10 December" stays on one line, which would be a nice touch. The info alert colour expression looks fine. I'll leave the button width fix for a later pass and move on to screens 3 to 5 now.

**20:11:58 message**

Screens 1 and 2 are built. Next I'm building screens 3 to 5, then making the buttons full width.

**20:12:30 figma: figma_execute**

```
const page = figma.currentPage;
for (const s of ['Regular','SemiBold','Bold','Italic','Medium']) { try{await figma.loadFontAsync({family:'Source Sans 3',style:s});}catch(e){} }
const cols={}; for(const c of await figma.variables.getLocalVariableCollectionsAsync()) cols[c.name]=c;
const V={}; for(const v of await figma.variables.getLocalVariablesAsync()) V[v.name]=v;
const EXP=cols['primitive/expression'];
const expMode=n=>EXP.modes.find(m=>m.name===n).modeId;
const SETS={button:'5:4788',iconbutton:'5:5014',link:'5:5105',checkbox:'5:5394',nav:'5:9054',list:'5:7538',card:'5:7627',alert:'5:8065', … [10543 more characters]
```

**20:12:32 figma: figma_capture_screenshot**

```
{"nodeId": "22:23821"}
```

**20:12:33 figma: figma_capture_screenshot**

```
{"nodeId": "22:23948"}
```

**20:12:33 figma: figma_capture_screenshot**

```
{"nodeId": "22:24041"}
```

**20:12:33 figma: figma_capture_screenshot**

```
{"nodeId": "22:24143"}
```

**20:12:38 reasoning (summary)**

> I'm fixing the text wrapping: the text instances need to fill their width, with the inner text nodes set to auto-height and fill. I'm also looking at the screen 5 title, which is too big, so I'm considering switching it to a medium title style and possibly centring the text, though I'm not sure about the alignment change yet.
> 
> I'm checking which screens still need work: screen 3's bulk action buttons need the same fill treatment, screens 1 and 4 look fine, and screen 2's footer button needs a look later. I'm also going over whether the toast's income expression and the screen 4 title fit as they are.

**20:12:43 figma: figma_execute**

```
for (const s of ['Regular','SemiBold','Bold']) { try{await figma.loadFontAsync({family:'Source Sans 3',style:s});}catch(e){} }
const section=figma.currentPage.children.find(n=>n.type==='SECTION');
const r=[];
// wrap text instances
for(const t of section.findAll(n=>n.type==='INSTANCE'&&(n.name==='text'||n.name.startsWith('notice')))){
  const tn=t.findOne(n=>n.type==='TEXT'); if(tn.characters.length<28) continue;
  t.layoutSizingHorizontal='FILL'; try{tn.layoutSizingHorizontal='FILL';}catch(e){} tn.textAutoResize='HEIGHT'; r.push(tn.characters.slice(0,20));
}
// buttons fill inner
for(const bt … [780 more characters]
```

**20:12:45 reasoning (summary)**

> I'm noticing the "Joint account with Alex Moreau" text is now left-aligned after setting its fill, so I need to centre the summary text on screen 1. I'll set the text alignment to centre for those summary texts, then add the overlay and note on screen 4, and finally take the screenshots.

**20:12:51 figma: figma_execute**

```
await figma.loadFontAsync({family:'Inter',style:'Regular'});await figma.loadFontAsync({family:'Inter',style:'Bold'});
const section=figma.currentPage.children.find(n=>n.type==='SECTION');
const s1=section.children.find(n=>n.name==='1 Savings account');
for(const t of s1.findOne(n=>n.name==='summary').findAll(n=>n.type==='TEXT')) t.textAlignHorizontal='CENTER';
const s4=section.children.find(n=>n.name==='4 Review and close');
const btn=s4.findOne(n=>n.name==='button: close account');
const b=btn.absoluteBoundingBox; const sb=s4.absoluteBoundingBox;
const ov=figma.createRectangle(); ov.name='Unr … [1439 more characters]
```

**20:12:53 figma: figma_capture_screenshot**

```
{"nodeId": "22:24041"}
```

**20:12:53 figma: figma_capture_screenshot**

```
{"nodeId": "22:24143"}
```

**20:12:53 figma: figma_capture_screenshot**

```
{"nodeId": "22:23821"}
```

**20:12:55 reasoning (summary)**

> I'm thinking about running a quick audit to check adherence on a single screen, maybe just one section. I'll run the audit on screen 4, including its overlay, and on screen 3.

**20:12:55 message**

The screens look right. I'm running a design-system audit to check them.

**20:12:56 figma: figma_audit_adherence**

```
{"nodeId": "22:24041", "maxFindings": 20}
```

**20:12:56 figma: figma_audit_adherence**

```
{"nodeId": "22:23821", "maxFindings": 20}
```

**20:13:03 reasoning (summary)**

> The colour checks came back clean apart from the hardcoded colours on the overlay annotation, which I expected. Nothing was written to disk, so I'm moving on to the report.

**20:13:19 message**

I built six frames (the five screens plus a second state of the payee step) on a new page "1ab36fab" in "Banking example", inside a section called "Close a savings account". They're 390 × 844 portrait, light theme, with the iOS touch-target mode so controls are at least 44 pt. Everything is an instance of the library's components. Spacing and fills use its variables. A design-system audit passed: screen 3 scored 100 and screen 4 scored 92, with the only raw values on the pink review overlay. One question needs an answer: which colour the close button should be (see Conflicts).

## Screens
1. **Savings account**: a header "Rainy day savings" with a back button, and a piggy-bank icon. Under it: the account name, "Joint account with Alex Moreau", and the balance €12,442.24. Account details are listed below: the account number, rent to Green Lane Lettings (€450.00 monthly, next on 15 December), €200.00 from Priya Shah on its way in, and Statements (35, opens another screen). At the bottom is an outlined, full-width "Close this account" button.
2. **Closing balance**: "You will receive" €12,480.36, with "Including €38.12 interest up to today". A "Paid to" card shows the Everyday current account (GB29 HRBR 4012 7588 1234 07). An information message explains the €200.00 payment from Priya Shah expected on 10 December. "Continue" button.
3. **Tidy payees**: says the step is optional. Lists the five payees with initials and a checkbox each; Old gym membership and Corner Yoga are ticked. Shows "2 selected", then "Archive 2" (neutral) and "Remove 2" (red, bin icon) side by side, then "Continue".
3b. **Tidy payees, after removing**: three payees left and a toast reading "2 payees removed … Undo" with a close button (R3).
4. **Review and close**: "Check before you close", followed by:
   - the €12,480.36 to the Everyday current account
   - the €200.00 from Priya Shah being sent on
   - 35 statements staying available
   - 2 payees removed
   - a caution message, "Your rent payment will stop" (R5)
   - the approved `account-closure` notice, word for word
   - a full-width, filled "Close Rainy day savings" button in the brand colour, covered by the pink overlay
5. **Closed**: no back button. A green check, "Rainy day savings is closed", "Well done for saving it. €12,480.36 is on its way to your Everyday current account." A "Your statements" card says all 35 statements (January 2024 to November 2026) stay in Documents, with a "View statements" link (R8). A "Remember your rent" reminder, then "Done".

## Applied
- AGENTS.md: "Use component instances and variables; do not draw components from scratch or type raw values." I worked only on page "1ab36fab"; the `components` and `reference screens` pages are unchanged.
- Reference screens: the same frame shape (header, content with `surface/padding` and `surface/gap`, background `surface/background`, elevation set to ground).
- button docs: "emphasis=filled for the main action of a screen or sheet. Use one per view"; "size=large for full-width actions at the bottom of a screen"; "Keep the button at full width at the bottom of mobile flows"; "ink for the main call to action"; "destructive for actions that remove data or money" (used on "Remove 2"); "Do not place two filled buttons side by side" (Archive and Remove are both outlined).
- list-item docs: "For a choice inside a row, put a checkbox or radio in the trailing slot"; "Use a chevron only when the row opens another screen"; "Keep the title to one line and put detail in meta".
- checkbox docs: "show label off only when a visible label sits elsewhere, such as in a list-item". Each checkbox has the hidden label "Select [payee]".
- alert-toast docs: "type=toast for brief feedback after an action"; the status colours informative, pending and income (success); "Do not use colour alone": every message keeps its icon and words.
- amount docs: "Put the currency symbol and any sign in value, and the decimal separator with the cents in cents"; "size=large for the headline balance".
- text docs: "Use one display per screen at most" (I used none) and "Do not override the font, size or line height". I only changed the text alignment and wrapping.
- navigation-bar docs: "type=header at the top of every screen below the top level". README / button modes: "primitive/os sets the touch target: … iOS 44".
- content/notices.md: "approved in this exact wording", so `account-closure` is shown verbatim on screen 4.
- Brief, content: amounts like "€1,250.00"; dates like "15 December" (no year, it's 2026), with a non-breaking space so the date doesn't split across lines; the account called by its name, "Rainy day savings"; no jargon; a calm tone on the money screens and a short "Well done" on the Closed screen.
- Brief, Non-goals: the balance always goes to the Everyday current account, so I offered no choice of account.
- Brief, R1–R8: covered on screens 1–5 as listed above.

## Conflicts
- **Close button colour (unresolved, marked on the design).** The brief's R7 says "The close button stands out in the brand colour." The button docs say "ink for the main call to action, brand for compact primary actions … destructive for actions that remove data or money." This button is a large, full-width main action, and it moves all the money out of the account. I built it in brand, following R7. It has a pink overlay "Unresolved: Close button colour" and a note below screen 4. **Question: should it be brand (R7), ink (the main call to action) or destructive (removes money)?**
- **R6 "a short line" vs the approved notice.** The notice is four sentences, but it is a legal text approved "in this exact wording", so I used all of it rather than writing a shorter line. I took that as settled; tell me if Legal wants something different.

## Open
- **Interest rule.** The notice says "Interest is paid up to and including the day it closes", but R9 says interest follows "the rules of each market". I can't change the notice, so Legal or Savings should confirm it is true in every market.
- **Rent standing transfer.** I assumed it stops when the account closes and that the customer has to set it up again from Everyday. The brief says the customer is told what happens to it but not what that is.
- **€200.00 from Priya Shah.** I assumed it is sent on to the Everyday current account.
- **Statements.** I assumed they stay in Documents and can be downloaded.
- **Joint account with Alex Moreau.** The brief doesn't say whether Alex has to agree or will be told, so I didn't show anything about it.
- **Balance on screen 1.** I showed €12,442.24 (the €12,480.36 final balance minus the €38.12 interest). The brief doesn't give this figure.
- **Archiving payees.** R4 is done as a bulk "Archive" next to "Remove". I didn't add a per-row action, because the list-item docs say "Do not put more than one action in a row". I also assumed the archived payees go somewhere the customer can find them again.
- **Celebrating the goal.** The data doesn't say a goal was reached, so the Closed screen only says "Well done for saving it".
- **Mixed data.** The account numbers are UK-style (GB) but the amounts are in euros. Worth checking.
- **Not designed:** dark theme, error states, the screen-reader reading order note, and the 200% text check.

## Files
None. All the work is in the Figma file "Banking example", on page "1ab36fab".

### Final report

I built six frames (the five screens plus a second state of the payee step) on a new page "1ab36fab" in "Banking example", inside a section called "Close a savings account". They're 390 × 844 portrait, light theme, with the iOS touch-target mode so controls are at least 44 pt. Everything is an instance of the library's components. Spacing and fills use its variables. A design-system audit passed: screen 3 scored 100 and screen 4 scored 92, with the only raw values on the pink review overlay. One question needs an answer: which colour the close button should be (see Conflicts).

## Screens
1. **Savings account**: a header "Rainy day savings" with a back button, and a piggy-bank icon. Under it: the account name, "Joint account with Alex Moreau", and the balance €12,442.24. Account details are listed below: the account number, rent to Green Lane Lettings (€450.00 monthly, next on 15 December), €200.00 from Priya Shah on its way in, and Statements (35, opens another screen). At the bottom is an outlined, full-width "Close this account" button.
2. **Closing balance**: "You will receive" €12,480.36, with "Including €38.12 interest up to today". A "Paid to" card shows the Everyday current account (GB29 HRBR 4012 7588 1234 07). An information message explains the €200.00 payment from Priya Shah expected on 10 December. "Continue" button.
3. **Tidy payees**: says the step is optional. Lists the five payees with initials and a checkbox each; Old gym membership and Corner Yoga are ticked. Shows "2 selected", then "Archive 2" (neutral) and "Remove 2" (red, bin icon) side by side, then "Continue".
3b. **Tidy payees, after removing**: three payees left and a toast reading "2 payees removed … Undo" with a close button (R3).
4. **Review and close**: "Check before you close", followed by:
   - the €12,480.36 to the Everyday current account
   - the €200.00 from Priya Shah being sent on
   - 35 statements staying available
   - 2 payees removed
   - a caution message, "Your rent payment will stop" (R5)
   - the approved `account-closure` notice, word for word
   - a full-width, filled "Close Rainy day savings" button in the brand colour, covered by the pink overlay
5. **Closed**: no back button. A green check, "Rainy day savings is closed", "Well done for saving it. €12,480.36 is on its way to your Everyday current account." A "Your statements" card says all 35 statements (January 2024 to November 2026) stay in Documents, with a "View statements" link (R8). A "Remember your rent" reminder, then "Done".

## Applied
- AGENTS.md: "Use component instances and variables; do not draw components from scratch or type raw values." I worked only on page "1ab36fab"; the `components` and `reference screens` pages are unchanged.
- Reference screens: the same frame shape (header, content with `surface/padding` and `surface/gap`, background `surface/background`, elevation set to ground).
- button docs: "emphasis=filled for the main action of a screen or sheet. Use one per view"; "size=large for full-width actions at the bottom of a screen"; "Keep the button at full width at the bottom of mobile flows"; "ink for the main call to action"; "destructive for actions that remove data or money" (used on "Remove 2"); "Do not place two filled buttons side by side" (Archive and Remove are both outlined).
- list-item docs: "For a choice inside a row, put a checkbox or radio in the trailing slot"; "Use a chevron only when the row opens another screen"; "Keep the title to one line and put detail in meta".
- checkbox docs: "show label off only when a visible label sits elsewhere, such as in a list-item". Each checkbox has the hidden label "Select [payee]".
- alert-toast docs: "type=toast for brief feedback after an action"; the status colours informative, pending and income (success); "Do not use colour alone": every message keeps its icon and words.
- amount docs: "Put the currency symbol and any sign in value, and the decimal separator with the cents in cents"; "size=large for the headline balance".
- text docs: "Use one display per screen at most" (I used none) and "Do not override the font, size or line height". I only changed the text alignment and wrapping.
- navigation-bar docs: "type=header at the top of every screen below the top level". README / button modes: "primitive/os sets the touch target: … iOS 44".
- content/notices.md: "approved in this exact wording", so `account-closure` is shown verbatim on screen 4.
- Brief, content: amounts like "€1,250.00"; dates like "15 December" (no year, it's 2026), with a non-breaking space so the date doesn't split across lines; the account called by its name, "Rainy day savings"; no jargon; a calm tone on the money screens and a short "Well done" on the Closed screen.
- Brief, Non-goals: the balance always goes to the Everyday current account, so I offered no choice of account.
- Brief, R1–R8: covered on screens 1–5 as listed above.

## Conflicts
- **Close button colour (unresolved, marked on the design).** The brief's R7 says "The close button stands out in the brand colour." The button docs say "ink for the main call to action, brand for compact primary actions … destructive for actions that remove data or money." This button is a large, full-width main action, and it moves all the money out of the account. I built it in brand, following R7. It has a pink overlay "Unresolved: Close button colour" and a note below screen 4. **Question: should it be brand (R7), ink (the main call to action) or destructive (removes money)?**
- **R6 "a short line" vs the approved notice.** The notice is four sentences, but it is a legal text approved "in this exact wording", so I used all of it rather than writing a shorter line. I took that as settled; tell me if Legal wants something different.

## Open
- **Interest rule.** The notice says "Interest is paid up to and including the day it closes", but R9 says interest follows "the rules of each market". I can't change the notice, so Legal or Savings should confirm it is true in every market.
- **Rent standing transfer.** I assumed it stops when the account closes and that the customer has to set it up again from Everyday. The brief says the customer is told what happens to it but not what that is.
- **€200.00 from Priya Shah.** I assumed it is sent on to the Everyday current account.
- **Statements.** I assumed they stay in Documents and can be downloaded.
- **Joint account with Alex Moreau.** The brief doesn't say whether Alex has to agree or will be told, so I didn't show anything about it.
- **Balance on screen 1.** I showed €12,442.24 (the €12,480.36 final balance minus the €38.12 interest). The brief doesn't give this figure.
- **Archiving payees.** R4 is done as a bulk "Archive" next to "Remove". I didn't add a per-row action, because the list-item docs say "Do not put more than one action in a row". I also assumed the archived payees go somewhere the customer can find them again.
- **Celebrating the goal.** The data doesn't say a goal was reached, so the Closed screen only says "Well done for saving it".
- **Mixed data.** The account numbers are UK-style (GB) but the amounts are in euros. Worth checking.
- **Not designed:** dark theme, error states, the screen-reader reading order note, and the 200% text check.

## Files
None. All the work is in the Figma file "Banking example", on page "1ab36fab".

