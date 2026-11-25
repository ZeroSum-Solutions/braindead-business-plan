"""I3 deliverables cannot be replaced by notes or fresh signatures over partial packs."""
import importlib.util
import json
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

ENGINE = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ENGINE / "03-pipelines"))
from _lib.hashing import sha256_bytes
from verify import decisions
from verify.ctx import Ctx, Shared

spec = importlib.util.spec_from_file_location("i3_acceptance", ENGINE / "08-audit/checks/I3.py")
i3 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(i3)


class I3Acceptance(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.shared = Shared(self.root, "i3-test")
        self.addCleanup(self.shared.close)
        self.ctx = Ctx(self.shared, "I3")
        self.records = [r for r in decisions.RECORDS if "I3" in r["rubric"]]
        self.users = {p: f"U_{p.upper()}_TEST" for p in ("devin", "alex", "meagan")}
        self.write("05-brand/people.json", json.dumps({
            "carriers": {"slack_thread": {"enabled": True}},
            "people": [{"id": p, "slack_user_id": u} for p, u in self.users.items()],
            "gate_approvers": {"send": {"default": ["devin"]},
                               "post": {"surfaces": {"aeo_page": ["meagan"]}}},
            "bots": {"slack_user_ids": ["U_BOT_TEST"], "plane_user_ids": []}}))
        for rec in self.records:
            for rel in rec.get("files", []):
                self.write(rel)
        for name in ("warm.eml", "cold.eml", "evidence/source.txt"):
            self.write(f"{i3.O}/email/{name}")
        for slug in ("one", "two", "three"):
            for name in ("page.md", "index.html", "claims.md", "evidence.md"):
                self.write(f"{i3.O}/aeo/pages/{slug}/{name}")

    def write(self, rel, body="fixture\n"):
        p = self.root / rel
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(body)
        return p

    def check(self):
        rows, messages = [], {}
        for n, rec in enumerate(self.records, 1):
            person = rec["who"][0]
            digest = decisions.digest_for(self.root, rec)
            ts = f"170000000{n}.000100"
            text = f"approve {digest}"
            messages[ts] = [{"ts": ts, "user": self.users[person], "text": text, "type": "message"}]
            rows.append({"kind": "recorded", "id": rec["id"], "rubric": rec["rubric"],
                         "digest": digest, "person": person,
                         "evidence": {"carrier": "slack_thread", "channel": decisions.CHANNEL,
                                      "thread_ts": ts, "ts": ts, "user": self.users[person],
                                      "text_sha256": sha256_bytes(text.encode())}})
        self.write(decisions.LOG, "".join(json.dumps(r) + "\n" for r in rows))
        self.shared.dec = decisions.status(self.root, reader=lambda ch, thread: messages[thread])
        for rec in self.records:
            self.assertEqual(self.shared.dec[rec["id"]]["state"], "recorded")
        with patch.object(i3.checklib, "pytest_part", return_value=("separate identity suite", True, "stubbed")):
            return i3.run(self.ctx)

    def assert_machine_failure(self):
        result = self.check()
        self.assertFalse(result["passed"])
        self.assertFalse(result.get("waiting_on_person", False))
        self.assertTrue(any(not p["ok"] for p in result["parts"]))

    def test_complete_pack_stays_waiting_even_with_fresh_human_records(self):
        result = self.check()
        self.assertFalse(result["passed"])
        self.assertTrue(result["waiting_on_person"])
        self.assertTrue(all(p["ok"] for p in result["parts"]), result["parts"])

    def test_each_named_email_is_required_despite_other_glob_matches(self):
        for name in ("warm.eml", "cold.eml"):
            with self.subTest(name=name):
                p = self.root / i3.O / "email" / name
                p.unlink()
                try:
                    self.assert_machine_failure()
                finally:
                    self.write(p.relative_to(self.root))

    def test_aeo_notes_without_any_page_documents_fail(self):
        for name in ("page.md", "index.html"):
            for p in (self.root / i3.O / "aeo/pages").glob(f"*/{name}"):
                p.unlink()
        self.assert_machine_failure()

    def test_each_of_three_pages_needs_source_and_rendered_documents(self):
        for slug in ("one", "two", "three"):
            for name in ("page.md", "index.html"):
                with self.subTest(slug=slug, name=name):
                    p = self.root / i3.O / "aeo/pages" / slug / name
                    p.unlink()
                    try:
                        self.assert_machine_failure()
                    finally:
                        self.write(p.relative_to(self.root))

    def test_empty_deliverables_still_fail(self):
        for rel in ("email/warm.eml", "email/cold.eml", "aeo/pages/one/page.md", "aeo/pages/one/index.html"):
            with self.subTest(rel=rel):
                self.write(f"{i3.O}/{rel}", "")
                self.assert_machine_failure()
                self.write(f"{i3.O}/{rel}")


if __name__ == "__main__":
    unittest.main()
