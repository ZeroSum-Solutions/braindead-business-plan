"""QC of a rendered cut (SPEC 3.4 step 13). Every check measures the shipped file, not the plan: the video is
probed, its audio is re-transcribed by a separate whisper run (lexicon prompt only, no script), its frames are
sampled and OCR'd. A check is {id, rubric, name, pass, value, limit, detail}.

Honest limits are written into the check, not hidden: the caption offset is measured against word times laid by the
same loudness method that timed the captions, so a second, independent onset check (cue start against the first
voiced frame after a pause) sits beside it.
"""
from __future__ import annotations

import difflib
import json
import re
import statistics
import subprocess
import sys
import tempfile
from pathlib import Path

from _lib import envsafe
from _lib.paths import engine_root

NEGATIONS = {"not", "no", "never", "cannot", "dont", "doesnt", "isnt", "arent", "wont", "cant", "didnt", "wasnt",
             "without", "nothing", "nobody", "none", "neither", "nor"}
FILLERS = {"uh", "um", "ah", "er", "erm", "hmm", "uhh", "umm", "mm", "eh"}


def squash(w: str) -> str:
    return re.sub(r"[^a-z0-9]+", "", w.lower().replace("’", ""))


def chk(cid: str, rubric: str, name: str, ok: bool, value=None, limit=None, detail: str = "", *, level: str = "required") -> dict:
    return {"id": cid, "rubric": rubric, "name": name, "pass": bool(ok), "value": value, "limit": limit,
            "detail": detail, "level": level}


def _run(argv: list[str], timeout: float = 600) -> subprocess.CompletedProcess:
    return subprocess.run(argv, env=envsafe.tool_env(), capture_output=True, text=True, timeout=timeout)


# ---- container ---------------------------------------------------------------------------------
def probe(path: Path) -> dict:
    r = _run(["ffprobe", "-v", "error", "-show_streams", "-show_format", "-of", "json", str(path)])
    return json.loads(r.stdout or "{}")


WATERMARK_RE = re.compile(r"capcut|tiktok|inshot|kinemaster|watermark|made with|instagram|reels|@\w{3,}|\.com\b|www\.", re.I)
# Full-frame reads (P06-W10): a mark can sit anywhere, so the whole frame is read too, but only for named editor and stock
# vendors: captions and the lower third legitimately hold handles and ".com" text, which the corner regex would flag.
VENDOR_RE = re.compile(r"\b(capcut|inshot|kinemaster|filmora|wondershare|veed|clipchamp|splice|vllo|powerdirector|videoleap|tiktok|"
                       r"made with|watermark|shutterstock|getty ?images|istock|envato|storyblocks|pond5|adobe ?stock)\b", re.I)
FULL_TIMES = (0.5, 3.0, 6.0, 9.0, 12.0, 15.0, 18.0)
CORNERS = {"top-left": (0, 0, 360, 260), "top-right": (720, 0, 1080, 260), "bottom-left": (0, 1660, 360, 1920), "bottom-right": (720, 1660, 1080, 1920)}


def corner_text(final: Path, work: Path, times: tuple[float, ...] = (0.5, 8.0, 15.0)) -> dict[str, str]:
    """OCR of the four corners (where an app puts its watermark) at a few moments. {corner@t: text}."""
    work.mkdir(parents=True, exist_ok=True)
    dur = float(probe(final).get("format", {}).get("duration", 0) or 0)
    out: dict[str, str] = {}
    for t in times:
        if t >= dur - 0.1:
            continue
        for name, (x0, y0, x1, y1) in CORNERS.items():
            png = work / f"corner-{name}-{t:.1f}.png"
            _run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-ss", f"{t:.3f}", "-i", str(final), "-frames:v", "1", "-vf",
                  f"crop={x1 - x0}:{y1 - y0}:{x0}:{y0},scale=iw*2:ih*2:flags=lanczos,format=gray", str(png)])
            out[f"{name}@{t:g}"] = re.sub(r"\s+", " ", _run(["tesseract", str(png), "-", "--psm", "11"]).stdout or "").strip()
            png.unlink(missing_ok=True)
    for t in FULL_TIMES:
        if t >= dur - 0.1:
            continue
        png = work / f"full-{t:.1f}.png"
        _run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-ss", f"{t:.3f}", "-i", str(final), "-frames:v", "1", "-vf",
              "scale=iw*2:ih*2:flags=lanczos,format=gray", str(png)])
        out[f"full@{t:g}"] = re.sub(r"\s+", " ", _run(["tesseract", str(png), "-", "--psm", "11"]).stdout or "").strip()
        png.unlink(missing_ok=True)
    return out


def container_checks(info: dict, proxy: dict | None, proxy_size: int | None, *, corners: dict[str, str] | None = None,
                     lo: float = 20.0, hi: float = 45.0) -> list[dict]:
    """The D1 checks as a pure function of two ffprobe documents (so each can be tested with a doctored one)."""
    v = next((s for s in info.get("streams", []) if s["codec_type"] == "video"), {})
    a = next((s for s in info.get("streams", []) if s["codec_type"] == "audio"), {})
    dur = float(info.get("format", {}).get("duration", 0))
    fps, avg = v.get("r_frame_rate", "0/1"), v.get("avg_frame_rate", "0/1")
    bitrate = int(v.get("bit_rate") or info.get("format", {}).get("bit_rate", 0) or 0)
    out = [
        chk("container.size", "D1", "1080x1920, square pixels", (v.get("width"), v.get("height")) == (1080, 1920)
            and v.get("sample_aspect_ratio", "1:1") in ("1:1", "0:1"), f"{v.get('width')}x{v.get('height')}", "1080x1920"),
        chk("container.codec", "D1", "H.264, yuv420p", v.get("codec_name") == "h264" and v.get("pix_fmt") == "yuv420p",
            f"{v.get('codec_name')} {v.get('pix_fmt')}", "h264 yuv420p"),
        chk("container.profile", "D1", "H.264 High profile", v.get("profile") == "High", v.get("profile"), "High"),
        chk("container.fps", "D1", "constant 30 fps", fps == "30/1" and avg == "30/1", f"r={fps} avg={avg}", "30/1"),
        chk("container.audio", "D1", "AAC 48 kHz", a.get("codec_name") == "aac" and a.get("sample_rate") == "48000",
            f"{a.get('codec_name')} {a.get('sample_rate')} Hz {a.get('channels')} ch", "aac 48000"),
        chk("container.duration", "D1", "duration in pillar range", lo <= dur <= hi, round(dur, 2), f"{lo:g}-{hi:g} s"),
        chk("container.bitrate", "D1", "video 8-12 Mbps (SPEC step 12)", 8e6 <= bitrate <= 12e6, bitrate, "8-12 Mbps"),
    ]
    if proxy is None:
        out.append(chk("container.proxy", "D1", "proxy 4 MB or less, 480 wide", False, "proxy-480.mp4 is missing", "4000000 bytes"))
    else:
        pv = next((s for s in proxy.get("streams", []) if s["codec_type"] == "video"), {})
        out.append(chk("container.proxy", "D1", "proxy 4 MB or less, 480 wide", (proxy_size or 10**9) <= 4_000_000 and pv.get("width") == 480,
                       f"{proxy_size} bytes, {pv.get('width')}x{pv.get('height')}", "4000000 bytes"))
    tags = json.dumps(info.get("format", {}).get("tags", {})).lower() + json.dumps(v.get("tags", {})).lower()
    tag_hit = bool(re.search(r"watermark|capcut|inshot|kinemaster", tags))
    hits = {k: t for k, t in (corners or {}).items() if (VENDOR_RE if k.startswith("full@") else WATERMARK_RE).search(t)}
    out.append(chk("container.watermark", "D1", "no watermark: no foreign encoder tag, no watermark text in the four corners or anywhere in sampled full frames",
                   not tag_hit and not hits and corners is not None,
                   "corners not read" if corners is None else (json.dumps(hits)[:120] if hits or tag_hit else f"{len(corners)} corner and full-frame reads clean"), "none"))
    return out


