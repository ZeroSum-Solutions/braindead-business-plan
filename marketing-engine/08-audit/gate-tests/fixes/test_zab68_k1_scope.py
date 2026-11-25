"""ZAB-68 GPT-6.2 Sol review: K1 scores the sandbox pilot only. Production MausBot code is not pilot evidence, and pilot names in the engine still fail."""
import importlib.util
import tempfile
import unittest
from pathlib import Path

ENGINE = Path(__file__).resolve().parents[3]
spec = importlib.util.spec_from_file_location("k1_scope", ENGINE / "08-audit/checks/K1.py")
k1 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(k1)


class PilotScope(unittest.TestCase):
    def tree(self, files):
        td = tempfile.TemporaryDirectory()
        self.addCleanup(td.cleanup)
        for rel, text in files.items():
            f = Path(td.name) / rel
            f.parent.mkdir(parents=True, exist_ok=True)
            f.write_text(text)
        return td.name

    def test_production_mausbot_code_is_not_a_pilot_dependency(self):
        root = self.tree({"03-pipelines/gate/mausbot.py": 'CLI = "OpenMausBot/server/openmausbot.ts"\nURL = "http://127.0.0.1:8799"\n',
                          "09-mausbot/routines/spec.json": '{"app": "openmausbot://thread/x"}'})
        self.assertEqual(k1.pilot_dependents(root), ([], []))

    def test_any_engine_file_naming_the_pilot_fails(self):
        for rel, text in {"03-pipelines/cut/run.py": "STATE = '~/.local/state/zs-agent-business/openmausbot-pilot'",
                          "09-mausbot/slack-bridge/bridge.py": "API = 'http://127.0.0.1:18899'",
                          "bin/engine": "python3 02-stack/openmausbot/pilot.py",
                          "04-agents/x.md": "use the inert_sink tool",
                          "02-stack/launchd/com.zs.x.plist": "<string>ZS_PILOT_SINK</string>"}.items():
            with self.subTest(rel=rel):
                self.assertEqual(k1.pilot_dependents(self.tree({rel: text}))[0], [rel])

    def test_the_verifier_may_name_the_pilot(self):
        self.assertEqual(k1.pilot_dependents(self.tree({"03-pipelines/verify/astra.py": "openmausbot-pilot 18899"})), ([], []))

    def test_the_real_engine_has_no_pilot_dependency(self):
        self.assertEqual(k1.pilot_dependents(ENGINE), ([], []))


if __name__ == "__main__":
    unittest.main()
