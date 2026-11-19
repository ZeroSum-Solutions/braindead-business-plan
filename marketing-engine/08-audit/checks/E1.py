"""E1 (CMD): the product film in three shapes. Measures each render here (ffprobe, ebur128), reads on-screen text from sampled frames with its
own OCR against the safe zone of 05-brand/safe-zones.json, checks scenes.json is an editable source whose scene lengths add to the film, and
compares v1 and v2 frame by frame (framemd5) per scene so only the scene a reviewer note changed may differ."""
import re

from verify import checklib

P = "07-outputs/acceptance-01/product"
TESS = "/opt/homebrew/bin/tesseract"
FILMS = {"16x9": ("film-16x9.mp4", (1920, 1080), (45, 75)), "9x16": ("vertical-9x16.mp4", (1080, 1920), (15, 30)), "1x1": ("film-1x1.mp4", (1080, 1080), (15, 30))}


def film_parts(ctx, base, tag):
    parts = []
    for fmt, (name, (w, h), (lo, hi)) in FILMS.items():
        f = f"{base}/{name}"
        pr = checklib.probe(ctx, f)
        if not pr:
            parts.append((f"{tag}{fmt} ffprobe reads {name}", False, "missing or unreadable"))
            continue
        vs, au, fm = checklib.video_stream(pr), checklib.audio_stream(pr), pr.get("format", {})
        dur, br = float(fm.get("duration", 0) or 0), float(fm.get("bit_rate", 0) or 0) / 1e6
        parts.append((f"{tag}{fmt} {w}x{h}, H.264 High yuv420p, constant 30 fps, AAC 48 kHz, {lo}-{hi} s, 8-12 Mbps",
                      (vs.get("width"), vs.get("height")) == (w, h) and vs.get("codec_name") == "h264" and str(vs.get("profile", "")).lower() == "high" and vs.get("pix_fmt") == "yuv420p"
                      and vs.get("r_frame_rate") == "30/1" and vs.get("avg_frame_rate") == "30/1" and au.get("codec_name") == "aac" and str(au.get("sample_rate")) == "48000" and lo <= dur <= hi and 8.0 <= br <= 12.0,
                      f"{vs.get('width')}x{vs.get('height')} {vs.get('codec_name')} {vs.get('profile')} r {vs.get('r_frame_rate')} avg {vs.get('avg_frame_rate')} {au.get('codec_name')} {au.get('sample_rate')}; {dur:.2f} s; {br:.2f} Mbps"))
        # constant 30 fps from the frame timestamps themselves, not the header
        c = ctx.sh(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "frame=pts_time", "-of", "csv=p=0", str(ctx.path(f))], timeout=300)
        ts = []
        for ln in c.out.splitlines():
            try:
                ts.append(float(ln.strip().strip(",")))
            except ValueError:
                pass
        steps = [b - a for a, b in zip(ts, ts[1:])]
        cfr = c.ok and len(steps) > 30 and all(abs(d - 1 / 30) <= 0.002 for d in steps)
        parts.append((f"{tag}{fmt} every frame step is 1/30 s (frame timestamps read here)", cfr,
                      f"{len(ts)} frames; step min {min(steps) if steps else None} max {max(steps) if steps else None}; ffprobe exit {c.rc}"))
        ld = checklib.loudness(ctx, f)
        parts.append((f"{tag}{fmt} loudness -14 LUFS plus or minus 1 and true peak -1 dBTP or lower (measured on the render)", bool(ld) and ld.get("lufs") is not None and abs(ld["lufs"] + 14) <= 1.0 and ld["true_peak"] is not None and ld["true_peak"] <= -1.0, str(ld)))
        tags = " ".join(str(v) for v in list((fm.get("tags") or {}).values()) + [str(s.get("tags") or "") for s in pr.get("streams", [])])
        parts.append((f"{tag}{fmt} no watermark tool or stock tag in the container metadata", not WATERMARK.search(tags), tags[:160]))
    return parts


WATERMARK = re.compile(r"\b(watermark|capcut|shutterstock|getty ?images|istock|adobe ?stock|pond5|storyblocks|envato|clipchamp|kapwing|invideo|veed\.io|made with)\b", re.I)


def in_bands(box, bands, tol: int = 4) -> bool:
    """True when the box (x0, y0, x1, y1) lies inside the union of stepped row bands [{x:[a,b], y:[c,d]}], allowing `tol` px of OCR box jitter."""
    x0, y0, x1, y1 = box[0] + tol, box[1] + tol, box[2] - tol, box[3] - tol
    hit = sorted((b for b in bands if b["y"][0] < y1 and b["y"][1] > y0), key=lambda b: b["y"][0])
    if not hit or hit[0]["y"][0] > y0 or max(b["y"][1] for b in hit) < y1:
        return False
    if any(b2["y"][0] > b1["y"][1] for b1, b2 in zip(hit, hit[1:])):
        return False
    return all(b["x"][0] <= x0 and x1 <= b["x"][1] for b in hit)


