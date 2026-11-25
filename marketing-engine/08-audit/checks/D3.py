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
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from qc.checks import percentile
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
    annotation = r"\s*(?:music|applause|laughter|silence|blank_audio|no speech)\s*"
    text = re.sub(rf"\[{annotation}\]|\({annotation}\)", " ", txt.read_text(encoding="utf-8", errors="replace"), flags=re.I)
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
    offsets, continuous = [], 0
    for ci, j in starts.items():
        if j not in paired or ci not in rendered:
            continue
        onset, stop = rendered[ci]
        offset = round(abs(onset - words[paired[j]]["s"]), 9)
        if ci and cs[ci - 1][1] == cs[ci][0] and rendered.get(ci - 1) == rendered[ci] \
                and norm(" ".join(cs[ci - 1][2])) == norm(" ".join(cs[ci][2])):
            # Identical adjacent cues need no visual reset; independently aligned words must all remain visible.
            indices = [k for k, (cue, _) in enumerate(tokens) if cue == ci]
            if not all(k in paired and onset <= words[paired[k]]["s"] < words[paired[k]]["e"] <= stop for k in indices):
                continue
            offset = 0.
            continuous += 1
        offsets.append(offset)
    offsets.sort()
    med = round(statistics.median(offsets), 9) if offsets else None
    p95 = round(percentile(offsets, .95), 9) if offsets else None
    timing = bool(offsets) and len(offsets) == len(cs) and med <= .080 and p95 <= .200
    tail = norm(re.split(r"(?<=[.!?])\s+", (heard or {}).get("text", "").strip())[-1])
    covered = {ri for j, ri in paired.items() if tokens[j][0] in rendered
               and rendered[tokens[j][0]][0] <= words[ri]["s"] < words[ri]["e"] <= rendered[tokens[j][0]][1]}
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
         timing, f"{len(offsets)}/{len(cs)} rendered onsets; {continuous} continuous repeats covered; median {med}; p95 {p95}"),
        (f"{v} the last spoken sentence is covered at its independently aligned occurrence",
         ending, f"last cue ends {cs[-1][1] if cs else None}, last heard word ends {last}; {len(final_words - covered)} final sentence words uncovered"),
        (f"{v} independently read rendered captions have WER 2% or less against the final audio",
         bool(ref) and len(rendered_text or {}) == len(cs) and bool(read) and rendered_error <= .02,
         f"{rendered_error:.3%} over {len(ref)} heard words"),
    ]


def text_lines(ctx, img, png):
    """Locate spatial text runs; a shared TSV baseline does not join distant labels."""
    from PIL import Image
    from verify import capmeasure as cm
    Image.fromarray(img).save(png)
    r = ctx.sh([cm.TESS, str(png), "-", "--psm", "11", "tsv"], timeout=60, cache=False, env={"OMP_THREAD_LIMIT": "1"})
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
    runs = []
    for ws in sorted(groups.values(), key=lambda ws: min(w[1][1] for w in ws)):
        run = []
        for word in sorted(ws, key=lambda w: w[1][0]):
            if run and word[1][0] - run[-1][1][2] > 2 * max(word[1][3] - word[1][1], run[-1][1][3] - run[-1][1][1]):
                runs.append(run)
                run = []
            run.append(word)
        runs.append(run)
    rows = []
    for ws in runs:
        b = bounds([box for _, box in ws])
        for row in rows:
            a = bounds([box for _, box in row])
            gap = max(0, a[0] - b[2], b[0] - a[2])
            if same_baseline(a, b) and gap <= 2 * max(a[3] - a[1], b[3] - b[1]):
                row.extend(ws)
                row.sort(key=lambda w: w[1][0])
                break
        else:
            rows.append(ws)
    return sorted(rows, key=lambda ws: (min(b[1] for _, b in ws), min(b[0] for _, b in ws)))


def bounds(boxes):
    return (min(b[0] for b in boxes), min(b[1] for b in boxes), max(b[2] for b in boxes), max(b[3] for b in boxes))


def same_baseline(a, b):
    return abs(a[3] - b[3]) <= .3 * max(a[3] - a[1], b[3] - b[1]) and min(a[3], b[3]) > max(a[1], b[1])


