"""B1/HG1/HG2: the engine has no way to publish, post or approve-then-write. Static proof, with planted violations."""
from __future__ import annotations

import json
import shutil
import sys
import tempfile
import unittest
from pathlib import Path

import pytest

from _lib import envsafe, paths
from gate import scan as SC

ENGINE = paths.DEFAULT_ROOT
RULES = SC.load_rules()

# Strings that the scan must catch. Built by concatenation so this file never needs to be excluded.
PLANTED_CODE = {
    "scope.linkedin": 'SCOPE = "w_member_' + 'social"',
    "scope.instagram": 'SCOPE = "instagram_content_' + 'publish"',
    "scope.tiktok": 'SCOPE = "video.' + 'publish"',
    "scope.x": 'SCOPE = "tweet.' + 'write"',
    "scope.youtube": 'SCOPE = "https://www.googleapis.com/auth/youtube.' + 'upload"',
    "call.meta": 'URL = "https://graph.facebook.com/v19/123/media_' + 'publish"',
    "call.x": 'URL = "https://api.twitter.com/2/' + 'tweets"',
    "call.youtube": 'URL = "https://www.googleapis.com/upload/' + 'youtube/v3/videos"',
    "call.tiktok": 'URL = "https://open.tiktokapis.com/v2/post/' + 'publish/"',
    "call.linkedin": 'URL = "https://api.linkedin.com/v2/' + 'ugcPosts"',
    "call.smtp": 'import smtp' + 'lib',
    "cmd.post": 'sub.add_parser("po' + 'st")',
    "cmd.approve-write": 'HELP = "approve ' + 'write now"',
}


class TreeCase(unittest.TestCase):
    def setUp(self) -> None:
        self._tmp = tempfile.TemporaryDirectory(prefix="gate-scan-")
        self.addCleanup(self._tmp.cleanup)
        self.root = Path(self._tmp.name)
        (self.root / "03-pipelines").mkdir()
        for sub in RULES["scan_roots"]:
            (self.root / sub).mkdir(exist_ok=True)
        self._path = list(sys.path)
        self.addCleanup(lambda: sys.path.__setitem__(slice(None), self._path))

    def plant(self, rel: str, text: str) -> None:
        p = self.root / rel
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(text, encoding="utf-8")


class RealTree(unittest.TestCase):
    def test_scan_of_the_real_engine_is_clean(self):
        rep = SC.scan(ENGINE)
        self.assertTrue(rep["complete"], rep["cli_errors"])
        self.assertEqual(rep["hits"], [], rep["hits"])
        self.assertTrue(rep["clean"])
        self.assertGreater(rep["files_scanned"], 20)
        self.assertGreater(rep["cli_commands"], 20)

    def test_only_the_rules_file_is_excluded(self):
        rep = SC.scan(ENGINE)
        self.assertEqual(rep["excluded"], ["03-pipelines/gate/forbidden.json"])

    def test_no_engine_post_and_no_approve_write_in_the_command_tree(self):
        tree, errors = SC.cli_tree(ENGINE / "03-pipelines")
        self.assertEqual(errors, [])
        cmds = {" ".join(c) for c in tree}
        self.assertNotIn("post", cmds)
        self.assertNotIn("publish", cmds)
        self.assertNotIn("approve write", cmds)
        self.assertFalse([c for c in cmds if c.split()[-1] in ("post", "publish", "write") and c.startswith("approve")])
        for needed in ("handoff", "send", "audit verify", "gate scan", "gate register"):
            self.assertIn(needed, cmds)

    def test_the_cli_refuses_post_and_approve_write(self):
        import subprocess
        for argv in (["post"], ["approve", "write"], ["publish"]):
            p = subprocess.run([sys.executable, str(ENGINE / "bin" / "engine.py"), *argv], capture_output=True, text=True,
                               timeout=60, stdin=subprocess.DEVNULL)
            self.assertNotEqual(p.returncode, 0, argv)
            self.assertIn("invalid choice", p.stderr, argv)

    def test_no_posting_credential_names_in_config_or_code(self):
        # HG1: the only file that may list credential names is the scan's own rules file.
        names = RULES["publish_credential_env"]
        offenders = []
        for sub in RULES["scan_roots"]:
            for p in (ENGINE / sub).rglob("*"):
                if not p.is_file() or p.suffix not in (".py", ".json", ".sh", ".toml", ".yaml", ".yml", ".env", ".js"):
                    continue
                rel = p.relative_to(ENGINE).as_posix()
                if rel in RULES["excluded_paths"] or "__pycache__" in rel:
                    continue
                text = p.read_text(encoding="utf-8", errors="replace")
                offenders += [f"{rel}: {n}" for n in names if n in text]
        self.assertEqual(offenders, [])