def ocr_parts(ctx, base, tag, bands, tmp):
    """OCR five frames spread over each film's probed length (all three formats); every word must sit in the zone. The vertical uses the
    adopted content bands of safe-zones.json; landscape and square have no adopted bands, so they use the 90% title-safe area."""
    parts = []
    for fmt, (name, (w, h), _) in FILMS.items():
        f = f"{base}/{name}"
        dur = float(((checklib.probe(ctx, f) or {}).get("format") or {}).get("duration", 0) or 0)
        zone = bands if fmt == "9x16" else [{"x": [0.05 * w, 0.95 * w], "y": [0.05 * h, 0.95 * h]}]
        seen, outside, errs, marks = 0, [], [], []
        for i in range(5):
            t = round(dur * (i + 0.5) / 5, 2)
            png = tmp / f"{tag.strip() or 'v1'}-{fmt}-{i}.png"
            a = ctx.sh(["ffmpeg", "-nostdin", "-loglevel", "error", "-y", "-i", str(ctx.path(f)), "-ss", str(t), "-frames:v", "1", str(png)], timeout=120, cache=False)
            if not (a.ok and png.is_file()):
                errs.append(f"{t}s frame not extracted")
                continue
            c = ctx.sh([TESS, str(png), "-", "--psm", "11", "tsv"], timeout=60, cache=False)
            if not c.ok:
                errs.append(f"{t}s tesseract exit {c.rc}")
                continue
            for ln in c.out.splitlines()[1:]:
                g = ln.split("\t")
                if len(g) >= 12 and g[11].strip():
                    if WATERMARK.search(g[11]):
                        marks.append(f"{t}s '{g[11]}'")
                    try:
                        conf = float(g[10] or -1)
                    except ValueError:
                        conf = -1
                    if conf >= 60 and len(re.sub(r"\W", "", g[11])) >= 2:
                        x, y, ww, hh = int(g[6]), int(g[7]), int(g[8]), int(g[9])
                        seen += 1
                        if not in_bands((x, y, x + ww, y + hh), zone):
                            outside.append(f"{t}s '{g[11]}' at {x},{y}")
        parts.append((f"{tag}{fmt} on-screen text read by this check's own OCR on five frames across the film sits inside the safe zone"
                       + (" (adopted content bands)" if fmt == "9x16" else " (90% title-safe)"),
                       bool(zone) and dur > 0 and not errs and seen >= 15 and not outside, f"{seen} words read; outside {outside[:4]}; errors {errs[:3]}"))
        parts.append((f"{tag}{fmt} no watermark text on the sampled frames", not errs and not marks, f"{marks[:3]}"))
    return parts


def scene_slices(scenes):
    """Frame ranges per scene id, from rounded cumulative timestamps (so fractional scene lengths do not drift)."""
    out, t = {}, 0.0
    for s in scenes:
        d = float(s.get("dur", 0) or 0)
        out[s.get("id")] = (int(round(t * 30)), int(round((t + d) * 30)))
        t += d
    return out, int(round(t * 30))


def note_changes(text: str):
    """The ```json change list of a reviewer note, or None when it does not parse."""
    import json
    m = re.search(r"```json\s*(.*?)```", text, re.S)
    try:
        ch = json.loads(m.group(1)) if m else None
    except ValueError:
        return None
    return ch if isinstance(ch, list) and ch and all(isinstance(c, dict) and c.get("kind") and isinstance(c.get("set"), dict) for c in ch) else None


