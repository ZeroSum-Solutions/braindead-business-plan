"""Scene plans for the product film (Path A), the hash of a scene, and the HG7 text gate.

`scenes.json` is the source of truth for a run: formats -> scenes, each with the words on screen, the capture state
it recreates and the claims it makes. `engine product build` reads it; a revision writes a new one under v2/.
"""
from __future__ import annotations

import hashlib
import importlib.util
import json
import sys
from pathlib import Path

from _lib.hashing import sha256_bytes, sha256_file
from _lib.paths import engine_root

TEMPLATE_REL = "06-templates/video/product-v1/template.py"
FONTS_REL = "05-brand/fonts"
HF = "hyperframes@0.9.70"
OUT_REL = "07-outputs/acceptance-01/product"
BROLL_REL = "assets/generated/broll-01/clip.mp4"

FILM = [  # 16:9, 45-75 s
    dict(id="s01-hook", kind="hook", dur=5, kicker="Product film", headline="A customer asks. A person *decides.*",
         support="A look at the owner dashboard we are piloting, drawn from the real build.", step="01 / 08", claims=["C01"]),
    dict(id="s02-inbox", kind="inbox", dur=8, kicker="The inbox", headline="Every request, *one place.*",
         support="Website requests and replies sit in one thread per customer.", step="02 / 08", capture="inbox-list", claims=["C02"]),
    dict(id="s03-thread", kind="thread", dur=9, kicker="The thread", headline="The request arrives *with its context.*",
         support="What the customer asked for, and the showroom visit they already booked.", step="03 / 08", capture="thread-open", claims=["C03"]),
    dict(id="s04-draft", kind="draft", dur=10, kicker="The draft", headline="A reply is written, then it *waits.*",
         support="Saved as a draft first. Approving queues it for delivery by email.", step="04 / 08", capture="draft-saved", claims=["C04"]),
    dict(id="s05-approve", kind="approve", dur=10, kicker="The approval", headline="Nothing sends until a *person says yes.*",
         support="One tap on Approve and queue, and the reply is queued.", step="05 / 08", capture="approved-queued", claims=["C05"], ring="accent-alt"),
    dict(id="s06-agents", kind="agents", dur=9, kicker="The helpers", headline="Helpers draft. *Owners approve.*",
         support="Nothing they write reaches a customer until an owner approves it.", step="06 / 08", capture="agents", claims=["C06"]),
    dict(id="s07-phone", kind="phone", dur=8, kicker="On a phone", headline="The same inbox, *in a pocket.*",
         support="The same threads on a phone-width screen.", step="07 / 08", capture="phone-inbox", claims=["C07"]),
    dict(id="s08-close", kind="close", dur=6, kicker="Pilot build", headline="A *simplified* recreation of the real build.",
         support="Invented business, real captures. The name and the price are not shown yet.", step="08 / 08", claims=["C08"]),
]
CUT = [  # 9:16 and 1:1, 15-30 s
    dict(id="c01-hook", kind="hook", dur=4, kicker="Product film", headline="A customer asks. A person *decides.*",
         support="Drawn from the real pilot build.", claims=["C01"]),
    dict(id="c02-draft", kind="draft", dur=6, kicker="The draft", headline="A reply is written, then it *waits.*",
         support="Saved as a draft first.", capture="draft-saved", claims=["C04"]),
    dict(id="c03-approve", kind="approve", dur=7, kicker="The approval", headline="Nothing sends until a *person says yes.*",
         support="Approve and queue, and it is queued.", capture="approved-queued", claims=["C05"], ring="accent-alt"),
    dict(id="c04-agents", kind="agents", dur=4, kicker="The helpers", headline="Helpers draft. *Owners approve.*",
         support="Owners approve every reply.", capture="agents", claims=["C06"]),
    dict(id="c05-close", kind="close", dur=4, kicker="Pilot build", headline="A *simplified* recreation.",
         support="Invented business. Name and price not shown yet.", claims=["C08"]),
]


FOOTAGE_STATE_REL = OUT_REL + "/footage.json"


def footage_state(root: Path | None = None) -> dict | None:
    """The swapped-in footage record written by `engine product swap-footage`, or None (hook = broll-01)."""
    p = (root or engine_root()) / FOOTAGE_STATE_REL
    return json.loads(p.read_text()) if p.is_file() else None


def apply_footage(doc: dict, state: dict | None) -> dict:
    if state:
        for aspect, fmt in doc["formats"].items():
            for s in fmt["scenes"]:
                if s["kind"] == "hook":
                    s["footage"] = {"kind": state["kind"], "files": state["files"], "sha256": state["sha256"][aspect]}
    return doc


def default_scenes(root: Path | None = None) -> dict:
    doc = {"schema": "product-scenes-1", "version": "v1", "template": "product-v1", "formats": {
        "16x9": {"role": "film", "scenes": json.loads(json.dumps(FILM))},
        "9x16": {"role": "cutdown", "scenes": json.loads(json.dumps(CUT))},
        "1x1": {"role": "square", "scenes": json.loads(json.dumps(CUT))}}}
    return apply_footage(doc, footage_state(root))


