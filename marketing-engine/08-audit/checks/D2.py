"""D2: measure cuts, silence, freezes, visual rhythm and repeated speech from every final render.
Detected cuts must reconcile with the EDL; local whisper transcribes every rendered cut span without EDL words."""
import csv
import difflib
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
    ok, lines = det(ctx, f, "silencedetect=n=-45dB:d=0.05,ashowinfo", r"silence_(start|end)|ashowinfo")
    coverage = []
    for ln in lines:
        if "ashowinfo" not in ln:
            continue
        m = re.search(r"pts_time:([-\d.e+]+).*rate:(\d+).*nb_samples:(\d+)", ln)
        if not m:
            return False, []
        t, rate, n = float(m.group(1)), int(m.group(2)), int(m.group(3))
        if not math.isfinite(t) or rate <= 0 or n <= 0:
            return False, []
        coverage.append((t, t + n / rate))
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


def overlay_only(threshold, words, tmp, indices, ocr):
    """Exclude only OCR-confirmed overlay text; the remaining picture must stay below the same jump threshold."""
    from PIL import Image, ImageDraw
    n = 108 * 192
    frames = []
    with (tmp / "small.gray").open("rb") as raw:
        for i in indices:
            raw.seek(i * n)
            frames.append(raw.read(n))
    if any(len(frame) != n for frame in frames):
        return False
    mask, boxes = Image.new("L", (108, 192), 1), []
    draw = ImageDraw.Draw(mask)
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
            boxes[-1].add((text, x // 5 - 1, y // 5 - 1, (x + w + 4) // 5 + 1, (y + h + 4) // 5 + 1))
    for _, *box in boxes[0] ^ boxes[1]:
        draw.rectangle(box, fill=0)
    kept = sum(mask.tobytes())
    return (3 * n / 4 <= kept < n and
            sum(abs(a - b) * m for a, b, m in zip(*frames, mask.tobytes())) / kept < threshold)


def jumps(ctx, f, overlays=True):
    """Measure source jumps on the final at JUMP_MIN and JUMP_X times median frame difference, excluding proven text changes.
    Returns (decode ok, median, events), retaining every transition timestamp for EDL and audio checks."""
    c = ctx.sh(["ffmpeg", "-nostats", "-hide_banner", "-v", "error", "-i", str(ctx.path(f)), "-an", "-vf",
                "fps=30,scale=108:192,format=gray,tblend=all_mode=difference,signalstats,metadata=print:key=lavfi.signalstats.YAVG:file=-",
                "-f", "null", "-"], timeout=300)
    pts = [(float(m.group(1)), None) for m in (re.search(r"pts_time:([\d.]+)", ln) for ln in c.lines()) if m]
    ys = [float(m.group(1)) for m in (re.search(r"YAVG=([\d.]+)", ln) for ln in c.lines()) if m]
    if not c.ok or not pts or len(pts) != len(ys):
        return False, 0.0, []
    d = sorted(ys)
    med = d[len(d) // 2]
    ev = [(t, y) for (t, _), y in zip(pts, ys) if y >= max(JUMP_MIN, JUMP_X * med)]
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
                        f"fps=30,select='{select}',split[a][b];[a]scale=108:192,format=gray[small];[b]scale=540:960:flags=area,format=gray[large]",
                        "-map", "[small]", "-fps_mode", "passthrough", "-pix_fmt", "gray", "-f", "rawvideo", str(tmp / "small.gray"),
                        "-map", "[large]", "-fps_mode", "passthrough", str(tmp / "frame-%04d.png")], timeout=300, cache=False)
            pngs = [tmp / f"frame-{i:04d}.png" for i in range(1, len(indices) + 1)]
            frames_ok = (c.ok and (tmp / "small.gray").is_file() and
                         (tmp / "small.gray").stat().st_size == len(indices) * 108 * 192 and all(p.is_file() for p in pngs))
            if frames_ok:
                listing = tmp / "frames.txt"
                listing.write_text("".join(f"{p}\n" for p in pngs), encoding="utf-8")
                c = ctx.sh(["tesseract", str(listing), "stdout", "--psm", "11", "tsv"], timeout=300, cache=False, env={"OMP_THREAD_LIMIT": "1"})
                for row in csv.DictReader((c.stdout or c.out).splitlines(), delimiter="\t"):
                    try:
                        ocr.setdefault(int(row["page_num"]), []).append(row)
                    except (KeyError, TypeError, ValueError):
                        ocr.clear()
                        break
                frames_ok = c.ok and set(ocr) == set(range(1, len(indices) + 1))
        for t, y in ev:
            pair = (round(t * 30) - 1, round(t * 30))
            if not (frames_ok and (ws := candidates.get(t)) and all(i in positions for i in pair) and
                    overlay_only(max(JUMP_MIN, JUMP_X * med), ws, tmp, [positions[i] for i in pair], ocr)):
                source.append((t, y))
    finally:
        checklib.rmtree(tmp)
    return True, med, source


def level_at(ctx, f, t):
    c = ctx.sh(["ffmpeg", "-nostats", "-hide_banner", "-ss", f"{max(0, t - 0.04):.3f}", "-t", "0.08", "-i", str(ctx.path(f)), "-vn", "-af", "volumedetect", "-f", "null", "-"], timeout=120)
    m = re.search(r"mean_volume:\s*(-?inf|-?[\d.]+)", c.out)
    if not c.ok or not m:
        return None
    return float("-inf") if m.group(1).endswith("inf") else float(m.group(1))


def cut_detect_parts(ctx, v, f, edl, measured=None, dur=None):
    ok, med, ev = jumps(ctx, f) if measured is None else measured
    if dur is None:
        dur = float(((checklib.probe(ctx, f) or {}).get("format") or {}).get("duration", 0) or 0)
    cuts = [c.get("out_t") for c in edl.get("cuts", []) if isinstance(c, dict) and isinstance(c.get("out_t"), (int, float))]

    def hit(t):
        return next((e for e in ev if abs(e[0] - t) <= TOL), None)

    seen = {t: hit(t) for t in cuts}
    missing = [t for t, e in seen.items() if e is None]
    unlisted = [t for t, _ in ev if not any(abs(t - c) <= TOL for c in cuts)]
    quiet = {t: level_at(ctx, f, t) for t, _ in ev}
    loud = [t for t, x in quiet.items() if x is None or x > SILENT_DB]
    parts = [(f"{v} every EDL cut matches a render jump (>= {JUMP_MIN} and {JUMP_X:.0f}x median frame difference) within 1 frame, with no unlisted render cuts",
              ok and bool(cuts) and len(cuts) == len(seen) == len(ev) and not missing and not unlisted,
              f"decode ok {ok}; median frame diff {med:.2f}; {len(ev)} jumps measured; edl cuts {len(cuts)}; missing {missing}; unlisted {unlisted}"),
             (f"{v} each cut jump measured in the render falls in silence ({SILENT_DB:.0f} dB or quieter, 80 ms window on the final)", ok and bool(ev) and not loud,
              f"levels {quiet}; too loud or unmeasured at {loud}")]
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
                    "fps=30,scale=108:192,format=gray,tblend=all_mode=difference,signalstats,metadata=print:key=lavfi.signalstats.YAVG:file=-",
                    "-f", "null", "-"], timeout=120)
        ys = [float(m.group(1)) for m in re.finditer(r"YAVG=([\d.]+)", c.out)]
        ctl_levels[t] = max(ys) if c.ok and ys else None
    ctl_hits = [t for t, y in ctl_levels.items() if y is not None and y >= max(JUMP_MIN, JUMP_X * med)]
    ctl_ok = control_ok and bool(ctl) and all(y is not None for y in ctl_levels.values())
    parts.append((f"{v} negative control: non-cut render times (0.5 s beside cuts, or gap midpoints) are mostly quiet picture differences",
                  ok and ctl_ok and len(ctl_hits) <= len(ctl) // 2,
                  f"controls measured {ctl_ok}; differences {ctl_levels}; {len(ctl_hits)}/{len(ctl)} jumps (at most {len(ctl) // 2} allowed); cuts hit {len(cuts) - len(missing)}/{len(cuts)}"))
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
        return (name, False, "render jumps do not reconcile with the EDL; kept speech spans cannot be established")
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

    def mean_db(extra):
        c = ctx.sh(["ffmpeg", "-nostats", "-hide_banner", *extra, "-i", str(ctx.path(f)), "-vn", "-af", "volumedetect", "-f", "null", "-"], timeout=120)
        m = re.search(r"mean_volume:\s*(-?inf|-?[\d.]+)", c.out)
        if not c.ok or not m:
            return None
        return float("-inf") if m.group(1).endswith("inf") else float(m.group(1))

    whole = mean_db([])
    levels = {round(t, 2): mean_db(["-ss", f"{max(0, t - 0.04):.3f}", "-t", "0.08"]) for t in cuts}
    loud = [t for t, x in levels.items() if x is None or whole is None or whole == float("-inf") or x > whole - 30]
    parts.append((f"{v} every cut point is 30 dB or more under the file's mean level, measured on the final (80 ms window)", bool(cuts) and whole is not None and not loud,
                  f"file mean {whole} dB; cut levels {levels}; too loud or unmeasured at {loud}"))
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
    cut_parts = cut_detect_parts(ctx, v, f, edl, measured, dur)
    parts.extend(cut_parts)
    ok_b, black = det(ctx, f, "blackdetect=d=0.1:pic_th=0.998:pix_th=0.04", r"black_start")
    parts.append((f"{v} blackdetect ran to the end and finds nothing", ok_b and not black, f"decode ok {ok_b}; {len(black)} hits"))
    ok_f, freeze = det(ctx, f, "freezedetect=n=-60dB:d=0.6", r"freeze_start")
    parts.append((f"{v} freezedetect ran to the end and finds no frozen picture of 0.6 s or more", ok_f and not freeze, f"decode ok {ok_f}; {len(freeze)} hits"))
    parts.append(visible_part(ctx, v, f, dur))
    parts.append(repeat_part(ctx, v, f, dur, measured, reconciled=cut_parts[0][1]))
    parts.append(daylib.end_hold_part(ctx, v))
    parts.append(daylib.qc_part(ctx, v, "D2"))
    return parts


def run(ctx):
    vs = daylib.versions(ctx)
    parts = [("Day 1 has the v1 and v2 pack folders (rubric: D checks run on v1 and v2; every version present is measured)", "v1" in vs and "v2" in vs, str(vs))]
    for v in vs:
        parts.extend(version_parts(ctx, v))
    return ctx.all_of(parts)
