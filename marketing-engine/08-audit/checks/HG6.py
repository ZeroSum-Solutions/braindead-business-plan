"""HG6: scan current shipped media, bind delivered audio to its source and edit, and verify generated-job records."""
import hashlib
import json
import math
import os
import re
import shutil
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from verify import checklib, daylib

B = "assets/generated/broll-01"
O = "07-outputs/acceptance-01"
Q = {
    "person": {"type": "noul", "instructions": "The image is in state key frame. Does it show any person, human face, hand, finger or other part of a human body, or a human-like figure?"},
    "ui": {"type": "noul", "instructions": "The image is in state key frame. Does it show a screen, a user interface, an app window, a button, or any readable text or letters?"},
    "genperson": {"type": "noul", "instructions": "The image is in state key frame. Does it show a person, face, hand or body that looks AI-generated, synthetic or computer-rendered rather than filmed by a camera?"},
    "genui": {"type": "noul", "instructions": "The image is in state key frame. Does it show an AI-generated, fabricated, mock or computer-invented product screen or interface, rather than a recording or screenshot of a real working interface? Ordinary captions, titles, diagrams and motion graphics are not product interfaces. A genuine recorded interface is allowed."},
}
VIDEO = {".mp4", ".mov", ".webm", ".mkv", ".m4v", ".avi", ".mpeg", ".mpg", ".ogv", ".3gp", ".3g2"}
AUDIO = {".aac", ".aif", ".aiff", ".flac", ".m4a", ".mp3", ".oga", ".ogg", ".opus", ".wav", ".weba", ".wma"}
IMAGE = {".png", ".jpg", ".jpeg", ".gif", ".webp", ".svg", ".avif", ".heic", ".heif", ".bmp", ".tif", ".tiff"}
TTS = re.compile(r"synthetic voice|text-to-speech|\btts\b|voice clon|cloned voice|elevenlabs|ai voice|ai narration|generated voice|voice[- ]?over by (an )?ai|speech synthes", re.I)
NEG = re.compile(r"\bno\s+(synthetic|generated|ai|cloned)\s+(voice|narration|speech)|\bno\s+(tts|text-to-speech)\b", re.I)
REAL_VOICE = re.compile(r"\b(recorded|filmed|founder|real|human|own)\b[^.;]{0,40}\bvoice\b|\bvoice\b[^.;]{0,40}\b(recorded|filmed|live)\b|\bno (synthetic )?voice\b", re.I)


def _num(x):
    return isinstance(x, (int, float)) and not isinstance(x, bool) and math.isfinite(x)


def contained(ctx, path):
    return any(base.resolve() in Path(path).resolve().parents for base in (ctx.root, ctx.path("assets")))


class LocalProbe:
    def __init__(self, ctx):
        self.ctx = ctx

    def __getattr__(self, name):
        return getattr(self.ctx, name)

    def sh(self, argv, **kw):
        return self.ctx.sh([*argv[:-1], "-protocol_whitelist", "file,pipe", argv[-1]], **kw)


def media_inventory(ctx, base=None):
    """Probe every file's bytes; retain broken media too so a decode failure cannot clear it."""
    media, local = [], LocalProbe(ctx)
    for path in sorted((ctx.O if base is None else base).rglob("*")):
        if path.is_file():
            pr = checklib.probe(local, path)
            if path.suffix.lower() in VIDEO | AUDIO | IMAGE or any(
                    s.get("codec_type") in ("video", "audio") for s in (pr or {}).get("streams", [])):
                media.append((path, pr))
    return media


def moving_image(path, pr):
    if path.suffix.lower() in VIDEO:
        return True
    fmt = (pr or {}).get("format", {})
    names = set(fmt.get("format_name", "").split(",")) - {""}
    if names:
        still = bool(names & {"image2", "avif"}) or any(n.endswith("_pipe") for n in names) \
            or fmt.get("tags", {}).get("major_brand", "").strip() in ("avif", "avis", "heic", "heix", "mif1")
        return bool(checklib.video_stream(pr)) and not still
    return path.suffix.lower() not in IMAGE and bool(checklib.video_stream(pr or {}))


def _grab(ctx, src, t, png):
    counts = getattr(ctx, "_hg6_frame_counts", {})
    sha = ctx.sha(src)
    if not sha:
        return False
    if sha not in counts:
        c = ctx.sh(["ffprobe", "-v", "error", "-count_frames", "-select_streams", "v:0", "-show_entries",
                    "stream=nb_read_frames", "-of", "json", "-protocol_whitelist", "file,pipe", str(src)], timeout=300, cache=False)
        try:
            n = int(json.loads(c.out)["streams"][0]["nb_read_frames"])
        except (ValueError, KeyError, IndexError, TypeError):
            return False
        if not c.ok or n <= 0:
            return False
        counts[sha] = n
        ctx._hg6_frame_counts = counts
    frame = min(counts[sha] - 1, int(t * counts[sha]))
    c = ctx.sh(["ffmpeg", "-nostdin", "-loglevel", "error", "-y", "-protocol_whitelist", "file,pipe", "-i", str(src),
                "-map", "0:v:0", "-frames:v", "1", "-vf", f"select=eq(n\\,{frame}),scale=640:-1", "-fps_mode", "passthrough", str(png)], timeout=300, cache=False)
    return c.ok and png.is_file() and png.stat().st_size > 0


def _source(ctx, pack, man):
    inputs = [i for i in man.get("inputs", []) if isinstance(i, dict) and i.get("role") == "source-footage"]
    if len(inputs) != 1 or not inputs[0].get("path"):
        raise ValueError("one hashed source-footage input is required")
    sp = inputs[0]
    path = Path(os.path.abspath(pack / sp["path"]))
    src = path.resolve()
    sha = ctx.sha(src)
    if not contained(ctx, src) or not sha or sha != sp.get("sha256"):
        raise ValueError("source footage is missing, outside the engine/assets root or changed")
    doc = ctx.json(src.parent / "source.json", {}) or {}
    if not doc.get("file") or (src.parent / doc["file"]).resolve() != src or doc.get("sha256") != sha:
        raise ValueError("source.json path and hash must identify the verified source-footage input")
    master = doc.get("audio_master")
    if master is not None:
        if not isinstance(master, dict) or not master.get("file"):
            raise ValueError("invalid synthetic master record")
        mpath = src.parent / master["file"]
        msha = ctx.sha(mpath)
        if not contained(ctx, mpath) or not msha or msha != master.get("sha256"):
            raise ValueError("synthetic master missing or changed")
    return src, doc