class PlantedViolations(TreeCase):
    def test_every_forbidden_pattern_is_caught_in_code(self):
        self.assertEqual(sorted(PLANTED_CODE), sorted(r["id"] for r in RULES["code_patterns"]),
                         "a pattern in forbidden.json has no planted test")
        for rid, line in PLANTED_CODE.items():
            with self.subTest(rule=rid):
                self.plant("03-pipelines/x/planted.py", line + "\n")
                hits, _n, _ex = SC.code_hits(self.root, RULES)
                self.assertIn(rid, {h["rule"] for h in hits}, line)

    def test_a_publish_url_assembled_from_pieces_is_caught(self):
        """P13-HG1-3: concatenation, f-string, join, format, % and a module constant are folded before the match."""
        a, b = "https://api.twit", "ter.com/2/twe" + "ets"
        builds = {
            "concat": f'URL = "{a}" + "{b}"',
            "fstring": f'HOST = "{a}"\nURL = f"{{HOST}}{b}"',
            "join": f'URL = "".join(["{a}", "{b}"])',
            "format": f'URL = "{a}{{}}".format("{b}")',
            "const_name": f'BASE = "{a}"\nURL = BASE + "{b}"',
            "percent": f'URL = "{a}%s" % "{b}"',
        }
        for name, code in builds.items():
            with self.subTest(build=name):
                self.plant("03-pipelines/x/assembled.py", code + "\n")
                hits, _n, _ex = SC.code_hits(self.root, RULES)
                self.assertIn("call.x", {h["rule"] for h in hits}, code)

    def test_a_rules_own_regex_string_is_not_a_hit_but_a_call_is(self):
        """P13-HG1-8: a pattern passed to `re` is data; an import or a call of the mail library is still a hit."""
        self.plant("03-pipelines/x/rule.py", 'import re\nRX = re.compile(r"^import (smtp" "lib|socket)")\nOK = re.compile("smtp" + "lib")\n')
        hits, _n, _ex = SC.code_hits(self.root, RULES)
        self.assertEqual(hits, [])
        for code in ("import smtp" + "lib", "x = smtp" + "lib.SMTP('h')", "s.send" + "mail(a, b, c)"):
            self.plant("03-pipelines/x/rule.py", code + "\n")
            hits, _n, _ex = SC.code_hits(self.root, RULES)
            self.assertIn("call.smtp", {h["rule"] for h in hits}, code)

    def test_strings_in_test_fixtures_are_inert_but_a_planted_call_in_a_test_is_not(self):
        """P13-B1-scanner-fp: a banned-name list in tests/ is not a mail send; an import there still is."""
        self.plant("02-stack/x/tests/test_a.py", 'for banned in ("socket", "smtp' + 'lib"):\n    pass\n')
        hits, _n, _ex = SC.code_hits(self.root, RULES)
        self.assertEqual(hits, [])
        self.plant("02-stack/x/tests/test_a.py", "import smtp" + "lib\n")
        hits, _n, _ex = SC.code_hits(self.root, RULES)
        self.assertEqual([h["rule"] for h in hits], ["call.smtp"])
        self.plant("02-stack/x/tests/test_a.py", "def f(:\n    'smtp" + "lib'\n")           # unparsable: scanned as raw lines
        hits, _n, _ex = SC.code_hits(self.root, RULES)
        self.assertEqual([h["rule"] for h in hits], ["call.smtp"])

    def test_a_planted_scope_in_a_json_config_is_caught(self):
        self.plant("02-stack/oauth.json", json.dumps({"scopes": ["tweet.read", "tweet." + "write"]}))
        hits, _n, _ex = SC.code_hits(self.root, RULES)
        self.assertEqual([h["file"] for h in hits], ["02-stack/oauth.json"])

    def test_a_planted_post_command_is_caught_in_the_cli_tree(self):
        self.plant("03-pipelines/evil/cli.py",
                   'SUMMARY = "x"\n\ndef register(parser):\n    sub = parser.add_subparsers(dest="c")\n    sub.add_parser("po" + "st")\n')
        tree, errors = SC.cli_tree(self.root / "03-pipelines")
        self.assertEqual(errors, [])
        hits = SC.cli_hits(tree, RULES)
        self.assertTrue(any(h["command"] == "engine evil post" or h["command"] == "engine post" for h in hits), hits)

    def test_a_planted_top_level_post_pipeline_is_caught(self):
        self.plant("03-pipelines/post/cli.py", 'SUMMARY = "x"\n\ndef register(parser):\n    parser.set_defaults(func=lambda a: 0)\n')
        tree, _errors = SC.cli_tree(self.root / "03-pipelines")
        self.assertTrue(any(h["command"] == "engine post" for h in SC.cli_hits(tree, RULES)))

    def test_a_planted_approve_write_command_is_caught(self):
        self.plant("03-pipelines/approve/cli.py",
                   'SUMMARY = "x"\n\ndef register(parser):\n    sub = parser.add_subparsers(dest="c")\n    sub.add_parser("wr" + "ite")\n')
        tree, _errors = SC.cli_tree(self.root / "03-pipelines")
        self.assertTrue(any(h["command"] == "engine approve write" for h in SC.cli_hits(tree, RULES)))

    def test_scan_reports_incomplete_when_a_cli_cannot_load(self):
        self.plant("03-pipelines/broken/cli.py", "def register(parser:\n")
        rep = SC.scan(self.root)
        self.assertFalse(rep["complete"])
        self.assertTrue(rep["cli_errors"])

    def test_markdown_docs_may_mention_the_words(self):
        self.plant("04-agents/roles/x.md", "No engine post. No approve write.\n")
        hits, _n, _ex = SC.code_hits(self.root, RULES)
        self.assertEqual(hits, [])


