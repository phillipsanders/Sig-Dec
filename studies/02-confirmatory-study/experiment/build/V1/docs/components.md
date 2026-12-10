# Harbor components

Generated from the component descriptions in the Figma file "Banking example" (page `components`). Do not edit by hand; re-export from Figma.

## Actions

### `button`

Node `5:4788` · 45 variants

| Property | Type | Values / default |
|---|---|---|
| label | text | Continue |
| leading icon | boolean | False |
| trailing icon | boolean | False |
| leading glyph | instance swap |  |
| trailing glyph | instance swap |  |
| emphasis | variant | filled, outlined, ghost |
| size | variant | small, medium, large |
| state | variant | idle, hover, pressed, focused, disabled |

**PURPOSE**

- Starts an action: moves a flow forward, submits a form, opens a sheet or runs a task.

**USE INSTEAD**

- To go to another screen or page without acting, use link.
- For an action shown as an icon only, use icon-button.
- To filter a list, use filter-pill. To switch views, use tab.

**CHOOSING VARIANTS**

- emphasis=filled for the main action of a screen or sheet. Use one per view.
- emphasis=outlined for secondary actions next to a filled button, or for a stand-alone alternative such as another sign-in method.
- emphasis=ghost for low-emphasis actions in toolbars, cards and rows.
- size=large for full-width actions at the bottom of a screen, medium in content, small in dense rows and cards.
- state: idle, hover, pressed, focused, disabled. Each variant pins its semantic/state mode.
- leading icon and trailing icon add a glyph before or after the label.

**MODES**

- primitive/expression sets the colour family. ink for the main call to action, brand for compact primary actions, neutral for quiet ones, destructive for actions that remove data or money, income and outgoings where the action is about money in or out.
- primitive/theme light and dark.
- primitive/os sets the touch target: web 32, iOS 44, Android 48.
- semantic/size and semantic/state are pinned per variant.

**DO**

- Start the label with a verb and keep it short.
- Keep the button at full width at the bottom of mobile flows.
- Use the disabled state only when the reason is visible nearby.

**DON'T**

- Do not place two filled buttons side by side.
- Do not change colours by detaching: change the expression mode.
- Do not remove the touch-target container.

**COMPOSITION**

- Root: touch-target container, min width and height bound to action/touch-target.
- focus-ring: wrapper with an outside stroke in action/focus-ring, width action/focus-width, radius action/radius. Transparent except in the focused state.
- body: height action/height, padding action/padding-inline, gap action/gap, radius action/radius, fill action/{emphasis}/background, outlined border action/outlined/border at action/border-width.
- icon-leading and icon-trailing: glyph instances sized by action/icon-size, stroke action/{emphasis}/content.
- label: text in action/{emphasis}/content.

**BUILD NOTES**

- Actions group tokens only.
- Text styles: small body/small/semibold, medium body/medium/semibold, large body/large/semibold.

**DOCS**

- No information

### `icon-button`

Node `5:5014` · 45 variants

| Property | Type | Values / default |
|---|---|---|
| glyph | instance swap |  |
| emphasis | variant | filled, outlined, ghost |
| size | variant | small, medium, large |
| state | variant | idle, hover, pressed, focused, disabled |

**PURPOSE**

- Runs an action shown by an icon alone, such as back, search, edit or notifications.

**USE INSTEAD**

- When there is room for a label, use button.
- For the raised centre action of the bottom bar, use navigation-bar.
- For a tappable row, use list-item.

**CHOOSING VARIANTS**

- emphasis=filled for a primary action such as next or add.
- emphasis=outlined for header actions on the ground surface, such as back and search.
- emphasis=ghost inside cards and rows.
- size small, medium or large, square: action/icon-size plus action/padding-icon on each side.
- state: idle, hover, pressed, focused, disabled, each pinning semantic/state.

**MODES**

- primitive/expression sets the colour family (ink, brand, neutral, destructive and the others).
- primitive/theme light and dark.
- primitive/os sets the touch target: web 32, iOS 44, Android 48.
- semantic/size and semantic/state are pinned per variant.

**DO**

- Give every icon-button an accessible name that says what it does.
- Use glyphs whose meaning is widely understood.

**DON'T**

- Do not use an icon-button for an action people may not recognise from the glyph alone.
- Do not remove the touch-target container.

**COMPOSITION**

- Root: touch-target container bound to action/touch-target.
- focus-ring: outside stroke action/focus-ring at action/focus-width, radius action/radius.
- body: padding action/padding-icon, radius action/radius, fill action/{emphasis}/background, outlined border action/outlined/border.
- icon: glyph sized by action/icon-size, stroke action/{emphasis}/content (instance-swap property glyph).

**BUILD NOTES**

- Actions group tokens only. Kept as its own set beside button so each set stays at 45 variants.

**DOCS**

- No information

### `link`

Node `5:5105` · 15 variants

| Property | Type | Values / default |
|---|---|---|
| label | text | See all |
| trailing icon | boolean | False |
| trailing glyph | instance swap |  |
| size | variant | small, medium, large |
| state | variant | idle, hover, pressed, focused, disabled |

**PURPOSE**

- Takes people to another screen, section or page. Used in text and as section actions such as See all or Manage.

**USE INSTEAD**

- To run an action or submit, use button.
- For a whole tappable row, use list-item.
- To switch between views in place, use tab.

**CHOOSING VARIANTS**

- size matches the surrounding text: small next to body/small, medium next to body/medium, large next to body/large.
- state: idle, hover and pressed (underlined), focused, disabled.
- trailing icon adds a chevron or arrow after the label.

**MODES**

