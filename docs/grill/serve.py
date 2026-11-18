"""Local server for the live grill page.

Serves docs/ on 127.0.0.1 and accepts answers from the page:
POST /grill/answer  {"id": "Q8", "choice": "yes"|"change"|"skip", "text": "...", "who": "Devin"}
Each answer is appended to docs/grill/answers.json. The grill session reads that file and logs
settled answers with plane/decide.sh.

Run: python3 docs/grill/serve.py [port]   (default 4317)
"""
import json
import os
import re
import sys
import tempfile
import threading
from datetime import datetime, timezone
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer

DOCS = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ANSWERS = os.path.join(DOCS, "grill", "answers.json")
WHO = {"Devin", "Alex", "Meagan", "Team"}
CHOICES = {"yes", "change", "skip"}
LOCK = threading.Lock()


def load():
    try:
        with open(ANSWERS) as f:
            data = json.load(f)
        return data if isinstance(data, list) else []
    except (FileNotFoundError, json.JSONDecodeError):
        return []


class Handler(SimpleHTTPRequestHandler):
    def __init__(self, *a, **kw):
        super().__init__(*a, directory=DOCS, **kw)

    def log_message(self, *a):
        pass

    def end_headers(self):
        self.send_header("Cache-Control", "no-store")
        super().end_headers()

    def _reply(self, code, body):
        raw = json.dumps(body).encode()
        self.send_response(code)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(raw)))
        self.end_headers()
        self.wfile.write(raw)

    def do_POST(self):
        if self.path != "/grill/answer":
            return self._reply(404, {"error": "not found"})
        try:
            n = int(self.headers.get("Content-Length", "0"))
            if n <= 0 or n > 20000:
                raise ValueError("bad length")
            p = json.loads(self.rfile.read(n))
            qid, choice = str(p.get("id", "")), str(p.get("choice", ""))
            text, who = str(p.get("text", "")).strip()[:4000], str(p.get("who", "Team"))
            if not re.fullmatch(r"Q\d{1,3}", qid) or choice not in CHOICES or who not in WHO:
                raise ValueError("bad field")
            if choice == "change" and not text:
                raise ValueError("a change needs text")
        except (ValueError, json.JSONDecodeError) as e:
            return self._reply(400, {"error": str(e)})
        entry = {"id": qid, "choice": choice, "text": text, "who": who,
                 "at": datetime.now(timezone.utc).isoformat(timespec="seconds")}
        with LOCK:
            data = load()
            data.append(entry)
            fd, tmp = tempfile.mkstemp(dir=os.path.dirname(ANSWERS))
            with os.fdopen(fd, "w") as f:
                json.dump(data, f, indent=2, ensure_ascii=False)
            os.replace(tmp, ANSWERS)
        print(json.dumps(entry, ensure_ascii=False), flush=True)
        return self._reply(200, {"ok": True})


if __name__ == "__main__":
    port = int(sys.argv[1]) if len(sys.argv) > 1 else 4317
    ThreadingHTTPServer(("127.0.0.1", port), Handler).serve_forever()
