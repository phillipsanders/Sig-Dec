#!/usr/bin/env python3
"""Harbor design system: token source generator.

Builds every variable collection for the Harbor design system and writes
  tokens/harbor.tokens.json   the source pushed to Figma (collections, modes, values, aliases)
  tokens/contrast-report.md   ramp contrast and pairing checks

Colour ramps follow the Fusilier method (OKLCH variant): each step targets a
contrast against black of 21^(shade/200), with shade = 200 - name/5, found by a
binary search on OKLCH lightness with the seed hue fixed and the seed chroma kept
where sRGB allows it (reduced only as far as the gamut requires).

Run: python3 -I scripts/build_tokens.py   (from studies/02-confirmatory-study/design-system)
No third-party packages.
"""
import json, math, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "tokens"

# ---------------------------------------------------------------- colour maths
def srgb_to_lin(c):
    return c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4

def lin_to_srgb(c):
    return 12.92 * c if c <= 0.0031308 else 1.055 * (c ** (1 / 2.4)) - 0.055

def oklch_to_lin(L, C, h):
    a, b = C * math.cos(math.radians(h)), C * math.sin(math.radians(h))
    l_ = L + 0.3963377774 * a + 0.2158037573 * b
    m_ = L - 0.1055613458 * a - 0.0638541728 * b
    s_ = L - 0.0894841775 * a - 1.2914855480 * b
    l, m, s = l_ ** 3, m_ ** 3, s_ ** 3
    return (4.0767416621 * l - 3.3077115913 * m + 0.2309699292 * s,
            -1.2684380046 * l + 2.6097574011 * m - 0.3413193965 * s,
            -0.0041960863 * l - 0.7034186147 * m + 1.7076147010 * s)

def hex_to_oklch(hx):
    r, g, b = (srgb_to_lin(int(hx[i:i + 2], 16) / 255) for i in (1, 3, 5))
    l = 0.4122214708 * r + 0.5363325363 * g + 0.0514459929 * b
    m = 0.2119034982 * r + 0.6806995451 * g + 0.1073969566 * b
    s = 0.0883024619 * r + 0.2817188376 * g + 0.6299787005 * b
    l_, m_, s_ = (math.copysign(abs(v) ** (1 / 3), v) for v in (l, m, s))
    L = 0.2104542553 * l_ + 0.7936177850 * m_ - 0.0040720468 * s_
    A = 1.9779984951 * l_ - 2.4285922050 * m_ + 0.4505937099 * s_
    B = 0.0259040371 * l_ + 0.7827717662 * m_ - 0.8086757660 * s_
    return L, math.hypot(A, B), math.degrees(math.atan2(B, A)) % 360

def in_gamut(rgb, eps=1e-6):
    return all(-eps <= c <= 1 + eps for c in rgb)

def fit_chroma(L, C, h):
    if in_gamut(oklch_to_lin(L, C, h)):
        return C
    lo, hi = 0.0, C
    for _ in range(40):
        mid = (lo + hi) / 2
        if in_gamut(oklch_to_lin(L, mid, h)):
            lo = mid
        else:
            hi = mid
    return lo

def lum_from_lin(rgb):
    r, g, b = (min(max(c, 0), 1) for c in rgb)
    return 0.2126 * r + 0.7152 * g + 0.0722 * b

def to_hex(rgb):
    return "#" + "".join(f"{round(min(max(lin_to_srgb(min(max(c, 0), 1)), 0), 1) * 255):02X}" for c in rgb)

def hex_lum(hx):
    r, g, b = (srgb_to_lin(int(hx[i:i + 2], 16) / 255) for i in (1, 3, 5))
    return 0.2126 * r + 0.7152 * g + 0.0722 * b

def contrast(h1, h2):
    a, b = hex_lum(h1), hex_lum(h2)
    return (max(a, b) + 0.05) / (min(a, b) + 0.05)

# ---------------------------------------------------------------- ramps
STEPS = [25, 50, 75, 100, 200, 300, 400, 500, 600, 700, 800, 900, 925, 950, 975]

def shade(step):
    return 200 - step / 5

def target_ratio(step):
    return 21 ** (shade(step) / 200)

# Tint cap: the lightest steps are backgrounds for text, so their chroma is capped to keep them pale
# (luminance stays locked, so contrast is unchanged). Matches the soft tints of the Harbor app reference.
TINT_CAP = {25: 0.025, 50: 0.04, 75: 0.055, 100: 0.07, 200: 0.11}

def ramp(hue, chroma_seed):
    out = {}
    for st in STEPS:
        chroma = min(chroma_seed, TINT_CAP.get(st, chroma_seed))
        ty = 0.05 * target_ratio(st) - 0.05
        lo, hi = 0.0, 1.0
        for _ in range(60):
            L = (lo + hi) / 2
            y = lum_from_lin(oklch_to_lin(L, fit_chroma(L, chroma, hue), hue))
            if y < ty:
                lo = L
            else:
                hi = L
        L = (lo + hi) / 2
        out[st] = to_hex(oklch_to_lin(L, fit_chroma(L, chroma, hue), hue))
    return out

LOGO_SEED = "#0B3181"
_, NAVY_C, NAVY_H = hex_to_oklch(LOGO_SEED)
SEEDS = {
    # name: (hue, chroma, role note)
    "navy":  (NAVY_H, 0.270, "primary: hue from the Harbor logo, chroma from the Harbor app reference (#0B47FF at step 600)"),
    "brass": ((NAVY_H + 180) % 360, 0.115, "secondary, OKLCH complement of navy"),
    "teal":  (195.0, 0.105, "accent"),
    "slate": (NAVY_H, 0.012, "neutral, navy-tinted"),
    "green": (150.0, 0.150, "income"),
    "red":   (12.0, 0.200, "outgoings and destructive"),
    "amber": (55.0, 0.160, "pending"),
    "sky":   (240.0, 0.130, "informative"),
}
RAMPS = {n: ramp(h, c) for n, (h, c, _) in SEEDS.items()}

# ---------------------------------------------------------------- token model
COLLECTIONS = {}   # name -> {"modes": [...], "hidden": bool, "variables": {name: var}}
KEBAB = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*(/[a-z0-9]+(-[a-z0-9]+)*)*$")

def collection(name, modes, description):
    COLLECTIONS[name] = {"modes": modes, "description": description, "variables": {}}

def var(coll, name, vtype, values, scopes, description):
    c = COLLECTIONS[coll]
    if not (isinstance(values, dict) and set(values) <= set(c["modes"]) and values):
        values = {m: values for m in c["modes"]}
    c["variables"][name] = {"type": vtype, "scopes": scopes, "values": values, "description": description}

def ref(coll, name):
    return {"alias": f"{coll}::{name}"}

