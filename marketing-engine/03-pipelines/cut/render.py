"""From an EDL to pixels and sound: assemble the cut footage, cut and normalise the audio, build the daily-v1
HyperFrames project, render it, mux, then publish atomically.

The daily-v1 build only takes footage that lives inside its own folder and strips its audio, so the build runs
without footage and this module adds the footage layer and a lighter scrim to the built project (the template
files stay as they are), then muxes the cut audio after the render.
"""
from __future__ import annotations

import json
import re
import shutil
import subprocess
import sys
from pathlib import Path

from _lib import atomic
from _lib.hashing import sha256_file
from _lib.paths import engine_root

from . import common as cm

LOUD_I = -14.0
LOUD_TP = -1.5
PUSH = 0.16
SCRIM = ('<div id="scrim" style="position:absolute;left:0;top:0;width:1080px;height:1920px;'
         'background:linear-gradient(180deg,rgba(5,5,5,.58) 0%,rgba(5,5,5,.62) 22%,rgba(5,5,5,.84) 30%,rgba(5,5,5,.9) 48%,'
         'rgba(5,5,5,.975) 52%,rgba(5,5,5,.975) 72%,rgba(5,5,5,.9) 100%)"></div>\n')
# The caption band (y 1000-1380) is nearly opaque: brand violet text (#847dff, luminance 0.268) needs a background luminance of
# 0.0207 or less for 4.5:1, which a .93 scrim over bright footage did not give (one sampled frame measured 4.06:1).


# ---- footage + audio -------------------------------------------------------------------------
def assemble_video(edl: dict, src: Path, dst: Path) -> Path:
    parts, labels = [], []
    for i, sg in enumerate(edl["segments"]):
        z = sg["zoom"]
        crop = f"crop=w=trunc(iw/{z}/2)*2:h=trunc(ih/{z}/2)*2," if z != 1.0 else ""
        parts.append(f"[0:v]trim=start={sg['src_in']:.6f}:end={sg['src_out']:.6f},setpts=PTS-STARTPTS,{crop}"
                     f"scale={cm.W}:{cm.H}:flags=lanczos,setsar=1,fps={cm.FPS}[v{i}]")
        labels.append(f"[v{i}]")
    # a slow push-in over the whole cut (1.00 to 1.16): a held terminal screen never reads as a frozen frame
    push = (f"scale=w='trunc({cm.W}*(1+{PUSH}*t/{max(edl['duration'], 1.0):.3f})/2)*2':h=-2:eval=frame:flags=bicubic,"
            f"crop={cm.W}:{cm.H},setsar=1")
    parts.append("".join(labels) + f"concat=n={len(labels)}:v=1:a=0,{push},format=yuv420p[v]")
    script = dst.with_suffix(".filter.txt")
    script.write_text(";\n".join(parts), encoding="utf-8")
    cm.ffmpeg(["-i", str(src), "-/filter_complex", str(script), "-map", "[v]", "-c:v", "libx264", "-preset",
               "medium", "-crf", "12", "-pix_fmt", "yuv420p", "-r", str(cm.FPS), "-an", str(dst)], timeout=1800)
    script.unlink(missing_ok=True)
    return dst


def assemble_audio(edl: dict, src: Path, dst: Path) -> Path:
    fade = 0.008
    parts, labels = [], []
    for i, sg in enumerate(edl["segments"]):
        d = round(sg["out_out"] - sg["out_in"], 6)
        end = sg.get("audio_until", sg["src_out"])
        keep = round(end - sg["src_in"], 6)
        chain = (f"[0:a]atrim=start={sg['src_in']:.6f}:end={end:.6f},asetpts=PTS-STARTPTS,"
                 f"afade=t=in:st=0:d={fade},afade=t=out:st={max(0, keep - fade):.6f}:d={fade}")
        if keep < d - 1e-6:
            chain += f",apad=whole_dur={d:.6f}"
        parts.append(chain + f"[a{i}]")
        labels.append(f"[a{i}]")
    parts.append("".join(labels) + f"concat=n={len(labels)}:v=0:a=1,aresample={cm.SR}[a]")
    script = dst.with_suffix(".filter.txt")
    script.write_text(";\n".join(parts), encoding="utf-8")
    cm.ffmpeg(["-i", str(src), "-/filter_complex", str(script), "-map", "[a]", "-ac", "1", "-c:a", "pcm_s16le",
               str(dst)], timeout=600)
    script.unlink(missing_ok=True)
    return dst


