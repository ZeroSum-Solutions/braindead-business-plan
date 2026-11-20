"""D7: twelve motion blocks. Files, real references, five 1080x1920 frames, a LIVE `npx hyperframes@0.9.70 check` run by this check per block
on a scratch stage built from a scratch copy, an independent tween scan, brand tokens (a sync of a scratch copy changes nothing), a LIVE rebrand
render per block (saved frames that drift from a fresh render fail), the Day 1 block count, and the blind panel on the stills pack.
P13-D7-3: the lint, validate, token-sync and rebrand results are also produced here, not read from `mb` output: this check parses the block variables
and params.schema.json, reads the copy rules from 05-brand/claims.md, compares the brand regions of every block with brand.json, and renders a scratch
copy with the accent changed through `npx hyperframes snapshot` itself (control render and saved frames compared with ffmpeg psnr).
P13-D7-6: each Day 1 version's blocks.json is bound to its render: the final's sha, the installed template hashes, the time ranges against the probed
duration and, for blocks with text, an OCR of the final inside the block's range against the same OCR outside it."""
import json
import re
import shutil
import struct
from concurrent.futures import ThreadPoolExecutor
from urllib.parse import urlparse

from verify import checklib, daylib

M = "06-templates/motion"
EXPECT = ["checklist-reveal", "counter", "day-label", "end-question", "hook-title", "lower-third",
          "name-reveal", "quote-card", "screen-frame-zoom", "split-compare", "timeline", "word-caption"]
MB = f"{M}/_tools/mb"
HF = "hyperframes@0.9.70"
RESERVED = re.compile(r"(^|\.)(example\.(com|net|org)|invalid|test|example|localhost|local)$", re.I)


def real_url(u):
    """An https URL with a public-looking host (not a reserved example, test or local name, not a bare IP)."""
    try:
        h = urlparse(str(u)).hostname or ""
    except ValueError:
        return False
    return str(u).startswith("https://") and "." in h and not RESERVED.search(h) and not re.fullmatch(r"[\d.]+|\[?[0-9a-f:]+\]?", h)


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
    c = ctx.sh(["ffmpeg", "-nostats", "-hide_banner", "-i", str(a), "-i", str(b), "-lavfi", "psnr", "-f", "null", "-"], timeout=60, cache=False)
    m = re.search(r"average:(inf|[\d.]+)", c.out)
    if not c.ok or not m:
        return None
    return float("inf") if m.group(1) == "inf" else float(m.group(1))


def snap_pair(ctx, mb_root, brand_path, name, work, tag, vars_at):
    """Stage one block from `mb_root` (scratch copy) and snapshot it with hyperframes directly; returns {time: png path} or None."""
    stage = work / f"stage-{tag}"
    c = ctx.sh([str(ctx.path(MB)), "stage", "--root", str(mb_root), "--stage", str(stage), "--brand", brand_path, "--only", name], timeout=120, cache=False)
    out = work / f"snap-{tag}-{name}"
    ts = ",".join(str(t) for t in vars_at)
    r = ctx.sh(["npx", "--yes", HF, "snapshot", str(stage / name), "--at", ts, "--no-end", "-o", str(out), "--json"], timeout=300, cache=False)
    pngs = sorted(p for p in out.glob("*.png") if not p.name.startswith("contact")) if out.is_dir() else []

    def key(p):
        m = re.search(r"([\d.]+)s", p.name)
        return float(m.group(1)) if m else 0
    pngs.sort(key=key)
    return pngs if c.ok and r.ok and len(pngs) == len(vars_at) else None