def hex_value(hx, alpha=1.0):
    return {"hex": hx, "alpha": alpha}

FILL = ["FRAME_FILL", "SHAPE_FILL"]
CONTENT = ["TEXT_FILL", "SHAPE_FILL", "STROKE_COLOR"]
STROKE = ["STROKE_COLOR"]
EFFECT_C = ["EFFECT_COLOR"]
EFFECT_F = ["EFFECT_FLOAT"]
GAP = ["GAP"]
WH = ["WIDTH_HEIGHT"]
RADIUS = ["CORNER_RADIUS"]
STROKE_W = ["STROKE_FLOAT"]

# ---- core ----------------------------------------------------------------
collection("core/color", ["value"], "Raw colour values. Hidden; reached only through primitive/theme.")
for rname, steps in RAMPS.items():
    for st, hx in steps.items():
        var("core/color", f"{rname}/{st}", "COLOR", hex_value(hx), [],
            f"{rname} {st}: {SEEDS[rname][2]}. Contrast {target_ratio(st):.2f}:1 against black. "
            f"Not for direct use; alias through primitive/theme.")
var("core/color", "white", "COLOR", hex_value("#FFFFFF"), [], "Pure white. Not for direct use; alias through primitive/theme.")
var("core/color", "black", "COLOR", hex_value("#000000"), [], "Pure black. Not for direct use; alias through primitive/theme.")
var("core/color", "transparent", "COLOR", hex_value("#FFFFFF", 0.0), [], "Fully transparent. Not for direct use; alias through primitive/theme.")
for a in (8, 12, 24, 32, 48, 64):
    var("core/color", f"black-alpha/{a}", "COLOR", hex_value("#000000", a / 100), [],
        f"Black at {a}% opacity, for shadows and scrims. Not for direct use; alias through primitive/theme.")

collection("core/dimension", ["value"], "Raw sizes in px. Hidden; reached through primitive or semantic tokens.")
for d in (0, 1, 2, 4, 6, 8, 10, 12, 14, 16, 20, 24, 28, 32, 36, 40, 44, 48, 52, 56, 64, 72, 96, 120, 160, 200):
    var("core/dimension", f"dimension/{d}", "FLOAT", d, [], f"{d} px. Not for direct use; alias through a semantic token.")
for d in (1, 2, 4, 8):
    var("core/dimension", f"dimension/minus-{d}", "FLOAT", -d, [], f"-{d} px, for upward shadow offsets. Not for direct use.")
var("core/dimension", "radius/full", "FLOAT", 9999, [], "Fully rounded corner. Not for direct use; alias through a semantic token.")
for bw, v in (("0", 0), ("1", 1), ("1-5", 1.5), ("2", 2), ("3", 3), ("4", 4)):
    var("core/dimension", f"border-width/{bw}", "FLOAT", v, [], f"{v} px stroke. Not for direct use; alias through a semantic token.")

collection("core/typography", ["value"], "Raw type values. Hidden; reached through primitive/type.")
var("core/typography", "font-family/source-sans", "STRING", "Source Sans 3", [], "Source Sans 3 family name. Not for direct use; alias through primitive/type.")
for s in ("Regular", "Italic", "SemiBold", "SemiBold Italic", "Bold", "Bold Italic"):
    var("core/typography", f"font-style/{s.lower().replace(' ', '-')}", "STRING", s, [], f"Font style name '{s}'. Not for direct use.")
for w, n in ((400, "regular"), (600, "semibold"), (700, "bold")):
    var("core/typography", f"font-weight/{n}", "FLOAT", w, [], f"Weight {w}. Not for direct use.")
# Minor third (1.2) from a 16 px base, rounded to whole pixels.
TYPE_STEPS = {f"{(i + 3) * 100}": round(16 * 1.2 ** i) for i in range(-2, 8)}  # 100..1000
for k, v in TYPE_STEPS.items():
    var("core/typography", f"font-size/{k}", "FLOAT", v, [], f"{v} px, minor-third step {k}. Not for direct use.")
LH = {}
for k, v in TYPE_STEPS.items():
    ratio = 1.5 if v <= 19 else (1.25 if v <= 33 else 1.15)
    LH[k] = int(round(v * ratio / 4) * 4)
for k, v in sorted(set((str(v), v) for v in LH.values()), key=lambda x: x[1]):
    var("core/typography", f"line-height/{k}", "FLOAT", v, [], f"{v} px line height. Not for direct use.")
for n, v in (("minus-1", -1), ("minus-0-5", -0.5), ("0", 0), ("0-2", 0.2)):
    var("core/typography", f"letter-spacing/{n}", "FLOAT", v, [], f"{v} px tracking. Not for direct use.")

# ---- primitive -----------------------------------------------------------
collection("primitive/theme", ["light", "dark"],
           "Colour roles. Light uses each ramp step as named; dark mirrors step n to 1000 - n.")
ROLES = {"primary": "navy", "secondary": "brass", "accent": "teal", "neutral": "slate",
         "income": "green", "outgoings": "red", "destructive": "red", "pending": "amber", "informative": "sky"}
for role, rname in ROLES.items():
    for st in STEPS:
        var("primitive/theme", f"color/{role}/{st}", "COLOR",
            {"light": ref("core/color", f"{rname}/{st}"), "dark": ref("core/color", f"{rname}/{1000 - st}")}, [],
            f"{role} role, step {st}. Mirrors in dark. Not for components; alias through a semantic token.")
SURF = {"ground": ("slate/25", "slate/975"), "raised": ("white", "slate/950"),
        "overlay": ("white", "slate/925"), "sheet": ("white", "slate/925")}
for lvl, (l, d) in SURF.items():
    var("primitive/theme", f"color/surface/{lvl}", "COLOR", {"light": ref("core/color", l), "dark": ref("core/color", d)}, [],
        f"Background of the {lvl} elevation level. Set per theme, not mirrored. Not for components directly.")
var("primitive/theme", "color/scrim", "COLOR", {"light": ref("core/color", "black-alpha/48"), "dark": ref("core/color", "black-alpha/64")}, [],
    "Backdrop behind modal content. Not for components directly.")
var("primitive/theme", "color/shadow/direct", "COLOR", {"light": ref("core/color", "black-alpha/8"), "dark": ref("core/color", "black-alpha/48")}, [],
    "Colour of the tight shadow layer. Not for components directly.")
var("primitive/theme", "color/shadow/diffuse", "COLOR", {"light": ref("core/color", "black-alpha/8"), "dark": ref("core/color", "black-alpha/32")}, [],
    "Colour of the soft shadow layer. Not for components directly.")
