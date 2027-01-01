"""Tests for the sigdec tool, run on a throwaway copy of examples/harbor.

    python3 -m unittest discover -s tests
"""
import json
import re
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
TOOL = REPO / ".claude" / "skills" / "sig-dec" / "scripts" / "sigdec.py"


class Harbor(unittest.TestCase):
    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp())
        self.root = self.tmp / "harbor"
        shutil.copytree(REPO / "examples" / "harbor", self.root)

    def tearDown(self):
        shutil.rmtree(self.tmp)

    def run_tool(self, *args, stdin=None, today="2027-01-08", ok=True):
        r = subprocess.run([sys.executable, str(TOOL), "--root", str(self.root), "--today", today, *args],
                           input=stdin, capture_output=True, text=True)
        if ok:
            self.assertEqual(r.returncode, 0, r.stderr + r.stdout)
        return r

    def log(self, items):
        return self.run_tool("log", stdin=json.dumps(items)).stdout

    def ids(self, out):
        return re.findall(r"^(L-\w+)", out, re.M)

    # ------------------------------------------------------------ existing behaviour
    def test_validate_and_scope(self):
        self.assertIn("records valid", self.run_tool("validate").stdout)
        out = self.run_tool("scope", "component:data-table", "action:delete").stdout
        self.assertIn("DEC-0004", out)
        self.assertIn("DEC-0012", out)

    def test_promoted_decisions_still_come_back(self):
        out = self.run_tool("scope", "content:colour").stdout
        self.assertIn("DEC-0043", out)
        self.assertIn("promoted into", out)

    def test_calls_come_back_as_hints_until_they_expire(self):
        self.assertIn("archive-payee", self.run_tool("scope", "action:archive").stdout)
        self.assertNotIn("archive-payee", self.run_tool("scope", "action:delete").stdout)
        self.assertNotIn("archive-payee", self.run_tool("scope", "action:archive", today="2027-06-01").stdout)

    # ------------------------------------------------------------ lifecycle
    def test_review_states(self):
        out = self.run_tool("review", today="2027-01-08").stdout
        self.assertIn("DEC-0044   review overdue", out)
        lapsed = self.run_tool("scope", "component:data-table", today="2027-07-01").stdout
        self.assertIn("Lapsed", lapsed)
        self.assertIn("was MAY", lapsed)

    def test_law_based_must_never_lapses(self):
        f = self.root / "decisions" / "DEC-0041.md"
        f.write_text(f.read_text().replace("review: ", "relies-on: [REG-EAA-01]\nreview: ", 1))
        text = f.read_text()
        f.write_text(re.sub(r"review: \d{4}-\d{2}", "review: 2026-01", text))
        out = self.run_tool("scope", "flow:close-account", today="2027-12-01").stdout
        self.assertIn("DEC-0041 · MUST", out)
        self.assertIn("overdue", out)

    # ------------------------------------------------------------ capture and repeats
    def test_log_drops_choices_and_checks_labels(self):
        out = self.log([{"text": "Use 16px padding.", "label": "none", "source": "session"}])
        self.assertIn("Nothing to log", out)
        bad = self.run_tool("log", stdin=json.dumps([{"text": "x", "label": "habit", "source": "s"}]), ok=False)
        self.assertNotEqual(bad.returncode, 0)

    def test_threads_and_recurrences_are_separate_pools(self):
        out = self.log([
            {"text": "Footers should stretch to fill the frame.", "label": "correction", "source": "session",
             "session": "s1", "ts": "2027-01-01T10:00:00Z"},
            {"text": "No, I mean the footer stretches to the full width.", "label": "correction", "source": "session",
             "session": "s1", "ts": "2027-01-01T10:02:00Z"},
            {"text": "Footers need to stretch to fill the frame again.", "label": "correction", "source": "session",
             "session": "s2", "ts": "2027-01-05T09:00:00Z"}])
        a, b, c = self.ids(out)
        cands = {x["item"]: x for x in json.loads(self.run_tool("repeats").stdout)}
        self.assertIn(a, [x["id"] for x in cands[b]["thread_candidates"]])
        self.assertEqual(cands[b]["recurrence_candidates"], [])
        self.assertIn(a, [x["id"] for x in cands[c]["recurrence_candidates"]])
        self.run_tool("link", c, "recurrence", a)
        self.assertNotIn(c, {x["item"] for x in json.loads(self.run_tool("repeats").stdout)})

    # ------------------------------------------------------------ propose, digest, apply
    def propose(self, **kw):
        return self.run_tool("propose", stdin=json.dumps(kw), ok=False)

    def test_propose_checks_the_rank_word(self):
        r = self.propose(rank="SHOULD", say="Footers stretch.", scope=["component:data-table"])
        self.assertNotEqual(r.returncode, 0)
        r = self.propose(rank="SHOULD", say="Footers SHOULD stretch to fill the frame.", scope=["component:data-table"])
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertIn("DEC-0046 proposed → design-system", r.stdout)

    def test_digest_and_apply_round_trip(self):
        self.propose(rank="SHOULD", say="Footers SHOULD stretch to fill the frame.", scope=["component:data-table"])
        self.run_tool("digest")
        d = self.root / "decisions" / "digests" / "2027-01-08.md"
        text = d.read_text()
        for ref in ("DEC-0046", "DEC-0045", "calls/2026-11-15-archive-payee.md", "DEC-0044"):
            self.assertIn(f"### {ref} ·", text)

        def tick(ref, opt, extra=""):
            nonlocal text
            i = text.index(f"### {ref} ·")
            j = text.find("\n### ", i + 5)
            j = len(text) if j < 0 else j
            text = text[:i] + text[i:j].replace(f"- [ ] {opt}", f"- [x] {opt}{extra}", 1) + text[j:]
        tick("DEC-0046", "accept")
        tick("DEC-0045", "reject:", " wrong for JPY")
        tick("calls/2026-11-15-archive-payee.md", "keep as a one-off")
        tick("DEC-0044", "end:", " migration finished")
        d.write_text(text)
        self.run_tool("apply", str(d))
        dec = lambda n: (self.root / "decisions" / f"{n}.md").read_text()
        self.assertIn("status: accepted", dec("DEC-0046"))
        self.assertTrue((self.root / "decisions" / "rejected" / "DEC-0045.md").exists())
        self.assertIn("status: retired", dec("DEC-0044"))
        self.assertIn("status: confirmed one-off",
                      (self.root / "decisions" / "calls" / "2026-11-15-archive-payee.md").read_text())
        self.assertIn("DEC-0046", self.run_tool("scope", "component:data-table").stdout)
        again = self.run_tool("apply", str(d), ok=False)
        self.assertNotEqual(again.returncode, 0)

    def test_question_for_a_rule_without_a_reason(self):
        out = self.log([{"text": "Use this style for all the ID chips.", "label": "judgement", "reason_type": "unknown",
                         "source": "session", "ts": "2027-01-06T10:00:00Z"}])
        (lid,) = self.ids(out)
        self.run_tool("digest")
        d = self.root / "decisions" / "digests" / "2027-01-08.md"
        self.assertIn(f"### {lid} · question", d.read_text())
        d.write_text(d.read_text().replace("- [ ] why: ", "- [x] why: brand kit"))
        self.run_tool("apply", str(d))
        self.run_tool("digest", "--out", str(self.tmp / "next.md"))
        self.assertNotIn(lid, (self.tmp / "next.md").read_text())

    def test_said_as_settled_reaches_the_owners(self):
        out = self.log([{"text": "From now on archive is never destructive.", "label": "sounds-decided",
                         "source": "session", "who": "designer-a", "ts": "2027-01-06T10:00:00Z",
                         "scope": ["action:archive"]}])
        (lid,) = self.ids(out)
        self.run_tool("digest")
        d = self.root / "decisions" / "digests" / "2027-01-08.md"
        self.assertIn(f"### {lid} · settled · to: product", d.read_text())
        d.write_text(d.read_text().replace("- [ ] draft a proposal", "- [x] draft a proposal"))
        self.run_tool("apply", str(d))
        self.assertIn(f"rule from {lid}", self.run_tool("review").stdout)

    # ------------------------------------------------------------ drift
    def test_drift_classifies_and_never_copies_a_broken_change(self):
        out = self.run_tool("drift", "run", "--side", "figma", "--before", "sync/figma/previous.json",
                            "--after", "sync/figma/variables.json", "--other", "sync/code/tokens.json",
                            "--who", "designer-a").stdout
        self.assertIn("1 untouched · 1 touch a rule · 1 contradict a rule", out)
        items = {f.name: f.read_text() for f in (self.root / "decisions" / "drift").glob("*.md")}
        primary = next(v for k, v in items.items() if "action-primary" in k)
        self.assertIn("status: open", primary)
        self.assertIn("nothing is copied until answered", primary)
        danger = next(v for k, v in items.items() if "feedback-danger" in k)
        self.assertIn("`#C8102E`", danger)
        self.assertIn("spacing.card.padding", (self.root / "sync" / "to-sync.md").read_text())
        name = next(k for k in items if "action-primary" in k)
        self.run_tool("drift", "answer", name[:-3], "one-off")
        self.assertTrue(any("drift-" in f.name for f in (self.root / "decisions" / "calls").glob("*.md")))

    def test_tamper_guard(self):
        cfg = self.root / "decisions" / "config.json"
        c = json.loads(cfg.read_text()); c["require_accepted_in"] = True; cfg.write_text(json.dumps(c))
        r = self.run_tool("validate", ok=False)
        self.assertIn("accepted without accepted-in", r.stderr + r.stdout)

    # ------------------------------------------------------------ tidy and seed
    def test_tidy_expires_old_calls_but_not_pending_ones(self):
        self.run_tool("tidy", today="2027-06-01")
        self.assertIn("status: expired",
                      (self.root / "decisions" / "calls" / "2026-11-15-archive-payee.md").read_text())

    def test_seed_keeps_live_decisions_and_lists_musts(self):
        out = self.tmp / "seed"
        self.run_tool("seed", str(out))
        self.assertTrue((out / "decisions" / "DEC-0004.md").exists())
        self.assertFalse((out / "decisions" / "DEC-0045.md").exists())  # never signed
        self.assertIn("DEC-0004 · review", (out / "decisions" / "digests" / "ratification.md").read_text())


if __name__ == "__main__":
    unittest.main()