def load_template():
    path = engine_root() / TEMPLATE_REL
    spec = importlib.util.spec_from_file_location("product_v1_template", path)
    mod = importlib.util.module_from_spec(spec)
    sys.modules["product_v1_template"] = mod
    spec.loader.exec_module(mod)
    return mod


def load_brand(brand_path: Path | None = None) -> dict:
    return json.loads((brand_path or engine_root() / "05-brand/brand.json").read_text())


def flags_of(brand: dict) -> dict:
    return {"name_approved": brand.get("name_approved") is True, "price_approved": brand.get("price_approved") is True,
            "name": brand.get("product_name") or brand.get("name")}


def validate_format(aspect: str, fmt: dict, tpl) -> list[str]:
    errs = []
    scenes = fmt["scenes"]
    ids = [s["id"] for s in scenes]
    if len(set(ids)) != len(ids):
        errs.append(f"{aspect}: duplicate scene ids")
    for s in scenes:
        if s["kind"] not in tpl.KINDS:
            errs.append(f"{aspect}/{s['id']}: unknown kind {s['kind']!r}")
        d = float(s["dur"])
        if d <= 0 or abs(d * tpl.FPS - round(d * tpl.FPS)) > 1e-6:
            errs.append(f"{aspect}/{s['id']}: duration {d} is not a whole number of frames at {tpl.FPS} fps")
        for k in ("headline", "kicker", "support"):
            if not s.get(k):
                errs.append(f"{aspect}/{s['id']}: missing {k}")
    total = sum(float(s["dur"]) for s in scenes)
    lo, hi = (45, 75) if aspect == "16x9" else (15, 30)
    if aspect == "1x1":
        lo, hi = 15, 30
    if not lo <= total <= hi:
        errs.append(f"{aspect}: total {total:g} s is outside {lo}-{hi} s")
    hook = scenes[0]["headline"].replace("*", "").split()
    if len(hook) > 7:
        errs.append(f"{aspect}: hook has {len(hook)} words; the limit is 7")
    return errs


def scan_scenes(doc: dict, brand_path: Path | None = None, hg7=None) -> tuple[list[str], int]:
    """HG7 on every string that can reach a frame. Returns (findings, strings scanned)."""
    root = engine_root()
    hg7 = hg7 or load_hg7()
    brand_path = brand_path or root / "05-brand/brand.json"
    policy = hg7.load_policy(brand_path, brand_path.parent / "claims.md")
    brand = load_brand(brand_path)
    tpl = load_template()
    flags = flags_of(brand)
    pairs: list[tuple[str, str]] = []
    for aspect, fmt in doc["formats"].items():
        for s in fmt["scenes"]:
            pairs += [(f"{aspect}/{w}", t) for w, t in tpl.texts(s, flags)]
            for k in ("name", "price", "planted"):   # fields no template draws but a plan could try to smuggle in
                if s.get(k):
                    pairs.append((f"{aspect}/{s['id']}:{k}", str(s[k])))
    return hg7.scan_texts(pairs, policy), len(pairs)


def load_hg7():
    path = engine_root() / "06-templates/motion/_tools/hg7.py"
    spec = importlib.util.spec_from_file_location("hg7_product", path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


FOOTAGE_REL = "assets/product-work/footage"
FOOTAGE_KINDS = ("phone", "screen_recording", "internal_rehearsal")


def hook_media(spec: dict, aspect: str) -> Path:
    """The video behind the hook: the swapped-in footage for this aspect when the spec carries it, else broll-01."""
    f = spec.get("footage")
    if f:
        return engine_root() / f["files"][aspect]
    return engine_root() / BROLL_REL


def scene_html(spec: dict, aspect: str, brand: dict | None = None) -> str:
    brand = brand or load_brand()
    tpl = load_template()
    broll = "assets/broll.mp4" if spec["kind"] == "hook" else None
    return tpl.scene_html(spec, aspect, brand, flags_of(brand), broll=broll)


ENCODE_SIG = "cbr9000k-x264-slow-high-gop30-nalhrd-v1"


def render_deps(root: Path | None = None) -> dict:
    """Everything outside the scene's own words that changes its pixels: the font files, the template source and the renderer version."""
    root = root or engine_root()
    fdir = root / FONTS_REL
    fonts = {p.name: sha256_file(p) for p in sorted(fdir.iterdir()) if p.is_file() and p.suffix in (".woff2", ".woff", ".ttf", ".otf")} if fdir.is_dir() else {}
    return {"fonts": fonts, "template_sha256": sha256_file(root / TEMPLATE_REL), "renderer": HF, "encode": ENCODE_SIG}


def render_deps_hash(root: Path | None = None) -> str:
    return hashlib.sha256(json.dumps(render_deps(root), sort_keys=True).encode()).hexdigest()


def scene_hash(spec: dict, aspect: str, brand: dict | None = None) -> str:
    """Content hash of everything that can change a scene's pixels: the HTML, the b-roll bytes, the font files, the template and renderer
    version, and the encode recipe. Replacing a font or the renderer therefore makes a new segment name, never a stale cache hit."""
    h = hashlib.sha256()
    h.update(scene_html(spec, aspect, brand).encode())
    if spec["kind"] == "hook":
        h.update(sha256_file(hook_media(spec, aspect)).encode())
    h.update(render_deps_hash().encode())
    return h.hexdigest()
