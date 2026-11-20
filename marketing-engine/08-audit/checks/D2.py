"""D2: measure cuts, silence, freezes, visual rhythm and repeated speech from every final render.
Source/render alignment supplements motion peaks; local whisper transcribes every reconciled cut span without EDL words."""
import difflib
import json
import math
import re
from pathlib import Path

from verify import checklib, daylib


def silences(lines, end=None):
    out, start = [], None
    for ln in lines:
        m = re.search(r"silence_start:\s*(-?[\d.]+)", ln)
        if m:
            start = float(m.group(1))
        m = re.search(r"silence_end:\s*([\d.]+)", ln)
        if m and start is not None:
            out.append((start, float(m.group(1))))
            start = None
    if start is not None and end is not None:
        out.append((start, end))
    return out


def det(ctx, f, filt, rx):
    """Same command as checklib.detect (shared cache), but a failed decode or filter is reported, never read as 'nothing found'."""
    p = ctx.path(f)
    ctx.sha(p)
    flag = "-vf" if filt.split("=")[0] in ("blackdetect", "freezedetect") else "-af"
    c = ctx.sh(["ffmpeg", "-nostats", "-hide_banner", "-i", str(p), flag, filt, "-f", "null", "-"], timeout=300)
    return c.ok and p.is_file(), [ln for ln in c.lines() if re.search(rx, ln)]


def audio_silences(ctx, f, dur):
    """Merge detected silence with video time not covered by decoded audio frames."""
    ok, lines = det(ctx, f, f"silencedetect=n={SILENT_DB:g}dB:d=0.05,asettb=1/sr,ashowinfo", r"silence_(start|end)|ashowinfo")
    coverage = []
    for ln in lines:
        if "ashowinfo" not in ln:
            continue
        m = re.search(r"\bpts:(-?\d+)\s.*rate:(\d+).*nb_samples:(\d+)", ln)
        if not m:
            return False, []
        t, rate, n = map(int, m.groups())
        if rate <= 0 or n <= 0:
            return False, []
        # Both endpoints use the sample clock, never rounded pts_time or a float sum.
        coverage.append((t / rate, (t + n) / rate))
    if not ok or not coverage or not math.isfinite(dur) or dur <= 0:
        return False, []
    spans, end = silences(lines, max(b for _, b in coverage)), 0.0
    for a, b in sorted(coverage):
        if a > end:
            spans.append((end, a))
        end = max(end, b)
    if end < dur:
        spans.append((end, dur))
    merged = []
    for a, b in sorted(spans):
        a, b = max(0.0, a), min(dur, b)
        if a >= b:
            continue
        if merged and a <= merged[-1][1]:
            merged[-1] = (merged[-1][0], max(merged[-1][1], b))
        else:
            merged.append((a, b))
    return True, merged


JUMP_MIN, JUMP_X, TOL, SILENT_DB = 0.5, 4.0, 0.04, -45.0
JUMP_FILTER = "fps=30,scale=108:192,format=yuv444p,tblend=all_mode=difference,signalstats,metadata=print:file=-"


def frame_diffs(c):
    ts = [float(m.group(1)) for m in re.finditer(r"pts_time:([\d.]+)", c.out)]
    planes = [[float(m.group(1)) for m in re.finditer(rf"{p}AVG=([\d.]+)", c.out)] for p in "YUV"]
    if not c.ok or not ts or any(len(xs) != len(ts) for xs in planes):
        return []
    return list(zip(ts, zip(*planes)))


def jump_hit(values, medians):
    return any(y >= max(JUMP_MIN, JUMP_X * m) for y, m in zip(values, medians))


def silence_part(name, cuts, measured):
    ok, spans = measured
    outside = [t for t in cuts if not any(a <= t < b for a, b in spans)]
    return (f"{name} falls in independently detected silence ({SILENT_DB:g} dB, at least 50 ms)",
            ok and bool(cuts) and not outside,
            f"decode ok {ok}; silence intervals {spans}; cuts outside silence {outside}")


def ocr_pages(c, count):
    """Tesseract TSV has literal quotes, not CSV quoting or multiline fields."""
    fields = "level page_num block_num par_num line_num word_num left top width height conf text".split()
    lines = (c.stdout if c.stdout is not None else c.out).splitlines()
    if not c.ok or not lines or lines[0].split("\t") != fields:
        return {}
    pages = {}
    for line in lines[1:]:
        cells = line.split("\t")
        if len(cells) != len(fields):
            return {}
        row = dict(zip(fields, cells))
        try:
            page = int(row["page_num"])
        except ValueError:
            return {}
        if not 1 <= page <= count:
            return {}
        pages.setdefault(page, []).append(row)
    return pages if set(pages) == set(range(1, count + 1)) else {}


