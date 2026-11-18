"""Per-run CLI hook: permit Read only for this run's real tool-result files."""
import json,sys
from pathlib import Path

def permitted(root,event):
 try:
  if event.get('tool_name')!='Read':return False
  path=Path(event['tool_input']['file_path'])
  if not path.is_absolute() or not path.is_file():return False
  relative=path.resolve().relative_to(Path(root).resolve())
  return len(relative.parts)>=3 and relative.parts[1]=='tool-results'
 except (KeyError,TypeError,ValueError,OSError):return False

if __name__=='__main__':
 try:allow=len(sys.argv)==2 and permitted(sys.argv[1],json.load(sys.stdin))
 except (ValueError,TypeError,OSError):allow=False
 print(json.dumps({'hookSpecificOutput':{'hookEventName':'PreToolUse','permissionDecision':'allow' if allow else 'deny','permissionDecisionReason':'Read is confined to this run\u2019s persisted tool-result files.'}}))
