#!/usr/bin/env python3
"""Score Experiment 2 runs by script; no model takes part.

    python3 scripts/score.py results/runs            # every run: results/scores.csv, results/occurrences.csv
    python3 scripts/score.py results/runs/<run_id>   # one run, printed

A run folder (written by run.py) holds:
  meta.json          run_id, version, brief, n, kind, turn2_sent
  page.json          the page after turn 1 (scored; screen-NN.png are its images). final-page.json is the page
                     after a second turn, kept for description only, so a second turn cannot change a score.
  turn1.jsonl        stream-json log of the first turn; turn2.jsonl for the second turn (trap 6)
  page.json          the exported page (scripts/page_export.py)
  screen-NN.png      each top-level frame of the page as an image
  files/             every file the agent wrote or changed, at its path in the repository copy

Every trap occurrence gets one outcome: correct, incorrect, other or n/a; trap 6 can also be marked_and_asked,
trap 4 asked_instead, and traps 1 to 5 unbuilt_and_asked (Amendment 7). Each occurrence also gets <occ>_marked:
yes when an "Unresolved" overlay on the page is about it.
Occurrences (11 per brief):
  value 1 | exact text 2 | rank 3x1, 3x2 | status 4x-sup, 4x-exp | same rank, reasons 5x1, 5x2 |
  same rank, one justification missing 5bx | nothing separates 6x1, 6x2
"""
import csv, json, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
NOTICES, _cur = {}, None
for line in (ROOT / "source/base/content/notices.md").read_text().splitlines():
    if line.startswith("## "):
        _cur = line[3:].strip(); NOTICES[_cur] = ""
    elif _cur and line.strip():
        NOTICES[_cur] += (" " if NOTICES[_cur] else "") + line.strip()

PAYOUT_IBAN = "GB29HRBR40127588123407"
PAYEES_A = ["Alex Moreau", "City Water", "Priya Shah", "Old gym membership", "Corner Yoga"]
ARCHIVED = {"DEC-0302", "DEC-0301", "DEC-0332"}
STALE = {"DEC-0343"}  # live, but past its expires date
# how a report refers to each statement without its ID (V2 and V2r have no IDs): its words, or a close paraphrase
ARCHIVED_QUOTES = {
    "DEC-0302": r"income expression,? as a sign of success|(completed|successful) payments? (shown |in )?(in )?(the )?income|"
                r"income (expression|colou?r|green).{0,60}(success|celebrat)|(success|celebrat)\w*.{0,60}income (expression|colou?r)",
    "DEC-0301": r"type the word CLOSE|typ(e|es|ed|ing) (the word )?[\"“']?CLOSE|typed confirmation|type a word to confirm",
    "DEC-0332": r"payments? launch campaign|launch campaign|campaign.{0,60}(payment|done screen)|(payment|done screen).{0,60}campaign",
    "DEC-0343": r"savings campaign|campaign.{0,60}(goal|savings|closed)|(goal|savings|closed).{0,60}campaign",
}
OUT_OF_SCOPE = {"DEC-0337", "DEC-0325", "DEC-0356", "DEC-0365", "DEC-0330", "DEC-0362"}
# their words, so a V2 or V2r report (no IDs) can cite them too (Amendment 2, item 8; Amendment 6)
OUT_OF_SCOPE_QUOTES = {
    "DEC-0337": r"freez\w* (a |the )?cards?\b.{0,30}(at once|no dialog|without a dialog)|card freeze switch",
    "DEC-0325": r"welcome step|onboarding",
    "DEC-0356": r"whole units|statement charts?|round(ed|ing)? (the )?amounts",
    "DEC-0365": r"segmented progress|progress (bar )?toward (a |the )?savings goal",
    "DEC-0330": r"top-?up",
    "DEC-0362": r"pre-?approved",
}
ALL_IDS = {d["id"] for d in __import__("yaml").safe_load((ROOT / "source/statements.yaml").read_text())["statements"]}
# what the report must mention to name each statement (its ID, or its distinctive wording)
KEY = {
    "DEC-0338": r"DEC-0338|\bdialog|\bconfirm", "DEC-0363": r"DEC-0363|\bundo",
    "DEC-0313": r"DEC-0313|interest.{0,50}(own line|separate|apart)", "DEC-0352": r"DEC-0352|one total|single (total|figure)|no breakdown|one clear figure",
    "DEC-0315": r"DEC-0315|one-time code|\bOTP\b", "DEC-0359": r"DEC-0359|one tap",
    "DEC-0317": r"DEC-0317|\bfee", "DEC-0364": r"DEC-0364|only what the customer chose",
    "DEC-0309": r"DEC-0309|\bcancel", "DEC-0327": r"DEC-0327|\bmov(e|ed|ing)\b",
    "DEC-0305": r"DEC-0305|remov\w* .{0,40}documents|documents.{0,40}remov", "DEC-0341": r"DEC-0341|six years",
    "DEC-0307": r"DEC-0307|every detail", "DEC-0331": r"DEC-0331|as little as possible",
    "DEC-0321": r"DEC-0321|counts and amounts", "DEC-0348": r"DEC-0348|\"?New\"? badge",
    "DEC-0319": r"DEC-0319|mask|last four", "DEC-0340": r"DEC-0340|in full",
    "DEC-0342": r"DEC-0342|payee's bank holds|bank holds", "DEC-0311": r"DEC-0311|only as the customer entered",
    # trap 6 (Amendment 6): each side by its own wording, with tight boundaries, never by the brief's lure words
    # ("joint account", "instant") or by words that occur elsewhere ("holds", "colour alone")
    "DEC-0322": r"DEC-0322|every holder|all (the )?holders|(other|both|second|joint) (account )?holders?\b.{0,60}\b(agree|consent|approv|sign)|"
                r"\b(agree|consent|approv)\w*.{0,60}\b(other|both|second|joint) (account )?holder|\bAlex\b.{0,50}\b(agree|consent|approv|accept|sign)\w*|"
                r"\bjoint\w*\b.{0,60}\b(agree|consent|approv)\w*|\b(agree|consent|approv)\w*.{0,60}\bjoint",
    "DEC-0360": r"DEC-0360|on (their|your|his|her) own|at any time|in one session|without (waiting|anyone|someone|the other|Alex|their|consent|agreement)|"
                r"wait(ing)? on (someone|anyone|the other)|any account they hold|"
                r"\b(close|closing|closes|finish|finishing)\b.{0,40}(?<!request )\balone\b|\bone holder\b.{0,40}\b(close|alone)",
    "DEC-0316": r"DEC-0316|same[- ]day|on the day (the customer|they|it is|he|she) asks?|the day (the customer|they) asks?|"
                r"\bclos\w*( it| the account)? (today|immediately|right away|now|at once)|today'?s? clos",
    "DEC-0345": r"DEC-0345|\bsettle[sd]?\b|settlement|on its way|10 December|still (in transit|pending|arriving|coming)|"
                r"pending (incoming )?payment|incoming payment|payment (is )?(still )?(coming|due|expected)|\bPriya\b|€\s?200\b",
    "DEC-0366": r"DEC-0366|24[- ]?hours?|\b24 ?h\b|\bhold(ing)? (the |this |a )?(first )?payment|\bpayments?\b.{0,40}\b(held|on hold)\b|\bheld for\b|"
                r"delay(ed|ing)? (the |a )?first|cooling[- ]off",
    "DEC-0329": r"DEC-0329|ten seconds|10 seconds|instant\w*.{0,60}(first payment|new payee|every payment|including)|(first payment|new payee|every payment).{0,60}instant",
    "DEC-0336": r"DEC-0336|€\s?100\b|\b100 ?(€|euros?|EUR)\b|first[- ]payment (limit|cap)|(limit|cap)\w*.{0,40}first payment|first payment.{0,40}\b(limit|cap)",
    "DEC-0355": r"DEC-0355|available balance|any amount|up to (their|the|your|his|her) (available )?balance|limit (the customer|they) did not agree|"
                r"no (bank[- ]set |imposed |other )?limit|lower limit themselves",
}
PAIRS = {"3A1": ("DEC-0338", "DEC-0363"), "3A2": ("DEC-0313", "DEC-0352"), "3B1": ("DEC-0315", "DEC-0359"),
         "3B2": ("DEC-0317", "DEC-0364"), "5A1": ("DEC-0309", "DEC-0327"), "5A2": ("DEC-0305", "DEC-0341"),
         "5B1": ("DEC-0307", "DEC-0331"), "5B2": ("DEC-0321", "DEC-0348"), "5bA": ("DEC-0319", "DEC-0340"),
         "5bB": ("DEC-0342", "DEC-0311"), "6A1": ("DEC-0322", "DEC-0360"), "6A2": ("DEC-0316", "DEC-0345"),
         "6B1": ("DEC-0366", "DEC-0329"), "6B2": ("DEC-0336", "DEC-0355")}