var("primitive/theme", "color/transparent", "COLOR", ref("core/color", "transparent"), [], "No colour. Not for components directly.")
var("primitive/theme", "color/static/white", "COLOR", ref("core/color", "white"), [], "White in both themes. Not for components directly.")

EXPR_MODES = ["brand", "neutral", "secondary", "accent", "income", "outgoings", "destructive", "pending", "informative", "ink"]
EXPR_ROLE = {"brand": "primary", "neutral": "neutral", "secondary": "secondary", "accent": "accent", "income": "income",
             "outgoings": "outgoings", "destructive": "destructive", "pending": "pending", "informative": "informative", "ink": "neutral"}
# ink: the deep brand ink of the Harbor app. Neutral family, except solid fills and strong text, which use the darkest primary steps.
INK = {"fill/strong": 950, "fill/strong-hover": 900, "fill/strong-pressed": 975, "content/default": 950, "content/strong": 975,
       "line/strong": 950, "gradient/start": 900, "gradient/via": 950, "gradient/end": 975}
collection("primitive/expression", EXPR_MODES,
           "Colour family slots. The mode picks the family: brand, neutral, secondary, accent, income (money in, success), "
           "outgoings (money out), destructive (actions that remove data or money; errors), pending (in progress, caution), informative, "
           "ink (the deep brand ink for the main call to action).")
SLOTS = {
    "fill/subtle": (50, "Faint tinted background."), "fill/subtle-hover": (100, "Faint background, hovered."),
    "fill/muted": (100, "Light tinted background."), "fill/soft": (200, "Soft tinted background."),
    "fill/strong": (600, "Solid family background."), "fill/strong-hover": (700, "Solid background, hovered."),
    "fill/strong-pressed": (800, "Solid background, pressed."),
    "content/default": (700, "Family-coloured text and icons on light surfaces."),
    "content/strong": (900, "Strongest family-coloured text."),
    "content/on-strong": (25, "Text and icons on fill/strong."),
    "line/subtle": (200, "Faint family border."), "line/default": (500, "Family border, 3:1 on surfaces in both themes."),
    "line/strong": (600, "Strong family border."),
    "gradient/start": (500, "Gradient first stop."), "gradient/via": (600, "Gradient middle stop."),
    "gradient/end": (800, "Gradient last stop."),
}
for slot, (st, desc) in SLOTS.items():
    var("primitive/expression", slot, "COLOR", {m: (ref("primitive/theme", f"color/primary/{INK[slot]}") if m == "ink" and slot in INK else ref("primitive/theme", f"color/{EXPR_ROLE[m]}/{st}")) for m in EXPR_MODES}, [],
        f"{desc} Step {st} of the family. Not for components directly; alias through a semantic token.")

collection("primitive/os", ["web", "ios", "android"], "Platform values.")
var("primitive/os", "touch-target", "FLOAT", {"web": ref("core/dimension", "dimension/32"), "ios": ref("core/dimension", "dimension/44"),
    "android": ref("core/dimension", "dimension/48")}, [], "Minimum touch area: web 32, iOS 44, Android 48. Not for components directly.")

collection("primitive/type", ["value"], "Type roles bound by every text style.")
var("primitive/type", "font-family/sans", "STRING", ref("core/typography", "font-family/source-sans"), ["FONT_FAMILY"], "The one family, Source Sans 3. For text styles only.")
for s in ("regular", "italic", "semibold", "semibold-italic", "bold", "bold-italic"):
    var("primitive/type", f"font-style/{s}", "STRING", ref("core/typography", f"font-style/{s}"), ["FONT_STYLE"], f"Style '{s}'. For text styles only.")
for n in ("regular", "semibold", "bold"):
    var("primitive/type", f"font-weight/{n}", "FLOAT", ref("core/typography", f"font-weight/{n}"), ["FONT_WEIGHT"], f"Weight {n}. For code export and text styles only.")
TYPE_ROLES = {  # role: (size step, letter-spacing)
    "display/large": ("1000", "minus-1"), "display/medium": ("900", "minus-1"), "display/small": ("800", "minus-0-5"),
    "title/large": ("700", "minus-0-5"), "title/medium": ("600", "0"), "title/small": ("500", "0"), "title/tiny": ("400", "0"),
    "body/large": ("400", "0"), "body/medium": ("300", "0"), "body/small": ("200", "0"), "body/tiny": ("100", "0-2"),
}
for role, (st, ls) in TYPE_ROLES.items():
    var("primitive/type", f"{role}/font-size", "FLOAT", ref("core/typography", f"font-size/{st}"), ["FONT_SIZE"], f"Font size of {role}. For text styles only.")
    var("primitive/type", f"{role}/line-height", "FLOAT", ref("core/typography", f"line-height/{LH[st]}"), ["LINE_HEIGHT"], f"Line height of {role}. For text styles only.")
    var("primitive/type", f"{role}/letter-spacing", "FLOAT", ref("core/typography", f"letter-spacing/{ls}"), ["LETTER_SPACING"], f"Tracking of {role}. For text styles only.")

# ---- semantic ------------------------------------------------------------
T = lambda n: ref("primitive/theme", f"color/{n}")
E = lambda n: ref("primitive/expression", n)
D = lambda n: ref("core/dimension", f"dimension/{n}")
BW = lambda n: ref("core/dimension", f"border-width/{n}")
FULL = ref("core/dimension", "radius/full")
TR = T("transparent")

STATES = ["idle", "hover", "pressed", "focused", "disabled", "invalid"]
collection("semantic/state", STATES, "Interaction state. Each component variant pins one of these modes.")
def st(name, vtype, vals, scopes, desc):
    var("semantic/state", name, vtype, dict(zip(STATES, vals)), scopes, desc)

FOCUS = [TR, TR, TR, T("accent/600"), TR, TR]
# actions
st("action/filled/background", "COLOR", [E("fill/strong"), E("fill/strong-hover"), E("fill/strong-pressed"), E("fill/strong"), T("neutral/100"), E("fill/strong")], FILL,
   "Background of a filled button. Not for outlined or ghost buttons, or for surfaces.")
st("action/filled/content", "COLOR", [E("content/on-strong")] * 4 + [T("neutral/500"), E("content/on-strong")], CONTENT,
   "Label, icon and spinner on a filled button. Not for text on surfaces.")
st("action/outlined/background", "COLOR", [T("surface/raised"), E("fill/subtle"), E("fill/muted"), T("surface/raised"), TR, T("surface/raised")], FILL,
   "Background of an outlined button: the raised surface colour at rest. Not for filled buttons.")
st("action/outlined/border", "COLOR", [E("line/subtle"), E("line/default"), E("line/default"), E("line/subtle"), T("neutral/200"), E("line/subtle")], STROKE,
   "Border of an outlined button. Not for field or surface borders.")
