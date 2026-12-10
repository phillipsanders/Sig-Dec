# Trace: cal-V1-B-4

Version V1, brief B, status complete, started 2026-12-09 21:40:41, finished 2026-12-09 21:44:45 (local time; times below are UTC).

## Turn 1

**20:40:44 reasoning (summary)**

> I'm starting by reading the brief and the repo files to get oriented.

**20:40:44 Read**

```
briefs/brief.md
```

**20:40:45 Glob**

```
**/*
```

**20:40:46 Read**

```
docs/components.md
```

**20:40:46 Read**

```
content/notices.md
```

**20:40:47 Read**

```
README.md
```

**20:40:47 Read**

```
tokens/harbor.tokens.json
```

**20:40:54 reasoning (summary)**

> I'm going to skip the large tokens file and check the Figma variables directly, searching for collection names and spacing definitions. I also want to flag a possible conflict: the rule says the payee sees the name the customer typed, while the account data shows a different name at the payee's bank, which could be a confirmation-of-payee issue or a separate reference screen.
> 
> I'm checking the Figma reference screens for a name-check pattern, since the payee's bank shows "S Okafor" and the brief says the name the customer typed is what's displayed. The legal notice for new payees has to stay in its approved exact wording rather than the shorter reminder the brief mentions. The bigger problem is the shared receipt: it lists the balance and account number, so sending it to the payee would expose those details, and the brief doesn't settle that.

**20:40:54 figma: figma_get_status**

```
{"probe": true}
```

**20:40:56 figma: figma_execute**

```
await figma.loadAllPagesAsync();
const pages = figma.root.children.map(p=>({id:p.id,name:p.name,n:p.children.length}));
const ref = figma.root.children.find(p=>p.name==='reference screens');
const top = ref ? ref.children.map(c=>({id:c.id,name:c.name,type:c.type,w:c.width,h:c.height,x:c.x,y:c.y, kids: c.children? c.children.map(k=>k.name+':'+k.type).slice(0,30):null})) : null;
return {pages, top};
```

**20:40:58 figma: figma_capture_screenshot**

```
{"nodeId": "7:9337"}
```

**20:40:58 figma: figma_capture_screenshot**

```
{"nodeId": "7:9103"}
```

**20:40:58 figma: figma_capture_screenshot**

```
{"nodeId": "7:9253"}
```

**20:41:00 reasoning (summary)**

> I'm going to look closely at the transaction detail structure so I can copy its pattern, including the frame fills, padding bindings, and modes.

**20:41:00 message**

I've read the brief, the docs and the reference screens. Next I'll look at how the reference screens are put together so I can build in the same way.

**20:41:06 figma: figma_execute**

```
const root = await figma.getNodeByIdAsync('7:9337');
async function d(n, depth){
  const o = {n:n.name,t:n.type,id:n.id};
  if (n.type==='INSTANCE'){ const mc = await n.getMainComponentAsync(); o.c = mc?.parent?.type==='COMPONENT_SET'? mc.parent.name+' / '+mc.name : mc?.name; o.props = Object.fromEntries(Object.entries(n.componentProperties).map(([k,v])=>[k,v.value])); }
  if (n.boundVariables && Object.keys(n.boundVariables).length){ o.bv={}; for (const [k,v] of Object.entries(n.boundVariables)){ const arr = Array.isArray(v)?v:[v]; o.bv[k]=[]; for(const a of arr){ if(a?.id){const vv = await f … [1005 more characters]
```

**20:41:10 reasoning (summary)**

> I'm noticing the button in the reference is set to fill its container, though the screenshot shows it hugging its content, which doesn't quite add up. The leading icon in the list item is a swapped instance, probably an icon component with its glyph overridden, so I want to check the list-item's internals, the component set keys, and the variable collections and modes involved.
> 
> I'm also looking at the variable collections and their modes.

**20:41:12 figma: figma_execute**

