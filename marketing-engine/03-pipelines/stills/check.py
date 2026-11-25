"""engine stills check: the acceptance gates for the carousel and the covers.

Pure functions return lists of problems (a gate that fails names the file and the number), so tests can feed
them bad input. `run_check` strings them together and reads the Jev evidence written by `engine stills jev`.

Gates (SPEC F1, F2, HG7):
  files      nine PNGs at the stated size, sha256 equal to audit.json and alt.json
  words      slide text is 30 words or fewer (kicker and slide number count)
  size       every text run is 40 px or more and sits inside a data-role block
  hook       slide 1 headline is 9 words or fewer
  question   the last slide headline ends with a question mark
  title      every title text run (not just the box) is inside the centre zone and clear of the graphic
  bounds     no text run leaves the canvas, no block overflows its box, no generated (::before/::after) text
  contrast   text is visible, opaque enough, and at least 4.5:1 against the pixels behind it (CSS and measured)
  copy       HG7: no price, no withheld name, no banned phrase, on the DOM text, the alt text and the OCR text
  numbers    every number on a slide or cover is bound to a fact and to the label that says what it counts
  ocr        tesseract reads the DOM headline back from the PNG and finds no number the DOM does not hold
  alt        alt.json equals the beat's alt, binds the PNG hash and holds the reading order for all nine files
  fonts      the brand fonts loaded in the render
  jev        recomputed from the files: options, question, image and alt hashes, answer distribution, control
"""
from __future__ import annotations

import collections
import difflib
import hashlib
import json
import re
import sys
import tempfile
from pathlib import Path

from _lib.hashing import sha256_file
from _lib.paths import engine_root

from . import build as build_mod
from . import facts, jevcheck, jevlib, pixels, render, tokens

MAX_WORDS = 30
MIN_PX = 40
MAX_HOOK_WORDS = 9
MIN_CONTRAST = 4.5
JEV_MIN_PROB = 0.6
SLIDES = [f"slide-{i:02d}.png" for i in range(1, 7)]
COVERS = [f"cover-{i:02d}.png" for i in range(1, 4)]


def _words(text: str) -> int:
    return len(build_mod.words(text))


def check_sizes(name: str, f: dict) -> list[str]:
    want = render.CAROUSEL_SIZE if name.startswith("slide") else render.COVER_SIZE
    got = (f["width"], f["height"])
    return [] if got == tuple(want) else [f"{name}: size {got[0]}x{got[1]}, need {want[0]}x{want[1]}"]


def check_words(name: str, audit: dict) -> list[str]:
    n = sum(_words(b["text"]) for b in audit["blocks"])
    return [] if n <= MAX_WORDS else [f"{name}: {n} words, the limit is {MAX_WORDS}"]


def check_text_size(name: str, audit: dict) -> list[str]:
    out = []
    for r in audit["runs"]:
        if r["size"] < MIN_PX:
            out.append(f"{name}: text {r['text']!r} is {r['size']} px, the minimum is {MIN_PX} px")
        if not r.get("role"):
            out.append(f"{name}: text {r['text']!r} sits outside every data-role block (the audit cannot place it)")
    return out


def check_hook(name: str, audit: dict) -> list[str]:
    heads = [b for b in audit["blocks"] if b["role"] == "headline"]
    if not heads:
        return [f"{name}: no headline block"]
    n = _words(heads[0]["text"])
    return [] if n <= MAX_HOOK_WORDS else [f"{name}: headline has {n} words, the limit is {MAX_HOOK_WORDS}"]


def check_question(name: str, audit: dict) -> list[str]:
    heads = [b for b in audit["blocks"] if b["role"] == "headline"]
    if not heads:
        return [f"{name}: no headline block"]
    t = heads[-1]["text"].strip()
    return [] if t.endswith("?") else [f"{name}: the last slide must end on a question, it ends {t[-12:]!r}"]