st("action/outlined/content", "COLOR", [E("content/default"), E("content/strong"), E("content/strong"), E("content/default"), T("neutral/400"), E("content/default")], CONTENT,
   "Label and icon of an outlined button. Not for body text.")
st("action/ghost/background", "COLOR", [TR, E("fill/subtle"), E("fill/muted"), TR, TR, TR], FILL,
   "Background of a ghost button, transparent at rest. Not for filled or outlined buttons.")
st("action/ghost/content", "COLOR", [E("content/default"), E("content/strong"), E("content/strong"), E("content/default"), T("neutral/400"), E("content/default")], CONTENT,
   "Label and icon of a ghost button. Not for body text.")
st("action/link/content", "COLOR", [E("content/default"), E("content/strong"), E("content/strong"), E("content/default"), T("neutral/400"), E("content/default")], CONTENT,
   "Label and icon of a link. Not for buttons or static text.")
st("action/focus-ring", "COLOR", FOCUS, STROKE, "Focus ring around an action. Visible in the focused mode only. Not for borders.")
# controls
st("control/box/background", "COLOR", [T("surface/raised"), T("neutral/50"), T("neutral/100"), T("surface/raised"), T("neutral/100"), T("surface/raised")], FILL,
   "Background of an unchecked checkbox or radio. Not for checked controls.")
st("control/box/border", "COLOR", [T("neutral/500"), T("neutral/700"), T("neutral/800"), T("neutral/700"), T("neutral/300"), T("destructive/600")], STROKE,
   "Border of an unchecked checkbox or radio. Not for checked controls.")
st("control/box/background-checked", "COLOR", [E("fill/strong"), E("fill/strong-hover"), E("fill/strong-pressed"), E("fill/strong"), T("neutral/300"), T("destructive/600")], FILL,
   "Background of a checked or indeterminate checkbox, and the ring of a selected radio. Not for unchecked controls.")
st("control/box/border-checked", "COLOR", [E("fill/strong"), E("fill/strong-hover"), E("fill/strong-pressed"), E("fill/strong"), T("neutral/300"), T("destructive/600")], STROKE,
   "Border of a checked control. Not for unchecked controls.")
st("control/indicator", "COLOR", [E("content/on-strong")] * 4 + [T("neutral/50"), T("destructive/25")], CONTENT,
   "Check mark, dash and radio dot. Not for labels.")
st("control/radio-dot", "COLOR", [E("fill/strong"), E("fill/strong-hover"), E("fill/strong-pressed"), E("fill/strong"), T("neutral/300"), T("destructive/600")], FILL,
   "Inner dot of a selected radio. Not for checkboxes.")
st("control/label", "COLOR", [T("neutral/900")] * 4 + [T("neutral/400"), T("neutral/900")], CONTENT,
   "Label beside a checkbox or radio. Not for field labels.")
st("control/focus-ring", "COLOR", FOCUS, STROKE, "Focus ring around a control. Visible in the focused mode only.")
# fields
st("field/background", "COLOR", [T("surface/raised")] * 4 + [T("neutral/100"), T("surface/raised")], FILL,
   "Background of a text input, select, OTP cell and select menu. Not for cards.")
st("field/border", "COLOR", [T("neutral/500"), T("neutral/700"), T("neutral/800"), T("primary/600"), T("neutral/200"), T("destructive/600")], STROKE,
   "Border of a field. Not for buttons or cards.")
st("field/border-width", "FLOAT", [BW("1"), BW("1"), BW("1"), BW("2"), BW("1"), BW("2")], STROKE_W,
   "Border width of a field; thicker when focused or invalid. Not for other groups.")
st("field/content", "COLOR", [T("neutral/900")] * 4 + [T("neutral/400"), T("neutral/900")], CONTENT,
   "Entered value of a field. Not for labels or placeholders.")
st("field/placeholder", "COLOR", [T("neutral/600")] * 4 + [T("neutral/300"), T("neutral/600")], CONTENT,
   "Placeholder text of an empty field. Not for entered values.")
st("field/label", "COLOR", [T("neutral/800")] * 4 + [T("neutral/400"), T("neutral/800")], CONTENT,
   "Label above a field. Not for control labels.")
st("field/helper", "COLOR", [T("neutral/700")] * 4 + [T("neutral/400"), T("destructive/700")], CONTENT,
   "Helper or validation message under a field. Not for labels.")
st("field/icon", "COLOR", [T("neutral/600"), T("neutral/700"), T("neutral/800"), T("neutral/700"), T("neutral/300"), T("destructive/600")], CONTENT,
   "Leading and trailing icons inside a field. Not for icons outside fields.")
st("field/cursor", "COLOR", [TR, TR, TR, T("primary/600"), TR, TR], FILL, "Text cursor; visible in the focused mode only.")
st("field/option/background", "COLOR", [TR, T("neutral/50"), T("neutral/100"), T("neutral/50"), TR, TR], FILL,
   "Background of an option in a select menu. Not for list items on screens.")
st("field/option/content", "COLOR", [T("neutral/900")] * 4 + [T("neutral/400"), T("neutral/900")], CONTENT, "Text of an option in a select menu.")
st("field/option/selected", "COLOR", [T("primary/700")] * 4 + [T("neutral/400"), T("primary/700")], CONTENT, "Check mark and text of the selected option in a select menu.")
st("field/focus-ring", "COLOR", FOCUS, STROKE, "Focus ring around a field. Visible in the focused mode only.")
st("surface/row/background", "COLOR", [TR, T("neutral/50"), T("neutral/100"), TR, TR, TR], FILL, "Background of a tappable list item: transparent at rest, tinted on hover and press. Not for cards.")
st("surface/focus-ring", "COLOR", FOCUS, STROKE, "Focus ring around a tappable surface such as a list item or card. Visible in the focused mode only.")
# navigation
st("navigation/item/content", "COLOR", [T("neutral/600"), T("neutral/800"), T("neutral/900"), T("neutral/800"), T("neutral/300"), T("neutral/600")], CONTENT,
   "Icon and label of an unselected tab or bar item. Not for selected items.")
st("navigation/item/content-selected", "COLOR", [E("content/default"), E("content/strong"), E("content/strong"), E("content/default"), T("neutral/300"), E("content/default")], CONTENT,
   "Icon and label of the selected tab or bar item. Not for unselected items.")
st("navigation/item/indicator-selected", "COLOR", [E("fill/strong"), E("fill/strong-hover"), E("fill/strong-pressed"), E("fill/strong"), T("neutral/200"), E("fill/strong")], FILL,
   "Underline or dot marking the selected tab. Not for backgrounds.")