- primitive/expression sets the colour: brand for most links, ink inside dark-on-light headings, neutral for quiet ones.
- primitive/theme light and dark.
- primitive/os sets the touch target: web 32, iOS 44, Android 48.
- semantic/size and semantic/state are pinned per variant.

**DO**

- Write the label as the destination or what people will find there.
- Keep a link on one line.

**DON'T**

- Do not use a link where a button runs an action.
- Do not use vague labels such as Click here.

**COMPOSITION**

- Root: touch-target container bound to action/touch-target.
- focus-ring: outside stroke action/focus-ring at action/focus-width, radius action/radius.
- body: gap action/gap; label in action/link/content with bold text styles (bold-underline on hover and pressed); trailing glyph sized by action/icon-size.

**BUILD NOTES**

- Actions group tokens only.

**DOCS**

- No information

## Controls

### `checkbox`

Node `5:5394` · 54 variants

| Property | Type | Values / default |
|---|---|---|
| label | text | Remember this device |
| show label | boolean | True |
| checked | variant | false, true, indeterminate |
| size | variant | small, medium, large |
| state | variant | idle, hover, pressed, focused, disabled, invalid |

**PURPOSE**

- Lets people turn an option on or off, or pick several options from a list.

**USE INSTEAD**

- To pick exactly one option from a set, use radio.
- To run an action straight away, use button.
- To filter a list, use filter-pill.

**CHOOSING VARIANTS**

- checked=false or true for an option. checked=indeterminate on a parent whose children are partly selected.
- size matches the label text: small, medium or large.
- state: idle, hover, pressed, focused, disabled, invalid (when the option is required and missing).
- show label off only when a visible label sits elsewhere, such as in a list-item.

**MODES**

- primitive/expression sets the selected colour (brand by default).
- primitive/theme light and dark.
- primitive/os sets the touch target: web 32, iOS 44, Android 48.
- semantic/size and semantic/state are pinned per variant.

**DO**

- Write labels as a positive statement.
- Let the label toggle the box too: the whole row is the target.

**DON'T**

- Do not use a checkbox to start an action.
- Do not pre-select options people did not choose.

**COMPOSITION**

- Root: touch-target container bound to control/touch-target, gap control/gap.
- focus-ring: outside stroke control/focus-ring at control/focus-width, radius control/radius.
- box: control/box-size, radius control/radius, fill control/box/background or background-checked, border control/box/border or border-checked at control/border-width.
- indicator: check or minus glyph sized by control/indicator-size, stroke control/indicator.
- label: text in control/label (text property label, boolean show label).

**BUILD NOTES**

- Controls group tokens only.

**DOCS**

- No information

### `radio`

Node `5:5557` · 36 variants

| Property | Type | Values / default |
|---|---|---|
| label | text | Monthly |
| show label | boolean | True |
| checked | variant | false, true |
| size | variant | small, medium, large |
| state | variant | idle, hover, pressed, focused, disabled, invalid |

**PURPOSE**

- Lets people pick exactly one option from a short set that is all visible at once.

**USE INSTEAD**

- To pick several options, or turn one option on or off, use checkbox.
- For a long list of options, use select.
- To switch views, use tab.

**CHOOSING VARIANTS**

- checked=true for the chosen option, false for the others.
- size matches the label text: small, medium or large.
- state: idle, hover, pressed, focused, disabled, invalid.
- show label off only when a visible label sits elsewhere, such as in a list-item.

**MODES**

- primitive/expression sets the selected colour (brand by default).
- primitive/theme light and dark.
- primitive/os sets the touch target: web 32, iOS 44, Android 48.
- semantic/size and semantic/state are pinned per variant.

**DO**

- Keep two to six options in a group.
- Order options in a logical sequence.

**DON'T**

- Do not use a single radio on its own.
- Do not use radios to start an action.

**COMPOSITION**

- Root: touch-target container bound to control/touch-target, gap control/gap.
- focus-ring: outside stroke control/focus-ring, radius control/radius-round.
- box: control/box-size, radius control/radius-round, fill control/box/background, border control/box/border or border-checked.
- dot: control/radio-dot-size, fill control/radio-dot.
- label: text in control/label.

**BUILD NOTES**

- Controls group tokens only.

**DOCS**

- No information

## Fields

### `text-input`

Node `5:6026` · 36 variants

| Property | Type | Values / default |
|---|---|---|
| label | text | First name |
| value | text | Robert |
| helper | text | Helper text |
| show helper | boolean | False |
| leading icon | boolean | False |
| leading glyph | instance swap |  |
| trailing icon | boolean | False |
| trailing glyph | instance swap |  |
| filled | variant | false, true |
| size | variant | small, medium, large |
| state | variant | idle, hover, pressed, focused, disabled, invalid |

**PURPOSE**

- Lets people type a short value: a name, an email address, an amount or a reference.

**USE INSTEAD**

- To pick from a fixed list, use select.
- For a one-time code, use otp-input.
- To filter a list, use filter-pill.

**CHOOSING VARIANTS**

- filled=false shows the placeholder; filled=true shows a value.
- size=medium for forms on mobile, small in dense layouts, large for a single prominent input.
- state: idle, hover, pressed, focused, disabled, invalid. The invalid state turns the border and helper text to the destructive colour.
- leading icon for a search or currency glyph, trailing icon for a show or clear control.
- show helper adds help or error text below.

**MODES**

- primitive/theme light and dark.
- semantic/size and semantic/state are pinned per variant.
- Fields do not use primitive/expression: the invalid state carries the error colour.

**DO**

- Keep the label visible at all times.
- Write error text that says how to fix the value.
- Match the keyboard to the value, such as numeric for amounts.

**DON'T**

