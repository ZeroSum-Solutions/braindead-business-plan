"""Tests for plane/setup_zab.py against a fake Plane on loopback.

The fake keeps projects, labels, modules, states, issues, cycles and cycle-issues in memory and logs
every (method, path). Every name below is invented. No test reaches the network.
"""
import copy
import importlib.util
import itertools
import json
import os
import re
import subprocess
import sys
import tempfile
import threading
import unittest
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from unittest import mock
from urllib.parse import parse_qs, urlparse

SCRIPT = Path(__file__).resolve().parents[1] / "setup_zab.py"
PREFIX = "/api/v1/workspaces/zerosum/"
DEFAULT_STATES = ["Backlog", "Todo", "In Progress", "Done", "Cancelled"]

SPEC = {
    "name": "Test Project",
    "identifier": "TST",
    "description": "An invented project for tests.",
    "labels": {"Alpha": "#111111", "Beta": "#222222"},
    "modules": [{"name": "Module One", "description": "first"}, {"name": "Module Two"}],
    "tickets": [
        {"key": "TST-1", "module": "Module One", "title": "Invent a widget", "labels": ["Alpha"],
         "priority": "high", "state": "todo", "desc": "Make the widget.\nTwice.", "done_when": "The widget shines.",
         "cycle": "W1"},
        {"key": "TST-2", "module": "Module One", "title": "Polish the gadget", "labels": ["Alpha", "Beta"],
         "priority": "medium", "state": "in progress", "desc": "Polish it.", "done_when": "It gleams.",
         "cycle": "W1"},
        {"key": "TST-3", "module": "Module Two", "title": "Name the gizmo", "labels": [],
         "priority": "low", "state": "backlog", "desc": "Pick a name.", "done_when": "A name exists.",
         "cycle": "W2"},
        {"module": "Module Two", "title": "Sweep the workshop", "labels": ["Beta"],
         "desc": "Sweep.", "done_when": "The floor is clear.", "cycle": "W2"},
    ],
    "cycles": [["W1 Jan 1-7", "2027-01-01", "2027-01-07"], ["W2 Jan 8-14", "2027-01-08", "2027-01-14"]],
}


