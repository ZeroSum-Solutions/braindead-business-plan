"""engine doctor: tool versions against the lock, tone-map support, golden render diff, data health."""
from __future__ import annotations

import json
import sys
from pathlib import Path

SUMMARY = "check tool versions against 02-stack/versions.lock.json, tone-map support, a golden render diff and data health"


def register(parser) -> None:
    parser.add_argument("--json", action="store_true", help="print one JSON document instead of the table")
    parser.add_argument("--out", help="also write the JSON result to this path (for example A/checks/A1.json)")
    parser.add_argument("--skip-golden", action="store_true", help="skip the render and diff (about 10 seconds)")
    parser.set_defaults(func=run)


def run(args) -> int:
    from _lib import paths
    from _lib.atomic import atomic_write_json
    from _lib.hashing import sha256_file
    import importlib.util
    spec = importlib.util.spec_from_file_location("doctor_checks", Path(__file__).with_name("checks.py"))
    checks = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(checks)

    root = paths.engine_root()
    results = checks.run_all(root, skip_golden=args.skip_golden)
    failed = [r for r in results if r["required"] and r["status"] == "fail"]
    lock = root / "02-stack" / "versions.lock.json"
    doc = {
        "ok": not failed,
        "versions_lock_sha256": sha256_file(lock),
        "versions": {r["name"].split(":", 1)[1]: {"installed": r.get("installed"), "pin": r.get("pin"),
                                                   "policy": r.get("policy"), "ok": r["status"] == "ok"}
                     for r in results if r["name"].startswith("version:")},
        "tone_map_supported": next((r["answer"] for r in results if r["name"] == "tone-map"), "no"),
        "golden_diff": next((r for r in results if r["name"] == "hyperframes-golden-diff"), None),
        "checks": results,
        "failed": [r["name"] for r in failed],
    }
    if args.out:
        atomic_write_json(args.out, doc)
    if args.json:
        print(json.dumps(doc, indent=2, sort_keys=True, default=str))
        return 0 if doc["ok"] else 1
    sym = {"ok": "ok  ", "warn": "warn", "fail": "FAIL"}
    print(f"engine doctor  (root {root})")
    print("-" * 78)
    for r in results:
        line = r["detail"]
        if r["name"].startswith("version:"):
            line = f"installed {r['installed']}  pin {r['pin']} ({r['policy']})" + (f"  {r['detail']}" if r["detail"] else "")
        print(f"[{sym[r['status']]}] {r['name']:<26} {line}")
    print("-" * 78)
    print(f"tone-map support: {doc['tone_map_supported']}")
    print(f"result: {'PASS' if doc['ok'] else 'FAIL: ' + ', '.join(doc['failed'])}")
    return 0 if doc["ok"] else 1
