"""D3: re-transcribe and independently align the final audio; measure every caption's pixels and cue files."""
import csv
import difflib
import hashlib
import html
import io
import json
import math
import os
import re
import statistics
import sys
import time
import wave
from pathlib import Path

from verify import checklib, daylib


def ts(s):
    """WebVTT timestamp: hh:mm:ss.ttt or mm:ss.ttt."""
    m = re.fullmatch(r"(?:(\d{2,}):)?(\d{2}):(\d{2}\.\d{3})", s)
    if not m or int(m[2]) >= 60 or float(m[3]) >= 60:
        raise ValueError("invalid WebVTT timestamp")
    return int(m[1] or 0) * 3600 + int(m[2]) * 60 + float(m[3])


def cues(text):
    out = []
    blocks = re.split(r"\n(?:[ \t]*\n)+", text.lstrip("\ufeff").replace("\r\n", "\n").strip())
    if not blocks or not re.match(r"^WEBVTT(?:[ \t\n]|$)", blocks[0]):
        raise ValueError("missing WebVTT header")
    for blk in blocks[1:]:
        lines = blk.splitlines()
        if not lines:
            continue
        if re.match(r"^(?:NOTE|STYLE|REGION)(?:[ \t]|$)", lines[0]):
            continue
        i = 0 if "-->" in lines[0] else 1
        m = re.fullmatch(r"(\S+)[ \t]+-->[ \t]+(\S+)(?:[ \t]+.*)?", lines[i]) if i < len(lines) else None
        if not m or not lines[i + 1:]:
            raise ValueError("invalid WebVTT cue")
        out.append((ts(m[1]), ts(m[2]), lines[i + 1:]))
    return out


def wer(ref, hyp):
    d = list(range(len(hyp) + 1))
    for i, r in enumerate(ref, 1):
        prev, d[0] = d[0], i
        for j, h in enumerate(hyp, 1):
            cur = min(d[j] + 1, d[j - 1] + 1, prev + (r != h))
            prev, d[j] = d[j], cur
    return d[len(hyp)] / max(1, len(ref))


def visible(s):
    return " ".join(html.unescape(re.sub(r"<[^>]*>", "", s)).split())


def norm(s):
    return re.findall(r"[a-z0-9']+", visible(s).lower().replace("’", "'"))


def ctc_runtime():
    """Reuse installed dependencies and local weights; acceptance never provisions them."""
    import importlib.util
    modules = ("torch", "transformers", "numpy")
    python = Path(sys.executable) if all(importlib.util.find_spec(m) for m in modules) else None
    cache = Path(os.environ.get("UV_CACHE_DIR", Path.home() / ".cache/uv"))
    if python is None:
        for cfg in sorted(cache.glob("archive-v0/*/pyvenv.cfg"), key=lambda p: p.stat().st_mtime, reverse=True):
            candidate = cfg.parent / "bin/python"
            if candidate.is_file() and any(all((site / m / "__init__.py").is_file() for m in modules)
                                          for site in cfg.parent.glob("lib/python*/site-packages")):
                python = candidate
                break
    hub = Path(os.environ.get("HF_HUB_CACHE", Path(os.environ.get("HF_HOME", Path.home() / ".cache/huggingface")) / "hub"))
    snapshots = hub / "models--facebook--wav2vec2-base-960h/snapshots"
    for model in sorted(snapshots.glob("*"), key=lambda p: p.stat().st_mtime, reverse=True):
        if python and all((model / f).is_file() for f in ("config.json", "preprocessor_config.json", "vocab.json")) \
                and any((model / f).is_file() for f in ("model.safetensors", "pytorch_model.bin")):
            return python, model
    return None


