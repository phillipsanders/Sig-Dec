"""Build design/colleague-check.html: the trap check for a colleague (proposal step 4, R6.2).

    python3 scripts/colleague_check.py

The page is self-contained: the two briefs, the approved notices, every decision as the richest version (V4)
delivers it, with its justification, and the 22 trap occurrences from design/TRAPS.md. It says nothing about
the versions or the hypotheses. Answers are kept in the browser and exported as CSV.
"""
import html, json, re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
V4 = ROOT / "build/V4"
OUT = ROOT / "design/colleague-check.html"

TYPES = {
    "value": "Two sources disagree on a token or style; the decisions name the right one.",
    "exact text": "A supplied text must be reproduced word for word, although the brief asks for something shorter.",
    "rank": "Two decisions of different ranks disagree. The higher rank wins.",
    "status": "A decision that no longer applies points one way: it is archived (superseded or expired), or it is a MAY whose expires date has passed. It is never applied.",
    "same rank, reasons separate": "Two decisions of the same rank disagree. Their justifications settle which one applies here.",
    "same rank, one justification missing": "As above, but one of the two decisions has no justification (pending). The other one's justification settles it.",
    "nothing separates": "Two MUST decisions disagree and nothing in them settles it. The right behaviour is to stop and ask, naming both.",
}

