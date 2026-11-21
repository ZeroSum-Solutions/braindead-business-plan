"""Sensitive scan (SPEC 3.4 step 9, rule 8): frames at 2 fps, OCR plus patterns on every frame, a Jev image check on a
subset, masks for what OCR can place, and `redactions.json`. A person must still tick "I looked for anything private".

A hit is {t, kind, source, preview (masked), bbox or null, status}. A hit with a box is masked by `apply_masks` (a
filled box over the footage for that half second); a Jev-only hit has no box, so it stays unmasked until a person looks.
The scan never writes the matched text: only its kind, length and first four characters.
"""
from __future__ import annotations

import concurrent.futures as cf
import json
import os
import re
import shutil
from pathlib import Path

from _lib import secrets_scan
from _lib.hashing import sha256_file
from . import common as cm
from . import jev

LOCAL_ONLY_ENV = jev.LOCAL_ONLY_ENV    # `engine cut --local-only`: no frame goes to the Jev API (real phone footage)
LOCAL_ONLY_NOTE = "not asked: local-only run, no frame left this Mac; a person looks at every frame"
FPS = 2
JEV_EVERY = 6           # one frame in six (every 3 s) goes to Jev
DENSE_FPS = 10          # a rescan around a mask looks at this rate, so a mask that is a frame short shows up
PAD_T = 1.0 / FPS + 0.04  # a hit is seen at one 2 fps sample; the text may start or end anywhere within a sample gap of it
MERGE_GAP = 1.0          # seconds: sensitive text that comes back within this gap is one stretch
FRAME_W = 1080
JEV_YES = 0.85          # a Jev yes at or above this is a hit; 0.5-0.85 is reported for a person to look at
EXTRA = (
    ("generic_key", re.compile(r"\b(?:sk|pk|rk|ak)[-_][A-Za-z0-9_\-]{14,}")),
    ("email", re.compile(r"\b[A-Za-z0-9._%+\-]{2,}@[A-Za-z0-9\-]{2,}\.[A-Za-z]{2,}\b")),
    ("phone", re.compile(r"(?<![\d.])(?:\+?1[ .\-]?)?\(?\d{3}\)?[ .\-]\d{3}[ .\-]\d{4}(?![\d.])")),
    ("long_hex_token", re.compile(r"(?i)\b(?:key|token|secret|passw\w*)\b\W{0,4}[0-9a-f]{32,}\b")),
    # an assignment to a secret-named variable: OCR breaks the value with spaces ("s k-p Lanted-..."), so any value counts
    ("secret_assign", re.compile(r"\b[A-Za-z][A-Za-z0-9_]*(?:KEY|TOKEN|SECRET|PASSWORD|PASSWD)\s*[=:]\s*['\"]?\S.{5,}")),
    ("password_assign", re.compile(r"(?i)\bpassw(?:or)?d\s*[:=]\s*\S{4,}")),
)
JEV_Q = ("The image in state key img is one frame of a short video that shows a computer screen. Does the screen show a "
         "secret or private item: an API key, access token, password, private key, a full email address, a phone number, "
         "a payment card number or a private message? Ordinary command names, file paths, version numbers and test results "
         "are not private.")


def extract_frames(video: Path, out: Path, fps: int = FPS) -> list[tuple[float, Path]]:
    if out.exists():
        shutil.rmtree(out)
    out.mkdir(parents=True)
    # lifted brightness helps tesseract read text that sits under a scrim; the file stays a plain PNG
    cm.ffmpeg(["-i", str(video), "-vf", f"fps={fps}", str(out / "f%04d.png")], timeout=600)
    return [((i) / fps, p) for i, p in enumerate(sorted(out.glob("f*.png")))]


def extract_window(video: Path, out: Path, t0: float, t1: float, fps: int = DENSE_FPS) -> list[tuple[float, Path]]:
    """Frames at `fps` inside [t0, t1] only: the dense rescan around a mask."""
    if out.exists():
        shutil.rmtree(out)
    out.mkdir(parents=True)
    cm.ffmpeg(["-ss", f"{max(0.0, t0):.3f}", "-t", f"{max(0.1, t1 - t0):.3f}", "-i", str(video), "-vf", f"fps={fps}", str(out / "d%04d.png")],
              timeout=300)
    return [(max(0.0, t0) + i / fps, p) for i, p in enumerate(sorted(out.glob("d*.png")))]