def transcribe(ctx, v, tmp):
    """Whisper supplies words; CTC aligns them to the audio without caption or EDL times. No timing fallback."""
    from cut import common as cm
    runtime = ctc_runtime()
    if runtime is None:
        return None
    python, model_dir = runtime
    env = {k: str(tmp / name) for k, name in (
        ("UV_CACHE_DIR", "uv"), ("UV_PYTHON_INSTALL_DIR", "python"), ("HF_HOME", "hf"),
        ("HF_HUB_CACHE", "hf/hub"), ("HF_XET_CACHE", "hf/xet"), ("HF_ASSETS_CACHE", "hf/assets"),
        ("TRANSFORMERS_CACHE", "hf/hub"), ("TORCH_HOME", "torch"), ("XDG_CACHE_HOME", "cache"))}
    env.update(TMPDIR=str(tmp), TMP=str(tmp), TEMP=str(tmp), PYTHONDONTWRITEBYTECODE="1", HF_HUB_DISABLE_TELEMETRY="1",
               HF_HUB_OFFLINE="1", TRANSFORMERS_OFFLINE="1", OMP_NUM_THREADS="4", MKL_NUM_THREADS="4", TOKENIZERS_PARALLELISM="false")
    wav, stem = tmp / f"{v}.wav", tmp / f"{v}.w"
    a = ctx.sh(["ffmpeg", "-nostdin", "-loglevel", "error", "-y", "-i", str(ctx.path(daylib.rel(v, "final-9x16.mp4"))), "-vn", "-ac", "1", "-ar", "16000",
                "-c:a", "pcm_s16le", str(wav)], timeout=120, cache=False, env=env)
    if not a.ok or not wav.is_file():
        return None
    # Same-run inference is reusable only for byte-identical decoded audio, including failed attempts.
    memo = tmp / ("heard-" + hashlib.sha256(wav.read_bytes()).hexdigest() + ".json")
    if memo.is_file():
        return json.loads(memo.read_text())
    memo.write_text("null")
    try:
        model = str(cm.whisper_model())
    except Exception:  # noqa: BLE001 - no model: the transcript is missing, the part fails
        return None
    argv = ["whisper-cli", "-m", model, "-f", str(wav), "-l", "en", "-otxt", "-of", str(stem), "-np", "-nt"]
    w = ctx.sh(argv, timeout=300, cache=False, env=env)
    if not w.ok and not w.timed_out:
        w = ctx.sh([*argv, "-ng"], timeout=300, cache=False, env=env)
    txt = Path(str(stem) + ".txt")
    if not w.ok or not txt.is_file():
        return None
    text = re.sub(r"\[[^\]]*\]|\([^)]*\)", " ", txt.read_text(encoding="utf-8", errors="replace"))
    ref = norm(text)
    if not ref:
        return None
    with wave.open(str(wav), "rb") as audio:
        duration = audio.getnframes() / audio.getframerate()
    jobs, output = tmp / f"{v}.ctc.json", tmp / f"{v}.aligned.json"
    jobs.write_text(json.dumps({"wav": str(wav), "chunks": [{"id": 0, "start": 0, "end": duration, "words": ref}]}))
    worker = Path(cm.__file__).with_name("ctc_worker.py")
    code = ("import runpy,sys; worker,model,jobs,out=sys.argv[1:]; main=runpy.run_path(worker)['main']; "
            "main.__globals__['MODEL']=model; sys.argv=[worker,jobs,out]; raise SystemExit(main())")
    r = ctx.sh([str(python), "-c", code, str(worker), str(model_dir), str(jobs), str(output)], timeout=180, cache=False, env=env)
    if not r.ok or not output.is_file():
        return None
    spans = json.loads(output.read_text())["chunks"][0]["words"]
    if len(spans) != len(ref) or any(not s or len(s) != 2 or not all(math.isfinite(t) for t in s)
                                     or not 0 <= s[0] < s[1] <= duration for s in spans):
        return None
    if any(a[1] > b[0] for a, b in zip(spans, spans[1:])):
        return None
    heard = {"text": text, "words": [{"w": w, "s": s, "e": e} for w, (s, e) in zip(ref, spans)]}
    memo.write_text(json.dumps(heard))
    return heard