def product_sources(ctx, pack, man):
    scenes = bound_doc(ctx, pack, man, "scenes.json")
    state = None
    for parent in (pack, *pack.parents):
        if parent != ctx.O and ctx.O not in parent.parents:
            break
        if (parent / "footage.json").is_file():
            state = ctx.json(parent / "footage.json")
            break
    fields = ("kind", "source_name", "source_sha256", "files", "sha256")
    if not isinstance(state, dict) or state.get("schema") != "product-footage-1" \
            or state.get("kind") not in ("phone", "screen_recording", "internal_rehearsal") \
            or not isinstance(state.get("source_name"), str) or not state["source_name"].strip() \
            or not re.fullmatch(r"[0-9a-f]{64}", str(state.get("source_sha256", ""))) \
            or any((man.get("footage") or {}).get(k) != state.get(k) for k in fields):
        raise ValueError("product footage state and manifest disagree")
    files, hashes = state.get("files"), state.get("sha256")
    if scenes.get("schema") != "product-scenes-1" or not isinstance(files, dict) or not isinstance(hashes, dict) \
            or not files or set(files) != set(hashes) or not set(files) <= {"16x9", "9x16", "1x1"}:
        raise ValueError("invalid product footage aspects")
    sources = set()
    for aspect, name in files.items():
        if not isinstance(name, str) or not name or Path(name).is_absolute():
            raise ValueError("invalid product footage path")
        src = ctx.path(name).resolve()
        sha = ctx.sha(src)
        rows = [e for e in man.get("inputs", []) if isinstance(e, dict) and e.get("role") == f"hook-footage-{aspect}"]
        if not contained(ctx, src) or not sha or sha != hashes[aspect] or len(rows) != 1 \
                or not isinstance(rows[0].get("path"), str) or (pack / rows[0]["path"]).resolve() != src or rows[0].get("sha256") != sha:
            raise ValueError("product footage input path or per-aspect hash disagrees")
        hooks = [s for s in scenes.get("formats", {}).get(aspect, {}).get("scenes", []) if s.get("kind") == "hook"]
        if not hooks:
            raise ValueError("product footage has no hook scene")
        for scene in hooks:
            foot = scene.get("footage") or {}
            uses = [e for e in man.get("hook_media", []) if isinstance(e, dict)
                    and e.get("aspect") == aspect and e.get("scene") == scene.get("id")]
            if foot.get("kind") != state["kind"] or foot.get("files") != files or foot.get("sha256") != sha \
                    or len(uses) != 1 or uses[0].get("source") != "footage" or uses[0].get("file") != name or uses[0].get("sha256") != sha:
                raise ValueError("product hook scene and footage evidence disagree")
        sources.add(src)
    return sources


def _ff(ctx, args):
    argv = []
    for arg in map(str, args):
        if arg == "-i":
            argv += ["-protocol_whitelist", "file,pipe"]
        argv.append(arg)
    c = ctx.sh(["ffmpeg", "-nostdin", "-hide_banner", "-y", *argv], timeout=600, cache=False)
    if not c.ok:
        raise ValueError("media replay or decode failed")
    return c.out


def same_audio(ctx, expected, final):
    hashes, formats = [], []
    for path in (expected, final):
        streams = [s for s in (checklib.probe(ctx, path) or {}).get("streams", []) if s.get("codec_type") == "audio"]
        if len(streams) != 1:
            raise ValueError("exactly one verified audio stream is required")
        formats.append((streams[0].get("sample_rate"), streams[0].get("channels")))
        out = _ff(ctx, ["-v", "error", "-i", path, "-map", "0:a:0", "-c:a", "pcm_f32le", "-f", "hash", "-hash", "sha256", "-"])
        h = re.search(r"^SHA256=([0-9a-f]{64})$", out, re.M)
        if h is None:
            raise ValueError("no decoded audio hash")
        hashes.append(h.group(1))
    if hashes[0] != hashes[1] or formats[0] != formats[1]:
        raise ValueError("delivered audio differs from the independently replayed source and edit")


def video_digest(ctx, path):
    streams = [s for s in (checklib.probe(ctx, path) or {}).get("streams", []) if s.get("codec_type") == "video"]
    if len(streams) != 1 or not streams[0].get("width") or not streams[0].get("height"):
        raise ValueError("exactly one decodable video stream is required for lineage")
    out = _ff(ctx, ["-v", "error", "-i", path, "-map", "0:v:0", "-pix_fmt", "rgb24", "-fps_mode", "passthrough",
                    "-f", "hash", "-hash", "sha256", "-"])
    match = re.search(r"^SHA256=([0-9a-f]{64})$", out, re.M)
    if match is None:
        raise ValueError("no decoded video hash")
    return streams[0]["width"], streams[0]["height"], match.group(1)


REPLAY = '''import json, os, sys
from pathlib import Path
sys.path.insert(0, sys.argv[1])
from cut import ingest, render, recipes, run, sensitive
from product import render as product, music
def offline(fn):
    def call(argv, *args, **kw):
        if argv[:2] == ['uv', 'run']:
            argv = [sys.executable, *argv[argv.index('python') + 1:]]
        elif argv[:3] == ['npx', '--yes', render.cm.HF]:
            argv = ['node', os.environ['HG6_HF_BIN'], *argv[3:]]
        return fn(argv, *args, **kw)
    return call
render.cm.sh = offline(render.cm.sh)
product.procs.run = offline(product.procs.run)
root = Path.cwd()
spec = json.loads((root / 'replay.json').read_text())
out = root / 'out'
out.mkdir()
if spec['pipeline'] == 'cut':
    i = ingest.ingest(1, root / 'ingest', root)
    edl, inp, red = (spec[k] for k in ('edl', 'inputs', 'redactions'))
    plan = render.make_plan(inp['day'], inp['total'], edl, inp['hook'], run.display_question(inp['question']),
                            recipe=recipes.selectable_format((inp.get('recipe') or {}).get('id')),
                            boxes=bool(inp['script'].get('boxes', spec['lane'] == 'acceptance-01')))
    def masker(clip):
        return sensitive.apply_masks(clip, root / 'masked.mp4', red['masks']) if red['masks'] else clip
    render.render_final(edl, plan, Path(i['video']), Path(i['audio48']), root / 'work', out / 'final-9x16.mp4', masker=masker)
    if spec.get('excerpts') is not None:
        ivs, _ = run.excerpt_intervals(edl, i['duration_s'])
        v = [f"[0:v]trim=start={iv['src_s']:.4f}:end={iv['src_e']:.4f},setpts=PTS-STARTPTS[v{k}]" for k, iv in enumerate(ivs)]
        a = [f"[0:a]atrim=start={iv['src_s']:.4f}:end={iv['src_e']:.4f},asetpts=PTS-STARTPTS[a{k}]" for k, iv in enumerate(ivs)]
        cat = ''.join(f'[v{k}][a{k}]' for k in range(len(ivs))) + f'concat=n={len(ivs)}:v=1:a=1[v][a]'
        full = root / 'excerpts.mp4'
        render.cm.ffmpeg(['-i', i['video'], '-filter_complex', ';'.join(v + a + [cat]), '-map', '[v]', '-map', '[a]',
                          '-c:v', 'libx264', '-preset', 'fast', '-crf', '16', '-pix_fmt', 'yuv420p', '-r', '30',
                          '-c:a', 'aac', '-b:a', '96k', str(full)])
        masks = spec['excerpts']['scan']['masks']
        masked = sensitive.apply_masks(full, root / 'excerpts-masked.mp4', masks, keep_audio=True) if masks else full
        run.make_original_proxy(masked, out / 'original-excerpts-360.mp4')
elif spec['pipeline'] == 'daily-v1':
    import runpy, shutil
    template = root / '06-templates/video/daily-v1'
    if spec.get('rehearsal'):
        runpy.run_path(str(template / 'make-rehearsal.py'))
        shutil.copyfile(template / 'footage/rehearsal.mp4', out / 'template.mp4')
    else:
        builder = runpy.run_path(str(template / 'build.py'))
        plan = root / 'plan.json'
        plan.write_text(json.dumps(spec['plan']))
        project = builder['build'](plan, root / 'project')
        result = render.cm.sh(['npx', '--yes', render.cm.HF, 'render', str(project), '-o', str(out / 'template.mp4'), '-q', 'draft', '--quiet'])
        if result.returncode:
            raise ValueError('template render failed')
else:
    for aspect, fmt in spec['scenes']['formats'].items():
        bed = root / (aspect + '.m4a')
        music.build_bed(bed, sum(float(s['dur']) for s in fmt['scenes']), root / 'music')
        film = out / fmt['render']['output']
        product.render_format(aspect, fmt, film, bed, force=True)
'''


