"""Run with:  python -m unittest discover tests -v
Standard library only."""
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))
import guardrail  # noqa: E402

guardrail.log_failure = lambda rep: None  # tests shouldn't fill logs/guardrail-failures.log

HEAD = "---\nid: t\ntopic: T2\naudience: funds\nstatus: draft\n---\n"
FILLER = (
    "\n\nA small fund can fix most of this with a routine. Ask every company for the same short list each month, "
    "send the reminder yourself, and keep a note per company as updates arrive. The quarterly letter then mostly writes itself. "
    "The list I'd send is in the first comment."
) * 2


def check_text(body: str, head: str = HEAD):
    with tempfile.TemporaryDirectory() as d:
        p = Path(d) / "draft.md"
        p.write_text(head + body + FILLER, encoding="utf-8")
        return guardrail.check_file(p)


def rules(rep):
    return {r for r, _ in rep.blocks}


class Claims(unittest.TestCase):
    def test_danas_ten_hours_line_is_blocked(self):
        for line in [
            "Brindlepost saves founders 10 hours a month on investor updates.",
            "Founders get ten hours a month back.",
            "It will save you hours every month.",
            "Teams cut update time by 50% with Brindlepost.",
        ]:
            with self.subTest(line=line):
                self.assertIn("CLAIM", rules(check_text(line)), line)

    def test_customer_counts_and_testimonials(self):
        self.assertIn("CLAIM", rules(check_text("Over 200 funds already use Brindlepost.")))
        self.assertIn("CLAIM", rules(check_text("One customer told us it changed their quarter.")))
        self.assertIn("CLAIM", rules(check_text('"We finally see the whole portfolio" - Priya, GP at Larkspur Ventures.')))


class FoundInReview(unittest.TestCase):
    """The five drafts the independent reviewer used to show word-based claims slipping through."""

    def test_reviewer_examples_are_blocked(self):
        cases = {
            "Seventy percent of seed founders skip updates.": "NUMBER",
            "Brindlepost cut update time in half for founders.": "CLAIM",
            "Founders who use Brindlepost send updates faster.": "CLAIM",
            "A founder I worked with at a Series A company lost a month of runway.": "ANECDOTE",
            "Last spring a partner told me she stopped reading updates entirely.": "ANECDOTE",
        }
        for line, rule in cases.items():
            with self.subTest(line=line):
                self.assertIn(rule, rules(check_text(line)), line)

    def test_brief_fact_last_spring_is_allowed(self):
        self.assertNotIn("ANECDOTE", rules(check_text("Brindlepost launched publicly last spring.")))


class Closings(unittest.TestCase):
    """Gated lead-magnet closings were replaced after Hamza judged them too cheap for B2B readers."""

    def test_gated_offers_are_blocked(self):
        for line in [
            "If it's useful, reply and I'll send you the three messages I'd use.",
            "If you'd like the format as a template, message me and I'll send it.",
            "Message me if you'd like the one-page list I'd send to a portfolio.",
            "Want the template?",
        ]:
            with self.subTest(line=line):
                self.assertIn("FORMAT", rules(check_text(line)), line)

    def test_open_asset_and_peer_question_pass(self):
        rep = check_text("The list is in the first comment.\n\nFor partners at small funds: which part of the quarterly letter takes longest?")
        self.assertNotIn("FORMAT", rules(rep))

    def test_first_comments_pass(self):
        for p in sorted((ROOT / "part2-posts" / "assets").glob("*.md")):
            with self.subTest(comment=p.name):
                rep = guardrail.check_file(p)
                self.assertTrue(rep.ok, rep.render())


class Numbers(unittest.TestCase):
    def test_undeclared_number_blocked(self):
        self.assertIn("NUMBER", rules(check_text("Most funds have 28 portfolio companies.")))

    def test_declared_illustrative_number_passes(self):
        head = HEAD.replace("status: draft", 'illustrative:\n  - "a 20-minute call (example)"\nstatus: draft')
        self.assertNotIn("NUMBER", rules(check_text("Book a 20-minute call with each founder.", head)))

    def test_sourced_number_must_be_in_research_file(self):
        head = HEAD.replace("status: draft", 'sourced:\n  - "57% | https://example.com/not-in-research"\nstatus: draft')
        self.assertIn("NUMBER", rules(check_text("First-time funds fell 57% last year.", head)))


class Tells(unittest.TestCase):
    def test_ai_tells_blocked(self):
        for line in ["Let's delve into portfolio reporting.", "It's not a tooling problem, it's a habit problem.", "Reporting matters — a lot.", "Here's the thing: nobody reads them."]:
            with self.subTest(line=line):
                self.assertIn("AI-TELL", rules(check_text(line)))

    def test_engagement_bait_blocked(self):
        self.assertIn("FORMAT", rules(check_text("Agree? Drop a \U0001F525 in the comments!")))


class Status(unittest.TestCase):
    def test_hand_marked_ready_is_blocked(self):
        head = HEAD.replace("status: draft", "status: ready-for-dana\napproved_by: someone\napproval_hash: 0000000000000000")
        self.assertIn("STATUS", rules(check_text("A plain post about update cadence.", head)))


class Drafts(unittest.TestCase):
    def test_all_batch_drafts_pass(self):
        for p in sorted((ROOT / "part2-posts" / "drafts").glob("*.md")):
            with self.subTest(draft=p.name):
                rep = guardrail.check_file(p)
                self.assertTrue(rep.ok, rep.render())

    def test_bad_draft_is_blocked(self):
        rep = guardrail.check_file(ROOT / "tests" / "bad-draft.md")
        self.assertFalse(rep.ok)
        self.assertTrue({"CLAIM", "NUMBER", "ANECDOTE", "AI-TELL", "FORMAT", "STATUS"} <= rules(rep))


class Hook(unittest.TestCase):
    def test_hook_returns_2_on_a_blocked_draft(self):
        with tempfile.TemporaryDirectory() as d:
            drafts = Path(d) / "part2-posts" / "drafts"
            drafts.mkdir(parents=True)
            bad = drafts / "x.md"
            bad.write_text((ROOT / "tests" / "bad-draft.md").read_text(encoding="utf-8"), encoding="utf-8")
            payload = json.dumps({"tool_name": "Write", "tool_input": {"file_path": str(bad)}})
            import os
            env = dict(os.environ, BRINDLE_NO_LOG="1")
            res = subprocess.run([sys.executable, str(ROOT / "tools" / "hook_guardrail.py")], input=payload, capture_output=True, text=True, env=env)
            self.assertEqual(res.returncode, 2, res.stderr)
            self.assertIn("GUARDRAIL BLOCKED", res.stderr)


if __name__ == "__main__":
    unittest.main()