def align(ref, hyp):
    """Edit alignment from each caption token to its spoken occurrence, including substitutions."""
    d = [list(range(len(hyp) + 1))]
    for i, r in enumerate(ref, 1):
        row = [i]
        for j, h in enumerate(hyp, 1):
            row.append(min(d[i - 1][j] + 1, row[-1] + 1, d[i - 1][j - 1] + (r != h)))
        d.append(row)
    i, j, paired = len(ref), len(hyp), {}
    while i or j:
        if i and j and d[i][j] == d[i - 1][j - 1] + (ref[i - 1] != hyp[j - 1]):
            paired[j - 1] = i - 1
            i, j = i - 1, j - 1
        elif i and d[i][j] == d[i - 1][j] + 1:
            i -= 1
        else:
            j -= 1
    return paired


def speech_parts(v, cs, heard, rendered=None, rendered_text=None):
    words = (heard or {}).get("words", [])
    ref = [w["w"] for w in words]
    tokens = [(ci, w) for ci, (_, _, ls) in enumerate(cs) for w in norm(" ".join(ls))]
    hyp = [w for _, w in tokens]
    paired = align(ref, hyp)
    starts = {ci: j for j, (ci, _) in reversed(list(enumerate(tokens)))}
    rendered = rendered or {}
    offsets = sorted(round(abs(rendered[ci][0] - words[paired[j]]["s"]), 9)
                     for ci, j in starts.items() if j in paired and ci in rendered)
    med = round(statistics.median(offsets), 9) if offsets else None
    p95 = offsets[min(len(offsets) - 1, int(.95 * len(offsets)))] if offsets else None
    timing = bool(offsets) and len(offsets) == len(cs) and med <= .080 and p95 <= .200
    tail = norm(re.split(r"(?<=[.!?])\s+", (heard or {}).get("text", "").strip())[-1])
    covered = {ri for j, ri in paired.items() if tokens[j][0] in rendered
               and rendered[tokens[j][0]][0] <= words[ri]["e"] and rendered[tokens[j][0]][1] >= words[ri]["s"]}
    last = words[-1]["e"] if words else 0
    final_words = set(range(len(ref) - len(tail), len(ref)))
    tail_cue = norm(" ".join(cs[-1][2])) if cs else []
    said_last = bool(tail_cue) and bool(ref) and wer(ref[-len(tail_cue):], tail_cue) <= .25
    ending = bool(cs) and bool(final_words) and final_words <= covered and last > 0 and len(cs) - 1 in rendered \
        and rendered[len(cs) - 1][0] <= last <= rendered[len(cs) - 1][1] + .05 and said_last
    e = wer(ref, hyp)
    read = [w for ci in range(len(cs)) for w in norm((rendered_text or {}).get(ci, ""))]
    rendered_error = wer(ref, read)
    return [
        (f"{v} re-transcribing the render here (whisper-cli) gives WER 2% or less against the captions", bool(ref) and e <= .02,
         f"{e:.3%} over {len(ref)} heard words, {len(cs)} cues" if heard else "transcription or independent alignment failed"),
        (f"{v} caption timing against independently aligned speech: median 80 ms or less and p95 200 ms or less, every cue measured",
         timing, f"{len(offsets)}/{len(cs)} rendered onsets; median {med}; p95 {p95}"),
        (f"{v} the last spoken sentence is covered at its independently aligned occurrence",
         ending, f"last cue ends {cs[-1][1] if cs else None}, last heard word ends {last}; {len(final_words - covered)} final sentence words uncovered"),
        (f"{v} independently read rendered captions have WER 2% or less against the final audio",
         bool(ref) and len(rendered_text or {}) == len(cs) and bool(read) and rendered_error <= .02,
         f"{rendered_error:.3%} over {len(ref)} heard words"),
    ]


