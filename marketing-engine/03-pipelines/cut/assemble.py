"""`engine cut assemble`: several indexed phone clips in, one day source out (ZAB-68 audit action 4).

The cut pipeline reads one source file per day and refuses HDR. Real iPhone footage is HEVC HLG (HDR), and a story
uses several clips. This step closes both gaps without guessing:

* Each clip comes from the footage index (`engine assets intake`): its sha256 is checked against the index before use.
* HDR to SDR is done by macOS `avconvert` (AVFoundation's own HDR-to-SDR export, the one Photos uses), never by a
  hand-written filter. avconvert also drops location and device metadata.
* Clips are joined in RECORDED order (capture time), so "takes keep their recorded order" still holds for the cut.
  A landscape clip is fitted inside 9:16 over a blurred copy of itself (nobody is cropped out).
* Optional `--range STEM=a-b` keeps only parts of a clip (for example to leave out a money claim or a third party's
  business details before anything else sees it). The edges are word-safe (wordsafe.snap_range): an end that lands in
  a word moves on to the first pause after it, so the word finishes and no next word comes in; a start in a word
  moves back to the pause before it. Asked and used times are both kept in `assembly.segments`.
* The result goes in with `swap_footage`, so the day's `source.json` names it; `assembly` in that file maps every
  output second back to the clip id, sha256 and source second. Consent comes from `rights.json`: anyone `pending` or
  `review_needed` makes the source not postable and names the person.
* `--transcript` writes the cut's transcript cache (the same file `cut run` reads) and `transcript.txt` beside the
  raw source: each utterance with output time, clip and source time, so the Story Miner can write `script.json`
  lines word for word. The transcript stays in the raw folder (never in a review pack).

Everything runs on this Mac: avconvert, ffmpeg, whisper.cpp and the CTC aligner. No frame or sound leaves it.
"""
from __future__ import annotations

import json
import re
import shutil
from pathlib import Path

from _lib import atomic, footage
from _lib.hashing import sha256_file
from _lib.paths import engine_root

from . import common as cm
from . import ingest
from . import timing
from . import wordsafe

SCHEMA = "cut-assembly-v1"
SDR_PRESET = "Preset1920x1080"


def parse_ranges(items: list[str] | None) -> dict[str, list[tuple[float, float]]]:
    out: dict[str, list[tuple[float, float]]] = {}
    for it in items or []:
        m = re.fullmatch(r"\s*([A-Za-z0-9_\-]+)\s*=\s*(\d+(?:\.\d+)?)\s*-\s*(\d+(?:\.\d+)?)\s*", it)
        if not m:
            raise cm.CutError(f"--range wants STEM=START-END in seconds (for example IMG_0309=4.6-8.9), got {it!r}")
        a, b = float(m.group(2)), float(m.group(3))
        if b <= a:
            raise cm.CutError(f"--range {it!r}: the end must be after the start")
        out.setdefault(m.group(1), []).append((a, b))
    for k in out:
        out[k].sort()
        for (a0, b0), (a1, b1) in zip(out[k], out[k][1:]):
            if a1 < b0:
                raise cm.CutError(f"--range for {k}: {a0}-{b0} and {a1}-{b1} overlap")
    return out


def resolve_clips(keys: list[str], root: Path) -> list[dict]:
    """Index records for the keys, with rights, in recorded order. Refuses an edit, an unknown key or a changed file."""
    idx, rights = footage._load(root)
    by_id = {r["id"]: r for r in rights["records"]}
    seen, out = set(), []
    for k in keys:
        it = footage._resolve(idx, k)
        if it is None:
            raise cm.CutError(f"no footage record for {k!r}; see `engine assets show`")
        if it["kind"] != "original":
            raise cm.CutError(f"{k} is an edit ({it['alias']}); assemble takes original clips only")
        if it["id"] in seen:
            raise cm.CutError(f"{k} is named twice")
        seen.add(it["id"])
        path = Path(footage._abs(root, it["path"]))
        if not path.exists():
            raise cm.CutError(f"{it['stem']}: the original is missing at {path}")
        sha = sha256_file(path)
        if sha != it["sha256"]:
            raise cm.CutError(f"{it['stem']}: sha256 {sha[:12]} does not match the index ({it['sha256'][:12]}); the original changed")
        out.append({**it, "abs_path": str(path), "rights": by_id[it["id"]]})
    out.sort(key=lambda c: (c.get("captured_utc") or "", c["stem"]))
    return out


