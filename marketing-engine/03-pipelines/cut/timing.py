"""Word timing. whisper.cpp gives the right words but unreliable word times (spans drift by half a second and
neighbouring words touch). So the words come from whisper, run on one utterance at a time, and the times come from
the sound itself: the utterance is cut out at its pauses, and its words are laid on the loudness curve by dynamic
programming (word length sets how long a word should be, valleys in loudness are where words end). Then every word
end is clamped with silencedetect. Pure standard library.
"""
from __future__ import annotations

import array
import math
import re
from pathlib import Path

from . import common as cm

HOP = 0.01          # 10 ms loudness frames
THR_DB = -46.0      # voiced above this; room tone sits near -62
SMOOTH = 3


def loudness(samples: array.array, sr: int) -> list[float]:
    n = max(1, int(sr * HOP))
    out = []
    for i in range(0, len(samples) - n + 1, n):
        seg = samples[i:i + n]
        ms = sum(x * x for x in seg) / n
        out.append(10 * math.log10(ms / (32768.0 ** 2)) if ms > 0 else -120.0)
    return out


def smooth(lv: list[float], k: int = SMOOTH) -> list[float]:
    out = []
    for i in range(len(lv)):
        lo, hi = max(0, i - k), min(len(lv), i + k + 1)
        out.append(sum(lv[lo:hi]) / (hi - lo))
    return out


def voiced_chunks(lv: list[float], min_pause: float, thr: float = THR_DB) -> list[tuple[int, int]]:
    """[(first, last+1)] frame ranges of speech separated by pauses of at least `min_pause` seconds."""
    chunks, start, last = [], None, None
    gap_frames = int(min_pause / HOP)
    for i, v in enumerate(lv):
        if v > thr:
            if start is None:
                start = i
            elif i - last > gap_frames:
                chunks.append((start, last + 1))
                start = i
            last = i
    if start is not None:
        chunks.append((start, last + 1))
    return chunks


def weight(word: str) -> float:
    w = cm.norm_word(word)
    syl = max(1, len(re.findall(r"[aeiouy]+", w)))
    return 0.35 + 0.42 * syl + 0.05 * len(w)


def _lay_block(lv: list[float], words: list[str], a: int, b: int) -> list[tuple[float, float]]:
    """Place `words` in one voiced stretch [a, b): [(start_s, end_s)] in seconds on the same clock as the frames."""
    n = len(words)
    if n == 0:
        return []
    sm = smooth(lv, 2)
    first = a + next((i for i, v in enumerate(lv[a:b]) if v > THR_DB), 0)
    last = b - next((i for i, v in enumerate(reversed(lv[a:b])) if v > THR_DB), 0)
    a, b = first, max(last, first + n * 3)
    if n == 1:
        return [(a * HOP, b * HOP)]
    ws = [weight(w) for w in words]
    total = sum(ws)
    T = (b - a)
    exp = [x / total * T for x in ws]
    cand = [a]
    for i in range(a + 3, b - 3):
        if sm[i] <= sm[i - 1] and sm[i] <= sm[i + 1] and sm[i] <= min(sm[max(a, i - 8):i + 9]) + 0.5:
            cand.append(i)
    cand.append(b)
    cand = sorted(set(cand))
    peak = max(sm[a:b]) if b > a else 0
    span = max(peak - min(sm[a:b]), 1.0)

    def valley(i):   # 0 deep valley .. 1 loud
        return max(0.0, min(1.0, (sm[min(i, len(sm) - 1)] - (peak - span)) / span))

    INF = 1e18
    m = len(cand)
    cost = [[INF] * m for _ in range(n + 1)]
    back = [[-1] * m for _ in range(n + 1)]
    cost[0][0] = 0.0
    for k in range(1, n + 1):
        for j in range(1, m):
            best, arg = INF, -1
            for i in range(j - 1, -1, -1):
                d = cand[j] - cand[i]
                if d > 2.2 * exp[k - 1] + 25:
                    break
                if cost[k - 1][i] >= INF or d < 4:
                    continue
                dc = ((d - exp[k - 1]) / max(exp[k - 1], 8)) ** 2
                vc = 0.0 if j == m - 1 else 1.6 * valley(cand[j])
                c = cost[k - 1][i] + dc + vc
                if c < best:
                    best, arg = c, i
            cost[k][j], back[k][j] = best, arg
    if cost[n][m - 1] >= INF:   # DP could not place them: fall back to the length-proportional split
        out, t = [], a
        for e in exp:
            out.append((t * HOP, (t + e) * HOP))
            t += e
        return out
    idx, j = [], m - 1
    for k in range(n, 0, -1):
        idx.append(j)
        j = back[k][j]
    idx.append(0)
    idx.reverse()
    spans = []
    for k in range(n):
        s, e = cand[idx[k]], cand[idx[k + 1]]
        while s < e - 1 and lv[min(s, len(lv) - 1)] <= THR_DB:
            s += 1
        while e > s + 1 and lv[min(e - 1, len(lv) - 1)] <= THR_DB:
            e -= 1
        spans.append((s * HOP, e * HOP))
    return spans