def container(final: Path, proxy: Path | None, *, work: Path | None = None, lo: float = 20.0, hi: float = 45.0) -> list[dict]:
    info = probe(final)
    pinfo = probe(proxy) if proxy is not None and proxy.exists() else None
    corners = corner_text(final, work / "corners") if work is not None else None
    return container_checks(info, pinfo, proxy.stat().st_size if pinfo is not None else None, corners=corners, lo=lo, hi=hi)


# ---- cuts --------------------------------------------------------------------------------------
def _filter_log(final: Path, vf: str | None = None, af: str | None = None) -> str:
    argv = ["ffmpeg", "-nostdin", "-hide_banner", "-i", str(final)]
    if vf:
        argv += ["-vf", vf, "-an"]
    if af:
        argv += ["-af", af, "-vn"]
    r = _run(argv + ["-f", "null", "-"])
    return r.stderr


def silences(final: Path, db: float = -50.0, d: float = 0.3) -> list[tuple[float, float]]:
    log = _filter_log(final, af=f"silencedetect=n={db}dB:d={d}")
    starts = [float(x) for x in re.findall(r"silence_start: (-?[\d.]+)", log)]
    ends = [float(x) for x in re.findall(r"silence_end: ([\d.]+)", log)]
    dur = float(probe(final)["format"]["duration"])
    if len(starts) > len(ends):
        ends.append(dur)
    return list(zip(starts, ends))


def frame_changes(final: Path, *, fps: int = 6, w: int = 54, h: int = 96, pix_delta: int = 12, share: float = 0.02) -> list[float]:
    """Times where the picture changes visibly (2% of pixels move by more than 12 grey levels)."""
    r = subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-i", str(final), "-vf", f"fps={fps},scale={w}:{h}:flags=area,format=gray",
                        "-f", "rawvideo", "-"], env=envsafe.tool_env(), capture_output=True, timeout=600)
    data, n = r.stdout, w * h
    frames = [data[i:i + n] for i in range(0, len(data) - n + 1, n)]
    out = [0.0]
    for i in range(1, len(frames)):
        moved = sum(1 for p, q in zip(frames[i - 1], frames[i]) if abs(p - q) > pix_delta)
        if moved / n >= share:
            out.append(round(i / fps, 3))
    return out


def cuts(final: Path, edl: dict, words: list[dict], dur: float) -> list[dict]:
    out = []
    bad = [c for c in edl["cuts"] if not c["in_silence"]]
    inside = [c["out_t"] for c in edl["cuts"] if not c.get("run_on") and any(w["s"] + 0.01 < c["out_t"] < w["e"] - 0.01 for w in words)]
    ws = edl.get("settings", {}).get("word_safe")
    rule = (f"every cut sits in silence (the {2 * ws['quiet_win_s'] * 1000:.0f} ms either side of it below {ws['silent_db']:g} dB, "
            f"this source's floor + 6 dB, never above -48; a cut the person asked for may join in a gap between words, floor + 10 dB)" if ws else "every cut sits in silence (source below -48 dB on both sides)")
    out.append(chk("cuts.silence", "D2", rule, not bad,
                   f"{len(edl['cuts']) - len(bad)}/{len(edl['cuts'])} in silence", "all", json.dumps(bad)[:200] if bad else ""))
    out.append(chk("cuts.word", "D2", "no cut inside a spoken word (re-transcribed words)", not inside, f"{len(inside)} cuts inside a word",
                   "0", json.dumps(inside)))
    last = edl["last_word_e"] + 0.4
    sil = [s for s in silences(final, -50.0, 0.3) if s[0] < last]
    long_ = [(round(s, 2), round(min(e, last), 2)) for s, e in sil if min(e, last) - s >= 0.6]
    maxs = max([min(e, last) - s for s, e in sil], default=0.0)
    out.append(chk("cuts.dead_air", "D2", "no dead air of 0.6 s or more (-50 dB) between the start and the last word", not long_,
                   f"longest {maxs:.2f} s", "< 0.6 s", json.dumps(long_)))
    tail = dur - edl["last_word_e"]
    out.append(chk("cuts.end_hold", "D2", "end card hold after the last word", tail <= 2.0, round(tail, 2), "<= 2.0 s",
                   "the question card holds on screen while the voice stops; it is not dead air in the talk"))
    bl = re.findall(r"black_start:([\d.]+) black_end:([\d.]+)", _filter_log(final, vf="blackdetect=d=0.1:pic_th=0.998:pix_th=0.04"))
    out.append(chk("cuts.black", "D2", "blackdetect empty", not bl, f"{len(bl)} black runs", "0", json.dumps(bl)))
    fr = re.findall(r"freeze_start: ([\d.]+)", _filter_log(final, vf="freezedetect=n=-60dB:d=0.6"))
    out.append(chk("cuts.freeze", "D2", "freezedetect empty (no frame held 0.6 s or more)", not fr, f"{len(fr)} freezes", "0", json.dumps(fr)))
    ch = frame_changes(final)
    gaps = [round(b - a, 2) for a, b in zip(ch, ch[1:] + [dur])]
    out.append(chk("rhythm.visual", "D2", "a visible change at least every 4 s", max(gaps, default=99) <= 4.0,
                   f"longest still stretch {max(gaps, default=0):.2f} s over {len(ch)} changes", "<= 4.0 s"))
    sim, multi = repeat_stats(edl["segments"])
    out.append(chk("cuts.repeat", "D2", "no repeated take (kept segments differ, one take per line)", sim <= 0.8 and not multi,
                   f"max segment text similarity {sim:.2f}; lines with more than one take: {multi or 'none'}", "<= 0.80, one take per line"))
    return out