class FakePlane:
    """In-memory Plane. `log` holds (method, path) for every request."""

    def __init__(self):
        self.lock = threading.Lock()
        self.log = []
        self.cursors = []  # (path, cursor) for every request that carried a cursor
        self.projects = []
        self.data = {}
        self.ids = itertools.count(1)
        self.repeat_cursor = False  # projects listing always says "more, at cursor 'same'"
        self.plain_lists = False    # listings answer with a bare list
        self.server = ThreadingHTTPServer(("127.0.0.1", 0), self._handler())
        self.url = "http://127.0.0.1:%d" % self.server.server_address[1]
        self.thread = threading.Thread(target=self.server.serve_forever, daemon=True)
        self.thread.start()

    def close(self):
        self.server.shutdown()
        self.server.server_close()
        self.thread.join(timeout=5)

    def new_id(self, kind):
        return "%s-%d" % (kind, next(self.ids))

    @property
    def writes(self):
        return [e for e in self.log if e[0] != "GET"]

    def project(self, ident):
        return next(p for p in self.projects if p["identifier"] == ident)

    def store(self, ident="TST"):
        return self.data[self.project(ident)["id"]]

    def make_project(self, name, ident):
        pid = self.new_id("proj")
        self.projects.append({"id": pid, "name": name, "identifier": ident})
        self.data[pid] = {"labels": [], "modules": [], "states": [], "issues": [], "cycles": [],
                          "cycle_issues": {}, "module_issues": {}, "seq": 0}
        for s in DEFAULT_STATES:  # real Plane gives a new project its default states
            self.data[pid]["states"].append({"id": self.new_id("state"), "name": s})
        return pid

    def page(self, rows, query, path):
        if self.plain_lists:
            return list(rows)
        if getattr(self, "no_results_key", False):
            return {"count": len(rows)}
        if self.repeat_cursor and path == "projects/":
            return {"results": list(rows), "next_page_results": True, "next_cursor": "same"}
        per = int(query.get("per_page", ["100"])[0])
        off = int(query.get("cursor", ["0"])[0])
        end = off + per
        return {"results": rows[off:end], "next_page_results": end < len(rows), "next_cursor": str(end)}

    def handle(self, method, path, query, body):
        with self.lock:
            self.log.append((method, path))
            if "cursor" in query:
                self.cursors.append((path, query["cursor"][0]))
            if path == "users/me/":
                return 200, {"id": "user-1"}
            if not path.startswith(PREFIX.removeprefix("/api/v1/")):
                return 404, {"error": "no route"}
            parts = path[len(PREFIX.removeprefix("/api/v1/")):].strip("/").split("/")
            rel = "/".join(parts) + "/"
            if parts == ["projects"]:
                if method == "GET":
                    return 200, self.page(self.projects, query, "projects/")
                pid = self.make_project(body["name"], body["identifier"])
                return 201, self.project(body["identifier"]) | {"id": pid}
            store = self.data[parts[1]]
            coll = parts[2]
            if len(parts) == 3 and coll in ("labels", "modules", "issues", "cycles", "states"):
                rows = store[coll]
                if method == "GET":
                    return 200, self.page(rows, query, rel)
                row = {"id": self.new_id(coll[:-1])}
                row.update(body)
                if coll == "issues":
                    store["seq"] += 1
                    row["sequence_id"] = store["seq"]
                if coll == "cycles":
                    if body.get("owned_by") != "user-1":
                        return 400, {"error": "owned_by missing"}
                    store["cycle_issues"][row["id"]] = []
                rows.append(row)
                return 201, row
            if len(parts) == 4 and coll == "issues" and method == "PATCH":
                issue = next(i for i in store["issues"] if i["id"] == parts[3])
                issue.update(body)
                return 200, issue
            if len(parts) == 5 and coll == "modules" and parts[4] == "module-issues":
                store["module_issues"].setdefault(parts[3], []).extend(body["issues"])
                return 201, {}
            if len(parts) == 5 and coll == "cycles" and parts[4] == "cycle-issues":
                rows = store["cycle_issues"][parts[3]]
                if method == "GET":
                    return 200, self.page(rows, query, rel)
                for iid in body["issues"]:
                    rows.append({"id": self.new_id("ci"), "issue": iid})
                return 201, {}
            return 404, {"error": "no route " + rel}

    def _handler(self):
        fake = self

        class Handler(BaseHTTPRequestHandler):
            def _do(self):
                u = urlparse(self.path)
                n = int(self.headers.get("Content-Length") or 0)
                body = json.loads(self.rfile.read(n)) if n else None
                path = u.path.removeprefix("/api/v1/")
                try:
                    status, payload = fake.handle(self.command, path, parse_qs(u.query), body)
                except Exception as e:  # a fake bug must show up as a test failure, not a hang
                    status, payload = 500, {"error": repr(e)}
                raw = json.dumps(payload).encode()
                self.send_response(status)
                self.send_header("Content-Type", "application/json")
                self.send_header("Content-Length", str(len(raw)))
                self.end_headers()
                self.wfile.write(raw)

            do_GET = do_POST = do_PATCH = do_PUT = do_DELETE = _do

            def log_message(self, *a):
                pass

        return Handler


