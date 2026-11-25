"""Regression probes for clean review bullets, concurrent decisions and producer QC."""
import json
import multiprocessing
import subprocess
import tempfile
from pathlib import Path
from unittest import mock

from _lib import envsafe
from _lib.hashing import sha256_file
from _lib.tests.helpers import REAL_ROOT
from verify import codegate, ctx as ctxmod, decisions, runner
from verify.tests.test_verify import Tmp, decision_card


class CleanFindingTests(Tmp):
    def review(self, bullet):
        rel = "08-audit/checks/Z1.py"
        self.put(rel, "value = 1\n")
        output = f"{bullet}\n{codegate.token(rel, sha256_file(self.root / rel))}\nVERDICT: CLEAN\n"
        transcript = "08-audit/checks/reviews/transcripts/Z1.md"
        self.put(transcript, self.session(output))
        self.put(transcript.replace(".md", ".exit"), "0\n")
        codegate.write_record(self.root, "Z1", rel, transcript_rel=transcript, verdict="clean")
        return codegate.check_record(self.root, "Z1", rel)

    def test_block_and_warn_bullets_override_an_authenticated_clean_terminator(self):
        for bullet in ("-", "*"):
            for severity in ("BLOCK", "WARN"):
                for emphasis in ("", "**"):
                    with self.subTest(bullet=bullet, severity=severity, emphasis=emphasis):
                        verdict = self.review(f"{bullet} {emphasis}{severity}{emphasis} file:1 unresolved defect")
                        self.assertFalse(verdict.ok, "a finding passed as clean")
                        self.assertIn("lists BLOCK or WARN", verdict.reason)

    def test_nits_and_clean_prose_remain_eligible(self):
        for text in ("No findings.", "* NIT file:1 optional wording", "- **NIT** file:1 optional wording"):
            with self.subTest(text=text):
                self.assertTrue(self.review(text).ok)