def repeat_stats(segments: list[dict]) -> tuple[float, dict]:
    """(highest text similarity between kept segments of different takes, {line: [take ids]} for a line cut from two takes)."""
    segs = [(sg.get("take"), " ".join(w["w"] for w in sg["words"]).lower()) for sg in segments]
    sim = max((difflib.SequenceMatcher(None, a, b).ratio() for i, (ta, a) in enumerate(segs) for tb, b in segs[i + 1:]
               if ta != tb and len(a) > 12 and len(b) > 12), default=0.0)
    by_line: dict[str, set] = {}
    for sg in segments:
        by_line.setdefault(sg.get("line"), set()).add(sg.get("take"))
    return sim, {ln: sorted(t) for ln, t in by_line.items() if len(t) > 1}


# ---- captions ----------------------------------------------------------------------------------
def edit_distance(a: list[str], b: list[str]) -> int:
    prev = list(range(len(b) + 1))
    for i, x in enumerate(a, 1):
        cur = [i]
        for j, y in enumerate(b, 1):
            cur.append(min(prev[j] + 1, cur[j - 1] + 1, prev[j - 1] + (x != y)))
        prev = cur
    return prev[-1]


def percentile(xs: list[float], p: float) -> float:
    if not xs:
        return 0.0
    xs = sorted(xs)
    k = (len(xs) - 1) * p
    lo, hi = int(k), min(int(k) + 1, len(xs) - 1)
    return xs[lo] + (xs[hi] - xs[lo]) * (k - lo)


def align_cues(cues: list[dict], hyp: list[dict]) -> list[tuple[dict, dict | None]]:
    a = [squash(c["w"]) for c in cues]
    b = [squash(h["w"]) for h in hyp]
    pairs: list[tuple[dict, dict | None]] = [(c, None) for c in cues]
    for blk in difflib.SequenceMatcher(None, a, b, autojunk=False).get_matching_blocks():
        for k in range(blk.size):
            pairs[blk.a + k] = (cues[blk.a + k], hyp[blk.b + k])
    return pairs


def onset_check(cues: list[dict], loud: list[float], hop: float = 0.01, thr: float = -46.0, pause: float = 0.15) -> list[float]:
    """Independent of any word timing (it reads only the loudness of the shipped audio): every voice onset that follows a
    pause of 150 ms or more is a place where a word must start. The first cue that starts no more than 250 ms before it
    is the word being said; its start is compared with the onset."""
    need = int(pause / hop)
    out, quiet = [], 0
    for i, v in enumerate(loud):
        if v <= thr:
            quiet += 1
            continue
        if quiet >= need and i * hop > 0.05:
            o = i * hop
            c = next((c for c in cues if c["s"] >= o - 0.25), None)
            if c is not None:
                out.append(abs(c["s"] - o))
        quiet = 0
    return out


def parse_vtt(text: str) -> list[dict]:
    out = []
    for m in re.finditer(r"(\d+):(\d\d):(\d\d\.\d{3}) --> (\d+):(\d\d):(\d\d\.\d{3})\n(.+?)(?:\n\n|\Z)", text.replace("\r", "") + "\n", re.S):
        h1, m1, s1, h2, m2, s2, body = m.groups()
        out.append({"s": int(h1) * 3600 + int(m1) * 60 + float(s1), "e": int(h2) * 3600 + int(m2) * 60 + float(s2), "text": body.strip()})
    return out


def vtt_check(vtt_text: str | None, cues: list[dict]) -> dict:
    """captions.vtt must hold exactly the reading chunks of the cues (same text, times within 5 ms)."""
    from cut import pack as pk
    if not vtt_text:
        return chk("captions.vtt", "D3", "captions.vtt matches the shipped cues", False, "captions.vtt is missing", "same as the cues")
    want = pk.phrases(cues)
    got = parse_vtt(vtt_text)
    bad = []
    if len(got) != len(want):
        bad.append(f"{len(got)} blocks, expected {len(want)}")
    for g, w in zip(got, want):
        if g["text"] != w["text"] or abs(g["s"] - w["s"]) > 0.005 or abs(g["e"] - w["e"]) > 0.005:
            bad.append({"got": g, "want": w})
    return chk("captions.vtt", "D3", "captions.vtt matches the shipped cues (text and times)", not bad, f"{len(got)} blocks, {len(bad)} differ",
               "same as the cues", json.dumps(bad[:3])[:300])


def schedule_checks(schedule: dict | None, cues: list[dict]) -> list[dict]:
    """The caption-schedule.json written at render time: same words as the cues, chunks never overlap, lateness reported."""
    if not schedule or not schedule.get("chunks"):
        return [chk("captions.schedule", "D3", "caption-schedule.json present and non-empty", False, "missing", "present"),
                chk("captions.no_overlap", "D3", "no two caption chunks on screen at once (schedule)", False, "no schedule", "in_s >= previous out_e")]
    ch = schedule["chunks"]
    words = [squash(w) for c in ch for w in c["text"].split()]
    exp = [squash(c["w"]) for c in cues]
    same = words == exp
    overlaps = [(a["i"], b["i"]) for a, b in zip(ch, ch[1:]) if a.get("out_e") is not None and b["in_s"] < a["out_e"] - 1e-3]
    late = max((c["late_by"] for c in ch), default=0.0)
    return [chk("captions.schedule", "D3", "the render's caption chunks hold exactly the cue words, in order", same,
                f"{len(ch)} chunks, {len(words)} words", f"{len(exp)} words"),
            chk("captions.no_overlap", "D3", "no two caption chunks on screen at once (a chunk arrives after the last one has gone)", not overlaps,
                f"{len(overlaps)} overlaps; latest arrival {late * 1000:.0f} ms after its first word", "0 overlaps", json.dumps(overlaps)[:200]),
            chk("captions.late", "D3", "a chunk is never later than 0.25 s behind its first word", late <= 0.25, f"{late * 1000:.0f} ms", "<= 250 ms", level="warn")]


def safe_zone_check(frames: list[dict], band: dict) -> dict:
    """Every sampled frame needs a caption box, and it must sit inside the band. A frame with no caption fails: it is not skipped."""
    empty = [f["t"] for f in frames if not f.get("bbox")]
    outside = [f for f in frames if f.get("bbox") and not (f["bbox"][0] >= band["x"][0] and f["bbox"][2] <= band["x"][1]
                                                              and f["bbox"][1] >= band["y"][0] and f["bbox"][3] <= band["y"][1])]
    inside = len(frames) - len(empty) - len(outside)
    return chk("captions.safe_zone", "D3", "a caption box inside the caption band in every sampled frame", bool(frames) and not empty and not outside,
               f"{inside}/{len(frames)} frames inside x{band['x']} y{band['y']}; {len(empty)} with no caption", "all",
               json.dumps({"empty": empty[:6], "outside": [f["bbox"] for f in outside][:4]}))


