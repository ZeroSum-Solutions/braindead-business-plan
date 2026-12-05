import unittest

from tests.helpers import HERE  # noqa: F401
from tests.test_audit import FILES, FakeFetch
from zs_aeo.audit import BOT_PURPOSE, BOTS, audit_site


class BotPurpose(unittest.TestCase):
    def test_every_bot_has_a_purpose(self):
        self.assertEqual(set(BOTS), set(BOT_PURPOSE))
        self.assertEqual(set(BOT_PURPOSE.values()), {"answer", "training"})

    def test_blocked_answer_bot_is_named(self):
        r = audit_site("https://z.example", FakeFetch(FILES, ua_status={"OAI-SearchBot": 403}), bot_probe=True)
        self.assertEqual(r["bots"]["OAI-SearchBot"]["purpose"], "answer")
        bots = next(c for c in r["checks"] if c["id"] == "bots")
        self.assertIn("answer bots blocked (out of AI answers): OAI-SearchBot", bots["detail"])
        self.assertIn("Block known AI crawlers", bots["fix"])

    def test_blocked_training_bot_is_not_called_an_answer_bot(self):
        r = audit_site("https://z.example", FakeFetch(FILES, ua_status={"GPTBot": 403}), bot_probe=True)
        bots = next(c for c in r["checks"] if c["id"] == "bots")
        self.assertNotIn("answer bots blocked", bots["detail"])


if __name__ == "__main__":
    unittest.main()
