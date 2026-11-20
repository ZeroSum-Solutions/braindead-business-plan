"""D4: the first seconds and the ending, read from the render with this check's own tools.
ffmpeg pulls the frames, tesseract reads them (fuzzy word match: the type is a display serif over a busy terminal), ffmpeg silencedetect finds the first sound.
The ending line and its type (question or stakes) come from the script the manifest binds; a fresh Jev call here judges frame 0.
The day number (a slashed zero) is read from its own violet-binarised crop with a digit whitelist; the word DAY from the grey and negated crops.
Then the pack's qc.json D4 entries must pass and describe the bytes on disk."""
import difflib
import re

from verify import checklib, daylib

TESS = "/opt/homebrew/bin/tesseract"
BEG = re.compile(r"\b(follow|subscribe|like (and|&)|smash|share (this|if)|comment below|link in bio|hit the)\b", re.I)
HOOK_CROP = "crop=1080:1000:0:480,format=gray,negate"


def words(s):
    return re.findall(r"[a-z0-9']+", s.lower())


def matched(want, got_text):
    got = words(got_text)
    hit = 0
    for w in want:
        if any(difflib.SequenceMatcher(None, w, g).ratio() >= 0.8 for g in got):
            hit += 1
    return hit


def ocr(ctx, tmp, f, at, vf, psm, tag, end=False):
    png = tmp / f"{tag}.png"
    seek = ["-sseof", f"-{at}"] if end else ["-ss", f"{at}"]
    ctx.sh(["ffmpeg", "-nostdin", "-loglevel", "error", "-y", *seek, "-i", str(ctx.path(f)), "-frames:v", "1", "-vf", vf, str(png)], timeout=60, cache=False)
    c = ctx.sh([TESS, str(png), "-", "--psm", str(psm)], timeout=60, cache=False)
    return c.out if c.ok else ""