class DecisionTransactionTests(Tmp):
    def setUp(self):
        super().setUp()
        self.put("05-brand/people.json", (REAL_ROOT / "05-brand/people.json").read_text())
        people = json.loads((self.root / "05-brand/people.json").read_text())
        self.user = next(p["slack_user_id"] for p in people["people"] if p["id"] == "devin")
        self.specs = [next(r for r in decisions.RECORDS if r["id"] == rid)
                      for rid in ("HG9-findings-accepted", "H2-monday-read")]
        self.processes = multiprocessing.get_context("fork")

    def prepare(self, name):
        for spec in self.specs:
            for rel in decisions.record_spec(spec, name)["files"]:
                self.put(rel, "fixture evidence\n")
        card, parent = decision_card(self.root, name=name)
        decisions._write(self.root, [card], name=name)
        self.messages = [parent] + [
            {"ts": f"100.{slot + 2}", "user": self.user, "subtype": None,
             "text": "approve " + decisions.digest_for(self.root, spec, name=name)}
            for slot, spec in enumerate(self.specs)]

    def reader(self, channel, thread):
        return self.messages

    def invoke(self, action, slot, name):
        if action == "record":
            decisions.record(self.root, self.specs[slot]["id"], channel=decisions.CHANNEL,
                             thread_ts="100.1", ts=f"100.{slot + 2}", reader=self.reader, name=name)
        elif action == "refresh":
            decisions.refresh(self.root, reader=self.reader, name=name)
        else:
            # Simulate the external boundary; this test never posts or reads credentials.
            response = subprocess.CompletedProcess([], 0, f"ts=200.{slot + 1}", "")
            with mock.patch.object(decisions.subprocess, "run", return_value=response), \
                    mock.patch.object(envsafe, "tool_env", return_value={}):
                decisions.post_card(self.root, name=name)

    def race(self, first, second, name=decisions.ACCEPT):
        self.prepare(name)
        paused, release, started, finished = [self.processes.Event() for _ in range(4)]
        results = self.processes.Queue()
        write = decisions._write

        def worker(action, slot):
            def delayed_write(*args, **kwargs):
                if slot == 0:
                    paused.set()  # The first writer already holds its complete replacement snapshot.
                    if not release.wait(10):
                        raise TimeoutError("first writer was not released")
                return write(*args, **kwargs)

            try:
                if slot == 1:
                    started.set()
                with mock.patch.object(decisions, "_write", delayed_write):
                    self.invoke(action, slot, name)
                results.put((slot, "ok"))
            except Exception as exc:
                results.put((slot, type(exc).__name__))
            finally:
                if slot == 1:
                    finished.set()

        children = [self.processes.Process(target=worker, args=(action, slot))
                    for slot, action in enumerate((first, second))]
        try:
            children[0].start()
            self.assertTrue(paused.wait(5), "first writer did not reach its write")
            children[1].start()
            self.assertTrue(started.wait(5), "second writer did not start")
            # Without a transaction lock the second write finishes before the stale first write.
            # With the lock it waits here until the first transaction is released.
            finished.wait(0.5)
        finally:
            release.set()
            for child in children:
                if child.pid is not None:
                    child.join(10)
                    if child.is_alive():
                        child.terminate()
                        child.join(5)
                        self.fail("decision writer deadlocked")
        self.assertEqual(sorted(results.get(timeout=5) for _ in children), [(0, "ok"), (1, "ok")])
        results.close()
        rows = decisions.read_log(self.root, name=name)
        st = decisions.status(self.root, self.reader, name=name)
        for slot, action in enumerate((first, second)):
            if action == "record":
                self.assertEqual(st[self.specs[slot]["id"]]["state"], "recorded",
                                 "a successful authenticated approval disappeared")
            elif action == "post_card":
                self.assertTrue(any(r.get("kind") == "card" and r.get("ts") == f"200.{slot + 1}" for r in rows),
                                "a successfully posted card disappeared")
            else:
                self.assertTrue(any(r.get("kind") == "external" for r in rows), "refresh output disappeared")

    def test_two_valid_record_operations_preserve_both_approvals_across_processes(self):
        for name in (decisions.ACCEPT, "acceptance-02"):
            with self.subTest(name=name):
                self.race("record", "record", name)

    def test_refresh_and_record_preserve_each_other_in_both_orders(self):
        for order in (("refresh", "record"), ("record", "refresh")):
            with self.subTest(order=order):
                self.race(*order)

    def test_post_card_and_record_preserve_each_other_in_both_orders(self):
        for order in (("post_card", "record"), ("record", "post_card")):
            with self.subTest(order=order):
                self.race(*order)

    def test_post_card_and_refresh_preserve_each_other_in_both_orders(self):
        for order in (("post_card", "refresh"), ("refresh", "post_card")):
            with self.subTest(order=order):
                self.race(*order)


class ProductPrefetchTests(Tmp):
    def test_full_writing_run_does_not_start_qc_in_shared_assets(self):
        self.put("01-plan/RUBRIC.md", (REAL_ROOT / "01-plan/RUBRIC.md").read_text())
        with tempfile.TemporaryDirectory(prefix="verify-shared-assets-") as target:
            shared = Path(target)
            (shared / "existing.txt").write_text("preserve shared input\n")
            (self.root / "assets").symlink_to(shared, target_is_directory=True)
            commands = []

            def run(cx, argv, *_args):
                commands.append(argv)
                if argv[-2:] == ["product", "check"]:
                    self.put("assets/product-work/qc/measurement.txt", "producer QC wrote into shared assets\n")
                return ctxmod.Cmd(argv, 0, "", 0)

            with mock.patch.object(ctxmod.Ctx, "_run", run):
                doc, _ = runner.run_all(self.root, offline=True, rebuild_db=False, index=False, say=lambda _: None)
            self.assertFalse(doc["partial_run"])
            self.assertTrue((self.root / "08-audit/acceptance-01/score.json").is_file())
            self.assertEqual([p.relative_to(shared).as_posix() for p in shared.rglob("*")], ["existing.txt"])
            self.assertEqual((shared / "existing.txt").read_text(), "preserve shared input\n")
            self.assertFalse(any(argv[-2:] == ["product", "check"] for argv in commands))