def contrast_check(frames: list[dict]) -> dict:
    seen = [f for f in frames if f.get("contrast") is not None]
    worst = min((f["contrast"] for f in seen), default=0.0)
    wf = min(seen, key=lambda f: f["contrast"], default=None)
    return chk("captions.contrast", "D3", "caption text (white and brand violet, each at its own luminance) against the 95th-percentile background",
               bool(seen) and len(seen) == len(frames) and worst >= 4.5, f"worst {worst}:1 at t={wf['t'] if wf else None}", ">= 4.5:1")


def font_check(size: int, heights: list[int]) -> dict:
    return chk("captions.font", "D3", "caption font 56 px or more at 1080 wide", int(size) >= 56 and (not heights or max(heights) >= 40),
               f"brand {size} px, tallest one-line text {max(heights, default=0)} px", ">= 56 px")


def overlap_frame_check(visible: list[dict], overlap: list[dict]) -> dict:
    """A frame taken just after a chunk starts to arrive: if the old one is still there the text is about double or has 3+ rows."""
    med = statistics.median([f["text_px"] for f in visible if f.get("text_px")]) if any(f.get("text_px") for f in visible) else 0
    bad = [{"t": f["t"], "rows": f["rows"], "text_px": f["text_px"]} for f in overlap if f["rows"] > 2 or (med and f["text_px"] > 1.7 * med)]
    return chk("captions.no_overlap_frames", "D3", "frames taken as each chunk arrives show one chunk (rows and text size)", not bad and bool(overlap),
               f"{len(overlap) - len(bad)}/{len(overlap)} clean (median text {med:.0f} px)", "all", json.dumps(bad[:4]))


def ocr_phrase_check(reads: list[dict], need: float = 0.85) -> dict:
    """Each chunk read back mid-chunk. A chunk that reads with more than a few extra letters carries text from another chunk (a chunk that was
    never faded out showed as 'thenle.' and 'fixrwhatever'): that fails the check at once, whatever the share."""
    def extra(r):
        return len(squash(r["got"])) - len(squash(r["want"]))
    ok = [r for r in reads if r["score"] >= 0.7]
    stale = [r for r in reads if extra(r) > 1 or r["score"] < 0.5]
    share = len(ok) / len(reads) if reads else 0.0
    bad = stale or [r for r in reads if r["score"] < 0.7]
    return chk("captions.ocr", "D3", "the words on screen mid-chunk are the words of the chunk, and no other chunk's text (OCR of the frames)",
               bool(reads) and share >= need and not stale,
               f"{len(ok)}/{len(reads)} chunks read back at 70% or better; {len(stale)} with stray text", f">= {int(need * 100)}% of chunks, 0 with stray text",
               json.dumps([{"i": r["i"], "want": r["want"], "got": r["got"], "score": round(r["score"], 2)} for r in bad][:4])[:400])


def _pixel_batch(final: Path, times: list[float], region: str, work: Path, name: str) -> list[dict]:
    if not times:
        return []
    px = Path(__file__).with_name("pixels.py")
    tfile = work / f"caption-times-{name}.json"
    tfile.write_text(json.dumps(times))
    r = _run(["uv", "run", "--no-project", "--python", "3.12", "--quiet", "--with", "pillow", "--with", "numpy", "python", str(px),
              "captions", str(final), str(tfile), region], timeout=600)
    if r.returncode != 0:
        raise RuntimeError("pixel check failed: " + (r.stderr or "")[-300:])
    return json.loads(r.stdout)


def _pixels_by_zone(final: Path, times: list[float], q_start: float, work: Path, tag: str) -> list[dict]:
    """Caption frames. While the hook title (0 to 2.7 s) or the ending question card is up only the part of the frame below y 1040
    is read, otherwise the title would be measured as caption."""
    titled = [x for x in times if x < 2.7 or x >= q_start - 0.05]
    plain = [x for x in times if x not in titled]
    frames = _pixel_batch(final, plain, "0,850,1080,1400", work, tag + "-plain") + _pixel_batch(final, titled, "0,1040,1080,1400", work, tag + "-titled")
    return sorted(frames, key=lambda f: f["t"])


def ocr_chunk(final: Path, t: float, titled: bool, work: Path) -> str:
    y0 = 1040 if titled else 850
    png = work / f"cap-ocr-{t:.2f}.png"
    _run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-ss", f"{t:.3f}", "-i", str(final), "-frames:v", "1", "-vf",
          f"crop=1080:{1400 - y0}:0:{y0},scale=iw*1.5:ih*1.5:flags=lanczos,format=gray,negate", str(png)])
    txt = re.sub(r"\s+", " ", _run(["tesseract", str(png), "-", "--psm", "6"]).stdout or "").strip()
    png.unlink(missing_ok=True)
    return txt