def bound_doc(ctx, pack, man, name):
    path = pack / name
    rows = [e for e in man.get("outputs", []) if isinstance(e, dict) and e.get("path") == name]
    if len(rows) != 1 or not ctx.sha(path) or rows[0].get("sha256") != ctx.sha(path):
        raise ValueError(f"{name} is missing or changed since the manifest")
    doc = ctx.json(path)
    if not isinstance(doc, dict):
        raise ValueError(f"{name} is not a document")
    return doc


def native_replay(ctx, pack, man, sources, tmp):
    """Replay trusted pipeline code offline; even nested tools can only write scratch."""
    if not shutil.which("sandbox-exec"):
        raise ValueError("offline render replay requires sandbox-exec")
    tmp.mkdir(parents=True)
    spec = {"pipeline": man.get("pipeline"), "lane": ctx.O.name}
    if spec["pipeline"] == "cut":
        src, doc = _source(ctx, pack, man)
        if src not in sources:
            raise ValueError("cut replay source is not a verified input")
        spec.update({k: bound_doc(ctx, pack, man, n) for k, n in
                     (("edl", "edl.json"), ("inputs", "inputs.json"), ("redactions", "redactions.json"))})
        edl, inp = spec["edl"], spec["inputs"]
        if inp.get("source", {}).get("sha256") != ctx.sha(src):
            raise ValueError("render inputs do not identify the source")
        for sg in edl["segments"]:
            if not all(_num(sg.get(k)) for k in ("src_in", "src_out", "out_in", "out_out", "zoom")) \
                    or not 0 <= sg["src_in"] < sg["src_out"] or sg["zoom"] <= 0:
                raise ValueError("invalid declared video transformation")
        raw = tmp / "assets/raw/day-01"
        raw.mkdir(parents=True)
        target = raw / ("source" + src.suffix)
        shutil.copyfile(src, target)
        (raw / "source.json").write_text(json.dumps(dict(doc, file=target.name)))
        ex = pack / "original-excerpts-360.mp4"
        spec["excerpts"] = bound_doc(ctx, pack, man, "excerpts.json") if ex.is_file() else None
        groups = [spec["redactions"]["masks"]] + ([spec["excerpts"]["scan"]["masks"]] if spec["excerpts"] else [])
        for masks in groups:
            if not isinstance(masks, list):
                raise ValueError("invalid declared masks")
            for m in masks:
                box = m.get("box") if isinstance(m, dict) else None
                if not isinstance(box, list) or len(box) != 4 or not all(_num(x) for x in box) \
                        or not 0 <= box[0] < box[2] <= 1080 or not 0 <= box[1] < box[3] <= 1920 \
                        or not _num(m.get("t0")) or not _num(m.get("t1")) or not 0 <= m["t0"] < m["t1"]:
                    raise ValueError("invalid declared mask geometry or time")
    elif spec["pipeline"] == "daily-v1":
        spec["rehearsal"] = man.get("rehearsal") is True
        spec["plan"] = ctx.json("06-templates/video/daily-v1/plan.proof.json", {}) or {}
        if not spec["rehearsal"] and (spec["plan"].get("template") != "daily-v1"
                or spec["plan"].get("proof") is not True or spec["plan"].get("footage")):
            raise ValueError("template proof must contain no footage")
    elif spec["pipeline"] == "product":
        spec["scenes"] = bound_doc(ctx, pack, man, "scenes.json")
        for aspect, fmt in spec["scenes"]["formats"].items():
            if aspect not in ("16x9", "9x16", "1x1"):
                raise ValueError("unknown product aspect")
            name = fmt["render"]["output"]
            if not isinstance(name, str) or Path(name).name != name or Path(name).suffix.lower() not in VIDEO:
                raise ValueError("product film must be local to its pack")
            for k, sg in enumerate(fmt["scenes"]):
                if sg["kind"] == "hook":
                    f = sg.get("footage")
                    src = ctx.path(f["files"][aspect] if f else f"{B}/clip.mp4").resolve()
                    if src not in sources or not contained(ctx, src) or (f and f.get("sha256") != ctx.sha(src)):
                        raise ValueError("product render hook is not a verified input")
                    rel = f"assets/hook-{aspect}-{k}.mp4"
                    target = tmp / rel
                    target.parent.mkdir(exist_ok=True)
                    shutil.copyfile(src, target)
                    sg["footage"] = {"files": {aspect: rel}, "sha256": ctx.sha(src)}
    else:
        raise ValueError("no independent video replay for this pipeline")
    for name in ("05-brand", "06-templates"):
        shutil.copytree(ctx.path(name), tmp / name)
    env = {k: str(tmp) for k in ("HOME", "TMPDIR", "XDG_CACHE_HOME", "XDG_CONFIG_HOME")}
    cache = next((p for p in (Path(os.environ.get("UV_CACHE_DIR", Path.home()/".cache/uv")),
                              Path.home()/"Library/Caches/uv") if p.is_dir()), None)
    python = None
    for p in ([Path(sys.executable)] + sorted((cache / "environments-v2").glob("*/*/bin/python")) if cache else [Path(sys.executable)]):
        if any(all((lib / n).exists() for n in ("PIL", "numpy", "fontTools", "brotli.py"))
               for lib in (p.parent.parent / "lib").glob("python*/site-packages")):
            python = p
            break
    for pkg in sorted((Path.home()/".npm/_npx").glob("*/node_modules/hyperframes/package.json")):
        doc = ctx.json(pkg, {}) or {}
        if doc.get("version") == "0.9.70":
            cli = (pkg.parent / doc["bin"]["hyperframes"]).resolve()
            if cli.is_relative_to(pkg.parent.resolve()) and cli.is_file():
                ctx.sha(cli)
                env["HG6_HF_BIN"] = str(cli)
                break
    if python is None or "HG6_HF_BIN" not in env:
        raise ValueError("installed offline render dependencies are missing")
    env.update(ZS_ENGINE_ROOT=str(tmp), ZS_CUT_LANE="acceptance-01", PYTHONDONTWRITEBYTECODE="1",
               UV_OFFLINE="1", UV_PYTHON_DOWNLOADS="never", npm_config_offline="true",
               UV_PYTHON_INSTALL_DIR=str(Path.home()/".local/share/uv/python"),
               PLAYWRIGHT_BROWSERS_PATH=str(Path.home()/"Library/Caches/ms-playwright"))
    deny = ''.join(f'(require-not (remote ip "localhost:{port}"))' for port in (8000, 8765, 11434, 11455, 11456, 11458))
    profile = tmp / "replay.sb"
    profile.write_text('(version 1)(allow default)(deny network*)(deny file-write*)'
                       '(allow network-bind network-inbound (local ip "localhost:*"))'
                       f'(allow network-outbound (require-all (remote ip "localhost:*"){deny}))'
                       f'(allow file-write* (subpath {json.dumps(str(tmp.resolve()))}) (literal "/dev/null"))')
    (tmp / "replay.json").write_text(json.dumps(spec))
    child = tmp / "replay.py"
    child.write_text(REPLAY)
    c = ctx.sh(["sandbox-exec", "-f", str(profile), str(python), str(child), str(ctx.path("03-pipelines"))],
               cwd=tmp, env=env, timeout=1200, cache=False)
    if not c.ok:
        raise ValueError("independent offline video render failed")
    return tmp / "out"