class SetupTestCase(unittest.TestCase):
    def setUp(self):
        self.fake = FakePlane()
        self.addCleanup(self.fake.close)
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.dir = Path(self.tmp.name)
        self.spec_path = self.dir / "spec.json"
        self.write_spec(SPEC)

    def write_spec(self, spec):
        self.spec_path.write_text(json.dumps(spec))

    def env(self, key="test-key", url=None):
        env = {k: v for k, v in os.environ.items()
               if k != "PLANE_API_KEY" and not k.lower().endswith("_proxy")}
        env["NO_PROXY"] = "*"
        env["ZS_PLANE_URL"] = url or self.fake.url
        if key is not None:
            env["PLANE_API_KEY"] = key
        return env

    def run_script(self, *args, key="test-key", url=None):
        return subprocess.run([sys.executable, str(SCRIPT), *args], env=self.env(key, url), cwd=self.dir,
                              capture_output=True, text=True, timeout=60)

    def dry(self):
        return self.run_script(str(self.spec_path), "--dry-run")

    def real(self):
        return self.run_script(str(self.spec_path))

    @staticmethod
    def changes(out):
        m = re.search(r"^(\d+) changes$", out.splitlines()[-1])
        assert m, "last line is not '<n> changes': %r" % out.splitlines()[-1:]
        return int(m.group(1))


