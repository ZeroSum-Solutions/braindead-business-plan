"""engine qc: measure a rendered cut and write qc.json."""
from __future__ import annotations

import json
from pathlib import Path

SUMMARY = "QC of a rendered cut: container, cuts, captions, hook, loudness, truth, nine rules, sensitive scan"


def cmd_run(a) -> int:
    from qc import runner
    pack = Path(a.pack).resolve()
    if not (pack / "final-9x16.mp4").exists():
        print(f"qc: no final-9x16.mp4 in {pack}")
        return 2
    work = pack.parents[3] / "assets" / "renders" / "qc" / f"{pack.parent.name}-{pack.name}"
    finished = (pack / "manifest.json").exists()
    # A finished version is immutable: its qc.json is hashed in manifest.json. A re-run of the checks never touches it; it writes a
    # separate dated file next to the work folder (W16).
    if a.recipe:
        from cut import recipes as rcp
        rcp.get(a.recipe)                                   # an unknown name stops here, before any measuring
    doc = runner.qc_pack(pack, work, write=False, recipe=a.recipe)
    if not a.no_write:
        from _lib import atomic
        import time
        dst = (work / f"qc-rerun-{time.strftime('%Y%m%dT%H%M%SZ', time.gmtime())}.json") if finished else (pack / "qc.json")
        atomic.atomic_write_json(dst, doc)
        print(f"qc: wrote {dst}" + ("  (the pack is finished and unchanged)" if finished else ""))
    print(runner.render_text(doc))
    if a.json:
        print(json.dumps({k: v for k, v in doc.items() if k not in ("final_words", "caption_frames")}, indent=2, sort_keys=True))
    return 0 if doc["passed"] else 1


def register(parser) -> None:
    sub = parser.add_subparsers(dest="qc_cmd", metavar="<qc command>")
    p = sub.add_parser("run", help="run every check on a pack folder and write qc.json")
    p.add_argument("pack")
    p.add_argument("--no-write", action="store_true")
    p.add_argument("--json", action="store_true")
    p.add_argument("--recipe", help="check under an edit recipe's format checks (default: the recipe in the pack's inputs.json); see `engine cut recipes`")
    p.set_defaults(func=cmd_run)
