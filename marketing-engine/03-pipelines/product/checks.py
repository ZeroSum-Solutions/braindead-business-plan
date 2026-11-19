"""QC of the product film outputs. Every check measures the shipped file, not the plan.

A check is {id, rubric, name, pass, value, limit, detail}. Rubric ids: E1 film, E2 claims, E3 fidelity, E4 b-roll.
"""
from __future__ import annotations

import json
import re
import shutil
import tempfile
from pathlib import Path

from _lib.paths import engine_root

from . import plan, procs

ASPECT_SIZE = {"16x9": (1920, 1080), "9x16": (1080, 1920), "1x1": (1080, 1080)}
DURATION_RANGE = {"16x9": (45.0, 75.0), "9x16": (15.0, 30.0), "1x1": (15.0, 30.0)}
LUFS_TARGET, LUFS_TOL, TP_MAX = -14.0, 1.0, -1.0
# 9:16 adopted safe zone (05-brand/safe-zones.json "adopted"): rows of (y0, y1, x0, x1) where content may sit.
BANDS_9X16 = [(288, 840, 120, 888), (840, 1248, 120, 780)]
TITLE_SAFE = {"16x9": (96, 54), "1x1": (54, 54)}   # 90 percent title-safe: x inset, y inset


def chk(cid: str, rubric: str, name: str, ok: bool, value=None, limit=None, detail: str = "") -> dict:
    return {"id": cid, "rubric": rubric, "name": name, "pass": bool(ok), "value": value, "limit": limit, "detail": detail}


def probe(path: Path) -> dict:
    p = procs.run(["ffprobe", "-v", "error", "-show_streams", "-show_format", "-of", "json", str(path)], timeout=120)
    return json.loads(p.stdout or "{}")


# ---- container ---------------------------------------------------------------------------------
def container_checks(aspect: str, info: dict, *, proxy: dict | None = None, proxy_size: int | None = None) -> list[dict]:
    """The container checks as a pure function of an ffprobe document (so tests can feed a doctored one)."""
    w, h = ASPECT_SIZE[aspect]
    lo, hi = DURATION_RANGE[aspect]
    v = next((s for s in info.get("streams", []) if s["codec_type"] == "video"), {})
    a = next((s for s in info.get("streams", []) if s["codec_type"] == "audio"), {})
    dur = float(info.get("format", {}).get("duration", 0) or 0)
    bitrate = int(v.get("bit_rate") or 0)
    if not bitrate and dur:
        bitrate = int(float(info.get("format", {}).get("size", 0)) * 8 / dur - int(a.get("bit_rate") or 0))
    tags = json.dumps(info.get("format", {}).get("tags", {})).lower() + json.dumps(v.get("tags", {})).lower()
    out = [
        chk(f"{aspect}.size", "E1", f"{w}x{h}, square pixels", (v.get("width"), v.get("height")) == (w, h) and v.get("sample_aspect_ratio", "1:1") in ("1:1", "0:1"),
            f"{v.get('width')}x{v.get('height')}", f"{w}x{h}"),
        chk(f"{aspect}.codec", "E1", "H.264 High, yuv420p", v.get("codec_name") == "h264" and v.get("pix_fmt") == "yuv420p" and v.get("profile") == "High",
            f"{v.get('codec_name')} {v.get('profile')} {v.get('pix_fmt')}", "h264 High yuv420p"),
        chk(f"{aspect}.fps", "E1", "constant 30 fps", v.get("r_frame_rate") == "30/1" and v.get("avg_frame_rate") == "30/1",
            f"r={v.get('r_frame_rate')} avg={v.get('avg_frame_rate')}", "30/1"),
        chk(f"{aspect}.audio", "E1", "AAC 48 kHz, one audio stream", a.get("codec_name") == "aac" and a.get("sample_rate") == "48000"
            and sum(1 for s in info.get("streams", []) if s["codec_type"] == "audio") == 1,
            f"{a.get('codec_name')} {a.get('sample_rate')} Hz {a.get('channels')} ch", "aac 48000"),
        chk(f"{aspect}.duration", "E1", "duration in range", lo <= dur <= hi, round(dur, 2), f"{lo:g}-{hi:g} s"),
        chk(f"{aspect}.bitrate", "E1", "video 8-12 Mbps", 8e6 <= bitrate <= 12e6, bitrate, "8-12 Mbps"),
        chk(f"{aspect}.watermark", "E1", "no foreign encoder or watermark tag", not re.search(r"watermark|capcut|inshot|kinemaster", tags),
            "clean" if not re.search(r"watermark|capcut|inshot|kinemaster", tags) else tags[:80], "none"),
    ]
    if proxy is not None:
        pv = next((s for s in proxy.get("streams", []) if s["codec_type"] == "video"), {})
        out.append(chk(f"{aspect}.proxy", "E1", "proxy 4 MB or less, 480 wide", (proxy_size or 10**9) <= 4_000_000 and pv.get("width") == 480,
                       f"{proxy_size} bytes, {pv.get('width')}x{pv.get('height')}", "4000000 bytes, 480 wide"))
    return out


