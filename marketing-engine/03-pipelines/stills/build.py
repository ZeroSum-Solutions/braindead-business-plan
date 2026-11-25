"""engine stills build: story beat JSON -> editable sources, PNGs, DOM audit, alt.json, rights.json, manifest.json."""
from __future__ import annotations

import json
import re
import time
from pathlib import Path

from _lib import runlog
from _lib.atomic import atomic_write_json
from _lib.hashing import sha256_file
from _lib.manifest import ManifestBuilder, rights_line, write_rights_json
from _lib.paths import engine_root

from . import facts, procs, render

OUT_REL = "07-outputs/acceptance-01/stills"
ROLE_VERSION = "still-designer-v1.0.0"
TEMPLATES = ("carousel-v1", "cover-v1")
WORD = re.compile(r"[A-Za-z0-9]+(?:['’-][A-Za-z0-9]+)*")


def words(text: str) -> list[str]:
    return WORD.findall(text)


def out_dir(root: Path | None = None) -> Path:
    return (root or engine_root()) / OUT_REL


def load_beat(out: Path) -> dict:
    return json.loads((out / "source" / "beat.json").read_text(encoding="utf-8"))


def _image_entries(beat: dict) -> list[dict]:
    items = []
    n = len(beat["carousel"]["slides"])
    for i, s in enumerate(beat["carousel"]["slides"], 1):
        items.append({"kind": "slide", "index": i, "file": f"slide-{i:02d}.png", "html": f"source/slide-{i:02d}.html",
                      "size": render.CAROUSEL_SIZE, "spec": s, "total": n})
    for i, c in enumerate(beat["covers"], 1):
        items.append({"kind": "cover", "index": i, "file": f"cover-{i:02d}.png", "html": f"source/cover-{i:02d}.html",
                      "size": render.COVER_SIZE, "spec": c})
    return items


def beat_texts(beat: dict) -> list[tuple[str, str]]:
    """Every string that can reach a slide, a cover or an alt text, with where it sits (for the HG7 scan)."""
    t: list[tuple[str, str]] = [("carousel:kicker", beat["carousel"]["kicker"])]
    for i, s in enumerate(beat["carousel"]["slides"], 1):
        for k in ("headline", "body", "num", "alt"):
            if s.get(k) is not None:
                t.append((f"slide-{i:02d}:{k}", str(s[k])))
        for r in s.get("rows", []):
            t += [(f"slide-{i:02d}:row", str(r["label"])), (f"slide-{i:02d}:row", str(r["num"]))]
        for st in s.get("stats", []):
            t += [(f"slide-{i:02d}:stat", str(st["label"])), (f"slide-{i:02d}:stat", str(st["num"]))]
    for i, c in enumerate(beat["covers"], 1):
        for k in ("kicker", "footer", "num", "title", "alt"):
            if c.get(k):
                t.append((f"cover-{i:02d}:{k}", str(c[k])))
        t += [(f"cover-{i:02d}:line", str(x)) for x in c.get("lines", [])]
    return t


def beat_problems(beat: dict, policy: dict) -> list[str]:
    """What must be clean before a file is written: HG7 on every string and a valid set of cover variables."""
    import sys  # noqa: PLC0415
    sys.path.insert(0, str(engine_root() / "06-templates" / "motion" / "_tools"))
    import hg7  # noqa: PLC0415
    out = list(hg7.scan_texts(beat_texts(beat), policy))
    for i, c in enumerate(beat["covers"], 1):
        try:
            render.checked_vars(c.get("vars", {}))
        except render.UnsafeSource as exc:
            out.append(f"cover-{i:02d}: {exc}")
    return out


class BuildRefused(RuntimeError):
    pass


def write_sources(out: Path, beat: dict, root: Path | None = None) -> list[dict]:
    root = root or engine_root()
    src = out / "source"
    src.mkdir(parents=True, exist_ok=True)
    items = _image_entries(beat)
    for it in items:
        if it["kind"] == "slide":
            doc = render.carousel_html(it["spec"], it["index"], it["total"], beat["carousel"]["kicker"], src, root)
        else:
            doc = render.cover_html(it["spec"], it["index"], src, root)
        (out / it["html"]).write_text(doc, encoding="utf-8")
    return items