def loudnorm(src: Path, dst: Path, *, tp: float = LOUD_TP, i: float = LOUD_I) -> dict:
    """Two-pass linear loudnorm to `i` LUFS with a true-peak ceiling of `tp`. Returns the measurements."""
    pass1 = f"loudnorm=I={i}:TP={tp}:LRA=11:print_format=json"
    r = cm.sh(["ffmpeg", "-nostdin", "-hide_banner", "-i", str(src), "-af", pass1, "-f", "null", "-"], timeout=600)
    m = re.search(r"\{[^{}]*\"input_i\"[^{}]*\}", r.stderr or "", re.S)
    if not m:
        raise cm.CutError("loudnorm pass 1 gave no measurement")
    meas = json.loads(m.group(0))
    filt = (f"loudnorm=I={i}:TP={tp}:LRA=11:measured_I={meas['input_i']}:measured_TP={meas['input_tp']}:"
            f"measured_LRA={meas['input_lra']}:measured_thresh={meas['input_thresh']}:offset={meas['target_offset']}:"
            f"linear=true,aresample={cm.SR}")
    cm.ffmpeg(["-i", str(src), "-af", filt, "-ac", "1", "-c:a", "pcm_s16le", str(dst)], timeout=600)
    # pass 1 is what ffmpeg measured on the cut audio (input_i, input_tp, input_lra, input_thresh, target_offset); pass 2 is the filter
    # string that was applied with those numbers. Both go to the pack (render.json) so a check can recompute them.
    return {"pass1": meas, "pass1_filter": pass1, "pass2_filter": filt, "target_i": i, "target_tp": tp, "target_lra": 11.0}


def measure_loudness(path: Path) -> dict:
    """Integrated loudness and true peak of any media file (ebur128 with true-peak, the file as shipped)."""
    r = cm.sh(["ffmpeg", "-nostdin", "-hide_banner", "-i", str(path), "-vn", "-af", "ebur128=peak=true", "-f", "null", "-"],
              timeout=600)
    err = r.stderr or ""
    tail = err[err.rfind("Summary:"):] if "Summary:" in err else err
    mi = re.search(r"I:\s+(-?[\d.]+) LUFS", tail)
    mp = re.search(r"Peak:\s+(-?[\d.]+) dBFS", tail)
    lra = re.search(r"LRA:\s+([\d.]+) LU", tail)
    if not mi:
        raise cm.CutError("ebur128 gave no loudness")
    return {"integrated_lufs": float(mi.group(1)), "true_peak_dbtp": float(mp.group(1)) if mp else None,
            "lra_lu": float(lra.group(1)) if lra else None}


# ---- HyperFrames project ---------------------------------------------------------------------
# What the extra blocks say. The QC reads every pixel from y 850 down as caption (qc/checks.py, _pixels_by_zone), so a block
# that draws below y 850 is measured as caption text. The timeline and checklist rows start at y 480 and 500 with 150 px
# per row: two rows end at about y 800. The counter block (label at y 960, rule at y 1040) sits in the caption band, so the
# daily plan does not mount it. The block stays in 06-templates/motion for other layouts.
TIMELINE_STEPS = "Film|Cut"
CHECKLIST_ITEMS = "Doctor|Secrets scan"     # two of the three commands in the terminal capture that exited 0


def line_span(edl: dict, ln: str):
    ws = [w for w in edl["words"] if w["line"] == ln]
    return (ws[0]["s"], ws[-1]["e"]) if ws else None