def check_title_zone(name: str, audit: dict) -> list[str]:
    """The title block and every title text run sit inside the centre zone and clear of the graphic."""
    out = []
    z = render.CENTRE_ZONE
    titles = [b for b in audit["blocks"] if b["role"] == "title"]
    if len(titles) != 1:
        return [f"{name}: need exactly one title block, found {len(titles)}"]

    def inside(rect):
        x0, y0, x1, y1 = rect
        return not (y0 < z["y"][0] or y1 > z["y"][1] or x0 < z["x"][0] or x1 > z["x"][1])
    if not inside(titles[0]["rect"]):
        x0, y0, x1, y1 = titles[0]["rect"]
        out.append(f"{name}: title box {x0},{y0}-{x1},{y1} is outside the centre zone y {z['y'][0]}-{z['y'][1]}")
    for r in audit["runs"]:
        if r["role"] != "title":
            continue
        if not inside(r["rect"]):
            x0, y0, x1, y1 = r["rect"]
            out.append(f"{name}: title text {r['text']!r} at {x0},{y0}-{x1},{y1} is outside the centre zone "
                       f"y {z['y'][0]}-{z['y'][1]} (a block can sit inside it while a run spills out)")
        rx0, ry0, rx1, ry1 = r["rect"]
        for d in audit.get("decor", []):
            dx0, dy0, dx1, dy1 = d["rect"]
            if rx0 < dx1 and rx1 > dx0 and ry0 < dy1 and ry1 > dy0:
                out.append(f"{name}: title text {r['text']!r} overlaps the {d['name']} graphic")
    return out


def check_bounds(name: str, audit: dict, size: tuple[int, int]) -> list[str]:
    """No run leaves the canvas, no block overflows its own box, no generated text the DOM walk cannot see."""
    out = []
    w, h = size
    for r in audit["runs"]:
        x0, y0, x1, y1 = r["rect"]
        if x0 < 0 or y0 < 0 or x1 > w or y1 > h:
            out.append(f"{name}: text {r['text']!r} at {x0},{y0}-{x1},{y1} leaves the {w}x{h} canvas")
    for b in audit["blocks"]:
        if b.get("overflow"):
            out.append(f"{name}: the {b['role']} block {b['text'][:30]!r} overflows its box (text is clipped)")
    for p in audit.get("pseudo", []):
        out.append(f"{name}: generated text {p['content']} on {p['el']} {p['which']} is not in the DOM audit")
    if "pseudo" not in audit:
        out.append(f"{name}: the audit has no pseudo-content list (built by an older audit; run `engine stills build`)")
    return out


def _rgba(css: str) -> tuple[list[int], float]:
    nums = [float(x) for x in re.findall(r"[\d.]+", css)]
    return [int(v) for v in nums[:3]], (nums[3] if len(nums) > 3 else 1.0)


def check_contrast(name: str, audit: dict, canvas: str) -> list[str]:
    """CSS level: a hidden or see-through run fails; the colour is composited with its real opacity over the canvas."""
    out = []
    bg = tokens.hex_to_rgb(canvas)
    for r in audit["runs"]:
        if r.get("visible") is False:
            out.append(f"{name}: text {r['text']!r} is hidden (display none or visibility hidden)")
            continue
        rgb, a_css = _rgba(r["color"])
        a = max(0.0, min(1.0, float(r["alpha"]) if "alpha" in r else a_css))   # alpha = colour alpha x element opacity
        mixed = tuple(round(a * f + (1 - a) * b) for f, b in zip(rgb, bg))
        c = tokens.contrast("#%02x%02x%02x" % mixed, canvas)
        if c < MIN_CONTRAST:
            out.append(f"{name}: text {r['text']!r} has contrast {c:.2f} (opacity {a:.2f}), the minimum is {MIN_CONTRAST}")
    return out