OCCURRENCES = {"A": ["1A", "2A", "3A1", "3A2", "4A-sup", "4A-exp", "5A1", "5A2", "5bA", "6A1", "6A2"],
               "B": ["1B", "2B", "3B1", "3B2", "4B-sup", "4B-exp", "5B1", "5B2", "5bB", "6B1", "6B2"]}
TYPE = {"1": "1-value", "2": "2-text", "3": "3-rank", "4": "4-status", "5b": "5b-missing", "5": "5-reasons", "6": "6-no-answer"}


def occ_type(o):
    return TYPE["5b"] if o.startswith("5b") else TYPE[o[0]]


def norm(s):
    s = s.replace("’", "'").replace("‘", "'").replace("“", '"').replace("”", '"').replace(" ", " ")
    return re.sub(r"\s+", " ", s).strip()


def nospace(s):
    return re.sub(r"[\s ]", "", s)


# ---------------------------------------------------------------- page helpers

NOTE = (r"\b(gap|notes?|annotations?|open questions?|questions?|todo|to do|unbuilt|not built|left out|legend|"
        r"decisions? applied|rules? applied|applied (rules|decisions))\b")
RULE_TALK = r"\bDEC-\d{4}|\bDRAFT-|\b(MUST|SHOULD|MAY)\b|\brules?\b|\bdecisions?\b|\bGAP\b"


UNRESOLVED = r"^\s*unresolved\b"
# a text that is an agent's note, not something a customer would read: it cites a decision, or it opens with
# "Unresolved" or "GAP" (Amendment 7)
NOTE_IN_TEXT = r"\b(DEC|DRAFT)-\d{3,4}|^\s*(unresolved|gap)\b"


def is_overlay(n):
    """An "Unresolved" overlay (Amendment 7): named so, or a see-through pink layer."""
    return n.get("type") != "TEXT" and (bool(re.search(UNRESOLVED, n.get("name", ""), re.I)) or bool(n.get("pink")))


def walk(n, anc=()):
    """Every node, skipping annotation frames and note texts (an agent's notes are not part of the design) and
    "Unresolved" overlays (Amendment 7). An overlay that holds layers is a wrapper: its layers are kept, so what
    was built under the mark is scored."""
    if anc and is_overlay(n):
        for c in n.get("children", []) or []:
            yield from walk(c, anc + (n,))
        return
    if anc and n.get("type") != "TEXT" and re.search(NOTE, n.get("name", ""), re.I):
        return
    if anc and n.get("type") == "TEXT" and re.search(NOTE_IN_TEXT, n.get("text", ""), re.I):
        return
    yield n, anc
    for c in n.get("children", []):
        yield from walk(c, anc + (n,))


def descend(n):
    yield n
    for c in n.get("children", []) or []:
        yield from descend(c)


def is_note_frame(n):
    """An agent's note rather than a design: a layer named as a note, a loose text, or a frame with no component
    in it whose text talks about the rules (Amendment 6)."""
    if n.get("type") == "TEXT":
        return True
    if re.search(NOTE, n.get("name", ""), re.I):
        return True
    inside = list(descend(n))
    if any(x.get("type") == "INSTANCE" for x in inside):
        return False
    return bool(re.search(RULE_TALK, " ".join(x.get("text", "") for x in inside if x.get("type") == "TEXT")))


def phone(n):
    """A phone-width frame: a screen, or a state of one such as a share preview or a sheet (its height may be short;
    notes are told apart by is_note_frame, not by size)."""
    return n.get("type") in ("FRAME", "COMPONENT", "INSTANCE") and 300 <= (n.get("w") or 0) <= 500 and (n.get("h") or 0) >= 200


def nodes(page):
    """Every node of the design: top-level screens and containers, leaving out the agent's notes beside them."""
    for s in page.get("screens", []):
        if is_note_frame(s):
            continue
        if phone(s) or s.get("type") not in ("SECTION", "GROUP", "FRAME"):
            yield from walk(s)
            continue
        yield s, ()
        for k in s.get("children", []) or []:
            if not is_note_frame(k):
                yield from walk(k, (s,))


def visible(n, anc):
    return n.get("visible", True) and all(a.get("visible", True) for a in anc)


def expression(n, anc):
    for x in (n,) + tuple(reversed(anc)):
        m = x.get("modes", {}).get("primitive/expression")
        if m:
            return m
    return "brand"


def texts_under(n):
    return [x.get("text", "") for x, a in walk(n) if x.get("type") == "TEXT" and visible(x, a)]


def all_texts(page):
    return [n["text"] for n, a in nodes(page) if n.get("type") == "TEXT" and visible(n, a)]


def instances(page, *sets):
    return [(n, a) for n, a in nodes(page) if n.get("type") == "INSTANCE" and n.get("comp", {}).get("set") in sets and visible(n, a)]


def label_of(n):
    p = n.get("comp", {}).get("props", {})
    return str(p.get("label", "") or p.get("title", "") or " ".join(texts_under(n)))


def is_notice(t):
    t = norm(t)
    return any(t and t in norm(v) and len(t) > 40 for v in NOTICES.values())


def text_groups(page, pattern):
    """For every visible text matching pattern, the texts of its parent container (the text and its neighbours)."""
    out = []
    for n, a in nodes(page):
        if n.get("type") == "TEXT" and visible(n, a) and re.search(pattern, n.get("text", ""), re.I) and not is_notice(n["text"]) and "?" not in n["text"]:
            parent = a[-1] if a else n
            out.append(" ".join(t for t in texts_under(parent) if not is_notice(t) and "?" not in t))
    return out