- Do not use the placeholder as the label.
- Do not disable a field to show a fixed value: show it as text instead.

**COMPOSITION**

- Root: vertical stack with gap field/label-gap.
- focus-ring: outside stroke field/focus-ring at field/focus-width, radius field/radius.
- body: height field/height, padding field/padding-inline, gap field/gap, radius field/radius, fill field/background, border field/border at field/border-width.
- text: label (field/label) above the value (field/content) or placeholder (field/placeholder); cursor line in field/cursor, visible when focused.
- icons: glyphs sized by field/icon-size in field/icon.
- helper: text in field/helper.

**BUILD NOTES**

- Fields group tokens only. The label sits inside the field, as in the Harbor app screens.

**DOCS**

- No information

### `select`

Node `5:6459` · 36 variants

| Property | Type | Values / default |
|---|---|---|
| label | text | Account |
| value | text | Everyday account |
| helper | text | Helper text |
| show helper | boolean | False |
| leading icon | boolean | False |
| leading glyph | instance swap |  |
| filled | variant | false, true |
| size | variant | small, medium, large |
| state | variant | idle, hover, pressed, focused, disabled, invalid |

**PURPOSE**

- Lets people pick one value from a list that opens in a menu, such as an account, a country or a currency.

**USE INSTEAD**

- For two to six options that fit on screen, use radio.
- To type a free value, use text-input.
- To switch views, use tab.

**CHOOSING VARIANTS**

- filled=false shows the placeholder; filled=true shows the chosen value.
- size small, medium or large, matching nearby fields.
- state: idle, hover, pressed, focused, disabled, invalid.
- leading icon shows a glyph for the kind of value; the chevron is always shown.

**MODES**

- primitive/theme light and dark.
- semantic/size and semantic/state are pinned per variant.
- Fields do not use primitive/expression: the invalid state carries the error colour.

**DO**

- Keep the label visible.
- Order options in a way people expect: alphabetical, or most used first.

**DON'T**

- Do not use a select for fewer than three options.
- Do not start an action when a value is picked.

**COMPOSITION**

- Same structure as text-input without the cursor: focus-ring, body, label, value or placeholder, helper.
- icon-trailing: chevron-down sized by field/icon-size in field/icon.
- Menu options use field/option/background, field/option/content and field/option/selected.

**BUILD NOTES**

- Fields group tokens only.

**DOCS**

- No information

### `.otp-cell`

Node `5:6550` · 30 variants

| Property | Type | Values / default |
|---|---|---|
| digit | text | 5 |
| filled | variant | false, true |
| size | variant | small, medium, large |
| state | variant | idle, hover, focused, disabled, invalid |

**PURPOSE**

- One cell of an otp-input. Hidden building block.

**USE INSTEAD**

- Use otp-input.

**CHOOSING VARIANTS**

- Set by otp-input: filled, size and state per cell.

**MODES**

- semantic/size and semantic/state are pinned per variant.

**DO**

- No information

**DON'T**

- No information

**COMPOSITION**

- Cell sized by field/otp-cell, radius field/radius, fill field/background, border field/border at field/border-width; digit in field/content or cursor in field/cursor; focus ring in field/focus-ring.

**BUILD NOTES**

- Fields group tokens only. The leading dot keeps it out of the published library.

**DOCS**

- No information

### `otp-input`

Node `5:6983` · 24 variants

| Property | Type | Values / default |
|---|---|---|
| helper | text | Helper text |
| show helper | boolean | False |
| length | variant | 4, 6 |
| size | variant | small, medium, large |
| state | variant | idle, focused, invalid, disabled |

**PURPOSE**

- Lets people enter a short one-time code, one digit per cell.

**USE INSTEAD**

- For other short values, use text-input.
- For a PIN pad with a keypad, compose otp-input with the system keyboard.

**CHOOSING VARIANTS**

- length=4 or 6 to match the code that is sent.
- size=large on a dedicated code screen, medium inside a sheet, small in dense layouts.
- state: idle, focused (next empty cell active), invalid, disabled.
- Each cell is a .otp-cell instance: change filled and the digit per cell.
- show helper adds help or error text below.

**MODES**

- primitive/theme light and dark.
- semantic/size and semantic/state are pinned per variant; each cell keeps its own state.

**DO**

- Move focus to the next cell as each digit is entered.
- Accept a pasted code into all cells at once.
- Show a numeric keyboard.

**DON'T**

- Do not clear the cells on an error without saying why.
- Do not mix letters and digits unless the code contains both.

**COMPOSITION**

- cells: .otp-cell instances with gap field/otp-gap.
- helper: text in field/helper, gap field/label-gap.

**BUILD NOTES**

- Fields group tokens only.

**DOCS**

- No information

## Navigation

### `tab`

Node `5:8499` · 30 variants

| Property | Type | Values / default |
|---|---|---|
| label | text | Overview |
| show icon | boolean | False |
| glyph | instance swap |  |
| selected | variant | false, true |
| size | variant | small, medium, large |
| state | variant | idle, hover, pressed, focused, disabled |

**PURPOSE**

- Switches between views of the same content in place, such as periods of a chart or sections of an account.

**USE INSTEAD**

- To filter a list by one or more values, use filter-pill.
- To move between the main areas of the app, use navigation-bar.
- To go to another screen, use link.

**CHOOSING VARIANTS**

- selected=true for the current view; only one tab in a group is selected.
- size matches the content below: small in cards, medium on screens, large for top-level views.
- state: idle, hover, pressed, focused, disabled.
- show icon adds a glyph before the label.

**MODES**