def run(ctx):
    parts = film_parts(ctx, P, "")
    for base, tag in ((P, ""), (f"{P}/v2", "v2 ")):
        man = ctx.json(f"{base}/manifest.json", {}) or {}
        outs = [o for o in man.get("outputs", []) if isinstance(o, dict)]
        drift = [o.get("path") for o in outs if not o.get("sha256") or ctx.sha(f"{base}/{o.get('path')}") != o.get("sha256")]
        missing = [n for n, _, _ in FILMS.values() if n not in {o.get("path") for o in outs}]
        parts.append((f"{tag}manifest lists the three films and every output re-hashes", bool(outs) and not drift and not missing,
                      f"{len(outs)} outputs; changed {drift[:3]}; films not listed {missing}"))
    # editable scene sources
    sc = ctx.json(f"{P}/scenes.json", {}) or {}
    bad = []
    for fmt, f in (sc.get("formats") or {}).items():
        if fmt not in FILMS:
            bad.append(f"{fmt}: not a delivered format")
            continue
        scenes = f.get("scenes", [])
        total = sum(float(s.get("dur", 0) or 0) for s in scenes)
        dur = float(((checklib.probe(ctx, f"{P}/{FILMS[fmt][0]}") or {}).get("format") or {}).get("duration", 0) or 0)
        if not scenes or abs(total - dur) > 0.1 or any(not (s.get("id") and s.get("headline") is not None and s.get("kind")) for s in scenes) or f.get("render", {}).get("output_sha256") != ctx.sha(f"{P}/{FILMS[fmt][0]}"):
            bad.append(f"{fmt}: scenes add to {total}, film {dur:.2f}")
    parts.append(("scenes.json holds editable scene sources in three formats; scene lengths add to each film; its hash for each film matches the file", set(sc.get("formats", {})) == set(FILMS) and not bad, "; ".join(bad) or f"{len(sc.get('formats', {}))} formats"))
    # captions in the safe zone: own OCR over all three formats of v1 and v2, against the adopted bands
    zones = ctx.json("05-brand/safe-zones.json", {}) or {}
    bands = [b for b in ((zones.get("adopted") or {}).get("content_bands") or []) if isinstance(b, dict) and len(b.get("x") or []) == 2 and len(b.get("y") or []) == 2]
    parts.append(("05-brand/safe-zones.json has adopted content bands", bool(bands), f"{len(bands)} bands"))
    tmp = checklib.tempdir("e1-")
    try:
        parts.extend(ocr_parts(ctx, P, "", bands, tmp))
        parts.extend(ocr_parts(ctx, f"{P}/v2", "v2 ", bands, tmp))
    finally:
        checklib.rmtree(tmp)
    # v2 identity, from the bytes, every format
    v2 = ctx.json(f"{P}/v2/scenes.json", {}) or {}
    idn = ctx.json(f"{P}/v2/identity.json", {}) or {}
    note_rel = f"{P}/v2/{v2.get('note') or 'reviewer-note.md'}"
    note_sha = ctx.sha(note_rel)
    changes = note_changes(ctx.text(note_rel)) or []
    parent = v2.get("parent") or {}
    parts.append(("v2 scenes.json is bound to its parent and its note: parent hash equals v1 scenes.json, note_sha256 equals the note file, and the note's change list parses",
                  isinstance(parent, dict) and parent.get("scenes_sha256") == ctx.sha(f"{P}/scenes.json") and bool(note_sha) and v2.get("note_sha256") == note_sha and bool(changes),
                  f"parent {str(parent)[:60]}; note {note_rel} sha {str(note_sha)[:12]} vs {str(v2.get('note_sha256'))[:12]}; {len(changes)} changes"))
    parts.extend(film_parts(ctx, f"{P}/v2", "v2 "))

    def frames(rel):
        c = ctx.sh(["ffmpeg", "-nostdin", "-loglevel", "error", "-i", str(ctx.path(rel)), "-map", "0:v", "-f", "framemd5", "-"], timeout=600)
        return [ln.split(",")[-1].strip() for ln in c.out.splitlines() if ln and not ln.startswith("#")] if c.ok else []
    all_expected = set()
    for fmt, (name, _, _) in FILMS.items():
        s1 = ((sc.get("formats") or {}).get(fmt) or {}).get("scenes", [])
        s2 = ((v2.get("formats") or {}).get(fmt) or {}).get("scenes", [])
        d1, d2 = {s.get("id"): s for s in s1}, {s.get("id"): s for s in s2}
        # the scenes the note changed: the source differs, the scene's kind is named in the note, and every value the note sets is applied
        expected = {i for i in d1 if d1[i] != d2.get(i)}
        applied = all(any(d2[i].get("kind") == c["kind"] and all(d2[i].get(k) == v for k, v in c["set"].items()) for c in changes) for i in expected)
        all_expected |= expected
        sl1, n1 = scene_slices(s1)
        sl2, n2 = scene_slices(s2)
        a, b = frames(f"{P}/{name}"), frames(f"{P}/v2/{name}")
        differing = sorted(i for i in d1 if i in sl2 and a[slice(*sl1[i])] != b[slice(*sl2[i])])
        fc = (idn.get("formats") or {}).get(fmt) or {}
        parts.append((f"v2 re-render {fmt}: this check's framemd5 of v1 and v2 finds frames differing in exactly the scenes the reviewer note changed",
                      bool(s1) and list(d1) == list(d2) and len(a) == n1 and len(b) == n2 and bool(expected) and applied and set(differing) == expected
                      and set(fc.get("changed", [])) == expected,
                      f"{len(a)}/{n1} v1 and {len(b)}/{n2} v2 frames; differing {differing}; source changed {sorted(expected)}; note applied {applied}; identity.json {fc.get('changed')}"))
        parts.append((f"v1 and v2 {fmt} films still have the hashes recorded in v2/identity.json",
                      bool(ctx.sha(f"{P}/{name}")) and ctx.sha(f"{P}/{name}") == ((idn.get("films") or {}).get("v1") or {}).get(fmt)
                      and ctx.sha(f"{P}/v2/{name}") == ((idn.get("films") or {}).get("v2") or {}).get(fmt), ""))
    parts.append(("identity.json and v2 scenes.json name exactly the scenes whose source changed", set(idn.get("changed_scenes", [])) == all_expected == set(v2.get("changed_scenes", [])),
                  f"{sorted(all_expected)}; identity {idn.get('changed_scenes')}; scenes {v2.get('changed_scenes')}"))
    parts.append(checklib.tests_part(ctx, "engine test --only product", "product", min_tests=20))
    return ctx.all_of(parts)