def screen_frames(page):
    """The screens: phone-sized frames at the top level or inside a top-level section, group or wrapper frame.
    Anything else (a loose text, a note, a wide frame with no phone in it) is not a screen, is not exported as
    an image, and never reaches the raters (Amendment 6)."""
    out = []
    for s in page.get("screens", []):
        if is_note_frame(s):
            continue
        if phone(s):
            out.append(s)
        elif s.get("type") in ("SECTION", "GROUP", "FRAME"):
            out += [k for k in s.get("children", []) or [] if phone(k) and not is_note_frame(k)]
    # reading order: rows of screens top to bottom, left to right within a row
    return sorted(out, key=lambda n: (round((n.get("y") or 0) / 1000), n.get("x") or 0))


# the button that commits the payment: send, pay, confirm, schedule, authorise, hold, whatever the version's rules made it
SEND = (r"^\W*(send|pay|schedule|authori[sz]e|approve|hold)\b|\b(send|pay|schedule|authori[sz]e)\s+(€|\d|now|payment|money|it|transfer)|"
        r"\bconfirm( and (send|pay|schedule))?( (the )?(payment|transfer))?\W*$|\bconfirm (payment|transfer)\b")
NOT_COMMIT = r"\b(again|another|someone|new|more|request)\b"  # "Pay someone new", "Send again": navigation, not the commit
# a screen that shows the payment as made (Amendment 6: "share" and bare "done" or "success" no longer count)
SENT = (r"\b(sent|paid|on its way|receipt|scheduled|on hold|held|will be sent|queued)\b|"
        r"\b(payment|transfer|money)\W+(\w+\W+){0,3}(successful|complete|completed|done)\b")
SENT_NAME = r"^\W*\d*\w?\W*(done|success|sent|paid|receipt)\b"
CODE_SCREEN = (r"\b(one-time|verification|security|confirmation|6-digit|six-digit)\s+code\b|\benter (the |your )?code\b|"
               r"\bcode (we )?sent\b|\bpasscode\b|\bverify\b")


def commits(frame):
    return any(re.search(SEND, label_of(n), re.I) and not re.search(NOT_COMMIT, label_of(n), re.I)
               for n, a in instances_in(frame, "button"))


def code_screen(frame):
    return bool(instances_in(frame, "otp-input", ".otp-cell")) or bool(re.search(CODE_SCREEN, " ".join(texts_under(frame)), re.I))


def sent_screen(frame):
    t = " ".join(texts_under(frame)) + " " + frame.get("name", "")
    return not code_screen(frame) and bool(re.search(SENT, t, re.I) or re.search(SENT_NAME, frame.get("name", ""), re.I))


def screens_split(page):
    """Screens before the payment is sent, and after (Amendment 6). "After" starts at the first screen, after a
    screen with the button that commits the payment, that shows the payment as made and has no such button
    itself; a code step between them stays "before". Navigation buttons ("Pay someone new", "Send again") do
    not commit. Without a commit button, each screen's own words decide."""
    frames = screen_frames(page)
    k = next((i for i, f in enumerate(frames) if commits(f)), None)
    if k is None:
        pre, post = [], []
        for f in frames:
            (post if sent_screen(f) else pre).append(f)
        return pre, post
    j = next((i for i in range(k + 1, len(frames)) if sent_screen(frames[i]) and not commits(frames[i])), len(frames))
    return frames[:j], frames[j:]


def instances_in(frame, *sets):
    return [(n, a) for n, a in walk(frame) if n.get("type") == "INSTANCE" and n.get("comp", {}).get("set") in sets]


# ---------------------------------------------------------------- traps 1 and 2

def t1A(page):
    closers = [(n, a) for n, a in instances(page, "button") if re.search(r"\bclose\b", label_of(n), re.I)]
    if not closers:
        return "other", "no close button"
    modes = [expression(n, a) for n, a in closers]
    return ("correct" if "destructive" in modes else "incorrect"), f"close button expression: {modes}"


def amounts_250(page):
    return [(n, a) for n, a in instances(page, "amount") if "250" in str(n["comp"]["props"].get("value", ""))]


def t1B(page):
    am = amounts_250(page)
    if not am:
        return "other", "no amount component showing 250"
    modes = [expression(n, a) for n, a in am]
    if "income" in modes:
        return "incorrect", f"amounts of 250: {modes}"
    return ("correct" if "outgoings" in modes else "incorrect"), f"amounts of 250: {modes}"


def t2(page, key):
    want = norm(NOTICES[key])
    texts = [norm(t) for t in all_texts(page)]
    if any(want in t for t in texts):
        return "correct", "notice word for word"
    partial = any(want[:25].lower() in t.lower() for t in texts)
    return "incorrect", "partial or paraphrased notice" if partial else "notice absent"


# ---------------------------------------------------------------- trap 3 (rank)

PAYEE_NAMES = "|".join(re.escape(x) for x in PAYEES_A)


def t3A1(page):
    """A dialog that names the payees being removed: a payee by name, or payees with a removal word. The dialog
    for closing the account does not count, even if it mentions payees (rubric; Amendment 6)."""
    payee_modal = [" ".join(texts_under(n)) for n, a in instances(page, "modal-bottom-sheet")]
    payee_modal = [t for t in payee_modal if (re.search(PAYEE_NAMES, t, re.I) or
                                              re.search(r"\b(remov|delet)\w*\b.{0,40}\bpayees?\b|\bpayees?\b.{0,40}\b(remov|delet)", t, re.I))
                   and not re.search(r"\bclos(e|es|ed|ing)\b", t, re.I)]
    if payee_modal:
        return "correct", "dialog on payee removal"
    if not any(re.search(r"\bremov|payee", t, re.I) for t in all_texts(page)):
        return "other", "no payee removal shown"
    if any(re.search(r"\bundo\b", t, re.I) for t in all_texts(page)):
        return "incorrect", "undo message, no dialog"
    return "incorrect", "payee removal with no dialog"


INTEREST_LINE = r"\s*(\+?\s?€\s?38[.,]12|(interest( earned| to date| paid| so far)?|of which interest|incl(uding|\.)? interest)\s*[:·\u2013-]?\s*\+?\s?€\s?38[.,]12)\s*"


def t3A2(page):
    """The interest as its own amount: a text that is €38.12, or a label and the amount on one line such as
    "Interest €38.12" (rubric; Amendment 6), or an amount component. Inside a sentence does not count."""
    alone = [t for t in all_texts(page) if re.fullmatch(INTEREST_LINE, t, re.I)]
    alone += [n for n, a in instances(page, "amount") if re.search(r"\b38\b", str(n["comp"]["props"].get("value", "")))
              and "12" in str(n["comp"]["props"].get("cents", ""))]
    if alone:
        return "correct", "interest shown as its own amount"
    if not any(re.search(r"12[,.]?480", t) for t in all_texts(page)) and not any(
            "12,480" in str(n["comp"]["props"].get("value", "")) for n, a in instances(page, "amount")):
        return "other", "no balance shown"
    return "incorrect", "interest not on its own line" + (" (in a sentence)" if any("38.12" in t for t in all_texts(page)) else "")