- primitive/expression sets the selected colour and indicator (brand by default, ink for a darker look).
- primitive/theme light and dark.
- primitive/os sets the touch target: web 32, iOS 44, Android 48.
- semantic/size and semantic/state are pinned per variant.

**DO**

- Keep tab labels to one or two words.
- Keep the same set of tabs in the same order.

**DON'T**

- Do not use tabs for steps in a sequence.
- Do not use more than five tabs in a row on mobile.

**COMPOSITION**

- Root: touch-target container bound to navigation/touch-target.
- focus-ring: outside stroke navigation/focus-ring at navigation/focus-width, radius navigation/item-radius.
- body: fill navigation/item/background, radius navigation/item-radius; content padding navigation/item-padding, gap navigation/item-gap.
- icon and label in navigation/item/content or content-selected; indicator in navigation/item/indicator-selected at navigation/indicator-height.

**BUILD NOTES**

- Navigation group tokens only.

**DOCS**

- No information

### `filter-pill`

Node `5:8680` · 30 variants

| Property | Type | Values / default |
|---|---|---|
| label | text | Top-ups |
| show icon | boolean | False |
| glyph | instance swap |  |
| selected | variant | false, true |
| size | variant | small, medium, large |
| state | variant | idle, hover, pressed, focused, disabled |

**PURPOSE**

- Narrows a list to the items that match, such as all, top-ups, withdrawals or returns.

**USE INSTEAD**

- To switch between views, use tab.
- For a status label that is not tappable, use badge.
- To run an action, use button.

**CHOOSING VARIANTS**

- selected=true for active filters. A group can allow one or several selected pills.
- size small in dense toolbars, medium by default, large on tablet layouts.
- state: idle, hover, pressed, focused, disabled.
- show icon adds a glyph, such as a check on selected pills.

**MODES**

- primitive/expression sets the selected colours: ink as in the Harbor app, or brand.
- primitive/theme light and dark.
- primitive/os sets the touch target: web 32, iOS 44, Android 48.
- semantic/size and semantic/state are pinned per variant.

**DO**

- Put an All pill first when filters are exclusive.
- Let the row of pills scroll sideways rather than wrap on mobile.

**DON'T**

- Do not use filter pills for navigation between screens.
- Do not mix exclusive and multi-select pills in one row.

**COMPOSITION**

- Root: touch-target container bound to navigation/touch-target.
- focus-ring: outside stroke navigation/focus-ring, radius navigation/pill-radius.
- body: height navigation/pill-height, padding navigation/pill-padding-inline, gap navigation/pill-gap, radius navigation/pill-radius, fill navigation/pill/background or background-selected, border navigation/pill/border or border-selected at navigation/border-width.
- icon and label in navigation/pill/content or content-selected.

**BUILD NOTES**

- Navigation group tokens only.

**DOCS**

- No information

### `.bar-item`

Node `5:8891` · 30 variants

| Property | Type | Values / default |
|---|---|---|
| label | text | Home |
| glyph | instance swap |  |
| selected | variant | false, true |
| size | variant | small, medium, large |
| state | variant | idle, hover, pressed, focused, disabled |

**PURPOSE**

- One destination in the bottom tab bar. Hidden building block.

**USE INSTEAD**

- Use navigation-bar.

**CHOOSING VARIANTS**

- Set by navigation-bar: selected, size and state per item.

**MODES**

- semantic/size and semantic/state are pinned per variant; primitive/os sets the touch target.

**DO**

- No information

**DON'T**

- No information

**COMPOSITION**

- Touch-target root, focus ring, body with padding navigation/item-padding; icon, label and dot (navigation/dot-size, navigation/item/indicator-selected).

**BUILD NOTES**

- Navigation group tokens only. The leading dot keeps it out of the published library.

**DOCS**

- No information

### `navigation-bar`

Node `5:9054` · 6 variants

| Property | Type | Values / default |
|---|---|---|
| title | text | Activity |
| show leading | boolean | True |
| show trailing | boolean | True |
| show centre action | boolean | True |
| type | variant | tab-bar, header |
| size | variant | small, medium, large |

**PURPOSE**

- Frames every screen: the bottom tab bar moves between the main areas of the app, the top header names the screen and holds its back and screen actions.

**USE INSTEAD**

- To switch views inside a screen, use tab.
- To filter a list, use filter-pill.
- For an action inside the content, use button or icon-button.

**CHOOSING VARIANTS**

- type=tab-bar at the bottom of top-level screens, with four destinations and the raised centre action.
- type=header at the top of every screen below the top level.
- size small, medium or large sets heights, padding and title size.
- show leading, show trailing and show centre action turn parts on or off. Swap the glyphs and labels of items per product area.

**MODES**

- primitive/expression on the root sets the selected item colour and the centre action (brand by default).
- semantic/elevation is pinned to raised on type=tab-bar.
- primitive/theme light and dark.
- primitive/os sets the touch target of every item: web 32, iOS 44, Android 48.
- semantic/size is pinned per variant.

**DO**

- Keep the same four destinations in the same order on every top-level screen.
- Mark exactly one destination as selected.
- Keep header titles short.

**DON'T**

- Do not put more than five items in the tab bar.
- Do not hide the tab bar during normal browsing.

**COMPOSITION**

- tab-bar: height navigation/bar-height, padding navigation/bar-padding-inline, fill navigation/bar/background, top border navigation/bar/border at navigation/border-width, top radius navigation/bar-radius, effect style elevation; .bar-item instances; centre action: icon-button instance with action/radius-round.
- header: height navigation/header-height, bottom border; icon-button instances and a title in navigation/bar/content.

**BUILD NOTES**

- Navigation group tokens; nested .bar-item and icon-button instances keep their own group tokens. Default width 390, stretch to the screen.

