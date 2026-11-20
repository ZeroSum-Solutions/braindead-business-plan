"""engine digest: build the weekly digest from intel rows and post the card to #agent-inbox. See PIPELINE.md."""
from __future__ import annotations

import json
from datetime import datetime, timezone
from pathlib import Path

SUMMARY = "build the weekly intel digest (markdown and html), rank ideas, post the card to #agent-inbox"


def register(parser) -> None:
    sub = parser.add_subparsers(dest="digest_cmd", metavar="<command>")

    p = sub.add_parser("build", help="select, judge and write digest.md, digest.html, digest.json and the ranked ideas")
    p.add_argument("--out", help="output folder (default 07-outputs/acceptance-01/intel)")
    p.add_argument("--now", help="ISO time to use as now (default: the clock)")
    p.add_argument("--rehearsal", action="store_true", help="write rehearsal idea rows, never live rows")
    p.add_argument("--from-rehearsal", action="store_true", help="read the rehearsal tables instead of the live ones")
    p.add_argument("--skip-models", action="store_true", help="no model calls: plain editor lines, no ideas (dry run of layout)")
    p.add_argument("--reuse-ideas", action="store_true", help="reuse ideas.json from the output folder instead of generating")
    p.add_argument("--post", action="store_true", help="post the card to #agent-inbox after a clean build and record the receipt")
    p.add_argument("--repost", action="store_true", help="post again even when a receipt exists for the same bytes")
    p.set_defaults(func=cmd_build)

    p = sub.add_parser("rerender", help="write digest.md and digest.html again from the digest.json in the output folder (no new selection)")
    p.add_argument("--out")
    p.add_argument("--new-lines", action="store_true", help="ask the editor model for fresh section lines from the stored facts")
    p.add_argument("--aeo-notes", action="store_true", help="rewrite a bare 'No action for us yet.' as one sentence on what the change means for us")
    p.set_defaults(func=cmd_rerender)

    p = sub.add_parser("card", help="send the card for the digest already in the output folder to #agent-inbox (internal channel)")
    p.add_argument("--out")
    p.add_argument("--repost", action="store_true")
    p.set_defaults(func=cmd_card)

    parser.set_defaults(func=lambda a: (parser.print_help(), 2)[1])


def _out(args) -> Path:
    from _lib import paths
    return Path(args.out) if getattr(args, "out", None) else paths.engine_root() / "07-outputs" / "acceptance-01" / "intel"


def cmd_build(args) -> int:
    from digest import build, slack
    now = datetime.fromisoformat(args.now.replace("Z", "+00:00")) if args.now else datetime.now(timezone.utc)
    cfg = build.BuildConfig(out_dir=_out(args), now=now, rehearsal=args.rehearsal, skip_models=args.skip_models,
                            reuse_ideas=args.reuse_ideas, from_rehearsal=args.from_rehearsal)
    d = build.build(cfg, log=lambda m: print(m, flush=True))
    need = build.NEED
    print("counts: " + ", ".join(f'{k} {d["counts"][k]}/{need[k]}' for k in need))
    for n in d["notes"]:
        print("note:", n)
    ok = all(d["meets"].values())
    if args.post:
        if not ok:
            print("not posting: the digest does not meet its counts")
        else:
            r = slack.post(d, cfg.out_dir, repost=args.repost, now=now)
            print(f'[4/4] slack #agent-inbox: ok={r["ok"]} ts={r.get("ts")}' + (f' ({r["skipped"]})' if r.get("skipped") else ""))
            if not r["ok"]:
                print("slack error:", r["response"])
                return 1
    return 0 if ok else 1


def cmd_rerender(args) -> int:
    from digest import build
    d = build.rerender(_out(args), new_lines=args.new_lines, aeo_notes=args.aeo_notes, log=lambda m: print(m, flush=True))
    print("counts: " + ", ".join(f'{k} {d["counts"][k]}/{build.NEED[k]}' for k in build.NEED))
    return 0 if all(d["meets"].values()) else 1


def cmd_card(args) -> int:
    from digest import slack
    out = _out(args)
    d = json.loads((out / "digest.json").read_text(encoding="utf-8"))
    r = slack.post(d, out, repost=args.repost)
    print(json.dumps({k: r.get(k) for k in ("ok", "ts", "channel", "posted_at", "skipped", "response")}, indent=1))
    return 0 if r["ok"] else 1
