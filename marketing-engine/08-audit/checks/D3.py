"""D3: captions. Re-transcribes each render here (whisper-cli on the final's own audio) and scores the VTT against it (WER), cue sanity,
coverage of the last sentence, and line count; timing, safe zone, font and contrast are measured here from the video and audio bytes (verify/capmeasure.py), and qc.json's own entries are
required to be complete and bound to the final's SHA-256 (whole-file whisper word times drift by seconds, so offsets use an onset check)."""
import html
import re
from pathlib import Path

from verify import checklib, daylib


def ts(s):
    """WebVTT timestamp: hh:mm:ss.ttt or mm:ss.ttt."""
    f = s.split(":")
    if len(f) == 2:
        f = ["0"] + f
    h, m, sec = f
    return int(h) * 3600 + int(m) * 60 + float(sec)


def cues(text):
    out = []
    for blk in re.split(r"\n\s*\n", text.strip()):
        lines = [l for l in blk.splitlines() if l.strip()]
        for i, l in enumerate(lines):
            m = re.match(r"(\S+)\s+-->\s+(\S+)", l)
            if m:
                out.append((ts(m.group(1)), ts(m.group(2)), lines[i + 1:]))
                break
    return out


def wer(ref, hyp):
    d = list(range(len(hyp) + 1))
    for i, r in enumerate(ref, 1):
        prev, d[0] = d[0], i
        for j, h in enumerate(hyp, 1):
            cur = min(d[j] + 1, d[j - 1] + 1, prev + (r != h))
            prev, d[j] = d[j], cur
    return d[len(hyp)] / max(1, len(ref))


def norm(s):
    s = html.unescape(re.sub(r"<[^>]*>", " ", s))
    return re.findall(r"[a-z0-9']+", s.lower().replace("’", "'"))


def transcribe(ctx, v, tmp):
    """Words of the render's own audio, from whisper-cli run here. None when any step fails."""
    from cut import common as cm
    wav, stem = tmp / f"{v}.wav", tmp / f"{v}.w"
    a = ctx.sh(["ffmpeg", "-nostdin", "-loglevel", "error", "-y", "-i", str(ctx.path(daylib.rel(v, "final-9x16.mp4"))), "-vn", "-ac", "1", "-ar", "16000",
                "-c:a", "pcm_s16le", str(wav)], timeout=120, cache=False)
    if not a.ok or not wav.is_file():
        return None
    try:
        model = str(cm.whisper_model())
    except Exception:  # noqa: BLE001 - no model: the transcript is missing, the part fails
        return None
    w = ctx.sh(["whisper-cli", "-m", model, "-f", str(wav), "-l", "en", "-otxt", "-of", str(stem), "-np", "-nt"], timeout=300, cache=False)
    txt = Path(str(stem) + ".txt")
    if not w.ok or not txt.is_file():
        return None
    return norm(re.sub(r"\[[^\]]*\]|\([^)]*\)", " ", txt.read_text(encoding="utf-8", errors="replace")))   # drop [BLANK_AUDIO], (music)


def run(ctx):
    parts = []
    vs = daylib.versions(ctx)
    parts.append(("Day 1 has the v1 and v2 pack folders (rubric: D checks run on v1 and v2; every version present is measured)", "v1" in vs and "v2" in vs, str(vs)))
    tmp = checklib.tempdir("d3-")
    try:
        heard = {v: transcribe(ctx, v, tmp) for v in vs}
    finally:
        checklib.rmtree(tmp)
    for v in vs:
        edl = ctx.json(daylib.rel(v, "edl.json"), {}) or {}
        try:
            cs = cues(ctx.text(daylib.rel(v, "captions.vtt")))
        except ValueError:
            cs = []
        ref = heard.get(v) or []
        hyp = [w for _, _, ls in cs for w in norm(" ".join(ls))]
        e = wer(ref, hyp)
        parts.append((f"{v} re-transcribing the render here (whisper-cli) gives WER 2% or less against the captions", bool(ref) and e <= 0.02,
                      f"{e:.3%} over {len(ref)} heard words, {len(cs)} cues" if heard.get(v) is not None else "transcription failed"))
        parts.append((f"{v} no zero or negative cue", all(b > a for a, b, _ in cs) and bool(cs), ""))
        parts.append((f"{v} at most two displayed lines per cue", all(len(ls) <= 2 for _, _, ls in cs), ""))
        last = float(edl.get("last_word_e", 0) or 0)
        tail_cue = norm(" ".join(cs[-1][2])) if cs else []
        said_last = bool(tail_cue) and bool(ref) and wer(ref[-len(tail_cue):], tail_cue) <= 0.25
        parts.append((f"{v} the last spoken sentence is covered (last cue spans the last word and its words are the last words heard)",
                      bool(cs) and last > 0 and cs[-1][1] >= last - 0.05 and cs[-1][0] <= last and said_last,
                      f"last cue ends {cs[-1][1] if cs else None}, last word ends {last}; last cue {' '.join(tail_cue)!r}"))
        parts.append((f"{v} cues do not overlap", all(cs[i][1] <= cs[i + 1][0] + 0.001 for i in range(len(cs) - 1)), ""))
        parts.append(daylib.qc_part(ctx, v, "D3"))
        parts.extend(daylib.caption_parts(ctx, v))
        parts.extend(daylib.caption_file_parts(ctx, v))
    q = daylib.qc_for(ctx, "v1")
    ons = [c for c in q.get("checks", []) if c.get("id") == "captions.onset"]
    parts.append(("the onset and offset checks ran with an independent method (qc method block)", bool(ons) and "independent" in str((q.get("method") or {}).get("offset", "")), str((q.get("method") or {}).get("offset", ""))[:100]))
    return ctx.all_of(parts)