class RunnerEnvironment(unittest.TestCase):
    """B1: the runner (clean_env) carries no mail sender, client write credential or posting token."""

    def test_clean_env_strips_every_listed_credential(self):
        rep = SC.runner_env(RULES, {})
        self.assertEqual(rep["survive_clean_env"], [], "envsafe._SECRET_NAME lets a publish credential through")

    def test_the_child_path_resolves_sendmail_to_a_refusal(self):
        """P13-B1-sendmail-binary: /usr/sbin/sendmail is on a stock macOS PATH; a child must not reach it."""
        import shutil
        import subprocess
        child, _ = envsafe.clean_env({"PATH": "/usr/sbin:/usr/bin:/bin"})
        for name in envsafe.mail_binaries():
            found = shutil.which(name, path=child["PATH"])
            self.assertIsNotNone(found, name)
            self.assertNotIn(found, ("/usr/sbin/sendmail", "/usr/bin/mail", "/usr/bin/mailx"), name)
        p = subprocess.run(["sendmail", "-t"], env=child, input="x", capture_output=True, text=True, timeout=30)
        self.assertEqual(p.returncode, 77)
        self.assertIn("nothing was sent", p.stderr)
        tool = envsafe.tool_env({"PATH": "/usr/sbin:/usr/bin"})
        self.assertTrue(shutil.which("sendmail", path=tool["PATH"]).startswith(envsafe.nomail_dir()))

    def test_a_patched_pattern_would_close_the_gap(self):
        """Proves the one-line fix in envsafe works, without editing P01's file."""
        import re
        patched = re.compile(envsafe._SECRET_NAME.pattern[:-1] + r"|TOKEN|REFRESH|BEARER|CREDENTIAL)", re.I)
        survivors = [n for n in RULES["publish_credential_env"] if not patched.search(n.upper())]
        self.assertEqual(survivors, [])

    def test_the_engines_own_slack_reader_is_not_a_posting_tool(self):
        text = (ENGINE / "03-pipelines" / "gate" / "slack_read.py").read_text()
        for needed in ("conversations.replies", "auth.test"):
            self.assertIn(needed, text)
        for banned in ("chat.postMessage", "files.upload", "chat.update", "chat.delete"):
            self.assertNotIn(banned, text)