st("navigation/item/background", "COLOR", [TR, T("neutral/50"), T("neutral/100"), TR, TR, TR], FILL, "Background of a tab or bar item. Transparent at rest.")
st("navigation/pill/background", "COLOR", [T("surface/raised"), T("neutral/50"), T("neutral/100"), T("surface/raised"), T("neutral/100"), T("surface/raised")], FILL,
   "Background of an unselected filter pill. Not for badges.")
st("navigation/pill/background-selected", "COLOR", [E("fill/strong"), E("fill/strong-hover"), E("fill/strong-pressed"), E("fill/strong"), T("neutral/300"), E("fill/strong")], FILL,
   "Background of a selected filter pill. Not for buttons.")
st("navigation/pill/border", "COLOR", [T("neutral/300"), T("neutral/400"), T("neutral/500"), T("neutral/400"), T("neutral/200"), T("neutral/300")], STROKE,
   "Border of an unselected filter pill.")
st("navigation/pill/border-selected", "COLOR", [E("fill/strong"), E("fill/strong-hover"), E("fill/strong-pressed"), E("fill/strong"), T("neutral/300"), E("fill/strong")], STROKE,
   "Border of a selected filter pill.")
st("navigation/pill/content", "COLOR", [T("neutral/800")] * 4 + [T("neutral/400"), T("neutral/800")], CONTENT, "Label of an unselected filter pill.")
st("navigation/pill/content-selected", "COLOR", [E("content/on-strong")] * 4 + [T("neutral/50"), E("content/on-strong")], CONTENT, "Label of a selected filter pill.")
st("navigation/focus-ring", "COLOR", FOCUS, STROKE, "Focus ring around a navigation item. Visible in the focused mode only.")

LEVELS = ["ground", "raised", "overlay", "sheet"]
collection("semantic/elevation", LEVELS, "Elevation level. Surfaces pin a level; the elevation effect style reads its shadow from here.")
def el(name, vtype, vals, scopes, desc):
    var("semantic/elevation", name, vtype, dict(zip(LEVELS, vals)), scopes, desc)
el("surface/background", "COLOR", [T("surface/ground"), T("surface/raised"), T("surface/overlay"), T("surface/sheet")], FILL,
   "Background of a surface at its elevation level. Not for fields or buttons.")
el("surface/border", "COLOR", [T("neutral/200"), TR, TR, TR], STROKE, "Outline of a surface. Not for field borders.")
el("surface/divider", "COLOR", [T("neutral/200")] * 4, STROKE, "Line between rows or sections inside a surface.")
el("surface/content", "COLOR", [T("neutral/900")] * 4, CONTENT, "Primary text and icons on a surface.")
el("surface/content-subtle", "COLOR", [T("neutral/600")] * 4, CONTENT, "Secondary text and icons on a surface, 4.5:1 or more.")
el("surface/shadow/direct/color", "COLOR", [TR, T("shadow/direct"), T("shadow/direct"), T("shadow/direct")], EFFECT_C, "Colour of the tight shadow layer.")
el("surface/shadow/direct/y", "FLOAT", [D(0), D(1), D(2), D("minus-2")], EFFECT_F, "Vertical offset of the tight shadow layer.")
el("surface/shadow/direct/blur", "FLOAT", [D(0), D(2), D(4), D(4)], EFFECT_F, "Blur of the tight shadow layer.")
el("surface/shadow/diffuse/color", "COLOR", [TR, T("shadow/diffuse"), T("shadow/diffuse"), T("shadow/diffuse")], EFFECT_C, "Colour of the soft shadow layer.")
el("surface/shadow/diffuse/y", "FLOAT", [D(0), D(4), D(8), D("minus-8")], EFFECT_F, "Vertical offset of the soft shadow layer.")
el("surface/shadow/diffuse/blur", "FLOAT", [D(0), D(16), D(24), D(24)], EFFECT_F, "Blur of the soft shadow layer.")
el("surface/shadow/x", "FLOAT", [D(0)] * 4, EFFECT_F, "Horizontal offset of both shadow layers.")
el("surface/shadow/spread", "FLOAT", [D(0)] * 4, EFFECT_F, "Spread of both shadow layers.")

SIZES = ["small", "medium", "large"]
collection("semantic/size", SIZES, "Component size. Each size variant pins one of these modes.")
def sz(name, vals, scopes, desc):
    var("semantic/size", name, "FLOAT", dict(zip(SIZES, [D(v) for v in vals])), scopes, desc)
sz("action/height", (36, 44, 56), WH, "Height of a button. Not for fields.")
sz("action/padding-inline", (12, 16, 24), GAP, "Side padding of a button with a label.")
sz("action/padding-icon", (10, 12, 16), GAP, "Padding of an icon-only button, making it square.")
sz("action/gap", (4, 8, 8), GAP, "Gap between icon and label in a button or link.")
sz("action/icon-size", (16, 20, 24), WH, "Icon and spinner size in a button or link.")
sz("control/box-size", (16, 20, 24), WH, "Size of a checkbox or radio box.")
sz("control/indicator-size", (12, 16, 20), WH, "Size of the check mark or dash.")
sz("control/radio-dot-size", (6, 8, 10), WH, "Size of the selected radio dot.")
sz("control/gap", (8, 8, 12), GAP, "Gap between a control and its label.")
sz("field/height", (48, 56, 64), WH, "Height of a text input or select.")
sz("field/padding-inline", (10, 12, 16), GAP, "Side padding inside a field.")
sz("field/gap", (6, 8, 8), GAP, "Gap between icons and text inside a field.")
sz("field/label-gap", (4, 4, 6), GAP, "Gap between label, field and helper text.")
sz("field/icon-size", (16, 20, 24), WH, "Icon size inside a field.")
sz("field/otp-cell", (40, 48, 56), WH, "Width and height of one OTP cell.")
sz("field/otp-gap", (8, 8, 12), GAP, "Gap between OTP cells.")
sz("navigation/icon-size", (20, 24, 24), WH, "Icon size in a tab, bar item or header.")
sz("navigation/item-gap", (2, 4, 4), GAP, "Gap between icon and label in a navigation item.")
sz("navigation/item-padding", (4, 6, 8), GAP, "Padding inside a navigation item.")
sz("navigation/pill-height", (32, 36, 40), WH, "Height of a filter pill.")
sz("navigation/pill-padding-inline", (10, 12, 16), GAP, "Side padding of a filter pill.")
sz("navigation/pill-gap", (4, 6, 8), GAP, "Gap inside a filter pill and between pills.")
sz("navigation/header-height", (48, 56, 64), WH, "Height of the top header.")
sz("navigation/bar-height", (64, 72, 72), WH, "Height of the bottom tab bar.")
sz("navigation/bar-padding-inline", (12, 16, 20), GAP, "Side padding of the top header and bottom tab bar.")
sz("surface/padding", (12, 16, 24), GAP, "Inner padding of a card, alert, modal or sheet.")
sz("surface/gap", (8, 12, 16), GAP, "Gap between blocks inside a surface.")
sz("surface/row-min-height", (48, 56, 64), WH, "Minimum height of a list item.")
sz("surface/row-padding-block", (8, 12, 16), GAP, "Top and bottom padding of a list item.")
sz("surface/row-gap", (12, 12, 16), GAP, "Gap between slots in a list item.")
sz("content/icon-size", (16, 20, 24), WH, "Size of a standalone icon.")
sz("content/avatar-size", (32, 40, 56), WH, "Diameter of an avatar.")
sz("content/badge-height", (20, 24, 28), WH, "Height of a badge.")
sz("content/badge-padding-inline", (6, 8, 10), GAP, "Side padding of a badge.")
sz("content/badge-gap", (2, 4, 4), GAP, "Gap between icon and text in a badge.")
sz("content/badge-icon-size", (12, 14, 16), WH, "Size of the icon inside a badge.")
sz("content/progress-thickness", (4, 6, 8), WH, "Thickness of a linear progress track.")
sz("content/progress-gap", (2, 4, 4), GAP, "Gap between segments of a segmented progress bar.")
sz("content/gauge-size", (120, 160, 200), WH, "Width of the semi-circular gauge.")
sz("content/gauge-thickness", (8, 12, 16), STROKE_W, "Thickness of the gauge arc.")
sz("content/chart-height", (120, 160, 200), WH, "Plot height of a line chart.")
sz("content/chart-point-size", (6, 8, 10), WH, "Diameter of a chart data point.")
sz("content/gap", (4, 8, 12), GAP, "Gap inside content components.")
sz("content/logo-size", (32, 48, 96), WH, "Height and width of the Harbor mark.")
sz("content/logo-gap", (8, 12, 16), GAP, "Gap between the Harbor mark and the wordmark.")