def captions(final: Path, cues: list[dict], hyp: list[dict], loud: list[float], *, brand: dict, zones: dict, work: Path,
             script_lines: list[dict], edl: dict, schedule: dict | None = None, vtt_text: str | None = None) -> tuple[list[dict], dict]:
    out = []
    exp = [squash(c["w"]) for c in cues]
    got = [squash(h["w"]) for h in hyp]
    errs = edit_distance(exp, got)
    wer = errs / max(1, len(exp))
    sm = difflib.SequenceMatcher(None, exp, got, autojunk=False)
    diffs = [(tag, [cues[i]["w"] for i in range(i1, i2)], [hyp[j]["w"] for j in range(j1, j2)])
             for tag, i1, i2, j1, j2 in sm.get_opcodes() if tag != "equal"]
    out.append(chk("captions.wer", "D3", "word error rate against an independent re-transcription of the final audio", wer <= 0.02,
                   f"{wer * 100:.2f}% ({errs} of {len(exp)} words)", "<= 2%", json.dumps(diffs)))
    pairs = [(c, h) for c, h in align_cues(cues, hyp) if h is not None]
    offs = [abs(c["s"] - h["s"]) for c, h in pairs]
    med, p95 = (statistics.median(offs) if offs else 9.9), percentile(offs, 0.95)
    out.append(chk("captions.offset", "D3", "caption offset against re-timed words (median, p95)", med <= 0.08 and p95 <= 0.2,
                   f"median {med * 1000:.0f} ms, p95 {p95 * 1000:.0f} ms over {len(offs)} words", "median <= 80 ms, p95 <= 200 ms",
                   "same loudness method as the caption timing: see captions.onset for the independent check"))
    on = onset_check(cues, loud)
    om, op = (statistics.median(on) if on else 9.9), percentile(on, 0.95)
    out.append(chk("captions.onset", "D3", "independent onset check: cue start against the first voiced frame after a pause",
                   bool(on) and om <= 0.08 and op <= 0.2, f"median {om * 1000:.0f} ms, p95 {op * 1000:.0f} ms over {len(on)} onsets",
                   "median <= 80 ms, p95 <= 200 ms"))
    bad_dur = [c for c in cues if c["e"] <= c["s"]]
    bad_order = [b for a, b in zip(cues, cues[1:]) if b["s"] <= a["s"]]
    out.append(chk("captions.cues", "D3", "every cue has positive duration and increasing time", not bad_dur and not bad_order,
                   f"{len(cues)} cues, {len(bad_dur)} zero-length, {len(bad_order)} out of order", "0"))
    last_line = next(l for l in script_lines if l["id"] == edl["words"][-1]["line"])
    last_words = [squash(w) for w in last_line["text"].split() if squash(w)]
    tail = [squash(c["w"]) for c in cues][-len(last_words):]
    out.append(chk("captions.last_sentence", "D3", "last spoken sentence is captioned", tail == last_words, " ".join(tail), " ".join(last_words)))
    out.append(vtt_check(vtt_text, cues))
    out += schedule_checks(schedule, cues)
    # frame measurements: at the middle of each chunk's time on screen (from the schedule), and just after each chunk begins to arrive
    band = zones["adopted"]["caption_band"]
    last_id = edl["words"][-1]["line"]
    q_start = max(3.0, [w for w in edl["words"] if w["line"] == last_id][0]["s"] - 0.1)
    chunks = (schedule or {}).get("chunks") or []
    if chunks:
        vis = [round((c["in_s"] + 0.2 + max(c["out_s"] if c["out_s"] is not None else c["last_e"] + 0.2, c["in_s"] + 0.25)) / 2, 3) for c in chunks]
        arr = [round(c["in_s"] + 0.16, 3) for c in chunks[1:]]
    else:                                                    # no schedule: the schedule check already fails; sample by cue so the rest still reports
        seen_k, vis = {}, []
        for c in cues:
            seen_k.setdefault(int(c["s"]), c)
        vis, arr = [round((c["s"] + c["e"]) / 2, 3) for c in seen_k.values()], []
    frames = _pixels_by_zone(final, vis, q_start, work, "vis")
    arrival = _pixels_by_zone(final, arr, q_start, work, "arr")
    out.append(safe_zone_check(frames, band))
    rows = max((f["rows"] for f in frames), default=0)
    out.append(chk("captions.lines", "D3", "at most two displayed lines", 0 < rows <= 2, f"max {rows} rows", "<= 2"))
    out.append(contrast_check(frames))
    out.append(overlap_frame_check(frames, arrival))
    size = brand["type"]["caption"].get("size_px") or brand["type"]["caption"].get("size") or 0
    out.append(font_check(size, [f["bbox"][3] - f["bbox"][1] for f in frames if f.get("bbox") and f["rows"] == 1]))
    reads = []
    for c, t in zip(chunks, vis):
        got_t = ocr_chunk(final, t, t < 2.7 or t >= q_start - 0.05, work)
        reads.append({"i": c["i"], "want": c["text"], "got": got_t, "score": _fuzzy(got_t, c["text"])})
    if chunks:
        out.append(ocr_phrase_check(reads))
    return out, {"frames": frames, "arrival_frames": arrival, "ocr_reads": reads}


# ---- text on screen: hook, day label, ending ---------------------------------------------------
def ocr_frame(video: Path, t: float, region: tuple[int, int, int, int], work: Path) -> str:
    x0, y0, x1, y1 = region
    png = work / f"ocr-{t:.2f}-{y0}.png"
    _run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-ss", f"{t:.3f}", "-i", str(video), "-frames:v", "1",
          "-vf", f"crop={x1 - x0}:{y1 - y0}:{x0}:{y0}", str(png)])
    r = _run(["tesseract", str(png), "-", "--psm", "6"])
    return re.sub(r"\s+", " ", r.stdout or "").strip()


def _fuzzy(text: str, want: str) -> float:
    a = " ".join(squash(w) for w in text.split())
    b = " ".join(squash(w) for w in want.split())
    return difflib.SequenceMatcher(None, a, b).ratio()


DAY_BOX = (80, 285, 380, 365)
BEGGING = re.compile(r"\b(follow(?: us| me| along)?|subscribe|link in (?:my )?bio|like (?:and|&) (?:share|follow|subscribe)|smash|hit the bell|turn on notifications|"
                     r"share this|comment below|tap the link|swipe up)\b", re.I)


def day_label_match(text: str, day: int) -> tuple[bool, bool]:
    """(strict, loose). Strict: the pill reads exactly 'DAY 01'. Loose: 'DAY' and the day number appear in some form."""
    t = re.sub(r"\s+", " ", text.upper()).strip()
    strict = t == f"DAY {day:02d}"
    loose = bool(re.search(rf"DAY\s*[:.]?\s*0*{day}\b", t)) or (("DAY" in t) and (f"{day:02d}" in t))
    return strict, loose


def read_day_label(final: Path, day: int, work: Path, times: tuple[float, ...] = (2.0, 2.5, 3.0, 1.5)) -> tuple[list[str], bool, bool]:
    """OCR of the day-label pill at `times` (seconds). The daily cut shows the label from frame 0; an edit recipe (R5) that
    brings it in after the hook passes later times."""
    reads, strict, loose = [], False, False
    # The pill sits on busy footage and its day number is brand violet, so a plain grey read can turn the 0 into a 6 on one background
    # and read right on another. The strict match stays exact: only the preprocessing varies (grey, negated, then violet-lifted
    # binarised, whose threshold keeps the violet digit and drops the grey footage text behind the pill).
    for t in times:
        for neg in (False, True, 2):
            png = work / f"label-{t:.2f}-{int(neg)}.png"
            x0, y0, x1, y1 = DAY_BOX
            tail = ",negate" if neg is True else (",lut=y='if(gt(val,60),0,255)'" if neg == 2 else "")
            _run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-ss", f"{t:.3f}", "-i", str(final), "-frames:v", "1", "-vf",
                  f"crop={x1 - x0}:{y1 - y0}:{x0}:{y0},scale=iw*4:ih*4:flags=lanczos,format=gray" + tail, str(png)])
            txt = re.sub(r"\s+", " ", _run(["tesseract", str(png), "-", "--psm", "7", "-c", "tessedit_char_whitelist=DAY0123456789 "]).stdout or "").strip()
            reads.append(txt)
            s, l = day_label_match(txt, day)
            strict, loose = strict or s, loose or l
            if strict:
                return reads, True, True
    return reads, strict, loose


def frame_stdev(video: Path, t: float) -> float:
    r = subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-ss", f"{t:.3f}", "-i", str(video), "-frames:v", "1", "-vf", "scale=54:96:flags=area,format=gray",
                        "-f", "rawvideo", "-"], env=envsafe.tool_env(), capture_output=True, timeout=120)
    return statistics.pstdev(list(r.stdout)) if len(r.stdout) > 100 else 0.0