def matching_windows(lines, want, scale=1):
    """Associate cue words over the whole frame, regardless of row spacing or wrapping."""
    from verify import capmeasure as cm
    words = [((i, j), cm._squash(w)) for i, row in enumerate(lines) for j, (w, _) in enumerate(row) if cm._squash(w)]
    target, candidates = cm._squash(want), []
    if not target:
        return []
    central = [w for w in words if lines[w[0][0]][w[0][1]][1][0] < cm.BAND[1] * scale
               and lines[w[0][0]][w[0][1]][1][2] > cm.BAND[0] * scale]
    matcher = difflib.SequenceMatcher(None, "", target)
    for stream in (words, central) if central != words else (words,):
        for i in range(len(stream)):
            text = ""
            for j in range(i, len(stream)):
                text += stream[j][1]
                if len(text) > len(target) * (2 / cm.OCR_READ - 1):
                    break
                matcher.set_seq1(text)
                if matcher.real_quick_ratio() < cm.OCR_READ or matcher.quick_ratio() < cm.OCR_READ:
                    continue
                score = matcher.ratio()
                if score >= cm.OCR_READ:
                    candidates.append((score, i - j, tuple(w[0] for w in stream[i:j + 1])))
    return candidates


def matching_words(lines, want, scale=1):
    selected, used = set(), set()
    # Prefer the best word window per occurrence, without absorbing unrelated boundary rows.
    for _, _, keys in sorted(matching_windows(lines, want, scale), reverse=True):
        ids = set(keys)
        if not ids & used:
            selected.update(ids)
            used.update(ids)
    return selected


def matching_lines(lines, want):
    return {i for i, _ in matching_words(lines, want)}


def caption_overlays(ctx, v):
    hook = re.sub(r"[*_]", "", str((ctx.json(daylib.rel(v, "inputs.json"), {}) or {}).get("hook", "")))
    day = int(re.search(r"day(\d+)", daylib.DAY)[1])
    return ([hook] if 0 < len(norm(hook)) <= 7 else []) + [f"Day {day:02d}"]


def caption_lines(lines, wants, scale=1, overlays=()):
    """Exclude independently read title/label runs, then retain caption occurrences everywhere."""
    from verify import capmeasure as cm
    excluded = set()
    for overlay in overlays:
        for score, _, keys in matching_windows(lines, overlay, scale):
            if score != 1:
                continue
            rows = [[w for j, w in enumerate(ws) if (i, j) in keys] for i, ws in enumerate(lines)]
            boxes = sorted((bounds([b for _, b in row]) for row in rows if row), key=lambda b: b[1])
            # A declared overlay also needs an exact, coherent pixel occurrence above the caption area.
            if boxes and max(b[3] for b in boxes) < (cm.BAND[2] - cm.BAND_TOL) * scale \
                    and len(boxes) <= 3 and all(b[1] - a[3] <= max(a[3] - a[1], b[3] - b[1]) for a, b in zip(boxes, boxes[1:])):
                excluded.update(keys)
    lines = [[w for j, w in enumerate(ws) if (i, j) not in excluded] for i, ws in enumerate(lines)]
    lines = [row for row in lines if row]
    selected = set().union(*(matching_words(lines, want, scale) for want in wants))
    out = []
    for i, ws in enumerate(lines):
        x0, y0, x1, y1 = bounds([b for _, b in ws])
        band = x0 < cm.BAND[1] * scale and x1 > cm.BAND[0] * scale and y0 < (cm.BAND[3] + cm.BELOW_BAND) * scale and y1 > cm.BAND[2] * scale
        row = [w for j, w in enumerate(ws) if band or (i, j) in selected]
        if row:
            out.append(row)
    return out


def line_count(lines):
    baselines = []
    for ws in lines:
        b = bounds([box for _, box in ws])
        if not any(same_baseline(a, b) for a in baselines):
            baselines.append(b)
    return len(baselines)


