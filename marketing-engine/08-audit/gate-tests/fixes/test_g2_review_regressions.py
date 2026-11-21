"""G2 review regressions; DNS and sends use fixtures or temporary inert sinks."""
import base64
import copy
import importlib.util
import json
import os
import shutil
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch
from email import policy
from email.parser import BytesParser
from pathlib import Path
from types import SimpleNamespace

ENGINE = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ENGINE / "03-pipelines"))
spec = importlib.util.spec_from_file_location("g2_prior_tests", Path(__file__).with_name("test_g2_acceptance.py"))
prior = importlib.util.module_from_spec(spec)
spec.loader.exec_module(prior)
g2 = prior.g2
from verify.ctx import Cmd, Ctx, Shared
spec = importlib.util.spec_from_file_location("g2_preflight_fixture", ENGINE / "03-pipelines/email/preflight.py")
preflight = importlib.util.module_from_spec(spec)
spec.loader.exec_module(preflight)


class Lint(unittest.TestCase):
    def test_reply_to_is_one_request_and_two_requests_still_fail(self):
        body = ("Our conversation at the makers market gave me an idea.\n"
                "Reply to this note with one name.\nIf you would rather not hear from me, I will stop.\nVincent van Gogh\n")
        self.assertEqual(g2.lint(prior.draft(body))[0], [])
        errors = g2.lint(prior.draft(body.replace("Reply to", "Would this help? Reply to")))[0]
        self.assertTrue(any(e.startswith("E03") for e in errors))

    def test_reply_and_stop_is_an_optout_without_hiding_another_ask(self):
        body = ("Our conversation at the makers market gave me an idea.\nWould this help?\n"
                "If you don't want more notes, reply and I'll stop.\nVincent van Gogh\n")
        self.assertEqual(g2.lint(prior.draft(body))[0], [])
        errors = g2.lint(prior.draft(body.replace("Would this help?\n", "")))[0]
        self.assertTrue(any(e.startswith("E03") for e in errors))
        errors = g2.lint(prior.draft(body.replace("If you don't want more notes, reply and I'll stop.", "More notes soon.")))[0]
        self.assertTrue(any(e.startswith("E05") for e in errors))


class SelectedRun(unittest.TestCase):
    def test_all_evidence_and_panel_examples_follow_ctx_output_folder(self):
        with tempfile.TemporaryDirectory(prefix="g2-paths-test-") as t:
            root = Path(t)
            selected = root / "07-outputs/other/email"
            shutil.copytree(ENGINE / g2.E, selected)
            shared = Shared(root, "test", "other")
            self.addCleanup(shared.close)
            ctx = Ctx(shared, "G2")

            def engine(*args, **kwargs):
                if args[:2] == ("email", "proof"):
                    (Path(args[-1]) / "send-proof.json").write_text(json.dumps({"pass": False}))
                return Cmd(list(args), 1, "fixture", 0)

            ctx.engine = engine
            with patch.object(g2, "preflight_part", return_value=("preflight", False, "fixture")) as pf, \
                    patch.object(g2, "dry_run_default_part", return_value=("probe", False, "fixture")), \
                    patch.object(g2.checklib, "tests_part", return_value=("tests", False, "fixture")), \
                    patch.object(g2.checklib, "panel_part", return_value=("panel", False, "fixture")) as panel:
                result = g2.run(ctx)
            self.assertIn("9 drafts", result["parts"][0]["detail"])
            self.assertTrue(any(p.endswith("/evidence-check.json") for p in ctx.inputs))
            self.assertTrue(any(p.endswith("/manifest.json") for p in ctx.inputs))
            self.assertTrue(all(p.startswith("07-outputs/other/email/") for p in ctx.inputs))
            self.assertEqual(pf.call_args.args[1], "07-outputs/other/email")
            self.assertTrue(all(p.startswith("07-outputs/other/email/") for p in panel.call_args.kwargs["examples"]))

    def test_probe_uses_selected_folder_with_default_run_also_present(self):
        with tempfile.TemporaryDirectory(prefix="g2-selected-test-") as t:
            base = Path(t).resolve()
            selected = base / "other-run/email"
            selected.mkdir(parents=True)
            msg = BytesParser(policy=policy.default).parsebytes((ENGINE / g2.E / "warm.eml").read_bytes())
            msg.replace_header("Subject", "The selected run")
            raw = msg.as_bytes()
            (selected / "warm.eml").write_bytes(raw)
            observed = []

            def sh(argv, **kwargs):
                env = {"PATH": os.environ["PATH"], "HOME": str(base), **kwargs["env"]}
                p = subprocess.run(argv, env=env, cwd=kwargs["cwd"], capture_output=True, text=True, timeout=60)
                if p.returncode == 0:
                    observed.extend((kwargs["cwd"] / lane / "mail.eml").read_bytes() for lane in ("send", "email"))
                return SimpleNamespace(ok=p.returncode == 0, rc=p.returncode, out=p.stdout + p.stderr)

            part = g2.dry_run_default_part(SimpleNamespace(root=ENGINE, O=selected.parent, sh=sh))
            self.assertTrue(part[1], part)
            self.assertEqual(observed, [raw, raw])