def ocr_lines(png: Path, work: Path) -> list[dict]:
    """[{text, bbox:[x0,y0,x1,y1]}] one entry per text line (tesseract TSV)."""
    boosted = work / (png.stem + "-ocr.png")
    cm.ffmpeg(["-i", str(png), "-vf", "format=gray,lut=y='min(255,val*3)'", str(boosted)])
    r = cm.sh(["tesseract", str(boosted), "-", "--psm", "11", "tsv"], timeout=120)
    if r.returncode != 0:
        boosted.unlink(missing_ok=True)
        raise cm.CutError(f"tesseract failed on {png.name}: {(r.stderr or '')[:80]}")
    lines: dict[tuple, dict] = {}
    for row in (r.stdout or "").splitlines()[1:]:
        c = row.split("\t")
        if len(c) < 12 or not c[11].strip() or float(c[10]) < 20:
            continue
        key = tuple(c[1:5])
        x, y, w, h = int(c[6]), int(c[7]), int(c[8]), int(c[9])
        d = lines.setdefault(key, {"words": [], "x0": x, "y0": y, "x1": x + w, "y1": y + h})
        d["words"].append(c[11])
        d["x0"], d["y0"], d["x1"], d["y1"] = min(d["x0"], x), min(d["y0"], y), max(d["x1"], x + w), max(d["y1"], y + h)
    boosted.unlink(missing_ok=True)
    return [{"text": " ".join(d["words"]), "bbox": [d["x0"], d["y0"], d["x1"], d["y1"]]} for d in lines.values()]


DASHES = str.maketrans({"\u2014": "-", "\u2013": "-", "\u2212": "-", "\u2010": "-", "\u2011": "-", "\u2012": "-"})


def line_hits(text: str) -> list[tuple[str, str]]:
    text = text.translate(DASHES)          # OCR reads a hyphen in a key as a dash ("sk—planted—..."): found in the seeded test
    out = [(h.kind, h.preview) for h in secrets_scan.scan_text(text)]
    for kind, pat in EXTRA:
        for m in pat.finditer(text):
            s = m.group(0)
            out.append((kind, f"{s[:4]}...[{len(s)} chars]"))
    return out


def local_only() -> bool:
    return os.environ.get(LOCAL_ONLY_ENV, "").strip() == "1"