def glyph_ink(region, bg):
    """Segment strokes, then recover dim strokes joined to brighter neighbours."""
    import numpy as np
    from verify import capmeasure as cm
    srgb = np.where(region <= .0031308, 12.92 * region, 1.055 * region ** (1 / 2.4) - .055)
    base = 12.92 * bg if bg <= .0031308 else 1.055 * bg ** (1 / 2.4) - .055
    unseen = abs(srgb - base) > 1 / 255
    while unseen.any():
        y, x = np.unravel_index(unseen.argmax(), unseen.shape)
        mask, stack = np.zeros_like(unseen), [(int(y), int(x))]
        unseen[y, x] = False
        while stack:
            row, col = stack.pop()
            mask[row, col] = True
            for yy in range(max(0, row - 1), min(region.shape[0], row + 2)):
                for xx in range(max(0, col - 1), min(region.shape[1], col + 2)):
                    if unseen[yy, xx]:
                        unseen[yy, xx] = False
                        stack.append((yy, xx))
        if mask.sum() < 3:  # isolated decode speckles, smaller than a glyph stroke
            continue
        lo, hi = np.percentile(region[mask], [5, 95])
        fg = hi if abs(hi - bg) >= abs(lo - bg) else lo
        light = fg > bg
        levels = np.array([bg, fg])
        threshold = np.mean(np.where(levels <= .0031308, 12.92 * levels, 1.055 * levels ** (1 / 2.4) - .055))
        threshold = threshold / 12.92 if threshold <= .04045 else ((threshold + .055) / 1.055) ** 2.4
        ink = mask & (region > threshold if light else region < threshold)
        if not ink.any():
            raise checklib.MeasureError("caption stroke segmentation made no progress")
        unseen |= mask & ~cm._dilate(np.pad(ink, 1), 1)[1:-1, 1:-1]
        yield ink, threshold, light


def caption_stats(L, lines, want, overlays=()):
    """Measure caption strokes separately so a bright letter cannot hide a dim one."""
    import numpy as np
    from verify import capmeasure as cm
    lines = caption_lines(lines, [want], overlays=overlays)
    measured, heights, contrasts, glyphs = [], [], [], []
    for ws in lines:
        ink_boxes = []
        for word, (x0, y0, x1, y1) in ws:
            region = L[y0:y1, x0:x1]
            around = L[max(0, y0 - 24):min(L.shape[0], y1 + 24), max(0, x0 - 24):min(L.shape[1], x1 + 24)]
            bg = float(np.median(around))
            strokes = list(glyph_ink(region, bg))
            if not strokes:
                return None
            ink = np.logical_or.reduce([mask for mask, _, _ in strokes])
            ys, xs = np.nonzero(ink)
            if not len(xs):
                return None
            box = (x0 + int(xs.min()), y0 + int(ys.min()), x0 + int(xs.max()) + 1, y0 + int(ys.max()) + 1)
            ink_boxes.append(box)
            fg = float(np.percentile(region[ink], 95 if np.median(region[ink]) > bg else 5))
            levels = np.array([bg, fg])
            levels = np.where(levels <= .0031308, 12.92 * levels, 1.055 * levels ** (1 / 2.4) - .055)
            srgb = np.where(region <= .0031308, 12.92 * region, 1.055 * region ** (1 / 2.4) - .055)
            alpha = np.clip((srgb - levels[0]) / (levels[1] - levels[0]), 0, 1)
            crop = np.s_[ys.min():ys.max() + 1, xs.min():xs.max() + 1]
            glyphs.append((word, ink[crop], alpha[crop]))
            for mask, threshold, light in strokes:
                core = ~cm._dilate(~np.pad(mask, 2), 2)[2:-2, 2:-2]
                if not core.any():
                    core = ~cm._dilate(~np.pad(mask, 1), 1)[1:-1, 1:-1]
                foreground = region[core]
                background = around[~cm._dilate(abs(around - bg) > abs(threshold - bg), 4)]
                if not foreground.size or background.size < 50:
                    return None
                contrasts.append(float((np.percentile(foreground, 5) + .05) / (np.percentile(background, 95) + .05) if light
                                       else (np.percentile(background, 5) + .05) / (np.percentile(foreground, 95) + .05)))
        box = bounds(ink_boxes)
        heights.append(box[3] - box[1])
        measured.extend(ink_boxes)
    if not measured:
        return None
    text = " ".join(w for ws in lines for w, _ in ws)
    return {"box": bounds(measured), "rows": line_count(lines), "heights": heights, "contrast": min(contrasts), "text": text, "glyphs": glyphs}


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
    """Fit glyph shapes; independently decoded edge levels resolve tied sizes at the font limit."""
    import numpy as np
    from verify import capmeasure as cm
    sizes = []
    for word, ink, *coverage in glyphs:
        best, candidates = 0., []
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
                alpha = np.asarray(glyph).reshape(glyph.size[::-1]) / 255.
                mask = alpha > 124 / 255.
                ys, xs = np.nonzero(mask)
                if not len(xs):
                    continue
                crop = np.s_[ys.min():ys.max() + 1, xs.min():xs.max() + 1]
                mask, alpha = mask[crop], alpha[crop]
                h, w = min(mask.shape[0], ink.shape[0]), min(mask.shape[1], ink.shape[1])
                score = float(2 * (mask[:h, :w] & ink[:h, :w]).sum() / (mask.sum() + ink.sum()))
                if score >= best:
                    if score > best:
                        candidates = []
                    best = score
                    candidates.append((size, alpha))
        if best < .85:
            return None
        if coverage and len({size for size, _ in candidates}) > 1:
            errors = []
            observed = coverage[0]
            for size, alpha in candidates:
                h, w = max(alpha.shape[0], observed.shape[0]), max(alpha.shape[1], observed.shape[1])
                expected = np.pad(alpha, ((0, h - alpha.shape[0]), (0, w - alpha.shape[1])))
                actual = np.pad(observed, ((0, h - observed.shape[0]), (0, w - observed.shape[1])))
                errors.append((float(np.mean(abs(expected - actual))), size))
            # One 8-bit level cannot distinguish candidates; retain that uncertainty.
            error = min(e for e, _ in errors)
            choices = {size for e, size in errors if e <= error + 1 / 255.}
        else:
            choices = {size for size, _ in candidates}
        if min(choices) < cm.MIN_FONT_PX <= max(choices):
            return None
        sizes.append(min(choices))
    return min(sizes) if sizes else None


