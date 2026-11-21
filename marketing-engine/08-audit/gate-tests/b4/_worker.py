"""One concurrent caller for the b4 test: wait for the start file, then run one `handoff` with --execute."""
from __future__ import annotations

import json
import sys
import time
from pathlib import Path

root, request_file, go_file, action = sys.argv[1:5]
engine = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(engine / "03-pipelines"))

from _lib.data import Store            # noqa: E402
from gate import actions               # noqa: E402

store = Store(root)
req = json.loads(Path(request_file).read_text())
deadline = time.time() + 30
while not Path(go_file).exists() and time.time() < deadline:
    time.sleep(0.002)
res = actions.run(store, req, action=action, execute=True, rehearsal=True)
print(json.dumps({"allowed": res["decision"]["allowed"], "consumed": res["decision"]["consumed"],
                  "receipt": bool(res["receipt"]), "reasons": res["decision"]["reasons"]}))