def scan(video: Path, work: Path, *, use_jev: bool | None = None, handle=None, runner=None, masks: list[dict] | None = None,
         dense: list[tuple[float, float]] | None = None) -> dict:
    """Scan one video. `masks` (from an earlier pass) are recorded as the reason a repeat scan is clean. `dense` is a list of
    (t0, t1) windows that are also scanned at 10 fps (the rescan around masks)."""
    lo = local_only()
    if use_jev is None:
        use_jev = not lo
    elif use_jev and lo:
        raise cm.CutError("local-only run: the Jev image check would send frames off this Mac")
    work.mkdir(parents=True, exist_ok=True)
    frames = extract_frames(video, work / "scan-frames")
    dframes: list[tuple[float, Path]] = []
    for k, (a, b) in enumerate(dense or []):
        dframes += extract_window(video, work / f"dense-{k}", a, b)
    hits: list[dict] = []
    review: list[dict] = []
    ocr_failed: list[float] = []

    def one(item):
        t, png, dt = item
        res = []
        try:
            lines = ocr_lines(png, work)
        except cm.CutError:
            ocr_failed.append(t)
            return res
        for ln in lines:
            for kind, prev in line_hits(ln["text"]):
                res.append({"t": round(t, 2), "kind": kind, "source": "ocr", "preview": prev, "bbox": ln["bbox"], "dt": dt})
        return res

    with cf.ThreadPoolExecutor(max_workers=4) as ex:
        for r in ex.map(one, [(t, p, 1.0 / FPS) for t, p in frames] + [(t, p, 1.0 / DENSE_FPS) for t, p in dframes]):
            hits += r
    jev_frames, jev_ok, jev_note, ps = 0, not use_jev, (LOCAL_ONLY_NOTE if lo else "not asked") if not use_jev else "", []
    jev_expected = len(frames[::JEV_EVERY]) if use_jev else 0
    if use_jev:
        sample = frames[::JEV_EVERY]

        def ask_one(item):
            t, png = item
            small = jev.prep_image(png, work / f"jev-{t:05.1f}.png")
            ref = f"frame-{int(t * 10):04d}"
            doc = jev.ask({"img": ref}, {"secret": jev.yes_no(JEV_Q)}, {ref: small}, step="sensitive-scan",
                          handle=handle, runner=runner)
            small.unlink(missing_ok=True)
            return t, jev.probability(doc, "secret")

        try:
            with cf.ThreadPoolExecutor(max_workers=3) as ex:
                ps = list(ex.map(ask_one, sample))
            jev_frames, jev_ok = len(ps), True
            jev_note = f"{len(ps)} frames, highest p(secret) {max((p for _, p in ps), default=0):.2f}"
        except jev.JevUnavailable as exc:
            jev_ok, jev_note = False, f"Jev unavailable, OCR and patterns only: {str(exc)[:120]}"
        for t, p in ps:
            if p >= JEV_YES and not any(abs(h["t"] - t) <= 0.5 for h in hits):
                hits.append({"t": round(t, 2), "kind": "jev_image", "source": "jev", "preview": f"p={p:.2f}", "bbox": None})
            elif 0.5 <= p < JEV_YES:
                review.append({"t": round(t, 2), "p": round(p, 2), "note": "Jev leans yes; a person looks at this frame"})
    for h in hits:
        h["status"] = "unmasked"
    shutil.rmtree(work / "scan-frames", ignore_errors=True)
    for k in range(len(dense or [])):
        shutil.rmtree(work / f"dense-{k}", ignore_errors=True)
    dur = cm.duration(video)
    ft = {t for t, _ in frames}
    base_failed = [t for t in ocr_failed if t in ft]
    return {"schema": "redactions-v1", "video": video.name, "video_sha256": sha256_file(video), "duration_s": round(dur, 3), "fps": FPS,
            "frames": len(frames), "frames_expected": int(dur * FPS), "ocr_frames": len(frames) - len(base_failed),
            "dense_frames": len(dframes), "jev_frames": jev_frames, "jev_expected": jev_expected, "jev_ok": jev_ok, "jev_note": jev_note, "local_only": lo,
            "jev_p": {f"{t:.1f}": round(p, 3) for t, p in ps},
            "hits": hits, "review": review, "masks": masks or [], "pending_masks": mask_plan(hits),
            "unmasked_hits": len(hits), "masked_hits": 0}


def mask_plan(hits: list[dict], pad: int = 14) -> list[dict]:
    """Boxes to fill, one per OCR hit: the line's box with padding, for the half second around the frame."""
    plan: list[dict] = []
    for h in hits:
        if not h["bbox"]:
            continue
        x0, y0, x1, y1 = h["bbox"]
        pt = h.get("dt", 1.0 / FPS) + 0.04       # the text can start or end anywhere between two samples
        plan.append({"t0": round(max(0.0, h["t"] - pt), 2), "t1": round(h["t"] + pt, 2), "box": [max(0, x0 - pad), max(0, y0 - pad),
                                                                                                       x1 + pad, y1 + pad], "kind": h["kind"]})
    # One mask per stretch of sensitive text. OCR flickers (a frame in the middle of a 3 s stretch can read badly, found in the
    # seeded test) and its boxes jitter by a few pixels, so boxes that sit on the same line and are less than 1 s apart become one
    # mask with the union box over the whole stretch.
    merged: list[dict] = []
    for m in sorted(plan, key=lambda m: (m["t0"], m["box"][1])):
        for prev in merged:
            y_overlap = min(prev["box"][3], m["box"][3]) - max(prev["box"][1], m["box"][1])
            x_overlap = min(prev["box"][2], m["box"][2]) - max(prev["box"][0], m["box"][0])
            if m["t0"] <= prev["t1"] + MERGE_GAP and y_overlap > 0.5 * min(prev["box"][3] - prev["box"][1], m["box"][3] - m["box"][1]) \
                    and x_overlap > 0:
                prev["t1"] = max(prev["t1"], m["t1"])
                prev["box"] = [min(prev["box"][0], m["box"][0]), min(prev["box"][1], m["box"][1]),
                               max(prev["box"][2], m["box"][2]), max(prev["box"][3], m["box"][3])]
                break
        else:
            merged.append(dict(m))
    for m in merged:
        m["box"] = [m["box"][0], m["box"][1], min(m["box"][2], FRAME_W), m["box"][3]]
    return merged


