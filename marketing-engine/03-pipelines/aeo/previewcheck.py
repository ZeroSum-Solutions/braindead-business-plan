"""engine aeo preview-check: serve the local preview folder and run `npx aeo.js@latest check` against it.

Pass means: aeo.js exits 0, audit.score >= min_score, and no check it reports is failed.
"""
from __future__ import annotations

import functools
import http.server
import json
import re
import subprocess
import threading
from pathlib import Path


PREVIEW_HOST = "aeo-preview.example"   # reserved TLD; aeo.js refuses localhost and 127.x, so this name is mapped to 127.0.0.1
PRELOAD = """const dns = require('dns');
const real = dns.lookup;
dns.lookup = function (host, opts, cb) {
  if (host === '%s') {
    if (typeof opts === 'function') { cb = opts; opts = {}; }
    if (opts && opts.all) return cb(null, [{ address: '127.0.0.1', family: 4 }]);
    return cb(null, '127.0.0.1', 4);
  }
  return real.apply(this, arguments);
};
""" % PREVIEW_HOST


def origin(port: int = 8099) -> str:
    return f"http://{PREVIEW_HOST}:{port}"


class _Quiet(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a, **k):  # noqa: D401
        pass


def serve(directory: Path, port: int):
    handler = functools.partial(_Quiet, directory=str(directory))
    srv = http.server.ThreadingHTTPServer(("127.0.0.1", port), handler)
    t = threading.Thread(target=srv.serve_forever, daemon=True)
    t.start()
    return srv


def parse_check_output(text: str) -> dict:
    """aeo.js prints a log line, then one JSON document."""
    i = text.find("{")
    if i < 0:
        raise ValueError("no JSON in aeo.js output")
    return json.loads(text[i:])


def failed_checks(doc: dict) -> list[str]:
    """Walk the audit and collect anything marked failed. aeo.js shapes vary, so look for pass/ok/status keys."""
    out: list[str] = []

    def walk(node, path):
        if isinstance(node, dict):
            st = node.get("status")
            ok = node.get("pass", node.get("passed", node.get("ok")))
            name = node.get("name") or node.get("id") or node.get("check") or path
            if st in ("fail", "failed", "error") or ok is False:
                out.append(f"{path}: {name} ({node.get('message') or node.get('detail') or st or 'failed'})")
            for k, v in node.items():
                walk(v, f"{path}.{k}" if path else k)
        elif isinstance(node, list):
            for i, v in enumerate(node):
                walk(v, f"{path}[{i}]")

    walk(doc.get("audit", {}), "audit")
    walk(doc.get("botAccess", {}), "botAccess")
    return out


def run(out_root: Path, *, port: int = 8099, min_score: int = 90, timeout: int = 240) -> dict:
    from _lib import hashing
    from _lib.atomic import atomic_write_json
    prev = out_root / "preview"
    if not (prev / "index.html").is_file():
        raise FileNotFoundError(f"{prev} has no index.html; run engine aeo build first")
    srv = serve(prev, port)
    url = origin(port) + "/"
    import os
    import tempfile
    with tempfile.TemporaryDirectory() as td:
        pre = Path(td) / "map-preview-host.cjs"
        pre.write_text(PRELOAD, encoding="utf-8")
        env = dict(os.environ)
        env["NODE_OPTIONS"] = (env.get("NODE_OPTIONS", "") + f" --require {pre}").strip()
        try:
            p = subprocess.run(["npx", "--yes", "aeo.js@latest", "check", url, "--json"], capture_output=True, text=True,
                               timeout=timeout, stdin=subprocess.DEVNULL, env=env)
        finally:
            srv.shutdown()
    doc = parse_check_output(p.stdout)
    score = (doc.get("audit") or {}).get("score")
    fails = failed_checks(doc)
    ver = subprocess.run(["npx", "--yes", "aeo.js@latest", "--version"], capture_output=True, text=True, timeout=120,
                         stdin=subprocess.DEVNULL).stdout.strip() or "unknown"
    res = {"url": url, "command": f"npx aeo.js@latest check {url} --json",
           "host_mapping": f"{PREVIEW_HOST} -> 127.0.0.1 through a node --require preload (aeo.js blocks loopback names)", "aeo_js_version": ver,
           "exit_code": p.returncode, "score": score, "min_score": min_score, "failed_checks": fails,
           "pages_checked": len(doc.get("pages") or []), "pass": p.returncode == 0 and isinstance(score, (int, float))
           and score >= min_score and not fails, "raw": doc}
    atomic_write_json(out_root / "aeojs-check.json", res)
    return res