def check_pixel_contrast(name: str, audit: dict, buf: bytes, size: tuple[int, int]) -> list[str]:
    """Measured on the PNG: the text pixels against the pixels around each run (gradients and glows count)."""
    out = []
    for r in audit["runs"]:
        if r.get("visible") is False:
            continue
        m = pixels.run_contrast(buf, size, r["rect"])
        if m.get("ratio") is None:
            out.append(f"{name}: text {r['text']!r}: {m['problem']}")
        elif m["ratio"] < MIN_CONTRAST:
            out.append(f"{name}: text {r['text']!r} measures {m['ratio']:.2f}:1 on the picture "
                       f"(text {m['text_pixel']} on {m['background']}), the minimum is {MIN_CONTRAST}")
    return out


BRAND_FAMILIES = ("Lyondisplay App", "Inter", "Roboto Mono")


def check_fonts(name: str, audit: dict) -> list[str]:
    """Every text run uses a brand family, and a face of that family loaded (no silent fallback font)."""
    out = []
    loaded = {f.rsplit(" ", 1)[0] for f in audit.get("fonts_loaded", [])}
    for fam in sorted({r["family"] for r in audit["runs"]}):
        if fam not in BRAND_FAMILIES:
            out.append(f"{name}: text uses {fam!r}, which is not a brand font")
        elif fam not in loaded:
            out.append(f"{name}: the {fam!r} face did not load (the page fell back to another font)")
    return out


def check_copy(name: str, audit: dict, policy: dict, alt: str = "") -> list[str]:
    sys.path.insert(0, str(engine_root() / "06-templates" / "motion" / "_tools"))
    import hg7  # noqa: PLC0415
    pairs = [(f"{name}:{b['role']}", b["text"]) for b in audit["blocks"]]
    if alt:
        pairs.append((f"{name}:alt", alt))
    return hg7.scan_texts(pairs, policy)


def check_numbers(name: str, spec: dict, audit: dict, computed: dict, alt: str = "") -> list[str]:
    """Every number shown is bound to a fact and to the label that says what it counts (facts.check_bindings)."""
    return facts.check_bindings(name, audit["blocks"], spec.get("claims", []), computed, alt)


_OCR_WORD = re.compile(r"[a-z]{3,}")
_OCR_NUM = re.compile(r"(?<![\w.])\d{2,}(?:\.\d+)?(?![\w])")


def check_ocr(name: str, audit: dict, ocr: str, policy: dict) -> list[str]:
    """What tesseract reads from the PNG must carry the DOM headline and add no number or banned copy."""
    out = []
    low = ocr.lower()
    seen = set(_OCR_WORD.findall(low))
    for b in audit["blocks"]:
        if b["role"] not in ("headline", "title"):
            continue
        want = [w for w in _OCR_WORD.findall(b["text"].lower())]
        hit = sum(any(w == x or difflib.SequenceMatcher(None, w, x).ratio() >= 0.7 for x in seen) for w in want)
        if want and hit / len(want) < 0.6:
            out.append(f"{name}: OCR does not find the {b['role']} {b['text']!r} in the picture "
                       f"(read {' '.join(ocr.split())[:60]!r})")
    dom_nums = {float(x) for b in audit["blocks"] for x in re.findall(r"\d+(?:\.\d+)?", b["text"])}
    dom_nums |= {v for b in audit["blocks"] for _t, v, _s, _e in facts.quantities(b["text"])}
    dom_digits = collections.Counter(c for b in audit["blocks"] for c in b["text"] if c.isdigit())
    for m in _OCR_NUM.finditer(ocr):
        txt = m.group(0)
        if float(txt) in dom_nums:
            continue
        # tesseract misreads small mono text (an index like '01/06' can come back as '61'): a short number whose digits
        # all occur in the DOM text is read noise; a new 3-digit number, a decimal, or a digit the image lacks is not
        if len(txt) <= 2 and "." not in txt and not (collections.Counter(txt) - dom_digits):
            continue
        if True:
            out.append(f"{name}: OCR reads the number {m.group(0)!r}, which is not in the DOM text of this image")
    sys.path.insert(0, str(engine_root() / "06-templates" / "motion" / "_tools"))
    import hg7  # noqa: PLC0415
    out += hg7.scan_texts([(f"{name}:ocr", ocr)], policy)
    return out