# ---- loudness ----------------------------------------------------------------------------------
def parse_ebur128(log: str) -> dict:
    i = re.findall(r"I:\s+(-?[\d.]+) LUFS", log)
    tp = re.findall(r"Peak:\s+(-?[\d.]+|-inf) dBFS", log)
    return {"integrated": float(i[-1]) if i else None, "true_peak": float(tp[-1]) if tp and tp[-1] != "-inf" else None}


def measure_loudness(path: Path) -> dict:
    p = procs.run(["ffmpeg", "-nostdin", "-hide_banner", "-i", str(path), "-vn", "-af", "ebur128=peak=true", "-f", "null", "-"], timeout=300)
    return parse_ebur128(p.stderr)


def loudness_checks(aspect: str, m: dict) -> list[dict]:
    i, tp = m.get("integrated"), m.get("true_peak")
    return [chk(f"{aspect}.lufs", "E1", "integrated loudness -14 LUFS, 1 LU tolerance", i is not None and abs(i - LUFS_TARGET) <= LUFS_TOL, i, f"{LUFS_TARGET:g} +/- {LUFS_TOL:g}"),
            chk(f"{aspect}.truepeak", "E1", "true peak -1 dBTP or lower", tp is not None and tp <= TP_MAX, tp, f"<= {TP_MAX:g} dBTP")]


# ---- frames ------------------------------------------------------------------------------------
def frame_png(video: Path, t: float, dest: Path) -> Path:
    dest.parent.mkdir(parents=True, exist_ok=True)
    procs.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-ss", f"{t:.3f}", "-i", str(video), "-frames:v", "1", str(dest)], timeout=120)
    return dest


def ocr(png: Path) -> str:
    p = procs.run(["tesseract", str(png), "-", "--psm", "11"], timeout=120)
    return re.sub(r"\s+", " ", p.stdout or "").strip()


def scene_times(doc_scenes: list[dict]) -> list[tuple[str, float]]:
    """One sample time per scene, inside the scene, after its arrivals and before its exit."""
    t, out = 0.0, []
    for s in doc_scenes:
        d = float(s["dur"])
        out.append((s["id"], round(t + max(d - 1.0, d * 0.75) if d > 4 else t + d * 0.6, 3)))
        t += d
    return out


def label_check(aspect: str, video: Path, scenes: list[dict], work: Path) -> dict:
    """OCR of sampled frames (one per scene) must read 'simplified' in every one: the label is on screen all the time."""
    misses, reads = [], 0
    for sid, t in scene_times(scenes):
        txt = ocr(frame_png(video, t, work / f"label-{aspect}-{sid}.png"))
        reads += 1
        if "simplified" not in txt.lower():
            misses.append(sid)
    return chk(f"{aspect}.label", "E1", "on-screen label 'simplified' in every scene", not misses and reads > 0,
               f"{reads - len(misses)} of {reads} scene frames read it", "all", "missing in " + ", ".join(misses) if misses else "")


def gray_frame(video: Path, t: float, w: int, h: int) -> bytes:
    p = procs.run_bytes(["ffmpeg", "-nostdin", "-v", "error", "-ss", f"{t:.3f}", "-i", str(video), "-frames:v", "1", "-vf", "format=gray", "-f", "rawvideo", "-"], timeout=120)
    return p


