"""G2 opt-out and postal regressions; fixtures are built in memory."""
import importlib.util
import json
import sys
import unittest
from pathlib import Path

ENGINE = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ENGINE / "03-pipelines"))
spec = importlib.util.spec_from_file_location("g2_sol_check", ENGINE / "08-audit/checks/G2.py")
g2 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(g2)
spec = importlib.util.spec_from_file_location("g2_sol_emailcase", ENGINE / "03-pipelines/email/tests/emailcase.py")
case = importlib.util.module_from_spec(spec)
spec.loader.exec_module(case)
eml, rules = case.mod("eml"), case.mod("rules")


class Lint(unittest.TestCase):
    def setUp(self):
        self.ctx = rules.load_context(ENGINE)

    def draft(self, opt, *, kind="warm", address=None, ask=True):
        src = json.loads((ENGINE / g2.E / "src" / f"{kind}.json").read_text())
        src["body"] = [src["body"][1]] + ([src["body"][-1]] if ask else [])
        self.ctx.footers[kind]["opt_out"] = opt
        if address is not None:
            self.ctx.footers[kind]["postal_address"]["value"] = address
        return eml.build(src, self.ctx.footers)

    def assert_valid(self, raw):
        report = rules.lint(eml.parse_bytes(raw), self.ctx)
        self.assertTrue(report["pass"], report["failed_rules"])
        self.assertEqual(g2.lint(raw)[0], [])

    def test_explicit_reply_stop_instructions_are_optouts(self):
        for opt in ("To opt out, reply stop.", 'To opt-out, reply "STOP".', "To opt out, reply ‘stop’."):
            with self.subTest(opt=opt):
                self.assert_valid(self.draft(opt))

    def test_optout_question_and_reply_instruction_are_not_business_asks(self):
        for sep in (" ", "\n"):
            with self.subTest(sep=sep):
                self.assert_valid(self.draft("Would you rather not get these notes?" + sep + "Reply no and I will stop."))

    def test_optout_cannot_supply_the_only_ask_or_hide_an_extra_ask(self):
        for opt in ("To opt out, reply stop.", "Would you rather not get these notes? Reply no and I will stop."):
            with self.subTest(opt=opt, asks=0):
                errors = g2.lint(self.draft(opt, ask=False))[0]
                self.assertTrue(any(e.startswith("E03") for e in errors), errors)
            for extra in (" Would a call help?", " Please reply with one name."):
                with self.subTest(opt=opt, extra=extra):
                    errors = g2.lint(self.draft(opt + extra))[0]
                    self.assertTrue(any(e.startswith("E03") for e in errors), errors)

    def test_absent_optout_still_fails(self):
        errors = g2.lint(self.draft("More notes soon."))[0]
        self.assertTrue(any(e.startswith("E05") for e in errors), errors)

    def test_single_digit_and_other_postal_street_formats_pass(self):
        for street in ("5 Example Court", "5 Example Ct.", "8 Example Place", "9 Example Terrace", "1 Broadway"):
            with self.subTest(street=street):
                self.assert_valid(self.draft("Reply no and I will stop.", kind="cold",
                                             address=f"{street}, Los Angeles, CA 90000"))

    def test_incomplete_postal_addresses_still_fail(self):
        for address in ("5 Example Court", "Example Court, Los Angeles, CA 90000",
                        "5 Example Court, Los Angeles, CA 9000", "5 Example Court 90000"):
            with self.subTest(address=address):
                errors = g2.lint(self.draft("Reply no and I will stop.", kind="cold", address=address))[0]
                self.assertTrue(any(e.startswith("E06") for e in errors), errors)


if __name__ == "__main__":
    unittest.main()