def overlay_only(threshold, words, tmp, indices, ocr):
    """Exclude OCR-confirmed ink, retaining the picture in counters and between glyphs."""
    from PIL import Image, ImageChops, ImageFilter
    n = 108 * 192
    frames = []
    with (tmp / "small.yuv").open("rb") as raw:
        for i in indices:
            raw.seek(i * 3 * n)
            frames.append(raw.read(3 * n))
    if any(len(frame) != 3 * n for frame in frames):
        return False
    ink, boxes = Image.new("L", (540, 960)), []
    for i in indices:
        boxes.append(set())
        for row in ocr[i + 1]:
            text = "".join(re.findall(r"[a-z0-9]+", (row.get("text") or "").lower()))
            if text not in words:
                continue
            try:
                if float(row["conf"]) < 50:
                    continue
                x, y, w, h = (int(row[k]) for k in ("left", "top", "width", "height"))
            except (KeyError, ValueError, TypeError):
                return False
            if not (0 <= x < x + w <= 540 and 0 <= y < y + h <= 960):
                return False
            boxes[-1].add((text, x, y, x + w, y + h))
    for j, page in enumerate(boxes):
        changed = page - boxes[1 - j]
        if not changed:
            continue
        png = tmp / f"frame-{indices[j] + 1:04d}.png"
        if not png.is_file():
            return False
        with Image.open(png) as image:
            if image.size != ink.size:
                return False
            for _, *box in changed:
                crop = image.convert("L").crop(box)
                lo, hi = crop.getextrema()
                if hi - lo < 40:
                    return False
                glyph = crop.point(lambda p: 255 if p >= lo + .6 * (hi - lo) else 0)
                layer = Image.new("L", ink.size)
                layer.paste(glyph, box)
                ink = ImageChops.lighter(ink, layer)
    # Only a one-pixel antialias fringe around verified ink is excluded.
    ink = ink.filter(ImageFilter.MaxFilter(3)).resize((108, 192), Image.Resampling.BOX)
    mask = ink.point(lambda p: 0 if p else 1)
    kept = sum(mask.tobytes())
    return (3 * n / 4 <= kept < n and
            all(sum(abs(a - b) * m for a, b, m in zip(frames[0][i:i + n], frames[1][i:i + n], mask.tobytes())) / kept < limit
                for i, limit in zip(range(0, 3 * n, n), threshold)))