def run(ctx):
    parts = []
    tmp = checklib.tempdir("d4-")
    try:
        v1 = "v1"
        f = daylib.rel(v1, "final-9x16.mp4")
        hook = re.sub(r"[*_]", "", str((ctx.json(daylib.rel(v1, "inputs.json"), {}) or {}).get("hook", "")))
        hw = words(hook)
        parts.append(("hook text is 7 words or fewer", 0 < len(hw) <= 7, f"{len(hw)} words: {hook!r}"))
        seen = {}
        for t in (0.5, 1.0, 1.5):
            seen[t] = matched(hw, ocr(ctx, tmp, f, t, HOOK_CROP, 6, f"h{t}"))
        need = min(len(hw), max(3, (len(hw) * 2 + 2) // 3))
        parts.append((f"hook is read on screen by OCR at 0.5 s, 1.0 s and 1.5 s ({need} of {len(hw)} words each)", bool(hw) and all(n >= need for n in seen.values()), f"words matched {seen}"))
        edl = ctx.json(daylib.rel(v1, "edl.json"), {}) or {}
        c = ctx.sh(["ffmpeg", "-nostdin", "-hide_banner", "-t", "1.5", "-i", str(ctx.path(f)), "-vn", "-af", "silencedetect=n=-35dB:d=0.05", "-f", "null", "-"], timeout=60)
        st = [float(x) for x in re.findall(r"silence_start:\s*(-?[\d.]+)", c.out)]
        en = [float(x) for x in re.findall(r"silence_end:\s*(-?[\d.]+)", c.out)]
        has_audio = c.ok and bool(re.search(r"Stream #\S+: Audio", c.out))
        if st and st[0] <= 0.05:                      # leading silence: sound starts where it ends, or never inside the window
            onset = en[0] if en else 1.5
        else:
            onset = 0.0
        parts.append(("first sound in the render starts by 0.4 s (silencedetect -35 dB) and the edl first word is at 0.4 s or earlier",
                      has_audio and onset <= 0.4 and float(edl.get("first_word_s", 9)) <= 0.4,
                      f"audio decoded {has_audio}; sound from {onset:.3f} s; edl first word {edl.get('first_word_s')}"))
        crop = "crop=170:50:132:300,scale=1020:-1,format=gray"
        # The pill's day number is a slashed zero in brand violet, which tesseract reads as 6 or @ on a plain grey crop, so the number gets its own read:
        # the violet digits are cut out, binarised (bright becomes black on white), padded and read with a digit whitelist. The label counts when the word
        # DAY is read in the plain or negated crop and the digits read exactly as the zero-padded day number; a plain full-label read still counts too.
        n = int(re.search(r"day(\d+)", daylib.DAY).group(1))
        lab = re.compile(rf"\bDAY\s*[0Oo]*{n}\b", re.I)
        digits_vf = "crop=60:50:240:300,scale=iw*6:ih*6:flags=lanczos,format=gray,lut=y='if(gt(val,60),0,255)',pad=iw+80:ih+80:40:40:color=white"

        def read_digits(at, tag):
            png = tmp / f"{tag}.png"
            ctx.sh(["ffmpeg", "-nostdin", "-loglevel", "error", "-y", "-ss", f"{at}", "-i", str(ctx.path(f)), "-frames:v", "1", "-vf", digits_vf, str(png)], timeout=60, cache=False)
            c = ctx.sh([TESS, str(png), "-", "--psm", "7", "-c", "tessedit_char_whitelist=0123456789"], timeout=60, cache=False)
            return re.sub(r"\s+", "", c.stdout if c.stdout is not None else c.out) if c.ok else ""
        day = {t: ocr(ctx, tmp, f, t, crop, 7, f"dc{t}") + " " + ocr(ctx, tmp, f, t, crop + ",negate", 7, f"dn{t}") for t in (2.5, 5.0, 10.0, 15.0)}
        nums = {t: read_digits(t, f"dd{t}") for t in day}
        got = [t for t, x in day.items() if lab.search(x) or (re.search(r"\bDAY\b", x, re.I) and nums[t] == f"{n:02d}")]
        parts.append((f"the day label ('DAY {n:02d}', this day's number) is read on screen by OCR in at least 3 of 4 sampled frames (2.5, 5, 10, 15 s)", len(got) >= 3,
                      f"read at {got}; texts {[x.strip()[:20] for x in day.values()]}; digit reads {nums}"))
        # ending
        lastv = []
        for t in (0.2, 0.4):
            lastv.append(ocr(ctx, tmp, f, t, HOOK_CROP, 6, f"e{t}", end=True))
        man = ctx.json(daylib.rel(v1, "manifest.json"), {}) or {}
        sp = next((i for i in man.get("inputs", []) if isinstance(i, dict) and i.get("role") == "script"), None)
        spath = (ctx.path(daylib.rel(v1)) / str(sp.get("path", ""))).resolve() if sp else None
        script = ctx.json(spath, {}) if spath and spath.is_file() and ctx.sha(spath) == sp.get("sha256") else {}
        script = script or {}
        end = script.get("ending") or {}
        etype = str(end.get("type", ""))
        eline = str(next((l.get("text", "") for l in script.get("lines", []) if isinstance(l, dict) and l.get("id") == end.get("line")), ""))
        q = words(eline)
        eneed = min(len(q), max(3, (len(q) * 2 + 2) // 3))
        hits = max(matched(q, x) for x in lastv) if q else 0
        parts.append(("the script (bound by the manifest hash) ends on a real question or a stakes line, never a follow request",
                      bool(q) and (etype == "stakes" or (etype == "question" and eline.rstrip().endswith("?"))) and not BEG.search(eline),
                      f"{etype or 'no type'}: {eline!r}"))
        vtt = ctx.text(daylib.rel(v1, "captions.vtt"))
        cue_txt = [" ".join(ls[next(i for i, l in enumerate(ls) if "-->" in l) + 1:]) for ls in (blk.splitlines() for blk in re.split(r"\n\s*\n", vtt.strip()))
                   if any("-->" in l for l in ls)]
        last_text = " ".join(cue_txt[-2:])   # the closing line may be split over the last two cues
        parts.append((f"the closing frames show the ending line (OCR matches {eneed} of {len(q)} words)", bool(q) and hits >= eneed, f"{hits} of {len(q)} words in the last 0.4 s"))
        parts.append(("the last caption cue carries the ending (a question ends with a question mark)",
                      bool(q) and bool(cue_txt) and matched(q[-3:], last_text) >= min(len(q), 3) - 1 and (etype != "question" or cue_txt[-1].rstrip().endswith("?")),
                      last_text.strip()[-60:]))
        txt = "\n".join(ctx.text(daylib.rel(v1, n)) for n in ("captions.vtt", "caption-ig.txt", "caption-tiktok.txt"))
        b = BEG.search(txt)
        parts.append(("no follow, like, subscribe or share request in the captions or post text", not b, f"found {b.group(0)!r}" if b else ""))
        # first frame
        png = tmp / "f0.png"
        c = ctx.sh(["ffmpeg", "-nostdin", "-hide_banner", "-i", str(ctx.path(f)), "-frames:v", "1", "-vf", "signalstats,metadata=print:key=lavfi.signalstats.YAVG", "-f", "null", "-"], timeout=60, cache=False)
        mm = re.search(r"YAVG=([\d.]+)", c.out)
        y = float(mm.group(1)) if mm else 0.0
        parts.append(("the first frame is not black (mean luma 8 or more)", y >= 8, f"mean luma {y}"))
        ff = tmp / "jev-first.png"
        c = ctx.sh(["ffmpeg", "-nostdin", "-loglevel", "error", "-y", "-ss", "0.1", "-i", str(ctx.path(f)), "-frames:v", "1", "-vf", "scale=640:-1", str(ff)], timeout=60, cache=False)
        ans = checklib.jev_noul({"d4-first-frame": ff}, {"subject": {"type": "noul", "instructions": "Does the image in state key frame show a real subject: a human face, a person, a physical object or a real "
                                                                                          "screen recording of software working? Answer no when it is only text or shapes on a flat background."}}) if c.ok and ff.is_file() else None
        parts.append(("a fresh Jev call here on frame 0 sees a face or the real object (p 0.5 or more)", bool(ans) and ans.get("subject", 0) >= 0.5,
                      f"p {ans.get('subject') if ans else None}" if ans else "Jev gave no answer"))
        cs = ctx.text(daylib.rel(v1, "cut-sheet.md")).lower()
        parts.append(("cut-sheet.md exists and quotes the hook and the ending", bool(cs) and bool(hw) and bool(q) and " ".join(hw[:3]) in " ".join(words(cs)) and " ".join(q[:3]) in " ".join(words(cs)),
                      f"{len(cs)} chars"))
        for v in daylib.versions(ctx):
            parts.append(daylib.qc_part(ctx, v, "D4"))
    finally:
        checklib.rmtree(tmp)
    return ctx.all_of(parts)
