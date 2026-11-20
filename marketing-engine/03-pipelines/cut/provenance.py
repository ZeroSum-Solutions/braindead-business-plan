"""Audio provenance, measured from the bytes by the cut pipeline (HG6, P13-HGb-6.6).

A rights line or `ai_disclosure` is a claim. This step measures where the source audio came from. When the day's source folder
holds a synthetic-voice master (the file the rehearsal tool wrote with macOS `say`), the audio track of the source video is
decoded and its loudness envelope is correlated with the master's. A match means the footage carries that synthetic voice,
whatever any text says. When no master matches, the record says `unmatched`: the pipeline cannot prove a human voice from the
bytes (there is no voice classifier), so a recorded voice stays a claim that a person confirms with the speaker's consent.

The record goes to the pack as `render.json` (`audio_provenance`). HG6 runs the same function again on the raw source and
compares.
"""
from __future__ import annotations

import array
import math
import shutil
import tempfile
from pathlib import Path

from _lib.hashing import sha256_file

from . import common as cm

SCHEMA = "audio-provenance-v1"
ENV_SR = 8000            # decode rate for the comparison
FRAME_S = 0.02           # envelope frame
MAX_LAG_S = 0.25         # the source may sit a little later than the master (encoder delay)
MATCH_R = 0.9            # Pearson r on the loudness envelope at or above this = same audio
MIN_FRAMES = 200


def _mono8k(src: Path, dst: Path) -> array.array:
    cm.ffmpeg(["-i", str(src), "-vn", "-ac", "1", "-ar", str(ENV_SR), "-c:a", "pcm_s16le", str(dst)], timeout=300)
    samples, sr = cm.read_wav(dst)
    if sr != ENV_SR:
        raise cm.CutError(f"{src.name}: decoded at {sr} Hz, not {ENV_SR}")
    return samples


def envelope(samples: array.array, sr: int = ENV_SR, frame_s: float = FRAME_S) -> list[float]:
    n = max(1, int(sr * frame_s))
    out = []
    for i in range(0, len(samples) - n + 1, n):
        acc = 0
        for j in range(i, i + n):
            v = samples[j]
            acc += v * v
        out.append(10.0 * math.log10(acc / n + 1.0))     # dB of the frame energy, floored by the +1
    return out


def pearson(a: list[float], b: list[float]) -> float:
    n = min(len(a), len(b))
    if n < 2:
        return 0.0
    a, b = a[:n], b[:n]
    ma, mb = sum(a) / n, sum(b) / n
    num = sum((x - ma) * (y - mb) for x, y in zip(a, b))
    da = math.sqrt(sum((x - ma) ** 2 for x in a))
    db = math.sqrt(sum((y - mb) ** 2 for y in b))
    return num / (da * db) if da > 0 and db > 0 else 0.0


def best_match(src_env: list[float], master_env: list[float]) -> tuple[float, float]:
    """(best Pearson r, lag in seconds; positive = the source is later than the master) over +-MAX_LAG_S."""
    k = int(round(MAX_LAG_S / FRAME_S))
    best = (-1.0, 0)
    for lag in range(-k, k + 1):
        if lag >= 0:
            a, b = src_env[lag:], master_env
        else:
            a, b = src_env, master_env[-lag:]
        n = min(len(a), len(b))
        if n < MIN_FRAMES:
            continue
        r = pearson(a[:n], b[:n])
        if r > best[0]:
            best = (r, lag)
    return round(best[0], 4), round(best[1] * FRAME_S, 3)


def audio_stream(path: Path) -> dict:
    s = next((x for x in cm.probe(path)["streams"] if x.get("codec_type") == "audio"), None)
    if not s:
        return {}
    return {"codec": s.get("codec_name"), "sample_rate": int(s.get("sample_rate", 0) or 0), "channels": int(s.get("channels", 0) or 0),
            "duration_s": round(float(s.get("duration", 0) or 0), 3)}


def audio_provenance(raw: Path, src_doc: dict, *, tmp: Path | None = None) -> dict:
    """Measure the source audio of one day against the synthetic master in its source folder."""
    src = raw / str(src_doc["file"])
    own = tmp is None
    tmp = Path(tmp) if tmp else Path(tempfile.mkdtemp(prefix="audio-prov-"))
    tmp.mkdir(parents=True, exist_ok=True)
    try:
        rec = {"schema": SCHEMA, "source_file": src.name, "source_sha256": sha256_file(src), "source_kind": src_doc.get("kind"),
               "audio_stream": audio_stream(src), "method": f"Pearson r of the {FRAME_S * 1000:.0f} ms loudness envelope (dB) of the source audio "
               f"against the synthetic master, best lag within +-{MAX_LAG_S} s, match at r >= {MATCH_R}"}
        master_doc = src_doc.get("audio_master") if isinstance(src_doc.get("audio_master"), dict) else None
        master = raw / str(master_doc["file"]) if master_doc and master_doc.get("file") else None
        if master is None or not master.is_file():
            rec.update({"voice": "unmatched", "synthetic_master": None, "r": None, "lag_s": None, "matched": False,
                        "note": "no synthetic master is on record for this source; the bytes cannot show a human voice, so a recorded voice "
                                "stays a claim for a person to confirm with the speaker's consent"})
            return rec
        msha = sha256_file(master)
        senv = envelope(_mono8k(src, tmp / "src8k.wav"))
        menv = envelope(_mono8k(master, tmp / "master8k.wav"))
        r, lag = best_match(senv, menv)
        matched = r >= MATCH_R and msha == master_doc.get("sha256")
        rec.update({"voice": "synthetic" if matched else "unmatched",
                    "synthetic_master": {"file": master.name, "sha256": msha, "recorded_sha256": master_doc.get("sha256"),
                                         "generator": master_doc.get("generator"), "voices": master_doc.get("voices")},
                    "r": r, "lag_s": lag, "matched": matched})
        return rec
    finally:
        if own:
            shutil.rmtree(tmp, ignore_errors=True)