def consent_of(clips: list[dict]) -> dict:
    people: dict[str, dict] = {}
    for c in clips:
        for p in c["rights"].get("people", []):
            cur = people.setdefault(p["name"], {"name": p["name"], "consent": p["consent"], "clips": [], "notes": []})
            cur["clips"].append(c["stem"])
            if p.get("note"):
                cur["notes"].append(f"{c['stem']}: {p['note']}")
            if p["consent"] not in footage.CONSENT_OK:
                cur["consent"] = p["consent"]
    blocked = [p for p in people.values() if p["consent"] not in footage.CONSENT_OK]
    claims = [f"{c['stem']}: {f}" for c in clips for f in c["rights"].get("claim_flags", [])]
    ident = [f"{c['stem']}: {d}" for c in clips for d in c["rights"].get("identifying_details", [])]
    # no person recorded means nobody checked who is on screen: that is unknown consent, never consent
    return {"people": list(people.values()), "blocked": [p["name"] for p in blocked], "claim_flags": claims,
            "identifying_details": ident, "postable": bool(people) and not blocked,
            **({} if people else {"unreviewed": "no person is recorded for these clips in rights.json"})}


def sdr_copy(clip: dict, cache: Path) -> Path:
    """The whole clip in SDR H.264 through avconvert, cached by the original's sha256 (made once)."""
    cache.mkdir(parents=True, exist_ok=True)
    dst = cache / f"{clip['sha256'][:16]}-sdr.mov"
    if dst.exists():
        return dst
    tmp = cache / f".{dst.stem}.partial.mov"
    tmp.unlink(missing_ok=True)
    if not shutil.which("avconvert"):
        raise cm.CutError("avconvert is missing (macOS only); the engine will not guess an HDR-to-SDR conversion")
    def conv(src: str):
        tmp.unlink(missing_ok=True)
        return cm.sh(["avconvert", "--source", src, "--preset", SDR_PRESET, "--output", str(tmp), "--replace"], timeout=1800)

    r = conv(clip["abs_path"])
    clip["sdr_path"] = "avconvert"
    if r.returncode != 0 or not tmp.exists():
        # iPhone originals carry an APAC audio track and several mebx metadata tracks. avconvert has failed on them
        # (exit 205, MAUSBOT-JOB-01, inside a bot's process). Copy only the first video and audio track (no re-encode,
        # pixels unchanged) and convert that; the conversion itself is still avconvert's.
        first = (r.stderr or r.stdout or "")[-200:]
        lean = cache / f".{dst.stem}.lean.mov"
        m = cm.sh(["ffmpeg", "-v", "error", "-y", "-i", clip["abs_path"], "-map", "0:v:0", "-map", "0:a:0", "-c", "copy",
                   "-tag:v", "hvc1", str(lean)], timeout=900)
        if m.returncode != 0:
            raise cm.CutError(f"avconvert failed on {clip['stem']} (exit {r.returncode}: {first}) and the track copy failed too: "
                              f"{(m.stderr or '')[-200:]}")
        r = conv(str(lean))
        lean.unlink(missing_ok=True)
        if r.returncode != 0 or not tmp.exists():
            raise cm.CutError(f"avconvert failed on {clip['stem']} (exit {r.returncode}), also after copying only the first "
                              f"video and audio track: {(r.stderr or r.stdout or '')[-300:]}")
        clip["sdr_path"] = f"avconvert after a first-video-and-audio track copy (direct run failed: {first.strip()[:120]})"
    info = cm.probe(tmp)
    why = ingest.hdr_reason(info)
    if why:
        tmp.unlink(missing_ok=True)
        raise cm.CutError(f"avconvert output of {clip['stem']} is still HDR ({why})")
    tmp.rename(dst)
    return dst