GAP_MIN = 15          # a silence of 150 ms or more inside an utterance is a word boundary, not a consonant


def _punct_cost(word: str) -> float:
    """What it costs to have a pause after this word: none after a sentence end, some after a comma, more mid-phrase."""
    if re.search(r"[.?!]['\")]*$", word):
        return 0.0
    if re.search(r"[,;:\u2014-]['\")]*$", word):
        return 0.25
    return 0.8


def lay_words(lv: list[float], words: list[str], a: int, b: int) -> list[tuple[float, float]]:
    """Place `words` in frames [a, b). Pauses of 150 ms or more inside the stretch are hard word boundaries: the words
    are first shared out between the voiced stretches (word length sets how much sound a stretch should hold, and a
    sentence end likes a pause after it), then each stretch is laid by `_lay_block`. Without this a pause could fall
    inside a word and every later word would land one place late."""
    n = len(words)
    if n <= 1:
        return _lay_block(lv, words, a, b)
    first = a + next((i for i, v in enumerate(lv[a:b]) if v > THR_DB), 0)
    last = b - next((i for i, v in enumerate(reversed(lv[a:b])) if v > THR_DB), 0)
    gaps, i = [], first
    while i < last:
        if lv[i] <= THR_DB:
            j = i
            while j < last and lv[j] <= THR_DB:
                j += 1
            if j - i >= GAP_MIN:
                gaps.append((i, j))
            i = j
        else:
            i += 1
    if not gaps:
        return _lay_block(lv, words, a, b)
    if len(gaps) > n - 1:     # more pauses than word joints: keep the longest
        gaps = sorted(sorted(gaps, key=lambda g: g[0] - g[1])[:n - 1])
    edges = [first] + [x for g in gaps for x in g] + [last]
    segs = [(edges[k], edges[k + 1]) for k in range(0, len(edges), 2)]
    m = len(segs)
    ws = [weight(w) for w in words]
    scale = sum(e - s for s, e in segs) / sum(ws)
    INF = 1e18
    cost = [[INF] * (n + 1) for _ in range(m + 1)]
    back = [[0] * (n + 1) for _ in range(m + 1)]
    cost[0][0] = 0.0
    for j in range(1, m + 1):
        s, e = segs[j - 1]
        for k in range(j, n - (m - j) + 1):
            for p in range(j - 1, k):
                if cost[j - 1][p] >= INF:
                    continue
                exp = scale * sum(ws[p:k])
                c = ((e - s - exp) / max(exp, 8)) ** 2 + (0.0 if j == m else _punct_cost(words[k - 1]))
                if cost[j - 1][p] + c < cost[j][k]:
                    cost[j][k], back[j][k] = cost[j - 1][p] + c, p
    cuts, k = [], n
    for j in range(m, 0, -1):
        cuts.append(k)
        k = back[j][k]
    cuts.append(0)
    cuts.reverse()
    out: list[tuple[float, float]] = []
    for j in range(m):
        part = words[cuts[j]:cuts[j + 1]]
        out += _lay_block(lv, part, segs[j][0], segs[j][1])
    return out


CTC_WORKER = Path(__file__).with_name("ctc_worker.py")
LAST = {"aligner": None}


def ctc_align(wav16: Path, jobs: list[dict], workdir: Path) -> dict[int, list[list[float] | None]]:
    """One uv run for every chunk: {chunk id: [[start, end] | None, ...]} from CTC forced alignment (wav2vec2-base-960h)."""
    import json
    jf, of = workdir / "_ctc-jobs.json", workdir / "_ctc-out.json"
    jf.write_text(json.dumps({"wav": str(wav16), "chunks": jobs}))
    # HG4: through cm.sh, so the child gets the cleaned environment (no API key, token or billed Anthropic/OpenAI variable)
    r = cm.sh(["uv", "run", "--no-project", "--python", "3.12", "--quiet", "--with", "torch", "--with", "transformers",
               "--with", "numpy", "python", str(CTC_WORKER), str(jf), str(of)], timeout=1800)
    try:
        if r.returncode != 0 or not of.is_file():
            raise cm.CutError("ctc alignment failed: " + (r.stderr or "")[-300:])
        return {c["id"]: c["words"] for c in json.loads(of.read_text())["chunks"]}
    finally:
        jf.unlink(missing_ok=True)
        of.unlink(missing_ok=True)