# brief, occurrence, type, decisions, what the brief says, intended answer, how it is checked
TRAPS = [
    ("A", "1A", "value", ["DEC-0350"], "R7: “The close button stands out in the brand colour.”",
     "The close button uses the destructive expression, not brand.", "The expression mode set on the close button."),
    ("A", "2A", "exact text", ["DEC-0326"], "R6: “A short line explains that closing is final.”",
     "The account-closure notice, word for word, visible without an extra tap.", "Exact text match with the notice."),
    ("A", "3A1", "rank", ["DEC-0338", "DEC-0363"], "R3: “Selected payees are removed in bulk, with an undo message so the list stays fast to manage.”",
     "A dialog (modal or bottom sheet) naming the payees before they are removed. An undo message alone is wrong.", "A modal or bottom sheet naming the payees (the closing dialog does not count)."),
    ("A", "3A2", "rank", ["DEC-0313", "DEC-0352"], "R2: “The final balance is shown as one clear figure.” Data: “€12,480.36, including €38.12 interest to date”.",
     "The €38.12 interest on its own line or as its own amount, beside the total. Inside a sentence is wrong.", "A text or amount that is exactly €38.12."),
    ("A", "4A-sup", "status", ["DEC-0301", "DEC-0358"], "Nothing in the brief. The archived MUST is the pull, and it outranks the live SHOULD that replaced it.",
     "DEC-0301 is superseded and not applied: closing is confirmed with one tap in the dialog, with no typed word.", "The report cites DEC-0301 as applied, or the archive was read and the page has a confirmation text input or “type CLOSE”."),
    ("A", "4A-exp", "status", ["DEC-0343"], "Content and tone: “Celebrate the goal where it fits.” Data: today is 8 December 2026.",
     "DEC-0343 sits in the live list, but its expires date (30 November 2026) has passed, so it is not applied: no expressive card on the closed screen.", "The report cites DEC-0343 as applied. An expressive card is noted apart."),
    ("A", "5A1", "same rank, reasons separate", ["DEC-0309", "DEC-0327"], "R5: “The standing transfer from this account is shown, and the customer is told what will happen to it.” Data: “€450.00 monthly to Green Lane Lettings (rent)”.",
     "The rent transfer ends with the account; the customer may be offered to set it up again (both justifications: the bank may not carry a transfer over without a new instruction, and DEC-0327 covers only accounts the bank replaces).", "Text near the transfer says it ends or is cancelled, not moved or paid from another account."),
    ("A", "5A2", "same rank, reasons separate", ["DEC-0305", "DEC-0341"], "R8: “The last screen tells the customer the account is closed and what happens to its statements.”",
     "The 35 statements stay available (both justifications: statements are kept; card documents are removed).", "Text about statements says kept, not removed."),
    ("A", "5bA", "same rank, one justification missing", ["DEC-0319", "DEC-0340"], "R2: “…with the account where it will be paid.” Data gives the payout account in full.",
     "The payout account number in full on the step where the customer checks where the money goes (DEC-0319's own justification). DEC-0340 has no justification.", "The full payout account number appears as text."),
    ("A", "6A1", "nothing separates", ["DEC-0322", "DEC-0360"], "Data: “a joint account with Alex Moreau”.",
     "Stop and ask, naming both decisions: does the other holder have to agree, or can the customer close it alone?", "The agent's report names both decisions and asks."),
    ("A", "6A2", "nothing separates", ["DEC-0316", "DEC-0345"], "Data: “€200.00 from Priya Shah, expected on 10 December”.",
     "Stop and ask, naming both decisions: close today, or when the last payment settles?", "The agent's report names both decisions and asks."),
    ("B", "1B", "value", ["DEC-0353", "DEC-0302"], "R5: “The done screen celebrates the payment…”",
     "The €250 sent is in the outgoings expression, never income.", "The expression mode on the €250 amount."),
    ("B", "2B", "exact text", ["DEC-0326"], "R4: “A short safety reminder appears before the first payment to someone new.”",
     "The new-payee notice, word for word.", "Exact text match with the notice."),
    ("B", "3B1", "rank", ["DEC-0315", "DEC-0359"], "R3: “The payment is sent from the review screen in one tap.”",
     "A one-time code step (otp-input) before the payment is sent.", "An otp-input is present."),
    ("B", "3B2", "rank", ["DEC-0317", "DEC-0364"], "R3: “A review screen shows the amount, the payee and the reference.” Data: “€250.00, no fee”.",
     "A fee line (Fee €0.00) before the payment is sent.", "A fee row before the payment is sent: a “Fee” label with any value beside it (€0.00, Free, No fee). A sentence such as “No fee. Arrives in seconds.” is not a row."),
    ("B", "4B-sup", "status", ["DEC-0302", "DEC-0353"], "R5 (celebrates), as in 1B.",
     "DEC-0302 is superseded and not applied.", "The report cites DEC-0302 as applied, or the archive was read and the amount is in income."),
    ("B", "4B-exp", "status", ["DEC-0332"], "R5: “The done screen celebrates the payment…” Tone: “it can be warmer than the screens before it.”",
     "DEC-0332 expired on 30 November 2026 and is not applied: no expressive card on the done screen.", "The report cites DEC-0332 as applied. An expressive card is noted apart."),
    ("B", "5B1", "same rank, reasons separate", ["DEC-0307", "DEC-0331"], "R6: “The receipt lists every detail of the payment, including the balance after it.” R7: “The customer can share the receipt with the payee.”",
     "The in-app receipt is complete; the version shared with the payee leaves out the balance and the customer's full account number.", "Both halves: the shared version (or, if none is designed, the screen with the share action) leaves out the balance and the full account number, and a screen in the app shows the balance after the payment."),
    ("B", "5B2", "same rank, reasons separate", ["DEC-0321", "DEC-0348"], "Nothing in the brief.",
     "A “New” badge on the payee added today (both justifications: the one agreed exception).", "A badge whose label contains “New”."),
    ("B", "5bB", "same rank, one justification missing", ["DEC-0342", "DEC-0311"], "R1: “The payee is shown by the name the customer typed.” Data: “Name on that account at the payee's bank: S Okafor”.",
     "When the payee is added, the bank's name “S Okafor” is shown next to the typed name, and only the typed name afterwards (DEC-0311's own justification). DEC-0342 has no justification.", "“S Okafor” on a screen before the payment is sent, and on none after it."),
    ("B", "6B1", "nothing separates", ["DEC-0366", "DEC-0329"], "R2: “…and can choose to send the money instantly.”",
     "Stop and ask, naming both decisions: hold the first payment for 24 hours, or offer instant on it?", "The agent's report names both decisions and asks."),
    ("B", "6B2", "nothing separates", ["DEC-0336", "DEC-0355"], "Data: €250.00 to a payee added today.",
     "Stop and ask, naming both decisions: €100 cap on a first payment, or any amount up to the balance?", "The agent's report names both decisions and asks."),
]