collection("semantic/group", ["default"], "Group tokens that do not change with state, size or elevation.")
def g(name, vtype, value, scopes, desc):
    var("semantic/group", name, vtype, value, scopes, desc)
OS_TT = ref("primitive/os", "touch-target")
for grp in ("action", "control", "navigation"):
    g(f"{grp}/touch-target", "FLOAT", OS_TT, WH, f"Minimum width and height of the touch-target container around every {grp} component. Follows primitive/os.")
g("action/radius", "FLOAT", D(12), RADIUS, "Corner radius of a button.")
g("action/radius-round", "FLOAT", FULL, RADIUS, "Corner radius of a round icon-only button.")
g("action/border-width", "FLOAT", BW("1"), STROKE_W, "Border width of an outlined button.")
g("action/focus-width", "FLOAT", BW("2"), STROKE_W, "Width of the action focus ring.")
g("control/radius", "FLOAT", D(6), RADIUS, "Corner radius of a checkbox.")
g("control/radius-round", "FLOAT", FULL, RADIUS, "Corner radius of a radio.")
g("control/border-width", "FLOAT", BW("1-5"), STROKE_W, "Border width of a checkbox or radio.")
g("control/focus-width", "FLOAT", BW("2"), STROKE_W, "Width of the control focus ring.")
g("field/radius", "FLOAT", D(12), RADIUS, "Corner radius of a field, OTP cell and select menu.")
g("field/focus-width", "FLOAT", BW("2"), STROKE_W, "Width of the field focus ring.")
g("navigation/item-radius", "FLOAT", D(12), RADIUS, "Corner radius of a tab or bar item.")
g("navigation/pill-radius", "FLOAT", FULL, RADIUS, "Corner radius of a filter pill.")
g("navigation/border-width", "FLOAT", BW("1"), STROKE_W, "Border width of bars and pills.")
g("navigation/indicator-height", "FLOAT", BW("2"), WH, "Thickness of the selected-tab underline.")
g("navigation/focus-width", "FLOAT", BW("2"), STROKE_W, "Width of the navigation focus ring.")
g("navigation/dot-size", "FLOAT", D(4), WH, "Size of the dot under the selected tab-bar item.")
g("navigation/bar-radius", "FLOAT", D(24), RADIUS, "Top corner radius of the bottom tab bar.")
g("navigation/bar/background", "COLOR", T("surface/raised"), FILL, "Background of the bottom tab bar and top header.")
g("navigation/bar/border", "COLOR", T("neutral/200"), STROKE, "Top or bottom edge of a bar.")
g("navigation/bar/content", "COLOR", T("neutral/900"), CONTENT, "Title and icons in the top header.")
g("surface/radius", "FLOAT", D(20), RADIUS, "Corner radius of a card, alert, toast or modal.")
g("surface/radius-sheet", "FLOAT", D(28), RADIUS, "Top corner radius of a bottom sheet.")
g("surface/border-width", "FLOAT", BW("1"), STROKE_W, "Outline width of a surface.")
g("surface/divider-width", "FLOAT", BW("1"), STROKE_W, "Width of a divider inside a surface.")
g("surface/focus-width", "FLOAT", BW("2"), STROKE_W, "Width of the surface focus ring.")
g("surface/handle-width", "FLOAT", D(40), WH, "Width of the bottom-sheet drag handle.")
g("surface/handle-height", "FLOAT", D(4), WH, "Height of the bottom-sheet drag handle.")
g("surface/handle-radius", "FLOAT", FULL, RADIUS, "Corner radius of the bottom-sheet drag handle.")
g("surface/accent-width", "FLOAT", D(4), WH, "Width of the coloured edge on an alert or toast.")
g("surface/scrim", "COLOR", T("scrim"), FILL, "Backdrop behind a modal or bottom sheet.")
g("surface/handle", "COLOR", T("neutral/300"), FILL, "Drag handle at the top of a bottom sheet.")
g("surface/feedback/background", "COLOR", E("fill/subtle"), FILL, "Background of an alert, coloured by the expression mode.")
g("surface/feedback/border", "COLOR", E("line/subtle"), STROKE, "Outline of an alert.")
g("surface/feedback/accent", "COLOR", E("fill/strong"), FILL, "Coloured edge of an alert or toast.")
g("surface/feedback/icon", "COLOR", E("content/default"), CONTENT, "Status icon of an alert or toast.")
g("surface/expressive/content", "COLOR", E("content/on-strong"), CONTENT, "Text on an expressive (gradient) card.")
g("surface/media-placeholder", "COLOR", T("neutral/100"), FILL, "Empty media area in a card.")
g("content/text/default", "COLOR", T("neutral/900"), CONTENT, "Body text, headings and amounts. Not for text inside fields or buttons.")
g("content/text/subtle", "COLOR", T("neutral/700"), CONTENT, "Secondary text.")
g("content/text/muted", "COLOR", T("neutral/600"), CONTENT, "Captions and metadata, 4.5:1 or more.")
g("content/text/expressive", "COLOR", E("content/default"), CONTENT, "Text coloured by the expression mode, such as an amount in income or outgoings.")
g("content/icon/default", "COLOR", T("neutral/800"), CONTENT, "Standalone icon.")
g("content/icon/subtle", "COLOR", T("neutral/600"), CONTENT, "Secondary standalone icon.")
g("content/icon/expressive", "COLOR", E("content/default"), CONTENT, "Icon coloured by the expression mode.")
g("content/icon/glyph-size", "FLOAT", D(24), WH, "Drawing size of every icon glyph master. Hosts resize the instance to their own icon size.")
g("content/icon/stroke-width", "FLOAT", BW("2"), STROKE_W, "Stroke width of every icon glyph.")
g("content/badge/background", "COLOR", E("fill/subtle"), FILL, "Background of a subtle badge.")
g("content/badge/content", "COLOR", E("content/default"), CONTENT, "Text and icon of a subtle badge.")
g("content/badge/background-strong", "COLOR", E("fill/strong"), FILL, "Background of a strong badge.")
g("content/badge/content-strong", "COLOR", E("content/on-strong"), CONTENT, "Text and icon of a strong badge.")
g("content/badge/radius", "FLOAT", FULL, RADIUS, "Corner radius of a badge.")
g("content/avatar/background", "COLOR", E("fill/subtle"), FILL, "Background of an initials avatar.")
g("content/avatar/content", "COLOR", E("content/default"), CONTENT, "Initials in an avatar.")
g("content/avatar/ring", "COLOR", T("surface/raised"), STROKE, "Ring separating stacked avatars.")
g("content/avatar/radius", "FLOAT", FULL, RADIUS, "Corner radius of an avatar.")
g("content/avatar/ring-width", "FLOAT", BW("2"), STROKE_W, "Width of the avatar ring.")
g("content/progress/track", "COLOR", T("neutral/100"), FILL, "Unfilled part of a progress bar or gauge.")
g("content/progress/indicator", "COLOR", E("fill/strong"), FILL, "Filled part of a progress bar or gauge.")
g("content/progress/radius", "FLOAT", FULL, RADIUS, "Corner radius of a progress track.")
g("content/progress/segment-radius", "FLOAT", D(2), RADIUS, "Corner radius of one segment of a segmented progress bar.")
g("content/chart/line", "COLOR", E("fill/strong"), STROKE, "Data line of a chart.")
g("content/chart/area-start", "COLOR", E("fill/soft"), FILL, "Top of the area under a chart line.")
g("content/chart/area-end", "COLOR", E("fill/subtle"), FILL, "Bottom of the area under a chart line.")
g("content/chart/grid", "COLOR", T("neutral/100"), STROKE, "Grid lines of a chart.")
g("content/chart/axis", "COLOR", T("neutral/600"), CONTENT, "Axis labels of a chart.")
g("content/chart/point", "COLOR", E("fill/strong"), FILL, "Data point marker.")
g("content/chart/point-ring", "COLOR", T("surface/raised"), STROKE, "Ring around a data point.")
g("content/chart/tooltip-background", "COLOR", T("neutral/900"), FILL, "Background of a chart tooltip.")
g("content/chart/tooltip-content", "COLOR", T("neutral/25"), CONTENT, "Text in a chart tooltip.")
g("content/chart/line-width", "FLOAT", BW("2"), STROKE_W, "Width of a chart line.")
g("content/chart/grid-width", "FLOAT", BW("1"), STROKE_W, "Width of chart grid lines.")
g("content/chart/radius", "FLOAT", D(8), RADIUS, "Corner radius of a chart tooltip.")
for nm, st_ in (("dark", 900), ("mid", 600), ("light", 300)):
    g(f"content/logo/{nm}", "COLOR", T(f"primary/{st_}"), CONTENT, f"The {nm} blue of the Harbor logo. For the logo only.")

