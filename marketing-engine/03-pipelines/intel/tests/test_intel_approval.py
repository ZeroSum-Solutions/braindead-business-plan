"""C1: the creator list is approved by a person's Slack reply, read back and verified. Injected Slack reader, no network."""
from __future__ import annotations

import argparse
import json
import os
import shutil
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from _lib import paths
from _lib.data import Store
from intel import approval, cli, planted, runner

ENGINE = paths.engine_root()
DEVIN = "U0BUD0MBFBN"
CH = "C0CGC45FS2E"
POSTED = "1763500000.000100"


def cid(n):
    return "UC" + str(n).zfill(22)


def reply(ts, text, user=DEVIN, **extra):
    return {"ts": ts, "user": user, "text": text, "thread_ts": POSTED, **extra}


class Flow(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)
        (self.root / "05-brand").mkdir()
        shutil.copy(ENGINE / "05-brand" / "people.json", self.root / "05-brand" / "people.json")
        (self.root / "07-outputs/acceptance-01/intel").mkdir(parents=True)
        self.env = mock.patch.dict(os.environ, {"ZS_ENGINE_ROOT": str(self.root)})
        self.env.start()
        self.store = Store(self.root)
        for i, h in enumerate(("alpha", "beta")):
            self.store.append("creators", {"platform": "youtube", "handle": h, "url": f"https://www.youtube.com/@{h}", "added_by": "intel-scout",
                                           "status": "proposed", "source_url": f"https://www.youtube.com/@{h}", "rights_note": "Public page.",
                                           "data": {"channel_id": cid(i), "name": h}}, idempotency_key=f"k{i}")
        self.store.append("creators", {"platform": "youtube", "handle": "nochan", "url": "https://www.youtube.com/@nochan", "added_by": "inbox",
                                       "status": "proposed", "source_url": "https://www.youtube.com/@nochan", "rights_note": "Public page."},
                          idempotency_key="k9")

    def tearDown(self):
        self.env.stop()
        self.tmp.cleanup()

    def args(self, action, handles=None):
        return argparse.Namespace(action=action, handles=handles)

    def request(self):
        return cli.cmd_watchlist(self.args("request"), poster=lambda text: (True, POSTED))

    def req(self):
        return json.loads(approval.request_path().read_text())

    def test_old_flags_are_gone(self):
        p = argparse.ArgumentParser()
        cli.register(p)
        with self.assertRaises(SystemExit):
            p.parse_args(["watchlist", "approve", "--by", "devin", "--ref", "x"])

    def test_request_lists_only_creators_with_a_channel_id_and_records_the_card(self):
        self.assertEqual(self.request(), 0)
        req = self.req()
        self.assertEqual(req["handles"], ["alpha", "beta"])
        self.assertEqual(req["ts"], POSTED)
        self.assertEqual(len(req["digest"]), 12)
        doc = json.loads((self.root / "07-outputs/acceptance-01/intel/c1-waiting.json").read_text())
        self.assertEqual(doc["status"], "waiting_on_person")
        self.assertEqual(doc["creators_without_channel_id"], 1)

    def test_no_reply_means_not_approved(self):
        self.request()
        d = self.req()["digest"]
        rc = cli.cmd_watchlist(self.args("approve"), reader=lambda ch, ts: [{"ts": POSTED, "bot_id": "B1", "text": "card"}])
        self.assertEqual(rc, 3)
        self.assertTrue(all(r["status"] == "proposed" for r in self.store.current("creators")))
        self.assertEqual(len(d), 12)

    def thread(self, *replies):
        return lambda ch, ts: [{"ts": POSTED, "bot_id": "B1", "text": "card"}, *replies]

    def test_person_reply_approves_exactly_the_listed_creators(self):
        self.request()
        d = self.req()["digest"]
        now = 1763500100.0
        with mock.patch("intel.approval.datetime") as dt:
            dt.now.return_value = __import__("datetime").datetime.fromtimestamp(now, __import__("datetime").timezone.utc)
            rc = cli.cmd_watchlist(self.args("approve"), reader=self.thread(reply("1763500060.000200", f"approve {d}")))
        self.assertEqual(rc, 0)
        cur = {r["handle"]: r for r in self.store.current("creators")}
        self.assertEqual(cur["alpha"]["status"], "active")
        self.assertEqual(cur["alpha"]["data"]["approved_by"], "devin")
        self.assertEqual(cur["alpha"]["data"]["approval_list_hash"], d)
        self.assertTrue(cur["alpha"]["data"]["approval_ref"].startswith(f"slack:{CH}/"))
        self.assertEqual(cur["nochan"]["status"], "proposed")                      # no channel id: never approved
        self.assertIsNone(approval.problem(cur["alpha"], __import__("gate.identity", fromlist=["load"]).load()))

    def test_refused_authors_and_texts(self):
        self.request()
        d = self.req()["digest"]
        bad = [reply("1763500060.0001", f"approve {d}", user="U0NOTLISTED"),                 # not in people.json
               reply("1763500061.0001", f"approve {d}", bot_id="B2"),                         # a bot
               reply("1763500062.0001", f"approve {d}", edited={"user": DEVIN, "ts": "1"}),  # edited
               reply("1763500063.0001", "approve 000000000000"),                              # another list
               reply("1763500064.0001", "yes, approved")]                                     # not the grammar
        with mock.patch("intel.approval.datetime") as dt:
            dt.now.return_value = __import__("datetime").datetime.fromtimestamp(1763500100.0, __import__("datetime").timezone.utc)
            rc = cli.cmd_watchlist(self.args("approve"), reader=self.thread(*bad))
        self.assertEqual(rc, 3)
        self.assertFalse(any(r["status"] == "active" for r in self.store.current("creators")))

    def test_later_reject_cancels_and_an_old_approval_expires(self):
        self.request()
        d = self.req()["digest"]
        people = __import__("gate.identity", fromlist=["load"]).load()
        t = self.thread(reply("1763500060.0001", f"approve {d}"), reply("1763500070.0001", f"reject {d}"))
        got, why = approval.find_approval(self.req(), people, reader=t)
        self.assertIsNone(got)
        self.assertIn("reject", why)
        late = __import__("datetime").datetime.fromtimestamp(1763500060 + 80 * 3600, __import__("datetime").timezone.utc)
        got, why = approval.find_approval(self.req(), people, reader=self.thread(reply("1763500060.0001", f"approve {d}")), now=late)
        self.assertIsNone(got)
        self.assertIn("hours old", why)

    def test_list_changed_after_the_card_is_refused(self):
        self.request()
        d = self.req()["digest"]
        beta = next(r for r in self.store.current("creators") if r["handle"] == "beta")
        self.store.correct("creators", beta["id"], {"data": {"channel_id": cid(77), "name": "beta"}}, idempotency_key="swap")
        with mock.patch("intel.approval.datetime") as dt:
            dt.now.return_value = __import__("datetime").datetime.fromtimestamp(1763500100.0, __import__("datetime").timezone.utc)
            rc = cli.cmd_watchlist(self.args("approve"), reader=self.thread(reply("1763500060.0001", f"approve {d}")))
        self.assertEqual(rc, 3)
        self.assertFalse(any(r["status"] == "active" for r in self.store.current("creators")))

    def test_reader_failure_fails_closed(self):
        self.request()

        def boom(ch, ts):
            raise RuntimeError("slack down")
        self.assertEqual(cli.cmd_watchlist(self.args("approve"), reader=boom), 3)

    def test_active_without_a_recorded_approval_is_not_scanned(self):
        from gate import identity
        people = identity.load()
        row = {"status": "active", "data": {"channel_id": cid(1)}}
        self.assertIn("without a recorded person approval", approval.problem(row, people))
        row = {"status": "active", "data": {"channel_id": cid(2), "approved_by": "devin", "approval_ref": "slack:x/1",
                                            "approval_list_hash": "a" * 12, "approved_channel_id": cid(1)}}
        self.assertIn("channel id changed", approval.problem(row, people))
        row["data"]["approved_by"] = "an-agent"
        row["data"]["approved_channel_id"] = cid(2)
        self.assertIn("not in people.json", approval.problem(row, people))

    def test_runner_skips_an_active_creator_with_no_approval(self):
        wl = runner.load_json("watchlist.json")
        c0 = wl["creators"][0]
        s = Store(self.root)
        s.append("creators", {"platform": "youtube", "handle": c0["handle"], "url": c0["url"], "added_by": "someone", "status": "active",
                              "source_url": c0["url"], "rights_note": "x", "data": {"channel_id": c0["channel_id"], "name": c0["name"]}},
                 rehearsal=True, idempotency_key="act")
        cfg = runner.RunConfig(out_dir=self.root / "out", now=planted.NOW, rehearsal=True, skip_transcripts=True,
                               skip_models=True, skip_web=True, limit_creators=1, feeds_dir=self.root)
        res = runner.run(cfg, store=s, log=lambda m: None)
        self.assertEqual(res["uploads"], 0)
        self.assertTrue(any("without a recorded person approval" in n for n in res["notes"]))


if __name__ == "__main__":
    unittest.main()