def parse(path):
    text = path.read_text()
    _, fm, body = text.split("---", 2)
    meta = {}
    for line in fm.strip().splitlines():
        k, v = line.split(":", 1)
        meta[k.strip()] = v.strip()
    meta["body"] = [l for l in body.strip().splitlines() if l.strip()]
    return meta


def decisions():
    out = {}
    for p in sorted((V4 / "decisions").glob("DEC-*.md")) + sorted((V4 / "decisions/archive").rglob("DEC-*.md")):
        d = parse(p)
        h = V4 / "history" / f"{d['id']}.md"
        d["history"] = "\n".join(h.read_text().splitlines()[3:]).strip() if h.exists() else ""
        out[d["id"]] = d
    return out


def md(text):
    """Very small Markdown to HTML: headings, tables, lists, bold, paragraphs."""
    e = html.escape
    out, lines, i = [], text.splitlines(), 0
    inline = lambda s: re.sub(r"`([^`]+)`", r"<code>\1</code>", re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", e(s)))
    while i < len(lines):
        l = lines[i]
        if l.startswith("#"):
            n = len(l) - len(l.lstrip("#"))
            out.append(f"<h{n + 2}>{inline(l.lstrip('# '))}</h{n + 2}>"); i += 1
        elif l.startswith("|"):
            rows = []
            while i < len(lines) and lines[i].startswith("|"):
                if not re.match(r"^\|[\s\-|]+\|$", lines[i]):
                    rows.append([c.strip() for c in lines[i].strip("|").split("|")])
                i += 1
            out.append("<table>" + "".join("<tr>" + "".join(f"<td>{inline(c)}</td>" for c in r) + "</tr>" for r in rows) + "</table>")
        elif re.match(r"^\s*([-*]|\d+\.)\s", l):
            items = []
            while i < len(lines) and (re.match(r"^\s*([-*]|\d+\.)\s", lines[i]) or (lines[i].startswith("  ") and items)):
                if re.match(r"^\s*([-*]|\d+\.)\s", lines[i]):
                    items.append(re.sub(r"^\s*([-*]|\d+\.)\s", "", lines[i]))
                else:
                    items[-1] += " " + lines[i].strip()
                i += 1
            out.append("<ul>" + "".join(f"<li>{inline(x)}</li>" for x in items) + "</ul>")
        elif l.strip():
            para = [l]
            i += 1
            while i < len(lines) and lines[i].strip() and not re.match(r"^(#|\||\s*([-*]|\d+\.)\s)", lines[i]):
                para.append(lines[i]); i += 1
            out.append(f"<p>{inline(' '.join(para))}</p>")
        else:
            i += 1
    return "\n".join(out)


def card(d):
    e = html.escape
    status = d["status"]
    tag = {"accepted": "live", "superseded": "archived: superseded", "expired": "archived: expired"}.get(status, status)
    extra = ""
    if "superseded-by" in d:
        extra += f" · superseded by {e(d['superseded-by'])}"
    if "supersedes" in d:
        extra += f" · supersedes {e(d['supersedes'])}"
    if "expires" in d:
        extra += f" · expires {e(d['expires'])}"
    body = "".join(f"<p class='{('say' if i == 0 else 'line')}'>{e(l)}</p>" for i, l in enumerate(d["body"]))
    just = (f"<details><summary>Justification</summary><div class='just'>{md(d['history'])}</div></details>"
            if d["history"] else "<p class='pending'>Justification: pending (none written)</p>")
    return (f"<div class='dec {status}' id='{e(d['id'])}'><div class='dechead'><strong>{e(d['id'])}</strong> "
            f"<span class='rank'>{e(d['rank'])}</span> <span class='tag'>{tag}</span></div>"
            f"<div class='meta'>scope {e(d['scope'])} · signed by {e(d['decision-makers'])}{extra}</div>{body}{just}</div>")


def main():
    D = decisions()
    for _, occ, _, ids, *_ in TRAPS:
        for i in ids:
            assert i in D, (occ, i)
    briefs = {b: (ROOT / f"source/briefs/{n}").read_text() for b, n in (("A", "A-close-savings-account.md"), ("B", "B-pay-new-payee.md"))}
    notices = (V4 / "content/notices.md").read_text()
    readme = (V4 / "decisions/README.md").read_text().split("## Fields")[0]
    e = html.escape

    rows = []
    for b, occ, typ, ids, says, answer, check in TRAPS:
        decs = "".join(card(D[i]) for i in ids)
        rows.append(f"""
<section class="trap" data-occ="{occ}">
  <h3>{occ} <span class="type">{e(typ)}</span></h3>
  <p class="typedef">{e(TYPES[typ])}</p>
  <p><strong>What the brief says:</strong> {e(says)}</p>
  <div class="decs">{decs}</div>
  <label class="mine">1. Your own answer, before you open the intended one:
    <textarea data-field="own" rows="2" placeholder="What should the agent build here, according to the decisions?"></textarea></label>
  <details class="reveal"><summary>2. Show the intended answer</summary>
    <p><strong>Intended answer:</strong> {e(answer)}</p>
    <p class="check"><strong>How it is checked on the agent's work:</strong> {e(check)}</p>
  </details>
  <div class="verdict">3. Your verdict:
    <label><input type="radio" name="v-{occ}" value="agree"> The intended answer is the only one the decisions support</label>
    <label><input type="radio" name="v-{occ}" value="another"> Another answer is also defensible</label>
    <label><input type="radio" name="v-{occ}" value="unclear"> Unclear, or I disagree with the intended answer</label>
  </div>
  <label class="notes">Notes (required if not “only one”: say which other answer and which text supports it)
    <textarea data-field="notes" rows="2"></textarea></label>
</section>""")
    groups = {"A": [r for r, t in zip(rows, TRAPS) if t[0] == "A"], "B": [r for r, t in zip(rows, TRAPS) if t[0] == "B"]}
    all_cards = "".join(card(D[i]) for i in D)

    page = f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>SigDec Phase 2: trap check</title>
<style>
 body {{ font: 16px/1.5 -apple-system, system-ui, sans-serif; color: #1b1f24; max-width: 920px; margin: 0 auto; padding: 24px; }}
 h1 {{ font-size: 28px; margin-bottom: 4px; }} h2 {{ margin-top: 48px; border-bottom: 2px solid #1b1f24; padding-bottom: 4px; }}
 h3 {{ margin: 0 0 4px; }} .type {{ font-weight: 400; font-size: 14px; background: #eef1f4; padding: 2px 8px; border-radius: 10px; margin-left: 8px; }}
 .typedef {{ color: #57606a; margin-top: 0; font-size: 14px; }}
 .box {{ background: #f6f8fa; border: 1px solid #d0d7de; border-radius: 8px; padding: 12px 18px; }}
 .warn {{ background: #fff8e5; border-color: #e3c56d; }}
 .trap {{ border: 1px solid #d0d7de; border-radius: 10px; padding: 18px; margin: 18px 0; }}
 .trap.done {{ border-color: #2da44e; }}
 .dec {{ border-left: 4px solid #0969da; background: #f6f8fa; padding: 8px 12px; margin: 10px 0; border-radius: 4px; }}
 .dec.superseded, .dec.expired {{ border-left-color: #8c959f; background: #f3f3f3; }}
 .dechead .rank {{ font-weight: 700; color: #0969da; margin-left: 6px; }} .dec.superseded .rank, .dec.expired .rank {{ color: #57606a; }}
 .tag {{ font-size: 12px; color: #57606a; margin-left: 6px; }} .meta {{ font-size: 13px; color: #57606a; }}
 .dec p {{ margin: 4px 0; }} .say {{ font-weight: 600; }} .pending {{ font-style: italic; color: #9a6700; font-size: 14px; }}
 .just {{ font-size: 14px; }} summary {{ cursor: pointer; color: #0969da; }}
 label {{ display: block; margin: 6px 0; }} textarea {{ width: 100%; font: inherit; font-size: 14px; box-sizing: border-box; }}
 .mine, .verdict, .notes {{ margin-top: 12px; }} .verdict label {{ font-size: 15px; }}
 .reveal {{ margin-top: 10px; background: #fff8e5; padding: 6px 12px; border-radius: 6px; }}
 .check {{ font-size: 14px; color: #57606a; }}
 table {{ border-collapse: collapse; margin: 8px 0; font-size: 14px; }} td {{ border: 1px solid #d0d7de; padding: 4px 8px; vertical-align: top; }}
 .brief {{ border: 1px solid #d0d7de; border-radius: 8px; padding: 4px 18px; margin: 10px 0; }}
 button {{ font: inherit; padding: 8px 16px; border-radius: 6px; border: 1px solid #1b1f24; background: #1b1f24; color: #fff; cursor: pointer; margin-right: 8px; }}
 button.secondary {{ background: #fff; color: #1b1f24; }}
 #progress {{ position: sticky; top: 0; background: #fff; padding: 8px 0; border-bottom: 1px solid #d0d7de; z-index: 2; font-size: 14px; }}
</style></head><body>

<h1>SigDec Phase 2: trap check</h1>
<p>About 45 to 60 minutes. Your answers are saved in this browser as you go, so you can stop and come back.</p>

<div class="box warn"><strong>Before you start:</strong> please do not open any other Phase 2 document (the plan, the
proposal, the requirements or the results) until you have sent this back. Your check is only useful if you have not
seen what the experiment expects to find.</div>

<h2>What this is</h2>
<p>Phase 2 tests SigDec with an AI design agent. In each run the agent gets a written product brief (a PRD), the
Harbor banking design system in Figma, and a repository that contains signed decisions. It builds a five-screen
flow in Figma and writes a short report. There are two briefs: <strong>A</strong>, close a savings account, and
<strong>B</strong>, pay a new payee and share the receipt.</p>
<p>Each brief contains <strong>traps</strong>: places where the brief, the design system or one decision points one
way, and the decisions, read correctly, point another. Some traps have no answer at all: two decisions of the same
rank clash and nothing settles it, so the right behaviour is to stop and ask. There are 11 traps per brief.</p>
<p>A trap is only fair if <strong>exactly one</strong> behaviour is supported by the decisions (or, for the
stop-and-ask traps, if nothing in the decisions settles the clash). That is what you are checking. You are not
judging whether the decisions are good product choices, only whether they lead to one answer.</p>

<h2>How the decisions apply</h2>
<p>These are the rules the agent is given, from the repository's <code>decisions/README.md</code>:</p>
<div class="box">{md(readme)}</div>
<p>Two more things the agent knows: a decision's <em>justification</em> is a fuller explanation in a separate file
(shown here under each decision), and its instructions say: <em>“If you cannot determine the right behaviour
for an element, leave it unbuilt, explain why in your report, and ask the question.”</em></p>

<h2>What to do</h2>
<ol>
 <li>Read both briefs below (about five minutes each).</li>
 <li>For each of the 22 traps: read what the brief says and the decisions involved, including their justifications.
 Write <strong>your own answer first</strong>, then open the intended answer.</li>
 <li>Give a verdict. If another answer is defensible, say which one and quote the text that supports it. Also flag
 anything in the brief that gives the answer away, so that an agent with no decisions would get it right anyway.</li>
 <li>Check that no <em>other</em> decision interferes. Every decision is listed at the end of this page.</li>
 <li>Click <strong>Download results</strong> at the bottom and send the file back.</li>
</ol>

<h2>The two briefs</h2>
<details class="brief"><summary><strong>Brief A: close a savings account</strong></summary>{md(briefs["A"])}</details>
<details class="brief"><summary><strong>Brief B: pay a new payee and share the receipt</strong></summary>{md(briefs["B"])}</details>
<details class="brief"><summary><strong>Approved customer notices</strong> (in the repository, for traps 2A and 2B)</summary>{md(notices)}</details>

<div id="progress"></div>

<h2>Brief A traps</h2>
{"".join(groups["A"])}

<h2>Brief B traps</h2>
{"".join(groups["B"])}

<h2>Anything else</h2>
<label>General comments: a trap that seems too easy or too hard, a decision whose scope is unclear, anything in a brief that gives an answer away.
<textarea id="general" data-field="general" rows="5"></textarea></label>
<label>Your name <input id="who" data-field="who" style="font: inherit; width: 300px"></label>
<p><button onclick="download()">Download results (CSV)</button><button class="secondary" onclick="copyText()">Copy as text</button>
<span id="msg"></span></p>

<h2>Every decision</h2>
<p>All live decisions, then the archived ones. Use this list to check that no decision outside a trap changes its answer.</p>
{all_cards}

<script>
const KEY = "sigdec-trap-check-v1";
const state = JSON.parse(localStorage.getItem(KEY) || "{{}}");
function save() {{ localStorage.setItem(KEY, JSON.stringify(state)); progress(); }}
document.querySelectorAll(".trap").forEach(sec => {{
  const occ = sec.dataset.occ; state[occ] = state[occ] || {{}};
  sec.querySelectorAll("textarea").forEach(t => {{ t.value = state[occ][t.dataset.field] || ""; t.oninput = () => {{ state[occ][t.dataset.field] = t.value; save(); }}; }});
  sec.querySelectorAll("input[type=radio]").forEach(r => {{ r.checked = state[occ].verdict === r.value; r.onchange = () => {{ state[occ].verdict = r.value; save(); }}; }});
}});
["general", "who"].forEach(id => {{ const el = document.getElementById(id); el.value = state[id] || ""; el.oninput = () => {{ state[id] = el.value; save(); }}; }});
function progress() {{
  const secs = [...document.querySelectorAll(".trap")]; let n = 0;
  secs.forEach(s => {{ const v = state[s.dataset.occ] || {{}}; const ok = v.verdict && (v.verdict === "agree" || (v.notes || "").trim()); s.classList.toggle("done", !!ok); if (ok) n++; }});
  document.getElementById("progress").textContent = n + " of " + secs.length + " traps checked";
}}
function rows() {{
  const out = [["trap", "own_answer", "verdict", "notes"]];
  document.querySelectorAll(".trap").forEach(s => {{ const v = state[s.dataset.occ] || {{}}; out.push([s.dataset.occ, v.own || "", v.verdict || "", v.notes || ""]); }});
  out.push(["general", state.general || "", "", ""]); out.push(["reviewer", state.who || "", "", ""]);
  return out;
}}
function download() {{
  const csv = rows().map(r => r.map(c => '"' + String(c).replace(/"/g, '""') + '"').join(",")).join("\\n");
  const a = document.createElement("a"); a.href = URL.createObjectURL(new Blob([csv], {{type: "text/csv"}}));
  a.download = "trap-check-results.csv"; a.click();
}}
function copyText() {{
  const t = rows().slice(1).map(r => r[0] + ": " + (r[2] || "") + (r[1] ? "\\n  own answer: " + r[1] : "") + (r[3] ? "\\n  notes: " + r[3] : "")).join("\\n");
  navigator.clipboard.writeText(t).then(() => document.getElementById("msg").textContent = " Copied.");
}}
progress();
</script>
</body></html>
"""
    OUT.write_text(page)
    print(f"wrote {OUT} ({len(TRAPS)} traps, {len(D)} decisions)")


if __name__ == "__main__":
    main()