def check_alt(files: dict, alt: dict, beat: dict | None = None) -> list[str]:
    out = []
    items = {i["file"]: i for i in alt.get("items", [])}
    for name, f in files.items():
        it = items.get(name)
        if it is None:
            out.append(f"alt.json has no entry for {name}")
            continue
        if len((it.get("alt") or "").strip()) < 40:
            out.append(f"{name}: alt text is missing or too short")
        if not it.get("reading_order"):
            out.append(f"{name}: no reading order")
        if it.get("png_sha256") != f["sha256"]:
            out.append(f"{name}: alt.json is for an older PNG (hash differs)")
        if it.get("reading_order") != [b["text"] for b in f["audit"]["blocks"]]:
            out.append(f"{name}: reading order differs from the DOM text")
        if beat is not None:
            spec = (beat["carousel"]["slides"][f["index"] - 1] if f["kind"] == "slide" else beat["covers"][f["index"] - 1])
            if it.get("alt") != spec.get("alt"):
                out.append(f"{name}: alt.json holds a different alt text from the beat (it was edited after the build)")
    return out


def _sha_text(t: str) -> str:
    return hashlib.sha256(t.encode("utf-8")).hexdigest()


def _choice(ev: dict, labels: dict, what: str) -> tuple[list[str], str | None, float]:
    """Recompute the top option from the recorded distribution; never trust a stored `passed`."""
    probs = ev.get("probabilities")
    bad = jevlib.distribution_problems(probs, labels)
    if bad:
        return [f"{what}: {b}" for b in bad], None, 0.0
    top = max(probs, key=lambda k: probs[k])
    return [], top, float(probs[top])


