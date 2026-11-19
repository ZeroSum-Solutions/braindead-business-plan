"""D2: cuts sit in silence, no dead air over 0.6 s, no black or frozen frames, no repeated take, a visible change every 4 s.
Re-measured here with ffmpeg on the final file of every version (a failed decode fails the part), then each version's qc.json entries."""
import difflib
import re

from verify import checklib, daylib


def silences(lines):
    out, start = [], None
    for ln in lines:
        m = re.search(r"silence_start:\s*(-?[\d.]+)", ln)
        if m:
            start = float(m.group(1))
        m = re.search(r"silence_end:\s*([\d.]+)", ln)
        if m and start is not None:
            out.append((start, float(m.group(1))))
            start = None
    return out


def det(ctx, f, filt, rx):
    """Same command as checklib.detect (shared cache), but a failed decode or filter is reported, never read as 'nothing found'."""
    p = ctx.path(f)
    ctx.sha(p)
    flag = "-vf" if filt.split("=")[0] in ("blackdetect", "freezedetect") else "-af"
    c = ctx.sh(["ffmpeg", "-nostats", "-hide_banner", "-i", str(p), flag, filt, "-f", "null", "-"], timeout=300)
    return c.ok and p.is_file(), [ln for ln in c.lines() if re.search(rx, ln)]


def version_parts(ctx, v):
    parts = []
    f = daylib.rel(v, "final-9x16.mp4")
    edl = ctx.json(daylib.rel(v, "edl.json"), {}) or {}
    pr = checklib.probe(ctx, f) or {}
    dur = float((pr.get("format") or {}).get("duration", 0) or 0)
    ok_s, sl = det(ctx, f, "silencedetect=n=-45dB:d=0.05", r"silence_(start|end)")
    sil = silences(sl)
    cuts = [c.get("out_t") for c in edl.get("cuts", []) if isinstance(c, dict) and isinstance(c.get("out_t"), (int, float))]

    def mean_db(extra):
        c = ctx.sh(["ffmpeg", "-nostats", "-hide_banner", *extra, "-i", str(ctx.path(f)), "-vn", "-af", "volumedetect", "-f", "null", "-"], timeout=120)
        m = re.search(r"mean_volume:\s*(-?inf|-?[\d.]+)", c.out)
        if not c.ok or not m:
            return None
        return float("-inf") if m.group(1).endswith("inf") else float(m.group(1))

    whole = mean_db([])
    levels = {round(t, 2): mean_db(["-ss", f"{max(0, t - 0.04):.3f}", "-t", "0.08"]) for t in cuts}
    loud = [t for t, x in levels.items() if x is None or whole is None or whole == float("-inf") or x > whole - 30]
    parts.append((f"{v} every cut point is 30 dB or more under the file's mean level, measured on the final (80 ms window)", bool(cuts) and whole is not None and not loud,
                  f"file mean {whole} dB; cut levels {levels}; too loud or unmeasured at {loud}"))
    # the talk span comes from the audio itself: from the end of any leading silence to the start of the trailing silence
    lead = next((b for a, b in sil if a <= 0.05), 0.0)
    tail = next((a for a, b in sil if dur and b >= dur - 0.05), None)
    open_tail = re.search(r"silence_start:\s*(-?[\d.]+)", sl[-1]) if sl else None
    if tail is None and open_tail:
        tail = float(open_tail.group(1))
    talk_end = tail if tail is not None else dur
    inner = [(a, b) for a, b in sil if a > lead + 0.001 and a < talk_end - 0.001]
    longest = max([b - a for a, b in inner] or [0])
    parts.append((f"{v} no silence over 0.6 s inside the talk (silencedetect -45 dB; talk span measured from the audio)", ok_s and dur > 0 and talk_end > lead and longest <= 0.6,
                  f"decode ok {ok_s}; talk {lead:.2f}-{talk_end:.2f} s of {dur:.2f} s; longest inner silence {longest:.2f} s"))
    parts.append((f"{v} every cut in edl.json is marked in_silence by the editor and measured under -60 dB each side",
                  bool(edl.get("cuts")) and all(c.get("in_silence") and c.get("level_before_db", 0) < -60 and c.get("level_after_db", 0) < -60 for c in edl.get("cuts", [])), ""))
    ok_b, black = det(ctx, f, "blackdetect=d=0.1:pic_th=0.998:pix_th=0.04", r"black_start")
    parts.append((f"{v} blackdetect ran to the end and finds nothing", ok_b and not black, f"decode ok {ok_b}; {len(black)} hits"))
    ok_f, freeze = det(ctx, f, "freezedetect=n=-50dB:d=4", r"freeze_start")
    parts.append((f"{v} freezedetect ran to the end and finds no frozen picture of 4 s or more (a change at least every 4 s)", ok_f and not freeze, f"decode ok {ok_f}; {len(freeze)} hits"))
    segs = edl.get("segments", [])
    texts = [t for t in (" ".join(str(w.get("w", "")) for w in s.get("words", [])).lower().strip() for s in segs) if t]
    worst = max([difflib.SequenceMatcher(None, a, b).ratio() for i, a in enumerate(texts) for b in texts[i + 1:]] or [0])
    parts.append((f"{v} no repeated take: text similarity under 0.8 between every pair of kept segments with words", bool(texts) and worst < 0.8,
                  f"{len(texts)} segments with words, worst {worst:.2f}"))
    parts.append(daylib.qc_part(ctx, v, "D2"))
    return parts


def run(ctx):
    vs = daylib.versions(ctx)
    parts = [("Day 1 has the v1 and v2 pack folders (rubric: D checks run on v1 and v2; every version present is measured)", "v1" in vs and "v2" in vs, str(vs))]
    for v in vs:
        parts.extend(version_parts(ctx, v))
    return ctx.all_of(parts)