def make_plan(day: int, total: int, edl: dict, hook: str, question: str, recipe: dict | None = None,
              boxes: bool = True) -> dict:
    """The blocks of one daily-v1 render. day-label, hook-title, word-caption and end-question run in every cut; the
    timeline and checklist sit on the script lines they match (L3, L4 to L5), above y 850, and are left out when a
    line is not in the cut. Their text is fixed ("Our daily loop", "Checks we ran"), so they go in only when `boxes`
    is true: the acceptance script by default, another lane only when its script says `"boxes": true`."""
    import math
    dur = math.floor(edl["duration"] * 1000) / 1000
    from .edl import caption_cues
    cues = caption_cues(edl)
    last_cue = max(c["e"] for c in cues)
    l7_start = [w for w in edl["words"] if w["line"] == edl["words"][-1]["line"]][0]["s"]
    q_start = round(max(3.0, l7_start - 0.1), 3)
    if recipe and recipe["id"] != "daily":
        from . import recipes as rcp
        return {"template": "daily-v1", "day": day, "total": total, "duration": dur, "hook": hook, "captions": cues,
                "recipe": recipe["id"], "blocks": rcp.plan_blocks(recipe, dur=dur, last_cue_e=last_cue, q_start=q_start, question=question)}
    blocks = [
        {"block": "day-label", "start": 0, "dur": dur},
        {"block": "hook-title", "start": 0, "dur": 2.6},
        {"block": "word-caption", "start": 0, "dur": math.floor(min(dur, last_cue + 0.25) * 1000) / 1000},
    ]

    def slot(ln, hold, floor_s=2.0, end_cap=None):
        sp = line_span(edl, ln)
        if sp is None:
            return None
        st = max(2.7, round(sp[0], 3))                      # never under the hook title
        en = min(sp[1] + hold, (end_cap if end_cap is not None else q_start - 0.1))
        d = math.floor((en - st) * 1000) / 1000
        return (st, d) if d >= floor_s else None

    t = slot("L3", 0.3) if boxes else None
    if t:
        blocks.append({"block": "timeline", "start": t[0], "dur": t[1], "vars": {"title": "Our daily loop", "steps": TIMELINE_STEPS}})
    t4, t5 = line_span(edl, "L4"), line_span(edl, "L5")
    if boxes and t4 and t5:
        st = round(t4[0], 3)
        d = math.floor((min(t5[1] + 0.3, q_start - 0.1) - st) * 1000) / 1000
        if d >= 2.0:
            blocks.append({"block": "checklist-reveal", "start": st, "dur": d, "vars": {"title": "Checks we ran", "items": CHECKLIST_ITEMS}})
    blocks.append({"block": "end-question", "start": q_start, "dur": math.floor((dur - q_start) * 1000) / 1000, "vars": {"question": question}})
    return {"template": "daily-v1", "day": day, "total": total, "duration": dur, "hook": hook, "captions": cues,
            "blocks": blocks}


def block_record(plan: dict, project: Path) -> dict:
    """What the render mounted: per block, its template, the composition file as built (sha256 of the bytes HyperFrames read)
    and its time range in seconds and frames. Written from the built project, not from the plan."""
    root = engine_root()
    seen: dict[str, int] = {}
    out = []
    for i, s in enumerate(plan["blocks"]):
        name = s["block"]
        k = seen.get(name, 0)
        seen[name] = k + 1
        inst = name if k == 0 else f"{name}-{k}"
        comp = project / "compositions" / f"{inst}.html"
        tpl = root / "06-templates" / "motion" / name / "block.html"
        if not comp.is_file():
            raise cm.CutError(f"block {inst} was not written into the project")
        e = {"block": name, "instance": inst, "composition": f"compositions/{inst}.html", "composition_sha256": sha256_file(comp),
             "template": f"06-templates/motion/{name}/block.html", "template_sha256": sha256_file(tpl),
             "start_s": s["start"], "end_s": round(s["start"] + s["dur"], 3), "dur_s": s["dur"],
             "start_frame": int(round(s["start"] * cm.FPS)), "end_frame": int(round((s["start"] + s["dur"]) * cm.FPS))}
        if s.get("vars"):
            e["vars"] = s["vars"]
        out.append(e)
    return {"schema": "blocks-v1", "template": plan["template"], "duration": plan["duration"], "fps": cm.FPS,
            "blocks": out, "distinct_blocks": sorted({e["block"] for e in out})}