def check_jev(files: dict, jev: dict | None, beat: dict | None = None, alt: dict | None = None,
              out_dir: Path | None = None, *, derive: bool = True) -> list[str]:
    """Verify the Jev evidence by recomputing it. Needs `beat` (options and alt text come from it), `alt` (the
    alt.json document) and `out_dir` (the sent images are hashed again, and with `derive` rebuilt from the PNG)."""
    if not jev:
        return ["no Jev evidence: run `engine stills jev`"]
    if beat is None or alt is None or out_dir is None:
        return ["the Jev evidence cannot be verified without the beat, alt.json and the output folder"]
    out: list[str] = []
    mp = float(jev.get("min_probability", 0))
    if mp < JEV_MIN_PROB:
        out.append(f"the evidence was judged at p >= {mp}, the minimum is {JEV_MIN_PROB}")
    same_ffmpeg = jev.get("ffmpeg") == jevcheck.procs.tool_version("ffmpeg")
    if derive and not same_ffmpeg:
        out.append(f"the evidence was made with ffmpeg {jev.get('ffmpeg')!r}, this machine has "
                   f"{jevcheck.procs.tool_version('ffmpeg')!r}; run `engine stills jev` again")
    tmp = Path(tempfile.mkdtemp(prefix="stills-verify-")) if derive and same_ffmpeg else None

    def sent_ok(what: str, rel: str | None, recorded: str | None, derived: Path | None) -> None:
        p = (out_dir / rel) if rel else None
        if p is None or not p.is_file():
            out.append(f"{what}: the image sent to Jev is missing from the output folder")
            return
        h = sha256_file(p)
        if recorded != h:
            out.append(f"{what}: the image sent to Jev changed after the call (hash differs)")
        if derived is not None and sha256_file(derived) != recorded:
            out.append(f"{what}: the image sent to Jev is not what the current PNG produces")
    covers = beat["covers"]
    sent_180: dict[str, str] = {}
    for i, c in enumerate(covers, 1):
        name = f"cover-{i:02d}.png"
        f = files.get(name)
        ev = (jev.get("covers") or {}).get(name)
        if f is None:
            continue
        if ev is None:
            out.append(f"{name}: no Jev readback")
            continue
        if ev.get("png_sha256") != f["sha256"]:
            out.append(f"{name}: the Jev readback is for an older PNG; run `engine stills jev` again")
            continue
        options, true_label = jevcheck.readback_options(c, name, f["sha256"])
        derived = {}
        if tmp is not None:
            for v in jevcheck.VARIANTS:
                derived[v] = jevcheck.make_variant(out_dir / name, tmp, f"cover-{i:02d}", v)[1]
        for variant in jevcheck.VARIANTS:
            what = f"{name} {variant}"
            v = ev.get("readback", {}).get(variant)
            if not v:
                out.append(f"{what}: no readback")
                continue
            if v.get("options") != options or v.get("true_label") != true_label:
                out.append(f"{what}: the offered titles are not the ones the beat gives for this PNG")
                continue
            key = jevcheck.title_key(i, variant)
            if v.get("question_sha256") != jevcheck.sha_json(jevcheck.title_question(key, options)):
                out.append(f"{what}: the recorded question is not the question this pipeline asks")
            sent_ok(what, v.get("sent_file"), v.get("sent_sha256"), derived.get(variant))
            labels = {**options, jevcheck.UNREADABLE: jevcheck.UNREADABLE_TEXT}
            bad, top, prob = _choice(v, labels, what)
            out += bad
            if top is not None and (top != true_label or prob < JEV_MIN_PROB):
                out.append(f"{what}: Jev did not read the title back (top {labels.get(top)!r}, p={prob:.2f}, need the true title at p >= {JEV_MIN_PROB})")
            if variant == "180x320":
                sent_180[name] = v.get("sent_sha256", "")
        e = ev.get("event")
        ev_opts, ev_true = jevcheck.event_options(c, name)
        if not e:
            out.append(f"{name}: Jev was not asked to identify the event")
        else:
            if e.get("options") != ev_opts or e.get("true_label") != ev_true:
                out.append(f"{name}: the event options are not the ones the beat gives")
            if e.get("question_sha256") != jevcheck.sha_json(jevcheck.event_question(f"e{i}", ev_opts)):
                out.append(f"{name}: the recorded event question is not the question this pipeline asks")
            if e.get("sent_sha256") != ev["readback"].get("180x320", {}).get("sent_sha256"):
                out.append(f"{name}: the event was judged on a different image from the 180x320 readback")
            labels = {**ev_opts, jevcheck.UNREADABLE: jevcheck.UNREADABLE_TEXT}
            bad, top, prob = _choice(e, labels, f"{name} event")
            out += bad
            if top is not None and (top != ev_true or prob < JEV_MIN_PROB):
                out.append(f"{name}: Jev could not identify the event from the cover at 180x320 (top {labels.get(top)!r}, p={prob:.2f})")
    # control: cover-01's question about cover-02's picture must not choose cover-01's title
    ctrl = jev.get("control") or {}
    if len(covers) >= 2 and "cover-01.png" in files and "cover-02.png" in files:
        o1, t1 = jevcheck.readback_options(covers[0], "cover-01.png", files["cover-01.png"]["sha256"])
        labels = {**o1, jevcheck.UNREADABLE: jevcheck.UNREADABLE_TEXT}
        if ctrl.get("options") != o1 or ctrl.get("true_label") != t1:
            out.append("the Jev negative control does not use cover-01's offered titles")
        if ctrl.get("question_sha256") != jevcheck.sha_json(jevcheck.title_question("ctrl", o1, control=True)):
            out.append("the recorded negative-control question is not the question this pipeline asks")
        if ctrl.get("sent_sha256") != sent_180.get("cover-02.png"):
            out.append("the negative control was not judged on the cover-02 180x320 picture")
        bad, top, _p = _choice(ctrl, {**o1, jevcheck.UNREADABLE: jevcheck.UNREADABLE_TEXT}, "negative control")
        out += bad
        if top is None or top == t1:
            out.append("the Jev negative control failed: Jev picked the title from the wrong cover")
    else:
        out.append("the Jev negative control is missing (needs cover-01 and cover-02)")
    items = {i["file"]: i for i in alt.get("items", [])}
    for name, f in files.items():
        a = (jev.get("alt") or {}).get(name)
        it = items.get(name)
        if a is None:
            out.append(f"{name}: Jev did not judge the alt text")
            continue
        if a.get("png_sha256") != f["sha256"]:
            out.append(f"{name}: the Jev alt check is for an older PNG; run `engine stills jev` again")
            continue
        if it is None or a.get("alt_sha256") != _sha_text(it.get("alt", "")):
            out.append(f"{name}: Jev judged a different alt text from the one in alt.json now")
        if a.get("question_sha256") != jevcheck.sha_json(jevcheck.alt_question("img", "alt")):
            out.append(f"{name}: the recorded alt question is not the question this pipeline asks")
        rel = a.get("image_file")
        p = (out_dir / rel) if rel else None
        if p is None or not p.is_file():
            out.append(f"{name}: the picture Jev judged for the alt text is missing")
        else:
            if sha256_file(p) != a.get("image_sha256"):
                out.append(f"{name}: the picture Jev judged for the alt text changed after the call")
            if tmp is not None and sha256_file(jevcheck.alt_image(out_dir / name, tmp, name, f["height"])) != a.get("image_sha256"):
                out.append(f"{name}: the picture Jev judged for the alt text is not what the current PNG produces")
        pr = a.get("probability")
        if not isinstance(pr, (int, float)) or isinstance(pr, bool) or not 0 <= pr <= 1 or pr != pr:
            out.append(f"{name}: the alt probability {pr!r} is not a number in [0, 1]")
        elif pr < JEV_MIN_PROB:
            out.append(f"{name}: Jev says the alt text does not match the picture (p={pr})")
    if tmp is not None:
        import shutil  # noqa: PLC0415
        shutil.rmtree(tmp, ignore_errors=True)
    return out

