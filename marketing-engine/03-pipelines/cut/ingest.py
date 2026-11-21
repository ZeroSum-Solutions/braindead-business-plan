"""Step 1: take the raw footage in, prove it is the file the source record names, and make the audio the later steps read.

The source is never written. Its sha256 is checked against `source.json` and stored in `inputs.json`, so a changed
byte is caught. Footage that is already 1080x1920 H.264 30 fps with 48 kHz mono AAC is used as it is; anything else is
normalised once into the work folder (the original stays).
"""
from __future__ import annotations

import json
import shutil
from pathlib import Path

from _lib import atomic
from _lib.hashing import sha256_file

from . import common as cm

WANT = {"codec_name": "h264", "width": 1080, "height": 1920, "pix_fmt": "yuv420p"}


def _video_ok(info: dict) -> bool:
    v = next((s for s in info["streams"] if s["codec_type"] == "video"), None)
    a = next((s for s in info["streams"] if s["codec_type"] == "audio"), None)
    if not v or not a:
        return False
    fps = v.get("r_frame_rate", "0/1").split("/")
    ok_fps = len(fps) == 2 and float(fps[1] or 1) and abs(float(fps[0]) / float(fps[1]) - cm.FPS) < 0.01
    return (all(v.get(k) == x for k, x in WANT.items()) and ok_fps and a.get("codec_name") == "aac"
            and str(a.get("sample_rate")) == str(cm.SR) and int(a.get("channels", 0)) == 1)


HDR_TRANSFERS = {"smpte2084", "arib-std-b67"}


def hdr_reason(info: dict) -> str | None:
    """Why footage is HDR (or wide-gamut 10-bit), or None. Scaling HDR to SDR with a plain filter gives grey, washed-out
    pictures, so the engine refuses it and says how to film it again."""
    v = next((s for s in info["streams"] if s["codec_type"] == "video"), None)
    if not v:
        return None
    if v.get("color_transfer") in HDR_TRANSFERS:
        return f"transfer {v['color_transfer']}"
    if v.get("color_primaries") == "bt2020" and "10" in str(v.get("pix_fmt", "")):
        return "bt2020 10-bit"
    return None


HDR_HELP = ("The footage is HDR ({why}). Film again with HDR off: iPhone Settings > Camera > Record Video > turn off HDR Video "
            "(or choose 1080p at 30 fps, 'Most Compatible'). The engine will not guess a colour conversion.")


def ingest(day, work: Path, root: Path | None = None) -> dict:
    raw = cm.raw_dir(day, root)
    src_doc = json.loads((raw / "source.json").read_text())
    src = raw / src_doc["file"]
    if not src.exists():
        raise cm.CutError(f"source footage {src} is missing")
    sha = sha256_file(src)
    if src_doc.get("sha256") and sha != src_doc["sha256"]:
        raise cm.CutError(f"{src.name} changed since it was recorded in source.json (sha256 {sha[:12]} != {src_doc['sha256'][:12]}). "
                          "Raw footage is never edited; run `engine cut swap-footage` for new footage.")
    work.mkdir(parents=True, exist_ok=True)
    info = cm.probe(src)
    why = hdr_reason(info)
    if why:
        raise cm.CutError(HDR_HELP.format(why=why))
    video, normalised = src, False
    if not _video_ok(info):
        video = work / "normalised.mp4"
        cm.ffmpeg(["-i", str(src), "-vf", "scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,fps=30,setsar=1",
                   "-c:v", "libx264", "-preset", "medium", "-crf", "14", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k",
                   "-ar", str(cm.SR), "-ac", "1", str(video)], timeout=1800)
        normalised = True
    a48 = work / "src-audio.wav"
    if not a48.exists():
        cm.ffmpeg(["-i", str(video), "-vn", "-ac", "1", "-ar", str(cm.SR), "-c:a", "pcm_s16le", str(a48)])
    a16 = cm.to_wav16(video, work / "src-16k.wav")
    doc = {"video": str(video), "audio48": str(a48), "wav16": str(a16), "sha256": sha, "file": src_doc["file"],
           "kind": src_doc["kind"], "duration_s": round(cm.duration(src), 3), "normalised": normalised, "source": src_doc}
    atomic.atomic_write_json(work / "ingest.json", {k: v for k, v in doc.items() if k != "source"})
    return doc


def swap_footage(clip: Path, day, script: Path | None, root: Path | None = None, consent: str | None = None,
                 consent_verified: bool = False) -> dict:
    """`engine cut swap-footage`: put phone footage in as the day's source. The old rehearsal files stay beside it.
    `consent` is a reference only: free text on the command line never makes footage postable. Only a caller that checked
    each person's recorded consent (assemble, against rights.json) passes consent_verified=True."""
    raw = cm.raw_dir(day, root)
    if not clip.exists():
        raise cm.CutError(f"{clip} does not exist")
    info = cm.probe(clip)
    if not any(s["codec_type"] == "video" for s in info["streams"]):
        raise cm.CutError(f"{clip} has no video stream")
    why = hdr_reason(info)
    if why:
        raise cm.CutError(HDR_HELP.format(why=why))
    cm.require_private_lane("swap-footage")
    raw.mkdir(parents=True, exist_ok=True)
    dst = raw / f"phone-{clip.stem}{clip.suffix}"
    if dst.resolve() != clip.resolve():
        shutil.copyfile(clip, dst)
    if (raw / "source.json").exists() and json.loads((raw / "source.json").read_text()).get("kind") == "internal_rehearsal":
        shutil.copyfile(raw / "source.json", raw / "source.rehearsal.json")
    doc = {"schema": "raw-source-v1", "day": int(day), "kind": "phone_footage", "file": dst.name, "sha256": sha256_file(dst),
           "duration_s": round(cm.duration(dst), 3), "consent": consent or "MISSING: write the speaker's consent on the ticket and pass --consent '<ticket ref>'",
           "capture_clock": None, "postable": bool(consent and consent_verified),
           "consent_source": (consent if consent and consent_verified else "consent not recorded"),
           "needs_a_person": [] if consent and consent_verified else
           ["Record each speaker's written consent in 07-outputs/phone-edits/rights.json and build the day with "
            "`engine cut assemble`; a --consent reference alone is not checked and never makes footage postable."]}
    atomic.atomic_write_json(raw / "source.json", doc)
    dst = raw / "script.json"
    if script and not (dst.exists() and Path(script).resolve().samefile(dst)):
        shutil.copyfile(script, dst)          # skipped when the day's own script.json is given back
    return doc