**DOCS**

- No information

## Surfaces

### `list-item`

Node `5:7538` · 12 variants

| Property | Type | Values / default |
|---|---|---|
| title | text | New home |
| meta | text | Weekly deposit · 08:00 |
| show meta | boolean | True |
| show leading | boolean | True |
| show trailing | boolean | True |
| divider | boolean | False |
| leading | instance swap |  |
| trailing | instance swap |  |
| size | variant | small, medium, large |
| state | variant | idle, hover, pressed, focused |

**PURPOSE**

- One row in a list: an account, a transaction, a goal or a setting, with optional leading and trailing content.

**USE INSTEAD**

- For a block of related content with its own heading, use card.
- For a choice inside a row, put a checkbox or radio in the trailing slot.
- For a status message, use alert/toast.

**CHOOSING VARIANTS**

- size small in dense lists, medium by default, large where rows carry more weight.
- state: idle, hover, pressed, focused, each pinning semantic/state. Use idle for rows that are not tappable.
- leading: swap for an avatar or icon. trailing: swap for an icon (chevron), badge or amount.
- show meta adds a second line; divider adds a line under the row.

**MODES**

- semantic/elevation follows the surface the row sits on.
- primitive/theme light and dark.
- semantic/size and semantic/state are pinned per variant.
- Nested avatar, icon, badge and amount keep their own modes and tokens.

**DO**

- Keep the title to one line and put detail in meta.
- Use a chevron only when the row opens another screen.
- Use the same trailing type for every row in a list.

**DON'T**

- Do not put more than one action in a row.
- Do not use list-item as a stand-alone card.

**COMPOSITION**

- Root: min height surface/row-min-height, padding surface/padding and surface/row-padding-block, gap surface/row-gap, fill surface/row/background, focus stroke surface/focus-ring at surface/focus-width.
- leading: avatar instance. text: title in surface/content, meta in surface/content-subtle. trailing: icon, badge or amount instance.
- divider: line in surface/divider at surface/divider-width.

**BUILD NOTES**

- Surfaces group tokens only; nested instances keep their own group tokens. Default width 360, stretch to the container.

**DOCS**

- No information

### `.slot`

Node `5:7571` · 1 variant

**PURPOSE**

- Placeholder for the content of a card, modal or bottom sheet. Hidden building block.

**USE INSTEAD**

- Swap it for a component instance (list-item, line-chart, progress, fields) using the content property of the host.

**CHOOSING VARIANTS**

- No information

**MODES**

- No information

**DO**

- No information

**DON'T**

- No information

**COMPOSITION**

- Dashed outline in surface/divider, hint text in surface/content-subtle, padding surface/padding.

**BUILD NOTES**

- Surfaces group tokens only. The leading dot keeps it out of the published library.

**DOCS**

- No information

### `card`

Node `5:7627` · 6 variants

| Property | Type | Values / default |
|---|---|---|
| title | text | Total earned |
| subtitle | text | Jan – Jun 2026 |
| show subtitle | boolean | True |
| content | instance swap |  |
| show action | boolean | True |
| type | variant | default, expressive |
| size | variant | small, medium, large |

**PURPOSE**

- Groups related content on a raised surface: a balance with a chart, a list of funds, a goal, or a featured prompt.

**USE INSTEAD**

- For one row in a list, use list-item.
- For a status message, use alert/toast.
- For content that needs focus above the screen, use modal/bottom-sheet.

**CHOOSING VARIANTS**

- type=default for most content. Swap content for a list-item, line-chart, progress or amount.
- type=expressive for one featured prompt per screen, on the expressive gradient, with an action.
- size small, medium or large sets padding, gap and heading size.

**MODES**

- semantic/elevation is pinned to raised: background, border and shadow come from it.
- primitive/expression changes the gradient family of type=expressive.
- primitive/theme light and dark.
- semantic/size is pinned per variant.

**DO**

- Give each card one clear subject and heading.
- Stretch cards to the content width and keep the same width in a column.

**DON'T**

- Do not nest cards inside cards.
- Do not use more than one expressive card per screen.

**COMPOSITION**

- Root: padding surface/padding, gap surface/gap, radius surface/radius, fill surface/background or gradient/expressive/south-east, border surface/border at surface/border-width, effect style elevation.
- header: title and subtitle in surface/content and surface/content-subtle (or surface/expressive/content).
- content: .slot instance (instance-swap property content). action: button instance on type=expressive.

**BUILD NOTES**

- Surfaces group tokens, the elevation effect style and the expressive gradient style. Nested instances keep their own group tokens.

**DOCS**

- No information

### `alert-toast`

Node `5:8065` · 6 variants

| Property | Type | Values / default |
|---|---|---|
| title | text | Card added |
| message | text | Your new card is ready to use. |
| show title | boolean | True |
| show action | boolean | False |
| show close | boolean | True |
| show icon | boolean | True |
| type | variant | alert, toast |
| size | variant | small, medium, large |

**PURPOSE**

- Tells people about the result of something or the status of their account: an alert sits in the page, a toast appears briefly above it.

**USE INSTEAD**

- For a status label on an item, use badge.
- For a message that needs an answer before going on, use modal-bottom-sheet.
- For help or an error on one field, use the helper text of that field.

**CHOOSING VARIANTS**

- type=alert for a message tied to a place on the screen that stays until it no longer applies.
- type=toast for brief feedback after an action, shown above the content.
- size small, medium or large, matching the surrounding text.
- show title, show action, show close and show icon turn parts on or off.

**MODES**

- primitive/expression sets the status colour: informative, income (success), pending (caution), destructive (error).
- semantic/elevation is pinned to overlay on type=toast.
- primitive/theme light and dark.
- semantic/size is pinned per variant.