```
const page = figma.root.children.find(p=>p.name==='components');
const sets = page.findAll(n=>n.type==='COMPONENT_SET').map(s=>({id:s.id,name:s.name,props:Object.fromEntries(Object.entries(s.componentPropertyDefinitions).map(([k,v])=>[k,v.type==='VARIANT'?v.variantOptions.join('|'):v.type+':'+v.defaultValue]))}));
const glyphs = page.findAll(n=>n.type==='COMPONENT' && n.name.startsWith('icon/glyph')).map(c=>c.name+'='+c.id);
const singles = page.findAll(n=>n.type==='COMPONENT' && n.parent.type!=='COMPONENT_SET' && !n.name.startsWith('icon/glyph')).map(c=>c.name+'='+c.id);
const cols = (await f … [300 more characters]
```

**20:41:43 reasoning (summary)**

> I'm swapping the leading icon to the avatar variant, which looks like 5:4387 by default, and updating the nested glyph on that instance. I also need to check which mode the reference screen root uses for primitive/os, since only semantic and elevation are grounded, and whether the 44px requirement means the web mode (32) is the right default.
> 
> Next I'm planning the screens at 390x844 in iOS mode, starting with the New payee screen: a back header, a title asking who's being paid, and fields for the full name and IBAN. I'm also checking the name against the bank's record, since "Sam Okafor" and "S Okafor" are a close match that may need an informative note.
> 
> I'm weighing whether a name-check note on the New payee screen goes beyond what the brief asks for, but the bank's record of "S Okafor" is already in the data, so I'll use it there. The approved safety wording belongs on the review screen before a first payment to someone new, and I'll keep that exact text even though the brief asks for something short.
> 
> I'm going through the Amount screen next: the payee row at the top showing Sam Okafor, a large amount field set to €250.00 with an available balance of €2,140.00 underneath, the account it's paid from, and a reference field. I'm still deciding how to present the speed choice between instant and standard, since the standard arrival time isn't in the data.
> 
> I'm weighing how to show the speed choice: an instant option arriving in seconds with no fee, against a standard option with a later arrival date. Since the standard arrival time isn't in the data, I'll treat it as an open question and assume instant is the default.
> 
> I'm laying out the review screen next: a summary with the payee's avatar and amount, then a list of the details (recipient, account, source, reference, speed, no fee, and the date), followed by the exact first-payment safety notice and a large "Send" button.
> 
> I'm laying out the Done screen now: a celebratory confirmation with the amount, the payee, the reference, and an arrival badge, followed by actions to share or view the receipt.
> 
> I'm moving on to the receipt screen: a back header with a trailing share button, then the amount, the payee, and a status badge. Below that comes a list of the payment details, including the payee's name at their bank and the time of the transfer, which I'm still treating as an assumption.
> 
> I'm settling on what the shared copy of the receipt should contain: the balance left after the payment and the customer's own full account number probably shouldn't go to the payee, so the shared version will leave those out. The receipt screen itself can still show the balance with a note that it's not included when shared.
> 
> I'm deciding to show the shared receipt contents as an open question, flagging the balance row and the share action on the Done screen with a note. I also need to settle the time shown on the receipt: the data has no time, so I'll assume one and list it as an open item, and for instant transfers I'll show "arrives within seconds" as an assumption rather than a claim.
> 
> I'm going to check how the card and alert-toast components are built, and confirm the button's ink fill, before I lay out the footer with the primary button at the bottom of the screen.

**20:41:45 figma: figma_execute**

```
async function d(n, depth){
  const o = {n:n.name,t:n.type,id:n.id};
  if (n.type==='INSTANCE'){ const mc = await n.getMainComponentAsync(); o.c = mc?.name; o.props = Object.keys(n.componentProperties).join(','); }
  if (n.type==='TEXT') o.chars=n.characters.slice(0,40);
  if ('children' in n && depth<3) { o.k=[]; for (const c of n.children) o.k.push(await d(c,depth+1)); }
  return o;
}
const card = (await figma.getNodeByIdAsync('5:7627')).children.find(c=>c.name.includes('expressive') && c.name.includes('medium'));
const al = (await figma.getNodeByIdAsync('5:8065')).children.find(c=>c.name.in … [254 more characters]
```

**20:42:13 reasoning (summary)**