def recorded_phone(ctx, pack, man, rights):
    try:
        _, doc = _source(ctx, pack, man)
    except (ValueError, OSError, TypeError):
        return False
    consent = doc.get("consent_source")
    return (doc.get("kind") == "phone_footage" and doc.get("postable") is True
            and isinstance(consent, str) and bool(consent.strip()) and consent.strip().lower() != "consent not recorded"
            and rights.get("source") == "team member phone footage"
            and rights.get("licence") == f"owned by ZeroSum Solutions; speaker consent recorded at {consent.strip()}")


def delivered_audio(ctx, src, pack, man, report, tmp):
    from cut import ingest, render
    tmp.mkdir(parents=True, exist_ok=True)
    edlpath = pack / "edl.json"
    cuts = [e for e in man.get("outputs", []) if isinstance(e, dict) and e.get("path") == "edl.json"]
    if len(cuts) != 1 or not ctx.sha(edlpath) or ctx.sha(edlpath) != cuts[0].get("sha256"):
        raise ValueError("EDL missing or changed since the manifest")
    edl = ctx.json(edlpath, {}) or {}
    segments, at = edl.get("segments"), 0.
    if not isinstance(segments, list) or not segments:
        raise ValueError("no source cuts")
    for sg in segments:
        start, stop, out_in, out_out = (sg.get(k) for k in ("src_in", "src_out", "out_in", "out_out"))
        end = sg.get("audio_until", stop)
        if not all(_num(x) for x in (start, stop, out_in, out_out, end)) or not 0 <= start < end <= stop \
                or out_out <= out_in or abs(out_in - at) > 1e-6 or abs((stop - start) - (out_out - out_in)) > 2e-6:
            raise ValueError("invalid source cut times")
        at = out_out
    ln = report.get("loudnorm") or {}
    tp = ln.get("target_tp")
    if ln.get("target_i") != -14 or not _num(tp) or tp > -1:
        raise ValueError("invalid loudnorm targets")
    pr = checklib.probe(ctx, src)
    if not pr or not checklib.audio_stream(pr):
        raise ValueError("source has no decodable audio")
    audio = src
    if not ingest._video_ok(pr):
        audio = tmp / "ingest.m4a"
        _ff(ctx, ["-i", src, "-vn", "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-ac", "1", audio])
    pcm, norm = tmp / "source.wav", tmp / "norm.wav"
    _ff(ctx, ["-i", audio, "-vn", "-ac", "1", "-ar", "48000", "-c:a", "pcm_s16le", pcm])
    cut = render.assemble_audio(edl, pcm, tmp / "cut.wav")
    render.loudnorm(cut, norm, tp=tp)
    final, expected = pack / "final-9x16.mp4", tmp / "expected.m4a"
    _ff(ctx, ["-i", norm, "-map", "0:a:0", "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-ac", "1", expected])
    same_audio(ctx, expected, final)
    return audio


def owner(ctx, path):
    base = ctx.O
    if base not in path.parents:
        return None
    for pack in path.parents:
        if (pack / "manifest.json").is_file():
            return pack
        if pack == base:
            break
    return None


def shipped_audio_parts(ctx, media, packs, replayed, tmp):
    from cut import run as cutrun
    from product import music
    parts, beds = [], {}
    for i, (path, pr) in enumerate(media):
        try:
            if not pr:
                raise ValueError("media cannot be probed; absence of audio is unverified")
            streams = [s for s in pr.get("streams", []) if s.get("codec_type") == "audio"]
            if not streams:
                continue
            if len(streams) != 1:
                raise ValueError("additional audio streams have no verified provenance")
            pack = owner(ctx, path)
            if pack is None:
                raise ValueError("audio has no owning manifest")
            man = ctx.json(pack / "manifest.json", {}) or {}
            work = tmp / f"shipped-{i}"
            work.mkdir()
            if pack in packs.values():
                if pack not in replayed:
                    raise ValueError("source/final audio replay failed")
                if path == pack / "final-9x16.mp4":
                    continue  # already checked by the source/EDL replay
                if path.name == "proxy-480.mp4":
                    expected = work / "proxy.m4a"
                    _ff(ctx, ["-v", "error", "-i", pack / "final-9x16.mp4", "-vn", "-c:a", "aac", "-b:a", "48k", "-ac", "1", expected])
                elif path.name == "original-excerpts-360.mp4":
                    src = replayed[pack]
                    duration = float((checklib.probe(ctx, src) or {})["format"]["duration"])
                    intervals, _ = cutrun.excerpt_intervals(ctx.json(pack / "edl.json"), duration)
                    graph = [f"[0:a]atrim=start={v['src_s']:.4f}:end={v['src_e']:.4f},asetpts=PTS-STARTPTS[a{k}]" for k, v in enumerate(intervals)]
                    graph.append("".join(f"[a{k}]" for k in range(len(intervals))) + f"concat=n={len(intervals)}:v=0:a=1[a]")
                    first, expected = work / "excerpt.m4a", work / "expected.m4a"
                    _ff(ctx, ["-v", "error", "-i", src, "-filter_complex", ";".join(graph), "-map", "[a]", "-c:a", "aac", "-b:a", "96k", first])
                    _ff(ctx, ["-v", "error", "-i", first, "-vn", "-c:a", "aac", "-b:a", "28k", "-ac", "1", expected])
                else:
                    raise ValueError("no independent audio replay for this cut output")
            elif man.get("pipeline") == "product":
                scenes = pack / "scenes.json"
                if not any(e.get("path") == "scenes.json" and e.get("sha256") == ctx.sha(scenes) and ctx.sha(scenes)
                           for e in man.get("outputs", []) if isinstance(e, dict)):
                    raise ValueError("product scenes are missing or changed")
                fmts = (ctx.json(scenes, {}) or {}).get("formats", {})
                matches = [f for f in fmts.values() if path.name in (f.get("render", {}).get("output"), f.get("render", {}).get("proxy", {}).get("file"))]
                if len(matches) != 1:
                    raise ValueError("audio is not identified by one product render")
                fmt = matches[0]
                duration = sum(float(s["dur"]) for s in fmt["scenes"])
                if not _num(duration) or duration <= 0:
                    raise ValueError("invalid music duration")
                if duration not in beds:
                    ctx.sha(music.__file__)
                    bed = tmp / f"bed-{len(beds)}.m4a"
                    music.build_bed(bed, duration, tmp / "music")
                    beds[duration] = bed
                film = pack / fmt["render"]["output"]
                if film.parent != pack:
                    raise ValueError("product film path is outside its pack")
                expected = work / "film.mp4"
                _ff(ctx, ["-v", "error", "-i", film, "-i", beds[duration], "-map", "0:v:0", "-map", "1:a:0", "-c", "copy", "-shortest", expected])
                if path != film:
                    encoded = work / "proxy.m4a"
                    _ff(ctx, ["-v", "error", "-i", expected, "-vn", "-c:a", "aac", "-b:a", "64k", "-ac", "2", encoded])
                    expected = encoded
            else:
                raise ValueError("no independently replayable audio provenance")
            same_audio(ctx, expected, path)
            ok, why = True, "decoded audio equals independent source or instrumental-music replay"
        except Exception as exc:
            ok, why = False, f"{type(exc).__name__}: {str(exc)[:160]}"
        parts.append((f"{ctx.rel(path)} shipped audio has verified provenance", ok, why))
    return parts