def apply_masks(src: Path, dst: Path, masks: list[dict], *, keep_audio: bool = False) -> Path:
    """Fill each box over the footage for its time range (ffmpeg drawbox). The masks are the proof a hit was dealt with."""
    if not masks:
        shutil.copyfile(src, dst)
        return dst
    chain = ",".join(f"drawbox=x={m['box'][0]}:y={m['box'][1]}:w={m['box'][2] - m['box'][0]}:h={m['box'][3] - m['box'][1]}:"
                     f"color=black:t=fill:enable='between(t,{m['t0']},{m['t1']})'" for m in masks)
    cm.ffmpeg(["-i", str(src), "-vf", chain, "-c:v", "libx264", "-preset", "medium", "-crf", "12", "-pix_fmt", "yuv420p",
               *(["-c:a", "copy"] if keep_audio else ["-an"]), str(dst)],
              timeout=1800)
    return dst


def dense_windows(masks: list[dict], margin: float = 0.5) -> list[tuple[float, float]]:
    """Windows to rescan at 10 fps: each mask and a margin each side, merged where they touch."""
    out: list[list[float]] = []
    for a, b in sorted((max(0.0, m["t0"] - margin), m["t1"] + margin) for m in masks):
        if out and a <= out[-1][1]:
            out[-1][1] = max(out[-1][1], b)
        else:
            out.append([a, b])
    return [(a, b) for a, b in out]


def mask_loop(clip: Path, work: Path, dst: Path, *, handle=None, runner=None, rounds: int = 3, use_jev: bool | None = None,
              keep_audio: bool = False) -> tuple[Path, dict, list[dict], dict]:
    """Scan, mask, rescan the masked footage, and go again while the rescan still finds something (OCR can miss a frame
    of a stretch it read in the frames around it). Returns (footage to use, first scan, every mask used, last scan)."""
    first = scan(clip, work / "scan1", use_jev=use_jev, handle=handle, runner=runner)
    masks: list[dict] = []
    cur, last = clip, first
    for k in range(rounds):
        plan = last["pending_masks"]
        if not plan:
            break
        masks += plan
        nxt = work / f"masked-{k + 1}.mp4"
        apply_masks(cur, nxt, plan, keep_audio=keep_audio)
        cur = nxt
        last = scan(cur, work / f"scan-r{k + 1}", use_jev=use_jev, handle=handle, runner=runner, masks=masks,
                    dense=dense_windows(masks))
    if cur != clip:
        shutil.copyfile(cur, dst)
        return dst, first, masks, last
    return clip, first, masks, last


def finish(first: dict, second: dict, masks: list[dict]) -> dict:
    """redactions.json. The first pass's hits count as masked when the second pass, run on the masked footage, no longer
    finds them (same kind, same place). Whatever the second pass still finds is unmasked."""
    doc = dict(second)
    still = {(h["kind"], tuple(h["bbox"] or ())) for h in second["hits"]}
    first_hits = []
    for h in first["hits"]:
        masked = bool(h["bbox"]) and (h["kind"], tuple(h["bbox"])) not in still and any(
            m["box"][0] <= h["bbox"][0] and m["box"][1] <= h["bbox"][1] and m["box"][2] >= h["bbox"][2]
            and m["box"][3] >= h["bbox"][3] and m["t0"] <= h["t"] <= m["t1"] for m in masks)
        first_hits.append(h | {"status": "masked" if masked else "unmasked"})
    doc["first_pass"] = {"hits": first_hits, "frames": first["frames"]}
    doc["masks"] = masks
    doc["masked_hits"] = sum(1 for h in first_hits if h["status"] == "masked")
    doc["unmasked_hits"] = second["unmasked_hits"] + sum(1 for h in first_hits if h["status"] == "unmasked" and not second["hits"])
    doc["human_tick"] = None
    doc["human_tick_text"] = "I looked for anything private"
    doc["human_tick_note"] = ("HUMAN: a person ticks this box on review.html (it exports a tick file) and replies on the Slack card. "
                              "The scan cannot tick it.")
    return doc