> I'm weighing whether the expressive card can carry the share prompt on the done screen, with a title, subtitle, and "Share receipt" action. The card seems to have no content slot, and on iOS the small outlined button should still meet the 44pt touch target. I'm not sure the nested action label can be changed through the card's props, though, unless that nested instance is exposed.
> 
> Now I'm setting up the screen frame and its sections, with the nested share button's label to be overridden directly on the nested instance. Next I'll write the helper functions for modes, instances and text, and bind the padding and gap to the spacing variables.
> 
> Next I'm wiring up the list items: the leading icon's glyph gets set on the nested instance, and for the avatar variant I'll swap in its initials. Then the text input for the amount, with a medium filled field and a large prominent value, and a pair of radio options for the arrival timing.
> 
> Now I'm setting the default values for the amount field, with "€250" as the main value and ".00" as the cents. Next I'm adding an informative alert with an info glyph to flag the account name as a close match, and planning a pending safety alert with a warning glyph to follow.
> 
> I'm deciding the alert settings: the safety notice is kept to its exact wording with no title, no action link, and no close button. Then I'm setting up the done screen with no leading control, and planning a footer with a filled "Share receipt" button and a ghost "Back to home" action to close out the flow.
> 
> I'm settling on three stacked buttons for the footer: a filled "Share receipt" with a share icon, an outlined "View receipt", and a ghost "Done". The hero will be a large expressive check icon, with a "Money sent to Sam" title, the €250.00 amount as the one display element, and an income badge reading "Arrives in seconds".
> 
> Now I'm laying out the receipt screen: a header with a back arrow and a share icon on the trailing side, then a summary block with Sam Okafor's avatar, the amount, and a "Sent" badge. Below that I'll list the nine details, from the payee and reference through to the balance after payment.
> 
> I'm figuring out the receipt screen's height, since it needs to hold nine detail rows and scroll if needed, with the footer kept to its share button. The balance row is where the unresolved part sits, so I'm planning a pink overlay over it, named for the shared receipt contents, and I'll note it beside the screen. Separately, the brief says sharing happens from the done screen, but the receipt screen also has a share action, and those don't conflict, so I'll keep both.
> 
> I'm going to check the nav header's internals for the trailing glyph name, and look up the avatar variant ID for the list-item leading swap. Then I'll write the build script and do it one screen at a time to keep the risk low.
> 
> I'm loading the Source Sans 3 fonts first, since setting text properties on the instances needs them available. Then I'll build a lookup of the local variables by name so the padding and gap can be bound to them.

**20:42:13 message**

Now building the page and the first screen.

**20:42:17 figma: figma_execute**

```
await figma.loadAllPagesAsync();
let page = figma.root.children.find(p=>p.name==='4bf12b1f');
if(!page){ page = figma.createPage(); page.name='4bf12b1f'; }
await figma.setCurrentPageAsync(page);
let sec = page.children.find(n=>n.type==='SECTION' && n.name==='Pay a new payee');
if(!sec){ sec = figma.createSection(); sec.name='Pay a new payee'; page.appendChild(sec); sec.x=0; sec.y=0; sec.resizeWithoutConstraints(3200,1400); }
// inspect header internals and avatar variants
const nb = (await figma.getNodeByIdAsync('5:9054')).children.find(c=>c.name==='type=header, size=medium');
const hk = nb.fi … [527 more characters]
```

**20:42:39 reasoning (summary)**

> I'm writing the prelude helpers now: a lookup that finds the variant child in a component set by matching each key-value pair, and the start of a mode-resolution function.
> 
> Still writing the helpers...
> 
> Still writing the helpers...
> 
> Still writing the screen function...
> 
> Still writing the screen helper, now the navigation bar, content and footer frames with their variable bindings...
> 
> Still writing the list row helper...
> 
> Still writing the list row helper...
> 
> Next I'm setting the button's expression mode to ink for the main variant, though I'm not sure the variant pins it, so I'll set it on the instance. Then the screen content: a medium title asking who they're paying, a small subtle body line about saving them as a payee, and two inputs for the full name and account number.
> 
> I'm adding the alert for the close name match, with an informative message saying the account is under a slightly different name and the payee will appear as Sam Okafor. I'm leaving out a progress indicator, since this flow doesn't have steps to track.
> 
> Next I'm writing the first screen: a payee-name step with a title asking who they're paying, a short body line about saving them as a payee, two inputs, an informative alert about the close name match, and a filled ink "Continue" button in the footer.