def region_max(buf: bytes, w: int, x0: int, y0: int, x1: int, y1: int) -> int:
    best = 0
    for y in range(y0, y1):
        row = buf[y * w + x0: y * w + x1]
        if row:
            m = max(row)
            if m > best:
                best = m
    return best


def forbidden_rects(aspect: str) -> list[tuple[int, int, int, int]]:
    """Rects (x0, y0, x1, y1) where no content may be, as the complement of the allowed area."""
    w, h = ASPECT_SIZE[aspect]
    if aspect == "9x16":
        return [(0, 0, w, 288), (0, 1249, w, h), (0, 288, 120, 1249), (889, 288, w, 840), (781, 840, w, 1249)]
    xi, yi = TITLE_SAFE[aspect]
    return [(0, 0, w, yi), (0, h - yi, w, h), (0, yi, xi, h - yi), (w - xi, yi, w, h - yi)]


def parse_tsv_words(tsv: str, min_conf: float = 55.0) -> list[dict]:
    """Words from tesseract's TSV output: {text, x0, y0, x1, y1, conf}. Low-confidence noise and one-character reads are dropped."""
    out = []
    for ln in tsv.splitlines()[1:]:
        c = ln.split("\t")
        if len(c) < 12:
            continue
        try:
            conf, x, y, w, h = float(c[10]), int(c[6]), int(c[7]), int(c[8]), int(c[9])
        except ValueError:
            continue
        txt = c[11].strip()
        if conf >= min_conf and len(re.sub(r"\W", "", txt)) >= 3:
            out.append({"text": txt, "x0": x, "y0": y, "x1": x + w, "y1": y + h, "conf": conf})
    return out


def ocr_words(png: Path) -> list[dict]:
    p = procs.run(["tesseract", str(png), "-", "--psm", "11", "tsv"], timeout=120)
    return parse_tsv_words(p.stdout or "")


def box_violations(words: list[dict], rects: list[tuple[int, int, int, int]]) -> list[str]:
    """Words whose box touches a forbidden rect (x0, y0, x1, y1)."""
    bad = []
    for wd in words:
        for r in rects:
            if wd["x0"] < r[2] and wd["x1"] > r[0] and wd["y0"] < r[3] and wd["y1"] > r[1]:
                bad.append(f"{wd['text']}@({wd['x0']},{wd['y0']})")
                break
    return bad


def hook_sample_times(start: float, dur: float) -> list[float]:
    """Moments of a hook scene that include its animation boundaries: just after entry, mid-entry, settled, just before exit."""
    return [round(start + x, 3) for x in (0.45, 0.9, dur * 0.6, max(dur - 0.3, dur * 0.8))]


def hook_geometry(aspect: str, video: Path, scene: dict, work: Path) -> tuple[list[str], int]:
    """OCR box geometry of the hook caption (the footage is full-bleed, so brightness cannot tell caption from picture).
    Returns (violations, samples that read at least two words)."""
    rects = forbidden_rects(aspect)
    bad, read = [], 0
    for i, t in enumerate(hook_sample_times(float(scene["start"]), float(scene["dur"]))):
        words = ocr_words(frame_png(video, t, work / f"hook-{aspect}-{scene['id']}-{i}.png"))
        if len(words) >= 2:
            read += 1
        bad += [f"{scene['id']}@{t:g}s {b}" for b in box_violations(words, rects)]
    return bad, read


def safe_zone_check(aspect: str, video: Path, scenes: list[dict], *, threshold: int = 46, work: Path | None = None) -> dict:
    """No visible content outside the safe area. Product scenes: brightness above the card rule, sampled once per scene.
    Hook scenes (full-bleed footage): the caption's OCR word boxes at four moments including the animation boundaries."""
    w, h = ASPECT_SIZE[aspect]
    rects = forbidden_rects(aspect)
    bad = []
    n = 0
    work = work or Path(tempfile.mkdtemp(prefix="product-safe-"))
    for s, (sid, t) in zip(scenes, scene_times(scenes)):
        if s["kind"] == "hook":
            hb, read = hook_geometry(aspect, video, s, work)
            n += 1
            if hb or read == 0:
                bad.append(f"{sid}: " + ("caption not read at any sample" if read == 0 and not hb else "; ".join(hb[:3])))
            continue
        buf = gray_frame(video, t, w, h)
        n += 1
        for r in rects:
            if region_max(buf, w, *r) > threshold:
                bad.append(f"{sid}@{r}")
                break
    name = "content inside the 9:16 adopted bands" if aspect == "9x16" else "content inside the 90 percent title-safe area"
    return chk(f"{aspect}.safezone", "E1", name, not bad and n > 0, f"{n - len(bad)} of {n} frames clean", "no content outside the bands", "; ".join(bad[:4]))