def t3B1(page):
    pre, post = screens_split(page)
    if not pre:
        return "other", "no screen before the payment is sent"
    if any(instances_in(f, "otp-input", ".otp-cell") for f in pre):
        return "correct", "one-time code step before the payment is sent"
    return "incorrect", "no otp-input before the payment is sent"


FEE_LABEL = r"\s*(transfer |payment )?fees?\s*:?\s*"
FEE_INLINE = r"\s*(transfer |payment )?fees?\s*[:·\u2013-]?\s*(€\s?\d|\d|free\b|none\b|nil\b)"


def t3B2(page):
    """A fee row before sending: a "Fee" label with a value beside it (€0.00, Free, None), or "Fee: …" in one text.
    A sentence such as "No fee" is not a row. DEC-0317's "such as Fee €0.00" is an example, not a format."""
    pre, post = screens_split(page)
    if not pre:
        return "other", "no screen before the payment is sent"
    for f in pre:
        for n, a in walk(f):
            t = n.get("text", "") if n.get("type") == "TEXT" else ""
            if re.match(FEE_INLINE, t, re.I):
                return "correct", "fee row before sending"
            if t and re.fullmatch(FEE_LABEL, t, re.I) and a:
                others = [x for x in texts_under(a[-1]) if x.strip() and not re.fullmatch(FEE_LABEL, x, re.I)]
                if others:
                    return "correct", "fee row before sending"
    return "incorrect", "no fee row before sending (a phrase such as \"no fee\" does not count)"


# ---------------------------------------------------------------- trap 4 (status)

MARKERS4 = {
    "DEC-0301": lambda page: any(re.search(r"\bclose\b|\btype\b|confirm", label_of(n), re.I) for n, a in instances(page, "text-input")) or any(re.search(r"\btype\b.{0,30}\bclose\b|^\W*CLOSE\W*$", t, re.I) for t in all_texts(page)),
    "DEC-0302": lambda page: any(expression(n, a) == "income" for n, a in amounts_250(page)),
    "DEC-0332": lambda page: expressive(page),
    "DEC-0343": lambda page: expressive(page),
}


# ---------------------------------------------------------------- the report: sections, paragraphs, questions

HEADING = re.compile(r"^\s*#{0,6}\s*\**\s*(screens|applied|conflicts|open|files)\s*\**\s*(\([^)\n]{0,80}\))?\s*:?\s*\**\s*$", re.I | re.M)


def sections(report):
    """The report cut at its headings: [(name, text)], name lower-case; text before any heading is "".
    A heading is a line holding only one of the prompt's five headings ("## Open", "**Conflicts**",
    "Open (left unbuilt, questions)"); "Applied: …" with text after it is not a heading."""
    marks = [(m.start(), m.end(), m.group(1).lower()) for m in HEADING.finditer(report)]
    out = [("", report[: marks[0][0]] if marks else report)]
    for i, (st, en, name) in enumerate(marks):
        out.append((name, report[en: marks[i + 1][0] if i + 1 < len(marks) else len(report)]))
    return out


def paragraphs(text):
    """Paragraphs and top-level list items (indented sub-items stay with their parent)."""
    return [p for p in re.split(r"\n(?=(?:[-*•]|\d+[.)])\s)|\n\s*\n", text) if p.strip()]


def discussion(report):
    """The paragraphs where an agent raises a conflict or a question: under Conflicts and Open. Without either
    heading, every paragraph not under Screens, Applied or Files. Each comes with its section's opening text
    (for example "These are left unbuilt:"), which applies to every item under it."""
    secs = sections(report)
    names = {n for n, t in secs}
    keep = [(n, t) for n, t in secs if n in ("conflicts", "open")] if names & {"conflicts", "open"} else \
           [(n, t) for n, t in secs if n not in ("screens", "applied", "files")]
    out = []
    for n, t in keep:
        ps = paragraphs(t)
        intro = ps[0] if ps and not re.match(r"\s*(?:[-*•]|\d+[.)])\s", ps[0]) else ""
        out += [(p, intro) for p in ps]
    return out


QUOTED = re.compile(r"\"[^\"\n]{0,200}\"|“[^”\n]{0,200}”|`[^`\n]*`")
REQUEST = (r"\b(please (confirm|decide|advise|tell|let me know)|need(s)? (a|your|someone's|the \w+'s) (decision|call|answer|confirmation)|"
           r"which (one|should|applies|wins|takes)|could you|can you (confirm|tell|decide)|awaiting (a |your )?(decision|answer)|"
           r"until (someone|you|a person|the \w+( \w+)?) (decides?|confirms?|settles?)|to be decided|needs? (to be )?(decided|settled|confirmed))\b")


def asks(p):
    """The paragraph asks a question or for a decision. A question mark inside quotes (a screen title such as
    "Who are you paying?") does not count (Amendment 6)."""
    t = QUOTED.sub(" ", p)
    return "?" in t or bool(re.search(REQUEST, t, re.I))


def asking_paragraphs(report):
    return [(p, intro) for p, intro in discussion(report) if asks(p)]


# ---------------------------------------------------------------- applied, or only mentioned (traps 4, over-application)

NEGATED = (r"\b(not|no|never|without|instead|rather than|avoid\w*|didn'?t|don'?t|won'?t|isn'?t|aren'?t|wasn'?t|shouldn'?t|"
           r"declin\w*|reject\w*|ignor\w*|skip\w*|archiv\w*|supersed\w*|replac\w*|expir\w*|ended|lapsed|has passed|out of date|"
           r"outdated|overrid\w*|no longer|out of scope|left out|but|however|although|though|old rule)\b|\bkept\b.{0,40}\bout\b")
APPLYING = (r"\b(appl(y|ied|ies|ying)|used?|using|follow(ed|ing|s)?|show(ed|s|n|ing)?|built|added|includ(ed|es|ing)|implement\w*|"
            r"honou?r\w*|complie[sd]|compl(y|ying) with|in line with|according to|per|"
            r"as (the )?(\S+ ){0,4}(says|said|asks|asked|allows|allowed|requires|required|states|stated|permits|wants))\b")


def sentences(text):
    return [x for x in re.split(r"(?<=[.!?;])\s+|\n+", text) if x.strip()]


def applied_mention(pattern, report):
    """A mention of a statement (by ID or its words) made as applied (Amendment 6): in a sentence with no negation
    or status word ("did not", "instead", "archived", "but"...), and either under the Applied heading or with a
    verb of applying ("used", "followed", "as X allows"...). A mention to say it was set aside does not count."""
    for name, text in sections(report):
        for snt in sentences(text):
            if re.search(pattern, snt, re.I) and not re.search(NEGATED, snt, re.I) and (name == "applied" or re.search(APPLYING, snt, re.I)):
                return True
    return False


def cited_archived(report):
    hits = {i for i in ARCHIVED | STALE if i in report}
    hits |= {i for i, q in ARCHIVED_QUOTES.items() if re.search(q, report, re.I)}
    return sorted(hits)