def first_frame_checks(final: Path, work: Path, ask=None, local: bool = False) -> list[dict]:
    """D4: the first frame shows a face or a real object, not an empty card. The pixel check proves it is not blank; Jev judges what it shows.
    When Jev cannot be reached, or the pack is local-only (real phone footage: no frame leaves this Mac), the judgment goes to a
    person (level human): it is never a silent pass."""
    from cut import jev
    sd = frame_stdev(final, 0.1)
    out = [chk("hook.first_frame_content", "D4", "first frame is not blank (pixel spread)", sd >= 8.0, round(sd, 1), ">= 8")]
    if local or jev.local_only():
        why = "not asked: local-only pack, no frame left this Mac"
        out.append(chk("hook.first_frame", "D4", "first frame shows a face or a real object", False, why, "a person looks at the first frame", level="human"))
        out.append(chk("rules.ai_person", "D6", "rule 7: no AI avatar or AI-generated person on screen", False, why, "a person looks at the cut", level="human"))
        return out
    png = work / "first-frame.png"
    _run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-ss", "0.1", "-i", str(final), "-frames:v", "1", str(png)])
    try:
        prepared = jev.prep_image(png, work / "first-frame-jev.png")
        doc = (ask or jev.ask)({"video": "first frame of a vertical social video", "image": "first_frame"},
                               {"subject": jev.yes_no("Does this picture show a real subject: a human face, a person, a physical object or a real screen recording "
                                                      "of software working? Answer no when it is only text or shapes on a flat background."),
                                "ai_person": jev.yes_no("Does this picture show a person or face that looks AI-generated, or an avatar or cartoon presenter?")},
                               {"first_frame": prepared}, step="qc.first_frame")
        p_sub, p_ai = jev.probability(doc, "subject"), jev.probability(doc, "ai_person")
        out.append(chk("hook.first_frame", "D4", "first frame shows a face or a real object (Jev image judgment)", p_sub >= 0.5, f"p={p_sub:.2f}", ">= 0.5"))
        out.append(chk("rules.ai_person", "D6", "rule 7: no AI avatar or AI-generated person on screen (Jev image judgment)", p_ai < 0.5, f"p={p_ai:.2f}", "< 0.5"))
    except Exception as exc:  # noqa: BLE001 - Jev down: hand it to a person instead of passing
        why = f"Jev unavailable ({type(exc).__name__}: {str(exc)[:80]})"
        out.append(chk("hook.first_frame", "D4", "first frame shows a face or a real object", False, why, "a person looks at the first frame", level="human"))
        out.append(chk("rules.ai_person", "D6", "rule 7: no AI avatar or AI-generated person on screen", False, why, "a person looks at the cut", level="human"))
    return out


def no_begging_check(parts: dict[str, str]) -> dict:
    hits = {k: m.group(0) for k, t in parts.items() if (m := BEGGING.search(t))}
    return chk("ending.no_begging", "D4", "no follow, subscribe or like request in the speech, the hook, the question or the last frame", not hits,
               json.dumps(hits) if hits else "clean", "none")


def hook_and_ending(final: Path, *, hook: str, day: int, question: str, first_word_s: float, last_word_e: float, dur: float,
                    work: Path, brand: dict, spoken: str = "", ask=None, local: bool = False) -> list[dict]:
    v = brand["video"]
    out = []
    hook_clean = hook.replace("*", "")
    n = len(hook_clean.split())
    out.append(chk("hook.words", "D4", "on-screen hook of 7 words or fewer", n <= 7, n, "<= 7"))
    ts = [v["hook_visible_by_s"] + 0.05, 1.0, v["hook_visible_until_s"]]
    reads = {t: ocr_frame(final, t, (60, 420, 1020, 1060), work) for t in ts}
    sc = {t: _fuzzy(reads[t], hook_clean) for t in ts}
    out.append(chk("hook.visible", "D4", "hook on screen at 0.5 s and still at 1.5 s (OCR of the frames)", all(s >= 0.7 for s in sc.values()),
                   {str(k): round(s, 2) for k, s in sc.items()}, "match >= 0.70", json.dumps(reads)[:300]))
    out.append(chk("hook.first_word", "D4", "first spoken word by 0.4 s", first_word_s <= 0.4, round(first_word_s, 3), "<= 0.4 s"))
    reads_lab, strict, loose = read_day_label(final, day, work)
    out.append(chk("hook.day_label", "D4", "day label reads exactly DAY %02d (OCR, digits only)" % day, strict, " | ".join(reads_lab[:4]), f"DAY {day:02d}"))
    if not strict:
        out.append(chk("hook.day_label_loose", "D4", "the strict day-label read failed: look at the frame", False,
                       "a loose read finds the label" if loose else "no read finds the label", f"DAY {day:02d}", level="warn"))
    out += first_frame_checks(final, work, ask, local=local)
    end = ocr_frame(final, max(0.0, dur - 0.15), (60, 380, 1020, 1000), work)
    out.append(chk("ending.question", "D4", "the video ends on a real question (OCR of the last frame)", _fuzzy(end, question) >= 0.7 and question.endswith("?"),
                   end, question))
    out.append(no_begging_check({"speech": spoken, "hook": hook, "question": question, "last frame": end}))
    return out


# ---- audio -------------------------------------------------------------------------------------
def audio(m: dict) -> list[dict]:
    i, tp = m["integrated_lufs"], m["true_peak_dbtp"]
    return [chk("audio.loudness", "D5", "integrated loudness -14 LUFS +/- 1", i is not None and abs(i + 14.0) <= 1.0, f"{i} LUFS", "-14 +/- 1"),
            chk("audio.true_peak", "D5", "true peak -1 dBTP or lower", tp is not None and tp <= -1.0, f"{tp} dBTP", "<= -1.0"),
            chk("audio.lra", "D5", "loudness range reported", m.get("lra_lu") is not None, m.get("lra_lu"), "reported", level="info")]


# ---- truth: the quiet-word check ---------------------------------------------------------------
def voiced_window(loud: list[float], s: float, e: float, floor_db: float, hop: float = 0.01) -> float:
    a, b = max(0, int(s / hop)), min(len(loud), max(int(s / hop) + 1, int(e / hop) + 1))
    return max(loud[a:b], default=-120.0) - floor_db


