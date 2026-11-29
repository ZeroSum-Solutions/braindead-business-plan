"""D7: twelve motion blocks, live checks/rebranding, five fresh frame comparisons, a regenerated
blind-panel stills pack, and independent visual evidence for every recorded Day 1 block."""
import json
import math
import re
import shutil
import struct
from concurrent.futures import ThreadPoolExecutor
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlparse

from verify import checklib, daylib

M = "06-templates/motion"
EXPECT = ["checklist-reveal", "counter", "day-label", "end-question", "hook-title", "lower-third",
          "name-reveal", "quote-card", "screen-frame-zoom", "split-compare", "timeline", "word-caption"]
# 16:9 footage blocks (Ben Marriott study, 2026-11-28): audited like every block (reference, motion scan, mb lint, hyperframes
# check, brand sync, rebrand and saved-PNG freshness at their own 1920x1080 size) but not part of the twelve-block 9:16 pack,
# the daily 9:16 plan or the panel. mb holds the same list (FOOTAGE in _tools/mb); this check asserts the two agree.
FOOTAGE = ["match-push", "presenter-split"]
CANVAS = {**{n: (1080, 1920) for n in EXPECT}, **{n: (1920, 1080) for n in FOOTAGE}}
# Block variants with their own saved frames: presenter-split layout=tall renders 1080x1920 as tall-frame-NNN.png (mb VARIANTS).
TALL = {"presenter-split": ("tall", (1080, 1920), "tall-frame")}
FPS = 30   # the footage blocks cut on a 30 fps grid: they declare it and mb's host must mount them at 30 fps on a whole frame
MB = f"{M}/_tools/mb"
HF = "hyperframes@0.9.70"
RESERVED = re.compile(r"(^|\.)(example\.(com|net|org)|invalid|test|example|localhost|local)$", re.I)
PANEL_AT = {
    "checklist-reveal": [0, .525, 1.05, 1.575, 2.1], "counter": [0, .3, .6, .9, 1.2],
    "day-label": [0, .5, 1.1, 1.8, 2.8], "end-question": [0, .3, .8, 1.5, 2.4],
    "hook-title": [0, .15, .4, 1, 1.9], "lower-third": [0, .15, .4, .75, 1.4],
    "name-reveal": [0, .2, .5, .95, 1.6], "quote-card": [0, .5, 1, 1.5, 2],
    "screen-frame-zoom": [0, .6, 1.4, 2.2, 3.3], "split-compare": [0, .5, 1, 1.5, 2],
    "timeline": [0, .625, 1.25, 1.875, 2.5], "word-caption": [0, .725, 1.45, 2.175, 2.9],
}


def scratch_sh(ctx, work, argv, **kwargs):
    return ctx.sh(argv, cwd=work, env={"TMPDIR": str(work), "UV_CACHE_DIR": str(work / "uv-cache"),
                  "npm_config_cache": str(work / "npm-cache"), "XDG_CACHE_HOME": str(work / "cache")}, cache=False, **kwargs)


def scratch_brand(ctx, work):
    brand = ctx.path("05-brand/brand.json")
    dest = work / "brand" / "brand.json"
    dest.parent.mkdir()
    shutil.copyfile(brand, dest)
    if (brand.parent / "fonts").is_dir():
        shutil.copytree(brand.parent / "fonts", dest.parent / "fonts", symlinks=False)
    return str(dest)


def real_url(u):
    """An https URL with a public-looking host (not a reserved example, test or local name, not a bare IP)."""
    if not isinstance(u, str) or not u.startswith("https://") or re.search(r"[\s\x00-\x20\x7f\\]", u):
        return False
    try:
        parsed = urlparse(u)
        if not re.fullmatch(r"[A-Za-z0-9.-]+(?::[0-9]+)?", parsed.netloc) or parsed.port is not None and not 0 < parsed.port <= 65535:
            return False
        h = (parsed.hostname or "").removesuffix(".")
    except ValueError:
        return False
    return (len(h) <= 253 and "." in h and all(re.fullmatch(r"[a-z0-9](?:[a-z0-9-]{0,61}[a-z0-9])?", label)
            for label in h.split(".")) and not RESERVED.search(h) and not re.fullmatch(r"[\d.]+|\[?[0-9a-f:]+\]?", h))


def png_size(p):
    try:
        b = p.read_bytes()[:24]
        return struct.unpack(">II", b[16:24]) if b[:8] == b"\x89PNG\r\n\x1a\n" else None
    except OSError:
        return None


def block_vars(text):
    m = re.search(r"data-composition-variables='(.*?)'", text, re.S)
    try:
        v = json.loads(m.group(1)) if m else []
    except ValueError:
        return None
    return v if isinstance(v, list) else None


def exact(v):
    from fractions import Fraction
    return Fraction(v) if isinstance(v, int) else Fraction(repr(v))


def show(v):
    """A short, safe text for a value in an error (str() of an int over 4300 digits raises)."""
    if isinstance(v, int) and not isinstance(v, bool) and v.bit_length() > 100:
        return f"<{'-' if v < 0 else ''}integer of {v.bit_length()} bits>"
    return repr(v)[:80]


def step_errs(where, p):
    """The schema's own multipleOf, judged whatever the property's type or default: a number strictly above 0 (0 would divide by zero)."""
    if "multipleOf" not in p:
        return []
    m = p["multipleOf"]
    if not (isinstance(m, int) and not isinstance(m, bool) or isinstance(m, float) and math.isfinite(m)) or exact(m) <= 0:
        return [f"{where}: the schema's multipleOf {show(m)} must be a number above 0"]
    return []