def jumps(ctx, f, overlays=True):
    """Measure each Y/U/V plane at JUMP_MIN and JUMP_X times its own median, excluding proven text changes.
    Returns (decode ok, plane medians, events), retaining every transition timestamp for EDL and audio checks."""
    c = ctx.sh(["ffmpeg", "-nostats", "-hide_banner", "-v", "error", "-i", str(ctx.path(f)), "-an", "-vf",
                JUMP_FILTER,
                "-f", "null", "-"], timeout=300)
    diffs = frame_diffs(c)
    if not diffs:
        return False, (0.0,) * 3, []
    med = tuple(sorted(ys)[len(diffs) // 2] for ys in zip(*(ys for _, ys in diffs)))
    ev = [(t, max(ys)) for t, ys in diffs if jump_hit(ys, med)]
    if not overlays:
        return True, med, ev
    pack = ctx.path(f).parent
    edl = ctx.json(pack / "edl.json", {}) or {}
    cuts = [c.get("out_t") for c in edl.get("cuts", []) if isinstance(c, dict) and isinstance(c.get("out_t"), (int, float))]
    blocks = (ctx.json(pack / "blocks.json", {}) or {}).get("blocks", [])
    inputs = ctx.json(pack / "inputs.json", {}) or {}

    def overlay_words(t):
        labels = []
        for b in blocks:
            if not b.get("start_s", 0) - TOL <= t <= b.get("end_s", 0) + TOL:
                continue
            kind = b.get("block")
            if kind == "hook-title":
                labels.append(str(inputs.get("hook", "")))
            if kind == "end-question":
                labels.append(str(inputs.get("question", "")))
            if kind == "word-caption":
                labels.extend(str(w.get("w", "")) for w in edl.get("words", []) if w.get("s", 0) - TOL <= t <= w.get("e", 0) + TOL)
            labels.extend(s for s in (b.get("vars") or {}).values() if isinstance(s, str))
        return {re.sub(r"[^a-z0-9]", "", w) for w in re.findall(r"[a-z0-9]+(?:['’][a-z0-9]+)*", " ".join(labels).lower())}

    source = []
    tmp = checklib.tempdir("d2-overlays-")
    try:
        candidates = {t: overlay_words(t) for t, _ in ev if not any(abs(t - cut) <= TOL for cut in cuts)}
        indices = sorted({i for t, ws in candidates.items() if ws for i in (round(t * 30) - 1, round(t * 30)) if i >= 0})
        positions = {i: j for j, i in enumerate(indices)}
        frames_ok, ocr = False, {}
        if indices:
            # A flat sum exceeds FFmpeg's expression recursion limit on dense renders.
            terms = [f"eq(n,{i})" for i in indices]
            while len(terms) > 1:
                terms = [f"({'+'.join(terms[i:i + 2])})" for i in range(0, len(terms), 2)]
            select = terms[0]
            c = ctx.sh(["ffmpeg", "-nostdin", "-v", "error", "-y", "-i", str(ctx.path(f)), "-an", "-filter_complex",
                        f"fps=30,select='{select}',split[a][b];[a]scale=108:192,format=yuv444p[small];[b]scale=540:960:flags=area,format=gray[large]",
                        "-map", "[small]", "-fps_mode", "passthrough", "-pix_fmt", "yuv444p", "-f", "rawvideo", str(tmp / "small.yuv"),
                        "-map", "[large]", "-fps_mode", "passthrough", str(tmp / "frame-%04d.png")], timeout=300, cache=False)
            pngs = [tmp / f"frame-{i:04d}.png" for i in range(1, len(indices) + 1)]
            frames_ok = (c.ok and (tmp / "small.yuv").is_file() and
                         (tmp / "small.yuv").stat().st_size == len(indices) * 3 * 108 * 192 and all(p.is_file() for p in pngs))
            if frames_ok:
                listing = tmp / "frames.txt"
                listing.write_text("".join(f"{p}\n" for p in pngs), encoding="utf-8")
                c = ctx.sh(["tesseract", str(listing), "stdout", "--psm", "11", "tsv"], timeout=300, cache=False, env={"OMP_THREAD_LIMIT": "1"})
                ocr = ocr_pages(c, len(indices))
                frames_ok = bool(ocr)
        for t, y in ev:
            pair = (round(t * 30) - 1, round(t * 30))
            if not (frames_ok and (ws := candidates.get(t)) and all(i in positions for i in pair) and
                    overlay_only(tuple(max(JUMP_MIN, JUMP_X * m) for m in med), ws, tmp, [positions[i] for i in pair], ocr)):
                source.append((t, y))
    finally:
        checklib.rmtree(tmp)
    return True, med, source


def level_at(ctx, f, t):
    """Diagnostic window mean; cut acceptance uses independent silence intervals."""
    c = ctx.sh(["ffmpeg", "-nostats", "-hide_banner", "-ss", f"{max(0, t - 0.04):.3f}", "-t", "0.08", "-i", str(ctx.path(f)), "-vn", "-af", "volumedetect", "-f", "null", "-"], timeout=120)
    m = re.search(r"mean_volume:\s*(-?inf|-?[\d.]+)", c.out)
    if not c.ok or not m:
        return None
    return float("-inf") if m.group(1).endswith("inf") else float(m.group(1))


def source_audio_part(ctx, v, src, f, segs, dur, tmp):
    import numpy as np
    name = f"{v} rendered audio aligns with every kept source sample"
    stream = checklib.audio_stream(checklib.probe(ctx, f) or {})
    if not stream:
        return name, False, "render audio codec could not be measured"
    recipe = ctx.json(ctx.path(f).parent / "render.json", {}) or {}
    rate = 48000 if stream.get("codec_name") == "aac" or "loudnorm" in recipe else 16000
    filters, labels = [], []
    for i, sg in enumerate(segs):
        a, b, end = (float(sg[k]) for k in ("src_in", "src_out", "out_out"))
        stop = float(sg.get("audio_until", b))
        if not math.isfinite(stop) or not a < stop <= b:
            return name, False, "invalid source audio endpoint"
        length = end - float(sg["out_in"])
        filters.append(f"[0:a]atrim=start={a:.6f}:end={stop:.6f},asetpts=PTS-STARTPTS,"
                       f"afade=t=in:st=0:d=0.008,afade=t=out:st={max(0, stop - a - .008):.6f}:d=0.008,"
                       f"apad=whole_dur={length:.6f}[a{i}]")
        labels.append(f"[a{i}]")
    filters.append("".join(labels) + f"concat=n={len(labels)}:v=0:a=1,aresample={rate}[a]")
    script = tmp / "audio.filter"
    script.write_text(";".join(filters), encoding="utf-8")
    wav = tmp / "assembled.wav"
    c = ctx.sh(["ffmpeg", "-nostdin", "-v", "error", "-y", "-i", str(src), "-/filter_complex", str(script),
                "-map", "[a]", "-ac", "1", "-c:a", "pcm_s16le" if rate == 48000 else "pcm_f32le", str(wav)], timeout=300, cache=False)
    if not c.ok or not wav.is_file():
        return name, False, "source audio reconstruction failed"
    if "loudnorm" in recipe:
        norm = recipe["loudnorm"]
        if not isinstance(norm, dict) or norm.get("target_i") != -14 or norm.get("target_lra") != 11 or norm.get("target_tp") not in (-1.5, -1.5 - .8, -1.5 - .8 - .8):
            return name, False, "unsupported source normalization recipe"
        base = f"loudnorm=I=-14:TP={norm['target_tp']}:LRA=11"
        c = ctx.sh(["ffmpeg", "-nostdin", "-hide_banner", "-i", str(wav), "-af", base + ":print_format=json",
                    "-f", "null", "-"], timeout=300, cache=False)
        try:
            match = re.search(r'\{[^{}]*"input_i"[^{}]*\}', c.out, re.S)
            measured = json.loads(match.group() if match else "")
            values = [float(measured[k]) for k in ("input_i", "input_tp", "input_lra", "input_thresh", "target_offset")]
            if not c.ok or not all(math.isfinite(x) for x in values):
                raise ValueError
        except (ValueError, KeyError, TypeError):
            return name, False, "source normalization measurement failed"
        filt = base + ":" + ":".join(f"{key}={value}" for key, value in zip(
            ("measured_I", "measured_TP", "measured_LRA", "measured_thresh", "offset"), values)) + ":linear=true,aresample=48000"
        normalized = tmp / "normalized.wav"
        c = ctx.sh(["ffmpeg", "-nostdin", "-v", "error", "-y", "-i", str(wav), "-af", filt, "-ac", "1",
                    "-c:a", "pcm_s16le", str(normalized)], timeout=300, cache=False)
        if not c.ok or not normalized.is_file():
            return name, False, "source normalization reconstruction failed"
        wav = normalized
    paths = [tmp / "source.f32", tmp / "render.f32"]
    for media, path in zip((wav, ctx.path(f)), paths):
        c = ctx.sh(["ffmpeg", "-nostdin", "-v", "error", "-y", "-i", str(media), "-vn", "-ar", "16000",
                    "-ac", "1", "-f", "f32le", str(path)],
                   timeout=300, cache=False)
        if not c.ok or not path.is_file():
            return name, False, "source/render audio extraction failed"
    x, y = (np.fromfile(p, dtype="<f4").astype(np.float64) for p in paths)
    n = round(dur * 16000)
    if not (n > 0 and len(x) >= n and len(y) >= n and np.isfinite(x).all() and np.isfinite(y).all()):
        return name, False, "source/render audio coverage incomplete"
    if stream.get("codec_name") == "aac":
        # Reproduce the supported mux, learning only one time-invariant gain.
        # The codec reference contains source samples only, never render samples.
        power = float(x[:n] @ x[:n])
        gain = float(x[:n] @ y[:n]) / power if power else 1.0
        if not math.isfinite(gain) or gain <= 0:
            return name, False, "source/render audio gain is invalid"
        encoded, decoded = tmp / "source.m4a", tmp / "codec.f32"
        c = ctx.sh(["ffmpeg", "-nostdin", "-v", "error", "-y", "-i", str(wav), "-af", f"volume={gain:.12g}",
                    "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-ac", "1", str(encoded)], timeout=300, cache=False)
        if not c.ok or not encoded.is_file():
            return name, False, "source AAC calibration encode failed"
        c = ctx.sh(["ffmpeg", "-nostdin", "-v", "error", "-y", "-i", str(encoded), "-ar", "16000", "-ac", "1",
                    "-f", "f32le", str(decoded)], timeout=300, cache=False)
        if not c.ok or not decoded.is_file():
            return name, False, "source AAC calibration decode failed"
        x = np.fromfile(decoded, dtype="<f4").astype(np.float64)
        if len(x) < n or not np.isfinite(x).all():
            return name, False, "source AAC calibration coverage incomplete"
    bad = []
    for i in range(0, n, 256):
        a, b = x[i:min(i + 256, n)], y[i:min(i + 256, n)]
        if max(np.max(np.abs(a)), np.max(np.abs(b))) <= 10 ** (SILENT_DB / 20):
            continue
        power = float(a @ a) * float(b @ b)
        if power <= 0 or float(a @ b) / math.sqrt(power) < .995:
            bad.append(round(i / 16000, 3))
    return name, not bad, f"{n} source/render audio samples compared; unaligned windows {bad[:12]}"


def source_parts(ctx, v, f, edl, dur, silence):
    """Prove the claimed source timeline at every frame, independently of motion peaks."""
    import numpy as np
    from PIL import Image
    name = f"{v} every rendered frame aligns with the original source timeline"
    pack = ctx.path(f).parent
    manifest = ctx.json(pack / "manifest.json", {}) or {}
    sources = [i for i in manifest.get("inputs", []) if isinstance(i, dict) and i.get("role") == "source-footage"]
    segs = edl.get("segments")
    if len(sources) != 1 or not isinstance(segs, list) or not segs or not math.isfinite(dur) or dur <= 0:
        return [(name, False, "one hashed original source and a complete source timeline are required")]
    src = (pack / str(sources[0].get("path", ""))).resolve()
    if not src.is_file() or ctx.sha(src) != sources[0].get("sha256"):
        return [(name, False, "original source missing or its bytes changed")]
    filters, labels, bounds, end = [], [], [], 0.0
    try:
        for i, sg in enumerate(segs):
            a, b, c, d = (float(sg[k]) for k in ("src_in", "src_out", "out_in", "out_out"))
            z = float(sg.get("zoom", 1))
            if not all(math.isfinite(x) for x in (a, b, c, d, z)) or not (0 <= a < b and z >= 1):
                raise ValueError
            if abs(c - end) > 1e-5 or abs(b - a - (d - c)) > 1e-5:
                raise ValueError
            if i:
                bounds.append(c)
            crop = f"crop=trunc(iw/{z}/2)*2:trunc(ih/{z}/2)*2," if z != 1 else ""
            normal = "scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,fps=30," if edl.get("schema") == "edl-v1" else ""
            filters.append(f"[0:v]{normal}trim=start={a:.6f}:end={b:.6f},setpts=PTS-STARTPTS,{crop}"
                           f"scale=1080:1920:flags=lanczos,setsar=1,fps=30[v{i}]")
            labels.append(f"[v{i}]")
            end = d
        if abs(end - dur) > 1 / 30:
            raise ValueError
    except (KeyError, TypeError, ValueError):
        return [(name, False, "source timeline is invalid, discontinuous or does not cover the render")]
    tmp = checklib.tempdir("d2-source-")
    try:
        push = (f"scale=w='trunc(1080*(1+.16*t/{max(end, 1):.3f})/2)*2':h=-2:eval=frame:flags=bicubic,"
                "crop=1080:1920,") if edl.get("schema") == "edl-v1" else ""
        filters.append("".join(labels) + f"concat=n={len(labels)}:v=1:a=0,{push}scale=108:192,format=rgb24[ref]")
        script = tmp / "source.filter"
        script.write_text(";".join(filters), encoding="utf-8")
        ref, actual = tmp / "source.rgb", tmp / "render.rgb"
        a = ctx.sh(["ffmpeg", "-nostdin", "-v", "error", "-y", "-i", str(src), "-/filter_complex", str(script),
                    "-map", "[ref]", "-an", "-f", "rawvideo", str(ref)], timeout=300, cache=False)
        b = ctx.sh(["ffmpeg", "-nostdin", "-v", "error", "-y", "-i", str(ctx.path(f)), "-an", "-vf",
                    "fps=30,scale=108:192,format=rgb24", "-f", "rawvideo", str(actual)], timeout=300, cache=False)
        n, count = 108 * 192 * 3, round(dur * 30)
        if not (count > 0 and a.ok and b.ok and ref.is_file() and actual.is_file() and
                ref.stat().st_size == actual.stat().st_size == n * count):
            return [(name, False, "source/render decoding did not cover every frame")]
        alpha = np.interp((np.arange(192) + .5) / 192, [0, .22, .30, .48, .52, .72, 1],
                          [.58, .62, .84, .90, .975, .975, .90])[:, None, None]
        # A single time-invariant row bias accounts for codec colour rounding;
        # a splice must still agree on both sides with that same calibration.
        bias = np.zeros((192, 1, 3), dtype=np.int16)
        reference = np.memmap(ref, dtype=np.uint8, mode="r", shape=(count, 192, 108, 3))
        rendered_frames = np.memmap(actual, dtype=np.uint8, mode="r", shape=reference.shape)
        for row in range(192):
            expected = reference[:, row].astype(np.int16)
            if edl.get("schema") == "edl-v1":
                expected = np.rint(expected * (1 - alpha[row]) + 5 * alpha[row])
            bias[row, 0] = np.quantile(rendered_frames[:, row].astype(np.int16) - expected, .5, axis=(0, 1), method="lower")
        del reference, rendered_frames
        candidates = []
        with ref.open("rb") as r, actual.open("rb") as s, (tmp / "small.yuv").open("wb") as raw:
            for i in range(count):
                expected = np.frombuffer(r.read(n), dtype=np.uint8).reshape(192, 108, 3)
                if edl.get("schema") == "edl-v1":
                    expected = np.rint(expected * (1 - alpha) + 5 * alpha).astype(np.uint8)
                expected = np.clip(expected.astype(np.int16) + bias, 0, 255).astype(np.uint8)
                expected = Image.fromarray(expected).convert("YCbCr")
                rendered = Image.frombytes("RGB", (108, 192), s.read(n)).convert("YCbCr")
                x, y = (np.asarray(im, dtype=np.int16) for im in (expected, rendered))
                if np.any(np.abs(x - y).mean(axis=(0, 1)) >= JUMP_MIN):
                    candidates.append(i)
                    for im in (expected, rendered):
                        raw.write(b"".join(ch.tobytes() for ch in im.split()))
        bad = list(candidates)
        if candidates:
            # Batch the independent OCR; the reference contains no overlay glyphs.
            terms = [f"eq(n,{i})" for i in candidates]
            while len(terms) > 1:
                terms = [f"({'+'.join(terms[i:i + 2])})" for i in range(0, len(terms), 2)]
            c = ctx.sh(["ffmpeg", "-nostdin", "-v", "error", "-y", "-i", str(ctx.path(f)), "-an", "-vf",
                        f"fps=30,select='{terms[0]}',scale=540:960:flags=area,format=gray", "-fps_mode", "passthrough",
                        str(tmp / "ocr-%04d.png")], timeout=300, cache=False)
            pngs = [tmp / f"ocr-{i + 1:04d}.png" for i in range(len(candidates))]
            if c.ok and all(p.is_file() for p in pngs):
                listing = tmp / "frames.txt"
                listing.write_text("".join(f"{p}\n" for p in pngs), encoding="utf-8")
                c = ctx.sh(["tesseract", str(listing), "stdout", "--psm", "11", "tsv"], timeout=300, cache=False,
                           env={"OMP_THREAD_LIMIT": "1"})
                ocr = ocr_pages(c, len(pngs))
                inputs = ctx.json(pack / "inputs.json", {}) or {}
                blocks = (ctx.json(pack / "blocks.json", {}) or {}).get("blocks", [])

                def labels(value):
                    if isinstance(value, str):
                        return [value]
                    if isinstance(value, dict):
                        return labels(list(value.values()))
                    return [s for item in value for s in labels(item)] if isinstance(value, list) else []

                def words_at(t):
                    text = []
                    for block in blocks:
                        if not block.get("start_s", 0) - TOL <= t <= block.get("end_s", 0) + TOL:
                            continue
                        kind = block.get("block")
                        text.extend(labels(block.get("vars")))
                        if kind in ("hook-title", "end-question"):
                            text.append(str(inputs.get("hook" if kind == "hook-title" else "question", "")))
                        if kind == "word-caption":
                            text.extend(str(w.get("w", "")) for w in edl.get("words", []) if w.get("s", 0) - TOL <= t <= w.get("e", 0) + TOL)
                        if kind == "day-label":
                            text.append(f"DAY {inputs.get('day', '')} OF {inputs.get('total', '')} {inputs.get('day', '')}/{inputs.get('total', '')}")
                    return {re.sub(r"[^a-z0-9]", "", w) for w in " ".join(text).lower().split()} | set(re.findall(r"[a-z0-9]+", " ".join(text).lower()))

                if c.ok and set(ocr) == set(range(1, len(pngs) + 1)):
                    bad = []
                    for j, i in enumerate(candidates):
                        pngs[j].rename(tmp / f"frame-{2 * j + 2:04d}.png")
                        if not overlay_only((JUMP_MIN,) * 3, words_at(i / 30), tmp, [2 * j, 2 * j + 1],
                                            {2 * j + 1: [], 2 * j + 2: ocr[j + 1]}):
                            bad.append(i)
        parts = [(name, not bad, f"{count} source/render frames compared; unaligned timestamps {[round(i / 30, 3) for i in bad[:12]]}"),
                 silence_part(f"{v} every source timeline splice", bounds, (not bad and silence[0], silence[1]))]
        cuts = [c.get("out_t") for c in edl.get("cuts", []) if isinstance(c, dict)]
        parts.append((f"{v} source splice boundaries reconcile with every EDL cut",
                      len(cuts) == len(bounds) and all(isinstance(c, (int, float)) and abs(c - t) <= TOL for c, t in zip(cuts, bounds)),
                      f"{len(bounds)} source splices; {len(cuts)} declared cuts"))
        if checklib.audio_stream(checklib.probe(ctx, f) or {}):
            parts.append(source_audio_part(ctx, v, src, f, segs, dur, tmp))
        return parts
    finally:
        checklib.rmtree(tmp)


def splice_events(measured, bounds, aligned):
    """Complete source correspondence proves splice times even without a motion peak."""
    ok, med, ev = measured
    return ok, med, [(t, None) for t in bounds] if aligned else ev


def cut_detect_parts(ctx, v, f, edl, measured=None, dur=None, silence=None):
    measured = jumps(ctx, f) if measured is None else measured
    if dur is None:
        dur = float(((checklib.probe(ctx, f) or {}).get("format") or {}).get("duration", 0) or 0)
    cuts = [c.get("out_t") for c in edl.get("cuts", []) if isinstance(c, dict) and isinstance(c.get("out_t"), (int, float))]
    silence = audio_silences(ctx, f, dur) if silence is None else silence
    source = source_parts(ctx, v, f, edl, dur, silence)
    bounds = [float(sg["out_in"]) for sg in edl["segments"][1:]] if source[0][1] else []
    ok, med, ev = splice_events(measured, bounds, source[0][1])

    def hit(t):
        return next((e for e in ev if abs(e[0] - t) <= TOL), None)

    seen = {t: hit(t) for t in cuts}
    missing = [t for t, e in seen.items() if e is None]
    unlisted = [t for t, _ in ev if not any(abs(t - c) <= TOL for c in cuts)]
    parts = [(f"{v} every EDL cut matches a verified source splice or render jump (>= {JUMP_MIN} and {JUMP_X:.0f}x median frame difference) within 1 frame, with no unlisted render cuts",
              ok and bool(cuts) and len(cuts) == len(seen) == len(ev) and not missing and not unlisted,
              f"decode ok {ok}; Y/U/V median frame diffs {med}; {len(ev)} splices; {len(measured[2])} motion peaks; source aligned {source[0][1]}; edl cuts {len(cuts)}; missing {missing}; unlisted {unlisted}"),
             silence_part(f"{v} each verified source splice or render cut", [t for t, _ in ev], (ok and silence[0], silence[1]))]
    control_ok, _, picture = jumps(ctx, f, overlays=False)

    def control(t):
        return TOL < t < dur - TOL and not any(abs(t - e) <= TOL for e, _ in picture) and not hit(t)

    ctl = sorted({t + d for t, _ in ev for d in (-0.5, 0.5) if control(t + d)})
    if not ctl:
        edges = sorted({0.0, dur, *(t for t, _ in picture), *(t for t, _ in ev)})
        ctl = [(a + b) / 2 for a, b in zip(edges, edges[1:]) if control((a + b) / 2)]
    ctl_levels = {}
    for t in ctl:
        c = ctx.sh(["ffmpeg", "-nostdin", "-v", "error", "-ss", f"{t - 1 / 30:.6f}", "-t", f"{2 / 30:.6f}", "-i", str(ctx.path(f)), "-an", "-vf",
                    JUMP_FILTER,
                    "-f", "null", "-"], timeout=120)
        diffs = frame_diffs(c)
        ctl_levels[t] = tuple(map(max, zip(*(ys for _, ys in diffs)))) if diffs else None
    ctl_hits = [t for t, ys in ctl_levels.items() if ys is not None and jump_hit(ys, med)]
    ctl_ok = control_ok and bool(ctl) and all(y is not None for y in ctl_levels.values())
    parts.append((f"{v} negative control: non-cut render times (0.5 s beside cuts, or gap midpoints) are mostly quiet picture differences",
                  ok and ctl_ok and len(ctl_hits) <= len(ctl) // 2,
                  f"controls measured {ctl_ok}; differences {ctl_levels}; {len(ctl_hits)}/{len(ctl)} jumps (at most {len(ctl) // 2} allowed); cuts hit {len(cuts) - len(missing)}/{len(cuts)}"))
    parts.extend(source)
    return parts


def visible_part(ctx, v, f, dur):
    tmp = checklib.tempdir("d2-visual-")
    try:
        raw = tmp / "frames.gray"
        c = ctx.sh(["ffmpeg", "-nostdin", "-v", "error", "-y", "-i", str(ctx.path(f)), "-an", "-vf",
                    "fps=6,scale=54:96:flags=area,format=gray", "-pix_fmt", "gray", "-f", "rawvideo", str(raw)], timeout=300, cache=False)
        data = raw.read_bytes() if c.ok and raw.is_file() else b""
    finally:
        checklib.rmtree(tmp)
    n = 54 * 96
    frames = [data[i:i + n] for i in range(0, len(data) - n + 1, n)]
    complete = bool(frames) and len(data) % n == 0 and dur > 0 and abs(len(frames) / 6 - dur) <= 1 / 6
    changes = [0.0]
    for i, (a, b) in enumerate(zip(frames, frames[1:]), 1):
        if sum(abs(p - q) > 12 for p, q in zip(a, b)) / n >= 0.02:
            changes.append(i / 6)
    gap = max(b - a for a, b in zip(changes, changes[1:] + [dur]))
    return (f"{v} a visible change at least every 4 s (6 fps; 2% of pixels move over 12 grey levels)",
            c.ok and complete and gap <= 4.0, f"decode ok {c.ok}; complete {complete}; {len(changes) - 1} changes; longest gap {gap:.3f} s including both ends")


def repeat_part(ctx, v, f, dur, measured, *, reconciled=True):
    name = f"{v} no repeated take: independent render-span text similarity under 0.8 between every pair of kept segments"
    if not reconciled:
        return (name, False, "render splices do not reconcile with the EDL; kept speech spans cannot be established")
    ok, _, ev = measured
    bounds = [0.0] + [t for t, _ in ev] + [dur]
    spans = list(zip(bounds, bounds[1:]))
    if not ok or not ev or not all(0 <= a < b <= dur for a, b in spans):
        return (name, False, "render cut spans could not be measured")
    from cut import common as cm
    try:
        model = str(cm.whisper_model())
    except cm.CutError:
        return (name, False, "local whisper model unavailable")
    tmp = checklib.tempdir("d2-repeat-")
    texts, silent = [], []
    try:
        for i, (a, b) in enumerate(spans):
            wav, stem = tmp / f"span-{i}.wav", tmp / f"span-{i}"
            c = ctx.sh(["ffmpeg", "-nostdin", "-v", "error", "-y", "-ss", f"{a:.6f}", "-t", f"{b - a:.6f}", "-i", str(ctx.path(f)),
                        "-vn", "-ac", "1", "-ar", "16000", "-c:a", "pcm_s16le", str(wav)], timeout=120, cache=False)
            if not c.ok or not wav.is_file():
                return (name, False, f"render span {i} audio extraction failed")
            peak = ctx.sh(["ffmpeg", "-nostdin", "-hide_banner", "-i", str(wav), "-af", "volumedetect", "-f", "null", "-"], timeout=120, cache=False)
            m = re.search(r"max_volume:\s*(-?inf|-?[\d.]+)", peak.out)
            if not peak.ok or not m:
                return (name, False, f"render span {i} silence measurement failed")
            if float(m.group(1)) <= SILENT_DB:
                silent.append(i)
                continue
            w = ctx.sh(["whisper-cli", "-m", model, "-f", str(wav), "-l", "en", "-otxt", "-of", str(stem), "-np", "-nt"], timeout=300, cache=False)
            txt = Path(str(stem) + ".txt")
            if not w.ok or not txt.is_file():
                return (name, False, f"render span {i} transcription failed")
            text = re.sub(r"\[[^\]]*\]|\([^)]*\)", " ", txt.read_text(encoding="utf-8", errors="replace"))
            texts.append(" ".join(re.findall(r"[a-z0-9']+", text.lower().replace("’", "'"))))
    finally:
        checklib.rmtree(tmp)
    worst = max((difflib.SequenceMatcher(None, a, b, autojunk=False).ratio() for i, a in enumerate(texts) for b in texts[i + 1:]), default=0.0)
    return (name, bool(texts) and len(texts) + len(silent) == len(spans) and all(texts) and worst < 0.8,
            f"{len(texts)}/{len(spans)} render spans transcribed; independently silent {silent}; empty transcripts {sum(not t for t in texts)}; worst {worst:.2f}")


def version_parts(ctx, v):
    parts = []
    f = daylib.rel(v, "final-9x16.mp4")
    edl = ctx.json(daylib.rel(v, "edl.json"), {}) or {}
    pr = checklib.probe(ctx, f) or {}
    dur = float((pr.get("format") or {}).get("duration", 0) or 0)
    ok_s, sil = audio_silences(ctx, f, dur)
    cuts = [c.get("out_t") for c in edl.get("cuts", []) if isinstance(c, dict) and isinstance(c.get("out_t"), (int, float))]

    parts.append(silence_part(f"{v} every EDL cut", cuts, (ok_s, sil)))
    # the talk span comes from the audio itself: from the end of any leading silence to the start of the trailing silence
    lead = next((b for a, b in sil if a <= 0.05), 0.0)
    tail = next((a for a, b in sil if b >= dur), None)
    talk_end = tail if tail is not None else dur
    dead_air = [(a, b) for a, b in sil if a < talk_end - 0.001]
    longest = max([b - a for a, b in dead_air] or [0])
    parts.append((f"{v} no silence over 0.6 s before or inside the talk (silencedetect -45 dB; talk span measured from the audio)", ok_s and dur > 0 and talk_end > lead and longest <= 0.6,
                  f"decode ok {ok_s}; talk {lead:.2f}-{talk_end:.2f} s of {dur:.2f} s; longest leading or inner silence {longest:.2f} s"))
    parts.append((f"{v} the end card holds at most 2.0 s after the final voiced endpoint measured from the render (silencedetect -45 dB)",
                  ok_s and dur > 0 and talk_end > lead and talk_end <= dur <= talk_end + 2.0,
                  f"decode ok {ok_s}; final voiced endpoint {talk_end:.3f} s; duration {dur:.3f} s; hold {dur - talk_end:.3f} s"))
    parts.append((f"{v} every cut in edl.json is marked in_silence by the editor and measured at -48 dB or quieter each side",
                  bool(edl.get("cuts")) and all(c.get("in_silence") and c.get("level_before_db", 0) <= -48 and c.get("level_after_db", 0) <= -48 for c in edl.get("cuts", [])), ""))
    measured = jumps(ctx, f)
    cut_parts = cut_detect_parts(ctx, v, f, edl, measured, dur, silence=(ok_s, sil))
    parts.extend(cut_parts)
    ok_b, black = det(ctx, f, "blackdetect=d=0.1:pic_th=0.998:pix_th=0.04", r"black_start")
    parts.append((f"{v} blackdetect ran to the end and finds nothing", ok_b and not black, f"decode ok {ok_b}; {len(black)} hits"))
    ok_f, freeze = det(ctx, f, "freezedetect=n=-60dB:d=0.6", r"freeze_start")
    parts.append((f"{v} freezedetect ran to the end and finds no frozen picture of 0.6 s or more", ok_f and not freeze, f"decode ok {ok_f}; {len(freeze)} hits"))
    parts.append(visible_part(ctx, v, f, dur))
    reconciled = all(p[1] for p in cut_parts)
    bounds = [float(sg["out_in"]) for sg in edl.get("segments", [])[1:]] if reconciled else []
    parts.append(repeat_part(ctx, v, f, dur, splice_events(measured, bounds, reconciled), reconciled=reconciled))
    parts.append(daylib.end_hold_part(ctx, v))
    parts.append(daylib.qc_part(ctx, v, "D2"))
    return parts


def run(ctx):
    vs = daylib.versions(ctx)
    parts = [("Day 1 has the v1 and v2 pack folders (rubric: D checks run on v1 and v2; every version present is measured)", "v1" in vs and "v2" in vs, str(vs))]
    for v in vs:
        parts.extend(version_parts(ctx, v))
    return ctx.all_of(parts)
