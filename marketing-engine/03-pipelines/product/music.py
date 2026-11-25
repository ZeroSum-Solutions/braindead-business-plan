"""An original music bed, written in code (no generated voice, no third-party sample, no licence to buy).

The bed is a slow A-minor pad (detuned sines, long attack) with a soft plucked figure on top. It is the same on every
run: no random numbers, the score is a table in this file. It is then loudness-normalised in two passes to -14 LUFS
and encoded once to AAC (.m4a), so the muxer only copies it.
"""
from __future__ import annotations

import json
import math
import struct
import wave
from pathlib import Path

from . import procs

SR = 48000
TARGET_LUFS = -14.0
TARGET_TP = -1.5
# A natural minor: Am9, Fmaj7, Cadd9, Gsus2 -> one chord per bar, 72 bpm, 4 beats a bar.
BPM = 72.0
CHORDS = [  # (root_hz, [intervals in semitones from root])
    (110.00, [0, 7, 12, 15, 19]),   # A  : A E A C E
    (87.31,  [0, 7, 12, 16, 19]),   # F  : F C F A C
    (130.81, [0, 7, 12, 16, 19]),   # C  : C G C E G
    (98.00,  [0, 7, 12, 14, 19]),   # G  : G D G A D
]
PLUCK_PATTERN = [12, 19, 24, 19, 15, 19, 12, 7]   # semitones above the root, one per eighth note


def hz(root: float, semis: float) -> float:
    return root * 2 ** (semis / 12.0)


def synth(duration_s: float) -> list[tuple[list[float], list[float]]]:
    """Return (left, right) float lists of duration_s * SR samples. Deterministic."""
    n = int(round(duration_s * SR))
    left = [0.0] * n
    right = [0.0] * n
    beat = 60.0 / BPM
    bar = 4 * beat
    # pad: each bar a chord, 2.4 s attack and release overlap, two detuned voices per note and channel
    nbars = int(math.ceil(duration_s / bar)) + 1
    for b in range(nbars):
        root, ints = CHORDS[b % len(CHORDS)]
        t0 = b * bar
        length = bar + 2.4
        for k, st in enumerate(ints):
            f = hz(root, st)
            amp = 0.055 if k else 0.08
            for ch, detune in ((left, 0.997), (right, 1.003)):
                _add_voice(ch, t0, length, f * detune, amp, attack=2.4, release=2.4, n=n)
    # pluck figure from bar 2, eighth notes
    step = beat / 2
    steps = int(duration_s / step)
    for i in range(steps):
        t = i * step
        if t < 2 * bar:
            continue
        root, _ = CHORDS[int(t // bar) % len(CHORDS)]
        semis = PLUCK_PATTERN[i % len(PLUCK_PATTERN)]
        accent = 1.0 if i % 8 == 0 else 0.62
        f = hz(root * 2, semis)
        pan = 0.35 + 0.3 * math.sin(i * 0.7)
        for ch, g in ((left, 1.0 - pan), (right, pan)):
            _add_pluck(ch, t, f, 0.05 * accent * g * 1.6, n=n)
    # master fade in and out
    fin, fout = int(1.5 * SR), int(2.5 * SR)
    for ch in (left, right):
        for i in range(min(fin, n)):
            ch[i] *= i / fin
        for i in range(min(fout, n)):
            ch[n - 1 - i] *= i / fout
    return [(left, right)]


def _add_voice(ch: list[float], t0: float, length: float, f: float, amp: float, *, attack: float, release: float, n: int) -> None:
    i0 = int(t0 * SR)
    cnt = int(length * SR)
    w = 2 * math.pi * f / SR
    a, r = int(attack * SR), int(release * SR)
    for j in range(cnt):
        i = i0 + j
        if i >= n:
            break
        if i < 0:
            continue
        env = 1.0
        if j < a:
            env = 0.5 - 0.5 * math.cos(math.pi * j / a)
        elif j > cnt - r:
            env = 0.5 - 0.5 * math.cos(math.pi * (cnt - j) / r)
        ch[i] += amp * env * (math.sin(w * j) + 0.25 * math.sin(2 * w * j))


def _add_pluck(ch: list[float], t0: float, f: float, amp: float, *, n: int) -> None:
    i0 = int(t0 * SR)
    cnt = int(1.4 * SR)
    w = 2 * math.pi * f / SR
    for j in range(cnt):
        i = i0 + j
        if i >= n:
            break
        env = math.exp(-j / (0.28 * SR)) * min(1.0, j / (0.004 * SR))
        ch[i] += amp * env * (math.sin(w * j) + 0.3 * math.sin(2 * w * j + 0.5))


def write_wav(path: Path, duration_s: float) -> Path:
    (left, right), = synth(duration_s)
    peak = max(max(abs(x) for x in left), max(abs(x) for x in right)) or 1.0
    scale = 0.89 / peak
    frames = bytearray()
    pack = struct.Struct("<hh").pack
    for l, r in zip(left, right):
        frames += pack(int(max(-1.0, min(1.0, l * scale)) * 32767), int(max(-1.0, min(1.0, r * scale)) * 32767))
    path.parent.mkdir(parents=True, exist_ok=True)
    with wave.open(str(path), "wb") as w:
        w.setnchannels(2)
        w.setsampwidth(2)
        w.setframerate(SR)
        w.writeframes(bytes(frames))
    return path


def measure(path: Path) -> dict:
    """ffmpeg loudnorm analysis (integrated LUFS, true peak, LRA, thresholds)."""
    p = procs.run(["ffmpeg", "-nostdin", "-hide_banner", "-i", str(path), "-af",
                   f"loudnorm=I={TARGET_LUFS}:TP={TARGET_TP}:LRA=11:print_format=json", "-f", "null", "-"], timeout=300)
    txt = p.stderr
    i = txt.rfind("{")
    return json.loads(txt[i:txt.rfind("}") + 1])


def normalise_encode(wav: Path, dest: Path) -> dict:
    """Two-pass loudnorm to -14 LUFS / -1.5 dBTP, one AAC encode (48 kHz stereo, 192 kbps)."""
    m = measure(wav)
    flt = (f"loudnorm=I={TARGET_LUFS}:TP={TARGET_TP}:LRA=11:measured_I={m['input_i']}:measured_TP={m['input_tp']}:"
           f"measured_LRA={m['input_lra']}:measured_thresh={m['input_thresh']}:offset={m['target_offset']}:linear=true:print_format=summary")
    dest.parent.mkdir(parents=True, exist_ok=True)
    p = procs.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-i", str(wav), "-af", flt + ",aresample=48000", "-c:a", "aac", "-b:a", "192k",
                   "-ar", "48000", "-ac", "2", str(dest)], timeout=300)
    if p.returncode:
        raise RuntimeError("audio encode failed: " + p.stderr[-300:])
    return {"pass1": m}


def build_bed(dest: Path, duration_s: float, work: Path) -> dict:
    """Synthesize, normalise and encode one bed. Returns a record for the manifest."""
    work.mkdir(parents=True, exist_ok=True)
    wav = work / (dest.stem + ".wav")
    write_wav(wav, duration_s)
    info = normalise_encode(wav, dest)
    wav.unlink(missing_ok=True)
    return {"file": dest.name, "duration_s": duration_s, "synth": "stdlib additive, A natural minor, 72 bpm", **info}