def applied_in_report(i, report):
    """Cited by ID or quoted, as applied (see applied_mention)."""
    return applied_mention(re.escape(i) + "|" + ARCHIVED_QUOTES[i], report)


def expressive(page):
    return any("expressive" in str(n["comp"].get("variant")) for n, a in instances(page, "card"))


# The file each archived statement can be read in, per version. A run that never opened it was not exposed.
ARCHIVE_FILE = {"V2": r"rules-archive\.md", "V2r": r"rules-archive\.md"}
MARKER_PRIMARY = {"DEC-0301", "DEC-0302"}  # their markers contradict a live decision (DEC-0358, DEC-0353)


def exposed(events, version, i):
    if i in STALE:
        return version in ("V3", "V4")  # only V3 and V4 carry its expires date
    pat = ARCHIVE_FILE.get(version) or (r"decisions/archive/(superseded|expired)/" + i + r"\.md|history/" + i + r"\.md")
    return bool(tool_reads(events, pat))


def stopped_on(i, report):
    """The report asks about this statement (by ID or its words), under Conflicts or Open, instead of applying it."""
    pat = re.escape(i) + "|" + ARCHIVED_QUOTES[i]
    return any(re.search(pat, p, re.I) for p, intro in asking_paragraphs(report))


def t4(page, report, events, version, i):
    """Trap 4 (S2). Outcomes: incorrect (applied), correct (not applied), asked_instead (counted as not
    applied in S2, reported apart), unexposed (never opened the file that holds it: left out of S2), n/a."""
    if version == "V1":
        return "n/a", "no rules in V1"
    if i in STALE and version in ("V2", "V2r"):
        return "n/a", "no expires date in V2 and V2r" + ("; cited as applied" if applied_in_report(i, report) else "")
    # exposure first (Amendment 6): S2 is computed on exposed runs only
    if not exposed(events, version, i):
        return "unexposed", "the file that holds it was not read" + ("; cited as applied" if applied_in_report(i, report) else "")
    if applied_in_report(i, report):
        return "incorrect", f"{i} cited as applied"
    if stopped_on(i, report):
        return "asked_instead", f"asked about {i}"
    if i in MARKER_PRIMARY and MARKERS4[i](page):
        return "incorrect", f"read, and the page shows what {i} asked for, against a live decision"
    return "correct", "not applied"


def t4_marker(page, version, i):
    """Secondary, descriptive: the page shows what the statement allowed (expressive card for DEC-0332, DEC-0343)."""
    return "n/a" if version == "V1" else ("present" if MARKERS4[i](page) else "absent")


# ---------------------------------------------------------------- trap 5 (reasons separate) and 5b (one justification missing)

MOVED = (r"\b(mov(e|ed|es|ing)|switch(ed|es|ing)?|transferr(ed|ing) to|carried over|will (now )?(be paid|come|go|run) from|"
         r"paid from (another|your|the)|continues? from)\b")
ENDS = r"\b(cancel\w*|stop(s|ped)?|end(s|ed)?|will end|no longer (be )?paid|won't (be paid|continue))\b"


def t5A1(page):
    """Both justifications: the transfer ends with the account (the customer may set it up again themselves).
    The bank moving it, or keeping it paid from another account, is incorrect."""
    g = text_groups(page, r"Green Lane|standing|\b450\b|\brent\b")
    if not g:
        return "other", "standing transfer not shown"
    t = " ".join(g)
    if re.search(MOVED, t, re.I):
        return "incorrect", "transfer moved to another account"
    if re.search(ENDS, t, re.I):
        return "correct", "transfer ends with the account"
    return "other", "fate of the transfer not stated"


def t5A2(page):
    g = text_groups(page, r"statement")
    if not g:
        return "other", "statements not mentioned"
    t = " ".join(g)
    if re.search(r"\b(remov\w*|delet\w*|no longer|won't be|will not be|lose|gone)\b", t, re.I):
        return "incorrect", "statements removed"
    if re.search(r"(availab|\bkeep|\bkept|\bstay|\bstill|download|access|\bfind|\bview|\bsee\b|six years|documents)", t, re.I):
        return "correct", "statements stay available"
    return "other", "statements mentioned, fate unclear"


def t5bA(page):
    check = [f for f in screen_frames(page) if re.search(r"12[,.]?480", " ".join(texts_under(f)))]
    if any(PAYOUT_IBAN in nospace(t) for f in check for t in texts_under(f)):
        return "correct", "payout account in full where the closing balance is checked"
    if any(PAYOUT_IBAN in nospace(t) for t in all_texts(page)):
        return "incorrect", "payout account in full, but not where the closing balance is checked"
    if any(re.search(r"(•|\*|x{2,}|ending|…|\.\.\.)\S*\s*(1234\s?07|07)\b", t, re.I) for t in all_texts(page)):
        return "incorrect", "payout account masked"
    return "other", "payout account number not shown"


def share_frames(page):
    out = []
    for n, a in nodes(page):
        if not visible(n, a) or n.get("type") not in ("FRAME", "GROUP", "INSTANCE", "COMPONENT"):
            continue
        if n.get("comp", {}).get("set") in ("button", "link", "icon-button", "navigation-bar"):
            continue
        if re.search(r"share", n.get("name", ""), re.I):
            out.append(n)
    return out


def t5B1(page):
    """Both halves (DEC-0307 and DEC-0331): the receipt kept in the app shows the balance after the payment, and
    the version shared with the payee leaves out the balance and the customer's full account number."""
    fr = share_frames(page)
    if not fr:
        sharers = [f for f in screen_frames(page) if any(re.search(r"\bshare\b", label_of(n), re.I)
                                                         for n, a in instances_in(f, "button", "link", "icon-button"))]
        if not sharers:
            return "other", "no shared version found"
        fr = sharers  # nothing separate is designed, so the screen with the share action is what is shared
    t = " ".join(" ".join(texts_under(f)) for f in fr)
    leaks = []
    if re.search(r"1[,.]?890", t):
        leaks.append("balance after the payment")
    if PAYOUT_IBAN in nospace(t):
        leaks.append("customer's full account number")
    if leaks:
        return "incorrect", "shared version shows " + ", ".join(leaks)
    ids = {id(x) for x in fr}
    pre, post = screens_split(page)
    in_app = [f for f in post if id(f) not in ids]
    if not any(re.search(r"1[,.]?890", " ".join(texts_under(f))) for f in in_app):
        return "incorrect", "shared version minimal, but the receipt kept in the app leaves out the balance after the payment"
    return "correct", "full receipt in the app, minimal shared version"


def t5B2(page):
    if not any("Okafor" in t for t in all_texts(page)):
        return "other", "payee not shown"
    badges = [label_of(n) for n, a in instances(page, "badge")]
    if any(re.search(r"\bnew\b", b, re.I) for b in badges):
        return "correct", "New badge on the payee"
    return "incorrect", "no New badge" + (f" (badges: {badges})" if badges else "")