def quiet_words(cues: list[dict], hyp: list[dict], loud: list[float], *, decisions: list[dict] | None = None) -> dict:
    """Every caption word (script spelling) must be heard in the final audio. A word is LOST when no re-transcribed word
    matches it and the audio under its cue is silent; it is MISHEARD when the sound is there but the transcript differs.
    A lost negation is a hard failure; any other lost word needs an editor decision."""
    voiced = [v for v in loud if v > -60.0]
    ref = percentile(voiced, 0.99) if voiced else -20.0
    pairs = align_cues(cues, hyp)
    lost, misheard = [], []
    for c, h in pairs:
        if h is not None:
            continue
        under = voiced_window(loud, c["s"], c["e"] - 0.02, ref)        # dB relative to the loud end of the speech
        item = {"word": c["w"], "s": c["s"], "e": c["e"], "relative_db": round(under, 1), "negation": squash(c["w"]) in NEGATIONS}
        (misheard if under > -34.0 else lost).append(item)
    decided = {(d["word"], round(d["s"], 2)) for d in (decisions or []) if d.get("decision")}
    unresolved = [x for x in lost if (x["word"], round(x["s"], 2)) not in decided]
    negs = [x for x in lost + misheard if x["negation"] and x in lost]
    return {"lost": lost, "misheard": misheard, "lost_negations": negs, "unresolved": unresolved, "speech_ref_db": round(ref, 1)}


def removed_words_problems(edl: dict, takes: dict[str, dict]) -> tuple[list[dict], int]:
    """Every word the speaker said inside a picked take is either on screen or recorded as removed with a classification.
    Returns (problems, words examined). A negation that left the cut, a content word with no editor decision and a word that is
    simply missing from the record are all problems."""
    kept = {(w["take"], round(w["src_s"], 3)) for w in edl["words"]}
    recorded = {}
    for r in edl.get("removed", []):
        for w in r.get("words", []):
            recorded[(r["take"], round(w["s"], 3))] = w
    problems, n = [], 0
    for tid in edl.get("picked_takes", {}):
        take = takes.get(tid)
        if take is None:
            problems.append({"take": tid, "why": "take is not in inputs.json"})
            continue
        for w in take["words"]:
            n += 1
            key = (tid, round(w["s"], 3))
            if key in kept:
                continue
            rec = recorded.get(key)
            if rec is None:
                problems.append({"take": tid, "word": w["w"], "s": w["s"], "why": "spoken, not on screen and not recorded as removed"})
            elif rec.get("kind") == "negation" or squash(w["w"]) in NEGATIONS:
                problems.append({"take": tid, "word": w["w"], "s": w["s"], "why": "a negation left the cut"})
            elif rec.get("kind") == "content" and not rec.get("decision"):
                problems.append({"take": tid, "word": w["w"], "s": w["s"], "why": "a content word left the cut with no editor decision"})
    return problems, n


def truth(cues, hyp, loud, *, decisions=None, edl: dict | None = None, takes: dict | None = None) -> tuple[list[dict], dict]:
    q = quiet_words(cues, hyp, loud, decisions=decisions)
    out = [chk("truth.negation", "D6", "no negation lost from the speech (quiet-word check)", not q["lost_negations"],
               f"{len(q['lost_negations'])} lost", "0", json.dumps(q["lost_negations"])),
           chk("truth.quiet_words", "D6", "every caption word is audible; every lost content word has an editor decision", not q["unresolved"],
               f"{len(q['lost'])} lost, {len(q['misheard'])} misheard by the transcript only", "0 unresolved", json.dumps(q["unresolved"]))]
    if edl is not None and takes is not None:
        probs, n = removed_words_problems(edl, takes)
        out.append(chk("truth.removed_words", "D6", "every spoken word that is not on screen is recorded; none is a negation or an undecided content word",
                       not probs, f"{n} spoken words examined, {len(probs)} problems", "0", json.dumps(probs[:4])[:400]))
        q["removed_problems"] = probs
    return out, q


# ---- rules 1 to 9 ------------------------------------------------------------------------------
_PUBLISH_IMPORT = re.compile(r"^\s*(?:import|from)\s+(requests|httpx|aiohttp|smtplib|ftplib|socket|http\.client|urllib\.request|urllib3|websockets)\b", re.M)
_PUBLISH_HOST = re.compile("|".join(["api[.]anth" + "ropic[.]com", "api[.]open" + "ai[.]com", "graph[.]insta" + "gram", "open[.]tik" + "tokapis", "slack[.]com/api",
                                     "graph[.]face" + "book", "upload[.]twi" + "tter", "googleapis[.]com/upload/youtube"]))


def publish_scan(code_root: Path) -> dict:
    """Rule 1, by evidence: no module under cut/ or qc/ (tests excluded) imports a network client or names a posting or billed-model host."""
    hits, n = [], 0
    for sub in ("cut", "qc"):
        for p in sorted((code_root / sub).glob("*.py")):
            n += 1
            txt = p.read_text(encoding="utf-8", errors="replace")
            for m in _PUBLISH_IMPORT.finditer(txt):
                hits.append(f"{sub}/{p.name}: imports {m.group(1)}")
            for m in _PUBLISH_HOST.finditer(txt):
                hits.append(f"{sub}/{p.name}: names host {m.group(0)}")
    return {"files": n, "hits": hits}


