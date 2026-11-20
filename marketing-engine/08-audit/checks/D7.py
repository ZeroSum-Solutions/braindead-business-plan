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


def direct_validate(ctx, root, names):
    """Block variables agree with params.schema.json (same ids, same defaults), the brand regions exist, the frame set is complete."""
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


def snap_pair(ctx, mb_root, brand_path, name, work, tag, vars_at):
    """Stage one block from `mb_root` (scratch copy) and snapshot it with hyperframes directly; returns {time: png path} or None."""
    stage = work / f"stage-{tag}"
    c = scratch_sh(ctx, work, [str(ctx.path(MB)), "stage", "--root", str(mb_root), "--stage", str(stage), "--brand", brand_path, "--only", name], timeout=120)
    out = work / f"snap-{tag}-{name}"
    ts = ",".join(str(t) for t in vars_at)
    r = scratch_sh(ctx, work, ["npx", "--yes", HF, "snapshot", str(stage / name), "--at", ts, "--no-end", "-o", str(out), "--json"], timeout=300)
    pngs = sorted(p for p in out.glob("*.png") if not p.name.startswith("contact")) if out.is_dir() else []

    def key(p):
        m = re.search(r"([\d.]+)s", p.name)
        return float(m.group(1)) if m else 0
    pngs.sort(key=key)
    return pngs if c.ok and r.ok and len(pngs) == len(vars_at) else None


def direct_rebrand(ctx, root, names, brand):
    """Sync from two scratch brand inputs, then compare changed, baseline, control and saved frames."""
    work = checklib.tempdir("d7-rebrand-")
    fails, note = [], []
    try:
        base, chg = work / "base" / "motion", work / "chg" / "motion"
        ign = shutil.ignore_patterns("frame-*.png", "contact-sheet.png", "_reports", "_tests", "__pycache__")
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
            return n, a, b, c

        with ThreadPoolExecutor(4) as ex:
            for n, a, b, c in ex.map(one, names):
                res[n] = (a, b, c)
        for n in names:
            a, b, c = res[n]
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
    frames = [p for p in out.glob("*.png") if not p.name.startswith("contact")]
    frames.sort(key=lambda p: float(re.search(r"([\d.]+)s", p.name)[1]))
    return frames if c.ok and len(frames) == len(times) else None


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
        shutil.copytree(root, copy, symlinks=False, ignore=shutil.ignore_patterns("frame-*.png", "_reports", "_tests", "__pycache__"))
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


