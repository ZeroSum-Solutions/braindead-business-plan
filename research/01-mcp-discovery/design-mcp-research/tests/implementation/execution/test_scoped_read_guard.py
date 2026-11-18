import json,subprocess,tempfile,unittest
from pathlib import Path
class ScopedReadGuard(unittest.TestCase):
 def test_only_this_runs_real_tool_result_files_are_allowed(self):
  with tempfile.TemporaryDirectory() as d:
   root=Path(d)/'project';ok=root/'session'/'tool-results'/'result.json';ok.parent.mkdir(parents=True);ok.write_text('{}')
   secret=Path(d)/'secret';secret.write_text('synthetic')
   link=ok.parent/'link.json';link.symlink_to(secret)
   for path,expected in [(ok,'allow'),(secret,'deny'),(link,'deny'),(root/'report.json','deny'),(ok.parent/'missing','deny')]:
    r=subprocess.run(['/usr/bin/python3',str(Path(__file__).with_name('scoped_read_guard.py')),str(root)],input=json.dumps({'tool_name':'Read','tool_input':{'file_path':str(path)}}),capture_output=True,text=True)
    self.assertEqual(r.returncode,0,r.stderr);self.assertEqual(json.loads(r.stdout)['hookSpecificOutput']['permissionDecision'],expected)