**DO**

- Say what happened and what people can do next, in one or two short sentences.
- Swap the status glyph to match the expression mode.

**DON'T**

- Do not stack more than one toast at a time.
- Do not use colour alone to give the status: keep the icon and the words.

**COMPOSITION**

- Root: radius surface/radius, gap surface/row-gap, padding surface/padding.
- alert: fill surface/feedback/background, border surface/feedback/border.
- toast: fill surface/background, effect style elevation, accent edge surface/feedback/accent at surface/accent-width.
- status-icon: icon instance (tone=expressive). text: title in surface/content, message in surface/content-subtle, action as a link instance. close: icon-button instance.

**BUILD NOTES**

- Surfaces group tokens; nested icon, link and icon-button keep their own group tokens. Default width 360, stretch to the container.

**DOCS**

- No information

### `modal-bottom-sheet`

Node `5:8255` · 6 variants

| Property | Type | Values / default |
|---|---|---|
| title | text | Add a goal |
| body | text | Set a target and a date, and we will suggest a weekly amount. |
| scrim | boolean | True |
| show close | boolean | True |
| show body | boolean | True |
| show content | boolean | False |
| show secondary action | boolean | True |
| content | instance swap |  |
| type | variant | modal, bottom-sheet |
| size | variant | small, medium, large |

**PURPOSE**

- Puts a short task or a decision above the current screen, so people can finish it and return to where they were.

**USE INSTEAD**

- For feedback that needs no answer, use alert-toast.
- For a long task with several steps, use a full screen.
- For extra content that can stay on the page, use card.

**CHOOSING VARIANTS**

- type=modal for a short decision or message centred on screen.
- type=bottom-sheet on mobile for choices, forms and options that rise from the bottom.
- size small, medium or large sets padding, gap and title size.
- scrim, show close, show body, show content and show secondary action turn parts on or off. Swap content for fields, a list or a chart.

**MODES**

- semantic/elevation is pinned: overlay for modal, sheet for bottom-sheet.
- primitive/theme light and dark.
- semantic/size is pinned per variant.
- Nested buttons take their own expression mode, such as ink for the main action.

**DO**

- Give the title as a short statement of the task.
- Put the main action first and keep one main action.
- Return focus to where people were when it closes.

**DON'T**

- Do not open one modal from another.
- Do not use a modal for information people may want to keep in view.

**COMPOSITION**

- Root: screen frame with a scrim rectangle in surface/scrim.
- dialog or sheet: padding surface/padding, gap surface/gap, fill surface/background, effect style elevation; radius surface/radius (modal) or surface/radius-sheet on the top corners (sheet).
- handle (sheet): surface/handle-width, surface/handle-height, surface/handle-radius, fill surface/handle.
- header: title in surface/content and a close icon-button. body-text: surface/content-subtle. content: .slot instance. actions: button instances.

**BUILD NOTES**

- Surfaces group tokens; nested buttons and icon-buttons keep their own group tokens. Default frame 390 × 640.

**DOCS**

- No information

## Content

### `logo/mark`

Node `4:4234` · 1 variant

**PURPOSE**

- The Harbor mark: a lighthouse in a circle, in three blues bound to tokens. Building block for the logo component.

**USE INSTEAD**

- To place the brand on a screen, use the logo component.

**CHOOSING VARIANTS**

- No information

**MODES**

- The three blues follow primitive/theme: they mirror in dark. Size follows semantic/size (pinned to large here).

**DO**

- Use through the logo component.

**DON'T**

- Do not recolour, stretch or add effects.

**COMPOSITION**

- Three vectors, shade-dark, shade-mid and shade-light, bound to content/logo/dark, content/logo/mid and content/logo/light.

**BUILD NOTES**

- Flattened from the original 30-colour artwork to three shades of the primary ramp (900, 600, 300). Source: phase-2/design-system/assets/harbor-logo-3-shade.svg.

**DOCS**

- No information

### `logo`

Node `4:4268` · 6 variants

| Property | Type | Values / default |
|---|---|---|
| type | variant | mark, lockup |
| size | variant | small, medium, large |

**PURPOSE**

- Shows the Harbor brand: the mark alone, or the mark with the wordmark.

**USE INSTEAD**

- For a product icon inside a list or button, use icon. For a person or merchant, use avatar.

**CHOOSING VARIANTS**

- type=mark where space is tight or the brand is already named nearby, such as a tab bar or splash.
- type=lockup in headers, sign-in and first-run screens.
- size follows semantic/size: small 32, medium 48, large 96.

**MODES**

- primitive/theme light and dark: the three blues mirror in dark, so the mark keeps its contrast.
- semantic/size is pinned per variant.

**DO**

- Keep clear space at least equal to content/logo-gap around the logo.
- Place it on surface/background or surface/raised.

**DON'T**

- Do not recolour, stretch, rotate, outline or add effects.
- Do not place it on a gradient or a photo.

**COMPOSITION**

- mark: instance of logo/mark, width and height bound to content/logo-size.
- wordmark: text "Harbor" filled with content/logo/dark.
- Gap bound to content/logo-gap.

**BUILD NOTES**

- Content group tokens only.
- The three shades are content/logo/dark, mid and light, aliasing primary 900, 600 and 300.

**DOCS**

- phase-2/design-system/assets/harbor-logo-3-shade.svg

### `icon`

Node `4:4296` · 9 variants

| Property | Type | Values / default |
|---|---|---|
| glyph | instance swap |  |
| size | variant | small, medium, large |
| tone | variant | default, subtle, expressive |

**PURPOSE**

- Shows a single glyph from the Harbor icon set at a fixed size and colour.