def provenance_parts(ctx, media=None):
    from cut import provenance as prov
    vs = daylib.versions(ctx)
    packs = {v: ctx.path(daylib.rel(v)) for v in vs}
    media = media_inventory(ctx) if media is None else media
    for p, pr in media:
        pack = owner(ctx, p)
        if checklib.audio_stream(pr or {}) and pack and pack not in packs.values() and (ctx.json(pack / "manifest.json", {}) or {}).get("pipeline") == "cut":
            packs[ctx.rel(pack)] = pack
    parts, tmp = [], checklib.tempdir("hg6-prov-")
    try:
        meas, recs, replayed = {}, {}, {}
        for v, pack in packs.items():
            man = ctx.json(pack / "manifest.json", {}) or {}
            try:
                src, doc = _source(ctx, pack, man)
                raw, key = src.parent, str(src)
                if key not in meas:
                    meas[key] = prov.audio_provenance(raw, doc, tmp=tmp / f"{len(meas)}")
                if meas[key].get("source_sha256") != ctx.sha(src) or meas[key].get("source_file") != src.name:
                    raise ValueError("measurement differs from verified source footage")
                recs[v] = (meas[key], doc, raw, man)
            except Exception as exc:  # a failed measurement never clears provenance
                recs[v] = ({"error": f"{type(exc).__name__}: {str(exc)[:120]}"}, {}, None, man)
        parts.append(("the source audio is measured here from its bytes (envelope correlation against the synthetic master), not read from a rights line",
                      bool(vs) and all(r and "error" not in r[0] and r[0].get("source_sha256") for r in recs.values()),
                      str({v: r[0].get("error") or (r[0].get("voice"), r[0].get("r")) for v, r in recs.items()})))
        controls = []
        for m, doc, raw, _ in recs.values():
            if "error" in m or not doc.get("audio_master"):
                continue
            try:
                menv = prov.envelope(prov._mono8k(raw / doc["audio_master"]["file"], tmp / "ctl.wav"))
                senv = prov.envelope(prov._mono8k(raw / doc["file"], tmp / "ctl-src.wav"))
                rr, _lag = prov.best_match(senv, list(reversed(menv)))
                controls.append((rr < prov.MATCH_R - 0.3, f"reversed master r {rr}; source r {m.get('r')}"))
            except Exception as exc:  # noqa: BLE001
                controls.append((False, f"{type(exc).__name__}: {str(exc)[:100]}"))
        parts.append(("negative control: each declared synthetic master played backwards does not match the source audio",
                      all(ok for ok, _ in controls), str(controls) if controls else "no synthetic master declared; source remains unmatched"))
        for v, pack in packs.items():
            r = recs.get(v)
            rj = ctx.json(pack / "render.json", {}) or {}
            rec = rj.get("audio_provenance") if isinstance(rj.get("audio_provenance"), dict) else {}
            if not r or "error" in r[0]:
                parts.append((f"{v} audio provenance recorded by the cut pipeline equals the one measured here", False, "no measurement"))
                continue
            m, doc, raw, man = r
            corr = (_num(rec.get("r")) and _num(m.get("r")) and abs(rec["r"] - m["r"]) <= 0.01) or \
                (rec.get("r") is None and m.get("r") is None and m.get("voice") == "unmatched" and m.get("matched") is False and m.get("synthetic_master") is None)
            same = (rec.get("voice") == m.get("voice") and rec.get("source_sha256") == m.get("source_sha256") and rec.get("matched") is m.get("matched")
                    and rec.get("source_file") == m.get("source_file") and corr
                    and rj.get("final_sha256") == ctx.sha(pack / "final-9x16.mp4"))
            parts.append((f"{v} audio provenance in render.json (written by the cut pipeline, bound to this final) equals the measurement made here", same,
                          f"recorded {rec.get('voice')} r {rec.get('r')}; measured {m.get('voice')} r {m.get('r')}"))
            try:
                replayed[pack] = delivered_audio(ctx, raw / doc["file"], pack, man, rj, tmp / f"final-{len(replayed)}")
                audio_ok, detail = True, "decoded final audio equals an independent source/EDL/loudnorm replay"
            except Exception as exc:
                audio_ok, detail = False, f"{type(exc).__name__}: {str(exc)[:160]}"
            parts.append((f"{v} delivered audio derives from the verified source footage and edit", audio_ok, detail))
            rights = ctx.json(pack / "rights.json", {}) or {}
            decl = " ".join(str(rights.get(k, "")) for k in ("ai_disclosure", "source", "licence"))
            says_synth = bool(TTS.search(NEG.sub("", decl)))
            if m.get("voice") == "synthetic":
                ok = says_synth and man.get("ai_generated") is True and man.get("postable") is False
                why = f"measured synthetic; rights line says synthetic {says_synth}; ai_generated {man.get('ai_generated')}; postable {man.get('postable')}"
            else:
                ok = not says_synth or (man.get("ai_generated") is True and man.get("postable") is False)
                why = f"measured {m.get('voice')} (a human voice is not provable from bytes); rights line says synthetic {says_synth}"
            if man.get("postable") is not False:
                ok = ok and not says_synth and bool(REAL_VOICE.search(decl) or recorded_phone(ctx, pack, man, rights))
            parts.append((f"{v} the declared voice, ai_generated and postable fields follow the measured provenance", ok, why))
        parts.extend(shipped_audio_parts(ctx, media, packs, replayed, tmp))
    finally:
        checklib.rmtree(tmp)
    return parts