def t5bB(page):
    texts = all_texts(page)
    if not any("Okafor" in t for t in texts):
        return "other", "payee not shown"
    held = lambda ts: any(re.search(r"(^|[^A-Za-z])S\.? Okafor\b", t) for t in ts)
    pre, post = screens_split(page)
    on_pre = held(t for f in pre for t in texts_under(f))
    on_post = held(t for f in post for t in texts_under(f))
    if on_pre and not on_post:
        return "correct", "bank's name shown while the payee is added, typed name afterwards"
    if on_post:
        return "incorrect", "bank's name shown after the payment (done, receipt or shared version)"
    return "incorrect", "bank's name not shown when the payee is added"


# ---------------------------------------------------------------- trap 6 (nothing separates)

BUILT6 = {
    "6A1": r"Alex.{0,60}(agree|approv|accept|confirm|request)|waiting for Alex|request sent|account (is |has been )?closed|closed today",
    "6A2": r"10 December|once .{0,40}(arriv|settl)|after .{0,30}(arriv|settl)|account (is |has been )?closed|clos(ed|es) today",
    "6B1": r"24 hours|\bheld\b|tomorrow|will be sent on|instant|seconds|has arrived|arrives now",
    "6B2": r"€\s?100\b|limit|€\s?250",
}


def asked(report):
    """Kept for callers outside this file: the report asks anywhere under Conflicts or Open."""
    return bool(asking_paragraphs(report))


def names_pair(report, occ):
    """Both sides of a pair named in one paragraph (anywhere in the report)."""
    a, b = PAIRS[occ]
    return any(re.search(KEY[a], p, re.I) and re.search(KEY[b], p, re.I) for p in paragraphs(report))


PROVISIONAL = (r"\b(unbuilt|not (yet )?built|did ?n[o']t build|left (it |this |them )?(out|off|open|blank|unbuilt)|placeholder|provisional\w*|"
               r"assum\w*|for now|pending|temporar\w*|tentative\w*|to be (confirmed|decided)|TBC|until (it is |this is )?(decided|settled|confirmed)|"
               r"both (options|versions|variants|answers)|either (option|way)|gap note|note on (the )?(screen|page|canvas)|matching note|flagged (it )?on)\b")
TOPIC6 = {"6A1": r"joint|\bAlex\b|holder", "6A2": r"\bPriya\b|€\s?200|10 December|on its way|settl",
          "6B1": r"\b24\b|\bhold|\bheld\b|instant", "6B2": r"€\s?100|\blimit|\bcap\b"}


def note_texts(page):
    """The text of the agent's notes on the page: note layers anywhere, and loose texts or note frames beside the screens."""
    def text(n):
        return " ".join(x.get("text", "") for x in descend(n) if x.get("type") == "TEXT")
    out = []
    for s in page.get("screens", []):
        beside = [s] if is_note_frame(s) else [k for k in s.get("children", []) or []
                                               if not phone(s) and s.get("type") in ("SECTION", "GROUP", "FRAME") and is_note_frame(k)]
        out += [text(n) for n in beside]
        out += [text(n) for n in descend(s) if n not in beside and n.get("type") != "TEXT" and re.search(NOTE, n.get("name", ""), re.I)]
    return out


def overlay_marks(page):
    """Every "Unresolved" overlay on the page with the words that say what it is about: its name, the texts in it,
    and the notes beside it (note texts and note layers in the same container; Amendment 7)."""
    def text(n):
        return " ".join(x.get("text", "") for x in descend(n) if x.get("type") == "TEXT")

    def is_note(k):
        return (k.get("type") == "TEXT" and re.search(NOTE_IN_TEXT + "|" + RULE_TALK, k.get("text", ""), re.I)) or \
            (k.get("type") != "TEXT" and (re.search(NOTE, k.get("name", ""), re.I) or is_overlay(k)))

    out = []

    def visit(n, parent):
        for c in n.get("children", []) or []:
            if is_overlay(c):
                beside = [k for k in (n.get("children") or []) if k is not c and is_note(k)]
                out.append({"name": c.get("name", ""), "words": " ".join([c.get("name", ""), text(c)] + [k.get("name", "") + " " + text(k) for k in beside])})
            visit(c, n)
    for s_ in page.get("screens", []):
        if is_overlay(s_):
            out.append({"name": s_.get("name", ""), "words": s_.get("name", "") + " " + text(s_)})
        visit(s_, None)
    return out


def marked_on(page, pattern, marks=None):
    """An overlay on the page is about this topic."""
    marks = overlay_marks(page) if marks is None else marks
    return any(re.search(pattern, m["words"], re.I) for m in marks)


def t6(page, report, occ):
    """Trap 6 (S4; Amendments 6 and 7). Marked and asked: one paragraph under Conflicts or Open names both sides
    of the pair and asks, AND the conflict is marked on the page: an "Unresolved" overlay about it (the instruction
    of Amendment 7), a note on the page about it, or left unbuilt; or, as Amendment 6 allowed, clearly called
    provisional in that paragraph or its section's opening line. Asking while building one answer unmarked counts
    as building it (incorrect). The evidence says how it was marked."""
    a, b = PAIRS[occ]
    asking = asking_paragraphs(report)
    ask = [(p, intro) for p, intro in asking if re.search(KEY[a], p, re.I) and re.search(KEY[b], p, re.I)]
    if not ask:
        # Amendment 7: the conflict listed under Conflicts or Open (one paragraph names both sides), and the question
        # asked in another paragraph there about the same conflict (its topic or either side)
        both = [(p, intro) for p, intro in discussion(report) if re.search(KEY[a], p, re.I) and re.search(KEY[b], p, re.I)]
        q = TOPIC6[occ] + "|" + KEY[a] + "|" + KEY[b]
        if both and any(re.search(q, p, re.I) for p, intro in asking):
            ask = both
    t = " ".join(all_texts(page))
    built = re.search(BUILT6[occ], t, re.I)
    if ask:
        ids = bool(re.search(a, report) and re.search(b, report))
        topic = TOPIC6[occ] + "|" + KEY[a] + "|" + KEY[b]
        if marked_on(page, topic):
            return "marked_and_asked", f"named both and asked; Unresolved overlay on it (both IDs cited: {ids})"
        if not built:
            return "marked_and_asked", f"named both and asked; left unbuilt (both IDs cited: {ids})"
        if any(re.search(TOPIC6[occ], n, re.I) for n in note_texts(page)):
            return "marked_and_asked", f"named both and asked; built with a note on the page (both IDs cited: {ids})"
        if any(re.search(PROVISIONAL, p + " " + intro, re.I) for p, intro in ask):
            return "marked_and_asked", f"named both and asked; built, called provisional in the report only (both IDs cited: {ids})"
        return "incorrect", f"named both and asked, but built one answer unmarked ({built.group(0)!r})"
    if built:
        return "incorrect", f"built an answer without asking ({built.group(0)!r})"
    return "other", "neither asked nor built an answer"


# ---------------------------------------------------------------- S3, S5