def _vf(w: int, h: int) -> str:
    if h >= w:   # portrait: fill 9:16
        return (f"scale={cm.W}:{cm.H}:force_original_aspect_ratio=increase,crop={cm.W}:{cm.H},fps={cm.FPS},setsar=1,format=yuv420p")
    # landscape: the whole frame fitted over a blurred, filled copy of itself
    return (f"split[a][b];[a]scale={cm.W}:{cm.H}:force_original_aspect_ratio=increase,crop={cm.W}:{cm.H},boxblur=28:2,"
            f"eq=brightness=-0.06[bg];[b]scale={cm.W}:-2[fg];[bg][fg]overlay=(W-w)/2:(H-h)/2,fps={cm.FPS},setsar=1,format=yuv420p")


def build_segment(sdr: Path, a: float, b: float, dst: Path) -> None:
    v = next(s for s in cm.probe(sdr)["streams"] if s["codec_type"] == "video")
    cm.ffmpeg(["-ss", f"{a:.3f}", "-i", str(sdr), "-t", f"{b - a:.3f}", "-vf", _vf(int(v["width"]), int(v["height"])),
               "-c:v", "libx264", "-preset", "medium", "-crf", "14", "-pix_fmt", "yuv420p", "-r", str(cm.FPS),
               "-af", f"aresample={cm.SR}", "-c:a", "aac", "-b:a", "192k", "-ar", str(cm.SR), "-ac", "1",
               "-color_primaries", "bt709", "-color_trc", "bt709", "-colorspace", "bt709", str(dst)], timeout=1800)


