"""G2 gate regressions. Fixtures and inert send evidence stay in temporary folders."""
import importlib.util
import json
import os
import shutil
import subprocess
import sys
import tempfile
import unittest
from email.message import EmailMessage
from pathlib import Path
from types import SimpleNamespace

ENGINE = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ENGINE / "03-pipelines"))
spec = importlib.util.spec_from_file_location("g2_acceptance", ENGINE / "08-audit/checks/G2.py")
g2 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(g2)


def draft(body=None, **headers):
    m = EmailMessage()
    defaults = {"From": "Vincent van Gogh <vincent@sender.invalid>", "To": "sam@recipient.invalid",
                "Subject": "A question about your studio", "X-ZS-Kind": "warm",
                "X-ZS-Relationship-Text": "Our conversation at the makers market"}
    for key, value in {**defaults, **headers}.items():
        m[key] = value
    m.set_content(body or "Our conversation at the makers market gave me an idea.\n"
                  "Would a short outline help?\nIf you would rather not hear from me, I will stop.\nVincent van Gogh\n")
    return m.as_bytes()


class Lint(unittest.TestCase):
    def test_name_particles_are_valid_and_non_names_still_fail(self):
        self.assertEqual(g2.lint(draft())[0], [])
        for name in ("Vincent", "123 Gogh", "Vincent @@@"):
            with self.subTest(name=name):
                errors, _ = g2.lint(draft(**{"From": f'"{name}" <vincent@sender.invalid>'}))
                self.assertTrue(any(e.startswith("E02") for e in errors))

    def test_url_is_one_whitespace_word_at_the_limit(self):
        body = ("Our conversation at the makers market. Would this help?\n"
                "If you would rather not hear from me, I will stop.\nVincent van Gogh\n"
                "https://example.org/one/two/three/four/five?six=seven&eight=nine\n")
        body += " detail" * (150 - len(body.split()))
        errors, count = g2.lint(draft(body))
        self.assertEqual(count, 150)
        self.assertFalse(any(e.startswith("E07") for e in errors))
        self.assertTrue(any(e.startswith("E07") for e in g2.lint(draft(body + " extra"))[0]))

    def test_familiarity_depends_on_kind_and_relationship_is_required(self):
        self.assertFalse(any(e.startswith("E12") for e in g2.lint(draft())[0]))
        self.assertTrue(any(e.startswith("E12") for e in g2.lint(draft(**{"X-ZS-Kind": "cold"}))[0]))
        self.assertTrue(any(e.startswith("E16") for e in g2.lint(draft(**{"X-ZS-Relationship-Text": "A different connection"}))[0]))
        self.assertTrue(any(e.startswith("E12") for e in g2.lint(draft("Hope you are well. Would this help? Rather not?"))[0]))