class DryRunTests(SetupTestCase):
    def test_dry_run_sends_no_write(self):
        r = self.dry()
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertTrue(self.fake.log)
        self.assertEqual({m for m, _ in self.fake.log}, {"GET"})
        self.assertGreater(self.changes(r.stdout), 0)
        self.assertEqual(self.fake.projects, [])

    def test_dry_run_on_missing_project_plans_creates(self):
        r = self.dry()
        self.assertEqual(r.returncode, 0, r.stderr)
        out = r.stdout
        self.assertIn("would + project TST", out)
        self.assertIn("would + label Alpha", out)
        self.assertIn("would + module Module One", out)
        self.assertIn("would + issue Invent a widget", out)
        self.assertIn("would + cycle W1 Jan 1-7", out)
        self.assertRegex(out, r"would \+ cycle W1 Jan 1-7 \+2 issues")
        # nothing is listed under a project the plan has only invented
        self.assertEqual([p.split("?")[0] for _, p in self.fake.log], ["workspaces/zerosum/projects/"])
        # 1 project + 2 labels + 2 modules + 4 issues + 4 module links + 2 cycles + 2 cycle-issue posts
        self.assertEqual(self.changes(out), 17)

    def test_dry_run_writes_no_keys_file(self):
        keys = self.dir / "zab-keys.json"
        self.assertEqual(self.dry().returncode, 0)
        self.assertEqual(sorted(p.name for p in self.dir.iterdir()), ["spec.json"])
        self.assertFalse(keys.exists())
        r = self.real()
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertTrue(keys.exists())
        data = json.loads(keys.read_text())
        self.assertEqual(data["project_id"], self.fake.project("TST")["id"])
        self.assertEqual([i["key"] for i in data["issues"]], ["TST-1", "TST-2", "TST-3", "TST-4"])
        self.assertEqual(set(data["issues"][0]), {"key", "title", "module", "cycle"})

    def test_second_run_prints_0_changes(self):
        r = self.real()
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertGreater(self.changes(r.stdout), 0)
        before = len(self.fake.log)
        r2 = self.dry()
        self.assertEqual(r2.returncode, 0, r2.stderr)
        self.assertEqual(r2.stdout.splitlines()[-1], "0 changes")
        self.assertEqual({m for m, _ in self.fake.log[before:]}, {"GET"})
        # a second real run is a no-op too
        before = len(self.fake.log)
        r3 = self.real()
        self.assertEqual(r3.stdout.splitlines()[-1], "0 changes")
        self.assertEqual([e for e in self.fake.log[before:] if e[0] != "GET"], [])

    def test_dry_run_plans_patch_for_changed_issue(self):
        self.assertEqual(self.real().returncode, 0)
        issue = next(i for i in self.fake.store()["issues"] if i["sequence_id"] == 1)
        issue["name"] = "A title someone changed"
        before = len(self.fake.log)
        r = self.dry()
        self.assertEqual(r.returncode, 0, r.stderr)
        tilde = [l for l in r.stdout.splitlines() if "~" in l]
        self.assertEqual(tilde, ["would ~ TST-1 name"])
        self.assertEqual(self.changes(r.stdout), 1)
        self.assertEqual({m for m, _ in self.fake.log[before:]}, {"GET"})
        self.assertEqual(issue["name"], "A title someone changed")

    def test_dry_run_plans_label_and_state_patch(self):
        self.assertEqual(self.real().returncode, 0)
        issue = next(i for i in self.fake.store()["issues"] if i["sequence_id"] == 2)
        issue["labels"] = []
        issue["state"] = self.fake.store()["states"][0]["id"]
        r = self.dry()
        self.assertIn("would ~ TST-2 labels,state", r.stdout)
        self.assertEqual(self.changes(r.stdout), 1)

    def test_listing_pages_past_100(self):
        self.assertEqual(self.real().returncode, 0)
        store = self.fake.store()
        fillers = [{"id": "filler-%d" % n, "sequence_id": 100 + n, "name": "Filler %d" % n, "labels": []}
                   for n in range(146)]
        store["issues"] = fillers + store["issues"]  # the four spec issues move to the second page
        self.assertEqual(len(store["issues"]), 150)
        before = len(self.fake.log)
        r = self.dry()
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertEqual(r.stdout.splitlines()[-1], "0 changes")
        self.assertNotIn("would + issue", r.stdout)
        issue_gets = [p for m, p in self.fake.log[before:] if m == "GET" and "/issues/" in p]
        self.assertEqual(len(issue_gets), 2)
        self.assertEqual(self.fake.cursors, [("workspaces/zerosum/projects/%s/issues/" % self.fake.project("TST")["id"], "100")])

    def test_listing_accepts_a_plain_list(self):
        self.assertEqual(self.real().returncode, 0)
        self.fake.plain_lists = True
        r = self.dry()
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertEqual(r.stdout.splitlines()[-1], "0 changes")

    def test_a_page_without_results_stops_instead_of_reading_as_empty(self):
        self.fake.no_results_key = True
        for args in ([str(self.spec_path)], [str(self.spec_path), "--dry-run"]):
            r = self.run_script(*args)
            self.assertNotEqual(r.returncode, 0)
            self.assertIn("neither a list nor a page", r.stderr)
            self.assertNotIn("Traceback", r.stderr)
        self.assertEqual(self.fake.writes, [])

    def test_repeated_cursor_stops_with_error(self):
        self.fake.repeat_cursor = True
        for args in ([str(self.spec_path)], [str(self.spec_path), "--dry-run"]):
            r = self.run_script(*args)
            self.assertNotEqual(r.returncode, 0)
            self.assertIn("did not advance", r.stderr)
            self.assertNotIn("Traceback", r.stderr)
        self.assertEqual(self.fake.writes, [])
        self.assertEqual(list(self.dir.iterdir()), [self.spec_path])

    def test_real_run_writes_match_dry_plan(self):
        r = self.dry()
        n = self.changes(r.stdout)
        self.assertGreater(n, 0)
        self.assertEqual(len([l for l in r.stdout.splitlines() if l.startswith("would ")]), n)  # one line per call
        self.assertEqual(self.fake.writes, [])
        real = self.real()
        self.assertEqual(real.returncode, 0, real.stderr)
        self.assertEqual(len(self.fake.writes), n)
        self.assertEqual(self.changes(real.stdout), n)

    def test_dry_plan_matches_real_run_against_an_existing_board(self):
        self.assertEqual(self.real().returncode, 0)
        store = self.fake.store()
        store["issues"][0]["name"] = "Changed"
        store["issues"][1]["priority"] = "urgent"
        store["issues"][3]["labels"] = []
        store["cycle_issues"][store["cycles"][1]["id"]].clear()
        n = self.changes(self.dry().stdout)
        self.assertEqual(n, 4)
        before = len(self.fake.writes)
        real = self.real()
        self.assertEqual(len(self.fake.writes) - before, n)
        self.assertEqual(self.changes(real.stdout), n)

    def test_dry_run_with_one_new_issue_on_an_existing_board(self):
        self.assertEqual(self.real().returncode, 0)
        spec = copy.deepcopy(SPEC)
        spec["tickets"].append({"module": "Module One", "title": "Repaint the shed", "labels": ["Alpha"],
                                "desc": "Paint.", "done_when": "Painted.", "cycle": "W1"})
        self.write_spec(spec)
        r = self.dry()
        self.assertIn("would + issue Repaint the shed", r.stdout)
        # the issue, its module link and its cycle-issue post
        self.assertEqual(self.changes(r.stdout), 3)