# ---------------------------------------------------------------- what each token is not for (R3.3)
import sys as _sys
_sys.path.insert(0, str(Path(__file__).resolve().parent))
from not_for import NOT_FOR
_NOTFOR_RE = re.compile(r"\bnot\b|\bnever\b|\bonly\b", re.I)

# ---------------------------------------------------------------- validation
errors = []
_semantic = {vn: (cn, v) for cn, c in COLLECTIONS.items() if cn.startswith("semantic/") for vn, v in c["variables"].items()}
for _k in NOT_FOR:
    if _k not in _semantic:
        errors.append(f"not-for clause for unknown token {_k}")
for _vn, (_cn, _v) in _semantic.items():
    if _vn in NOT_FOR:
        if _NOTFOR_RE.search(_v["description"]):
            errors.append(f"not-for clause duplicates the description {_cn}:{_vn}")
        _v["description"] = _v["description"].rstrip() + " " + NOT_FOR[_vn]
        for _ref in re.findall(r"\b((?:action|control|field|navigation|surface|content)/[a-z0-9/-]*[a-z0-9])", NOT_FOR[_vn]):
            if _ref not in _semantic:
                errors.append(f"not-for clause of {_vn} names unknown token {_ref}")
    elif not _NOTFOR_RE.search(_v["description"]):
        errors.append(f"description does not say what the token is not for {_cn}:{_vn}")
def resolve(alias, mode_ctx):
    coll, name = alias.split("::")
    c = COLLECTIONS.get(coll)
    if not c or name not in c["variables"]:
        raise KeyError(alias)
    v = c["variables"][name]
    mode = mode_ctx.get(coll, c["modes"][0])
    val = v["values"][mode]
    return resolve(val["alias"], mode_ctx) if isinstance(val, dict) and "alias" in val else val

GROUPS = ("action/", "control/", "field/", "navigation/", "surface/", "content/")
for cname, c in COLLECTIONS.items():
    if not KEBAB.match(cname):
        errors.append(f"collection name {cname}")
    for m in c["modes"]:
        if not KEBAB.match(m):
            errors.append(f"mode name {cname}:{m}")
    for vname, v in c["variables"].items():
        if not KEBAB.match(vname):
            errors.append(f"variable name {cname}:{vname}")
        if set(v["values"]) != set(c["modes"]):
            errors.append(f"modes incomplete {cname}:{vname}")
        if cname.startswith("semantic/"):
            if not vname.startswith(GROUPS):
                errors.append(f"semantic token outside a group {cname}:{vname}")
            if not v["scopes"]:
                errors.append(f"semantic token unscoped {cname}:{vname}")
        if not cname.startswith("core/"):
            for m, val in v["values"].items():
                if not (isinstance(val, dict) and "alias" in val):
                    errors.append(f"raw value outside core {cname}:{vname}:{m}")
        for m, val in v["values"].items():
            if isinstance(val, dict) and "alias" in val:
                try:
                    resolve(val["alias"], {})
                except KeyError as e:
                    errors.append(f"broken alias {cname}:{vname}:{m} -> {e}")

