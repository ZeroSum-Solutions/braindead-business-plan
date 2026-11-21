#!/bin/sh
# Receipt: Monday job dry run (rows written), unchanged rerun (exit 0, no new rows), a quiet scan with no
# model call, and a forced failure that posts one line to #agent-alerts with a log path.
set -u
here=$(cd "$(dirname "$0")" && pwd -P)
engine=$(cd "$here/../../../.." && pwd -P)
cd "$engine" || exit 2
rows() { wc -l < data/runs.jsonl | tr -d ' '; }
echo "# captured $(date '+%Y-%m-%d %H:%M:%S %Z')"
echo
echo "## runs rows before: $(rows)"
echo
echo "## 1. bin/engine ops run week --dry-run"
bin/engine ops run week --dry-run; echo "exit=$?"
echo "runs rows after dry run: $(rows)"
echo
echo "## 2. same command again (unchanged rerun)"
bin/engine ops run week --dry-run; echo "exit=$?"
echo "runs rows after rerun: $(rows)   (must equal the line above)"
echo
echo "## runs rows written by the dry run (step=week)"
grep '"step": "week"' data/runs.jsonl | python3 -c '
import json, sys
for line in sys.stdin:
    r = json.loads(line)
    print(json.dumps({k: r.get(k) for k in ("run_id", "pipeline", "step", "event", "status", "slot_date", "exit_code")}
                     | {"dry_run": (r.get("data") or {}).get("dry_run"), "model_calls": (r.get("data") or {}).get("model_calls")}))
' | tail -4
echo
echo "## 3. a finished slot is a no-op: bin/engine ops plan week"
bin/engine ops plan week --now 2026-11-16T09:00:00 | head -12
echo
echo "## 4. forced failure: bin/engine ops run week --force-fail"
bin/engine ops run week --force-fail; echo "exit=$? (1 on purpose)"
echo
echo "## the alert row recorded in runs (receipt of what Slack returned)"
grep '"alert receipt"' data/runs.jsonl | tail -1 | python3 -c '
import json, sys
r = json.loads(sys.stdin.read())
print(json.dumps(r["data"]["alert"], indent=2))'