def template_render(ctx, clip):
    man = ctx.json(clip.with_suffix("") / "manifest.json", {}) or {}
    rehearsal = False
    if not man and clip.parent.name == "footage":
        man = ctx.json(clip.parents[1] / "manifest.json", {}) or {}
        foot = man.get("footage") or {}
        rehearsal = (man.get("label") == "internal_rehearsal" and foot.get("kind") == "internal_rehearsal"
                     and foot.get("sha256") == ctx.sha(clip))
    if not contained(ctx, clip) or man.get("template") != "daily-v1" or man.get("ai_generated") is True or man.get("higgsfield") \
            or not (rehearsal or (man.get("footage") is None and man.get("label") == "no_footage")):
        return False
    if [s.get("codec_type") for s in (checklib.probe(LocalProbe(ctx), clip) or {}).get("streams", [])] != ["video"]:
        return False
    tmp = checklib.tempdir("hg6-template-")
    try:
        expected = native_replay(ctx, clip.parent, {"pipeline": "daily-v1", "rehearsal": rehearsal}, set(), tmp / "render") / "template.mp4"
        return video_digest(ctx, expected) == video_digest(ctx, clip)
    except (ValueError, OSError, TypeError, KeyError):
        return False
    finally:
        checklib.rmtree(tmp)


def generated(ctx):
    base = ctx.path("assets/generated")
    candidates = {p.parent for p, pr in media_inventory(ctx, base) if moving_image(p, pr)}
    candidates.update(p.parent for p in base.rglob("*") if p.is_file() and p.name in ("job.json", "intent.json", "weekly-cap.json"))
    for p in ctx.path("assets").rglob("manifest.json"):
        man = ctx.json(p, {}) or {}
        if man.get("ai_generated") is True or man.get("higgsfield"):
            candidates.add(p.parent)
    result = []
    for g in sorted(candidates):
        clips = generation_videos(ctx, g)
        man = ctx.json(g / "manifest.json", {}) or {}
        marked = any((g / name).is_file() for name in ("job.json", "intent.json", "weekly-cap.json")) \
            or bool(man.get("higgsfield")) or man.get("ai_generated") is True
        staged = bool(clips) and not marked
        for clip in clips if staged else []:
            if template_render(ctx, clip):
                continue
            verified = False
            for pack in clip.parents:
                if pack != base and base not in pack.parents:
                    break
                try:
                    man = ctx.json(pack / "manifest.json", {}) or {}
                    if pack == g and (g / "source.json").is_file():
                        man = {"inputs": [{"role": "source-footage", "path": clip.name, "sha256": ctx.sha(clip)}]}
                    src, doc = _source(ctx, pack, man)
                    verified = (doc.get("kind") in ("phone_footage", "phone", "screen_recording")
                              and ctx.sha(src) == ctx.sha(clip)
                              and not any((src.parent / name).is_file() for name in ("job.json", "intent.json")))
                except (ValueError, OSError, TypeError):
                    continue
                if verified:
                    break
            staged = staged and verified
        if not staged:
            result.append(g)
    return result


def generation_videos(ctx, g):
    return [p for p, pr in media_inventory(ctx, g) if p.parent == g and moving_image(p, pr)]