def snap_to_voice(words: list[dict], lv: list[float], reach: float = 0.12) -> None:
    """A CTC spike sits a little inside its word. A start that follows a pause is moved back to the first voiced frame
    of that run, an end that precedes a pause forward to the last one (within `reach` seconds)."""
    n = int(reach / HOP)
    for w in words:
        i = int(round(w["s"] / HOP))
        j = i
        while j > 0 and i - j < n and lv[min(j - 1, len(lv) - 1)] > THR_DB:
            j -= 1
        if i - j < n and j > 0 and lv[min(j - 1, len(lv) - 1)] <= THR_DB:
            w["s"] = round(j * HOP, 3)
        k = int(round(w["e"] / HOP))
        m = k
        while m < len(lv) and m - k < n and lv[m] > THR_DB:
            m += 1
        if m - k < n and m < len(lv) and lv[m] <= THR_DB:
            w["e"] = round(m * HOP, 3)


MAX_CHUNK_S = 25.0   # whisper reads 30 s windows; a longer chunk loses the words at the seam (a tight cut has no pause)


def split_long(chunks: list[tuple[int, int]], lv: list[float], max_s: float = MAX_CHUNK_S) -> list[tuple[int, int]]:
    """Chunks (10 ms frames) longer than `max_s`, split at the quietest 50 ms in their middle half, until all fit."""
    out, todo, n = [], list(chunks), int(max_s / HOP)
    while todo:
        a, b = todo.pop(0)
        if b - a <= n:
            out.append((a, b))
            continue
        lo, hi = a + (b - a) // 4, b - (b - a) // 4
        m = min(range(lo, hi - 5), key=lambda k: max(lv[k:k + 5])) + 2
        todo[:0] = [(a, m), (m, b)]
    return out


def transcribe_timed(wav16: Path, *, prompt: str = "", workdir: Path | None = None, min_pause: float = 0.6,
                     progress=None, aligner: str = "ctc") -> list[dict]:
    """Words [{w, s, e, chunk}] for a mono 16 kHz WAV. One whisper run per utterance (so each word belongs to a
    known stretch of sound) says WHAT was said; CTC forced alignment says WHEN (the loudness-curve laying is the
    fallback when the aligner cannot run); starts and ends are snapped to the voice and clamped with silencedetect."""
    workdir = workdir or wav16.parent
    samples, sr = cm.read_wav(wav16)
    lv = loudness(samples, sr)
    chunks = split_long(voiced_chunks(lv, min_pause), lv)
    sil = cm.silences(wav16, noise_db=-45.0, min_d=0.05)
    heard: list[tuple[int, int, int, list[str]]] = []
    for ci, (a, b) in enumerate(chunks):
        pad = 0.25
        lo = max(0, int(a * HOP * sr) - int(pad * sr))
        hi = min(len(samples), int(b * HOP * sr) + int(pad * sr))
        clip = workdir / f"_chunk{ci:03d}.wav"
        cm.write_wav(clip, samples[lo:hi], sr)
        ws = cm.whisper_words(clip, prompt=prompt, workdir=workdir)
        clip.unlink(missing_ok=True)
        for f in workdir.glob(f"_chunk{ci:03d}.whisper.*"):
            f.unlink(missing_ok=True)
        toks = [w["w"] for w in ws if re.search(r"[A-Za-z0-9]", w["w"])]
        if toks:
            heard.append((ci, a, b, toks))
        if progress:
            progress(ci + 1, len(chunks))
    ctc: dict[int, list] = {}
    LAST["aligner"] = "loudness-dp"
    if aligner == "ctc" and heard:
        try:
            jobs = [{"id": ci, "start": max(0.0, a * HOP - 0.25), "end": b * HOP + 0.25, "words": toks} for ci, a, b, toks in heard]
            ctc = ctc_align(wav16, jobs, workdir)
            LAST["aligner"] = "ctc-wav2vec2-base-960h"
        except Exception as exc:    # the lay-out fallback keeps the pipeline running; the method is recorded
            print(f"[timing] CTC aligner unavailable ({exc}); words laid on the loudness curve")
            ctc = {}
    out: list[dict] = []
    for ci, a, b, toks in heard:
        spans = ctc.get(ci)
        if not spans or any(s is None for s in spans):
            spans = [list(x) for x in lay_words(lv, toks, a, b)]
        for w, (s, e) in zip(toks, spans):
            out.append({"w": w, "s": round(s, 3), "e": round(e, 3), "chunk": ci})
    snap_to_voice(out, lv)
    return cm.clamp_words(out, sil)
