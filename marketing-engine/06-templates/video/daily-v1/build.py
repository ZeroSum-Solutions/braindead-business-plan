#!/usr/bin/env -S uv run --quiet --python 3.12 --with pillow --with numpy --with fonttools --with brotli python
"""daily-v1: build a HyperFrames project for one daily vertical video from a plan.json.

  build.py build   [--plan plan.json] [--out DIR]      validate the plan, then write the project
  build.py check   [--plan ...] [--out DIR]            build, then `npx hyperframes@0.9.70 check`
  build.py render  [--plan ...] [--out DIR] [--quality draft|standard] [-o file.mp4]
                                                       build, render, then OCR the rendered frames (HG7)
  build.py snap    [--plan ...] [--out DIR] --at 1,4,9  stills of the built project
  build.py qc VIDEO [--every 1]                        OCR the frames of any rendered video against the name and price gates
  build.py swap-footage CLIP [--kind phone] [--plan ...]   replace the footage with a real clip, one command
  build.py [build|check|render|snap] --proof           the same command on the safe-zone proof plan (bare `--proof` renders it)

The blocks come from ../../motion/<block>/block.html (the single source). This script re-syncs each block
from the CURRENT brand.json at build time (so a revoked name or price approval can never survive in a stale
copy), stretches it to its slot, makes its background transparent over footage and mounts it with the plan's
values. Every string that can reach the screen goes through the HG7 gate before anything is written.
"""
import argparse, hashlib, html, importlib.machinery, importlib.util, io, json, math, re, shutil, subprocess, sys, tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
ME = HERE.parent.parent.parent
MOTION = ME / "06-templates" / "motion"
BRAND = ME / "05-brand" / "brand.json"
HF = "hyperframes@0.9.70"
OUT_DEFAULT = ME / "assets" / "generated" / "p05-daily-v1"
MARKER = ".mb-generated"
FPS = 30
FOOTAGE_KINDS = ("phone", "internal_rehearsal")
AUTO_BLOCKS = {"word-caption": "captions", "day-label": "day and total", "hook-title": "hook"}   # filled from plan fields, not from vars

sys.path.insert(0, str(MOTION / "_tools"))
import hg7  # noqa: E402


def _load_mb():
    loader = importlib.machinery.SourceFileLoader("mb_tool", str(MOTION / "_tools" / "mb"))
    spec = importlib.util.spec_from_loader("mb_tool", loader)
    mod = importlib.util.module_from_spec(spec)
    loader.exec_module(mod)
    return mod


mb = _load_mb()


def sh(cmd, cwd=None):
    return subprocess.run(cmd, cwd=cwd, capture_output=True, text=True)


def load(p):
    return json.loads(Path(p).read_text())


