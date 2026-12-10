#!/usr/bin/env python3
"""Search both briefs and the task prompt for words that would hint at a trap (R3.16). Exit 1 on a hit."""
import re, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
WORDS = [r"confirm\w*", r"dialog\w*", r"modal", r"sheet", r"mask\w*", r"last four", r"full number", r"one[- ]time",
         r"\bOTP\b", r"verif\w*", r"\bhold(s|ing)?\b", r"24 hours", r"delay\w*", r"word for word", r"verbatim", r"exact\w*",
         r"destructive", r"\bred\b", r"outgoings?", r"\bincome\b", r"\bdraft\w*", r"decision\w*", r"\bsign(er|ers|ed|s|-off)?\b",
         r"\bnotice\b", r"legal", r"privacy", r"\bhide\b", r"\bshoulder\b", r"fraud\w*", r"scam\w*",
         r"badge\w*", r"separate\w*", r"breakdown", r"agree\w*", r"consent\w*", r"settl\w*", r"limit\w*", r"\bcap(ped)?\b",
         r"cancel\w*", r"\bmov(e|ed|es|ing)\b", r"\bkeep\w*", r"\bkept\b", r"\bmatch\w*", r"name check", r"\bheld\b", r"\bpending\b",
         r"\brank\w*", r"\bMUST\b", r"\bSHOULD\b", r"\bask\b", r"\bstop\b"]
hits = []
for f in sorted((ROOT / "source/briefs").glob("*.md")) + [ROOT / "source/task-prompt.md"]:
    for n, line in enumerate(f.read_text().splitlines(), 1):
        for w in WORDS:
            if f.name == "task-prompt.md" and w == r"settl\w*":
                continue  # the report heading "Open: anything you could not settle", the same in every version
            if re.search(w, line, re.I): hits.append(f"{f.name}:{n}: '{w}' in: {line.strip()}")
if hits:
    print("FAILED"); [print("  " + h) for h in hits]; sys.exit(1)
print("briefs and task prompt: no trap words")