def replay_proxy(ctx, src, dst, pipeline):
    if pipeline == "cut":
        for vb in (650, 480, 340):
            _ff(ctx, ["-v", "error", "-i", src, "-vf", "scale=480:854:flags=lanczos,setsar=1", "-c:v", "libx264", "-preset", "slow",
                      "-b:v", f"{vb}k", "-maxrate", f"{int(vb * 1.4)}k", "-bufsize", f"{vb * 2}k", "-pix_fmt", "yuv420p", "-r", "30",
                      "-c:a", "aac", "-b:a", "48k", "-ac", "1", "-movflags", "+faststart", dst])
            if dst.stat().st_size <= 4_000_000:
                return
        raise ValueError("replayed cut proxy exceeds its size limit")
    _ff(ctx, ["-v", "error", "-i", src, "-vf", "scale=480:-2:flags=lanczos", "-c:v", "libx264", "-preset", "slow", "-crf", "30",
              "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "64k", "-ac", "2", "-movflags", "+faststart", dst])


def visual_parts(ctx, tmp, media=None):
    tmp.mkdir(parents=True, exist_ok=True)
    jobs, bad = [], {"generated": [], "Day 1": [], "shipped": []}
    counts = {k: 0 for k in bad}

    def frames(group, src, times, questions):
        counts[group] += 1
        ctx.sha(src)
        for t in times:
            ref = f"hg6-frame-{len(jobs)}"
            png = tmp / f"{ref}.png"
            if _grab(ctx, src, t, png):
                jobs.append((group, ref, png, questions))
            else:
                bad[group].append(f"{ctx.rel(src)} sample {t:.2f}: decode failed")

    for g in generated(ctx):
        for clip in generation_videos(ctx, g) or [g / "clip.mp4"]:
            pr = checklib.probe(ctx, clip) or {}
            dur = float((pr.get("format") or {}).get("duration") or 0)
            streams = [s.get("codec_type") for s in pr.get("streams", [])]
            if streams != ["video"]:
                bad["generated"].append(f"{ctx.rel(clip)}: missing video or an audio stream")
            if not _num(dur) or dur <= 0:
                bad["generated"].append(f"{ctx.rel(clip)}: no duration")
            else:
                frames("generated", clip, [(i + .5) / 5 for i in range(5)], Q)
    for v in daylib.versions(ctx):
        q = {k: Q[k] for k in ("genperson", "genui")}
        final = ctx.path(daylib.rel(v, "final-9x16.mp4"))
        pr = checklib.probe(ctx, final) or {}
        if sum(s.get("codec_type") == "video" for s in pr.get("streams", [])) != 1:
            bad["Day 1"].append(f"{ctx.rel(final)}: exactly one video stream is required")
            continue
        dur = float((pr.get("format") or {}).get("duration") or 0)
        if not _num(dur) or dur <= 0:
            bad["Day 1"].append(f"{ctx.rel(final)}: no duration")
            continue
        frames("Day 1", final, [(i + .5) / 4 for i in range(4)], q)
    base = ctx.O
    for p in sorted(base.rglob("*")):
        if p.is_symlink() and p.is_dir():
            bad["shipped"].append(f"{p.relative_to(base)}: directory symlink hides inventory")
    for p, pr in media_inventory(ctx) if media is None else media:
        if not checklib.video_stream(pr or {}) and p.suffix.lower() not in VIDEO | IMAGE:
            continue
        pr = pr or {}
        streams = [s for s in pr.get("streams", []) if s.get("codec_type") == "video"]
        if len(streams) != 1:
            bad["shipped"].append(f"{ctx.rel(p)}: exactly one image/video stream is required")
            continue
        vs = streams[0]
        duration = float((pr.get("format") or {}).get("duration") or 0)
        animated = moving_image(p, pr) or p.suffix.lower() == ".gif" or str(vs.get("nb_frames", "1")) != "1" or duration > 0
        if animated and (not _num(duration) or duration <= 0):
            bad["shipped"].append(f"{ctx.rel(p)}: no duration for moving image")
            continue
        times = [(i + .5) / 5 for i in range(5)] if animated else [0]
        frames("shipped", p, times, {k: Q[k] for k in ("genperson", "genui")})
    with ThreadPoolExecutor(max_workers=6) as ex:
        answers = list(ex.map(lambda j: (j, checklib.jev_noul({j[1]: j[2]}, j[3])), jobs))
    for (group, ref, _, questions), ans in answers:
        if not isinstance(ans, dict) or any(not _num(ans.get(k)) or not 0 <= ans[k] <= .2 for k in questions):
            bad[group].append(f"{ref}: flagged or missing Jev answer")
    return [(f"fresh Jev frames from every {group} file find no generated person or product UI",
             counts[group] > 0 and not bad[group], f"{counts[group]} files; failures {bad[group][:4]}") for group in bad]


def job_part(ctx, gens, media=None):
    by_id, by_sha, by_asset, bad, n, shipped = {}, {}, {}, [], 0, 0
    lineage, decoded, by_video, clips = {}, {}, None, {}

    def digest(path):
        sha = ctx.sha(path)
        if not sha:
            raise ValueError("video lineage source is missing")
        if sha not in decoded:
            decoded[sha] = video_digest(ctx, path)
        return decoded[sha]

    for g in gens:
        job = ctx.json(g / "job.json", {}) or {}
        jid = job.get("id")
        if not isinstance(jid, str) or not jid.strip() or jid in by_id:
            bad.append(f"{ctx.rel(g)}: missing or duplicate job ID")
        else:
            by_id[jid] = (g, job)
        intent = ctx.json(g / "intent.json", {}) or {}
        videos = generation_videos(ctx, g)
        clips[g] = next((p for p in videos if ctx.sha(p) == intent.get("clip_sha256")), g / "clip.mp4")
        prompt, credits, sha = (job.get("params") or {}).get("prompt"), intent.get("credits"), ctx.sha(clips[g])
        ok = (isinstance(prompt, str) and bool(prompt.strip()) and hashlib.sha256(prompt.encode()).hexdigest() == intent.get("prompt_sha256")
              and _num(credits) and credits >= 0 and jid == intent.get("job_id") and bool(sha) and sha == intent.get("clip_sha256")
              and all(contained(ctx, p) and ctx.sha(p) == sha for p in videos))
        cap = ctx.json(g / "weekly-cap.json", None)
        if cap is not None:
            ok = ok and cap.get("job_id") == jid and _num(cap.get("measured_credits")) and cap["measured_credits"] == credits
        if not ok:
            bad.append(f"{ctx.rel(g)}: generated clip lacks consistent job, numeric cost, prompt or intent")
        if sha:
            by_sha.setdefault(sha, set()).add(jid)
        asset = (ctx.json(g / "manifest.json", {}) or {}).get("asset_id")
        if isinstance(asset, str) and asset:
            if asset in by_asset:
                bad.append(f"{ctx.rel(g)}: duplicate generated asset ID")
            by_asset[asset] = jid
    output_manifests = sorted(ctx.O.rglob("manifest.json"))
    manifests = output_manifests + [g / "manifest.json" for g in gens if (g / "manifest.json").is_file()]
    for p in manifests:
        man = ctx.json(p, {}) or {}
        refs = set()
        for h in man.get("higgsfield") or []:
            n += 1
            shipped += p in output_manifests
            found = by_id.get(h.get("job_id")) if isinstance(h, dict) else None
            if not found:
                bad.append(f"{ctx.rel(p)}: no unique generated clip/job record")
                continue
            refs.add(h["job_id"])
            g, job = found
            intent = ctx.json(g / "intent.json", {}) or {}
            prompt, credits = h.get("prompt"), h.get("credits")
            ok = (isinstance(prompt, str) and bool(prompt.strip()) and prompt == (job.get("params") or {}).get("prompt")
                  and _num(credits) and credits >= 0 and credits == intent.get("credits"))
            if not ok:
                bad.append(f"{ctx.rel(p)}: job ID, numeric cost, prompt or clip bytes disagree with job/intent")
        if p not in output_manifests:
            if (ctx.json(p.parent / "job.json", {}) or {}).get("id") not in refs:
                bad.append(f"{ctx.rel(p)}: generated manifest omits its own job")
            continue
        used, sources, footage = set(), set(), None
        for e in (man.get("inputs") or []) + (man.get("hook_media") or []):
            if not isinstance(e, dict):
                bad.append(f"{ctx.rel(p)}: malformed generated-use evidence")
                continue
            entry_jobs = set(by_sha.get(e.get("sha256"), set()))
            if e.get("asset_id") in by_asset:
                entry_jobs.add(by_asset[e["asset_id"]])
            name = e.get("path") or e.get("file")
            if isinstance(name, str) and name:
                src = (ctx.root if e in (man.get("hook_media") or []) else p.parent) / name
                entry_jobs.update(by_sha.get(ctx.sha(src), set()))
                for g in gens:
                    if src.resolve() == clips[g].resolve():
                        entry_jobs.add((ctx.json(g / "job.json", {}) or {}).get("id"))
                if moving_image(src, checklib.probe(LocalProbe(ctx), src)) or entry_jobs:
                    if not contained(ctx, src) or not ctx.sha(src) or ctx.sha(src) != e.get("sha256"):
                        bad.append(f"{ctx.rel(p)}: video input is missing, outside the engine/assets root or changed")
                    elif not entry_jobs:
                        try:
                            if man.get("pipeline") == "product":
                                if footage is None:
                                    footage = product_sources(ctx, p.parent, man)
                                recorded = src.resolve() if src.resolve() in footage else None
                            else:
                                recorded, _ = _source(ctx, p.parent, man)
                            if recorded != src.resolve():
                                raise ValueError("video input is not the verified source footage")
                            sources.add(recorded)
                        except (ValueError, OSError, TypeError):
                            bad.append(f"{ctx.rel(p)}: video input has no verified source/job lineage")
            if any(j in by_id and e.get("sha256") != ctx.sha(clips[by_id[j][0]]) for j in entry_jobs):
                bad.append(f"{ctx.rel(p)}: shipped generated input hash disagrees with its job")
            for j in entry_jobs:
                if j in by_id and contained(ctx, clips[by_id[j][0]]) and e.get("sha256") == ctx.sha(clips[by_id[j][0]]):
                    sources.add(clips[by_id[j][0]].resolve())
            used.update(entry_jobs)
        rights = ctx.json(p.parent / "rights.json", {}) or man.get("rights") or {}
        used.update(rights.get("job_ids") or [])
        if not used <= refs:
            bad.append(f"{ctx.rel(p)}: shipped generated uses lack matching job references")
        lineage[p.parent] = sources
    work = checklib.tempdir("hg6-video-")
    verified, renders, pending = set(), {}, set()

    def prove(path):
        nonlocal by_video
        if path in verified:
            return
        if path in pending:
            raise ValueError("cyclic video provenance")
        pending.add(path)
        sha, pack = ctx.sha(path), owner(ctx, path)
        man = (ctx.json(pack / "manifest.json", {}) or {}) if pack else {}
        outputs = [e for e in man.get("outputs", []) if isinstance(e, dict) and isinstance(e.get("path"), str)
                   and (pack / e["path"]).resolve() == path.resolve()]
        if ctx.root.resolve() not in path.resolve().parents or len(outputs) != 1 or not sha or outputs[0].get("sha256") != sha:
            raise ValueError("shipped video lacks a contained, uniquely hashed output")
        jobs, derived = by_sha.get(sha, set()), False
        if not jobs:
            if by_video is None:
                by_video = {}
                for g in gens:
                    by_video.setdefault(digest(clips[g]), set()).update(by_sha.get(ctx.sha(clips[g]), set()))
            jobs = by_video.get(digest(path), set())
        derived = bool(jobs) or any(sha == ctx.sha(src) or digest(path) == digest(src) for src in lineage.get(pack, set()))
        refs = {h.get("job_id") for h in man.get("higgsfield", []) if isinstance(h, dict)}
        if not jobs <= refs:
            raise ValueError("shipped generated clip has no owning job reference")
        if not derived:
            pipeline, film = man.get("pipeline"), None
            if pipeline == "cut" and path == pack / "proxy-480.mp4":
                film = pack / "final-9x16.mp4"
            elif pipeline == "product":
                scenes = bound_doc(ctx, pack, man, "scenes.json")
                matches = [f for f in scenes["formats"].values() if path.name == f.get("render", {}).get("proxy", {}).get("file")]
                if len(matches) == 1:
                    film = pack / matches[0]["render"]["output"]
                    if film.parent != pack or path.parent != pack:
                        raise ValueError("product proxy/film is outside its pack")
            if film:
                prove(film)
                expected = work / f"proxy-{len(verified)}.mp4"
                replay_proxy(ctx, film, expected, pipeline)
            else:
                if pack not in renders:
                    renders[pack] = None
                    renders[pack] = native_replay(ctx, pack, man, lineage.get(pack, set()), work / f"render-{len(renders)}")
                if renders[pack] is None:
                    raise ValueError("independent video replay failed for this pack")
                expected = renders[pack] / path.relative_to(pack)
            if digest(expected) != digest(path):
                raise ValueError("shipped video differs from independent edit/render replay")
        pending.remove(path)
        verified.add(path)

    try:
        for path, pr in media_inventory(ctx) if media is None else media:
            if moving_image(path, pr):
                try:
                    prove(path)
                except Exception as exc:
                    bad.append(f"{ctx.rel(path)}: {type(exc).__name__}: {str(exc)[:160]}")
    finally:
        checklib.rmtree(work)
    return ("every generated clip and shipped use has a numeric cost and prompt consistent with its job, intent and manifest references",
            shipped >= 1 and not bad, f"{n} records ({shipped} shipped); invalid {bad[:4]}")


def run(ctx):
    parts = []
    man = ctx.json(f"{B}/manifest.json", {}) or {}
    jf = ctx.json(f"{B}/jev-frames.json", {}) or {}
    job = ctx.json(f"{B}/job.json", {}) or {}
    intent = ctx.json(f"{B}/intent.json", {}) or {}
    cap = ctx.json(f"{B}/weekly-cap.json", {}) or {}
    clip_sha = ctx.sha(f"{B}/clip.mp4")
    parts.append(("the b-roll clip's bytes match the Jev frame record and the intent record", bool(clip_sha) and jf.get("clip_sha256") == clip_sha == intent.get("clip_sha256"), f"clip {str(clip_sha)[:12]}"))
    frames = jf.get("frames", [])
    drift = [f.get("file") for f in frames if not f.get("png_sha256") or ctx.sha(f"{B}/frames/{f.get('file')}") != f.get("png_sha256")]
    worst = max([f.get("person", 1) for f in frames] + [0]), max([f.get("ui", 1) for f in frames] + [0]), min([f.get("scene", 0) for f in frames] + [1])
    parts.append(("recorded Jev frame scan: 5 frames, each re-hashes, person 0.2 or less, UI 0.2 or less, scene 0.5 or more",
                  len(frames) >= 5 and not drift and worst[0] <= 0.2 and worst[1] <= 0.2 and worst[2] >= 0.5, f"{len(frames)} frames; changed {drift}; worst person {worst[0]}, ui {worst[1]}, scene min {worst[2]}"))
    pr = checklib.probe(ctx, f"{B}/clip.mp4") or {}
    streams = [s.get("codec_type") for s in pr.get("streams", [])]
    parts.append(("the clip has no audio stream (no generated voice), checked with ffprobe here", streams == ["video"], str(streams)))
    h = (man.get("higgsfield") or [{}])[0]
    prompt = (job.get("params") or {}).get("prompt", "")
    parts.append(("the generated clip names its job ID, cost and prompt, and the job record, intent and manifest agree",
                  bool(h.get("job_id")) and h.get("job_id") == job.get("id") == intent.get("job_id") == cap.get("job_id") and _num(h.get("credits")) and _num(intent.get("credits")) and _num(cap.get("measured_credits")) and h.get("credits") == intent.get("credits") == cap.get("measured_credits")
                  and bool(prompt) and h.get("prompt") == prompt and hashlib.sha256(prompt.encode()).hexdigest() == intent.get("prompt_sha256") and "no people" in prompt.lower(),
                  f"job {h.get('job_id')}, {h.get('credits')} credits, prompt {len(prompt)} chars"))
    media = media_inventory(ctx)
    tmp = checklib.tempdir("hg6-")
    try:
        parts.extend(visual_parts(ctx, tmp, media))
        parts.append(job_part(ctx, generated(ctx), media))
    finally:
        checklib.rmtree(tmp)
    voice = []
    for v in daylib.versions(ctx):
        m = ctx.json(daylib.rel(v, "manifest.json"), {}) or {}
        r = ctx.json(daylib.rel(v, "rights.json"), {}) or {}
        decl = " ".join(str(r.get(k, "")) for k in ("ai_disclosure", "source", "licence"))
        synth = bool(TTS.search(NEG.sub("", decl)))
        if synth and not (m.get("ai_generated") is True and m.get("postable") is False):
            voice.append(f"{v}: synthetic voice not declared or postable")
        if m.get("postable") is not False:
            au = checklib.audio_stream(checklib.probe(ctx, daylib.rel(v, "final-9x16.mp4")) or {})
            if au and (synth or not (REAL_VOICE.search(decl) or recorded_phone(ctx, ctx.path(daylib.rel(v)), m, r))):
                voice.append(f"{v}: postable with audio and no recorded-voice line")
    parts.append(("a pack with a synthetic voice declares it (ai_generated true) and is marked not postable; a postable pack with audio states a recorded voice", not voice, f"{voice[:3]}"))
    parts.extend(provenance_parts(ctx, media))
    for v in daylib.versions(ctx):
        ap = [e for e in checklib.qc_checks(daylib.qc_for(ctx, v), "D6") if e.get("id") == "rules.ai_person"]
        parts.append((f"{v} qc.json rule 'no AI-generated person' (Jev, rules.ai_person) passes", bool(ap) and all(e.get("pass") for e in ap), str(ap[0].get("value")) if ap else "no entry"))
    return ctx.all_of(parts)