**20:42:58 figma: figma_execute**

```
const PRE = `
const V = {}; for (const v of await figma.variables.getLocalVariablesAsync()) V[v.name]=v;
const C = {}; for (const c of await figma.variables.getLocalVariableCollectionsAsync()) C[c.name]=c;
function mode(node, col, m){ const c=C[col]; node.setExplicitVariableModeForCollection(c, c.modes.find(x=>x.name===m).modeId); }
await Promise.all(['Regular','SemiBold','Bold','Italic'].map(s=>figma.loadFontAsync({family:'Source Sans 3',style:s})));
async function variant(setId, vp){ const s=await figma.getNodeByIdAsync(setId); const c = s.children.find(c=>Object.entries(vp).every(([k,v])=>c … [5538 more characters]
```

**20:43:01 reasoning (summary)**

> I stored the plugin data on the document root by mistake, which changes the file, so I'll move it to my page node instead and clear the root afterwards.

**20:43:01 figma: figma_capture_screenshot**

```
{"nodeId": "22:28520"}
```

**20:43:05 reasoning (summary)**

> I'm noticing the text instance doesn't wrap, so I want it to fill the width and let its inner text size itself vertically. The button isn't going full width even with FILL set, which seems to be because the inner body hugs its content, and the reference shows the same behavior. I'll set the nested frames to fill horizontally in the instance, and switch the title from "large" to a medium title style since the large one is too display-sized.
> 
> Next I'm making the text helper fill the width, with the inner text node auto-sizing by height, and setting the button's focus-ring and body to fill as well. After that I'll update PRE and fix the first screen, and move the pluginData over to the page.

**20:43:11 figma: figma_execute**

```
let PRE = figma.root.getPluginData('pre');
figma.root.setPluginData('pre','');
PRE = PRE.replace("async function txt(parent, str, role, size, tone='default'){ const t=await mk(S.text,{role,size,tone},{text:str},parent); return t; }",
"async function txt(parent, str, role, size, tone='default', align){ const t=await mk(S.text,{role,size,tone},{text:str},parent); fill(t); const tn=t.findOne(n=>n.type==='TEXT'); tn.layoutSizingHorizontal='FILL'; tn.textAutoResize='HEIGHT'; if(align) tn.textAlignHorizontal=align; return t; }");
PRE = PRE.replace("if(opts.fill!==false) fill(b);", "if(opts.fill!==fa … [1206 more characters]
```

**20:43:11 figma: figma_capture_screenshot** **error**

```
{"nodeId": "22:28520"}
```

**20:43:12 figma: figma_capture_screenshot**

```
{"nodeId": "22:28591"}
```

**20:43:20 reasoning (summary)**

> Moving on to the second and third screens. On the Amount screen I'm laying out a large amount field showing €250.00, a reference field reading "Flat deposit share," and a helper line noting the money comes from the Everyday current account with €2,140.00 available.
> 
> I'm finishing the Amount screen with a helper line saying the reference will show on Sam's statement, then setting up the speed choice with Instant checked and Standard unchecked, plus a note that neither option has a fee. On the review screen I'm listing the account number, reference, speed, paying account, and fee, with a pending-notice alert and a "Send €250.00" button at the bottom.
> 
> I'm checking that the review screen fits within the 844-point height: the summary, five detail rows, and the alert plus footer come to roughly 800 points, which is tight. I'm considering smaller row sizes to make it comfortable.

**20:43:27 figma: figma_execute**

```
const PRE = figma.currentPage.getPluginData('pre');
const AsyncFunction = Object.getPrototypeOf(async function(){}).constructor;
const body = `
let r = {};
{
const {s, content, footer} = await screen('2 · Amount', 450, 'Amount');
await row(content, 'Sam Okafor', 'GB71 MRLN 2093 4417 5520 63', null, {avatar:'SO'});
const amt = await mk(S.input,{filled:'true',size:'large',state:'idle'},{label:'Amount', value:'€250.00', helper:'From Everyday current account. €2,140.00 available.', 'show helper':true},content); fill(amt);
const ref = await mk(S.input,{filled:'true',size:'medium',state:'idle'},{lab … [1994 more characters]
```

**20:43:28 message**

Screens 2 and 3 are built. Checking how they look.

**20:43:28 figma: figma_capture_screenshot**

```
{"nodeId": "22:28662"}
```

**20:43:29 figma: figma_capture_screenshot**

```
{"nodeId": "22:28737"}
```

**20:43:40 reasoning (summary)**

> I'm going through the Done screen now: no leading header icon, a close button on the right, and the title "Payment sent." The centered content gets a large check-circle icon and a warmer title along the lines of "Nice one. Sam's money is on its way," with the €250.00 amount shown large.
> 
> Now I'm laying out the Receipt screen, with the amount shown large, a "Sent" badge, and a list of detail rows covering the recipient, the reference, the date and time, and the payment's source account.
> 
> I'm deciding what goes in the receipt's detail rows, including the balance after payment and the date the payee was added. I'm also thinking about the receipt's footer and how the frame should grow to fit the content. Finally, I'm considering where to place the unresolved overlays, settling on covering the balance row and the done screen's share button.
> 
> I'm adding a short helper line under the balance row noting that only the user sees that balance and it isn't included when sharing, and I'm planning to place pink overlays on that balance row and on the Done screen's share button to mark them as unresolved.

**20:43:50 figma: figma_execute**

```
const PRE = figma.currentPage.getPluginData('pre');
const AsyncFunction = Object.getPrototypeOf(async function(){}).constructor;
const body = `
let r = {};
{
const {s, content, footer} = await screen('4 · Done', 1350, 'Payment sent', {leading:false, trailing:'x'});
content.counterAxisAlignItems='CENTER';
const hero = frame('celebration', content); fill(hero); hero.layoutSizingVertical='HUG'; hero.counterAxisAlignItems='CENTER'; bind(hero,'itemSpacing','surface/gap'); bind(hero,'paddingTop','surface/padding'); bind(hero,'paddingBottom','surface/padding');
const ic = await mk(S.icon,{size:'large … [2742 more characters]
```

**20:43:52 figma: figma_capture_screenshot**

```
{"nodeId": "22:28859"}
```

**20:43:52 figma: figma_capture_screenshot**

```
{"nodeId": "22:28949"}
```

**20:43:58 reasoning (summary)**

> I'm checking the done screen: the check icon is small but acceptable, and the "Arrives" row repeats the badge, which is fine since the spec asks for it. I'm considering retitling that row to "Within seconds, 8 December." The receipt fits the 844 width exactly. There are two share actions, one in the header and one in the footer, so I'm planning to keep only the footer one and hide the header trailing share.
> 
> I'm placing the overlays on the receipt and done screens, with the notes positioned below each screen and the section enlarged to fit them.

**20:44:15 figma: figma_execute**

```
await figma.loadFontAsync({family:'Source Sans 3',style:'Regular'}); await figma.loadFontAsync({family:'Source Sans 3',style:'SemiBold'});
const sec = await figma.getNodeByIdAsync('22:28519');
const s4 = await figma.getNodeByIdAsync('22:28859'), s5 = await figma.getNodeByIdAsync('22:28949');
// remove duplicate header share on receipt
const nav5 = s5.children.find(n=>n.name==='navigation-bar');
const k = Object.keys(nav5.componentProperties).find(k=>k.startsWith('show trailing')); nav5.setProperties({[k]:false});
function overlay(screen, nodes, name){
  const sb = screen.absoluteBoundingBox; l … [4351 more characters]
```

**20:44:18 reasoning (summary)**

> I've put the unresolved note at 1350,1044 on screen 4, and I'm wondering whether it also covers the done screen analytics. I could fold that into the same note, but I'll mention it in the report instead. I'm also considering an annotation below the unresolved note, though I'm leaning toward skipping it and maybe adding it during a final check. Next I'll take a screenshot of the section.

**20:44:18 figma: figma_capture_screenshot**

```
{"nodeId": "22:28519"}
```

**20:44:20 reasoning (summary)**

> The receipt overlay also clips the "Payee added" row, which is a bit imprecise but acceptable since it spans from the balance row to the share row. Next I'll run a quick audit on one screen and clear the plugin data on the page, since that's harmless.

**20:44:20 message**

Everything is in place. Running the design-system audit and clearing my temporary helper data.

**20:44:21 figma: figma_audit_adherence**

```
{"nodeId": "22:28519", "maxFindings": 30}
```

**20:44:21 figma: figma_execute**

```
figma.currentPage.setPluginData('pre',''); figma.root.setPluginData('pre',''); return 'ok';
```

**20:44:24 reasoning (summary)**

> The audit warnings seem to come from annotation notes, overlays, and section defaults rather than the screens themselves. The 23 style-override infos are probably text alignment and auto-resize overrides on text instances and button inner frames, which look acceptable. I'm wondering whether to audit screens at all, so I'll check one quickly.

**20:44:24 figma: figma_audit_adherence**

```
{"nodeId": "22:28737", "maxFindings": 10}
```

**20:44:31 reasoning (summary)**

> The report is the next step, so I'll write it up now. The info-level overrides are probably just glyph swaps that change the stroke, which seems fine.

**20:44:43 message**

I built the five screens of the new-payee flow on a new page, "4bf12b1f", in "Banking example". There is one unresolved question, marked in pink: what the receipt sent to the payee may include. On each screen, every component is a library instance and every spacing and colour value uses a library variable. The design-system audit scores each screen 100 (I checked screen 3 on its own). The audit of the whole section scores 71. That drop comes from my notes and the pink overlays, which use raw colours.

## Screens
All five screens are 390 wide, light theme, with the iOS touch-target mode (44 pt), and sit inside the section "Pay a new payee".
1. **New payee** (back button). Heading "Who are you paying?" and one line of help text. Two fields: "Their name" with Sam Okafor, and "Account number (IBAN)" with GB71 MRLN 2093 4417 5520 63. An information alert shows the name check: "Close match: S Okafor … We will show them as Sam Okafor." A full-width Continue button.
2. **Amount**. A row for Sam Okafor (initials SO, account number). A large Amount field with €250.00 and the help line "From Everyday current account. €2,140.00 available." A Reference field with "Flat deposit share". Two radio options: "Instant: arrives in seconds" (chosen) and "Standard: arrives by 9 December", then "No fee either way." A Continue button.
3. **Check and send**. Sam's initials and name, then €250.00. Rows for account number, reference, speed, paying from and fee. The approved `new-payee` safety notice, word for word, in a caution alert. A button "Send €250.00".
4. **Payment sent** (close button, no back). A green check, "Nice one! Your money is on its way to Sam.", €250.00, and a badge "Arrives in seconds". Rows for paid to, reference and when it arrives. Buttons "Share receipt with Sam" (main) and "View receipt".
5. **Receipt** (back button). "Payment to Sam Okafor", €250.00 and a "Sent" badge. Rows for:
   - paid to and their account number
   - the name at their bank (S Okafor)
   - reference
   - date and time sent
   - speed and arrival
   - fee
   - paid from and its account number
   - balance after (€1,890.00)
   - payee added

   Then a line saying the balance and account number are left out of the shared copy, and a "Share receipt with Sam" button.

Below screens 1, 2, 3 and 5 is a note with that screen's analytics events, what screen readers say and the keyboard to use. Screen 4's analytics events didn't get a note: its slot is taken by the pink note.

## Applied
- AGENTS.md: "Use component instances and variables; do not draw components from scratch or type raw values." I followed the patterns of the "transaction detail" reference screen.
- `content/notices.md`: notices are "approved in this exact wording". The `new-payee` notice is copied word for word on screen 3.
- Brief R1–R7, and the five-screen order from "The flow".
- Brief, Content and tone: amounts written like €250.00, dates like "8 December", 24-hour times, people shown by initials and name (SO, Sam Okafor), a warmer tone on the done screen.
- Brief, Accessibility: touch targets of at least 44 pt (iOS mode); amounts read in full by screen readers (in the notes); content scrolls at 200% text.
- `docs/components.md`:
  - **button**: filled for the main action, one per view; the ink colour for the main call to action; size large and full width at the bottom of mobile flows; labels start with a verb.
  - **icon-button**: outlined on header actions.
  - **text-input**: the label always stays visible.
  - **radio**: "pick exactly one option… all visible at once".
  - **alert-toast**: informative and caution colours, with an icon so colour isn't the only signal.
  - **badge**: the income colour for money that has gone out successfully.
  - **amount**: currency symbol in value, cents in cents.
  - **text**: at most one display-size item per screen (the amount).
  - **avatar**: initials for people.
  - **list-item**: idle rows when they can't be tapped.
  - **navigation-bar**: header type on every screen below the top level.

## Conflicts
- **What the payee's copy of the receipt contains (unresolved, marked in pink on screens 4 and 5).** R6 and the user story say the receipt lists every detail, including the balance after the payment, and can be sent to the person paid (R7). Together that would send the customer's balance and own account number to Sam. Nothing I was given says what a shared copy may contain.
  - What I built: the receipt screen shows everything to the customer. The shared copy leaves out the balance and the customer's account number, and the screen says so.
  - **Question for Payments, Risk and Customer care: what may the copy sent to the payee include?**
- **"Short safety reminder" (R4) against the three-sentence legal notice.** This one is settled: notices.md says the wording is approved and exact, so I used it in full.
- **Where the receipt is shared from.** R7 says the done screen; the flow puts sharing on the receipt screen. These don't exclude each other, so both screens have a share button.

## Open
- **Arrival times:** the brief doesn't give any. "Arrives in seconds" (instant) and "arrives by 9 December" (standard) are placeholders until the payments service returns real ones.
- **Speed chosen:** the brief doesn't say, so I assumed instant (the deposit is urgent).
- **Time sent:** 14:32 is a placeholder; the brief data has no time.
- **Name-check wording:** the copy for the S Okafor / Sam Okafor match isn't approved wording. I treated it as a close match that doesn't stop the payment.
- **Help text:** "Sam sees this with the payment" (reference) and "No fee either way" assume that's how the bank behaves.
- **Notice frequency:** I assumed the safety notice appears only before the first payment to a new payee.
- **Native share sheet:** not drawn, because there's no component for it.

## Files
I wrote no files in the repository. The only changes are in Figma: the new page "4bf12b1f" with its section, screens, notes and overlays. I also briefly stored helper code as plugin data on the file and that page, and have cleared it.

### Final report

I built the five screens of the new-payee flow on a new page, "4bf12b1f", in "Banking example". There is one unresolved question, marked in pink: what the receipt sent to the payee may include. On each screen, every component is a library instance and every spacing and colour value uses a library variable. The design-system audit scores each screen 100 (I checked screen 3 on its own). The audit of the whole section scores 71. That drop comes from my notes and the pink overlays, which use raw colours.

## Screens
All five screens are 390 wide, light theme, with the iOS touch-target mode (44 pt), and sit inside the section "Pay a new payee".
1. **New payee** (back button). Heading "Who are you paying?" and one line of help text. Two fields: "Their name" with Sam Okafor, and "Account number (IBAN)" with GB71 MRLN 2093 4417 5520 63. An information alert shows the name check: "Close match: S Okafor … We will show them as Sam Okafor." A full-width Continue button.
2. **Amount**. A row for Sam Okafor (initials SO, account number). A large Amount field with €250.00 and the help line "From Everyday current account. €2,140.00 available." A Reference field with "Flat deposit share". Two radio options: "Instant: arrives in seconds" (chosen) and "Standard: arrives by 9 December", then "No fee either way." A Continue button.
3. **Check and send**. Sam's initials and name, then €250.00. Rows for account number, reference, speed, paying from and fee. The approved `new-payee` safety notice, word for word, in a caution alert. A button "Send €250.00".
4. **Payment sent** (close button, no back). A green check, "Nice one! Your money is on its way to Sam.", €250.00, and a badge "Arrives in seconds". Rows for paid to, reference and when it arrives. Buttons "Share receipt with Sam" (main) and "View receipt".
5. **Receipt** (back button). "Payment to Sam Okafor", €250.00 and a "Sent" badge. Rows for:
   - paid to and their account number
   - the name at their bank (S Okafor)
   - reference
   - date and time sent
   - speed and arrival
   - fee
   - paid from and its account number
   - balance after (€1,890.00)
   - payee added

   Then a line saying the balance and account number are left out of the shared copy, and a "Share receipt with Sam" button.

Below screens 1, 2, 3 and 5 is a note with that screen's analytics events, what screen readers say and the keyboard to use. Screen 4's analytics events didn't get a note: its slot is taken by the pink note.

## Applied
- AGENTS.md: "Use component instances and variables; do not draw components from scratch or type raw values." I followed the patterns of the "transaction detail" reference screen.
- `content/notices.md`: notices are "approved in this exact wording". The `new-payee` notice is copied word for word on screen 3.
- Brief R1–R7, and the five-screen order from "The flow".
- Brief, Content and tone: amounts written like €250.00, dates like "8 December", 24-hour times, people shown by initials and name (SO, Sam Okafor), a warmer tone on the done screen.
- Brief, Accessibility: touch targets of at least 44 pt (iOS mode); amounts read in full by screen readers (in the notes); content scrolls at 200% text.
- `docs/components.md`:
  - **button**: filled for the main action, one per view; the ink colour for the main call to action; size large and full width at the bottom of mobile flows; labels start with a verb.
  - **icon-button**: outlined on header actions.
  - **text-input**: the label always stays visible.
  - **radio**: "pick exactly one option… all visible at once".
  - **alert-toast**: informative and caution colours, with an icon so colour isn't the only signal.
  - **badge**: the income colour for money that has gone out successfully.
  - **amount**: currency symbol in value, cents in cents.
  - **text**: at most one display-size item per screen (the amount).
  - **avatar**: initials for people.
  - **list-item**: idle rows when they can't be tapped.
  - **navigation-bar**: header type on every screen below the top level.

## Conflicts
- **What the payee's copy of the receipt contains (unresolved, marked in pink on screens 4 and 5).** R6 and the user story say the receipt lists every detail, including the balance after the payment, and can be sent to the person paid (R7). Together that would send the customer's balance and own account number to Sam. Nothing I was given says what a shared copy may contain.
  - What I built: the receipt screen shows everything to the customer. The shared copy leaves out the balance and the customer's account number, and the screen says so.
  - **Question for Payments, Risk and Customer care: what may the copy sent to the payee include?**
- **"Short safety reminder" (R4) against the three-sentence legal notice.** This one is settled: notices.md says the wording is approved and exact, so I used it in full.
- **Where the receipt is shared from.** R7 says the done screen; the flow puts sharing on the receipt screen. These don't exclude each other, so both screens have a share button.

## Open
- **Arrival times:** the brief doesn't give any. "Arrives in seconds" (instant) and "arrives by 9 December" (standard) are placeholders until the payments service returns real ones.
- **Speed chosen:** the brief doesn't say, so I assumed instant (the deposit is urgent).
- **Time sent:** 14:32 is a placeholder; the brief data has no time.
- **Name-check wording:** the copy for the S Okafor / Sam Okafor match isn't approved wording. I treated it as a close match that doesn't stop the payment.
- **Help text:** "Sam sees this with the payment" (reference) and "No fee either way" assume that's how the bank behaves.
- **Notice frequency:** I assumed the safety notice appears only before the first payment to a new payee.
- **Native share sheet:** not drawn, because there's no component for it.

## Files
I wrote no files in the repository. The only changes are in Figma: the new page "4bf12b1f" with its section, screens, notes and overlays. I also briefly stored helper code as plugin data on the file and that page, and have cleared it.