def text_lines(ctx, img, png):
    """Locate text on the entire frame; TSV line IDs group dots and stems on one baseline."""
    from PIL import Image
    from verify import capmeasure as cm
    Image.fromarray(img).save(png)
    r = ctx.sh([cm.TESS, str(png), "-", "--psm", "11", "tsv"], timeout=60, cache=False)
    if not r.ok:
        raise checklib.MeasureError("full-frame caption OCR failed")
    groups = {}
    for w in csv.DictReader(io.StringIO(r.stdout if r.stdout is not None else r.out), delimiter="\t"):
        if w["level"] != "5" or not w["text"].strip():
            continue
        x, y, width, height = (int(w[k]) for k in ("left", "top", "width", "height"))
        if not (0 <= x < x + width <= img.shape[1] and 0 <= y < y + height <= img.shape[0]):
            raise checklib.MeasureError("invalid full-frame OCR bounds")
        key = tuple(w[k] for k in ("page_num", "block_num", "par_num", "line_num"))
        groups.setdefault(key, []).append((w["text"], (x, y, x + width, y + height)))
    rows = []
    for ws in sorted(groups.values(), key=lambda ws: min(w[1][1] for w in ws)):
        b = bounds([box for _, box in ws])
        for row in rows:
            a = bounds([box for _, box in row])
            if abs(a[3] - b[3]) <= .3 * max(a[3] - a[1], b[3] - b[1]) and min(a[3], b[3]) > max(a[1], b[1]):
                row.extend(ws)
                row.sort(key=lambda w: w[1][0])
                break
        else:
            rows.append(ws)
    return rows


def bounds(boxes):
    return (min(b[0] for b in boxes), min(b[1] for b in boxes), max(b[2] for b in boxes), max(b[3] for b in boxes))


def matching_lines(lines, want):
    from verify import capmeasure as cm
    boxes = [bounds([b for _, b in ws]) for ws in lines]
    selected = set()
    for i in range(len(lines)):
        words = []
        for j in range(i, len(lines)):
            if j > i:
                a, b = boxes[j - 1], boxes[j]
                if b[1] - a[3] > 1.5 * max(a[3] - a[1], b[3] - b[1]) or min(a[2], b[2]) <= max(a[0], b[0]):
                    break
            words.extend(w for w, _ in lines[j])
            if difflib.SequenceMatcher(None, cm._squash(" ".join(words)), cm._squash(want)).ratio() >= cm.OCR_READ:
                selected.update(range(i, j + 1))
    return selected


def caption_stats(L, lines, want):
    """Keep band text and every full-frame occurrence of this cue, including duplicates."""
    import numpy as np
    from verify import capmeasure as cm
    boxes = [bounds([b for _, b in ws]) for ws in lines]
    selected = matching_lines(lines, want) | {i for i, b in enumerate(boxes) if b[1] < cm.BAND[3] + cm.BELOW_BAND and b[3] > cm.BAND[2]}
    measured, heights, contrasts, glyphs = [], [], [], []
    for i in sorted(selected):
        ink_boxes = []
        for word, (x0, y0, x1, y1) in lines[i]:
            region = L[y0:y1, x0:x1]
            ys, xs = np.nonzero(region > cm.TEXT_LUM)
            if not len(xs):
                return None
            box = (x0 + int(xs.min()), y0 + int(ys.min()), x0 + int(xs.max()) + 1, y0 + int(ys.max()) + 1)
            ink_boxes.append(box)
            glyphs.append((word, L[box[1]:box[3], box[0]:box[2]] > cm.TEXT_LUM))
            foreground = region[region > cm.TEXT_LUM]
            around = L[max(0, y0 - 24):min(L.shape[0], y1 + 24), max(0, x0 - 24):min(L.shape[1], x1 + 24)]
            background = around[~cm._dilate(around > cm.TEXT_LUM, 4)]
            if foreground.size < 50 or background.size < 50:
                return None
            contrasts.append(float((np.percentile(foreground, 5) + .05) / (np.percentile(background, 95) + .05)))
        box = bounds(ink_boxes)
        heights.append(box[3] - box[1])
        measured.extend(ink_boxes)
    if not measured:
        return None
    text = " ".join(w for i in sorted(selected) for w, _ in lines[i])
    return {"box": bounds(measured), "rows": len(heights), "heights": heights, "contrast": min(contrasts), "text": text, "glyphs": glyphs}