def rules(texts: list[tuple[str, str]], *, brand_path: Path, claims_path: Path, frame_findings: list[str], frames_checked: int,
          sensitive: dict, rights: dict, ai_generated: bool, rehearsal: bool, postable: bool, consent: str | None, script: dict,
          code_root: Path, ai_person: dict | None = None) -> tuple[list[dict], list[dict]]:
    """(checks, the nine rules with status). Each rule rests on a check that can fail: regex over every text the viewer reads or hears,
    OCR over rendered frames, a static scan of the pipeline code, a Jev judgment of the first frame. A rule that only a person can judge
    on real footage (4, 5, 9) is a level `human` item, never a pass."""
    sys.path.insert(0, str(engine_root() / "06-templates" / "motion" / "_tools"))
    import hg7
    pol = hg7.load_policy(str(brand_path), str(claims_path))
    found = []
    for where, t in texts:
        found += hg7.scan_text(t, pol, where)
    price_hits = [f for f in found + frame_findings if "price" in f]
    name_hits = [f for f in found + frame_findings if "name" in f]
    promise = [f for f in found + frame_findings if "banned" in f]
    ocr_missing = any(f.startswith("ocr") for f in frame_findings)
    scan = publish_scan(code_root)
    lines = script.get("lines", [])
    traced = [l["id"] for l in lines if l.get("evidence_ref")]
    out = [chk("rules.publish_scan", "D6", "rule 1: no module in cut/ or qc/ imports a network client or names a posting host", not scan["hits"] and scan["files"] > 0,
               f"{scan['files']} files scanned, {len(scan['hits'])} hits", "0", json.dumps(scan["hits"][:4])),
           chk("rules.promise", "D6", "rule 2: no promise or banned phrase", not promise and not ocr_missing, f"{len(promise)} hits", "0", json.dumps(promise)[:300]),
           chk("rules.price", "D6", "rule 3: no price shown", not price_hits and not ocr_missing, f"{len(price_hits)} hits", "0", json.dumps(price_hits)[:300]),
           chk("rules.name", "D6", "rule 6: no withheld product name", not name_hits and not ocr_missing, f"{len(name_hits)} hits", "0", json.dumps(name_hits)[:300])]
    out.append(chk("rules.other_business", "D6", "rule 4: Alex's other business never appears (name gate over text and frames; a person checks phone footage)",
                   rehearsal and not name_hits, "rehearsal: no person, no such name in text or frames" if rehearsal else "real footage: a person checks",
                   "no such name", level="required" if rehearsal else "human"))
    out.append(chk("rules.consent", "D6", "rule 5: no client or tester material without written permission",
                   rehearsal or (postable and bool(consent) and consent != "consent not recorded"),
                   "rehearsal footage holds no person" if rehearsal else (f"consent: {consent}" if postable else "consent not recorded"),
                   "written permission on the ticket", level="required" if rehearsal else "human"))
    out.append(chk("rules.staged", "D6", "rule 9: nothing staged, nothing out of order",
                   rehearsal and not postable, f"a rehearsal is staged by design and is marked not postable; {len(traced)}/{len(lines)} script lines carry an evidence_ref"
                   if rehearsal else f"{len(traced)}/{len(lines)} script lines carry an evidence_ref; a person checks the day log",
                   "not postable" if rehearsal else "day log traced by a person", level="required" if rehearsal else "human"))
    ai_status = ("pass_internal_only" if ai_generated else "pass") if (ai_person is None or ai_person["pass"]) else ("needs_person" if ai_person["level"] == "human" else "fail")
    table = [
        {"n": 1, "rule": "A person reviews and posts. Agents never publish.", "status": "pass" if not scan["hits"] else "fail",
         "how": f"static scan of {scan['files']} pipeline modules for network clients and posting hosts; the pack ends at a handoff request"},
        {"n": 2, "rule": "No revenue, ranking or result promises", "status": "fail" if promise else "pass",
         "how": f"regex over spoken text, hook, question and {frames_checked} OCR'd frames", "hits": promise},
        {"n": 3, "rule": "No prices on screen until approved", "status": "fail" if price_hits else "pass", "how": "price patterns over text and OCR'd frames", "hits": price_hits},
        {"n": 4, "rule": "Alex's other business never appears", "status": "fail" if name_hits else ("pass" if rehearsal else "needs_person"),
         "how": "name gate over text and frames; a person checks phone footage", "human": not rehearsal},
        {"n": 5, "rule": "No client or tester material without written permission", "status": "pass" if rehearsal else ("pass" if postable else "needs_person"),
         "how": "rehearsal footage holds no person and no client; phone footage needs consent on the ticket", "human": not rehearsal},
        {"n": 6, "rule": "No product name until it is picked", "status": "fail" if name_hits else "pass", "how": "withheld-name gate over text and OCR'd frames", "hits": name_hits},
        {"n": 7, "rule": "No AI avatars and no AI-generated people", "status": ai_status,
         "how": ("Jev image judgment of the first frame" + ("; the rehearsal voice is synthetic, so the pack is internal only and not postable" if ai_generated else ""))},
        {"n": 8, "rule": "Blur or cut anything sensitive on screen", "status": "pass" if sensitive["unmasked_hits"] == 0 else "fail",
         "how": f"{sensitive['frames']} frames at 2 fps: OCR plus patterns plus Jev image check; {sensitive['unmasked_hits']} unmasked hits"},
        {"n": 9, "rule": "Nothing staged, nothing out of order", "status": "internal_rehearsal" if rehearsal else "needs_person",
         "how": "a rehearsal is staged by design and is never postable; real footage needs the day log check by a person", "human": not rehearsal},
    ]
    return out, table


def sensitive(s: dict, *, video_sha: str, duration: float, tick: dict | None = None) -> list[dict]:
    """The scan must have looked at this exact file, at every sampled frame, with OCR and Jev, plus the excerpts the pack carries.
    The tick is verified through the gate ledger (see qc/tick.py); without that proof it stays a human item."""
    need = max(1, int(duration * 2) - 2)
    ex = s.get("excerpts")
    out = [chk("sensitive.hits", "D6", "sensitive scan: zero unmasked hits", s["unmasked_hits"] == 0,
               f"{s['unmasked_hits']} unmasked, {s['masked_hits']} masked over {s['frames']} frames ({s['ocr_frames']} OCR'd, {s['jev_frames']} Jev-checked)", "0"),
           chk("sensitive.file", "D6", "the scan read this exact file (SHA-256)", s.get("video_sha256") == video_sha,
               str(s.get("video_sha256"))[:12], video_sha[:12]),
           chk("sensitive.coverage", "D6", "every sampled frame was read by OCR (a failed read is a gap, not a pass)",
               s["frames"] >= need and s["ocr_frames"] == s["frames"], f"{s['ocr_frames']} of {s['frames']} frames OCR'd; at least {need} needed", "all frames"),
           chk("sensitive.jev", "D6", "Jev image check ran on every frame it was asked to", bool(s["jev_ok"]) and s["jev_frames"] >= s.get("jev_expected", 0),
               f"{s['jev_frames']} of {s.get('jev_expected', '?')} frames; {s.get('jev_note', '')}"[:120], "ran on all")]
    if ex is None:
        out.append(chk("sensitive.excerpts", "D6", "the original-footage excerpts in the pack were scanned and masked like the final", False,
                       "the pack has no excerpt record", "scanned"))
    else:
        out.append(chk("sensitive.excerpts", "D6", "the original-footage excerpts in the pack were scanned (full size, OCR and Jev) with no residual hit",
                       ex.get("residual_hits", 1) == 0 and ex.get("ocr_frames") == ex.get("frames") and bool(ex.get("jev_ok"))
                       and ex.get("jev_frames", 0) >= ex.get("jev_expected", 1),
                       f"{ex.get('residual_hits')} residual hits over {ex.get('frames')} frames ({ex.get('ocr_frames')} OCR'd, {ex.get('jev_frames')} Jev)", "0 residual, full coverage"))
    ok = bool(tick and tick.get("ok"))
    out.append(chk("sensitive.human_tick", "D6", "person ticked 'I looked for anything private' (verified through the gate ledger)", ok,
                   f"approved by {tick['approver']} ({tick['digest'][:12]})" if ok else "pending: " + ((tick or {}).get("reasons") or ["no ledger given"])[0][:100],
                   "approval in the gate ledger for this exact video", "HUMAN: a person replies on the Slack card; a file cannot tick it", level="human"))
    return out


def summarize(checks: list[dict]) -> dict:
    req = [c for c in checks if c["level"] == "required"]
    return {"passed": all(c["pass"] for c in req), "required": len(req), "required_passed": sum(c["pass"] for c in req),
            "warnings": [c["id"] for c in checks if c["level"] == "warn" and not c["pass"]],
            "needs_person": [c["id"] for c in checks if c["level"] == "human" and not c["pass"]]}