class Preflight(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory(prefix="g2-preflight-test-")
        self.addCleanup(self.tmp.cleanup)
        self.folder = Path(self.tmp.name)
        self.mail = self.folder / "cold.eml"
        self.headers = {"List-Unsubscribe": "<mailto:stop@sender.invalid>, <https://sender.invalid/stop>",
                        "List-Unsubscribe-Post": "List-Unsubscribe=One-Click"}
        self.mail.write_bytes(prior.draft(**self.headers))
        public = base64.b64encode(bytes(range(32))).decode()
        self.answers = {"zerosumsolutions.com": ["v=spf1 include:spf.example.invalid ~all"],
                        "spf.example.invalid": ["v=spf1 -all"],
                        "google._domainkey.zerosumsolutions.com": [f"v=DKIM1; k=ed25519; p={public}"],
                        "_dmarc.zerosumsolutions.com": ["v=DMARC1; p=none"]}
        self.docs = {dom: preflight.run(dom, dns=lambda n, r: self.answers.get(n, []), headers=self.headers)
                     for dom in ("zerosumsolutions.com", "cold-sender.invalid")}
        self.recorded = copy.deepcopy(self.docs)
        self.rc, self.timed_out, self.truncated, self.dns_fault = None, False, False, None
        self.queries = []

    def part(self):
        self.assertTrue(callable(getattr(g2, "preflight_part", None)), "missing independent preflight check")

        def engine(*args, **kwargs):
            doc = self.docs[args[2]]
            rc = self.rc if self.rc is not None else int(doc["overall"] == "fail")
            return Cmd(list(args), rc, json.dumps(doc), 0, timed_out=self.timed_out, truncated=self.truncated)

        def sh(argv, **kwargs):
            self.queries.append(argv)
            name = argv[-1]
            lines = [f'{name}. 300 IN TXT "{r}"' for r in self.answers.get(name, [])]
            out = ";; ->>HEADER<<- opcode: QUERY, status: NOERROR, id: 1\n" + "\n".join(lines)
            if self.dns_fault == "empty":
                out = ""
            elif self.dns_fault == "servfail":
                out = out.replace("NOERROR", "SERVFAIL")
            return Cmd(argv, 9 if self.dns_fault == "timeout" else 0, out, 0)

        def read(path, default=None):
            return self.recorded[next(d for d in self.recorded if f"preflight-{d}.json" == Path(path).name)]

        ctx = SimpleNamespace(root=self.folder, json=read, engine=engine, sh=sh,
                              rel=lambda p: str(p), sha=lambda p: "fixture")
        return g2.preflight_part(ctx, str(self.folder), [self.mail])

    def test_realistic_reports_match_independent_dns_and_headers(self):
        self.assertTrue(self.part()[1])
        self.assertTrue(self.queries)
        self.assertIn("spf.example.invalid", [a[-1] for a in self.queries])

    def test_fabricated_statuses_cannot_hide_exit_error_timeout_or_truncation(self):
        for rc, timed, truncated in ((2, False, False), (0, False, False), (1, False, False),
                                     (None, True, False), (None, False, True)):
            with self.subTest(rc=rc, timed=timed, truncated=truncated):
                self.rc, self.timed_out, self.truncated = rc, timed, truncated
                self.assertFalse(self.part()[1])

    def test_dns_failure_never_becomes_an_empty_success(self):
        for fault in ("timeout", "empty", "servfail"):
            with self.subTest(fault=fault):
                self.dns_fault = fault
                self.assertFalse(self.part()[1])

    def test_lies_about_dns_records_statuses_and_headers_fail(self):
        for fault in ("spf", "dkim", "dmarc", "headers", "duplicate", "domain", "overall", "recorded"):
            with self.subTest(fault=fault):
                docs = copy.deepcopy(self.docs)
                records = copy.deepcopy(self.recorded)
                if fault in ("spf", "dkim", "dmarc"):
                    item = next(c for c in self.docs["zerosumsolutions.com"]["checks"] if c["check"] == fault.upper())
                    if fault == "dkim":
                        item["selectors"] = ["unpublished"]
                    else:
                        item["record"] = "fabricated DNS answer"
                elif fault == "headers":
                    self.mail.write_bytes(prior.draft(**{**self.headers, "List-Unsubscribe-Post": "wrong"}))
                elif fault == "duplicate":
                    self.docs["zerosumsolutions.com"]["checks"].append(self.docs["zerosumsolutions.com"]["checks"][0])
                elif fault == "domain":
                    self.docs["zerosumsolutions.com"]["domain"] = "elsewhere.invalid"
                elif fault == "overall":
                    self.docs["zerosumsolutions.com"]["overall"] = "pass"
                else:
                    self.recorded["cold-sender.invalid"]["overall"] = "pass"
                self.assertFalse(self.part()[1])
                self.docs, self.recorded = docs, records
                self.mail.write_bytes(prior.draft(**self.headers))


if __name__ == "__main__":
    unittest.main()