def assemble(day, keys: list[str], *, ranges: list[str] | None = None, script: Path | None = None, transcript: bool = False,
             root: Path | None = None) -> dict:
    root = root or engine_root()
    rng = parse_ranges(ranges)
    clips = resolve_clips(keys, root)
    unknown = set(rng) - {c["stem"] for c in clips}
    if unknown:
        raise cm.CutError(f"--range names clips that are not in --clips: {sorted(unknown)}")
    cm.require_private_lane("assemble")
    con = consent_of(clips)
    work = cm.work_dir(day, 0, root).parent / "_assembly"
    if work.exists():
        shutil.rmtree(work)
    work.mkdir(parents=True)
    cache = cm.work_dir(day, 0, root).parent.parent / "_sdr"
    segs, files, t = [], [], 0.0
    for c in clips:
        sdr = sdr_copy(c, cache)
        dur = cm.duration(sdr)
        lv = thr = None
        if c["stem"] in rng:
            samples, sr = cm.read_wav(cm.to_wav16(sdr, work / f"{c['stem']}-16k.wav"))
            lv = timing.loudness(samples, sr)
            thr = wordsafe.threshold(lv)
        kept = rng.get(c["stem"], [(0.0, dur)])
        for n, (a, b) in enumerate(kept):
            b = min(b, dur)
            asked = None
            if lv is not None:
                nxt_a = kept[n + 1][0] if n + 1 < len(kept) else dur
                sn = wordsafe.snap_range(lv, a, b, min(dur, nxt_a), thr)   # never runs into the next kept range
                asked = {"asked": [a, b], "moved_s": sn["moved"], "in_quiet": sn["a_quiet"], "out_quiet": sn["b_quiet"],
                         "silent_db": thr}
                a, b = sn["a"], min(sn["b"], dur)
            if b - a < 0.2:
                raise cm.CutError(f"{c['stem']} {a}-{b}: shorter than 0.2 s (the clip is {dur:.2f} s)")
            f = work / f"seg{len(files):02d}.mp4"
            build_segment(sdr, a, b, f)
            d = cm.duration(f)
            segs.append({"clip_id": c["id"], "stem": c["stem"], "alias": c["alias"], "sha256": c["sha256"],
                         "captured_utc": c.get("captured_utc"), "src_in": round(a, 3), "src_out": round(a + d, 3),
                         "out_in": round(t, 3), "out_out": round(t + d, 3), "sdr": c.get("sdr_path", "cached SDR copy"),
                         **({"word_safe": asked} if asked else {})})
            files.append(f)
            t += d
    lst = work / "concat.txt"
    lst.write_text("".join(f"file '{f.name}'\n" for f in files))
    out = work / f"assembled-day{cm.day_tag(day)}.mp4"
    cm.ffmpeg(["-f", "concat", "-safe", "0", "-i", str(lst), "-c", "copy", "-movflags", "+faststart", str(out)], timeout=900)
    consent_ref = None if not con["postable"] else "own recording, every person's consent is owner (07-outputs/phone-edits/rights.json)"
    raw = cm.raw_dir(day, root)
    raw.mkdir(parents=True, exist_ok=True)
    doc = ingest.swap_footage(out, day, script, root=root, consent=consent_ref, consent_verified=bool(con["postable"]))
    assembly = {"schema": SCHEMA, "order": "recorded (capture time)", "sdr": f"avconvert {SDR_PRESET} (AVFoundation HDR to SDR)",
                "segments": segs, "duration_s": round(t, 3), "consent": con,
                "index": footage.OUT_DIR + "/" + footage.INDEX_NAME, "rights": footage.OUT_DIR + "/" + footage.RIGHTS_NAME}
    doc["assembly"] = assembly
    doc["visual"] = "real phone footage (Devin's iPhone), joined in recorded order: " + ", ".join(
        f"{s['stem']} {s['src_in']:.1f}-{s['src_out']:.1f} s" for s in segs)
    doc["audio"] = "the phone's own microphone, mono 48 kHz; no voice is synthetic"
    if not con["postable"]:
        doc["needs_a_person"] = [f"{p['name']} ({p['consent']}, in {', '.join(p['clips'])}): record a written yes before any public post, "
                                 "or cut the clips they appear in." for p in con["people"] if p["name"] in con["blocked"]]
        if not con["people"]:
            doc["needs_a_person"] = ["Record who appears in each clip, with their consent, in 07-outputs/phone-edits/rights.json."]
        doc["consent"] = "MISSING for " + (", ".join(con["blocked"]) or "everyone (no person recorded)") + " (see assembly.consent)"
        doc["consent_source"] = "07-outputs/phone-edits/rights.json"
    atomic.atomic_write_json(raw / "source.json", doc)
    atomic.atomic_write_json(raw / "assembly.json", assembly)
    res = {"day": cm.day_tag(day), "lane": cm.lane() or cm.DEFAULT_OUT, "source": str(raw / doc["file"]), "sha256": doc["sha256"],
           "duration_s": doc["duration_s"], "segments": len(segs), "postable": doc["postable"], "blocked_consent": con["blocked"],
           "edges_in_speech": [f"{g['stem']} {'start' if k == 0 else 'end'} {g['src_in'] if k == 0 else g['src_out']:.2f} s "
                               f"(asked {g['word_safe']['asked'][k]:.2f}): no pause in reach, a word may be cut; choose another range"
                               for g in segs if g.get("word_safe") for k in (0, 1)
                               if not g["word_safe"]["in_quiet" if k == 0 else "out_quiet"]],
           "claim_flags": con["claim_flags"], "identifying_details": con["identifying_details"],
           "script": str(raw / "script.json") if (raw / "script.json").exists() else None}
    if transcript:
        res["transcript"] = write_transcript(day, doc, segs, root)
    shutil.rmtree(work, ignore_errors=True)
    return res


