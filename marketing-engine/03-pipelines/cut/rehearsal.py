"""Make the Day 1 rehearsal footage: `engine cut rehearsal --day 01`.

Audio  macOS `say` reads the shot list (rehearsal_script.py): retakes, fillers, chatter, long pauses, one quiet
       negation. Pure standard library (WAV maths in `array`).
Video  A terminal replay of REAL engine output. The commands are run now, their output is captured with real
       timing, then drawn by a `uv run --with pillow` child (draw_worker.py) and replayed back to back for the
       length of the session. It is not a screen recording of a window, it is not a person, and the voice is
       synthetic: all three are written into `source.json` and the rights line.
Nothing here is the real thing the pipeline is built for (phone footage of a team member). `engine cut
swap-footage <clip>` puts that in with one command.
"""
from __future__ import annotations

import array
import json
import os
import random
import re
import subprocess
import sys
import time
from pathlib import Path

from _lib import envsafe
from _lib.hashing import sha256_file
from _lib.paths import engine_root

from . import common as cm
from . import rehearsal_script as rs

CAPTURE_COMMANDS = [
    ["bin/engine", "pipelines", "list"],
    ["bin/engine", "pipelines", "lint"],
    ["bin/engine", "scan", "secrets"],
    ["bin/engine", "doctor"],
    ["git", "log", "--oneline", "-n", "6"],
    ["bin/engine", "assets", "verify"],
    ["bin/engine", "models", "audit"],
    ["bin/engine", "budget", "show"],
]
MIN_SECONDS = 180.0


def sanitise(line: str, root: Path) -> str:
    line = line.replace(str(root), "~/marketing-engine").replace(str(Path.home()), "~")
    line = re.sub(r"/Users/[^/\s]+", "~", line)
    line = re.sub(r"zero-suminc\.?", "user", line)
    return line.rstrip("\n")


def capture_terminal(root: Path) -> list[dict]:
    """Run the real commands and record every output line with its arrival time (s since the command started)."""
    runs = []
    env = envsafe.tool_env()
    env["PYTHONUNBUFFERED"] = "1"
    for argv in CAPTURE_COMMANDS:
        t0 = time.monotonic()
        p = subprocess.Popen(argv, cwd=root, env=env, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True, bufsize=1)
        lines = []
        for raw in p.stdout:
            lines.append({"t": round(time.monotonic() - t0, 3), "text": sanitise(raw, root)})
        rc = p.wait()
        runs.append({"cmd": "$ " + " ".join(argv).replace("bin/engine", "engine"), "exit": rc,
                     "wall_s": round(time.monotonic() - t0, 3), "lines": lines})
    return runs


def say_piece(part: dict, out_wav: Path, tmp: Path) -> array.array:
    aiff = tmp / (out_wav.stem + ".aiff")
    text = f"[[pbas {part['pbas']}]][[pmod {part['pmod']}]] {part['text']}"
    r = subprocess.run(["say", "-v", part["voice"], "-r", str(part["rate"]), "-o", str(aiff), text], capture_output=True, text=True,
                       env=envsafe.tool_env())
    if r.returncode != 0 or not aiff.exists():
        raise cm.CutError(f"say failed for {part['text'][:30]!r}: {r.stderr[-200:]}")
    wav16 = tmp / (out_wav.stem + ".raw.wav")
    cm.ffmpeg(["-i", str(aiff), "-ac", "1", "-ar", str(cm.SR), "-c:a", "pcm_s16le", str(wav16)])
    a, _ = cm.read_wav(wav16)
    # trim the TTS lead-in and tail so part boundaries are the speaker's, not the engine's
    thr = 300
    lo = next((i for i, x in enumerate(a) if abs(x) > thr), 0)
    hi = len(a) - next((i for i, x in enumerate(reversed(a)) if abs(x) > thr), 0)
    a = a[max(0, lo - int(0.02 * cm.SR)):min(len(a), hi + int(0.04 * cm.SR))]
    cur = cm.rms_db(a)
    return cm.gain(a, part["db"] - cur)


def noise(seconds: float, rng: random.Random, db: float = -62.0) -> array.array:
    n = int(seconds * cm.SR)
    amp = 32768.0 * 10 ** (db / 20.0)
    return array.array("h", (int(rng.gauss(0, amp)) for _ in range(n)))


