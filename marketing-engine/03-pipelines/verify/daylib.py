"""Helpers for the Day 1 video checks (D1 to D8, HG5 to HG7): the pack folders and the checks that every version shares."""
from __future__ import annotations

import json
import os
from pathlib import Path

from . import checklib

DAY = "07-outputs/acceptance-01/day01"


def versions(ctx) -> list[str]:
    base = ctx.O / "day01"
    return sorted(p.name for p in base.iterdir() if p.is_dir() and p.name.startswith("v")) if base.is_dir() else []


def rel(v: str, name: str = "") -> str:
    return f"{DAY}/{v}/{name}".rstrip("/")


def qc_for(ctx, v: str) -> dict:
    return ctx.json(rel(v, "qc.json"), {}) or {}


# The qc.json entries each rubric needs (level "required"), pinned here by the verifier: deleting an entry, or flipping it to a
# lower level, does not make a part pass. Each one is also bound to the final's SHA-256 through qc.json's own `sha256`.
REQUIRED_QC = {
    "D1": ("container.audio", "container.bitrate", "container.codec", "container.duration", "container.fps", "container.profile",
           "container.proxy", "container.size", "container.watermark"),
    "D2": ("cuts.black", "cuts.dead_air", "cuts.end_hold", "cuts.freeze", "cuts.repeat", "cuts.silence", "cuts.word", "rhythm.visual"),
    "D3": ("captions.contrast", "captions.cues", "captions.font", "captions.last_sentence", "captions.lines", "captions.no_overlap",
           "captions.no_overlap_frames", "captions.ocr", "captions.offset", "captions.onset", "captions.safe_zone", "captions.schedule",
           "captions.vtt", "captions.wer"),
    "D4": ("ending.no_begging", "ending.question", "hook.day_label", "hook.first_frame", "hook.first_frame_content", "hook.first_word",
           "hook.visible", "hook.words"),
    "D5": ("audio.loudness", "audio.true_peak"),
}


# Where each pinned qc.json entry is re-measured by the verifier itself, from the render's bytes (the producer's `pass` bit is never
# the evidence). Every id of REQUIRED_QC is listed; a test keeps the two in step, so a new required entry cannot be added without
# naming the measurement that covers it. D1/D2/D4/D5 measure in their own check bodies; D3 measures in `caption_parts`.
MEASURED = {
    "container.audio": "container_parts", "container.bitrate": "container_parts", "container.codec": "container_parts",
    "container.duration": "container_parts", "container.fps": "container_parts", "container.profile": "container_parts",
    "container.proxy": "container_parts", "container.size": "container_parts", "container.watermark": "D1 corner OCR",
    "cuts.black": "D2 blackdetect", "cuts.dead_air": "D2 silencedetect", "cuts.end_hold": "end_hold_part",
    "cuts.freeze": "D2 freezedetect", "cuts.repeat": "D2 take similarity", "cuts.silence": "D2 cut levels",
    "cuts.word": "D2 cut levels", "rhythm.visual": "D2 freezedetect",
    "captions.contrast": "capmeasure", "captions.cues": "D3 cue sanity", "captions.font": "capmeasure",
    "captions.last_sentence": "D3 last cue", "captions.lines": "capmeasure rows", "captions.no_overlap": "D3 cue overlap",
    "captions.no_overlap_frames": "capmeasure rows", "captions.ocr": "capmeasure tesseract", "captions.offset": "capmeasure onsets",
    "captions.onset": "capmeasure onsets", "captions.safe_zone": "capmeasure", "captions.schedule": "caption_file_parts",
    "captions.vtt": "caption_file_parts", "captions.wer": "D3 whisper",
    "ending.no_begging": "D4 text scan", "ending.question": "D4 script", "hook.day_label": "D4 OCR", "hook.first_frame": "D4 luma",
    "hook.first_frame_content": "D4 Jev frame 0", "hook.first_word": "D4 silencedetect", "hook.visible": "D4 OCR", "hook.words": "D4 hook text",
    "audio.loudness": "D5 ebur128", "audio.true_peak": "D5 ebur128",
}