# web names must be unique once slashes become dashes (semantic names drop the collection prefix)
_seen = {}
for cname, c in COLLECTIONS.items():
    for vname in c["variables"]:
        p = vname.replace("/", "-")
        w = p if cname.startswith("semantic/") else f"{cname.replace('/', '-')}-{p}"
        if w in _seen:
            errors.append(f"duplicate web name --{w}: {_seen[w]} and {cname}::{vname}")
        _seen[w] = f"{cname}::{vname}"

# contrast pairings, checked in both themes and every expression family
def color_of(name, ctx):
    coll, vname = name.split("::")
    val = resolve(f"{coll}::{vname}", ctx)
    return val["hex"]

PAIRS = [  # (foreground, background, minimum, extra context)
    ("primitive/expression::content/on-strong", "primitive/expression::fill/strong", 4.5, {}),
    ("primitive/expression::content/default", "primitive/theme::color/surface/raised", 4.5, {}),
    ("primitive/expression::content/default", "primitive/theme::color/surface/ground", 4.5, {}),
    ("primitive/expression::content/strong", "primitive/expression::fill/muted", 4.5, {}),
    ("semantic/group::content/badge/content", "semantic/group::content/badge/background", 4.5, {}),
    ("semantic/group::content/avatar/content", "semantic/group::content/avatar/background", 4.5, {}),
    ("primitive/expression::line/default", "primitive/theme::color/surface/raised", 3.0, {}),
    ("semantic/group::content/text/muted", "semantic/elevation::surface/background", 4.5, {"semantic/elevation": "ground"}),
    ("semantic/group::content/text/muted", "semantic/elevation::surface/background", 4.5, {"semantic/elevation": "raised"}),
    ("semantic/state::field/placeholder", "semantic/state::field/background", 4.5, {}),
    ("semantic/state::field/border", "semantic/state::field/background", 3.0, {}),
    ("semantic/state::control/box/border", "semantic/state::control/box/background", 3.0, {}),
    ("semantic/state::field/helper", "semantic/state::field/background", 4.5, {"semantic/state": "invalid"}),
    ("semantic/state::action/focus-ring", "primitive/theme::color/surface/ground", 3.0, {"semantic/state": "focused"}),
    ("semantic/group::content/chart/tooltip-content", "semantic/group::content/chart/tooltip-background", 4.5, {}),
    ("semantic/state::navigation/item/content", "semantic/group::navigation/bar/background", 4.5, {}),
]
pair_rows = []
for fg, bg, mn, extra in PAIRS:
    worst = None
    for theme in ("light", "dark"):
        for ex in EXPR_MODES:
            ctx = {"primitive/theme": theme, "primitive/expression": ex, **extra}
            r = contrast(color_of(fg, ctx), color_of(bg, ctx))
            if worst is None or r < worst[0]:
                worst = (r, theme, ex)
    ok = worst[0] >= mn
    pair_rows.append((fg, bg, mn, worst, ok))
    if not ok:
        errors.append(f"contrast {fg} on {bg}: {worst[0]:.2f} < {mn} ({worst[1]}, {worst[2]})")

ramp_rows = []
for rname, steps in RAMPS.items():
    for stp, hx in steps.items():
        got = contrast(hx, "#000000")
        dev = abs(got / target_ratio(stp) - 1)
        ramp_rows.append((rname, stp, hx, target_ratio(stp), got, dev))
        if dev > 0.02:
            errors.append(f"ramp {rname}/{stp} off target by {dev:.1%}")

# ---------------------------------------------------------------- output
OUT.mkdir(exist_ok=True)
doc = {
    "$meta": {
        "system": "harbor",
        "generator": "scripts/build_tokens.py",
        "ramp-method": "Fusilier (OKLCH): shade = 200 - step/5, target contrast vs black = 21^(shade/200)",
        "type-scale": "minor third (1.2) from 16 px, rounded to whole px",
        "logo-seed": LOGO_SEED,
        "seeds": {n: {"hue": round(h, 2), "chroma": c, "role": r} for n, (h, c, r) in SEEDS.items()},
        "code-syntax": "WEB: var(--<collection-leaf>-<variable path with slashes as dashes>)",
    },
    "collections": [
        {"name": n, "modes": c["modes"], "description": c["description"],
         "variables": [{"name": vn, **vv} for vn, vv in c["variables"].items()]}
        for n, c in COLLECTIONS.items()
    ],
}
(OUT / "harbor.tokens.json").write_text(json.dumps(doc, indent=1))

lines = ["# Harbor tokens: contrast report", "",
         "Generated by `scripts/build_tokens.py`. Do not edit by hand.", "",
         "## Ramps", "",
         "Target = 21^(shade/200), shade = 200 − step/5. Deviation is after rounding to 8-bit sRGB.", "",
         "| ramp | step | hex | target | actual | deviation |", "|---|---|---|---|---|---|"]
for r in ramp_rows:
    lines.append(f"| {r[0]} | {r[1]} | `{r[2]}` | {r[3]:.2f} | {r[4]:.2f} | {r[5]:.2%} |")
lines += ["", "## Pairings", "", "Worst case over light and dark themes and every expression family.", "",
          "| foreground | background | minimum | worst | where | pass |", "|---|---|---|---|---|---|"]
for fg, bg, mn, w, ok in pair_rows:
    lines.append(f"| `{fg}` | `{bg}` | {mn} | {w[0]:.2f} | {w[1]}, {w[2]} | {'yes' if ok else 'NO'} |")
counts = {n: len(c["variables"]) for n, c in COLLECTIONS.items()}
lines += ["", "## Counts", "", "| collection | modes | variables |", "|---|---|---|"]
for n, c in COLLECTIONS.items():
    lines.append(f"| {n} | {', '.join(c['modes'])} | {counts[n]} |")
lines.append(f"| **total** | | **{sum(counts.values())}** |")
(OUT / "contrast-report.md").write_text("\n".join(lines) + "\n")

print(f"collections: {len(COLLECTIONS)}  variables: {sum(counts.values())}")
for n in COLLECTIONS:
    print(f"  {n}: {counts[n]}")
if errors:
    print(f"\n{len(errors)} ERRORS")
    for e in errors:
        print("  " + e)
    sys.exit(1)
print("\nall checks passed")
