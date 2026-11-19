"""Shared body of `engine handoff` and `engine send` (the thin pipeline folders call it)."""
from __future__ import annotations

import json
from pathlib import Path


def add_args(parser) -> None:
    parser.add_argument("request", help="request JSON (see 03-pipelines/gate/PIPELINE.md)")
    parser.add_argument("--base", help="folder that relative file paths in the request resolve against (default: the request's folder)")
    parser.add_argument("--execute", action="store_true",
                        help="consume the approval and write the outbox item (default: dry run, nothing is consumed)")
    parser.add_argument("--rehearsal", action="store_true", help="use the rehearsal store and sinks")
    parser.add_argument("--json", action="store_true", help="print JSON only")


def _mail_guard():
    """The mail guard (P09, 03-pipelines/email/sendflow.py). The folder is `email`, which would shadow the standard
    library, so it is loaded as the package `zsemail` (the same bootstrap as email/cli.py)."""
    import importlib.machinery
    import importlib.util
    import sys
    if "zsemail" not in sys.modules:
        spec = importlib.machinery.ModuleSpec("zsemail", None, is_package=True)
        spec.submodule_search_locations = [str(Path(__file__).resolve().parents[1] / "email")]
        sys.modules["zsemail"] = importlib.util.module_from_spec(spec)
    from zsemail import sendflow
    return sendflow


def run(args, action: str) -> int:
    from _lib import paths
    from _lib.data import default_store
    from gate import actions, carriers
    store = default_store()
    req = json.loads(Path(args.request).read_text(encoding="utf-8"))
    base = Path(args.base) if args.base else Path(args.request).resolve().parent
    if action == "send":
        # Every `send` is mail, and the approval alone does not make a send safe: suppression, a changed address, the
        # cold blockers, the cold sequence, the sender preflight and the duplicate check run first, under the same lock
        # as the gate. `engine send` and `engine email send` both end here (ZAB-68 P09 review, BLOCK 1).
        res = _mail_guard().run(store, paths.engine_root(), req, base=base, execute=args.execute, rehearsal=args.rehearsal,
                                verifier=carriers.verify_slack_evidence)
        print(json.dumps(res, indent=2, sort_keys=True, default=str))
        return 0 if res.get("allowed") else 1
    res = actions.run(store, req, action=action, base=base, execute=args.execute, rehearsal=args.rehearsal,
                      verifier=carriers.verify_slack_evidence)
    print(json.dumps(res, indent=2, sort_keys=True, default=str))
    d = res["decision"]
    if not d["allowed"]:
        return 1
    return 0