def qc_part(ctx, v: str, *rubrics: str) -> tuple[str, bool, str]:
    """The pack's qc.json is a record the verifier does not trust as evidence (P13-CL-3, P13-daylib-qc). What this part checks:
      * every pinned required entry for these rubric codes is present at level required and bound to the final's SHA-256;
      * no producer entry reports a FAIL (a failed producer check is never ignored);
      * every pinned entry is one the verifier re-measures itself (MEASURED names where), so a producer `pass` is never what makes
        a property count: the measuring parts (container_parts, capmeasure, caption_file_parts, end_hold_part and the D1/D2/D4/D5
        bodies) decide that, and a producer `pass` that they contradict fails in them."""
    qc = qc_for(ctx, v)
    final = ctx.sha(rel(v, "final-9x16.mp4"))
    ok, bad = checklib.qc_ok(qc, *rubrics)
    n = len(checklib.qc_checks(qc, *rubrics))
    have = {c.get("id"): c for c in checklib.qc_checks(qc, *rubrics) if isinstance(c, dict)}
    need = [i for r in rubrics for i in REQUIRED_QC.get(r, ())]
    missing = [i for i in need if i not in have or have[i].get("level") != "required"]
    unmeasured = [i for i in need if i not in MEASURED]
    same = bool(final) and qc.get("sha256") == final
    return (f"{v} qc.json {'/'.join(rubrics)}: every pinned entry is present, bound to the final bytes, none reports a failure, and each one is re-measured here",
            ok and same and not missing and not unmeasured,
            f"{n} entries; qc sha matches final {same}; missing or not required {missing[:4]}; not re-measured here {unmeasured[:4]}; " + "; ".join(bad[:3]))


def caption_file_parts(ctx, v: str) -> list[tuple[str, bool, str]]:
    """The caption entries of qc.json that are pure functions of files in the pack, recomputed here from those files: captions.vtt and
    the caption schedule, each against the cues of edl.json."""
    try:
        from cut import edl as edlmod
        from qc import checks as qck
        cues = edlmod.caption_cues(ctx.json(rel(v, "edl.json"), {}) or {})
        vtt = qck.vtt_check(ctx.text(rel(v, "captions.vtt")) or None, cues)
        sch = {c["id"]: c for c in qck.schedule_checks(ctx.json(rel(v, "caption-schedule.json"), None), cues)}
    except Exception as exc:  # noqa: BLE001 - a pack the verifier cannot read is not a pass
        why = f"{type(exc).__name__}: {str(exc)[:100]}"
        return [(f"{v} {k} recomputed here from the pack files", False, why) for k in ("captions.vtt", "caption schedule")]
    s1, s2 = sch.get("captions.schedule", {}), sch.get("captions.no_overlap", {})
    return [(f"{v} captions.vtt holds exactly the cue chunks of edl.json (text and times within 5 ms; recomputed here)", bool(vtt.get("pass")), str(vtt.get("value"))),
            (f"{v} caption-schedule.json holds exactly the cue words in order and no two chunks overlap (recomputed here)",
             bool(s1.get("pass")) and bool(s2.get("pass")), f"{s1.get('value')}; {s2.get('value')}")]


def end_hold_part(ctx, v: str) -> tuple[str, bool, str]:
    """The end card holds at most 2.0 s after the last word: the render's probed duration minus edl.json's last_word_e."""
    end = float((ctx.json(rel(v, "edl.json"), {}) or {}).get("last_word_e", 0) or 0)
    dur = float(((checklib.probe(ctx, rel(v, "final-9x16.mp4")) or {}).get("format") or {}).get("duration", 0) or 0)
    tail = dur - end
    return (f"{v} the end card holds at most 2.0 s after the last word (probed duration minus edl last_word_e)", dur > 0 and end > 0 and 0 <= tail <= 2.0,
            f"duration {dur:.2f} s, last word ends {end:.2f} s, hold {tail:.2f} s")


def caption_parts(ctx, v: str) -> list[tuple[str, bool, str]]:
    """RUBRIC D3 caption safe zone, font size, contrast and timing, measured here from the video and audio bytes
    (verify/capmeasure.py), not read from qc.json."""
    from . import capmeasure
    m = capmeasure.measure(ctx, v, rel(v, "final-9x16.mp4"), rel(v, "captions.vtt"))
    if not m.get("ok"):
        why = str(m.get("why"))
        return [(f"{v} {k} measured from the render here", False, why) for k in ("caption safe zone", "caption font size", "caption contrast", "caption rows", "caption OCR", "caption timing")]
    n = m["frames"]
    return [
        (f"{v} caption box inside the caption band in every one of {n} sampled frames (measured here from the pixels), with a caption in each",
         m["safe_zone"], f"outside {m['outside'][:2]}; no caption {m['no_caption_frames'][:3]}"),
        (f"{v} tallest one-line caption is 56 px or more at 1080 wide (measured here)", m["font"], f"{m['tallest_one_line']} px"),
        (f"{v} caption text contrast 4.5:1 or better against the 95th-percentile background in every sampled frame (measured here)", m["contrast"], f"worst {m['worst_contrast']}:1"),
        (f"{v} no sampled frame shows more than two caption rows (second-line and stale-chunk check, measured here)", m["rows_ok"], f"max rows {m['max_rows']}"),
        (f"{v} the caption on screen reads back as the cue's own text in {int(capmeasure.OCR_SHARE * 100)}% of sampled frames, with no other chunk's text (tesseract run here)",
         m["ocr"], f"{m['ocr_ok_share']} read back at {capmeasure.OCR_READ}; stray {[(r['t'], r['got']) for r in m['ocr_stray']]}"),
        (f"{v} captions start within 200 ms (95th percentile) and 80 ms (median) of the first voiced audio after a pause (measured here on a 10 ms loudness curve)",
         m["timing"], f"{m['onsets']} onsets; median {m['onset_median']}; p95 {m['onset_p95']}"),
    ]