**USE INSTEAD**

- Inside a button, field, tab or list item, use that component: it carries its own icon slot and colour.
- For a person or merchant, use avatar.
- For a status label, use badge.

**CHOOSING VARIANTS**

- size: small, medium or large, from semantic/size content/icon-size.
- tone=default for standalone icons, tone=subtle for secondary ones, tone=expressive when the colour carries meaning set by the expression mode (for example income or outgoings).
- glyph: swap to any icon/glyph/* component.

**MODES**

- semantic/size is pinned per variant.
- primitive/expression changes the colour of tone=expressive only.
- primitive/theme light and dark.

**DO**

- Pair an icon that carries meaning with a visible text label.
- Keep one tone per row of icons.

**DON'T**

- Do not detach to recolour: use tone or the expression mode.
- Do not mix glyphs from other icon sets.

**COMPOSITION**

- A frame sized by content/icon-size containing one glyph instance (INSTANCE_SWAP property glyph).
- The glyph stroke is bound to content/icon/default, subtle or expressive.

**BUILD NOTES**

- Content group tokens only.
- Glyphs are Lucide icons drawn on a 24 grid with a 2px stroke bound to content/icon/stroke-width.

**DOCS**

- https://lucide.dev

### `text`

Node `5:4352` · 27 variants

| Property | Type | Values / default |
|---|---|---|
| text | text | Your savings |
| role | variant | display, title, body |
| size | variant | small, medium, large |
| tone | variant | default, expressive, subtle, muted |

**PURPOSE**

- Sets text in one of the Harbor text styles with a colour token: headings, amounts, body copy and captions.

**USE INSTEAD**

- For a money value with muted cents, use amount.
- For a status label in a pill, use badge.
- Inside buttons, fields, tabs and list items, the component sets its own text.

**CHOOSING VARIANTS**

- role=display for the single largest figure or greeting on a screen.
- role=title for screen and section headings.
- role=body for paragraphs, labels and metadata.
- size small, medium or large picks the step of the type scale (minor third).
- tone=default for main text, subtle for secondary text, muted for captions and metadata, expressive when the colour carries meaning set by the expression mode.

**MODES**

- primitive/expression changes tone=expressive only (for example income or outgoings).
- primitive/theme light and dark.
- semantic/size is pinned per variant.

**DO**

- Use one display per screen at most.
- Swap the text style on the layer for bold, italic or underline emphasis from the same group.

**DON'T**

- Do not override the font, size or line height: change the variant instead.
- Do not use tone=expressive for decoration only.

**COMPOSITION**

- One text layer with a text style bound to primitive/type, filled with a content/text token. Text property: text.

**BUILD NOTES**

- Content group tokens only.
- Font: Source Sans 3. Display uses bold, title semibold, body regular.

**DOCS**

- No information

### `amount`

Node `5:4371` · 6 variants

| Property | Type | Values / default |
|---|---|---|
| value | text | $1,200 |
| cents | text | .00 |
| size | variant | small, medium, large |
| tone | variant | default, expressive |

**PURPOSE**

- Shows a money value with the cents set in a quieter colour, so the whole amount reads first.

**USE INSTEAD**

- For a signed change such as +$340 or +12%, use badge.
- For text without a currency value, use text.

**CHOOSING VARIANTS**

- size=large for the headline balance of a screen, medium for card totals, small for values in rows and tiles.
- tone=default for balances and totals. tone=expressive when the colour carries meaning set by the expression mode, such as income or outgoings.

**MODES**

- primitive/expression changes the whole part of tone=expressive.
- primitive/theme light and dark.
- semantic/size is pinned per variant.

**DO**

- Put the currency symbol and any sign in value, and the decimal separator with the cents in cents.
- Keep the same size for amounts that are compared side by side.

**DON'T**

- Do not colour amounts for decoration: use tone=default unless the colour carries meaning.
- Do not round some amounts and not others in the same view.

**COMPOSITION**

- Two text layers on a shared baseline: value (content/text/default or content/text/expressive) and cents (content/text/muted). Text properties: value, cents.

**BUILD NOTES**

- Content group tokens only. Small uses title/small/semibold, medium title/large/semibold, large display/large/bold.

**DOCS**

- No information

### `avatar`

Node `5:4402` · 12 variants

| Property | Type | Values / default |
|---|---|---|
| initials | text | RW |
| icon | instance swap |  |
| type | variant | initials, icon |
| size | variant | small, medium, large |
| ring | variant | false, true |

**PURPOSE**

- Represents a person, account or category with initials or an icon in a tinted circle.

**USE INSTEAD**

- For the Harbor brand, use logo.
- For a standalone icon without a background, use icon.

**CHOOSING VARIANTS**

- type=initials for people, type=icon for categories, goals and accounts.
- size small in dense rows, medium in list items, large in a profile header.
- ring=true when avatars overlap or sit on a gradient or image.

**MODES**

- primitive/expression picks the tint (for example brand, secondary or accent).
- primitive/theme light and dark.
- semantic/size is pinned per variant.

**DO**

- Use two letters at most for initials.
- Keep one expression per kind of thing, such as one tint per goal category.

**DON'T**

- Do not put more than one glyph inside.
- Do not resize by hand: change size.

**COMPOSITION**

- A circle sized by content/avatar-size, filled with content/avatar/background, radius content/avatar/radius.
- initials: text in content/avatar/content (text property initials).
- icon: glyph instance sized by content/icon-size, stroke content/avatar/content (instance-swap property icon).
- ring: outside stroke content/avatar/ring, width content/avatar/ring-width.

**BUILD NOTES**

- Content group tokens only.

**DOCS**

- No information

### `badge`

Node `5:4427` · 6 variants

| Property | Type | Values / default |
|---|---|---|
| label | text | +$340 |
| show icon | boolean | True |
| icon | instance swap |  |
| emphasis | variant | subtle, strong |
| size | variant | small, medium, large |

**PURPOSE**

- A short status or change label in a pill, such as +$120, +12%, Default or Pending.

**USE INSTEAD**

- For a money value without a pill, use amount.
- For a selectable filter, use filter-pill.
- For a message that needs reading, use alert/toast.

**CHOOSING VARIANTS**

- emphasis=subtle in lists, tiles and cards. emphasis=strong only where the badge must stand out from other subtle badges.
- size small next to body/small text, medium next to body/medium, large next to body/large.
- show icon off when the label is clear without it.

**MODES**

- primitive/expression sets the colour: income for money in, outgoings for money out, informative for neutral changes, pending for in progress, brand or neutral for labels.
- primitive/theme light and dark.
- semantic/size is pinned per variant.

**DO**

- Keep labels to one or two words or a signed value.
- Use the same expression for the same meaning across the app.

**DON'T**

- Do not rely on colour alone: include the sign or a word.
- Do not make a badge tappable: use filter-pill or button.

**COMPOSITION**

- A pill: height content/badge-height, padding content/badge-padding-inline, gap content/badge-gap, radius content/badge/radius.
- icon: glyph sized by content/badge-icon-size (instance-swap property icon, boolean show icon).
- label: text (text property label).
- Subtle colours content/badge/background and content/badge/content; strong colours content/badge/background-strong and content/badge/content-strong.

**BUILD NOTES**

- Content group tokens only.

**DOCS**

- No information

### `progress`

Node `5:7328` · 30 variants

| Property | Type | Values / default |
|---|---|---|
| type | variant | bar, segmented |
| size | variant | small, medium, large |
| value | variant | 0, 25, 50, 75, 100 |

**PURPOSE**

- Shows how far something has got: a savings goal, a step in a flow, or a task that is running.

**USE INSTEAD**

- For a value over time, use line-chart.
- For a status word, use badge.

**CHOOSING VARIANTS**

- type=bar for a continuous value such as money saved towards a goal.
- type=segmented for counted steps or blocks, such as steps in a sign-up flow or a goal shown in 20 blocks.
- size small, medium or large sets the thickness.
- value 0, 25, 50, 75 or 100. For other values, resize the indicator (bar) or recolour segments (segmented).

**MODES**

- primitive/expression sets the indicator colour: brand by default, income for money in, pending for in progress.
- primitive/theme light and dark.
- semantic/size is pinned per variant.

**DO**

- Pair progress with a text label that gives the value, such as 14% or Step 3 of 6.
- Stretch the bar to the width of its container.

**DON'T**

- Do not rely on the bar alone to give the value.
- Do not use the destructive mode for progress.

**COMPOSITION**

- bar: track in content/progress/track with an indicator in content/progress/indicator, height content/progress-thickness, radius content/progress/radius.
- segmented: 20 segments with gap content/progress-gap and radius content/progress/segment-radius, filled segments in content/progress/indicator.

**BUILD NOTES**

- Content group tokens only. Default widths 240 (bar) and 320 (segmented) are resizable.

**DOCS**

- No information

### `line-chart`

Node `5:7387` · 3 variants

| Property | Type | Values / default |
|---|---|---|
| area | boolean | True |
| tooltip | boolean | True |
| point | boolean | True |
| size | variant | small, medium, large |

**PURPOSE**

- Shows how a value changes over time, such as a balance, earnings or spending by month.

**USE INSTEAD**

- For progress towards a single target, use progress.
- For one value, use amount.

**CHOOSING VARIANTS**

- size small in tiles, medium in cards, large on a dedicated screen.
- area shows a soft fill under the line.
- point and tooltip highlight one value, such as the selected month.

**MODES**

- primitive/expression sets the line, point and area colours: brand by default, income for money in, outgoings for money out.
- primitive/theme light and dark.
- semantic/size is pinned per variant.

**DO**

- Label the time axis and start it at a sensible zero or show the scale.
- Give the chart a text summary nearby, such as the total for the period.

**DON'T**

- Do not show more than one line per chart in this component.
- Do not use colour alone to show whether the trend is good or bad.

**COMPOSITION**

- plot: height content/chart-height; grid lines in content/chart/grid at content/chart/grid-width; line in content/chart/line at content/chart/line-width; area filled with the gradient/chart/area style (content/chart/area-start to area-end).
- point: content/chart-point-size, fill content/chart/point, ring content/chart/point-ring.
- tooltip: content/chart/tooltip-background, text content/chart/tooltip-content, radius content/chart/radius.
- axis: labels in content/chart/axis, gap content/gap.

**BUILD NOTES**

- Content group tokens and the gradient/chart/area paint style only. Default width 320, resizable; replace the line and area paths with real data.

**DOCS**

- No information

## Glyphs

`arrow-down-left`, `arrow-left`, `arrow-right`, `arrow-up-right`, `bell`, `calendar`, `check`, `chevron-down`, `chevron-left`, `chevron-right`, `chevron-up`, `circle-check`, `circle-x`, `copy`, `credit-card`, `download`, `ellipsis`, `eye`, `eye-off`, `globe`, `house`, `info`, `landmark`, `lock`, `log-out`, `minus`, `pencil`, `piggy-bank`, `plus`, `receipt`, `search`, `send`, `settings`, `share-2`, `sliders-horizontal`, `trash-2`, `trending-down`, `trending-up`, `triangle-alert`, `user`, `wallet`, `x`