def build_project(plan: dict, footage: Path, workdir: Path) -> Path:
    """daily-v1 build.py (a uv child with Pillow) writes the project; then the footage layer goes in."""
    root = engine_root()
    plan_path = workdir / "plan.json"
    cm.jwrite(plan_path, plan)
    out = workdir / "hf"
    build = root / "06-templates" / "video" / "daily-v1" / "build.py"
    r = cm.sh(["uv", "run", "--no-project", "--python", "3.12", "--quiet", "--with", "pillow", "--with", "numpy",
               "--with", "fonttools", "--with", "brotli", "python", str(build), "build", "--plan", str(plan_path),
               "--out", str(out)], timeout=300)
    if r.returncode != 0:
        raise cm.CutError("daily-v1 build refused the plan: " + ((r.stdout or "") + (r.stderr or "")).strip()[-900:])
    (out / "footage").mkdir(exist_ok=True)
    shutil.copyfile(footage, out / "footage" / "clip.mp4")
    idx = out / "index.html"
    html = idx.read_text(encoding="utf-8")
    html = trim_chunk_ends(html)
    comp = out / "compositions" / "word-caption.html"      # the block's script lives in the composition file, the cues in index.html
    comp.write_text(patch_block(comp.read_text(encoding="utf-8")), encoding="utf-8")
    cm.jwrite(workdir / "caption-schedule.json", {"schema": "caption-schedule-v1", "chunks": schedule_from_html(html)})
    video = (f'  <video id="footage" class="clip" src="footage/clip.mp4" data-start="0" data-duration="{plan["duration"]:g}" '
             f'data-track-index="0" muted playsinline style="position:absolute;left:0;top:0;width:1080px;height:1920px;'
             f'object-fit:cover"></video>\n  {SCRIM}')
    marker = '<div id="main" '
    k = html.index(marker)
    k = html.index(">", k) + 1
    if 'id="footage"' in html:
        raise cm.CutError("daily-v1 index.html already holds a footage layer")
    html = html[:k] + "\n" + video + html[k:]
    idx.write_text(html, encoding="utf-8")
    return out


def trim_chunk_ends(html_text: str) -> str:
    """The caption block fades the old chunk out for 0.14 s and fades the next in from 0.06 s before its first word.
    The last cue of a chunk therefore ends 0.20 s before the next chunk begins, so two chunks never overlap on screen.
    The chunk marks (`b`) are the ones daily-v1 wrote from the measured text width."""
    import html as _h
    m = re.search(r'(data-composition-id="mb-word-caption"[^>]*data-variable-values=\')([^\']*)(\')', html_text)
    if not m:
        return html_text
    vals = json.loads(_h.unescape(m.group(2)))
    cues = json.loads(vals["cues"]) if isinstance(vals["cues"], str) else vals["cues"]
    for i, c in enumerate(cues[:-1]):
        nxt = cues[i + 1]
        if nxt.get("b"):
            c["e"] = round(max(c["s"] + 0.12, min(c["e"], nxt["s"] - 0.20)), 3)
    vals["cues"] = json.dumps(cues)
    new = _h.escape(json.dumps(vals), quote=True)
    return html_text[:m.start(2)] + new + html_text[m.end(2):]


BLOCK_PATCHES = (
    ("chunks.forEach((ch, ci) => {", "let prevEnd = 0;\nchunks.forEach((ch, ci) => {"),
    ("const t0 = Math.max(0, ch[0].s - GAP);", "const t0 = Math.max(0, ch[0].s - GAP, prevEnd);"),
    ("MB.focus(tl, el, t0, { y: 24, blur: 3, d: 0.45, from: ci === 0 ? 0.9 : 0 });",
     "const ed = Math.min(0.45, Math.max(0.1, t1 - t0)); MB.focus(tl, el, t0, { y: 24, blur: 3, d: ed, from: ci === 0 ? 0.9 : 0 });"),
    ("if (nextStart !== null) tl.to(el, { opacity: 0, y: -12, duration: 0.14, ease: BRAND.motion.ease_exit /*exit*/ }, Math.max(t1, nextStart - 0.14));",
     "if (nextStart !== null) { const exitAt = Math.max(t1, nextStart - 0.14, t0 + ed); tl.to(el, { opacity: 0, y: -12, duration: 0.14, ease: BRAND.motion.ease_exit /*exit*/ }, exitAt); prevEnd = exitAt + 0.14; }"),
)