def container_parts(ctx, v: str) -> list[tuple[str, bool, str]]:
    f = rel(v, "final-9x16.mp4")
    pr = checklib.probe(ctx, f)
    out = []
    if not pr:
        return [(f"{v} ffprobe reads {f}", False, "ffprobe failed or file missing")]
    vs, au, fmt = checklib.video_stream(pr), checklib.audio_stream(pr), pr.get("format", {})
    fr = checklib.fps(vs)
    dur = float(fmt.get("duration", 0) or 0)
    br = float(fmt.get("bit_rate", 0) or 0) / 1e6
    out.append((f"{v} 1080x1920", (vs.get("width"), vs.get("height")) == (1080, 1920), f"{vs.get('width')}x{vs.get('height')}"))
    out.append((f"{v} H.264 High yuv420p", vs.get("codec_name") == "h264" and str(vs.get("profile", "")).lower() == "high" and vs.get("pix_fmt") == "yuv420p",
                f"{vs.get('codec_name')} {vs.get('profile')} {vs.get('pix_fmt')}"))
    out.append((f"{v} constant 30 fps", vs.get("r_frame_rate") == "30/1" and vs.get("avg_frame_rate") == "30/1", f"r {vs.get('r_frame_rate')} avg {vs.get('avg_frame_rate')}"))
    out.append((f"{v} AAC 48 kHz", au.get("codec_name") == "aac" and str(au.get("sample_rate")) == "48000", f"{au.get('codec_name')} {au.get('sample_rate')}"))
    out.append((f"{v} 8-12 Mbps", 8.0 <= br <= 12.0, f"{br:.2f} Mbps"))
    out.append((f"{v} duration 20-45 s", 20 <= dur <= 45, f"{dur:.2f} s"))
    px = ctx.path(rel(v, "proxy-480.mp4"))
    ppr = checklib.probe(ctx, px) if px.is_file() else None
    pvs = checklib.video_stream(ppr) if ppr else {}
    psize = px.stat().st_size if px.is_file() else 0
    p480 = 480 in (pvs.get("width"), pvs.get("height"))
    out.append((f"{v} proxy-480.mp4 is a 480p video of 4 MB or less", bool(pvs) and p480 and 0 < psize <= 4_000_000,
                f"{psize if px.is_file() else 'missing'} bytes; {pvs.get('width')}x{pvs.get('height')}" if px.is_file() else "missing"))
    man = ctx.json(rel(v, "manifest.json"), {}) or {}
    inputs = [i for i in (man.get("inputs") or []) if isinstance(i, dict)]
    root = Path(os.path.abspath(ctx.root))
    drift, roles = [], set()
    for i in inputs:
        path = str(i.get("path") or "")
        lex = Path(os.path.normpath(os.path.abspath(ctx.path(rel(v)) / path)))   # inside the repo by path; assets/ may be a link
        inside = root in lex.parents
        p = lex.resolve()
        if not path or not inside or not p.is_file() or ctx.sha(p) != i.get("sha256"):
            drift.append(path or "<no path>")
            continue
        roles.add(i.get("role"))
    need = {"source-footage", "script"}
    out.append((f"{v} original footage and script re-hash to the manifest", need <= roles and not drift,
                f"{len(inputs)} inputs; roles hashed {sorted(r for r in roles if r)}; changed or outside the repo {drift}"))
    return out


def human_tick_pending(ctx, what: str) -> list[str]:
    """The D6 private-content tick, re-verified through the gate ledger for the exact v1 final bytes (qc/tick.py
    verify_tick: registered request for this SHA-256, Slack card, current approval from an allowed person, audit row,
    clean cross-check and hash chain). A bare approvals.jsonl row does not clear it. Returns [] when the tick holds."""
    final = ctx.path(rel("v1", "final-9x16.mp4"))
    if not final.is_file():
        return [f"{what} (v1 final-9x16.mp4 is missing)"]
    try:
        from _lib.data import Store
        from gate import identity
        from qc.tick import verify_tick
        ctx.sha(final)
        res = verify_tick(final, Store(ctx.root), identity.load(ctx.root), rehearsal=False)
    except Exception as exc:  # noqa: BLE001 - an unreadable ledger is "not ticked"
        return [f"{what} (ledger not readable: {type(exc).__name__})"]
    return [] if res.get("ok") else [f"{what} (gate ledger: {'; '.join(res.get('reasons') or ['no approval'])[:200]})"]