class CliTests(SetupTestCase):
    def test_unknown_flag_exits_2(self):
        r = self.run_script("--bogus")
        self.assertEqual(r.returncode, 2)
        self.assertIn("usage", r.stderr)
        r = self.run_script(str(self.spec_path), "--bogus")
        self.assertEqual(r.returncode, 2)
        self.assertEqual(self.fake.log, [])

    def test_missing_spec_exits_2(self):
        r = self.run_script()
        self.assertEqual(r.returncode, 2)
        self.assertIn("usage", r.stderr)
        r = self.run_script("--dry-run")
        self.assertEqual(r.returncode, 2)

    def test_missing_key_exits_1_without_traceback(self):
        r = self.run_script(str(self.spec_path), "--dry-run", key=None)
        self.assertEqual(r.returncode, 1)
        self.assertNotIn("Traceback", r.stderr)
        self.assertEqual(len(r.stderr.strip().splitlines()), 1)
        self.assertIn("PLANE_API_KEY", r.stderr)
        self.assertEqual(r.stdout, "")
        self.assertEqual(self.fake.log, [])

    def test_unreadable_spec_exits_1_without_traceback(self):
        r = self.run_script(str(self.dir / "nope.json"))
        self.assertEqual(r.returncode, 1)
        self.assertNotIn("Traceback", r.stderr)

    def test_unreachable_plane_exits_cleanly(self):
        r = self.run_script(str(self.spec_path), "--dry-run", url="http://127.0.0.1:1")
        self.assertNotEqual(r.returncode, 0)
        self.assertNotIn("Traceback", r.stderr)
        self.assertIn("unreachable", r.stderr)


class GateTests(unittest.TestCase):
    def load_module(self):
        spec = importlib.util.spec_from_file_location("setup_zab_under_test", SCRIPT)
        mod = importlib.util.module_from_spec(spec)
        with mock.patch.dict(os.environ, {}, clear=False):
            os.environ.pop("PLANE_API_KEY", None)
            spec.loader.exec_module(mod)  # must not need the key at import
        return mod

    def test_gate_refuses_every_write_method_in_dry_run(self):
        mod = self.load_module()
        plane = mod.Plane("http://127.0.0.1:1", "test-key", dry_run=True)
        with mock.patch("urllib.request.urlopen", side_effect=AssertionError("network reached")) as urlopen:
            for method in ("POST", "PATCH", "PUT", "DELETE"):
                with self.assertRaises(RuntimeError):
                    plane.request(method, "projects/", {"a": 1})
            urlopen.assert_not_called()

    def test_write_in_dry_run_counts_and_returns_the_placeholder(self):
        mod = self.load_module()
        plane = mod.Plane("http://127.0.0.1:1", "test-key", dry_run=True)
        with mock.patch("urllib.request.urlopen", side_effect=AssertionError("network reached")):
            got = plane.write("POST", "projects/", {}, {"id": "<new:project:X>"})
        self.assertEqual(got, {"id": "<new:project:X>"})
        self.assertEqual(plane.changes, 1)


if __name__ == "__main__":
    unittest.main()