def build(root: Path | None = None, *, rights_only: bool = False) -> dict:
    root = root or engine_root()
    out = out_dir(root)
    beat = load_beat(out)
    computed = facts.compute(beat["beat"]["sources"], root)
    from . import check as check_mod  # noqa: PLC0415  (check imports build)
    bad = beat_problems(beat, check_mod._policy(root))
    if bad:   # HG7 and the variable whitelist run before any source file or PNG is written
        raise BuildRefused("the beat fails the copy gate or the layout rules; nothing was written:\n  - " + "\n  - ".join(bad))
    with runlog.run("stills", "build"):
        items = write_sources(out, beat, root)
        jobs = [(out / it["html"], out / it["file"], it["size"]) for it in items]
        audits = render.render_pages(jobs)
        files = {}
        for it, audit in zip(items, audits):
            png = out / it["file"]
            w, h = render.png_size(png)
            files[it["file"]] = {"kind": it["kind"], "index": it["index"], "source": it["html"],
                                 "width": w, "height": h, "sha256": sha256_file(png), "audit": audit}
        atomic_write_json(out / "audit.json", {"schema": "stills-audit-v1", "facts": computed, "files": files,
                                               "built_at": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())})
        write_alt(out, beat, files)
        write_manifest(out, root, beat, files)
    qc = check_mod.run_check(root, jev=False)   # the gates that need no Jev; a build that fails them is not a success
    atomic_write_json(out / "build-qc.json", qc)
    if not qc["ok"]:
        raise BuildRefused("the build failed its own checks (details in " + str(out / "build-qc.json") + "):\n  - "
                           + "\n  - ".join(f"{g['gate']}: {p}" for g in qc["gates"] if not g["ok"] for p in g["problems"]))
    return {"out": str(out), "files": sorted(files), "facts": {k: computed[k] for k in facts.FACT_KEYS},
            "qc": {"ok": qc["ok"], "gates": len(qc["gates"])}}


def write_alt(out: Path, beat: dict, files: dict) -> Path:
    items = []
    for name, f in files.items():
        spec = (beat["carousel"]["slides"][f["index"] - 1] if f["kind"] == "slide" else beat["covers"][f["index"] - 1])
        order = [b["text"] for b in f["audit"]["blocks"]]
        items.append({"file": name, "kind": f["kind"], "index": f["index"], "width": f["width"], "height": f["height"],
                      "reading_order": order, "alt": spec["alt"], "png_sha256": f["sha256"]})
    doc = {"schema": "stills-alt-v1", "beat": beat["beat"]["id"],
           "note": "reading_order is the DOM order of the real text in each source file. alt describes the picture.",
           "items": items}
    return atomic_write_json(out / "alt.json", doc)


def write_manifest(out: Path, root: Path, beat: dict, files: dict, *, extra_outputs: list[str] | None = None) -> Path:
    rights = rights_line(
        inputs=[*beat["beat"]["sources"], "05-brand/brand.json", "05-brand/fonts (Cormorant Garamond, Inter, Roboto Mono; OFL 1.1)"],
        source="Own text and layout built from the project's own review files and the origin-nature brand tokens",
        licence="Own work; fonts SIL OFL 1.1; no third-party media in any slide or cover",
        scope="Internal acceptance example. A person reviews before any public post (BRIEF rule 6).",
        ai_disclosure="Copy and layout written by Claude (Opus 5.5 design role); numbers computed from the review files; no generated imagery and no people")
    write_rights_json(out / "rights.json", rights)
    mb = ManifestBuilder("stills", out, rights=rights, internal_rehearsal=True)
    mb.models = ["claude-opus-5-5", "jev-1.14.0"]
    mb.prompt_versions = {"still-designer": ROLE_VERSION, "carousel": "carousel-v1", "cover": "cover-v1"}
    mb.tools = {"renderer": "agent-browser", "audit": "render.AUDIT_JS (DOM text, size, box, opacity and generated content)",
                "versions": procs.tool_versions("agent-browser", "ffmpeg", "tesseract")}
    mb.add_input("source/beat.json", "story-beat")
    for s in beat["beat"]["sources"]:
        mb.add_input(root / s, "review-source")
    mb.add_input(root / "05-brand/brand.json", "brand-tokens")
    for t in TEMPLATES:
        mb.add_input(root / "06-templates/stills" / t / "template.html", f"template:{t}")
        mb.add_input(root / "06-templates/stills" / t / "style.css", f"style:{t}")
    used = sorted({sl["layout"] for sl in beat["carousel"]["slides"]})
    for lay in used:   # every layout file that built a slide
        mb.add_input(root / "06-templates/stills/carousel-v1/layouts" / f"{lay}.html", f"layout:{lay}")
    brand = json.loads((root / "05-brand/brand.json").read_text(encoding="utf-8"))["type"]
    fonts = sorted({Path(brand[k][f]).name for k in ("display", "body", "mono") for f in ("file", "file_normal", "file_italic")
                    if f in brand[k]})
    for fn in fonts:   # every font file the render links
        mb.add_input(root / "05-brand/fonts" / fn, "font")
    for name, f in files.items():
        mb.add_output(name, f["kind"])
        mb.add_output(f["source"], "editable-source")
    for extra in ("alt.json", "audit.json", "rights.json", *(extra_outputs or [])):
        if (out / extra).is_file():
            mb.add_output(extra, "support")
    mb.extra["story_beat"] = beat["beat"]["id"]
    mb.qc = {"check": "engine stills check", "note": "run it; it re-reads the PNGs and the audit"}
    return mb.write()