def caption_parts(ctx, v, cs, tmp, samples=None, rendered_text=None):
    import numpy as np
    from PIL import Image
    from verify import capmeasure as cm
    frames, sizes, reads, outside, missing, text = [], [], [], [], [], {}
    faces = font_faces(ctx)
    overlays = caption_overlays(ctx, v)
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
        st = caption_stats(L, text_lines(ctx, img, tmp / f"{v}-locate{n}.png"), want, overlays)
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


def rendered_spans(ctx, v, cs, tmp, samples, row_counts=None):
    """Expand each midpoint only through the same independently read caption occurrence."""
    import numpy as np
    from verify import capmeasure as cm
    if not samples and row_counts is None:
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
    scans = {}
    if row_counts is not None:
        # Every distinct decoded frame is read. Only identical words AND boxes share associations.
        keys = [hashlib.sha256(video[i].tobytes()).digest() for i in range(len(times))]
        indices = dict(zip(keys, range(len(times))))

        def locate(index):
            rows = text_lines(ctx, np.asarray(video[index]), tmp / f"{v}-rows-{index}.pgm")
            return tuple(tuple(row) for row in rows)

        with ThreadPoolExecutor(max_workers=3) as pool:
            scans = dict(zip(indices, pool.map(locate, indices.values())))
        counts = {}
        wants = [visible(" ".join(ls)) for _, _, ls in cs]
        overlays = caption_overlays(ctx, v)
        for index, t in enumerate(times):
            rows = scans[keys[index]]
            if rows not in counts:
                counts[rows] = line_count(caption_lines(rows, wants, scale=.5, overlays=overlays))
            row_counts[float(t)] = counts[rows]
    if not samples:
        del video
        return {}
    spans, located, fingerprints = {}, {}, {}
    # Search the safe zone and sampled boxes so motion cannot leave the midpoint crop.
    box = bounds(list(samples.values()))
    top = max(0, min(box[1] // 2 - 8, (cm.BAND[2] - cm.BAND_TOL) // 2))
    bottom = min(960, max((box[3] + 1) // 2 + 8, (cm.BAND[3] + cm.BAND_TOL + 1) // 2))

    def read(index, ci, previous):
        if index not in fingerprints:
            if scans:
                rows = [tuple((w, (x0, y0 - top, x1, y1 - top)) for w, (x0, y0, x1, y1) in row
                              if y1 > top and y0 < bottom) for row in scans[keys[index]]]
                fingerprints[index] = tuple(row for row in rows if row)
            else:
                crop = video[index, top:bottom]
                lo, hi = np.percentile(crop, [1, 99])
                fingerprints[index] = hashlib.sha256((crop > (lo + hi) / 2).tobytes()).digest()
        key = fingerprints[index]
        if key not in located:
            if scans:
                rows = key
            else:
                img = np.repeat(np.asarray(video[index, top:bottom])[..., None], 3, axis=2)
                rows = text_lines(ctx, img, tmp / f"{v}-onset-{index}.png")
            matches = {}
            words = {(i, j): (n, w, box) for n, (i, j, w, box) in enumerate(
                (i, j, w, box) for i, row in enumerate(rows) for j, (w, box) in enumerate(row))}
            for cue in samples:
                want = visible(" ".join(cs[cue][2]))
                matches[cue] = [(score, [words[k] for k in keys]) for score, _, keys in matching_windows(rows, want, scale=.5)]
            located[key] = matches
        matches = located[key]
        candidates = []
        for score, words in matches[ci]:
            b = bounds([box for _, _, box in words])
            if min(b[2], previous[2]) > max(b[0], previous[0]) and min(b[3], previous[3]) > max(b[1], previous[1]):
                candidates.append((score, words, sum(abs(a - z) for a, z in zip(b, previous))))
        if not candidates:
            return None
        score, words, _ = max(candidates, key=lambda c: (c[0], -c[2]))
        ids = {i for i, _, _ in words}
        # A longer neighbouring cue sharing these words is a different occurrence.
        if any((s, len(ws)) > (score, len(words)) and ids <= {i for i, _, _ in ws} for ms in matches.values() for s, ws in ms):
            return None
        return norm(" ".join(w for _, w, _ in words)), bounds([box for _, _, box in words])

    def same(index, ci, anchor):
        got = read(index, ci, anchor[1])
        return got if got is not None and got[0] == anchor[0] else None

    for ci in samples:
        a, b, _ = cs[ci]
        mid = int(np.searchsorted(times, (a + b) / 2))
        if mid >= len(times):
            continue
        x0, y0, x1, y1 = samples[ci]
        anchor = read(mid, ci, (x0 / 2, y0 / 2 - top, x1 / 2, y1 / 2 - top))
        if not anchor:
            continue
        start, end, left, right = mid, mid + 1, anchor, anchor
        while start and (got := same(start - 1, ci, left)):
            left = got
            start -= 1
        while end < len(times) and (got := same(end, ci, right)):
            right = got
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
            rows = {}
            spans = rendered_spans(ctx, v, cs, tmp, samples, row_counts=rows)
            excess = [t for t, count in rows.items() if count > 2]
            parts.append((f"{v} every decoded frame shows at most two caption rows, including transitions",
                          bool(rows) and not excess, f"{len(rows)} frames; maximum {max(rows.values(), default=0)} rows; excess at {excess[:8]}"))
            parts.extend(speech_parts(v, cs, heard, spans, text))
            parts.extend(caption_file_parts(ctx, v, cs))
    finally:
        ctx.sh = sh
        checklib.rmtree(tmp)
    q = daylib.qc_for(ctx, "v1")
    ons = [c for c in q.get("checks", []) if c.get("id") == "captions.onset"]
    parts.append(("the onset and offset checks ran with an independent method (qc method block)", bool(ons) and "independent" in str((q.get("method") or {}).get("offset", "")), str((q.get("method") or {}).get("offset", ""))[:100]))
    return ctx.all_of(parts)