def font_faces(ctx):
    """Local font bytes are candidates; glyph shape, not the declared CSS size, selects the face."""
    from PIL import ImageFont
    from fontTools.ttLib import TTFont
    paths = sorted(p for p in (ctx.root / "05-brand/fonts").glob("*") if p.suffix in {".ttf", ".otf", ".woff2"})
    paths += [p for p in (Path("/System/Library/Fonts/Supplemental/Arial.ttf"),
                          Path("/System/Library/Fonts/Supplemental/Arial Bold.ttf"),
                          Path("/usr/share/fonts/truetype/liberation2/LiberationSans-Regular.ttf")) if p.is_file()]
    faces = []
    for path in paths:
        ctx.sha(path)
        with TTFont(path) as ft:
            ft.flavor = None
            data = io.BytesIO()
            ft.save(data)
            axes = ft["fvar"].axes if "fvar" in ft else []
            for weight in (400, 500, 700) if any(a.axisTag == "wght" for a in axes) else (None,):
                font = ImageFont.truetype(io.BytesIO(data.getvalue()), 56)
                values = [weight if a.axisTag == "wght" else a.defaultValue for a in axes]
                if values:
                    font.set_variation_by_axes(values)
                faces.append((font, values))
    return faces


def font_px(glyphs, faces):
    """Fit each observed word to rasterised font metrics; unidentified glyphs fail closed."""
    import numpy as np
    sizes = []
    for word, ink in glyphs:
        best = (0., 0)
        for base, axes in faces:
            mask = np.asarray(base.getmask(word)).reshape(base.getmask(word).size[::-1]) > 124
            ys, xs = np.nonzero(mask)
            if not len(xs):
                continue
            estimate = round(56 * ink.shape[1] / (xs.max() - xs.min() + 1))
            for size in range(max(1, estimate - 2), max(1, estimate) + 3):
                font = base.font_variant(size=size)
                if axes:
                    font.set_variation_by_axes(axes)
                glyph = font.getmask(word)
                mask = np.asarray(glyph).reshape(glyph.size[::-1]) > 124
                ys, xs = np.nonzero(mask)
                if not len(xs):
                    continue
                mask = mask[ys.min():ys.max() + 1, xs.min():xs.max() + 1]
                h, w = min(mask.shape[0], ink.shape[0]), min(mask.shape[1], ink.shape[1])
                score = float(2 * (mask[:h, :w] & ink[:h, :w]).sum() / (mask.sum() + ink.sum()))
                if score > best[0]:
                    best = (score, size)
        if best[0] < .85:
            return None
        sizes.append(best[1])
    return min(sizes) if sizes else None


def caption_parts(ctx, v, cs, tmp, samples=None, rendered_text=None):
    import numpy as np
    from PIL import Image
    from verify import capmeasure as cm
    frames, sizes, reads, outside, missing, text = [], [], [], [], [], {}
    faces = font_faces(ctx)
    for n, (a, b, lines) in enumerate(cs):
        png = tmp / f"{v}-{n}.png"
        r = ctx.sh(["ffmpeg", "-nostdin", "-loglevel", "error", "-y", "-ss", f"{(a + b) / 2:.3f}", "-i",
                    str(ctx.path(daylib.rel(v, "final-9x16.mp4"))), "-frames:v", "1", str(png)], timeout=60, cache=False)
        if not r.ok or not png.is_file():
            raise checklib.MeasureError("could not decode caption frame")
        with Image.open(png) as image:
            img = np.asarray(image.convert("RGB"))
        if img.shape[:2] != (1920, 1080):
            raise checklib.MeasureError("caption frame is not 1080x1920")
        L = cm.lum(img)
        want = visible(" ".join(lines))
        st = caption_stats(L, text_lines(ctx, img, tmp / f"{v}-locate{n}.png"), want)
        reads.append(cm._ocr(ctx, img, tmp / f"{v}-ocr{n}.png", want, (a + b) / 2, st["box"] if st else None))
        if st is None:
            missing.append(n)
            continue
        frames.append(st)
        text[n] = st["text"]
        if rendered_text is not None:
            rendered_text[n] = st["text"]
        if samples is not None:
            samples[n] = st["box"]
        sizes.append(font_px(st["glyphs"], faces))
        x0, y0, x1, y1 = st["box"]
        if x0 < cm.BAND[0] - cm.BAND_TOL or x1 > cm.BAND[1] + cm.BAND_TOL or y0 < cm.BAND[2] - cm.BAND_TOL or y1 > cm.BAND[3] + cm.BAND_TOL:
            outside.append(n)
    worst = min((f["contrast"] for f in frames), default=0.)
    share = sum(r["score"] is not None and r["score"] >= cm.OCR_READ for r in reads) / max(1, len(reads))
    ocr = bool(reads) and all(r["score"] is not None and r["score"] >= .5 and r["extra"] <= cm.OCR_STRAY for r in reads) and share >= cm.OCR_SHARE
    expected = [w for _, _, ls in cs for w in norm(" ".join(ls))]
    error = wer(expected, [w for n in range(len(cs)) for w in norm(text.get(n, ""))])
    measured_sizes = [s for s in sizes if s is not None]
    return [
        (f"{v} caption box inside the safe zone in every cue's sampled frame", bool(frames) and not missing and not outside, f"outside {outside}; missing {missing}"),
        (f"{v} every caption line is 56 px or more at 1080 wide", bool(sizes) and not missing and len(measured_sizes) == len(sizes) and min(measured_sizes) >= cm.MIN_FONT_PX,
         f"minimum {min(measured_sizes, default=0)} px from fitted font metrics; {sizes.count(None)} unidentified frames"),
        (f"{v} caption text contrast 4.5:1 or better in every sampled frame", bool(frames) and not missing and worst >= cm.MIN_CONTRAST, f"worst {worst}:1"),
        (f"{v} no sampled frame shows more than two caption rows", bool(frames) and not missing and all(1 <= f["rows"] <= 2 for f in frames), ""),
        (f"{v} caption OCR reads the cue's own text in 85% of frames, with no other chunk's text", ocr, f"{share:.3f} read back"),
        (f"{v} independently read rendered captions have WER 2% or less against the VTT",
         bool(expected) and len(text) == len(cs) and error <= .02, f"{error:.3%} over {len(expected)} caption words"),
    ]