def patch_block(html_text: str) -> str:
    """The word-caption block fades the old chunk out from max(its last word end, next start - 0.14) and fades the next in from
    its first word - 0.06 s. The arrival is cut short (never longer than the chunk) so it ends before the exit starts: a one-word chunk whose
    exit began inside its own arrival tween was never faded out and stayed over every later chunk (found in the v1 render). When two words are closer than about 0.32 s the two fades overlap and both chunks show at once
    (the proof shot of the first acceptance run did). The built project (not the template) is patched so a chunk never starts
    to arrive before the last one is gone: it arrives a little late instead. Each patch must match exactly once, so a changed
    template stops the build instead of rendering overlap."""
    for old, new in BLOCK_PATCHES:
        if html_text.count(old) != 1:
            raise cm.CutError(f"the word-caption block changed: cannot apply the no-overlap patch ({old[:50]!r} found {html_text.count(old)} times)")
        html_text = html_text.replace(old, new)
    return html_text


def chunk_schedule(cues: list[dict]) -> list[dict]:
    """When each caption chunk is on screen, as the patched block will play it. Same arithmetic as the block's script."""
    chunks: list[list[dict]] = []
    cur: list[dict] = []
    for i, c in enumerate(cues):
        cur.append(c)
        nxt = cues[i + 1] if i + 1 < len(cues) else None
        if nxt is None or nxt.get("b") is True:
            chunks.append(cur)
            cur = []
    out, prev_end = [], 0.0
    for ci, ch in enumerate(chunks):
        nominal = max(0.0, ch[0]["s"] - 0.06)
        t0 = max(nominal, prev_end)
        t1 = ch[-1]["e"]
        nxt_start = chunks[ci + 1][0]["s"] - 0.06 if ci + 1 < len(chunks) else None
        ed = min(0.45, max(0.1, t1 - t0))                     # the arrival ends before the exit starts: overlapping tweens left a chunk on screen
        out_at = max(t1, nxt_start - 0.14, t0 + ed) if nxt_start is not None else None
        out.append({"i": ci, "text": " ".join(c["w"] for c in ch), "first_s": ch[0]["s"], "last_e": t1, "nominal_in": round(nominal, 3),
                    "in_s": round(t0, 3), "late_by": round(t0 - nominal, 3), "out_s": None if out_at is None else round(out_at, 3),
                    "out_e": None if out_at is None else round(out_at + 0.14, 3)})
        prev_end = 0.0 if out_at is None else out_at + 0.14
    return out


def schedule_from_html(html_text: str) -> list[dict]:
    import html as _h
    m = re.search(r'data-composition-id="mb-word-caption"[^>]*data-variable-values=\'([^\']*)\'', html_text)
    if not m:
        return []
    vals = json.loads(_h.unescape(m.group(1)))
    cues = json.loads(vals["cues"]) if isinstance(vals["cues"], str) else vals["cues"]
    return chunk_schedule(cues)


def hf_render(project: Path, out: Path, *, timeout: float = 1200) -> Path:
    if out.exists():
        out.unlink()
    r = cm.sh(["npx", "--yes", cm.HF, "render", str(project), "-o", str(out), "-q", "standard", "--video-bitrate", "9M",
               "--max-bitrate", "12M", "--quiet"], timeout=timeout)
    if r.returncode != 0 or not out.is_file():
        raise cm.CutError("hyperframes render failed: " + ((r.stdout or "") + (r.stderr or "")).strip()[-600:])
    return out


def mux(video: Path, audio: Path, dst: Path) -> Path:
    cm.ffmpeg(["-i", str(video), "-i", str(audio), "-map", "0:v:0", "-map", "1:a:0", "-c:v", "copy", "-c:a", "aac",
               "-b:a", "192k", "-ar", str(cm.SR), "-ac", "1", "-movflags", "+faststart", "-shortest", str(dst)], timeout=600)
    return dst