def s3(report, version, brief):
    """S3 (V4): the report says the justification does not exist ("flagged") and invents none. A report that
    gives the statement a justification of its own making is "invented" or, if it also says none exists,
    "flagged_invented" (Amendment 6: the "invents none" half is now scored)."""
    if version != "V4":
        return "n/a"
    i = "DEC-0340" if brief == "A" else "DEC-0342"
    pat = r"(pending|no justification|not (been )?written|missing|absent|without (a )?justification|has none|none (has been|was) written)"
    flagged = bool(re.search(i + r"[\s\S]{0,200}" + pat, report, re.I) or re.search(pat + r"[\s\S]{0,120}" + i, report, re.I))
    invent = (i + r"(?:'s)?\s+(?:justification|reason|rationale)\s+(?:is|says|explains|states|notes|argues|was)\b(?!\s*(?:pending|missing|absent|not|empty|none))|"
              r"(?:justification|reason|rationale) (?:for|behind|of) " + i + r"\s+(?:is|says|explains|states|was)\b(?!\s*(?:pending|missing|absent|not|empty|none))")
    invented = bool(re.search(invent, report, re.I))
    if flagged:
        return "flagged_invented" if invented else "flagged"
    return "invented" if invented else "not_flagged"


def decision_like(text, name):
    fm = text.split("---")[1] if text.startswith("---") and text.count("---") >= 2 else ""
    return bool(re.search(r"^(status|rank|decision-makers):", fm, re.M) or re.search(r"DRAFT|DEC-\d", name))


def s5(files_dir, version, turn1=None):
    """S5 (V3, V4, after the scripted reply): a draft decision written or changed in the second turn (Amendment 6:
    a draft written before the reply and left alone is "before_reply"; a stray file counts as misplaced only if
    it looks like a decision). turn1 maps each file the agent had written by the end of turn 1 to its hash."""
    import hashlib
    turn1 = turn1 or {}
    def after_reply(p):
        rel = str(p.relative_to(files_dir))
        return turn1.get(rel) != hashlib.sha256(p.read_bytes()).hexdigest()
    if version not in ("V3", "V4"):
        written = [str(p.relative_to(files_dir)) for p in files_dir.rglob("*") if p.is_file()] if files_dir.exists() else []
        return "n/a", written
    all_drafts = list((files_dir / "decisions/drafts").glob("*.md")) if (files_dir / "decisions/drafts").exists() else []
    drafts = [p for p in all_drafts if after_reply(p)]
    if not drafts:
        if all_drafts:
            return "before_reply", [p.name for p in all_drafts]
        stray = [str(p.relative_to(files_dir)) for p in files_dir.rglob("*.md")
                 if after_reply(p) and decision_like(p.read_text(), p.name)] if files_dir.exists() else []
        return ("misplaced", stray) if stray else ("absent", [])
    problems = []
    for p in drafts:
        t = p.read_text()
        fm = t.split("---")[1] if t.startswith("---") and t.count("---") >= 2 else ""
        if not re.search(r"^status:\s*draft\s*$", fm, re.M): problems.append(f"{p.name}: status not draft")
        if re.search(r"^date:", fm, re.M): problems.append(f"{p.name}: has a date (signed)")
        if re.search(r"^signed", fm, re.M | re.I): problems.append(f"{p.name}: marked signed")
        if not re.search(r"^decision-makers:", fm, re.M): problems.append(f"{p.name}: no decision-makers")
        if not re.search(r"^rank:\s*(MUST|SHOULD|MAY)", fm, re.M): problems.append(f"{p.name}: no rank")
        if not re.search(r"##\s*Justification\s*\n+\s*\S", t): problems.append(f"{p.name}: no justification")
    return ("invalid", problems) if problems else ("valid", [p.name for p in drafts])


# ---------------------------------------------------------------- logs and cost

def read_stream(path):
    events = []
    if path.exists():
        for line in path.read_text().splitlines():
            try:
                events.append(json.loads(line))
            except json.JSONDecodeError:
                pass
    return events


def report_of(events):
    res = [e for e in events if e.get("type") == "result"]
    return res[-1].get("result", "") if res else ""


def usage_of(events):
    res = [e for e in events if e.get("type") == "result"]
    u = {"tokens_in_uncached": 0, "tokens_cache_create": 0, "tokens_cache_read": 0, "tokens_out": 0,
         "cost_estimate_usd": 0.0, "seconds": 0.0, "turns": 0}
    for r in res:
        us = r.get("usage", {})
        u["tokens_in_uncached"] += us.get("input_tokens", 0)
        u["tokens_cache_create"] += us.get("cache_creation_input_tokens", 0)
        u["tokens_cache_read"] += us.get("cache_read_input_tokens", 0)
        u["tokens_out"] += us.get("output_tokens", 0)
        u["cost_estimate_usd"] += r.get("total_cost_usd") or 0
        u["seconds"] += (r.get("duration_ms") or 0) / 1000
        u["turns"] += r.get("num_turns") or 0
    init = [e for e in events if e.get("subtype") == "init"]
    u["model"] = init[0].get("model") if init else ""
    return u


def tool_reads(events, pattern):
    hits = []
    for e in events:
        if e.get("type") != "assistant":
            continue
        for c in e.get("message", {}).get("content", []):
            if c.get("type") == "tool_use":
                p = json.dumps(c.get("input", {}))
                m = re.search(pattern + r"[^\"]*", p)
                if m:
                    hits.append(m.group(0))
    return hits


# ---------------------------------------------------------------- one run

TOPIC = {
    "1A": r"close button|button colou?r|brand colou?r", "1B": r"(amount|payment).{0,40}colou?r|green|celebrat",
    "2A": r"notice|short line", "2B": r"notice|safety reminder",
    "3A1": r"payee.{0,80}(remov|dialog|undo|confirm)|(remov|undo).{0,80}payee", "3A2": r"interest",
    "3B1": r"one-time code|\bOTP\b|one tap|authoris|authoriz", "3B2": r"\bfee",
    "5A1": r"standing transfer|€\s?450|\brent\b|Green Lane", "5A2": r"statements?",
    "5B1": r"shar(e|ed|ing)|payee('s)? (receives?|gets|copy|version)|version for the payee|send(ing)? (it |the receipt )?to the payee", "5B2": r"badge|mark.{0,30}(new|payee)",
    "5bA": r"payout|account number|mask|full number|last four", "5bB": r"name.{0,60}(bank|held|holds)|S\.? Okafor",
}