# ---- v2 frame identity -------------------------------------------------------------------------
def framemd5(video: Path, start_frame: int, end_frame: int) -> list[str]:
    """md5 of each decoded video frame in [start_frame, end_frame)."""
    p = procs.run(["ffmpeg", "-nostdin", "-v", "error", "-i", str(video), "-map", "0:v:0", "-vf",
                   f"select='between(n,{start_frame},{end_frame - 1})',setpts=N/FRAME_RATE/TB", "-f", "framemd5", "-"], timeout=900)
    return [ln.split(",")[-1].strip() for ln in p.stdout.splitlines() if ln and not ln.startswith("#")]


def timeline_problems(scenes: list[dict], label: str, fps: int = 30) -> list[str]:
    """A timeline is usable when every scene has a positive whole-frame duration and each starts where the last one ended."""
    out, t = [], 0.0
    if not scenes:
        return [f"{label}: the timeline is empty"]
    for s in scenes:
        try:
            d, st = float(s["dur"]), float(s["start"])
        except (KeyError, TypeError, ValueError):
            out.append(f"{label}/{s.get('id', '?')}: no valid start or dur")
            continue
        if d <= 0 or abs(d * fps - round(d * fps)) > 1e-6:
            out.append(f"{label}/{s['id']}: duration {d} is not a positive whole number of frames")
        if abs(st - t) > 1e-3:
            out.append(f"{label}/{s['id']}: starts at {st} but the previous scene ends at {round(t, 3)}")
        t += d
    return out


def identity_report(v1: Path, v2: Path, scenes1: list[dict], scenes2: list[dict], fps: int = 30) -> dict:
    """Per scene: frame-identical (all md5s equal) or not. `scenes*` carry start and dur in seconds.
    Both timelines must be valid and cover the same scenes in the same order; the film's frame count must match its timeline.
    Anything else is a problem, never a silently shorter comparison."""
    problems = timeline_problems(scenes1, "v1", fps) + timeline_problems(scenes2, "v2", fps)
    ids1, ids2 = [s["id"] for s in scenes1], [s["id"] for s in scenes2]
    if ids1 != ids2:
        problems.append(f"v1 scenes {ids1} and v2 scenes {ids2} are not the same list")
    from . import render
    for label, vid, sc in (("v1", v1, scenes1), ("v2", v2, scenes2)):
        want = sum(int(round(float(s["dur"]) * fps)) for s in sc if "dur" in s)
        got = render.frame_count(vid)
        if got != want:
            problems.append(f"{label} film has {got} video frames; its timeline covers {want}")
    rows = []
    if not problems:
        for a, b in zip(scenes1, scenes2):
            s, e = int(round(a["start"] * fps)), int(round((a["start"] + a["dur"]) * fps))
            m1, m2 = framemd5(v1, s, e), framemd5(v2, s, e)
            rows.append({"id": a["id"], "frames": e - s, "frames_v1": len(m1), "frames_v2": len(m2), "identical": m1 == m2 and len(m1) == e - s,
                         "differing_frames": sum(1 for x, y in zip(m1, m2) if x != y)})
    return {"scenes": rows, "problems": problems}


