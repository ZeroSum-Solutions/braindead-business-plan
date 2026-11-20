"""Modality probe: which judge really accepts text, frames and video (SPEC 6.3, rubric I1).

A claim is never enough. For each judge and modality the probe hands over a fresh random code word the
judge cannot know (text: inside a paragraph; frames: rendered into a PNG; video: shown only in the last
frames of a clip, after a decoy word) and counts the modality as accepted only when the reply contains
the right word. Every attempt, accepted or not, is written down with the run id and the reply excerpt.
"""
from __future__ import annotations

import json
import secrets
import shutil
import subprocess
import tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from typing import Any, Callable

from _lib import models
from _lib.atomic import atomic_write_json, atomic_write_text
from _lib.data import utc_now
from _lib.hashing import sha256_file

from judge import core, panel, pngmake

# letters and digits that a 5x7 bitmap font cannot confuse (no D/O/Q/0, B/8, S/5, U/V, G/6, I/1, Z/2)
ALPHA = "ACEFHKLMNPRTWXY347"


def new_word() -> str:
    return "".join(secrets.choice(ALPHA) for _ in range(4)) + "-" + "".join(secrets.choice(ALPHA) for _ in range(2))


def make_fixtures(folder: Path) -> dict:
    """Write the three probe inputs into `folder` and return their expected words."""
    folder.mkdir(parents=True, exist_ok=True)
    text_word, img_word, decoy, vid_word = new_word(), new_word(), new_word(), new_word()
    filler = ("The quarterly note was filed on a Tuesday. Nothing in it needed a reply. "
              "A second paragraph described the shelf layout in the back room. ")
    atomic_write_text(folder / "note.txt", filler + f"The access phrase for this note is {text_word}. " + filler)
    pngmake.render_text_png(folder / "pic.png", img_word)
    pngmake.render_text_png(folder / "decoy.png", decoy)
    pngmake.render_text_png(folder / "final.png", vid_word)
    cmd = ["ffmpeg", "-v", "error", "-y", "-loop", "1", "-t", "3", "-i", str(folder / "decoy.png"),
           "-loop", "1", "-t", "2", "-i", str(folder / "final.png"),
           "-filter_complex", "[0:v][1:v]concat=n=2:v=1:a=0,fps=10,format=yuv420p[v]", "-map", "[v]",
           "-movflags", "+faststart", "-map_metadata", "-1", str(folder / "clip.mp4")]
    r = subprocess.run(cmd, capture_output=True, text=True, timeout=120, check=False)
    if r.returncode != 0:
        raise core.JudgeError(f"cannot build the probe clip: {r.stderr.strip()[:200]}")
    return {"text": text_word, "frames": img_word, "video_decoy": decoy, "video": vid_word}


def _excerpt(reply: str, expected: str, width: int = 160) -> str:
    """The first `width` characters of the reply, widened to hold the expected code word when it sits further in (a judge
    that narrates before it answers must still show the word that made the probe pass)."""
    if len(reply) <= width:
        return reply
    i = reply.upper().find(expected.upper())
    if i < 0 or i + len(expected) <= width:
        return reply[:width]
    lo = max(0, i - 80)
    return ("..." if lo else "") + reply[lo:i + len(expected) + 80]


PROMPTS = {
    "text": "Open the text file note.txt in the current folder. It holds one access phrase. Reply with only "
            "that access phrase and nothing else.",
    "frames": "Open the image file pic.png in the current folder. It shows one code word. Reply with only "
              "that code word and nothing else.",
    "video": "Open the video file clip.mp4 in the current folder and watch it to the end. The clip shows two "
             "different code words, one after the other. Reply with only the LAST code word, the one on "
             "screen when the clip ends, and nothing else.",
}


def _one(judge: str, cfg: dict, modality: str, fix_dir: Path, expected: str, decoy: str | None, *,
         timeout: float, caller: Callable[..., Any] | None, rehearsal: bool) -> dict:
    call = caller or models.call_model
    work = Path(tempfile.mkdtemp(prefix=f"probe-{judge}-"))
    cwd, scratch = work / "pack", work / "scratch"
    cwd.mkdir()
    scratch.mkdir()
    try:
        shutil.copy2(fix_dir / {"text": "note.txt", "frames": "pic.png", "video": "clip.mp4"}[modality], cwd)
        images: list[Path] = []
        if cfg["backend"] == "codex" and modality in ("frames", "video"):
            images = [cwd / ("pic.png" if modality == "frames" else "clip.mp4")]
        prompt = PROMPTS[modality]
        if modality == "text":
            # text must reach every judge the way a real pack does: inline
            prompt = ("Here is a text file.\n=== note.txt ===\n" + (cwd / "note.txt").read_text("utf-8") +
                      "\n=== end ===\nIt holds one access phrase. Reply with only that access phrase and nothing else.")
        extra = panel.extra_args_for(cfg["backend"], "text" if modality == "text" else "frames")
        if cfg["backend"] == "claude" and modality != "text":
            extra = ["--max-turns", "10", "--disallowedTools", panel.ENV_TOOLS_OFF]
        runner = panel.make_runner(cfg["backend"], cwd=cwd, images=images, scratch=scratch)
        res = call(cfg["backend"], prompt, model=cfg["model"], pipeline="judge", step=f"probe:{judge}:{modality}",
                   timeout=timeout, extra_args=extra, runner=runner, rehearsal=rehearsal)
        text = (res.text or "").upper()
        got = expected in text
        wrong_decoy = bool(decoy) and decoy in text
        accepted = res.ok and got and not wrong_decoy
        reply = (res.text or "").strip() if res.ok else ""
        excerpt = _excerpt(reply, expected)
        out = {"attempted": True, "accepted": accepted, "ok_call": res.ok, "run_id": res.run_id,
               "duration_s": res.duration_s, "expected": expected, "reply_excerpt": excerpt,
               "error": res.error, "saw_decoy_only": bool(wrong_decoy and not got)}
        if not accepted and res.ok and not out["saw_decoy_only"]:
            # the judge's own words are the reason it did not return the word (for example "I couldn't watch clip.mp4")
            out["refusal_reason"] = (reply[:400] or "empty reply")
        return out
    finally:
        shutil.rmtree(work, ignore_errors=True)