def direct_rebrand(ctx, root, names, brand):
    """Render each block three times through hyperframes snapshot (as committed, as committed again = control, accent changed inside the brand regions
    of a scratch copy) and compare: changed must differ, the control must be identical, and the saved frame-100.png must equal the fresh render."""
    work = checklib.tempdir("d7-rebrand-")
    fails, note = [], []
    try:
        base, chg = work / "base" / "motion", work / "chg" / "motion"
        ign = shutil.ignore_patterns("frame-*.png", "contact-sheet.png", "_reports", "_tests", "__pycache__")
        shutil.copytree(root, base, symlinks=True, ignore=ign)
        shutil.copytree(root, chg, symlinks=True, ignore=ign)
        old = str((brand.get("color") or {}).get("accent", "")).lower()
        new = "#ff6a00" if old != "#ff6a00" else "#00c2ff"
        brand_path = str(ctx.path("05-brand/brand.json"))
        for n in names:
            f = chg / n / "block.html"
            t = f.read_text()

            def sub(tag, t):
                return re.sub(rf"(/\*{tag}:begin\*/)(.*?)(/\*{tag}:end\*/)", lambda m: m.group(1) + re.sub(re.escape(old), new, m.group(2), flags=re.I) + m.group(3), t, flags=re.S)
            f.write_text(sub("brand-js", sub("brand", t)))
        res = {}

        def one(n):
            dur = float(re.search(r'data-mb-duration="([\d.]+)"', (root / n / "block.html").read_text()).group(1))
            at = [round(dur * 0.5, 3), round(dur - 1 / 30, 3)]
            a = snap_pair(ctx, base, brand_path, n, work, "a", at)
            b = snap_pair(ctx, chg, brand_path, n, work, "b", at)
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
            if not any(x < 60 for x in chg_db):
                fails.append(f"{n}: changing the accent changed no frame (psnr {chg_db})")
            if not all(x == float("inf") for x in ctl_db):
                fails.append(f"{n}: the control render differs from the baseline (psnr {ctl_db})")
            saved = root / n / "frame-100.png"
            sp = psnr(ctx, saved, a[-1]) if saved.is_file() else None
            if sp is None or sp < 60:
                note.append(f"{n}: saved frame-100.png differs from a fresh render (psnr {sp})")
    finally:
        checklib.rmtree(work)
    return fails + note