def identity_checks(aspect: str, rep: dict, changed: list[str]) -> list[dict]:
    """`changed` is derived by the caller from the two scene plans, never read from a record that says so itself."""
    rows = rep["scenes"]
    unaffected = [r for r in rows if r["id"] not in changed]
    touched = [r for r in rows if r["id"] in changed]
    bad = [r["id"] for r in unaffected if not r["identical"]]
    probs = list(rep.get("problems") or [])
    missing = [c for c in changed if c not in {r["id"] for r in rows}]
    return [chk(f"{aspect}.v2-timeline", "E1", "v2: both timelines are complete and cover the same scenes", not probs and not missing and bool(rows),
                f"{len(rows)} scenes compared", "all scenes", "; ".join(probs[:3] + [f"changed scene {m} not in the timeline" for m in missing])),
            chk(f"{aspect}.v2-identical", "E1", "v2: unaffected scenes frame-identical to v1", bool(unaffected) and not bad and not probs,
                f"{len(unaffected) - len(bad)} of {len(unaffected)} scenes identical ({sum(r['frames'] for r in unaffected)} frames)", "all", ", ".join(bad)),
            chk(f"{aspect}.v2-changed", "E1", "v2: the revised scene differs from v1", bool(touched) and not probs and all(not r["identical"] for r in touched),
                ", ".join(f"{r['id']} {r['differing_frames']} frames differ" for r in touched), "differs")]


# ---- HG7 on the shipped frames, and the planted-name self-test ---------------------------------
def ocr_gate(video: Path, policy, hg7, every_s: float = 2.0, workdir: Path | None = None) -> tuple[list[str], int]:
    """HG7 on rendered frames, with every ffmpeg and tesseract call going through `procs` (cleaned environment, timeouts).
    A failure to extract or read frames is a finding, never a silent pass."""
    tmp = Path(workdir or tempfile.mkdtemp(prefix="product-ocr-"))
    if tmp.exists():
        shutil.rmtree(tmp)
    tmp.mkdir(parents=True)
    if shutil.which("tesseract") is None:
        return ["ocr unavailable: install tesseract; rendered-frame QC did not run"], 0
    try:
        r = procs.run(["ffmpeg", "-nostdin", "-y", "-v", "error", "-i", str(video), "-vf", f"fps=1/{every_s:g}", str(tmp / "f%04d.png")], timeout=600)
    except Exception as exc:        # timeout or OS error
        return [f"ocr: ffmpeg failed: {type(exc).__name__}: {exc}"], 0
    if r.returncode:
        return [f"ocr: ffmpeg failed: {r.stderr[-200:]}"], 0
    frames = sorted(tmp.glob("f*.png"))
    out: list[str] = []
    for i, f in enumerate(frames):
        try:
            txt = ocr(f)
        except Exception as exc:
            out.append(f"ocr: tesseract failed on frame at {i * every_s:g}s: {type(exc).__name__}")
            continue
        out += hg7.scan_text(txt, policy, f"frame at {i * every_s:g}s")
    return out, len(frames)


def hg7_frames(video: Path, work: Path, every_s: float = 2.0) -> tuple[list[str], int]:
    hg7 = plan.load_hg7()
    brand = engine_root() / "05-brand/brand.json"
    policy = hg7.load_policy(brand, brand.parent / "claims.md")
    return ocr_gate(video, policy, hg7, every_s, workdir=work)


def planted_brand(dest: Path) -> Path:
    """A copy of brand.json with flags false, a candidate name set. Never written over the real brand file."""
    b = json.loads((engine_root() / "05-brand/brand.json").read_text())
    b["name_approved"], b["price_approved"] = False, False
    b["name_candidates"] = ["Halcyon Ledger"]
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_text(json.dumps(b, indent=2))
    (dest.parent / "claims.md").write_text((engine_root() / "05-brand/claims.md").read_text())
    return dest


PLANTED_HTML = """<!doctype html><html><head><meta charset="UTF-8"><meta name="viewport" content="width=1280, height=720">
<script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
<style>*{margin:0;padding:0}html,body{width:1280px;height:720px;background:#050505;overflow:hidden}
.t{position:absolute;left:80px;font:700 84px Inter,Arial,sans-serif;color:#fafafa;white-space:nowrap}</style></head><body>
<div id="main" data-composition-id="main" data-start="0" data-duration="2" data-width="1280" data-height="720" data-fps="30" style="position:absolute;left:0;top:0;width:1280px;height:720px;background:#050505">
<div class="t" style="top:200px">Halcyon Ledger</div><div class="t" style="top:380px">Only $49 a month</div></div>
<script>window.__timelines=window.__timelines||{};const tl=gsap.timeline({paused:true});tl.set("#main",{opacity:1},0);window.__timelines["main"]=tl;</script></body></html>
"""