class _Tags(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.tags = []

    def handle_starttag(self, tag, attrs):
        self.tags.append(attrs)

    handle_startendtag = handle_starttag


def live_attrs(text, tag_id):
    """name -> value of the first live start tag whose id is exactly `tag_id` (None when there is none). Names match exactly
    (`x-data-fps` is not `data-fps`), a commented-out tag is not live, quoting and attribute order do not matter, and the
    first of a repeated attribute wins, as in a browser."""
    p = _Tags()
    p.feed(text)
    p.close()
    for attrs in p.tags:
        d = dict(reversed(attrs))
        if d.get("id") == tag_id:
            return d
    return None


def value_errs(where, p, v):
    """A default against its own schema property, judged here (type, enum, range, exact step, length, full-string pattern)."""
    isnum = isinstance(v, int) and not isinstance(v, bool) or isinstance(v, float) and math.isfinite(v)
    typ = p.get("type")
    ok = {"string": isinstance(v, str), "number": isnum, "integer": isnum and exact(v).denominator == 1,
          "boolean": isinstance(v, bool)}.get(typ, True)
    if not ok:
        return [f"{where}: default {show(v)} is not a {typ}"]
    e = step_errs(where, p)
    if "enum" in p and v not in p["enum"]:
        e.append(f"{where}: default {show(v)} not in enum")
    if isnum:
        if "minimum" in p and exact(v) < exact(p["minimum"]) or "maximum" in p and exact(v) > exact(p["maximum"]):
            e.append(f"{where}: default {show(v)} outside [{p.get('minimum')}, {p.get('maximum')}]")
        if "multipleOf" in p and not step_errs(where, p):
            if (exact(v) / exact(p["multipleOf"])).denominator != 1:
                e.append(f"{where}: default {show(v)} not a multiple of {show(p['multipleOf'])}")
    if isinstance(v, str):
        if not p.get("minLength", 0) <= len(v) <= p.get("maxLength", 10 ** 9):
            e.append(f"{where}: default length {len(v)} outside the schema's length bounds")
        if "pattern" in p and not re.fullmatch(p["pattern"], v):
            e.append(f"{where}: default {v[:60]!r} does not match {p['pattern']}")
    return e


def direct_validate(ctx, root, names):
    """Block variables agree with params.schema.json (same ids, same defaults), each default meets the schema's own
    constraints, and the brand regions exist."""
    errs = []
    for n in names:
        t = (root / n / "block.html").read_text()
        vs = block_vars(t)
        try:
            props = json.loads((root / n / "params.schema.json").read_text()).get("properties", {})
        except (OSError, ValueError):
            errs.append(f"{n}: params.schema.json unreadable")
            continue
        if vs is None:
            errs.append(f"{n}: data-composition-variables unreadable")
            continue
        if {v.get("id") for v in vs} != set(props):
            errs.append(f"{n}: variable ids {sorted(str(v.get('id')) for v in vs)} != schema properties {sorted(props)}")
        for v in vs:
            if props.get(v.get("id"), {}).get("default") != v.get("default"):
                errs.append(f"{n}: default of {v.get('id')} differs between block.html and the schema")
            if v.get("id") in props and "default" in v:
                errs += value_errs(f"{n}.{v.get('id')} (block.html)", props[v["id"]], v["default"])
        for k, prop in props.items():
            if isinstance(prop, dict) and "default" in prop:
                errs += value_errs(f"{n}.{k} (schema)", prop, prop["default"])
            elif isinstance(prop, dict):
                errs += step_errs(f"{n}.{k} (schema)", prop)   # no default to judge, but the keyword itself is still checked
        for tag in ("brand", "brand-js"):
            if f"/*{tag}:begin*/" not in t or f"/*{tag}:end*/" not in t:
                errs.append(f"{n}: no {tag} region")
    return errs


def direct_copy(ctx, root, names):
    """The copy rules (05-brand/claims.md json block) applied to every variable default of every block, read here."""
    claims = ctx.text("05-brand/claims.md")
    m = re.search(r"```json\n(.*?)```", claims, re.S)
    try:
        spec = json.loads(m.group(1)) if m else None
    except ValueError:
        spec = None
    if not spec or not spec.get("banned_phrases"):
        return ["05-brand/claims.md has no readable json spec"]
    errs = []
    for n in names:
        for v in block_vars((root / n / "block.html").read_text()) or []:
            d = str(v.get("default", ""))
            for ph in spec["banned_phrases"]:
                if re.search(rf"(?<![a-z]){re.escape(ph)}(?![a-z])", d.lower()):
                    errs.append(f"{n}.{v.get('id')}: banned phrase {ph!r}")
            for pat in list(spec.get("banned_patterns", [])) + list(spec.get("price_patterns", [])):
                if re.search(pat, d, re.I):
                    errs.append(f"{n}.{v.get('id')}: banned pattern {pat}")
            if v.get("id") == "hook" and len(d.split()) > 7:
                errs.append(f"{n}: hook default over 7 words")
    return errs


def direct_tokens(root, names, brand):
    """Brand regions hold exactly brand.json's colour tokens (CSS custom properties and the BRAND object), compared here without running sync."""
    errs = []
    colors = brand.get("color") or {}
    for n in names:
        t = (root / n / "block.html").read_text()
        css = re.search(r"/\*brand:begin\*/(.*?)/\*brand:end\*/", t, re.S)
        js = re.search(r"/\*brand-js:begin\*/(.*?)/\*brand-js:end\*/", t, re.S)
        if not css or not js:
            errs.append(f"{n}: brand regions missing")
            continue
        for k, val in colors.items():
            if f"--{k.replace('_', '-')}:{val};" not in css.group(1):
                errs.append(f"{n}: --{k.replace('_', '-')} is not {val}")
        m = re.search(r"const BRAND = (\{.*?\});\n", js.group(1) + "\n", re.S)
        try:
            bj = json.loads(m.group(1)) if m else {}
        except ValueError:
            bj = {}
        if bj.get("color") != colors or bj.get("brand_version") != brand.get("brand_version"):
            errs.append(f"{n}: BRAND object colour or version differs from brand.json")
        if brand.get("name_approved") is not True and (bj.get("name") or bj.get("product_name")):
            errs.append(f"{n}: a withheld name is embedded")
    return errs


def psnr(ctx, a, b):
    c = ctx.sh(["ffmpeg", "-xerror", "-nostats", "-hide_banner", "-i", str(a), "-i", str(b), "-lavfi", "psnr", "-f", "null", "-"], timeout=60, cache=False)
    m = re.search(r"average:(inf|[\d.]+)", c.out)
    if not c.ok or not m:
        return None
    return float("inf") if m.group(1) == "inf" else float(m.group(1))


PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"


def snapshot_frames(cmd, times, out, fps=FPS):
    """The PNGs of one `hyperframes snapshot --json` run, in the order requested, or None. The CLI's own `frames` list is read by
    index (frame i is request i, whatever the file names say): the run must have succeeded and printed {"ok": true, "frames": [...]},
    with one frame per request, each reported time within half a frame of its request, each a distinct existing file inside `out`."""
    if not cmd.ok:
        return None
    try:
        doc = cmd.json()
        frames = doc.get("frames") if isinstance(doc, dict) and doc.get("ok") is True else None
        if not isinstance(frames, list) or len(frames) != len(times):
            return None
        root, picked, seen = out.resolve(), [], set()
        for t, fr in zip(times, frames):
            ft = fr.get("time") if isinstance(fr, dict) else None
            path = fr.get("path") if isinstance(fr, dict) else None
            if not number(t) or not number(ft) or abs(exact(ft) - exact(t)) > exact(0.5 / fps) + exact(1e-9):
                return None
            if not isinstance(path, str) or not path or path in picked:
                return None
            f = Path(path).resolve()
            if f in seen or not f.is_file() or not f.is_relative_to(root) or f.read_bytes()[:8] != PNG_SIGNATURE:
                return None   # a path alias of a frame already taken, or not a PNG
            seen.add(f)
            picked.append(path)
        return [Path(p) for p in picked]
    except (ValueError, OSError, RuntimeError, OverflowError):
        return None


def snap_pair(ctx, mb_root, brand_path, name, work, tag, vars_at, extra=()):
    """Stage one block from `mb_root` (scratch copy) and snapshot it with hyperframes directly; returns the PNGs in request order or None.
    extra: more `mb stage` arguments (e.g. --variant tall). Nothing is snapshotted when the stage failed."""
    stage = work / f"stage-{tag}"
    c = scratch_sh(ctx, work, [str(ctx.path(MB)), "stage", "--root", str(mb_root), "--stage", str(stage), "--brand", brand_path, "--only", name, *extra], timeout=120)
    if not c.ok:
        return None
    out = work / f"snap-{tag}-{name}"
    ts = ",".join(str(t) for t in vars_at)
    r = scratch_sh(ctx, work, ["npx", "--yes", HF, "snapshot", str(stage / name), "--at", ts, "--no-end", "-o", str(out), "--json"], timeout=300)
    return snapshot_frames(r, list(vars_at), out)


def direct_rebrand(ctx, root, names, brand):
    """Sync from two scratch brand inputs, then compare changed, baseline, control and saved frames."""
    work = checklib.tempdir("d7-rebrand-")
    fails, note = [], []
    try:
        base, chg = work / "base" / "motion", work / "chg" / "motion"
        ign = shutil.ignore_patterns("frame-*.png", "tall-*.png", "demo*.mp4", "contact-sheet.png", "_reports", "_tests", "__pycache__")
        shutil.copytree(root, base, symlinks=False, ignore=ign)
        shutil.copytree(root, chg, symlinks=False, ignore=ign)
        old = str((brand.get("color") or {}).get("accent", "")).lower()
        new = "#ff6a00" if old != "#ff6a00" else "#00c2ff"
        brand_path = scratch_brand(ctx, work / "base")
        changed_path = scratch_brand(ctx, work / "chg")
        changed = json.loads(Path(changed_path).read_text())
        changed.setdefault("color", {})["accent"] = new
        Path(changed_path).write_text(json.dumps(changed))
        for copy, bp in ((base, brand_path), (chg, changed_path)):
            c = scratch_sh(ctx, work, [str(ctx.path(MB)), "sync", "--root", str(copy), "--brand", bp], timeout=120)
            if not c.ok:
                fails.append("scratch brand synchronization failed")
        res = {}

        def one(n):
            dur = float(re.search(r'data-mb-duration="([\d.]+)"', (root / n / "block.html").read_text()).group(1))
            at = [round(dur * p / 100, 3) for p in (0, 25, 50, 75)] + [round(dur - 1 / 30, 3)]
            a = snap_pair(ctx, base, brand_path, n, work, "a", at)
            b = snap_pair(ctx, chg, changed_path, n, work, "b", at)
            c = snap_pair(ctx, base, brand_path, n, work, "c", at)
            v = ("--variant", TALL[n][0]) if n in TALL else None
            t = snap_pair(ctx, base, brand_path, n, work, "t", at, v) if v else None
            tb = snap_pair(ctx, chg, changed_path, n, work, "tb", at, v) if v else None   # the variant with the accent changed
            tc = snap_pair(ctx, base, brand_path, n, work, "tc", at, v) if v else None    # its control
            return n, a, b, c, (t, tb, tc)

        with ThreadPoolExecutor(4) as ex:
            for n, a, b, c, t in ex.map(one, names):
                res[n] = (a, b, c, t)
        for n in names:
            a, b, c, tv = res[n]
            if n in TALL:   # the tall variant gets the whole rebrand comparison too: changed, control, and its saved frames
                t, tb, tc = tv
                if not (t and tb and tc):
                    fails.append(f"{n}: the {TALL[n][0]} variant render failed")
                else:
                    tchg, tctl = [psnr(ctx, x, y) for x, y in zip(t, tb)], [psnr(ctx, x, y) for x, y in zip(t, tc)]
                    if None in tchg or None in tctl:
                        fails.append(f"{n}: a {TALL[n][0]} variant frame compare failed")
                    else:
                        if not any(tchg[i] < 60 for i in (2, 4)):
                            fails.append(f"{n}: changing the accent changed no {TALL[n][0]} variant frame (psnr {tchg})")
                        if not all(x == float("inf") for x in tctl):
                            fails.append(f"{n}: the {TALL[n][0]} variant control render differs from its baseline (psnr {tctl})")
                    for pct, fresh in zip((0, 25, 50, 75, 100), t):
                        saved = root / n / f"{TALL[n][2]}-{pct:03d}.png"
                        sp = psnr(ctx, saved, fresh) if saved.is_file() else None
                        if sp is None or sp < 60:
                            note.append(f"{n}: saved {saved.name} differs from a fresh {TALL[n][0]} render (psnr {sp})")
            if not (a and b and c):
                fails.append(f"{n}: a render failed")
                continue
            chg_db = [psnr(ctx, x, y) for x, y in zip(a, b)]
            ctl_db = [psnr(ctx, x, y) for x, y in zip(a, c)]
            if None in chg_db or None in ctl_db:
                fails.append(f"{n}: a frame compare failed")
                continue
            if not any(chg_db[i] < 60 for i in (2, 4)):
                fails.append(f"{n}: changing the accent changed no frame (psnr {chg_db})")
            if not all(x == float("inf") for x in ctl_db):
                fails.append(f"{n}: the control render differs from the baseline (psnr {ctl_db})")
            for pct, fresh in zip((0, 25, 50, 75, 100), a):
                saved = root / n / f"frame-{pct:03d}.png"
                sp = psnr(ctx, saved, fresh) if saved.is_file() else None
                if sp is None or sp < 60:
                    note.append(f"{n}: saved {saved.name} differs from a fresh render (psnr {sp})")
    finally:
        checklib.rmtree(work)
    return fails + note


def number(x):
    return isinstance(x, (int, float)) and not isinstance(x, bool) and math.isfinite(x)


def tokens(text):
    return [w.lstrip("0") or "0" if w.isdigit() else w for w in re.findall(r"[a-z]+|\d+", str(text).lower())]


def ocr_groups(name, vals, span, brand, patched=True):
    """Displayed fields only; caption chunks each get their own visibility samples."""
    fields = {"checklist-reveal": ("title", "items"), "counter": ("value", "label"), "day-label": ("day",),
              "end-question": ("question", "tomorrow"), "hook-title": ("hook",), "lower-third": ("label", "line"),
              "quote-card": ("quote", "by"), "screen-frame-zoom": ("tag", "caption"),
              "split-compare": ("top_label", "top_text", "bottom_label", "bottom_text"), "timeline": ("title", "steps")}
    if name != "word-caption":
        text = " ".join(str(vals[k]) for k in fields.get(name, ()) if vals.get(k) is not None)
        if name == "day-label":
            text = f"Day {max(1, min(vals['total'], round(vals['day'])))}"
        if name == "name-reveal":
            text = str(brand.get("name")) if brand.get("name_approved") and brand.get("name") else "No name yet"
        return [(text, [span * f for f in (.3, .5, .7, .9)])] if tokens(text) else []
    try:
        cues = json.loads(vals["cues"]) if isinstance(vals["cues"], str) else vals["cues"]
        if not isinstance(cues, list) or not cues or any(not isinstance(c, dict) or not isinstance(c.get("w"), str)
                or not number(c.get("s")) or not number(c.get("e")) or not 0 <= c["s"] < c["e"] <= span for c in cues):
            return []
        if any(a["s"] > b["s"] for a, b in zip(cues, cues[1:])):
            return []
        marked, chunks, cur = any(c.get("b") is True for c in cues), [], []
        for i, c in enumerate(cues):
            cur.append(c)
            nxt = cues[i + 1] if i + 1 < len(cues) else None
            if nxt is None or (nxt.get("b") is True if marked else len(cur) >= 4 or re.search(r"[.!?]$", c["w"]) or nxt["s"] - c["e"] > .35):
                chunks.append(cur)
                cur = []
        groups, prev_end = [], 0
        for i, ch in enumerate(chunks):
            t0, t1 = max(0, ch[0]["s"] - .06, prev_end if patched else 0), ch[-1]["e"]
            if t1 <= t0:
                return []
            # Use the settled end of this chunk, never four points spread over the whole caption track.
            groups.append((" ".join(c["w"] for c in ch), [t0 + (t1 - t0) * f for f in (.8, .85, .9, .95)]))
            if i + 1 < len(chunks):
                ed = min(.45, max(.1, t1 - t0))
                prev_end = max(t1, chunks[i + 1][0]["s"] - .2, t0 + ed if patched else 0) + .14
        return groups
    except (ValueError, TypeError, KeyError):
        return []


class Slots(HTMLParser):
    def __init__(self, text):
        super().__init__()
        self.slots = []
        self.feed(text)

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if "data-composition-src" in a:
            self.slots.append(a)


def caption_patch(text):
    """The build's supported no-overlap adjustment, applied to installed source, not trusted composition bytes."""
    for old, new in (
        ("chunks.forEach((ch, ci) => {", "let prevEnd = 0;\nchunks.forEach((ch, ci) => {"),
        ("const t0 = Math.max(0, ch[0].s - GAP);", "const t0 = Math.max(0, ch[0].s - GAP, prevEnd);"),
        ('MB.focus(tl, el, t0, { y: 24, blur: 3, d: 0.45, from: ci === 0 ? 0.9 : 0 });',
         'const ed = Math.min(0.45, Math.max(0.1, t1 - t0)); MB.focus(tl, el, t0, { y: 24, blur: 3, d: ed, from: ci === 0 ? 0.9 : 0 });'),
        ('if (nextStart !== null) tl.to(el, { opacity: 0, y: -12, duration: 0.14, ease: BRAND.motion.ease_exit /*exit*/ }, Math.max(t1, nextStart - 0.14));',
         'if (nextStart !== null) { const exitAt = Math.max(t1, nextStart - 0.14, t0 + ed); tl.to(el, { opacity: 0, y: -12, duration: 0.14, ease: BRAND.motion.ease_exit /*exit*/ }, exitAt); prevEnd = exitAt + 0.14; }')):
        if text.count(old) != 1:
            return None
        text = text.replace(old, new)
    return text


def block_sources(ctx, v, rows):
    """Bind each record to retained project bytes, its mounted variables/times and installed source."""
    lane = [] if ctx.O.name == "acceptance-01" else [ctx.O.name]
    project = ctx.path(daylib.rel(v, "hf"))
    if not project.is_dir():
        project = ctx.path(Path("assets/renders").joinpath(*lane, "day-01", v, "hf"))
    slots, records, bad = Slots(ctx.text(project / "index.html")).slots, [], []
    if not rows or len(slots) != len(rows):
        bad.append("retained HyperFrames project must mount exactly the recorded compositions")
    for b in rows:
        name, rel = b.get("block"), b.get("composition", "")
        if name not in EXPECT or not isinstance(rel, str) or not re.fullmatch(r"compositions/[a-z0-9-]+\.html", rel):
            bad.append(f"{name}: missing or invalid composition path")
            continue
        comp = project / rel
        matches = [s for s in slots if s["data-composition-src"] == rel]
        if not comp.resolve().is_relative_to(project.resolve()) or not comp.is_file() or len(matches) != 1 or ctx.sha(comp) != b.get("composition_sha256"):
            bad.append(f"{name}: composition bytes/hash or unique host slot missing")
            continue
        try:
            slot = matches[0]
            start, span = float(slot["data-start"]), float(slot["data-duration"])
            if not number(span) or span <= 0 or abs(start - b["start_s"]) > .001 or abs(start + span - b["end_s"]) > .001:
                raise ValueError("host timing differs from blocks.json")
            if not re.fullmatch(r"[a-z0-9-]+", slot.get("id", "")):
                raise ValueError("missing safe unique slot id")
            text = ctx.text(f"{M}/{name}/block.html")
            defaults = {x["id"]: x.get("default") for x in block_vars(text)}
            vals, overrides = json.loads(slot.get("data-variable-values", "{}")), b.get("vars", {})
            if not isinstance(vals, dict) or not isinstance(overrides, dict) or not set(vals) <= set(defaults) or any(vals.get(k, defaults.get(k)) != x for k, x in overrides.items()):
                raise ValueError("host variables disagree with record or schema")
            cid = slot["data-composition-id"]
            if not re.fullmatch(rf"mb-{re.escape(name)}(?:-\d+)?", cid):
                raise ValueError("composition id differs from installed block")
            expected = re.sub(r'(<div id="stage" class="stage clip" data-start="0" data-duration=")[\d.]+(")',
                              lambda m: m[1] + f"{span:g}" + m[2], text, count=1)
            expected = expected.replace(f'"mb-{name}"', f'"{cid}"')
            actual = ctx.text(comp)
            if "/*brand:end*/\n#root{background:transparent}" in actual:
                expected = expected.replace("/*brand:end*/", "/*brand:end*/\n#root{background:transparent}", 1)
            patched = name == "word-caption" and actual != expected and actual == caption_patch(expected)
            if actual != expected and not patched:
                raise ValueError("composition is not derived from the installed block")
            records.append({**b, "slot": slot, "values": {**defaults, **vals}, "patched": patched,
                            "host_sha256": ctx.sha(project / "index.html")})
        except (ValueError, TypeError, KeyError) as exc:
            bad.append(f"{name}: {exc}")
    if len({b["slot"]["id"] for b in records}) != len(records):
        bad.append("duplicate slot ids")
    return project, records, bad


def snap_project(ctx, project, work, tag, times):
    out = work / tag
    c = scratch_sh(ctx, work, ["npx", "--yes", HF, "snapshot", str(project), "--at", ",".join(map(str, times)),
                              "--no-end", "-o", str(out), "--json"], timeout=300)
    return snapshot_frames(c, list(times), out)


def masked_close(a, b, mask):
    from PIL import ImageChops, ImageStat
    if a.size != b.size or a.size != mask.size:
        return False
    rms = ImageStat.Stat(ImageChops.difference(a.convert("RGB"), b.convert("RGB")), mask).rms
    return sum(x * x for x in rms) / 3 <= 255 ** 2 / 10 ** 3  # >=30 dB, allowing video compression


def visual_match(reference, omitted, actual):
    """Score only pixels contributed by this block; identical OCR on another shape cannot substitute."""
    from PIL import ImageChops, ImageStat
    if reference.size != omitted.size or reference.size != actual.size:
        return False, None
    diff = ImageChops.difference(reference.convert("RGB"), omitted.convert("RGB"))
    r, g, b = diff.split()
    mask = ImageChops.lighter(ImageChops.lighter(r, g), b).point(lambda x: 255 if x > 12 else 0)
    if mask.histogram()[255] < 32:
        return False, mask
    error = ImageStat.Stat(ImageChops.difference(reference.convert("RGB"), actual.convert("RGB")), mask).rms
    control = ImageStat.Stat(diff, mask).rms
    return masked_close(reference, actual, mask) and sum(x * x for x in error) <= .7 ** 2 * sum(x * x for x in control), mask


def final_visual(ctx, v, final, project, records, dur, fps):
    from PIL import Image, ImageChops
    work, bad = checklib.tempdir("d7-final-"), []
    try:
        copy = work / "hf"
        shutil.copytree(project, copy, symlinks=False)
        if any(ctx.sha(copy / b["composition"]) != b["composition_sha256"] or
               ctx.sha(copy / "index.html") != b["host_sha256"] for b in records):
            return ["project changed while staging visual evidence"]
        original = (copy / "index.html").read_text()
        brand = ctx.json("05-brand/brand.json", {}) or {}

        def frame_time(t):
            return round(min(round(t * fps), math.ceil(dur * fps) - 1) / fps, 6)

        for i, b in enumerate(records):
            span, start = b["end_s"] - b["start_s"], b["start_s"]
            groups = ocr_groups(b["block"], b["values"], span, brand, b["patched"])
            if not groups:
                bad.append(f"{b['block']}: no readable displayed fields or caption schedule")
                continue
            inside = [start + t for _, ts in groups for t in ts]
            inside += [start + min(span * f, t) for f, t in ((.1, .05), (.2, .15), (.4, .4))]
            outside = [t for t in (start - .1, b["end_s"] + .1) if 0 <= t < dur]
            times = sorted({frame_time(t) for t in inside + outside if 0 <= t < dur})
            (copy / "index.html").write_text(original)
            baseline = snap_project(ctx, copy, work, f"base-{i}", times)
            (copy / "index.html").write_text(original + f'<style>#{b["slot"]["id"]}{{visibility:hidden!important}}</style>')
            omitted = snap_project(ctx, copy, work, f"omit-{i}", times)
            if not baseline or not omitted:
                bad.append(f"{b['block']}: fresh reference/control render failed")
                continue
            union, actuals, visible = None, {}, 0
            for t, ref, ctl in zip(times, baseline, omitted):
                f = work / f"final-{i}-{t}.png"
                c = scratch_sh(ctx, work, ["ffmpeg", "-v", "error", "-y", "-ss", str(t), "-i", str(ctx.path(final)), "-frames:v", "1", str(f)], timeout=60)
                if not c.ok or not f.is_file():
                    bad.append(f"{b['block']}: final frame extraction failed")
                    continue
                with Image.open(ref) as r, Image.open(ctl) as o, Image.open(f) as a:
                    actuals[t] = f
                    if start <= t < b["end_s"]:
                        ok, mask = visual_match(r, o, a)
                        contributes = mask is not None and mask.histogram()[255] >= 32
                        if mask is None or contributes and not ok:
                            bad.append(f"{b['block']}: appearance/timing mismatch at {t:.3f}s")
                        visible += contributes
                        if contributes:
                            union = mask if union is None else ImageChops.lighter(union, mask)
            if not visible:
                bad.append(f"{b['block']}: no independent visible contribution")
            for t, ref in zip(times, baseline):
                if union is not None and t in actuals:
                    with Image.open(ref) as r, Image.open(actuals[t]) as a:
                        if not masked_close(r, a, union):
                            bad.append(f"{b['block']}: timing control mismatch at {t:.3f}s")
            for text, ts in groups:
                expected, reads = set(tokens(text)), []
                for local in ts:
                    t = frame_time(start + local)
                    f = actuals.get(t)
                    c = scratch_sh(ctx, work, ["tesseract", str(f), "-", "--psm", "11"], timeout=60) if f else None
                    reads.append(set(tokens(c.stdout if c.stdout is not None else c.out)) if c and c.ok else None)
                shown = [w for w in expected if sum(x is not None and w in x for x in reads) * 2 >= len(reads)]
                if not expected or None in reads or len(shown) * 3 < len(expected) * 2:
                    bad.append(f"{b['block']}: displayed words missing in their scheduled window")
    finally:
        checklib.rmtree(work)
    return bad


def final_blocks_parts(ctx, v, names):
    bl, rj = ctx.json(daylib.rel(v, "blocks.json"), {}) or {}, ctx.json(daylib.rel(v, "render.json"), {}) or {}
    final = daylib.rel(v, "final-9x16.mp4")
    pr, fsha = checklib.probe(ctx, final) or {}, ctx.sha(final)
    dur = float((pr.get("format") or {}).get("duration", 0) or 0)
    raw = bl.get("blocks", [])
    rows = [b for b in raw if isinstance(b, dict)] if isinstance(raw, list) else []
    parts = [(f"{v} blocks.json and render.json are bound to this final", bool(fsha) and bool(rows) and bl.get("final_sha256") == fsha == rj.get("final_sha256"), "final file digest compared to both records")]
    project, records, bad = block_sources(ctx, v, rows)
    distinct = {b.get("block") for b in rows if isinstance(b.get("block"), str)}
    tpl_bad = [b.get("block") for b in rows if b.get("block") not in names or b.get("template_sha256") != ctx.sha(f"{M}/{b.get('block')}/block.html")]
    parts.append((f"{v} at least six installed blocks; template and composition bytes and mounted parameters verified",
                  len(distinct) >= 6 and not tpl_bad and not bad and len(rows) == len(raw), f"template mismatches {tpl_bad}; source errors {bad[:4]}"))
    fps, recorded_fps = checklib.fps(checklib.video_stream(pr)), bl.get("fps")
    ranges = number(fps) and fps > 0 and number(recorded_fps) and recorded_fps > 0 and math.isclose(recorded_fps, fps, rel_tol=1e-6, abs_tol=1e-6) and number(dur) and dur > 0 and bool(rows) and all(
        all(number(b.get(k)) for k in ("start_s", "end_s", "start_frame", "end_frame")) and
        all(b[k] == int(b[k]) for k in ("start_frame", "end_frame")) and
        0 <= b["start_frame"] < b["end_frame"] <= math.ceil(dur * fps) and
        0 <= b["start_s"] < b["end_s"] <= dur + .1 and abs(b["start_frame"] - b["start_s"] * fps) <= 1 and
        abs(b["end_frame"] - b["end_s"] * fps) <= 1 for b in rows)
    parts.append((f"{v} every block lies inside the probed duration and frame numbers match seconds and probed FPS", bool(ranges),
                  f"duration {dur:.2f}s; probed FPS {fps}; recorded FPS {recorded_fps}"))
    errors = final_visual(ctx, v, final, project, records, dur, fps) if ranges and not bad and not tpl_bad else ["source or timing evidence invalid"]
    parts.append((f"{v} each block's fresh rendered appearance, timing and scheduled displayed text match the final; per-block omission controls include persistent blocks",
                  bool(rows) and not errors, "; ".join(errors[:6])))
    return parts


def day_versions_part(ctx):
    versions = daylib.versions(ctx)
    return "Day 1 has both required versions v1 and v2", {"v1", "v2"} <= set(versions), f"found {versions}"


def motion_panel_part(ctx, root, names):
    """Rebuild the three entrance sheets from current sources before authenticating their panel."""
    from PIL import Image
    label = "blind vision panel (motion block stills pack): every judge 4.4+ mean, every dimension 4.0+, candidate above comparison and slop controls, three families"
    if names != EXPECT:
        return label, False, "the stills pack requires all twelve blocks"
    work = checklib.tempdir("d7-panel-")
    bad = []
    try:
        copy = work / "motion"
        shutil.copytree(root, copy, symlinks=False, ignore=shutil.ignore_patterns("frame-*.png", "tall-*.png", "demo*.mp4", "_reports", "_tests", "__pycache__"))
        brand_path = scratch_brand(ctx, work)

        def one(n):
            return n, snap_pair(ctx, copy, brand_path, n, work, "panel", PANEL_AT[n])

        with ThreadPoolExecutor(4) as ex:
            renders = dict(ex.map(one, names))
        pack = root / "_reports" / "judge-pack"
        sheets = [f"sheet-{i}.png" for i in (1, 2, 3)]
        if not pack.is_dir() or sorted(p.name for p in pack.iterdir()) != sheets:
            bad.append("judged candidate must contain exactly three complete sheets")
        for i in range(3):
            sheet = Image.new("RGB", (1274, 1794), (30, 30, 30))
            for row, n in enumerate(names[i * 4:(i + 1) * 4]):
                if not renders[n] or len(renders[n]) != 5:
                    bad.append(f"{n}: fresh panel frames missing")
                    continue
                for col, frame in enumerate(renders[n]):
                    with Image.open(frame) as im:
                        if im.size != (1080, 1920):
                            bad.append(f"{n}: fresh panel frame is not 1080x1920")
                        sheet.paste(im.convert("RGB").resize((250, 444), Image.Resampling.LANCZOS), (col * 256, row * 450))
            fresh = work / sheets[i]
            sheet.save(fresh)
            if psnr(ctx, pack / sheets[i], fresh) != float("inf"):
                bad.append(f"{sheets[i]} differs from the current twelve blocks' fresh entrance stills")
    finally:
        checklib.rmtree(work)
    if bad:
        return label, False, "; ".join(bad[:4])
    return checklib.panel_part(ctx, "motion", label, examples=[f"{M}/_reports/judge-pack"])


class MotionHTML(HTMLParser):
    """Only executable scripts and styles; the shared glow must be an empty, non-semantic div."""
    def __init__(self, text):
        super().__init__()
        self.scripts, self.styles, self.seams, self.stack = [], [], [], []
        self.mode = None
        self.feed(text)

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        for node in self.stack:
            node["content"] = True
        node = {"tag": tag, "attrs": a, "content": False}
        if a.get("id") == "seam":
            self.seams.append(node)
        if tag not in {"area", "base", "br", "col", "embed", "hr", "img", "input", "link", "meta", "param", "source", "track", "wbr"}:
            self.stack.append(node)
        if a.get("style"):
            self.styles.append((None, a["style"]))
        self.scripts.extend(v for k, v in attrs if k.startswith("on") and v)
        if tag == "script":
            self.mode = "script" if (a.get("type") or "").strip().lower() in {
                "", "module", "text/javascript", "application/javascript", "text/ecmascript", "application/ecmascript"} else "data"
            if self.mode == "script":
                self.scripts.append("")
        elif tag == "style":
            self.mode = "style"
            self.styles.append(("sheet", ""))

    def handle_endtag(self, tag):
        for i in range(len(self.stack) - 1, -1, -1):
            if self.stack[i]["tag"] == tag:
                del self.stack[i:]
                break
        if tag in {"script", "style"}:
            self.mode = None

    def handle_data(self, data):
        if self.mode == "script":
            self.scripts[-1] += data
        elif self.mode == "style":
            kind, text = self.styles[-1]
            self.styles[-1] = (kind, text + data)
        elif data.strip():
            for node in self.stack:
                node["content"] = True

    def decorative(self):
        if len(self.seams) != 1:
            return False
        node, a = self.seams[0], self.seams[0]["attrs"]
        return node["tag"] == "div" and not node["content"] and "seam" in a.get("class", "").split() and not any(
            k in {"role", "title", "tabindex", "contenteditable"} or k.startswith("on") or
            k.startswith("aria-") and (k != "aria-hidden" or v != "true") for k, v in a.items()) and not any(
                re.search(r"(?:#seam|\.seam)[^{}]*::?(?:before|after)\s*\{[^{}]*\bcontent\s*:", css, re.I)
                for kind, css in self.styles if kind == "sheet")


MOTION_JS = r'''
const fs = require('fs'), acorn = require('internal/deps/acorn/acorn/dist/acorn');
const input = JSON.parse(fs.readFileSync(process.argv[1], 'utf8')), bad = [], styles = [];
const children = n => Object.values(n).flatMap(v => Array.isArray(v) ? v : [v]).filter(v => v && typeof v.type === 'string');
const name = n => n?.type === 'Identifier' ? n.name : n?.type === 'Literal' ? n.value : null;
const key = n => n.computed ? name(n.property?.type === 'Literal' ? n.property : null) : name(n.property);
const linear = v => typeof v === 'string' && /^(?:none|linear(?:\.\w+)?|power0[\w.]*)$/i.test(v.trim());
const sharedDefs = new Map(), parents = new WeakMap(), sourceOf = new WeakMap();
const owner = n => { for (n = parents.get(n); n; n = parents.get(n)) if (/^(?:Function|ArrowFunction)/.test(n.type)) return n; };
const sources = input.scripts.map(code => {
  const comments = [], defs = new Map(), assigned = new Set(), assignments = [], calls = [], bindings = [];
  const tree = acorn.parse(code, {ecmaVersion:'latest', sourceType:'module', allowReturnOutsideFunction:true, onComment:comments});
  function collect(n) {
    if (n.type === 'VariableDeclarator' && n.id.type === 'Identifier') defs.set(n.id.name,defs.has(n.id.name) ? null : n.init);
    if (n.type === 'FunctionDeclaration') defs.set(n.id.name,defs.has(n.id.name) ? null : n);
    if (n.type === 'AssignmentExpression' && n.left.type === 'Identifier') { defs.set(n.left.name,null); assigned.add(n.left.name); bindings.push(n); }
    if (n.type === 'AssignmentExpression' && n.left.type === 'MemberExpression') assignments.push(n);
    if (n.type === 'CallExpression') calls.push(n);
    children(n).forEach(c => { parents.set(c,n); collect(c); });
  }
  collect(tree);
  const definition = id => defs.has(id) ? defs.get(id) : sharedDefs.get(id);
  function resolve(n, seen = new Set()) {
    if (!n || seen.has(n)) return null;
    seen = new Set(seen); seen.add(n);
    if (n.type === 'Identifier') return resolve(definition(n.name),seen);
    if (n.type === 'MemberExpression') {
      const object = resolve(n.object,seen);
      if (object?.type === 'ObjectExpression') return resolve(object.properties.find(p =>
        p.type === 'Property' && (p.computed ? p.key.value : name(p.key)) === key(n))?.value,seen);
      return null;
    }
    if (n.type === 'CallExpression') {
      const fn = resolve(n.callee,seen);
      if (fn && /^(?:Function|ArrowFunction)/.test(fn.type)) return resolve(fn.body.type === 'BlockStatement' ?
        fn.body.body.find(s => s.type === 'ReturnStatement')?.argument : fn.body,seen);
      return null;
    }
    return n;
  }
  function target(n, env = new Map(), seen = new Set()) {
    if (!n || seen.has(n)) return null;
    seen = new Set(seen); seen.add(n);
    if (n.type === 'Identifier') {
      if (assigned.has(n.name)) return null;
      for (let scope = parents.get(n); scope; scope = parents.get(scope)) {
        if (scope.type === 'BlockStatement') {
          const local = scope.body.filter(s => s.type === 'VariableDeclaration').flatMap(s => s.declarations)
            .find(d => d.id.type === 'Identifier' && d.id.name === n.name);
          if (local) return target(local.init,env,seen);
        }
        if (/^(?:Function|ArrowFunction)/.test(scope.type) && scope.params.some(p => p.name === n.name)) return env.get(n.name) || null;
      }
      return env.has(n.name) ? env.get(n.name) : target(definition(n.name),env,seen);
    }
    if (n.type === 'CallExpression' && n.callee.type === 'MemberExpression' && key(n.callee) === 'createElement' && n.callee.object.name === 'document') return '@new';
    if (n.type === 'CallExpression' && n.callee.type === 'MemberExpression' && ['querySelector','getElementById'].includes(key(n.callee))) {
      if (target(n.callee.object,env,seen) === '@new') return '@new';
      const value = n.arguments[0]?.value;
      return typeof value === 'string' ? (key(n.callee) === 'getElementById' ? '#' + value : value) : null;
    }
    return null;
  }
  function mutates(n, env = new Map(), seen = new Set()) {
    if (!n || seen.has(n) || /^(?:Function|ArrowFunction)/.test(n.type)) return;
    seen = new Set(seen); seen.add(n);
    const unsafe = selector => selector !== '@new' && (!selector || !/^#[\w-]+$/.test(selector) || selector === '#seam');
    function invoke(fn, args) {
      if (!fn || !/^(?:Function|ArrowFunction)/.test(fn.type) || seen.has(fn)) return;
      const bound = new Map(env), active = new Set(seen); active.add(fn);
      fn.params.forEach((p,i) => { if (p.type === 'Identifier') bound.set(p.name,target(args[i],env)); });
      mutates(fn.body,bound,active);
    }
    if (n.type === 'AssignmentExpression' && n.left.type === 'MemberExpression' && ['textContent','innerHTML','innerText','outerHTML'].includes(key(n.left))) {
      if (unsafe(target(n.left.object,env))) input.decorative = false;
    }
    if (n.type === 'AssignmentExpression' && n.left.type === 'MemberExpression') {
      if (key(n.left) === 'id' && (typeof n.right.value !== 'string' || n.right.value === 'seam')) input.decorative = false;
      if (/^on/.test(key(n.left) || '')) invoke(resolve(n.right),[]);
    }
    if (n.type === 'CallExpression') {
      if (n.callee.type === 'MemberExpression') {
        const method = key(n.callee);
        if (['appendChild','append','prepend','replaceChildren','insertAdjacentHTML','insertAdjacentText','insertAdjacentElement',
             'insertBefore','replaceChild','replaceWith','before','after'].includes(method) && unsafe(target(n.callee.object,env))) input.decorative = false;
        if (method === 'setAttribute' && n.arguments[0]?.value === 'id' &&
            (typeof n.arguments[1]?.value !== 'string' || n.arguments[1].value === 'seam')) input.decorative = false;
      }
      invoke(resolve(n.callee),n.arguments);
      function callbacks(a, active = new Set()) {
        const value = resolve(a);
        if (!value || active.has(value)) return;
        active = new Set(active); active.add(value);
        invoke(value,[]);
        if (value.type === 'ObjectExpression') value.properties.forEach(p => callbacks(p.value,active));
        if (value.type === 'ArrayExpression') value.elements.forEach(e => callbacks(e,active));
      }
      n.arguments.forEach(a => callbacks(a));
    }
    children(n).forEach(c => mutates(c,env,seen));
  }
  return {code,comments,defs,tree,resolve,mutates,assignments,calls,bindings};
});
for (const {defs} of sources) for (const [id,value] of defs) sharedDefs.set(id,sharedDefs.has(id) ? null : value);
sources.forEach((source,i) => {
  source.index = i;
  function tag(n) { sourceOf.set(n,source); children(n).forEach(tag); }
  tag(source.tree);
});
for (const {tree,mutates} of sources) mutates(tree);
for (const {code,comments,defs,tree,resolve} of sources) {
  function literal(n, seen = new Set()) {
    if (!n || seen.has(n)) return null;
    seen = new Set(seen); seen.add(n);
    if (n.type === 'Literal') return n.value;
    if (n.type === 'Identifier') return literal(defs.get(n.name),seen);
    if (n.type === 'TemplateLiteral') {
      const values = n.expressions.map(e => literal(e,seen));
      if (values.some(v => v === null)) return null;
      return n.quasis.map((q,i) => q.value.cooked + (i < values.length ? values[i] : '')).join('');
    }
    if (n.type === 'BinaryExpression' && n.operator === '+') {
      const a = literal(n.left,seen), b = literal(n.right,seen);
      if (a !== null && b !== null) return a + b;
    }
    return null;
  }
  const marked = n => comments.some(c => c.value.includes('constant-motion') && (
    n.start <= c.start && c.end <= n.end || c.end <= n.start && !code.slice(c.end,n.start).trim() ||
    c.start >= n.end && /^[ \t]*;?[ \t]*$/.test(code.slice(n.end,c.start))));
  const css = (prop,n,ambient) => {
    if (/^(?:--|transition|animation)/i.test(prop || '') || ['transform','cssText'].includes(prop)) {
      const value = literal(n);
      if (typeof value === 'string') styles.push([prop,value,ambient]);
      else bad.push('unresolved motion style expression');
    }
  };
  const unknown = Symbol('unknown ease');
  function easing(n, seen = new Set(), writes = true) {
    if (!n || seen.has(n)) return [unknown];
    seen = new Set(seen); seen.add(n);
    if (n.type === 'Literal') return [n.value];
    if (n.type === 'ObjectExpression') return [n];
    if (n.type === 'Identifier') {
      for (let fn = parents.get(n); fn; fn = parents.get(fn)) {
        if (!/^(?:Function|ArrowFunction)/.test(fn.type)) continue;
        const i = fn.params.findIndex(p => (p.type === 'AssignmentPattern' ? p.left : p).name === n.name);
        if (i < 0) continue;
        const edits = sources.flatMap(s => s.bindings).filter(a => a.left.name === n.name && owner(a) === fn);
        const edit = edits[0], rhs = edit?.right;
        if (edits.length && (edits.length !== 1 || edit.operator !== '=' || edit.end > n.start ||
            rhs.type !== 'LogicalExpression' || rhs.operator !== '||' || rhs.left.name !== n.name ||
            rhs.right.type !== 'ObjectExpression')) return [unknown];
        const fallback = fn.params[i].right, args = sources.flatMap(s => s.calls.filter(c => s.resolve(c.callee) === fn)
          .map(c => c.arguments[i] || fallback));
        return (args.length ? args : [fallback]).flatMap(a => a ? easing(a,seen,writes) : [undefined])
          .flatMap(v => edit && v !== unknown && !v ? easing(rhs.right,seen,writes) : [v]);
      }
      return easing(defs.has(n.name) ? defs.get(n.name) : sharedDefs.get(n.name),seen,writes);
    }
    if (n.type === 'ConditionalExpression') return [...easing(n.consequent,seen,writes), ...easing(n.alternate,seen,writes)];
    if (n.type === 'LogicalExpression') return easing(n.left,seen,writes).flatMap(v => v === unknown ? [unknown] :
      (n.operator === '||' ? !v : n.operator === '??' ? v == null : !!v) ? easing(n.right,seen,writes) : [v]);
    if (n.type === 'MemberExpression') {
      const prop = key(n), obj = n.object;
      if (obj.type === 'Identifier' && /^(?:Linear|Power0)$/i.test(obj.name) && /^ease/i.test(prop || '')) return ['none'];
      if (obj.type === 'MemberExpression' && key(obj) === 'motion' && ['B','BRAND'].includes(obj.object.name) && /^ease_/.test(prop || '')) return [input.motion[prop] ?? unknown];
      return easing(obj,seen,writes).flatMap(object => {
        if (object?.type !== 'ObjectExpression' || prop === null) return [unknown];
        const values = object.properties.filter(p => p.type === 'Property' &&
          (p.computed ? literal(p.key) : name(p.key)) === prop).flatMap(p => easing(p.value,seen,writes));
        if (object.properties.some(p => p.type === 'SpreadElement' || p.computed && literal(p.key) === null)) values.push(unknown);
        if (writes) for (const source of sources) for (const node of source.assignments) {
          if (source.resolve(node.left.object) !== object && !easing(node.left.object,seen,false).includes(object)) continue;
          if (key(node.left) === null) values.push(unknown);
          if (key(node.left) === prop) {
            if (node.operator !== '=') values.push(unknown);
            values.push(...easing(node.right,seen,writes));
          }
        }
        return values.length ? values : [undefined];
      });
    }
    if (n.type === 'CallExpression') {
      const fn = resolve(n.callee);
      if (fn && /^(?:Function|ArrowFunction)/.test(fn.type)) return easing(fn.body.type === 'BlockStatement' ?
        fn.body.body.find(s => s.type === 'ReturnStatement')?.argument : fn.body,seen,writes);
    }
    const value = literal(n);
    return value === null ? [unknown] : [value];
  }
  function checkEase(values, ambient) {
    for (const value of values) {
      if (typeof value !== 'string' || !value.trim()) bad.push('unresolved tween options ease');
      else if (linear(value) && !ambient) bad.push('gsap linear ease on UI');
    }
  }
  const field = (n,prop) => ({type:'MemberExpression',object:n,computed:false,property:{type:'Identifier',name:prop}});
  const values = (n,prop) => n ? easing(field(n,prop)) : [undefined];
  function receiver(n, seen = new Set()) {
    if (!n || seen.has(n)) return [];
    seen = new Set(seen); seen.add(n);
    if (n.type === 'ConditionalExpression') return [n.consequent,n.alternate].flatMap(a => receiver(a,seen));
    if (n.type === 'LogicalExpression') return [n.left,n.right].flatMap(a => receiver(a,seen));
    if (n.type === 'Identifier') {
      const source = sourceOf.get(n);
      let definition = source?.defs.has(n.name) ? source.defs.get(n.name) : sharedDefs.get(n.name);
      for (let fn = parents.get(n); fn; fn = parents.get(fn)) {
        if (['Program','BlockStatement'].includes(fn.type)) {
          const local = fn.body.filter(s => s.type === 'VariableDeclaration').flatMap(s => s.declarations)
            .find(d => d.id.type === 'Identifier' && d.id.name === n.name);
          if (local) { definition = local.init; break; }
        }
        if (!/^(?:Function|ArrowFunction)/.test(fn.type)) continue;
        const i = fn.params.findIndex(p => (p.type === 'AssignmentPattern' ? p.left : p).name === n.name);
        if (i < 0) continue;
        const args = sources.flatMap(s => s.calls.filter(c => s.resolve(c.callee) === fn).map(c => c.arguments[i]));
        return args.length ? args.flatMap(a => receiver(a,seen)) : n.name === 'tl' ? ['gsap'] : [];
      }
      const writes = sources.flatMap(s => s.bindings.filter(a => a.left.name === n.name && owner(a) === owner(n)));
      if (writes.length) return [definition,...writes.map(a => a.right)].flatMap(a => receiver(a,seen));
      if (definition) return receiver(definition,seen);
      return ['gsap','tl'].includes(n.name) && definition === undefined ? ['gsap'] : [];
    }
    if (n.type === 'MemberExpression') {
      if (['window','globalThis'].includes(n.object.name) && key(n) === 'gsap') return ['gsap'];
      const object = resolve(n.object);
      if (object?.type === 'ObjectExpression') return object.properties.filter(p => name(p.key) === key(n))
        .flatMap(p => receiver(p.value,seen));
    }
    if (n.type === 'CallExpression' && n.callee.type === 'MemberExpression') {
      const roots = receiver(n.callee.object,seen), method = key(n.callee);
      if (method === 'timeline' && roots.includes('gsap')) return [n];
      if (['to','from','fromTo','set','add'].includes(method)) return roots.filter(r => r !== 'gsap');
    }
    if (n.type === 'CallExpression') {
      const fn = (sourceOf.get(n) || sourceOf.get(n.callee))?.resolve(n.callee);
      if (fn && /^(?:Function|ArrowFunction)/.test(fn.type)) return receiver(fn.body.type === 'BlockStatement' ?
        fn.body.body.find(s => s.type === 'ReturnStatement')?.argument : fn.body,seen);
    }
    return [];
  }
  function before(a,b) {
    const left = sourceOf.get(a), right = sourceOf.get(b);
    return left.index < right.index || left === right && a.start < b.start;
  }
  function globalEase(at) {
    let result = ['power1.out'];
    const conditional = n => {
      for (n = parents.get(n); n; n = parents.get(n))
        if (/^(?:If|Switch|For|While|DoWhile|Try|Catch|Conditional|Logical|Function|ArrowFunction)/.test(n.type)) return true;
      return false;
    };
    const calls = sources.flatMap(s => s.calls).filter(c => c.callee.type === 'MemberExpression' &&
      key(c.callee) === 'defaults' && receiver(c.callee.object).includes('gsap') && c.arguments.length);
    calls.sort((a,b) => sourceOf.get(a).index - sourceOf.get(b).index || a.start - b.start);
    for (const call of calls) {
      if (!owner(call) && !owner(at) && !before(call,at)) continue;
      const next = values(call.arguments[0],'ease').flatMap(v => v === undefined ? result : [v]);
      result = conditional(call) || owner(at) ? [...result,...next] : next;
    }
    return result;
  }
  function inherited(root,at,seen = new Set()) {
    if (root === 'gsap') return globalEase(at);
    if (root === unknown || seen.has(root)) return [unknown];
    seen = new Set(seen); seen.add(root);
    const config = root.arguments[0];
    return values(config,'defaults').flatMap(d => d === undefined ? [undefined] : d?.type === 'ObjectExpression' ?
      values(d,'ease') : [unknown]).flatMap(v => {
        if (v !== undefined) return [v];
        return values(config,'inherit').flatMap(flag => flag === unknown ? [unknown] : flag === false ? globalEase(at) :
          timelineParents(root,at).flatMap(r => inherited(r,at,seen)));
      });
  }
  function explicitParents(config,fallback) {
    return values(config,'parent').flatMap(v => v === undefined || v === null ? fallback :
      receiver(field(config,'parent')).length ? receiver(field(config,'parent')) : [unknown]);
  }
  function timelineParents(root,at) {
    const additions = sources.flatMap(s => s.calls).filter(c => c.callee.type === 'MemberExpression' &&
      key(c.callee) === 'add' && (owner(c) || owner(at) || before(c,at)) && receiver(c.arguments[0]).includes(root));
    return additions.length ? additions.flatMap(c => receiver(c.callee.object)) : explicitParents(root.arguments[0],['gsap']);
  }
  function tweenEase(call,roots,ambient) {
    const options = call.arguments[key(call.callee) === 'fromTo' ? 2 : 1];
    checkEase(values(options,'ease').flatMap(v => v !== undefined ? [v] :
      values(options,'inherit').flatMap(flag => flag === unknown ? [unknown] : flag === false ? globalEase(call) :
        explicitParents(options,roots).flatMap(root => inherited(root,call)))),ambient);
  }
  const ease = (n,ambient) => checkEase(easing(n),ambient);
  function walk(n, ambient = false, tween = false, seen = new Set()) {
    if (!n || seen.has(n)) return;
    seen = new Set(seen); seen.add(n);
    if (n.type === 'MemberExpression' && key(n) === 'animate' ||
        ['Identifier','MemberExpression'].includes(n.type) && ['Animation','KeyframeEffect'].includes(name(n) || key(n)))
      bad.push('unsupported Web Animations API');
    if (tween && ['Identifier','MemberExpression','CallExpression'].includes(n.type)) {
      const object = resolve(n);
      if (object?.type === 'ObjectExpression') walk(object,ambient,true,seen);
      else bad.push('unresolved tween options');
      return;
    }
    if (tween && n.type === 'ObjectExpression') {
      for (const source of sources) for (const node of source.assignments) {
        if (source.resolve(node.left.object) === n) {
          const prop = key(node.left);
          if (prop === null) bad.push('unresolved tween options property');
          if (prop === 'ease') {
            if (node.operator !== '=') bad.push('unresolved tween options ease');
            ease(node.right,ambient);
          }
          css(prop,node.right,ambient);
        }
      }
    }
    if (n.type === 'Property') {
      const prop = n.computed ? literal(n.key) : name(n.key);
      if (tween && prop === null) bad.push('unresolved tween options property');
      if (tween && prop === 'ease') ease(n.value,ambient);
      if (tween && prop === 'scale' && literal(n.value) === 0) bad.push('scale(0) or transition all');
      if (tween) css(prop,n.value,ambient);
      children(n).forEach(c => walk(c,ambient,tween && prop === 'css',seen));
      return;
    }
    if (n.type === 'AssignmentExpression' && n.left.type === 'MemberExpression' && n.left.object.type === 'MemberExpression' && key(n.left.object) === 'style') css(key(n.left),n.right,false);
    if (n.type === 'CallExpression') {
      const method = n.callee.type === 'MemberExpression' ? key(n.callee) : null;
      const roots = n.callee.type === 'MemberExpression' ? receiver(n.callee.object) : [];
      const isTween = roots.length > 0 && ['to','from','fromTo','set'].includes(method);
      const direct = n.arguments[0]?.type === 'Literal' || n.arguments[0]?.type === 'TemplateLiteral' && !n.arguments[0].expressions.length;
      const exempt = isTween && direct && input.decorative && literal(n.arguments[0]) === '#seam' &&
        ['tl','gsap'].includes(n.callee.object.name) && marked(n);
      if (method === 'setProperty') css(literal(n.arguments[0]),n.arguments[1],false);
      if (method === 'setAttribute' && literal(n.arguments[0]) === 'style') css('cssText',n.arguments[1],false);
      if (isTween && method !== 'set') tweenEase(n,roots,exempt);
      if (name(n.callee) === 'scale' && literal(n.arguments[0]) === 0) bad.push('scale(0) or transition all');
      walk(n.callee);
      const helper = n.callee.type === 'MemberExpression' && n.callee.object.name === 'MB';
      n.arguments.forEach((a,i) => {
        const options = isTween && (i === 1 || method === 'fromTo' && i === 2) || helper && i === 3;
        if (options && a.type === 'Identifier' && !resolve(a)) bad.push('unresolved tween options');
        walk(a,exempt,options,seen);
      });
      return;
    }
    if (/^(?:Function|ArrowFunction)/.test(n.type)) { ambient = false; tween = false; }
    children(n).forEach(c => walk(c,ambient,tween,seen));
  }
  walk(tree);
}
console.log(JSON.stringify({bad,styles,decorative:input.decorative}));
'''


def css_variables(texts):
    values = {}
    for text in texts:
        code = re.sub(r"/\*.*?\*/", "", text, flags=re.S)
        for m in re.finditer(r"(?:^|[;{])\s*(--[\w-]+)\s*:\s*([^;{}]*)", code):
            values.setdefault(m[1], set()).add(re.sub(r"\s*!important\s*$", "", m[2], flags=re.I).strip())
    return {key: next(iter(vals)) if len(vals) == 1 else None for key, vals in values.items()}


def css_value(value, variables, seen=frozenset()):
    while m := re.search(r"\bvar\s*\(", value, re.I):
        end, depth = m.end(), 1
        while end < len(value) and depth:
            depth += (value[end] == "(") - (value[end] == ")")
            end += 1
        if depth:
            return None
        key, sep, fallback = value[m.end():end - 1].partition(",")
        key = key.strip()
        if not re.fullmatch(r"--[\w-]+", key) or key in seen:
            return None
        replacement = variables.get(key, fallback if sep else None)
        if replacement is None:
            return None
        replacement = css_value(replacement, variables, seen | {key})
        if not replacement:
            return None
        if sep and key in variables:
            fallback = css_value(fallback, variables, seen | {key})
            if not fallback:
                return None
            replacement += " " + fallback  # A definition in another selector need not apply here.
        value = value[:m.start()] + replacement + value[end:]
    return value


def css_motion(text, sheet=False, decorative=False, variables=None):
    atom = r'''"(?:\\.|[^"\\])*"|'(?:\\.|[^'\\])*' '''.strip()
    # Mask string values and comments before finding declarations; generated content is copy.
    code = re.sub(atom + r"|/\*.*?\*/", lambda m: " " * len(m[0]), text, flags=re.S)
    rules = [(m[1], m[2], text[m.start():m.end()]) for m in re.finditer(r"([^{}]+)\{([^{}]*)\}", code)] if sheet else [("", code, text)]
    variables = css_variables([text]) if variables is None else variables
    bad = []
    for selector, body, raw in rules:
        markers = re.finditer(atom + r"|/\*.*?\*/", raw, re.S)
        ambient = decorative and any(m[0].startswith("/*") and "constant-motion" in m[0] for m in markers) and bool(
            re.fullmatch(r"\s*(?:#root\s+)?#seam\s*", selector))
        for declaration in body.split(";"):
            prop, sep, value = declaration.partition(":")
            prop = prop.strip().lower().replace("-", "")
            if not sep:
                continue
            if prop.startswith(("transition", "animation")):
                value = css_value(value, variables)
                if value is None:
                    bad.append("unresolved CSS motion timing")
                    continue
                if re.search(r"\blinear\b(?!-)", value, re.I) and not ambient:
                    bad.append("css linear on UI")
            if re.search(r"scale\(\s*0\s*\)", value) or prop == "transition" and re.match(r"\s*all\b", value):
                bad.append("scale(0) or transition all")
    return bad


def motion_scan(text, brand, ctx):
    html = MotionHTML(text)
    bad = []
    if not html.scripts:
        variables = css_variables([css for kind, css in html.styles])
        return [e for kind, css in html.styles for e in css_motion(css, kind == "sheet", html.decorative(), variables)]
    work = checklib.tempdir("d7-motion-")
    try:
        source = work / "source.json"
        source.write_text(json.dumps({"scripts": html.scripts, "motion": brand.get("motion") or {}, "decorative": html.decorative()}))
        c = ctx.sh(["node", "--expose-internals", "-e", MOTION_JS, str(source)], cwd=work, cache=False, timeout=30)
        if not c.ok:
            return bad + ["JavaScript motion parse failed"]
        try:
            parsed = c.json()
        except ValueError:
            return bad + ["JavaScript motion scan returned no evidence"]
        bad.extend(parsed["bad"])
        styles = [value if prop == "cssText" else f"{prop}:{value}" for prop, value, ambient in parsed["styles"]]
        variables = css_variables([css for kind, css in html.styles] + styles)
        bad.extend(e for kind, css in html.styles for e in css_motion(css, kind == "sheet", parsed["decorative"], variables))
        for prop, value, ambient in parsed["styles"]:
            errors = css_motion(value if prop == "cssText" else f"{prop}:{value}", variables=variables)
            bad.extend(e for e in errors if not ambient or e != "css linear on UI")
        return bad
    finally:
        checklib.rmtree(work)


def media_tree_errors(root, names):
    """Each block's media defaults (`src` / `src_*` in its schema) must be a file whose real path lies under <root>/_shared/media,
    judged on the original tree. The scratch copies below dereference symlinks, so a default linked to a file outside the folder
    would pass there while `mb stage` rejects it here."""
    errs = []
    try:
        media = (root / "_shared" / "media").resolve()
        inside = media.is_dir() and media.is_relative_to(root.resolve())
    except (OSError, ValueError, RuntimeError):
        inside = False
    for n in names:
        try:
            props = json.loads((root / n / "params.schema.json").read_text()).get("properties", {})
        except (OSError, ValueError):
            continue   # an unreadable schema is reported by the files part
        for k, p in props.items():
            if k != "src" and not k.startswith("src_") or not isinstance(p, dict):
                continue
            v = p.get("default")
            ok = False
            if inside and isinstance(v, str) and v.startswith("assets/media/") and v != "assets/media/":
                try:
                    f = (media / v[len("assets/media/"):]).resolve()
                    ok = f.is_relative_to(media) and f.is_file()
                except (OSError, ValueError, RuntimeError):
                    ok = False
            if not ok:
                errs.append(f"{n}.{k}: default {show(v)} is not a file under _shared/media (a symlink out of the folder, a missing file or another path)")
    return errs


DECIMAL = re.compile(r"[+-]?(?:\d+(?:\.\d*)?|\.\d+)(?:[eE][+-]?\d+)?")


def footage_grid(root, stage, names=None, tall=False):
    """Problems with the footage blocks' mount contract, read from block.html and the staged host (live tags only: a commented-out
    tag or an `x-data-fps` look-alike is not the attribute). Every name in FOOTAGE (or `names`) is judged: one that is missing from
    the tree or from the stage fails, it is never skipped. Each block must declare data-fps=30 on #root; its staged host must run at
    30 fps with the slot at a finite, non-negative start on a whole frame (the full value must be a plain decimal), and #main and
    #slot must be the block's canvas. tall=True judges the tall variant's stage: 1080x1920 and the slot given layout=tall (the
    block.html fps is judged by the default call, not repeated)."""
    grid = []
    for n in FOOTAGE if names is None else names:
        bh = root / n / "block.html"
        if not bh.is_file():
            grid.append(f"{n}: block.html is missing")
            continue
        if not tall:
            rt = live_attrs(bh.read_text(), "root") or {}
            if rt.get("data-fps") != str(FPS):
                grid.append(f"{n}: #root does not declare data-fps=\"{FPS}\"")
        host = stage / n / "index.html"
        if not host.is_file():
            grid.append(f"{n}: not staged (no {host.name} under {stage.name})")
            continue
        ht = host.read_text()
        main, slot = live_attrs(ht, "main") or {}, live_attrs(ht, "slot") or {}
        mf, ss = main.get("data-fps"), slot.get("data-start")
        aligned = False
        if ss is not None and DECIMAL.fullmatch(ss):
            try:
                start = float(ss)
                aligned = (math.isfinite(start) and start >= 0 and start * FPS < 2 ** 40
                           and abs(start * FPS - round(start * FPS)) < 1e-6)
            except (ValueError, OverflowError):
                pass
        if mf != str(FPS) or not aligned:
            grid.append(f"{n}: the staged host is not {FPS} fps with the slot at a finite start >= 0 on a whole frame (fps {mf}, start {ss})")
        w, h = TALL[n][1] if tall and n in TALL else CANVAS.get(n, (1920, 1080))
        for label, el in (("#main", main), ("#slot", slot)):
            if (el.get("data-width"), el.get("data-height")) != (str(w), str(h)):
                grid.append(f"{n}: the staged {label} is {el.get('data-width')}x{el.get('data-height')}, want {w}x{h}")
        if tall:
            try:
                layout = json.loads(slot.get("data-variable-values") or "null")
                layout = layout.get("layout") if isinstance(layout, dict) else None
            except ValueError:
                layout = None
            if n not in TALL or layout != TALL[n][0]:
                grid.append(f"{n}: the staged slot does not mount layout={TALL[n][0] if n in TALL else '?'} (got {layout!r})")
    return grid


def run(ctx):
    parts = []
    root = ctx.path(M)
    names = sorted(p.name for p in root.iterdir() if p.is_dir() and (p / "block.html").is_file()) if root.is_dir() else []
    known = set(EXPECT) | set(FOOTAGE)
    missing, extra = sorted(known - set(names)), sorted(set(names) - known)
    parts.append(("the blocks are exactly the twelve named 9:16 blocks and the known 16:9 footage blocks", not missing and not extra,
                  f"{len(names)} found; missing {missing}; extra {extra}"))
    m = re.search(r"^FOOTAGE = (\[[^\]\n]*\])", ctx.text(MB) if ctx.exists(MB) else "", re.M)
    try:
        mb_footage = json.loads(m.group(1)) if m else None
    except ValueError:
        mb_footage = None
    parts.append(("mb's footage list (FOOTAGE in _tools/mb, which also feeds the judge pack, overlay and daily builder) equals this check's",
                  mb_footage == FOOTAGE, f"mb {mb_footage}; D7 {FOOTAGE}"))
    audited = [n for n in names if n in EXPECT or n in FOOTAGE]   # aspect-independent checks: every known block
    names = [n for n in names if n in EXPECT]                     # 9:16-only checks: the twelve

    # files, reference, frames
    bad = []
    for n in audited:
        d = root / n
        for f in ("block.html", "params.schema.json", "reference.json"):
            if not (d / f).is_file():
                bad.append(f"{n}/{f}")
        try:
            ref = json.loads((d / "reference.json").read_text())
            rs = ref.get("references", [])
            if not rs or not all(isinstance(r, dict) and real_url(r.get("url", "")) and r.get("what_we_took") and r.get("rights") for r in rs):
                bad.append(f"{n}/reference.json lacks a real https url (no example, test or local host), what_we_took and rights")
        except (OSError, ValueError):
            bad.append(f"{n}/reference.json unreadable")
        try:
            json.loads((d / "params.schema.json").read_text())
        except (OSError, ValueError):
            bad.append(f"{n}/params.schema.json unreadable")
        for pct in (0, 25, 50, 75, 100):
            if png_size(d / f"frame-{pct:03d}.png") != CANVAS[n]:
                bad.append(f"{n}/frame-{pct:03d}.png is not a {CANVAS[n][0]}x{CANVAS[n][1]} PNG")
            if n in TALL and png_size(d / f"{TALL[n][2]}-{pct:03d}.png") != TALL[n][1]:
                bad.append(f"{n}/{TALL[n][2]}-{pct:03d}.png is not a {TALL[n][1][0]}x{TALL[n][1][1]} PNG")
    parts.append(("every block has block.html, params.schema.json, a reference.json with https url, what_we_took and rights, "
                  "and five frame PNGs at its canvas (the twelve at 1080x1920, the footage blocks at 1920x1080, presenter-split's tall frames at 1080x1920)", not bad, "; ".join(bad[:5])))

    # live hyperframes check, run by this check on one scratch project per block (staged from a scratch copy: nothing is written in the tree)
    # every expected block is checked, a missing one fails (a block gone from the tree must not shrink the checked set)
    expected = EXPECT + FOOTAGE
    media_bad = media_tree_errors(root, audited)
    parts.append(("every media default is a file under _shared/media in the real tree (no symlink out of the folder: the scratch copies below would hide it)",
                  not media_bad, "; ".join(media_bad[:3])))
    work = checklib.tempdir("d7-stage-")
    try:
        copy, stage = work / "motion", work / "stage"
        shutil.copytree(root, copy, symlinks=False, ignore=shutil.ignore_patterns("frame-*.png", "tall-*.png", "demo*.mp4", "contact-sheet.png", "_reports", "_tests", "__pycache__"))
        brand_path = scratch_brand(ctx, work)
        st = scratch_sh(ctx, work, [str(ctx.path(MB)), "stage", "--root", str(copy), "--stage", str(stage), "--brand", brand_path], timeout=240)
        fails = []
        for n in expected:
            c = scratch_sh(ctx, work, ["npx", "--yes", HF, "check", str(stage / n), "--no-cache"], timeout=240)
            if not st.ok or not (stage / n).is_dir() or not c.ok or "outside_safe_zone" in c.out:
                fails.append(f"{n} (exit {c.rc})")
        # the variants that render at their own canvas (presenter-split --variant tall, 1080x1920) get the same live layout check
        tall_stage, tall_n = work / "stage-tall", list(TALL)
        for n in tall_n:
            stt = scratch_sh(ctx, work, [str(ctx.path(MB)), "stage", "--root", str(copy), "--stage", str(tall_stage), "--brand", brand_path,
                                         "--only", n, "--variant", TALL[n][0]], timeout=240)
            if not stt.ok or not (tall_stage / n).is_dir():
                fails.append(f"{n} --variant {TALL[n][0]} (stage exit {stt.rc})")
                continue
            c = scratch_sh(ctx, work, ["npx", "--yes", HF, "check", str(tall_stage / n), "--no-cache"], timeout=240)
            if not c.ok or "outside_safe_zone" in c.out:
                fails.append(f"{n} --variant {TALL[n][0]} (exit {c.rc})")
        grid = footage_grid(root, stage) + footage_grid(root, tall_stage, list(TALL), tall=True)
        parts.append((f"the footage blocks declare data-fps={FPS} and mb mounts them on a {FPS} fps host at a whole-frame start, the tall variant at 1080x1920 with layout=tall (read here)", not grid, "; ".join(grid[:3])))
        parts.append((f"npx {HF} check passes for every block and for presenter-split's tall variant, run here on a scratch stage (no outside_safe_zone finding)",
                      bool(names) and st.ok and not fails, f"{len(expected) + len(tall_n) - len(fails)} of {len(expected) + len(tall_n)} pass; failed {fails[:4]}"))
        for sub in ("lint-motion", "lint-copy", "validate"):
            c = scratch_sh(ctx, work, [str(ctx.path(MB)), sub], timeout=120)
            parts.append((f"mb {sub} passes", c.ok and "PASS" in c.out, c.out.strip().splitlines()[-1][:120] if c.out.strip() else ""))
    finally:
        checklib.rmtree(work)

    # tween scan, independent of mb lint
    lin = []
    brand0 = ctx.json("05-brand/brand.json", {}) or {}
    for n in audited:
        lin.extend(f"{n}: {e}" for e in motion_scan(ctx.text(f"{M}/{n}/block.html"), brand0, ctx))
    parts.append(("an independent scan finds no linear tween on UI, scale(0) or transition: all in any block", not lin, "; ".join(lin[:4])))

    parts.append(("direct validate: block variables equal params.schema.json (ids and defaults) and the brand regions exist, computed in this check", not direct_validate(ctx, root, audited),
                  "; ".join(direct_validate(ctx, root, audited)[:3])))
    e = direct_copy(ctx, root, audited)
    parts.append(("direct copy lint: no banned phrase, banned pattern, price or hook over 7 words in any variable default (claims.md read here)", not e, "; ".join(e[:3])))
    e = direct_tokens(root, audited, brand0)
    parts.append(("direct token check: every block's brand regions hold exactly brand.json's colour tokens and version, and no withheld name (compared here, no sync run)", bool(names) and not e, "; ".join(e[:3])))

    # tokens come from brand.json: a sync of a scratch copy changes no byte
    brand = ctx.json("05-brand/brand.json", {}) or {}
    accent = (brand.get("color") or {}).get("accent", "")
    no_tok = [n for n in audited if accent and accent.lower() not in ctx.text(f"{M}/{n}/block.html").lower()]
    parts.append(("every block carries the brand.json accent colour in its brand region", bool(accent) and not no_tok, f"accent {accent}; missing in {no_tok}"))
    tmp = checklib.tempdir("d7-sync-")
    try:
        for n in audited:
            (tmp / n).mkdir()
            shutil.copy(root / n / "block.html", tmp / n / "block.html")
        if (root / "_shared").is_dir():
            shutil.copytree(root / "_shared", tmp / "_shared", symlinks=False)
        c = scratch_sh(ctx, tmp, [str(ctx.path(MB)), "sync", "--root", str(tmp), "--brand", str(ctx.path("05-brand/brand.json"))], timeout=120)
        drift = [n for n in audited if (tmp / n / "block.html").read_bytes() != (root / n / "block.html").read_bytes()]
        parts.append(("a fresh sync from brand.json (scratch copy) changes no block: tokens are read from brand.json, none are stale", c.ok and not drift, f"drifted {drift}"))
    finally:
        checklib.rmtree(tmp)

    # live rebrand, run here through hyperframes snapshot (not through `mb rebrand-test`)
    e = direct_rebrand(ctx, root, audited, brand0)
    parts.append(("direct rebrand test: scratch brand.json color.accent change and mb sync change a fresh frame of every block, the control render "
                  "is identical, and all five saved PNGs decode and match fresh renders at 0/25/50/75/100% (ffmpeg psnr)", bool(names) and not missing and not e,
                  "; ".join(e[:3] + [f"missing block {m}" for m in missing][:3])))

    # Day 1 uses at least six blocks
    tpl = ctx.json("06-templates/video/daily-v1/plan.example.json", {}) or {}
    tpl_blocks = sorted({b.get("block") for b in tpl.get("blocks", []) if isinstance(b, dict) and isinstance(b.get("block"), str)})
    parts.append(("the daily-v1 template plan names at least six distinct blocks", len(tpl_blocks) >= 6 and set(tpl_blocks) <= set(EXPECT), str(tpl_blocks)))
    parts.append(day_versions_part(ctx))
    versions = sorted(set(daylib.versions(ctx)) | {"v1", "v2"})
    used = {}
    for v in versions:
        rec = None
        for f in ("plan.json", "blocks.json"):
            if ctx.exists(daylib.rel(v, f)):
                rec = ctx.json(daylib.rel(v, f), {})
                break
        if rec is None:
            edl = ctx.json(daylib.rel(v, "edl.json"), {}) or {}
            rec = {"blocks": edl.get("blocks") or (edl.get("settings") or {}).get("blocks")}
        bl = rec.get("blocks") if isinstance(rec, dict) else None
        ids = {(b.get("block") if isinstance(b, dict) else b) for b in (bl if isinstance(bl, list) else [])}
        used[v] = sorted(x for x in ids if isinstance(x, str) and x in EXPECT and x in names)
    parts.append(("the Day 1 pack records the blocks it used, at least six distinct installed blocks (a record in the pack, not a plan example)",
                  bool(used) and all(len(u) >= 6 for u in used.values()), f"recorded per version {used}; the pack has no plan.json or blocks.json" if not any(used.values()) else str(used)))
    for v in versions:
        parts.extend(final_blocks_parts(ctx, v, names))
    parts.append(motion_panel_part(ctx, root, names))
    return ctx.all_of(parts)