def probe(*, registry: dict | None = None, timeout: float = 600.0, caller: Callable[..., Any] | None = None,
          only: list[str] | None = None, modalities: tuple[str, ...] = core.MODALITIES,
          rehearsal: bool = False, evidence_dir: Path | None = None, write: bool = True) -> dict:
    registry = registry or panel.load_registry()
    names = [j for j in registry if not only or j in only]
    stamp = utc_now().replace(":", "").replace("-", "")[:15]
    evid = evidence_dir or (core.runs_dir() / f"probe-{stamp}")
    fix = Path(tempfile.mkdtemp(prefix="probe-fixtures-"))
    try:
        words = make_fixtures(fix)
        evid.mkdir(parents=True, exist_ok=True)
        for f in ("pic.png", "decoy.png", "final.png"):
            shutil.copy2(fix / f, evid / f)
        jobs = [(j, m) for j in names for m in modalities]

        def go(jm):
            j, m = jm
            exp = {"text": words["text"], "frames": words["frames"], "video": words["video"]}[m]
            decoy = words["video_decoy"] if m == "video" else None
            try:
                return _one(j, registry[j], m, fix, exp, decoy, timeout=timeout, caller=caller, rehearsal=rehearsal)
            except Exception as exc:       # a probe never aborts the others
                return {"attempted": True, "accepted": False, "ok_call": False, "error": f"{type(exc).__name__}: {exc}"[:300]}

        with ThreadPoolExecutor(max_workers=4) as ex:
            results = list(ex.map(go, jobs))
        per: dict[str, dict] = {j: {"family": registry[j]["family"], "model": registry[j]["model"],
                                    "backend": registry[j]["backend"]} for j in names}
        for (j, m), r in zip(jobs, results):
            per[j][m] = r
        doc = {
            "probe_id": f"probe-{stamp}", "generated_at": utc_now(),
            "method": "a fresh random code word per modality; accepted only when the reply holds the word "
                      "(video: the word shown in the last frames, not the decoy shown first)",
            "fixture_sha256": {f: sha256_file(fix / f) for f in ("note.txt", "pic.png", "clip.mp4")},
            "judges": per,
            "accepted": {m: sorted(j for j in names if per[j].get(m, {}).get("accepted")) for m in modalities},
        }
        # the route a real pack uses per judge: video clips go in as frames unless native video passed
        route = {}
        for j in names:
            p = per[j]
            if p.get("video", {}).get("accepted"):
                route[j] = "native-video"
            elif p.get("frames", {}).get("accepted"):
                route[j] = "frames"
            elif p.get("text", {}).get("accepted"):
                route[j] = "text-only"
            else:
                route[j] = "none"
        doc["video_route"] = route
        doc["text_only"] = sorted(j for j in names if route[j] == "text-only")
        if write:
            atomic_write_json(evid / "probe.json", doc)
            atomic_write_json(core.judges_dir() / "modality.json", doc)
        return doc
    finally:
        shutil.rmtree(fix, ignore_errors=True)


def summary_lines(doc: dict) -> list[str]:
    lines = [f"modality probe {doc['probe_id']}  ({doc['generated_at']})",
             f"{'judge':<8}{'family':<11}{'text':<9}{'frames':<9}{'video':<9}route"]
    for j, p in doc["judges"].items():
        def cell(m):
            r = p.get(m)
            return "-" if not r else ("accepted" if r.get("accepted") else "REFUSED")
        lines.append(f"{j:<8}{p['family']:<11}{cell('text'):<9}{cell('frames'):<9}{cell('video'):<9}{doc['video_route'][j]}")
    for m, js in doc["accepted"].items():
        lines.append(f"accepted {m}: {', '.join(js) if js else '(none)'}")
    return lines