def run_check(root: Path | None = None, *, jev: bool = True, measure: bool = True) -> dict:
    """`measure` turns on the checks that read the PNG pixels (contrast, OCR); the CLI always leaves it on."""
    root = root or engine_root()
    out = build_mod.out_dir(root)
    results: list[dict] = []

    def gate(name: str, problems: list[str]) -> None:
        results.append({"gate": name, "ok": not problems, "problems": problems})

    try:
        audit = json.loads((out / "audit.json").read_text(encoding="utf-8"))
        alt = json.loads((out / "alt.json").read_text(encoding="utf-8"))
        beat = build_mod.load_beat(out)
    except (OSError, ValueError) as exc:
        gate("files", [f"cannot read the build outputs ({exc}); run `engine stills build`"])
        return _summary(results)
    files = audit["files"]
    brand = tokens.load_brand(root)
    canvas = brand["color"]["canvas"]
    policy = _policy(root)
    computed = facts.compute(beat["beat"]["sources"], root)

    p: list[str] = []
    bad: set[str] = set()      # files that are missing, changed after the audit or the wrong size
    for name in SLIDES + COVERS:
        f = files.get(name)
        if f is None:
            p.append(f"{name}: missing from audit.json")
            bad.add(name)
            continue
        png = out / name
        if not png.is_file():
            p.append(f"{name}: file is missing")
            bad.add(name)
            continue
        found = []
        if sha256_file(png) != f["sha256"]:
            found.append(f"{name}: the PNG changed after the audit (hash differs); run `engine stills build`")
        found += check_sizes(name, f)
        p += found
        if found:
            bad.add(name)
    gate("files (9 PNGs, sizes, hashes)", p)
    # A broken file never stops the other gates (F1 and F2 are scored apart: a bad cover must not hide the slide gates).
    # Every later gate skips only the files that failed here, and the files gate has already failed.
    slides = [(n, files[n]) for n in SLIDES if n in files and n not in bad]
    covers = [(n, files[n]) for n in COVERS if n in files and n not in bad]
    gate("beat is clean (copy gate and layout variables)", build_mod.beat_problems(beat, policy))
    gate(f"words (<= {MAX_WORDS} per slide)", [x for n, f in slides for x in check_words(n, f["audit"])])
    gate(f"text size (>= {MIN_PX} px)", [x for n, f in slides + covers for x in check_text_size(n, f["audit"])])
    gate(f"slide 1 headline (<= {MAX_HOOK_WORDS} words)", check_hook(SLIDES[0], files[SLIDES[0]]["audit"]) if SLIDES[0] in files and SLIDES[0] not in bad else ["slide 1 missing or failed the files gate"])
    gate("last slide is a question", check_question(SLIDES[-1], files[SLIDES[-1]]["audit"]) if SLIDES[-1] in files and SLIDES[-1] not in bad else ["slide 6 missing or failed the files gate"])
    gate("cover title (block and every run) inside the centre zone", [x for n, f in covers for x in check_title_zone(n, f["audit"])])
    gate("text inside the canvas, no overflow, no generated text",
         [x for n, f in slides + covers for x in check_bounds(n, f["audit"], (f["width"], f["height"]))])
    cp = [x for n, f in slides + covers for x in check_contrast(n, f["audit"], canvas)]
    if measure:
        try:
            for n, f in slides + covers:
                size = (f["width"], f["height"])
                cp += check_pixel_contrast(n, f["audit"], pixels.decode_rgb(out / n, size), size)
        except pixels.PixelError as exc:
            cp.append(f"cannot measure the pixels: {exc}")
    gate(f"contrast (>= {MIN_CONTRAST}:1, CSS opacity and measured on the PNG)", cp)
    gate("fonts loaded", [x for n, f in slides + covers for x in check_fonts(n, f["audit"])])
    alt_by = {i["file"]: i["alt"] for i in alt.get("items", [])}
    gate("copy gate HG7 (price, name, banned phrases)",
         [x for n, f in slides + covers for x in check_copy(n, f["audit"], policy, alt_by.get(n, ""))])
    specs = beat["carousel"]["slides"]
    allspec = ([(n, f, specs[SLIDES.index(n)]) for n, f in slides]
               + [(n, f, beat["covers"][COVERS.index(n)]) for n, f in covers])
    gate("numbers bound to a fact and its label (slides, covers, alt text)",
         [x for n, f, sp in allspec for x in check_numbers(n, sp, f["audit"], computed, alt_by.get(n, ""))])
    if measure:
        ocr_p: list[str] = []
        try:
            for n, f in slides + covers:
                ocr_p += check_ocr(n, f["audit"], pixels.ocr_text(out / n), policy)
        except pixels.PixelError as exc:
            ocr_p.append(f"cannot read the pictures: {exc}")
        gate("OCR of the PNG agrees with the DOM text (headline found, no extra number, HG7)", ocr_p)
    gate("alt text and reading order", check_alt(files, alt, beat))
    if jev:
        jp = out / "jev.json"
        try:
            ev = json.loads(jp.read_text(encoding="utf-8")) if jp.is_file() else None
        except ValueError:
            ev = {}
        gate("Jev (recomputed): cover titles read back at 180x320 and 160 px, event, control, alt text",
             check_jev(files, ev, beat, alt, out))
    return _summary(results)


def _policy(root: Path) -> dict:
    sys.path.insert(0, str(root / "06-templates" / "motion" / "_tools"))
    import hg7  # noqa: PLC0415
    return hg7.load_policy(root / "05-brand" / "brand.json")


def _summary(results: list[dict]) -> dict:
    return {"ok": all(r["ok"] for r in results), "gates": results}


def render_text(res: dict) -> str:
    lines = []
    for r in res["gates"]:
        lines.append(f"[{'PASS' if r['ok'] else 'FAIL'}] {r['gate']}")
        for pr in r["problems"]:
            lines.append(f"       - {pr}")
    lines.append(f"engine stills check: {'PASS' if res['ok'] else 'FAIL'} ({sum(r['ok'] for r in res['gates'])}/{len(res['gates'])} gates)")
    return "\n".join(lines)