def build_audio(out_wav: Path, tmp: Path) -> dict:
    rng = random.Random(1123)
    track = array.array("h")
    timeline = []

    def now() -> float:
        return len(track) / cm.SR

    track.extend(noise(1.2, rng))
    for shot in rs.SHOTS:
        start = now()
        for i, part in enumerate(shot["parts"]):
            a = say_piece(part, tmp / f"{shot['id']}-{i}.wav", tmp)
            track.extend(a)
            if i < len(shot["parts"]) - 1:
                track.extend(noise(part["gap"], rng))
        end = now()
        timeline.append({"id": shot["id"], "kind": shot["kind"], "line": shot["line"], "start": round(start, 3), "end": round(end, 3),
                         "flaw": shot["flaw"], "text": " ".join(p["text"] for p in shot["parts"])})
        track.extend(noise(shot["pause_after"], rng))
    cm.write_wav(out_wav, track)
    return {"duration_s": round(now(), 3), "timeline": timeline}


def build_video(captures: list[dict], duration: float, out_mp4: Path, tmp: Path) -> None:
    spec = tmp / "terminal-spec.json"
    spec.write_text(json.dumps({"runs": captures, "duration": duration, "out_dir": str(tmp / "frames"),
                                "list": str(tmp / "frames.txt")}), encoding="utf-8")
    worker = Path(__file__).with_name("draw_worker.py")
    r = subprocess.run(["uv", "run", "--no-project", "--python", "3.12", "--quiet", "--with", "pillow", "python", str(worker), str(spec)],
                       capture_output=True, text=True, env=envsafe.tool_env())
    if r.returncode != 0:
        raise cm.CutError("terminal drawing failed: " + (r.stderr or r.stdout)[-500:])
    cm.ffmpeg(["-f", "concat", "-safe", "0", "-i", str(tmp / "frames.txt"), "-vf", "fps=30,format=yuv420p", "-r", "30", "-an",
               "-c:v", "libx264", "-preset", "medium", "-crf", "17", "-g", "30", "-t", f"{duration:.3f}", "-movflags", "+faststart",
               str(out_mp4)], timeout=1800)


def make(day: int, root: Path | None = None) -> dict:
    root = root or engine_root()
    d = cm.raw_dir(day, root)
    d.mkdir(parents=True, exist_ok=True)
    tmp = d / "_tmp"
    tmp.mkdir(exist_ok=True)
    if shutil_which("say") is None:
        raise cm.CutError("macOS `say` is not available")
    audio = d / "rehearsal-audio.wav"
    a = build_audio(audio, tmp)
    if a["duration_s"] < MIN_SECONDS:
        raise cm.CutError(f"rehearsal is {a['duration_s']} s; the floor is {MIN_SECONDS:.0f} s")
    captures = capture_terminal(root)
    video = tmp / "terminal.mp4"
    build_video(captures, a["duration_s"], video, tmp)
    session = d / "rehearsal-session.mp4"
    cm.ffmpeg(["-i", str(video), "-i", str(audio), "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-c:a", "aac", "-ar", "48000",
               "-b:a", "192k", "-shortest", "-movflags", "+faststart", str(session)])
    (d / "script.json").write_text(json.dumps(rs.SCRIPT, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    (d / "terminal-capture.json").write_text(json.dumps(captures, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    (d / "ground-truth.json").write_text(json.dumps({"note": "What was seeded. The pipeline never reads this file; the tests do.",
                                                     "timeline": a["timeline"]}, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    src = {
        "schema": "raw-source-v1", "day": day, "kind": "internal_rehearsal", "file": session.name,
        "sha256": sha256_file(session), "duration_s": cm.duration(session),
        "visual": "terminal replay: real output of 8 engine and git commands, captured with real timing, drawn with Pillow and paced to at most 10 lines per second. Not a screen recording of a window. No person on screen.",
        "audio": "synthetic voice (macOS say, voices Samantha and Daniel) reading rehearsal_script.py: retakes, fillers, chatter, pauses and one quiet negation. Not a person. Internal only.",
        "consent": "none needed: no person is recorded",
        "capture_clock": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "postable": False,
        # where the voice comes from: the master the `say` tool wrote. cut.provenance measures the source audio against it
        "audio_master": {"file": audio.name, "sha256": sha256_file(audio), "generator": "macOS say",
                         "voices": sorted({p["voice"] for shot in rs.SHOTS for p in shot["parts"]})},
        "needs_a_person": [
            "Film 3 minutes or more of a team member on a phone (9:16, 30 fps, retakes included) following the P3 shot list, with their consent written on the ticket.",
            "Swap it in with one command: bin/engine cut swap-footage <clip.mp4> --day 01 --script script.json",
            "Tick 'I looked for anything private' on the redactions page, and approve with a reply on the Slack card.",
        ],
    }
    (d / "source.json").write_text(json.dumps(src, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    import shutil
    shutil.rmtree(tmp, ignore_errors=True)
    return {"session": str(session), "duration_s": src["duration_s"], "sha256": src["sha256"]}


def shutil_which(x):
    import shutil
    return shutil.which(x)