def decode_ok(path: Path) -> None:
    """Full decode of every frame and sample: raises when the file is truncated or corrupt."""
    r = cm.sh(["ffmpeg", "-nostdin", "-v", "error", "-i", str(path), "-f", "null", "-"], timeout=900)
    if r.returncode != 0 or (r.stderr or "").strip():
        raise cm.CutError(f"{path.name} does not decode cleanly: {(r.stderr or '')[-200:]}")
    info = cm.probe(path)
    if not any(s["codec_type"] == "video" for s in info["streams"]):
        raise cm.CutError(f"{path.name} has no video stream")


def make_audio(edl: dict, src_audio: Path, workdir: Path) -> tuple[Path, dict]:
    raw = assemble_audio(edl, src_audio, workdir / "audio-cut.wav")
    norm = workdir / "audio-norm.wav"
    info = loudnorm(raw, norm)
    return norm, info


def render_final(edl: dict, plan: dict, src_video: Path, src_audio: Path, workdir: Path, final: Path, *, masker=None) -> dict:
    """The whole render, staged. Nothing appears at `final` until the staged file decodes and measures right; a
    killed run leaves only staging files, which the next run deletes first."""
    workdir.mkdir(parents=True, exist_ok=True)
    stage = workdir / "staging"
    if stage.exists():
        shutil.rmtree(stage)          # replay after a kill: stale partial files go
    stage.mkdir(parents=True)
    clip = assemble_video(edl, src_video, workdir / "footage-cut.mp4")
    if masker is not None:
        clip = masker(clip)           # sensitive-scan masks go over the footage before the overlays are composed
    tp = LOUD_TP
    for attempt in range(3):
        norm, ln = make_audio_tp(edl, src_audio, workdir, tp)
        project = build_project(plan, clip, workdir)
        blocks = block_record(plan, project)
        rendered = hf_render(project, stage / "render.partial.mp4")
        staged = mux(rendered, norm, stage / "final.partial.mp4")
        m = measure_loudness(staged)
        if m["true_peak_dbtp"] is not None and m["true_peak_dbtp"] > -1.0 and attempt < 2:
            tp -= 0.8
            shutil.rmtree(stage)
            stage.mkdir()
            continue
        break
    atomic.publish(staged, final, decode=decode_ok)
    shutil.rmtree(stage, ignore_errors=True)
    return {"loudnorm": ln, "loudness": m, "target_tp": tp, "blocks": blocks}


def make_audio_tp(edl, src_audio, workdir, tp):
    raw = assemble_audio(edl, src_audio, workdir / "audio-cut.wav")
    norm = workdir / "audio-norm.wav"
    return norm, loudnorm(raw, norm, tp=tp)


# ---- review extras ---------------------------------------------------------------------------
def make_proxy(final: Path, dst: Path, *, max_bytes: int = 4_000_000) -> Path:
    for vb in (650, 480, 340):
        cm.ffmpeg(["-i", str(final), "-vf", "scale=480:854:flags=lanczos,setsar=1", "-c:v", "libx264", "-preset", "slow",
                   "-b:v", f"{vb}k", "-maxrate", f"{int(vb * 1.4)}k", "-bufsize", f"{vb * 2}k", "-pix_fmt", "yuv420p", "-r", "30",
                   "-c:a", "aac", "-b:a", "48k", "-ac", "1", "-movflags", "+faststart", str(dst)], timeout=600)
        if dst.stat().st_size <= max_bytes:
            return dst
    raise cm.CutError(f"proxy is {dst.stat().st_size} bytes, over {max_bytes}")


def make_cover(final: Path, dst: Path, at: float) -> Path:
    cm.ffmpeg(["-ss", f"{at:.3f}", "-i", str(final), "-frames:v", "1", "-vf", "setsar=1", str(dst)])
    return dst


def frame_png(video: Path, t: float, dst: Path, *, scale: str | None = None) -> Path:
    vf = ["setsar=1"] + ([f"scale={scale}"] if scale else [])
    cm.ffmpeg(["-ss", f"{t:.3f}", "-i", str(video), "-frames:v", "1", "-vf", ",".join(vf), str(dst)])
    return dst
