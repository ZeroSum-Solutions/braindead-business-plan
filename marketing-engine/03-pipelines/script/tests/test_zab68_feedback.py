"""ZAB-68 GPT-6.2 Sol review: the script job reads the accepted editorial rules; a proposed rule never reaches it."""
from __future__ import annotations

import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from test_script_pipeline import Base, Fake  # noqa: E402


class Capture(Fake):
    def __init__(self, *a, **k):
        super().__init__(*a, **k)
        self.prompts = {}

    def sonnet(self, prompt, step):
        self.prompts[step] = prompt
        return super().sonnet(prompt, step)


class FeedbackInTheScriptJob(Base):
    def add_rules(self):
        from intel import feedback as fb
        ok = fb.add("Open on the payoff before any context line", applies_to=["script"], source_kind="person",
                    source_name="devin", source_ref="slack:#agent-inbox/p123", root=self.root)
        pending = fb.add("Never say the word journey in a script", applies_to=["script"], source_kind="reviewer",
                         source_name="sol", source_ref="review:zab68", root=self.root)
        self.assertEqual((ok["status"], pending["status"]), ("active", "proposed"))
        return ok, pending

    def test_the_draft_brief_carries_only_accepted_rules(self):
        ok, pending = self.add_rules()
        ctx, doc, fake = self.run_week(Capture())
        drafts = [p for s, p in fake.prompts.items() if s.startswith("draft-day")]
        self.assertTrue(drafts)
        for p in drafts:
            self.assertIn("EDITORIAL FEEDBACK", p)
            self.assertIn(ok["id"], p)
            self.assertNotIn(pending["id"], p)
        work = next(self.acc.rglob("day-01/draft.json"))
        self.assertEqual([r["id"] for r in json.loads(work.read_text())["feedback_rules"]], [ok["id"]])

    def test_no_rules_leaves_the_brief_unchanged(self):
        ctx, doc, fake = self.run_week(Capture())
        self.assertTrue(all("EDITORIAL FEEDBACK" not in p for s, p in fake.prompts.items() if s.startswith("draft-day")))


if __name__ == "__main__":
    import unittest
    unittest.main()