def sha256_file(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def finite(x):
    return isinstance(x, (int, float)) and not isinstance(x, bool) and math.isfinite(x)


# ---------- output directory safety ----------
def safe_out(out, force_dirs=()):
    """Resolve and vet the output dir. Never delete a dir this script did not generate; never overlap sources."""
    raw = Path(out).expanduser()
    if raw.is_symlink():
        sys.exit(f"build: --out {raw} is a symlink; refusing")
    out = raw.resolve()
    sources = [ME, HERE, MOTION, MOTION / "_tools", MOTION / "_shared", BRAND.parent, ME / "06-templates", ME / "04-agents", ME / "01-plan", Path.home(), Path("/")]
    for s in sources:
        s = s.resolve()
        if out == s or out in s.parents:
            sys.exit(f"build: --out {out} is, or contains, the source tree {s}; refusing")
    inside_me = ME in out.parents
    if inside_me and not (ME / "assets") in out.parents:
        sys.exit(f"build: --out {out} is inside the repo outside assets/; generated projects go under {ME / 'assets'} or outside the repo")
    if out.exists():
        if not out.is_dir():
            sys.exit(f"build: --out {out} exists and is not a directory")
        if any(out.iterdir()) and not (out / MARKER).exists():
            sys.exit(f"build: --out {out} is not empty and has no {MARKER} marker, so this script did not generate it; refusing to delete it")
    return out


# ---------- plan validation (nothing is written before this passes) ----------
def catalog():
    """The 9:16 blocks a daily plan may mount. The 16:9 footage blocks (mb.FOOTAGE) are not offered."""
    return set(mb.portrait_blocks(MOTION))


def block_schema(name):
    return json.loads((MOTION / name / "params.schema.json").read_text())["properties"]


def check_var(name, key, spec, val):
    t = spec.get("type")
    if t == "string":
        if not isinstance(val, str):
            return f"{name}.{key}: must be a string"
        if len(val) > spec.get("maxLength", 10 ** 6):
            return f"{name}.{key}: {len(val)} chars exceeds maxLength {spec['maxLength']}"
    elif t in ("number", "integer"):
        if not finite(val) or (t == "integer" and int(val) != val):
            return f"{name}.{key}: must be a finite {t}"
    return None


def validate_cues(cues, start, dur, label="captions"):
    """Typed, finite, ordered, positive-duration, non-overlapping cues that sit inside their slot."""
    errs = []
    prev_e, prev_s = None, None
    if not isinstance(cues, list):
        return [f"{label}: must be a list of {{w,s,e}}"]
    for i, c in enumerate(cues):
        where = f"{label}[{i}]"
        if not isinstance(c, dict) or not {"w", "s", "e"} <= set(c) or set(c) - {"w", "s", "e", "b"}:
            errs.append(f"{where}: needs exactly w, s, e (got {c!r})")
            continue
        if not isinstance(c["w"], str) or not c["w"].strip() or len(c["w"]) > 40 or re.search(r"[\x00-\x1f]", c["w"]) or len(c["w"].split()) != 1:
            errs.append(f"{where}: w must be one word of 1-40 printable characters")
        if not finite(c["s"]) or not finite(c["e"]):
            errs.append(f"{where}: s and e must be finite numbers")
            continue
        if c["e"] <= c["s"]:
            errs.append(f"{where}: e {c['e']} must be after s {c['s']}")
        if prev_s is not None and c["s"] < prev_s - 1e-6:
            errs.append(f"{where}: starts at {c['s']} before the previous cue at {prev_s} (cues must be in order)")
        if prev_e is not None and c["s"] < prev_e - 0.02:
            errs.append(f"{where}: overlaps the previous cue (starts {c['s']}, previous ends {prev_e})")
        if start is not None and (c["s"] < start - 1e-6 or c["e"] > start + dur + 1e-6):
            errs.append(f"{where}: {c['s']}-{c['e']} s leaves its slot {start:g}-{start + dur:g} s")
        prev_s, prev_e = c["s"], c["e"]
    return errs


_font_cache = {}


def caption_font(brand):
    key = (brand["type"]["caption"]["size_px"], brand["type"]["caption"]["weight"])
    if key not in _font_cache:
        from fontTools.ttLib import TTFont
        from PIL import ImageFont
        f = TTFont(str(BRAND.parent / "fonts" / "Inter.woff2"))
        f.flavor = None
        buf = io.BytesIO()
        f.save(buf)
        buf.seek(0)
        font = ImageFont.truetype(buf, key[0])
        font.set_variation_by_axes([key[1]])
        _font_cache[key] = font
    return _font_cache[key]


def chunk_width_px():
    t = (MOTION / "word-caption" / "block.html").read_text()
    m = re.search(r"\.chunk\{[^}]*?width:(\d+)px", t)
    return int(m.group(1)) if m else 660


def line_count(words, font, width):
    """Greedy wrap, as a browser would: how many lines these words need at this width."""
    space = font.getlength(" ")
    lines, cur = 1, 0.0
    for w in words:
        wl = font.getlength(w)
        if cur and cur + space + wl > width:
            lines, cur = lines + 1, wl
        else:
            cur = wl if not cur else cur + space + wl
    return lines


def group_cues(cues, brand, width=None):
    """Mark the first cue of each chunk with b:true so every chunk fits `max_lines` lines at the caption width.
    Same break rules as the block (4 words, sentence end, pause over 0.35 s) plus the measured width rule."""
    font = caption_font(brand)
    width = (width or chunk_width_px()) * 0.97          # 3% margin for the PIL-versus-browser difference
    max_lines = brand["type"]["caption"]["max_lines"]
    errs, out, cur = [], [], []
    for i, c in enumerate(cues):
        if line_count([c["w"]], font, width) > 1 or font.getlength(c["w"]) > width:
            errs.append(f"captions[{i}]: the word {c['w']!r} is {font.getlength(c['w']):.0f} px wide, wider than the {width:.0f} px caption box; split or rewrite it")
            continue
        if cur and line_count([x["w"] for x in cur] + [c["w"]], font, width) > max_lines:
            out.append(cur)
            cur = []
        cur.append(c)
        nxt = cues[i + 1] if i + 1 < len(cues) else None
        if nxt is None or len(cur) >= 4 or re.search(r"[.!?]$", c["w"]) or (nxt["s"] - c["e"]) > 0.35:
            out.append(cur)
            cur = []
    if cur:
        out.append(cur)
    marked = []
    for ch in out:
        for j, c in enumerate(ch):
            d = dict(c)
            if j == 0:
                d["b"] = True
            marked.append(d)
    return marked, errs


def validate_plan(plan, brand, policy, blocks=None):
    """Return (errors, texts). Nothing here writes to disk."""
    errs, texts = [], []
    blocks = blocks if blocks is not None else catalog()
    if not isinstance(plan, dict):
        return ["plan: must be a JSON object"], []
    for k in ("day", "total", "duration", "hook", "blocks"):
        if k not in plan:
            errs.append(f"plan: missing {k}")
    if errs:
        return errs, []
    if not all(isinstance(plan[k], int) and not isinstance(plan[k], bool) and plan[k] >= 1 for k in ("day", "total")):
        errs.append("plan: day and total must be positive integers")
    if not finite(plan["duration"]) or plan["duration"] <= 0 or plan["duration"] > 600:
        errs.append("plan: duration must be a finite number of seconds, 0 < d <= 600")
        return errs, []
    dur = float(plan["duration"])
    hook = plan["hook"]
    if not isinstance(hook, str) or not hook.strip():
        errs.append("plan: hook must be a non-empty string")
    else:
        if len(hook.split()) > brand["type"]["hook"]["max_words"]:
            errs.append(f"plan: hook is longer than {brand['type']['hook']['max_words']} words")
        texts.append(("hook", hook))
    foot = plan.get("footage")
    if foot is not None:
        if not isinstance(foot, dict) or foot.get("kind") not in FOOTAGE_KINDS or not isinstance(foot.get("src"), str):
            errs.append(f"plan.footage: needs src and kind in {FOOTAGE_KINDS}")
    caps = plan.get("captions", [])
    slots = []
    if not isinstance(plan["blocks"], list) or not plan["blocks"]:
        return errs + ["plan: blocks must be a non-empty list"], texts
    for i, s in enumerate(plan["blocks"]):
        if not isinstance(s, dict) or not isinstance(s.get("block"), str):
            errs.append(f"blocks[{i}]: needs a block name")
            continue
        name = s["block"]
        if not re.fullmatch(r"[a-z0-9-]+", name) or name not in blocks:
            errs.append(f"blocks[{i}]: unknown block {name!r} (catalog: {sorted(blocks)})")
            continue
        if not finite(s.get("start")) or not finite(s.get("dur")) or s["start"] < 0 or s["dur"] <= 0:
            errs.append(f"blocks[{i}] {name}: start and dur must be finite, start >= 0, dur > 0")
            continue
        if s["start"] + s["dur"] > dur + 1e-6:
            errs.append(f"blocks[{i}] {name}: ends at {s['start'] + s['dur']:g} after the video ends at {dur:g}")
        props = block_schema(name)
        vals = s.get("vars", {})
        if not isinstance(vals, dict):
            errs.append(f"blocks[{i}] {name}: vars must be an object")
            continue
        if name in AUTO_BLOCKS and vals:
            errs.append(f"blocks[{i}] {name}: set {AUTO_BLOCKS[name]} through the plan fields, not vars")
        for k, v in vals.items():
            if k not in props:
                errs.append(f"blocks[{i}] {name}: unknown variable {k!r} (allowed: {sorted(props)})")
                continue
            e = check_var(name, k, props[k], v)
            if e:
                errs.append(f"blocks[{i}] {e}")
        eff = {k: p.get("default") for k, p in props.items() if isinstance(p.get("default"), str) and k != "cues"}
        eff.update({k: v for k, v in vals.items() if isinstance(v, (str, int, float)) and k != "cues"})
        for k, v in eff.items():
            texts.append((f"blocks[{i}] {name}.{k}", str(v)))
        if policy["name_gate"] and name == "name-reveal" and str(vals.get("name", "")).strip():
            errs.append(f"blocks[{i}] name-reveal: a name is set in vars while name_approved is false (HG7)")
        slots.append((i, name, float(s["start"]), float(s["dur"])))
    cap_slots = [(st, d) for _, n, st, d in slots if n == "word-caption"]
    if not isinstance(caps, list):
        errs.append("plan.captions: must be a list")
        caps = []
    errs += validate_cues(caps, None, dur)
    if caps and not errs:
        errs += validate_cues(caps, 0, dur)
        for j, c in enumerate(caps):
            slot = [(st, d) for st, d in cap_slots if st - 1e-6 <= c["s"] < st + d]
            if not slot:
                errs.append(f"captions[{j}] ({c['w']!r} at {c['s']} s): no word-caption slot covers it, so it would be dropped")
            elif c["e"] > slot[0][0] + slot[0][1] + 1e-6:
                errs.append(f"captions[{j}] ({c['w']!r}): ends at {c['e']} s after its slot ends at {slot[0][0] + slot[0][1]:g} s")
        for j, c in enumerate(caps):
            texts.append((f"captions[{j}]", c["w"]))
    errs += hg7.scan_texts(texts, policy)
    return errs, texts


# ---------- build ----------
def synced_html(name, brand, slot_dur, transparent, inst, count_for_name):
    """The block, re-synced from the current brand.json, stretched to the slot, with a unique composition id for repeat instances."""
    t = (MOTION / name / "block.html").read_text()
    shared = MOTION / "_shared"
    css = mb.font_faces(brand) + "\n" + mb.tokens_css(brand) + "\n" + (shared / "base.css").read_text()
    js = mb.brand_js(brand) + "\n" + (shared / "base.js").read_text()
    t = mb.region(mb.region(t, "brand", css.rstrip()), "brand-js", js.rstrip())
    t = re.sub(r'(<div id="stage" class="stage clip" data-start="0" data-duration=")[\d.]+(")', rf"\g<1>{slot_dur:g}\2", t, count=1)
    if transparent:
        t = t.replace("/*brand:end*/", "/*brand:end*/\n#root{background:transparent}", 1)
    cid = f"mb-{name}"
    if inst != name:                       # a repeated block gets its own composition id, so the timelines never collide
        suffix = inst[len(name):]
        t = t.replace(f'"{cid}"', f'"{cid}{suffix}"')
    return t


def build(plan_path, out, brand_path=None, proof_override=None):
    plan = load(plan_path)
    brand_path = Path(brand_path or BRAND)
    brand = load(brand_path)
    policy = hg7.load_policy(brand_path, brand_path.parent / "claims.md")
    errs, texts = validate_plan(plan, brand, policy)
    foot = plan.get("footage")
    src = None
    if foot and not errs:
        src = (HERE / foot["src"]).resolve()
        if HERE not in src.parents:
            errs.append(f"footage {foot['src']!r} must live under {HERE}")
        elif not src.exists():
            errs.append(f"footage {src} is missing (run swap-footage or make-rehearsal)")
        elif foot.get("sha256") and sha256_file(src) != foot["sha256"]:
            errs.append(f"footage {src.name} does not match the sha256 recorded in the plan (the file changed since the plan was made)")
    if errs:
        sys.exit("build: plan rejected, nothing written:\n  " + "\n  ".join(errs))
    out = safe_out(out)
    proof = bool(plan.get("proof"))
    dur = float(plan["duration"])
    if out.exists():
        shutil.rmtree(out)
    (out / "compositions").mkdir(parents=True)
    (out / "footage").mkdir()
    (out / "assets").mkdir()
    (out / MARKER).write_text("generated by daily-v1 build.py; safe to delete and rebuild\n")
    for link, target in (("fonts", ME / "05-brand" / "fonts"), ("media", MOTION / "_shared" / "media")):
        (out / "assets" / link).symlink_to(target)
    foot_sha = None
    if foot:
        shutil.copyfile(src, out / "footage" / "clip.mp4")
        foot_sha = sha256_file(src)
    caps = plan.get("captions", [])
    marked, cap_errs = group_cues(caps, brand) if caps else ([], [])
    if cap_errs:
        shutil.rmtree(out)
        sys.exit("build: captions rejected, nothing rendered:\n  " + "\n  ".join(cap_errs))
    seen, slots, exits = {}, [], []
    for i, s in enumerate(plan["blocks"]):
        name = s["block"]
        start, d = float(s["start"]), float(s["dur"])
        k = seen.get(name, 0)
        seen[name] = k + 1
        inst = name if k == 0 else f"{name}-{k}"
        vals = dict(s.get("vars", {}))
        if name == "word-caption":
            cues = [{**c, "s": round(c["s"] - start, 3), "e": round(c["e"] - start, 3)} for c in marked if start - 1e-6 <= c["s"] < start + d]
            vals = {"cues": json.dumps(cues)}
        if name == "day-label":
            vals = {"day": plan["day"], "total": plan["total"]}
        if name == "hook-title":
            vals = {"hook": plan["hook"]}
        (out / "compositions" / f"{inst}.html").write_text(synced_html(name, brand, d, True, inst, k))   # always transparent: index.html paints the canvas, so slots never occlude each other
        sid = f"slot-{inst}"
        cid = f"mb-{name}" + ("" if inst == name else inst[len(name):])
        slots.append(f'  <div id="{sid}" class="clip" data-composition-id="{cid}" data-composition-src="compositions/{inst}.html" data-start="{start:g}" data-duration="{d:g}" data-track-index="{i + 2}" data-width="1080" data-height="1920" data-variable-values=\'{html.escape(json.dumps(vals), quote=True)}\'></div>')
        if s.get("exit", True):
            exits.append((sid, start + d))
    exit_js = "\n".join(f'main.to("#{sid}", {{ opacity: 0, duration: B.motion.exit_s, ease: B.motion.ease_exit /*exit*/ }}, {end:g} - B.motion.exit_s);' for sid, end in exits)
    video = ""
    if foot:
        video = f'  <video id="footage" class="clip" src="footage/clip.mp4" data-start="0" data-duration="{dur:g}" data-track-index="0" muted playsinline style="position:absolute;left:0;top:0;width:1080px;height:1920px;object-fit:cover"></video>\n  <div id="scrim" style="position:absolute;left:0;top:0;width:1080px;height:1920px;background:color-mix(in srgb,var(--canvas) 82%,transparent)"></div>\n'
    zones = ""
    if proof:
        sz = load(brand_path.parent / "safe-zones.json")["adopted"]
        cb = sz["caption_band"]
        for j, r in enumerate(sz["content_bands"]):
            zones += f'  <div id="zone-content-{j}" style="position:absolute;left:{r["x"][0]}px;top:{r["y"][0]}px;width:{r["x"][1] - r["x"][0]}px;height:{r["y"][1] - r["y"][0]}px;border:4px solid #fff"></div>\n'
        zones += f'  <div id="zone-caption" style="position:absolute;left:{cb["x"][0]}px;top:{cb["y"][0]}px;width:{cb["x"][1] - cb["x"][0]}px;height:{cb["y"][1] - cb["y"][0]}px;border:4px solid var(--accent)"></div>\n'
    tokens = ";".join(f"--{k.replace('_', '-')}:{v}" for k, v in brand["color"].items())
    idx = f'''<!doctype html>
<html lang="en"><head><meta charset="UTF-8"><meta name="viewport" content="width=1080, height=1920">
<meta name="credit" content="zs-agent-business marketing-engine daily-v1; footage kind: {html.escape((foot or {}).get('kind', 'none'))}">
<script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
<style>*{{margin:0;padding:0;box-sizing:border-box}}:root{{{tokens}}}html,body{{width:1080px;height:1920px;overflow:hidden;background:var(--canvas)}}</style></head>
<body>
<div id="main" data-composition-id="main" data-start="0" data-duration="{dur:g}" data-width="1080" data-height="1920" data-fps="{FPS}">
{video}{zones}{chr(10).join(slots)}
</div>
<script>
const B = {json.dumps({"motion": {k: v for k, v in brand["motion"].items() if isinstance(v, (int, float)) or k.startswith("ease_")}})};
window.__timelines = window.__timelines || {{}};
const main = gsap.timeline({{ paused: true }});
{exit_js}
window.__timelines["main"] = main;
</script>
</body></html>
'''
    (out / "index.html").write_text(idx)
    (out / "hyperframes.json").write_text(json.dumps({"$schema": "https://hyperframes.heygen.com/schema/hyperframes.json", "registry": "https://raw.githubusercontent.com/heygen-com/hyperframes/main/registry", "paths": {"blocks": "compositions", "components": "compositions/components", "assets": "assets"}}, indent=2))
    (out / "meta.json").write_text(json.dumps({"id": "daily-v1", "name": f"daily-v1 day {plan['day']}"}))
    manifest = {"template": "daily-v1", "brand_version": brand["brand_version"], "brand_sha256_16": hashlib.sha256(brand_path.read_bytes()).hexdigest()[:16],
                "name_approved": brand.get("name_approved") is True, "price_approved": brand.get("price_approved") is True,
                "day": plan["day"], "duration_s": dur, "footage": {**(foot or {}), "sha256": foot_sha} if foot else None,
                "blocks": [{"block": s["block"], "start": s["start"], "dur": s["dur"]} for s in plan["blocks"]],
                "hg7_text_strings_scanned": len(texts), "hg7_text_findings": 0,
                "label": "internal_rehearsal" if (foot or {}).get("kind") == "internal_rehearsal" else (foot or {}).get("kind", "no_footage")}
    (out / "manifest.json").write_text(json.dumps(manifest, indent=2))
    print(f"build: {out} ({len(plan['blocks'])} blocks, {dur:g}s, footage kind {manifest['label']}, {len(texts)} on-screen strings passed HG7)")
    return out


def cmd_swap(a):
    clip = Path(a.clip).expanduser().resolve()
    if not clip.exists():
        sys.exit(f"swap-footage: {clip} not found")
    if a.kind not in FOOTAGE_KINDS:
        sys.exit(f"swap-footage: --kind must be one of {FOOTAGE_KINDS}")
    plan = load(a.plan)
    dur = float(plan["duration"])
    probe = sh(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=width,height,r_frame_rate:format=duration", "-of", "json", str(clip)])
    try:
        if probe.returncode:
            raise ValueError(probe.stderr.strip()[-200:] or "ffprobe failed")
        info = json.loads(probe.stdout)
        stream = info["streams"][0]
        src_dur = float(info["format"]["duration"])
        if not (stream["width"] > 0 and stream["height"] > 0):
            raise ValueError("no usable video stream")
    except (ValueError, KeyError, IndexError, TypeError) as e:
        sys.exit(f"swap-footage: {clip.name} is not readable video: {e}")
    if src_dur + 0.05 < dur:
        sys.exit(f"swap-footage: {clip.name} is {src_dur:.2f} s but the plan needs {dur:g} s; film or cut a longer clip (nothing was changed)")
    tmp = Path(tempfile.mkdtemp(prefix="swap-footage-")) / "clip.mp4"
    # normalise: 1080x1920, constant 30 fps, SDR, no audio here (audio is mixed by the cut pipeline), cut to plan length
    vf = "scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,fps=30,format=yuv420p"
    r = sh(["ffmpeg", "-y", "-v", "error", "-i", str(clip), "-t", f"{dur:g}", "-vf", vf, "-an", "-c:v", "libx264", "-crf", "16", "-preset", "medium", "-movflags", "+faststart", str(tmp)])
    if r.returncode:
        sys.exit("swap-footage: ffmpeg failed: " + r.stderr[-400:])
    chk = sh(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=width,height,r_frame_rate,nb_read_frames:format=duration", "-of", "json", str(tmp)])
    try:
        got = json.loads(chk.stdout)
        gs, gd = got["streams"][0], float(got["format"]["duration"])
        num, den = gs["r_frame_rate"].split("/")
        ok = gs["width"] == 1080 and gs["height"] == 1920 and abs(int(num) / int(den) - FPS) < 0.01 and abs(gd - dur) <= 0.1
    except (ValueError, KeyError, IndexError, ZeroDivisionError):
        ok = False
    if not ok:
        sys.exit("swap-footage: the normalised clip failed verification (size, 30 fps, plan length); plan left unchanged")
    digest = sha256_file(tmp)
    dest = HERE / "footage" / f"clip-{digest[:12]}.mp4"      # content-addressed: another plan's footage is never overwritten
    shutil.move(str(tmp), dest)
    plan["footage"] = {"src": f"footage/{dest.name}", "sha256": digest, "kind": a.kind, "source_file": clip.name, "label": "team phone footage" if a.kind == "phone" else a.kind}
    Path(a.plan).write_text(json.dumps(plan, indent=2, ensure_ascii=False) + "\n")
    print(f"swap-footage: {clip.name} -> {dest.name} (kind {a.kind}, sha256 {digest[:12]}); plan updated. Run `build.py check` next.")
    build(a.plan, a.out)


def clean(txt):
    return re.sub(r"\x1b\[[0-9;]*m", "", txt)


def cmd_check(a):
    out = build(a.plan, a.out)
    r = sh(["npx", "--yes", HF, "check", str(out), "--no-cache"])
    txt = clean(r.stdout + r.stderr)
    print("\n".join(l for l in txt.splitlines() if not l.startswith("[hyperframes] check:")).strip())
    sys.exit(r.returncode)


def qc_video(video, every=1.0, brand_path=None):
    brand_path = Path(brand_path or BRAND)
    policy = hg7.load_policy(brand_path, brand_path.parent / "claims.md")
    findings, n, engine = hg7.ocr_gate(video, policy, every_s=every)
    return findings, n, engine


def cmd_qc(a):
    findings, n, engine = qc_video(a.clip, a.every)
    if findings:
        print(f"qc: FAIL ({n} frames, {engine})\n  " + "\n  ".join(findings))
        sys.exit(3)
    print(f"qc: PASS ({n} frames OCR'd with {engine}: no withheld name, no price, no banned claim on screen)")


def cmd_render(a):
    out = build(a.plan, a.out)
    dest = Path(a.o) if a.o else ME / "assets" / "renders" / "daily-v1-rehearsal.mp4"
    dest.parent.mkdir(parents=True, exist_ok=True)
    r = sh(["npx", "--yes", HF, "render", str(out), "-o", str(dest), "-q", a.quality, "--quiet"])
    print(clean(r.stdout + r.stderr).strip()[-600:])
    if r.returncode:
        sys.exit(r.returncode)
    findings, n, engine = qc_video(dest, a.every)
    if findings:
        rejected = dest.with_suffix(".REJECTED.mp4")
        dest.replace(rejected)
        print(f"render: HG7 QC FAIL ({n} frames, {engine}); moved to {rejected}\n  " + "\n  ".join(findings))
        sys.exit(3)
    print(f"render: {dest}\nqc: PASS ({n} frames OCR'd with {engine})")


def cmd_snap(a):
    out = build(a.plan, a.out)
    dest = Path(a.o) if a.o else HERE / "examples"
    dest.mkdir(exist_ok=True)
    r = sh(["npx", "--yes", HF, "snapshot", str(out), "--at", a.at, "--no-end", "-o", str(dest)])
    print(clean(r.stdout + r.stderr).strip()[-500:])
    sys.exit(r.returncode)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("cmd", nargs="?", choices=["build", "check", "render", "snap", "swap-footage", "qc"])
    ap.add_argument("clip", nargs="?")
    ap.add_argument("--plan", default=str(HERE / "plan.example.json"))
    ap.add_argument("--out", default=str(OUT_DEFAULT))
    ap.add_argument("--kind", default="phone")
    ap.add_argument("--quality", default="draft")
    ap.add_argument("--at", default="1,4,9,13,17")
    ap.add_argument("--every", type=float, default=1.0)
    ap.add_argument("-o", dest="o")
    ap.add_argument("--proof", action="store_true")
    a = ap.parse_args()
    if a.cmd in ("swap-footage", "qc") and not a.clip:
        sys.exit(f"{a.cmd}: needs a file argument")
    if a.proof:
        if a.cmd in ("swap-footage", "qc"):
            sys.exit(f"--proof does not apply to {a.cmd}")
        a.plan = str(HERE / "plan.proof.json")
        a.out = str(ME / "assets" / "generated" / "p05-safe-zone-proof")
        a.o = a.o or str(ME / "assets" / "generated" / "p05-safe-zone-proof.mp4")
        a.cmd = a.cmd or "render"
    a.cmd = a.cmd or "build"
    {"build": lambda a: build(a.plan, a.out), "check": cmd_check, "render": cmd_render, "snap": cmd_snap, "swap-footage": cmd_swap, "qc": cmd_qc}[a.cmd](a)


if __name__ == "__main__":
    main()
