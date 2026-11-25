"""engine links: check every outside link in the digest. See PIPELINE.md."""
from __future__ import annotations

import json
from datetime import datetime, timezone
from pathlib import Path

SUMMARY = "check that every outside link in a built digest is live (dead links fail, walled links are listed)"


def register(parser) -> None:
    sub = parser.add_subparsers(dest="links_cmd", metavar="<command>")
    p = sub.add_parser("check", help="check every link in digest.json, digest.md and digest.html")
    p.add_argument("--dir", help="folder holding the digest (default 07-outputs/acceptance-01/intel)")
    p.add_argument("--file", action="append", default=[], help="another text or html file to read links from")
    p.add_argument("--out", help="write the result here (default <dir>/link-check.json)")
    p.add_argument("--timeout", type=float, default=20.0)
    p.add_argument("--json", action="store_true", help="print the full JSON result")
    p.set_defaults(func=cmd_check)
    parser.set_defaults(func=lambda a: (parser.print_help(), 2)[1])


def cmd_check(args) -> int:
    from _lib import paths
    from _lib.atomic import atomic_write_json
    from links import check
    folder = Path(args.dir) if args.dir else paths.engine_root() / "07-outputs" / "acceptance-01" / "intel"
    found = check.collect(folder, [Path(f) for f in args.file])
    if not found:
        print(f"no links found in {folder}: build the digest first (bin/engine digest build)")
        return 2
    res = check.run(found, timeout=args.timeout)
    res["checked_at"] = datetime.now(timezone.utc).isoformat(timespec="seconds")
    res["folder"] = str(folder)
    out = Path(args.out) if args.out else folder / "link-check.json"
    atomic_write_json(out, res)
    if args.json:
        print(json.dumps(res, indent=1))
    else:
        for r in res["results"]:
            if r["verdict"] != "ok":
                print(f'{r["verdict"].upper():7} {r["status"]:>3} {r["url"]}  {r["note"]}')
    c = res["counts"]
    print(f'links checked: {res["checked"]}  ok: {c["ok"]}  walled: {c["walled"]}  dead: {c["dead"]}')
    print(f"result file: {out}")
    return 0 if c["dead"] == 0 else 1