def final_blocks_parts(ctx, v, names):
    parts = []
    bl = ctx.json(daylib.rel(v, "blocks.json"), {}) or {}
    final = daylib.rel(v, "final-9x16.mp4")
    pr = checklib.probe(ctx, final) or {}
    dur = float((pr.get("format") or {}).get("duration", 0) or 0)
    fsha = ctx.sha(final)
    rj = ctx.json(daylib.rel(v, "render.json"), {}) or {}
    rows = [b for b in bl.get("blocks", []) if isinstance(b, dict)]
    bound = bool(rows) and bl.get("final_sha256") == fsha and rj.get("final_sha256") == fsha
    parts.append((f"{v} blocks.json and render.json are bound to this final (final_sha256 equals the file's hash)", bound,
                  f"blocks.json {str(bl.get('final_sha256'))[:12]}; render.json {str(rj.get('final_sha256'))[:12]}; file {str(fsha)[:12]}"))
    distinct = sorted({b.get("block") for b in rows})
    tpl_bad = [b.get("block") for b in rows if b.get("block") not in names or b.get("template_sha256") != ctx.sha(f"{M}/{b.get('block')}/block.html")
               or not re.fullmatch(r"[0-9a-f]{64}", str(b.get("composition_sha256", "")))]
    parts.append((f"{v} at least six distinct blocks recorded; each is an installed block whose template hash equals the installed block.html and whose composition hash is a sha256",
                  len(distinct) >= 6 and not tpl_bad, f"{len(distinct)} distinct {distinct}; mismatched {tpl_bad}"))
    fps = bl.get("fps") or 30
    rng_bad = [f"{b.get('block')} {b.get('start_s')}-{b.get('end_s')}" for b in rows
               if not (isinstance(b.get("start_s"), (int, float)) and isinstance(b.get("end_s"), (int, float)) and 0 <= b["start_s"] < b["end_s"] <= dur + 0.1
                       and abs(b.get("start_frame", -9) - b["start_s"] * fps) <= 1 and abs(b.get("end_frame", -9) - b["end_s"] * fps) <= 1)]
    parts.append((f"{v} every block's time range lies inside the probed duration ({dur:.2f} s) and its frame numbers match the seconds", bool(rows) and dur > 0 and not rng_bad, f"out of range {rng_bad}"))
    # what the render shows: OCR of the final inside each text block's range against the same words outside it
    work = checklib.tempdir("d7-ocr-")
    try:
        def words(t):
            f = work / f"f{t:.2f}.png"
            c = ctx.sh(["ffmpeg", "-v", "error", "-y", "-ss", f"{t:.3f}", "-i", str(ctx.path(final)), "-frames:v", "1", str(f)], timeout=60, cache=False)
            o = ctx.sh(["tesseract", str(f), "-", "--psm", "11"], timeout=60, cache=False) if c.ok and f.is_file() else None
            return re.findall(r"[a-z]+", (o.stdout if o.stdout is not None else o.out).lower()) if o and o.ok else None

        bad, seen = [], []
        for b in rows:
            vs = b.get("vars") or {}
            toks = []
            for k, x in vs.items():
                if k in ("title",):
                    continue
                toks += [w for w in re.findall(r"[a-z]+", str(x).lower().replace("|", " ")) if len(w) >= 3]
            toks = sorted(set(toks))
            if not toks or not isinstance(b.get("start_s"), (int, float)):
                continue
            span = b["end_s"] - b["start_s"]
            inside = [b["start_s"] + span * f for f in (0.3, 0.5, 0.7, 0.9)]
            same = [o for o in rows if o.get("block") == b.get("block")]
            outside = [t for t in (b["start_s"] - 1.2, b["start_s"] - 2.4, b["end_s"] + 1.2, b["end_s"] + 2.4)
                       if 0.3 < t < dur - 0.3 and not any(o["start_s"] <= t <= o["end_s"] for o in same)]
            win = [words(t) for t in inside]
            wout = [words(t) for t in outside]
            if None in win or None in wout or not wout:
                bad.append(f"{b['block']}: a frame or OCR read failed or no control time")
                continue
            fi = {w: sum(1 for x in win if w in x) / len(win) for w in toks}
            fo = {w: sum(1 for x in wout if w in x) / len(wout) for w in toks}
            shown = [w for w in toks if fi[w] >= 0.5]
            score = sum(fi[w] - fo[w] for w in toks) / len(toks)
            seen.append(f"{b['block']} {len(shown)}/{len(toks)} words inside, score {score:.2f}")
            if len(shown) * 3 < len(toks) * 2 or score < 0.3:
                bad.append(f"{b['block']} words {toks}: inside {fi}, outside {fo}")
        parts.append((f"{v} each text block shows its words in the final inside its recorded time range (OCR) and not outside it (control)", bool(seen) and not bad, f"{seen}; failed {bad}"))
    finally:
        checklib.rmtree(work)
    return parts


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
        shutil.copytree(root, copy, symlinks=True, ignore=shutil.ignore_patterns("frame-*.png", "contact-sheet.png", "_reports", "_tests", "__pycache__"))
        st = ctx.sh([str(ctx.path(MB)), "stage", "--root", str(copy), "--stage", str(stage), "--brand", str(ctx.path("05-brand/brand.json"))], timeout=240, cache=False)
        fails = []
        for n in names:
            c = ctx.sh(["npx", "--yes", HF, "check", str(stage / n), "--no-cache"], timeout=240, cache=False)
            if not st.ok or not (stage / n).is_dir() or not c.ok or "outside_safe_zone" in c.out:
                fails.append(f"{n} (exit {c.rc})")
        parts.append((f"npx {HF} check passes for every block, run here on a scratch stage (no outside_safe_zone finding)", bool(names) and st.ok and not fails,
                      f"{len(names) - len(fails)} of {len(names)} pass; failed {fails[:4]}"))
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
    for sub in ("lint-motion", "lint-copy", "validate"):
        c = ctx.sh([str(ctx.path(MB)), sub], timeout=120, cache=False)
        parts.append((f"mb {sub} passes", c.ok and "PASS" in c.out, c.out.strip().splitlines()[-1][:120] if c.out.strip() else ""))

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
            shutil.copytree(root / "_shared", tmp / "_shared", symlinks=True)
        c = ctx.sh([str(ctx.path(MB)), "sync", "--root", str(tmp), "--brand", str(ctx.path("05-brand/brand.json"))], timeout=120, cache=False)
        drift = [n for n in names if (tmp / n / "block.html").read_bytes() != (root / n / "block.html").read_bytes()]
        parts.append(("a fresh sync from brand.json (scratch copy) changes no block: tokens are read from brand.json, none are stale", c.ok and not drift, f"drifted {drift}"))
    finally:
        checklib.rmtree(tmp)

    # live rebrand, run here through hyperframes snapshot (not through `mb rebrand-test`)
    e = direct_rebrand(ctx, root, names, brand0)
    parts.append(("direct rebrand test: `npx hyperframes snapshot` on a scratch copy with color.accent changed in the brand regions changes a frame of every block, the control render "
                  "is identical, and the saved frame-100.png equals a fresh render (ffmpeg psnr)", bool(names) and not e, "; ".join(e[:3])))

    # Day 1 uses at least six blocks
    tpl = ctx.json("06-templates/video/daily-v1/plan.example.json", {}) or {}
    tpl_blocks = sorted({b.get("block") for b in tpl.get("blocks", []) if isinstance(b, dict) and isinstance(b.get("block"), str)})
    parts.append(("the daily-v1 template plan names at least six distinct blocks", len(tpl_blocks) >= 6 and set(tpl_blocks) <= set(EXPECT), str(tpl_blocks)))
    used = {}
    for v in daylib.versions(ctx):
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
    for v in daylib.versions(ctx):
        parts.extend(final_blocks_parts(ctx, v, names))
    parts.append(checklib.panel_part(ctx, "motion", "blind vision panel (motion block stills pack): every judge 4.4+ mean, every dimension 4.0+, candidate above comparison and slop controls, three families"))
    return ctx.all_of(parts)