class Probe(unittest.TestCase):
    def test_expected_json_without_sink_or_audit_bytes_fails(self):
        ctx = SimpleNamespace(root=ENGINE, sh=lambda *a, **k: SimpleNamespace(ok=True, rc=0,
                              out=json.dumps({"pass": True, "audit_chain": {"ok": True}})))
        self.assertFalse(g2.dry_run_default_part(ctx)[1])

    def test_real_cli_scenarios_leave_checkable_sink_bytes(self):
        with tempfile.TemporaryDirectory(prefix="g2-evidence-test-") as t:
            tmp = Path(t).resolve()
            env = {"PATH": os.environ["PATH"], "PYTHONPATH": str(ENGINE / "03-pipelines"),
                   "PYTHONDONTWRITEBYTECODE": "1", "TMPDIR": str(tmp), "HOME": str(tmp)}
            result = subprocess.run([sys.executable, "-B", str(ENGINE / "08-audit/checks/G2.py"),
                                     "--probe", str(ENGINE), str(tmp)], env=env, cwd=tmp,
                                    capture_output=True, text=True, timeout=60)
            self.assertEqual(result.returncode, 0, result.stderr)
            for lane in ("send", "email"):
                root = tmp / lane
                envelope = json.loads((root / "expected.json").read_text())
                raw = (root / "mail.eml").read_bytes()
                for sid, (allowed, executed, codes, count) in g2.SCEN.items():
                    with self.subTest(lane=lane, scenario=sid):
                        snap = root / sid
                        g2.send_evidence(snap, root, envelope, raw, count)
                        doc = json.loads((snap / "result.json").read_text())
                        observed = doc["result"]
                        self.assertIs(observed["allowed"], allowed)
                        self.assertIs(observed["executed"], executed)
                        self.assertTrue(codes <= {r["code"] for r in observed.get("refusals", [])})
                source = root / "S4a"
                for fault in ("missing-sink", "mail", "audit", "missing-audit", "receipt"):
                    snap = root / fault
                    shutil.copytree(source, snap)
                    if fault == "missing-sink":
                        shutil.rmtree(snap / "data/_sinks")
                    elif fault == "mail":
                        next((snap / "data/_sinks/rehearsal/send").rglob("*.eml")).write_bytes(b"different bytes")
                    elif fault == "missing-audit":
                        (snap / "data/_rehearsal/audit.jsonl").unlink()
                    else:
                        audit = snap / "data/_rehearsal/audit.jsonl"
                        rows = [json.loads(line) for line in audit.read_text().splitlines()]
                        if fault == "audit":
                            rows[0]["actor"] = "changed"
                        else:
                            rows = [r for r in rows if r["action"] != "send.receipt"]
                            prev = "0" * 64
                            for row in rows:
                                row["prev_hash"] = prev
                                row["hash"] = g2._digest({k: v for k, v in row.items() if k != "hash"})
                                prev = row["hash"]
                        audit.write_text("".join(json.dumps(r) + "\n" for r in rows))
                    with self.subTest(lane=lane, fault=fault), self.assertRaises((ValueError, OSError)):
                        g2.send_evidence(snap, root, envelope, raw, 1)

    def test_top_level_parser_and_handler_default_mutations_fail(self):
        for mutation in ("baseline", "parser", "handler"):
            with self.subTest(mutation=mutation), tempfile.TemporaryDirectory(prefix="g2-default-test-") as t:
                base = Path(t).resolve()
                real = base / "source"
                for rel in ("bin", "05-brand", "06-templates/email"):
                    shutil.copytree(ENGINE / rel, real / rel, ignore=shutil.ignore_patterns("__pycache__"))
                for module in ("_lib", "gate", "email", "send", "verify"):
                    shutil.copytree(ENGINE / "03-pipelines" / module, real / "03-pipelines" / module,
                                    ignore=shutil.ignore_patterns("__pycache__", "tests"))
                (real / g2.E).mkdir(parents=True)
                for p in (ENGINE / g2.E).glob("*.eml"):
                    shutil.copyfile(p, real / g2.E / p.name)
                if mutation == "parser":
                    cli = real / "03-pipelines/send/cli.py"
                    cli.write_text(cli.read_text().replace("runner.add_args(parser)",
                                                          "runner.add_args(parser)\n    parser.set_defaults(execute=True)"))
                elif mutation == "handler":
                    runner = real / "03-pipelines/gate/runner.py"
                    runner.write_text(runner.read_text().replace("execute=args.execute", "execute=True"))
                def sh(argv, **kwargs):
                    env = {"PATH": os.environ["PATH"], "HOME": str(base), **kwargs["env"]}
                    p = subprocess.run(argv, env=env, cwd=kwargs["cwd"], capture_output=True, text=True, timeout=60)
                    return SimpleNamespace(ok=p.returncode == 0, rc=p.returncode, out=p.stdout + p.stderr)
                part = g2.dry_run_default_part(SimpleNamespace(root=real, sh=sh))
                self.assertIs(part[1], mutation == "baseline", part)
                if mutation != "baseline":
                    self.assertIn("wrong execute default/flag" if mutation == "parser" else "sink/receipt/consumption counts disagree", part[2])


if __name__ == "__main__":
    unittest.main()
