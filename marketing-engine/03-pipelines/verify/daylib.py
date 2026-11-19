"""Helpers for the Day 1 video checks (D1 to D8, HG5 to HG7): the pack folders and the checks that every version shares."""
from __future__ import annotations

import json
import os
from pathlib import Path

from . import checklib

DAY = "07-outputs/acceptance-01/day01"


def versions(ctx) -> list[str]:
    base = ctx.path(DAY)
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


def qc_part(ctx, v: str, *rubrics: str) -> tuple[str, bool, str]:
    """The pack's qc.json: every pinned required entry for these rubric codes is present at level required and passes, and
    the qc.json is about the bytes now on disk. The entries are producer-written, so the checks measure the properties
    themselves as well (container_parts, the D2/D4/D5 check bodies, `caption_parts`); this part proves the set is complete."""
    qc = qc_for(ctx, v)
    final = ctx.sha(rel(v, "final-9x16.mp4"))
    ok, bad = checklib.qc_ok(qc, *rubrics)
    n = len(checklib.qc_checks(qc, *rubrics))
    have = {c.get("id"): c for c in checklib.qc_checks(qc, *rubrics) if isinstance(c, dict)}
    need = [i for r in rubrics for i in REQUIRED_QC.get(r, ())]
    missing = [i for i in need if i not in have or have[i].get("level") != "required"]
    same = bool(final) and qc.get("sha256") == final
    return (f"{v} qc.json {'/'.join(rubrics)}: every pinned required entry is present and passes, and it describes the final bytes on disk", ok and same and not missing,
            f"{n} entries; qc sha matches final {same}; missing or not required {missing[:4]}; " + "; ".join(bad[:3]))


def caption_parts(ctx, v: str) -> list[tuple[str, bool, str]]:
    """RUBRIC D3 caption safe zone, font size, contrast and timing, measured here from the video and audio bytes
    (verify/capmeasure.py), not read from qc.json."""
    from . import capmeasure
    m = capmeasure.measure(ctx, v, rel(v, "final-9x16.mp4"), rel(v, "captions.vtt"))
    if not m.get("ok"):
        why = str(m.get("why"))
        return [(f"{v} {k} measured from the render here", False, why) for k in ("caption safe zone", "caption font size", "caption contrast", "caption timing")]
    n = m["frames"]
    return [
        (f"{v} caption box inside the caption band in every one of {n} sampled frames (measured here from the pixels), with a caption in each",
         m["safe_zone"], f"outside {m['outside'][:2]}; no caption {m['no_caption_frames'][:3]}"),
        (f"{v} tallest one-line caption is 56 px or more at 1080 wide (measured here)", m["font"], f"{m['tallest_one_line']} px"),
        (f"{v} caption text contrast 4.5:1 or better against the 95th-percentile background in every sampled frame (measured here)", m["contrast"], f"worst {m['worst_contrast']}:1"),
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