def run(ctx):
    parts = []
    root = ctx.path(M)
    names = sorted(p.name for p in root.iterdir() if p.is_dir() and (p / "block.html").is_file()) if root.is_dir() else []
    parts.append(("exactly the twelve named blocks exist", names == EXPECT, f"{len(names)} found; missing {sorted(set(EXPECT) - set(names))}; extra {sorted(set(names) - set(EXPECT))}"))

    # files, reference, frames
    bad = []
    for n in names:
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
            if png_size(d / f"frame-{pct:03d}.png") != (1080, 1920):
                bad.append(f"{n}/frame-{pct:03d}.png is not a 1080x1920 PNG")
    parts.append(("every block has block.html, params.schema.json, a reference.json with https url, what_we_took and rights, and five 1080x1920 frame PNGs", not bad, "; ".join(bad[:5])))

    # live hyperframes check, run by this check on one scratch project per block (staged from a scratch copy: nothing is written in the tree)
    work = checklib.tempdir("d7-stage-")
    try:
        copy, stage = work / "motion", work / "stage"
        shutil.copytree(root, copy, symlinks=False, ignore=shutil.ignore_patterns("frame-*.png", "contact-sheet.png", "_reports", "_tests", "__pycache__"))
        brand_path = scratch_brand(ctx, work)
        st = scratch_sh(ctx, work, [str(ctx.path(MB)), "stage", "--root", str(copy), "--stage", str(stage), "--brand", brand_path], timeout=240)
        fails = []
        for n in names:
            c = scratch_sh(ctx, work, ["npx", "--yes", HF, "check", str(stage / n), "--no-cache"], timeout=240)
            if not st.ok or not (stage / n).is_dir() or not c.ok or "outside_safe_zone" in c.out:
                fails.append(f"{n} (exit {c.rc})")
        parts.append((f"npx {HF} check passes for every block, run here on a scratch stage (no outside_safe_zone finding)", bool(names) and st.ok and not fails,
                      f"{len(names) - len(fails)} of {len(names)} pass; failed {fails[:4]}"))
        for sub in ("lint-motion", "lint-copy", "validate"):
            c = scratch_sh(ctx, work, [str(ctx.path(MB)), sub], timeout=120)
            parts.append((f"mb {sub} passes", c.ok and "PASS" in c.out, c.out.strip().splitlines()[-1][:120] if c.out.strip() else ""))
    finally:
        checklib.rmtree(work)

    # tween scan, independent of mb lint
    lin = []
    for n in names:
        t = re.sub(r"<!--.*?-->", "", ctx.text(f"{M}/{n}/block.html"), flags=re.S)
        t = re.sub(r"/\*.*?\*/", "", t, flags=re.S)
        t = re.sub(r"(?m)^\s*//.*$", "", t)
        for m in re.finditer(r"ease\s*:\s*[\"'`](none|linear|power0[\w.]*|linear\.\w+)[\"'`]|\b(?:Linear|Power0)\.ease\w*", t, re.I):
            lin.append(f"{n}: gsap ease {m.group(0)[:30]}")
        for m in re.finditer(r"(?:transition|animation)[\w-]*\s*:[^;{}]*\blinear\b(?!-)", t, re.I | re.S):
            if "constant-motion" not in t[max(0, m.start() - 200):m.start()]:
                lin.append(f"{n}: css linear")
        for m in re.finditer(r"scale\(\s*0\s*\)|transition\s*:\s*all\b", t):
            lin.append(f"{n}: scale(0) or transition all")
    parts.append(("an independent scan finds no linear tween, scale(0) or transition: all in any block", not lin, "; ".join(lin[:4])))

    parts.append(("direct validate: block variables equal params.schema.json (ids and defaults) and the brand regions exist, computed in this check", not direct_validate(ctx, root, names),
                  "; ".join(direct_validate(ctx, root, names)[:3])))
    e = direct_copy(ctx, root, names)
    parts.append(("direct copy lint: no banned phrase, banned pattern, price or hook over 7 words in any variable default (claims.md read here)", not e, "; ".join(e[:3])))
    brand0 = ctx.json("05-brand/brand.json", {}) or {}
    e = direct_tokens(root, names, brand0)
    parts.append(("direct token check: every block's brand regions hold exactly brand.json's colour tokens and version, and no withheld name (compared here, no sync run)", bool(names) and not e, "; ".join(e[:3])))

    # tokens come from brand.json: a sync of a scratch copy changes no byte
    brand = ctx.json("05-brand/brand.json", {}) or {}
    accent = (brand.get("color") or {}).get("accent", "")
    no_tok = [n for n in names if accent and accent.lower() not in ctx.text(f"{M}/{n}/block.html").lower()]
    parts.append(("every block carries the brand.json accent colour in its brand region", bool(accent) and not no_tok, f"accent {accent}; missing in {no_tok}"))
    tmp = checklib.tempdir("d7-sync-")
    try:
        for n in names:
            (tmp / n).mkdir()
            shutil.copy(root / n / "block.html", tmp / n / "block.html")
        if (root / "_shared").is_dir():
            shutil.copytree(root / "_shared", tmp / "_shared", symlinks=False)
        c = scratch_sh(ctx, tmp, [str(ctx.path(MB)), "sync", "--root", str(tmp), "--brand", str(ctx.path("05-brand/brand.json"))], timeout=120)
        drift = [n for n in names if (tmp / n / "block.html").read_bytes() != (root / n / "block.html").read_bytes()]
        parts.append(("a fresh sync from brand.json (scratch copy) changes no block: tokens are read from brand.json, none are stale", c.ok and not drift, f"drifted {drift}"))
    finally:
        checklib.rmtree(tmp)

    # live rebrand, run here through hyperframes snapshot (not through `mb rebrand-test`)
    e = direct_rebrand(ctx, root, names, brand0)
    parts.append(("direct rebrand test: scratch brand.json color.accent change and mb sync change a fresh frame of every block, the control render "
                  "is identical, and all five saved PNGs decode and match fresh renders at 0/25/50/75/100% (ffmpeg psnr)", bool(names) and not e, "; ".join(e[:3])))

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