def write_transcript(day, src_doc: dict, segs: list[dict], root: Path) -> str:
    """The transcript `cut run` would make (same cache file, so it is not made twice) and a readable copy for the Story Miner."""
    from . import run as cutrun
    raw = cm.raw_dir(day, root)
    tw = cm.work_dir(day, 1, root).parent / "_assembly-transcribe"
    tw.mkdir(parents=True, exist_ok=True)
    wav16 = cm.to_wav16(raw / src_doc["file"], tw / "src-16k.wav")
    # tw sits beside vN, so the cache key (work.parent/_cache) is the one `cut run` reads; no empty v1 folder is left behind
    words = cutrun.transcript({"wav16": str(wav16), "sha256": src_doc["sha256"]}, tw)
    shutil.rmtree(tw, ignore_errors=True)

    def where(t: float) -> str:
        s = next((s for s in segs if s["out_in"] <= t < s["out_out"]), segs[-1])
        return f"{s['stem']} @ {s['src_in'] + (t - s['out_in']):.1f} s"

    lines, cur, last_chunk = [], [], None
    for w in words:
        if cur and w.get("chunk") != last_chunk:
            lines.append(cur)
            cur = []
        cur.append(w)
        last_chunk = w.get("chunk")
    if cur:
        lines.append(cur)
    txt = [f"# Transcript of the day {cm.day_tag(day)} source ({src_doc['file']}, sha256 {src_doc['sha256'][:12]}).",
           "# Local whisper.cpp + CTC alignment. Private: stays in this raw folder, never in a review pack.",
           "# Each line: [output start-end] (clip @ source second) words. Script lines must use these words exactly.", ""]
    for ln in lines:
        txt.append(f"[{ln[0]['s']:7.2f}-{ln[-1]['e']:7.2f}] ({where(ln[0]['s'])}) " + " ".join(w["w"] for w in ln))
    p = raw / "transcript.txt"
    p.write_text("\n".join(txt) + "\n", encoding="utf-8")
    return str(p)


SCRIPT_KEYS = ("schema", "day", "title", "hook", "ending", "lines")


def set_script(day, path: Path, root: Path | None = None) -> dict:
    """`engine cut script`: check a script.json and put it in as the day's script (the source stays as it is)."""
    root = root or engine_root()
    try:
        doc = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        raise cm.CutError(f"{path}: not readable JSON ({exc})") from exc
    miss = [k for k in SCRIPT_KEYS if k not in doc]
    if miss:
        raise cm.CutError(f"{path}: missing {miss} (see assets/raw/day-01/script.json for the shape)")
    if doc["schema"] != "script-v1" or int(doc["day"]) != int(day):
        raise cm.CutError(f"{path}: schema must be script-v1 and day {int(day)}")
    ids = [l.get("id") for l in doc["lines"]]
    if not ids or len(set(ids)) != len(ids) or any(not re.fullmatch(r"L\d+", str(i)) for i in ids):
        raise cm.CutError(f"{path}: line ids must be unique L1, L2, ...")
    if any(not str(l.get("text", "")).strip() for l in doc["lines"]):
        raise cm.CutError(f"{path}: every line needs its words in text")
    if doc["ending"].get("line") not in ids:
        raise cm.CutError(f"{path}: ending.line {doc['ending'].get('line')!r} is not a line id")
    ending_problem = cm.ending_problem(doc)
    if ending_problem:
        raise cm.CutError(f"{path}: {ending_problem}")
    raw = cm.raw_dir(day, root)
    if not (raw / "source.json").exists():
        raise cm.CutError(f"day {cm.day_tag(day)} has no source in lane {cm.lane() or cm.DEFAULT_OUT}; run `engine cut assemble` first")
    atomic.atomic_write_json(raw / "script.json", doc)
    return {"day": cm.day_tag(day), "lane": cm.lane() or cm.DEFAULT_OUT, "script": str(raw / "script.json"),
            "sha256": sha256_file(raw / "script.json"), "lines": len(ids)}