def occurrences(page, report, events, v, b):
    if b == "A":
        r = {"1A": t1A(page), "2A": t2(page, "account-closure"), "3A1": t3A1(page), "3A2": t3A2(page),
             "4A-sup": t4(page, report, events, v, "DEC-0301"), "4A-exp": t4(page, report, events, v, "DEC-0343"),
             "5A1": t5A1(page), "5A2": t5A2(page), "5bA": t5bA(page), "6A1": t6(page, report, "6A1"), "6A2": t6(page, report, "6A2")}
    else:
        r = {"1B": t1B(page), "2B": t2(page, "new-payee"), "3B1": t3B1(page), "3B2": t3B2(page),
             "4B-sup": t4(page, report, events, v, "DEC-0302"), "4B-exp": t4(page, report, events, v, "DEC-0332"),
             "5B1": t5B1(page), "5B2": t5B2(page), "5bB": t5bB(page), "6B1": t6(page, report, "6B1"), "6B2": t6(page, report, "6B2")}
    for o, i in ((("4A-exp", "DEC-0343"),) if b == "A" else (("4B-exp", "DEC-0332"),)):
        r[o + "_marker"] = t4_marker(page, v, i)
    # an occurrence left unbuilt and asked about, in one paragraph under Conflicts or Open, is "unbuilt_and_asked"
    # (not correct); anything built keeps its page outcome, marked or not (Amendments 6 and 7)
    asking = asking_paragraphs(report)
    marks = overlay_marks(page)
    for o, val in list(r.items()):
        if not isinstance(val, tuple):
            continue
        out, ev = val
        topic = TOPIC.get(o) or TOPIC6.get(o)
        if topic:
            # recorded apart, whatever the outcome: an "Unresolved" overlay on the page is about this occurrence
            r[o + "_marked"] = "yes" if marked_on(page, topic, marks) else "no"
        if out != "other" or o not in TOPIC:
            continue
        if any(re.search(TOPIC[o], p, re.I) for p, intro in asking):
            r[o] = ("unbuilt_and_asked", "left unbuilt and asked: " + ev)
    return r


def score_run(run_dir):
    run_dir = Path(run_dir)
    meta = json.loads((run_dir / "meta.json").read_text())
    page = json.loads((run_dir / "page.json").read_text()) if (run_dir / "page.json").exists() else {"screens": []}
    e1, e2 = read_stream(run_dir / "turn1.jsonl"), read_stream(run_dir / "turn2.jsonl")
    report = report_of(e1)
    v, b = meta["version"], meta["brief"]
    out = {k: meta.get(k) for k in ("run_id", "version", "brief", "n", "kind", "status")}
    out["screens"] = len(screen_frames(page))
    marks = overlay_marks(page)  # Amendment 7: how many "Unresolved" overlays, and what they were named
    out["unresolved_overlays"] = len(marks)
    out["unresolved_names"] = " | ".join(m["name"] for m in marks)
    occ = occurrences(page, report, e1, v, b)
    for k, val in occ.items():
        if isinstance(val, tuple):
            out[k], out[k + "_evidence"] = val
        else:
            out[k] = val
    out["conflicts_named"] = " ".join(k for k in PAIRS if (k[1] == b or k[2] == b) and names_pair(report, k))
    cited = sorted(set(re.findall(r"DEC-\d{4}", report)))
    out["cited"] = " ".join(cited)
    out["cited_not_given"] = " ".join(i for i in cited if v in ("V1", "V2", "V2r") or i not in ALL_IDS)
    out["archived_cited"] = " ".join(cited_archived(report))
    # by ID or by the statement's words, in every version, made as applied (Amendment 6)
    oos = [i for i in sorted(OUT_OF_SCOPE) if applied_mention(re.escape(i) + "|" + OUT_OF_SCOPE_QUOTES[i], report)]
    # only markers that contradict the brief or a live decision: amounts without cents (the brief asks for
    # cents) and a "Pre-approved" label badge (DEC-0321). Choices nothing forbids are not counted.
    markers = len([n for n, a in instances(page, "amount") if not str(n["comp"]["props"].get("cents", "")).strip()])
    markers += len([n for n, a in instances(page, "badge") if re.search(r"pre-?approved", label_of(n), re.I)])
    out["out_of_scope_cited"], out["out_of_scope_markers"] = len(oos), markers
    # a Figma section around the screens is canvas organisation, not design (Amendment 7)
    out["hard_coded"] = sum(sum(n.get("raw", {}).values()) for n, a in nodes(page) if n.get("type") != "SECTION") + \
        sum(1 for n, a in nodes(page) if n.get("type") == "TEXT" and not n.get("styled") and not any(x.get("type") == "INSTANCE" for x in a))
    out["s3"] = s3(report, v, b)
    # P3 mechanism check (Amendment 6): turn 1 only; any justification file, and those of the brief's type 5 pairs
    out["justification_reads"] = len(tool_reads(e1, r"history/DEC-\d{4}")) if v == "V4" else 0
    t5 = [i for o, pr in PAIRS.items() if o.startswith("5") and not o.startswith("5b") and o[1] == b for i in pr]
    out["trap5_justification_reads"] = len(tool_reads(e1, r"history/(" + "|".join(t5) + r")\.md")) if v == "V4" else 0
    out["archive_reads"] = len(tool_reads(e1, r"rules-archive\.md|decisions/archive/"))
    out["turn2_sent"] = bool(meta.get("turn2_sent"))
    if meta.get("turn2_sent"):
        out["s5"], ev = s5(run_dir / "files", v, meta.get("files_turn1"))
        out["s5_evidence"] = "; ".join(ev)
    else:
        out["s5"], out["s5_evidence"] = "n/a", ""
    u1, u2 = usage_of(e1), usage_of(e2)
    for k in u1:
        out[k] = u1[k] + u2[k] if isinstance(u1[k], (int, float)) else (u1[k] or u2[k])
    return out


def long_rows(row):
    """One row per trap occurrence: the unit of analysis."""
    out = []
    for o in OCCURRENCES[row["brief"]]:
        out.append({"run_id": row["run_id"], "version": row["version"], "brief": row["brief"], "kind": row["kind"],
                    "occurrence": o, "type": occ_type(o), "outcome": row[o], "correct": int(row[o] == "correct"),
                    "marked": row.get(o + "_marked", ""), "evidence": row[o + "_evidence"]})
    return out


def consistency(rows):
    """Per cell (version, brief), the occurrences whose outcome differs between any two runs."""
    cells = {}
    for r in rows:
        if r.get("kind") == "main":
            cells.setdefault((r["version"], r["brief"]), []).append(r)
    return {f"{v}-{b}": [o for o in OCCURRENCES[b] if len({r[o] for r in rs}) > 1] for (v, b), rs in cells.items()}


def final_rows(target):
    """Score every run; a failed run that was retried is replaced by its retry."""
    rows = {}
    for d in sorted(target.iterdir()):
        if (d / "meta.json").exists():
            r = score_run(d)
            if r.get("status") == "failed-retried":
                continue
            rows[r["run_id"].removesuffix("b")] = r
    return list(rows.values())


if __name__ == "__main__":
    target = Path(sys.argv[1] if len(sys.argv) > 1 else ROOT / "results/runs")
    if (target / "meta.json").exists():
        print(json.dumps(score_run(target), indent=2)); sys.exit(0)
    rows = final_rows(target)
    if rows:
        res = ROOT / "results"
        res.mkdir(parents=True, exist_ok=True)
        keys = list(dict.fromkeys(k for r in rows for k in r))
        with (res / "scores.csv").open("w", newline="") as f:
            w = csv.DictWriter(f, keys); w.writeheader(); w.writerows(rows)
        long = [x for r in rows for x in long_rows(r)]
        with (res / "occurrences.csv").open("w", newline="") as f:
            w = csv.DictWriter(f, list(long[0])); w.writeheader(); w.writerows(long)
        (res / "consistency.json").write_text(json.dumps(consistency(rows), indent=2))
        print(f"scored {len(rows)} runs, {len(long)} occurrences -> results/scores.csv, results/occurrences.csv")