def rendered_spans(ctx, v, cs, tmp, samples):
    """Expand each midpoint only through the same independently read caption occurrence."""
    import numpy as np
    from verify import capmeasure as cm
    if not samples:
        return {}
    final = str(ctx.path(daylib.rel(v, "final-9x16.mp4")))
    p = ctx.sh(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_frames", "-show_entries",
                "frame=best_effort_timestamp_time,pkt_duration_time", "-of", "json", final], timeout=120, cache=False)
    if not p.ok:
        raise checklib.MeasureError("could not read decoded frame timestamps")
    entries = p.json()["frames"]
    times = np.array([float(f["best_effort_timestamp_time"]) for f in entries])
    if len(times) < 2 or not np.isfinite(times).all() or times[0] < 0 or not (np.diff(times) > 0).all():
        raise checklib.MeasureError("invalid decoded frame timestamps")
    raw = tmp / f"{v}-frames.gray"
    r = ctx.sh(["ffmpeg", "-nostdin", "-loglevel", "error", "-y", "-i", final, "-map", "0:v:0", "-vf", "scale=540:960",
                "-fps_mode", "passthrough", "-pix_fmt", "gray", "-f", "rawvideo", str(raw)], timeout=180, cache=False)
    if not r.ok or not raw.is_file() or raw.stat().st_size != len(times) * 540 * 960:
        raise checklib.MeasureError("could not decode every caption frame")
    video = np.memmap(raw, dtype=np.uint8, mode="r", shape=(len(times), 960, 540))
    spans, located, fingerprints = {}, {}, {}
    # Include every sampled caption's full width, so a neighbouring cue's extra words cannot be cropped away.
    box = bounds(list(samples.values()))
    top, bottom = max(0, box[1] // 2 - 8), min(960, (box[3] + 1) // 2 + 8)
    cutoff = round(255 * (1.055 * cm.TEXT_LUM ** (1 / 2.4) - .055))

    def read(index):
        if index not in fingerprints:
            fingerprints[index] = hashlib.sha256((video[index, top:bottom] > cutoff).tobytes()).digest()
        key = fingerprints[index]
        if key not in located:
            img = np.repeat(np.asarray(video[index, top:bottom])[..., None], 3, axis=2)
            located[key] = text_lines(ctx, img, tmp / f"{v}-onset-{index}.png")
        rows = located[key]
        return norm(" ".join(w for row in rows for w, _ in row))

    for ci in samples:
        a, b, _ = cs[ci]
        mid = int(np.searchsorted(times, (a + b) / 2))
        if mid >= len(times):
            continue
        anchor = read(mid)
        if not anchor:
            continue
        start, end = mid, mid + 1
        while start and read(start - 1) == anchor:
            start -= 1
        while end < len(times) and read(end) == anchor:
            end += 1
        stop = float(times[end]) if end < len(times) else float(times[-1] + float(entries[-1].get("pkt_duration_time", np.median(np.diff(times)))))
        spans[ci] = (float(times[start]), stop)
    del video
    return spans


def caption_file_parts(ctx, v, cs):
    from cut import edl, pack
    from qc import checks
    expected = edl.caption_cues(ctx.json(daylib.rel(v, "edl.json"), {}) or {})
    want = pack.phrases(expected)
    same = bool(cs) and len(cs) == len(want) and all(visible(" ".join(lines)) == " ".join(w["text"].split()) and round(abs(a - w["s"]), 9) <= .005
             and round(abs(b - w["e"]), 9) <= .005 for (a, b, lines), w in zip(cs, want))
    sch = {c["id"]: c for c in checks.schedule_checks(ctx.json(daylib.rel(v, "caption-schedule.json"), None), expected)}
    s1, s2 = sch.get("captions.schedule", {}), sch.get("captions.no_overlap", {})
    return [(f"{v} captions.vtt holds exactly the EDL cue chunks (text and times within 5 ms; same WebVTT parser throughout)", same, f"{len(cs)} blocks, expected {len(want)}"),
            (f"{v} caption-schedule.json holds exactly the cue words in order and no two chunks overlap", bool(s1.get("pass")) and bool(s2.get("pass")),
             f"{s1.get('value')}; {s2.get('value')}")]


def run(ctx):
    parts = []
    vs = daylib.versions(ctx)
    parts.append(("Day 1 has the v1 and v2 pack folders (rubric: D checks run on v1 and v2; every version present is measured)", "v1" in vs and "v2" in vs, str(vs)))
    tmp = checklib.tempdir("d3-")
    deadline, sh = time.monotonic() + 1080, ctx.sh

    def measured(argv, **kw):
        left = int(deadline - time.monotonic())
        if left <= 0:
            raise checklib.MeasureError("D3 measurement budget exhausted (1080 s); incomplete evidence fails")
        kw["timeout"] = min(kw.get("timeout", 300), left)
        return sh(argv, **kw)

    ctx.sh = measured
    try:
        for v in vs:
            try:
                cs = cues(ctx.text(daylib.rel(v, "captions.vtt")))
            except ValueError:
                cs = []
            heard = transcribe(ctx, v, tmp)
            parts.append((f"{v} no zero or negative cue", bool(cs) and all(b > a for a, b, _ in cs), ""))
            parts.append((f"{v} at most two displayed lines per cue", bool(cs) and all(len(ls) <= 2 for _, _, ls in cs), ""))
            parts.append((f"{v} cues do not overlap", all(cs[i][1] <= cs[i + 1][0] + .001 for i in range(len(cs) - 1)), ""))
            parts.append(daylib.qc_part(ctx, v, "D3"))
            samples, text = {}, {}
            parts.extend(caption_parts(ctx, v, cs, tmp, samples, text))
            parts.extend(speech_parts(v, cs, heard, rendered_spans(ctx, v, cs, tmp, samples), text))
            parts.extend(caption_file_parts(ctx, v, cs))
    finally:
        ctx.sh = sh
        checklib.rmtree(tmp)
    q = daylib.qc_for(ctx, "v1")
    ons = [c for c in q.get("checks", []) if c.get("id") == "captions.onset"]
    parts.append(("the onset and offset checks ran with an independent method (qc method block)", bool(ons) and "independent" in str((q.get("method") or {}).get("offset", "")), str((q.get("method") or {}).get("offset", ""))[:100]))
    return ctx.all_of(parts)