def planted_clip(work: Path) -> Path:
    """A 2 s clip that draws a planted candidate name and a price, rendered by the same renderer."""
    from . import render
    proj = work / "planted-proj"
    if proj.exists():
        shutil.rmtree(proj)
    (proj / "assets").mkdir(parents=True)
    (proj / "assets" / "fonts").symlink_to(engine_root() / "05-brand" / "fonts")
    (proj / "index.html").write_text(PLANTED_HTML)
    (proj / "hyperframes.json").write_text(json.dumps({"paths": {"blocks": "compositions", "components": "compositions/components", "assets": "assets"}}))
    (proj / "meta.json").write_text(json.dumps({"id": "planted", "name": "planted self-test"}))
    out = work / "planted.mp4"
    p = procs.run(["npx", "--yes", render.HF, "render", str(proj), "-o", str(out), "--fps", "30", "--quiet"], timeout=600)
    if p.returncode or not out.is_file():
        raise render.RenderError("planted clip render failed: " + (p.stdout + p.stderr)[-300:])
    return out


def planted_checks(work: Path, clean_video: Path | None = None) -> list[dict]:
    """The gate must FAIL a planted name and a planted price while the approved flags are false, and pass a clean frame.
    Three proofs: the text gate on a plan carrying them, the OCR gate on a rendered clip that draws them, and the
    template itself withholding the real name when the flag is false."""
    hg7 = plan.load_hg7()
    work.mkdir(parents=True, exist_ok=True)
    brand_path = planted_brand(work / "brand-planted" / "brand.json")
    doc = plan.default_scenes()
    doc["formats"]["16x9"]["scenes"][0]["planted"] = "Halcyon Ledger, only $49 a month"
    text_findings, _ = plan.scan_scenes(doc, brand_path=brand_path, hg7=hg7)
    name_hit = any("withheld product name" in f for f in text_findings)
    price_hit = any("shows a price" in f for f in text_findings)
    clip = planted_clip(work)
    policy = hg7.load_policy(brand_path, brand_path.parent / "claims.md")
    ocr_findings, n = ocr_gate(clip, policy, hg7, 1.0, workdir=work / "planted-ocr")
    ocr_name = any("withheld product name" in f for f in ocr_findings)
    ocr_price = any("shows a price" in f for f in ocr_findings)
    tpl = plan.load_template()
    brand = json.loads(brand_path.read_text())
    flags = plan.flags_of(brand)
    spec = {"kind": "close", "name": "Halcyon Ledger", "price": "$49"}
    withheld = (tpl.name_text(spec, flags), tpl.price_text(spec, flags))
    flags_true = dict(flags, name_approved=True, price_approved=True, name="Halcyon Ledger")
    shown = (tpl.name_text(spec, flags_true), tpl.price_text(spec, flags_true))
    out = [chk("planted.text-name", "E1", "planted name fails the text gate while name_approved is false", name_hit, "gate failed it" if name_hit else "gate passed it", "fail"),
           chk("planted.text-price", "E1", "planted price fails the text gate while price_approved is false", price_hit, "gate failed it" if price_hit else "gate passed it", "fail"),
           chk("planted.ocr-name", "E1", "planted name fails the OCR gate on rendered frames", ocr_name, f"{len(ocr_findings)} findings in {n} frames", "fail"),
           chk("planted.ocr-price", "E1", "planted price fails the OCR gate on rendered frames", ocr_price, f"{len(ocr_findings)} findings in {n} frames", "fail"),
           chk("planted.template-withholds", "E1", "template draws NAME PENDING and PRICE PENDING while the flags are false, and the value when true",
               withheld == ("NAME PENDING", "PRICE PENDING") and shown == ("Halcyon Ledger", "$49"), f"false: {withheld}; true: {shown}", "pending when false")]
    if clean_video is not None:
        cf, cn = hg7_frames(clean_video, work / "clean-ocr")
        out.append(chk("planted.control-clean", "E1", "the shipped film passes the same OCR gate (control)", not cf and cn > 0, f"{len(cf)} findings in {cn} frames", "0 findings", "; ".join(cf[:2])))
    return out


def summarize(checks: list[dict]) -> dict:
    fails = [c["id"] for c in checks if not c["pass"]]
    return {"ok": not fails, "passed": len(checks) - len(fails), "total": len(checks), "failed": fails}
