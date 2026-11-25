"""G2 instruction, compound-request and public-source regressions; no verifier or sends."""
import importlib.util
import json
import sys
import tempfile
import unittest
from email import policy
from email.parser import BytesParser
from hashlib import sha256
from pathlib import Path

ENGINE = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ENGINE / "03-pipelines"))
spec = importlib.util.spec_from_file_location("g2_sol_findings", ENGINE / "08-audit/checks/G2.py")
g2 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(g2)
from verify.ctx import Ctx, Shared

FOOTER = "If you would rather not get notes like this from me, say so and I will stop."
ASK = "Do you know one person starting a business who might want this built for them?"
PRIVATE = ("172.16.0.1", "172.31.255.255", "10.0.0.1", "192.168.1.1", "127.0.0.1",
           "169.254.169.254", "100.64.0.1", "192.0.2.1", "198.18.0.1", "224.0.0.1",
           "0.0.0.0", "255.255.255.255", "[::1]", "[fc00::1]", "[fe80::1]",
           "[2001:db8::1]", "[::ffff:172.16.0.1]", "[2002:ac10:1::1]", "localhost", "box.local",
           "source.invalid", "source.test", "source.example", "example.com", "box.home.arpa")


def draft(*, footer=FOOTER, ask=ASK, source=None):
    m = BytesParser(policy=policy.default).parsebytes((ENGINE / g2.E / ("cold.eml" if source else "warm.eml")).read_bytes())
    body = m.get_content()
    if source:
        body = body.replace(str(m["X-ZS-Source-Url"]), source)
        m.replace_header("X-ZS-Source-Url", source)
    else:
        body = body.replace(FOOTER, footer).replace(ASK, ask)
    m.set_content(body)
    return m.as_bytes()


class Lint(unittest.TestCase):
    def test_optout_mentions_without_instructions_fail(self):
        for footer in ("I would rather not discuss details.", "Unsubscribe.", "I will stop discussing details.",
                       "If you are not interested in more notes, that is fine.", "Stop emailing.",
                       "If you would rather not hear from me, I will stop."):
            with self.subTest(footer=footer):
                self.assertIn("E05", {e.split()[0] for e in g2.lint(draft(footer=footer))[0]})

    def test_equivalent_recipient_instructions_pass(self):
        for footer in (FOOTER, "If you are not interested in more notes, tell me and I will stop.",
                       "If you don't want more notes, reply and I'll stop.", "To opt out, reply STOP.",
                       "Unsubscribe by replying STOP.", "Reply no to stop receiving emails.",
                       "If you don't want more emails, let me know and I'll stop emailing you.",
                       "Would you rather not get these notes?\nReply no and I will stop."):
            with self.subTest(footer=footer):
                self.assertEqual(g2.lint(draft(footer=footer))[0], [])

    def test_compound_requests_fail_one_ask_rule(self):
        for ask in ("Please reply with a name and schedule a call.",
                    "Please reply with a name and send me your availability.",
                    "Please reply with a name and provide your availability.",
                    "Please share a name and confirm your availability.",
                    "Could you reply with a name and book a call?",
                    "Would a call help, and could you send me a name?"):
            with self.subTest(ask=ask):
                self.assertEqual(len(g2.asks_of(ask)), 2)
                self.assertIn("E03", {e.split()[0] for e in g2.lint(draft(ask=ask))[0]})

    def test_single_request_and_optout_do_not_get_double_counted(self):
        for ask in ("Could you reply with a name?", "Please reply with a first and last name.",
                    "Please reply with a name, or reply stop to opt out."):
            with self.subTest(ask=ask):
                self.assertEqual(len(g2.asks_of(ask)), 1)
        self.assertEqual(g2.asks_of("Reply no and I will stop."), [])
        self.assertEqual(len(g2.asks_of("Reply no and I will stop; schedule a call and send me a name.")), 2)
        self.assertGreaterEqual(len(g2.asks_of("Would you rather not get these notes and schedule a call? Reply no and I will stop.")), 1)

    def test_private_and_reserved_source_hosts_fail_lint(self):
        for host in PRIVATE:
            with self.subTest(host=host):
                self.assertIn("E10", {e.split()[0] for e in g2.lint(draft(source=f"https://{host}/about"))[0]})
        self.assertEqual(g2.lint(draft(source="https://www.evensendesign.com/about"))[0], [])

    def test_valid_url_paths_and_nonstandard_numeric_hosts(self):
        self.assertEqual(g2.lint(draft(source="https://www.evensendesign.com/about%20us"))[0], [])
        for host in ("0xac.0x10.0.1", "0172.16.0.1"):
            self.assertIn("E10", {e.split()[0] for e in g2.lint(draft(source=f"https://{host}/about"))[0]})


class Evidence(unittest.TestCase):
    def part(self, url):
        with tempfile.TemporaryDirectory(prefix="g2-public-source-") as t:
            root = Path(t)
            folder = root / "07-outputs/selected/email"
            (folder / "evidence").mkdir(parents=True)
            raw = draft(source=url)
            msg = BytesParser(policy=policy.default).parsebytes(raw)
            snapshot = str(msg["X-ZS-Source-Quote"]).encode()
            (folder / "evidence/page.txt").write_bytes(snapshot)
            cold = [folder / f"cold-{i}.eml" for i in range(6)]
            for p in cold:
                p.write_bytes(raw)
            (folder / "evidence-check.json").write_text(json.dumps({"pass": True, "drafts": [
                {"draft": p.stem, "url": url, "snapshot": "page.txt", "sha256": sha256(snapshot).hexdigest(), "pass": True}
                for p in cold]}))
            shared = Shared(root, "fixture", "selected")
            try:
                return g2.source_evidence_part(Ctx(shared, "G2"), "07-outputs/selected/email", cold)
            finally:
                shared.close()

    def test_matching_quote_and_hash_cannot_legitimize_private_source(self):
        self.assertTrue(self.part("https://www.evensendesign.com/about")[1])
        for host in PRIVATE:
            with self.subTest(host=host):
                self.assertFalse(self.part(f"https://{host}/about")[1])


if __name__ == "__main__":
    unittest.main()
