"""Word-safe cut points (Devin, 2026-11-20: "it would make more sense if the last word was finished. It's been
completely cut off in most of these").

Two faults clipped words in phone footage:
1. `quiet_point` looked at one 20 ms window against a fixed -48 dBFS. A phone room sits near -50 dBFS, so no point
   passed. When none passed, it returned the asked time anyway, which was often in the tail of the last word.
2. The `--range` edges given to `cut assemble` were hard cuts with no check at all.

The rules here, in one place:
* Silence is measured against the clip's own floor: the threshold is the higher of -48 dBFS and floor + 6 dB.
* A cut point is quiet only when a whole window around it (QUIET_WIN) is under the threshold, not one frame.
* An out point searches forward first (let the word finish), an in point backward first (keep the word's onset).
* When no quiet point exists in the allowed span, the quietest point is used and the cut is marked not in silence,
  so QC fails. The asked time is never returned unchecked.
* A range end that lands in a word moves forward to the first quiet run after it. It stops there, so it never pulls
  in the next word (an "um", "so", "and"). It moves forward only when the word was already under way (MID_WORD); a word
  that only starts at the asked end belongs to what was left out, so the end moves back to the pause before it. So does
  an end with no quiet run in reach.
* Connected speech often has no full pause in reach. Then a range edge may sit in a gap between two words (floor +
  10 dB for 60 ms: the word has ended, the next has not begun), and the edge is recorded as "word-gap".
"""
from __future__ import annotations

FPS = 30
HOP = 0.01
SILENT_DB = -48.0
FLOOR_MARGIN = 6.0     # dB over the clip's floor that still counts as silence
QUIET_WIN = 0.03       # half-width of the window that must be quiet around a cut
RUN_MIN = 0.12         # a pause between words is at least this long
OUT_REACH = 1.2        # how far a range end may move forward to let the word finish
IN_REACH = 0.6         # how far a range start may move back to keep a word's onset
GAP_MARGIN = 10.0      # dB over the floor for a gap between two words in connected speech (no full pause)
GAP_MIN = 0.06         # such a gap is at least this long
END_AIR = 0.15         # a range end sits this far into the pause after the word: the next clip follows with no air
MID_WORD = 0.15        # voiced this long before a range end: the word was under way and may finish


def to_grid(t: float) -> float:
    return round(round(t * FPS) / FPS, 6)


def floor_db(lv: list[float]) -> float:
    vals = sorted(v for v in lv if v > -119)
    return vals[len(vals) // 10] if vals else -120.0


def threshold(lv: list[float]) -> float:
    """The silence threshold for this source: -48 dBFS, or floor + 6 dB in a louder room. Capped at -36 dBFS."""
    return round(min(-36.0, max(SILENT_DB, floor_db(lv) + FLOOR_MARGIN)), 1)


def peak(lv: list[float], t: float, half: float = QUIET_WIN) -> float:
    a = max(0, int(round((t - half) / HOP)))
    b = min(len(lv), int(round((t + half) / HOP)) + 1)
    return max(lv[a:b]) if b > a else -120.0


def is_quiet(lv: list[float], t: float, thr: float) -> bool:
    return peak(lv, t) <= thr


def _grid_span(lo: float, hi: float) -> list[float]:
    a, b = int(round(lo * FPS - 1e-6 + 0.4999)), int(hi * FPS + 1e-6)
    return [round(k / FPS, 6) for k in range(a, b + 1)]


def point(lv: list[float], t: float, lo: float, hi: float, thr: float, *, prefer: str) -> tuple[float, bool]:
    """(grid time, quiet) inside [lo, hi]. `prefer` "later" for an out point (search forward from t first), "earlier"
    for an in point. Never returns an unchecked time: without a quiet one, the quietest grid time in the span."""
    span = _grid_span(lo, hi)
    if not span:
        g = to_grid(min(max(t, lo), hi))
        return g, is_quiet(lv, g, thr)
    g = to_grid(t)
    if prefer == "later":
        order = [c for c in span if c >= g - 1e-6] + [c for c in reversed(span) if c < g - 1e-6]
    else:
        order = [c for c in reversed(span) if c <= g + 1e-6] + [c for c in span if c > g + 1e-6]
    for c in order:
        if is_quiet(lv, c, thr):
            return c, True
    best = min(span, key=lambda c: (peak(lv, c), abs(c - g)))
    return best, False


def quiet_runs(lv: list[float], thr: float, lo: float, hi: float, min_len: float = RUN_MIN) -> list[tuple[float, float]]:
    """[(start, end)] seconds of stretches inside [lo, hi] where every frame is under `thr` for at least `min_len`."""
    out, i0 = [], None
    a, b = max(0, int(lo / HOP)), min(len(lv), int(hi / HOP) + 1)
    for i in range(a, b):
        if lv[i] <= thr:
            if i0 is None:
                i0 = i
        elif i0 is not None:
            if (i - i0) * HOP >= min_len:
                out.append((i0 * HOP, i * HOP))
            i0 = None
    if i0 is not None and (b - i0) * HOP >= min_len:
        out.append((i0 * HOP, b * HOP))
    return out


def gap_threshold(lv: list[float]) -> float:
    return round(min(-38.0, max(SILENT_DB, floor_db(lv) + GAP_MARGIN)), 1)


def _tiers(lv: list[float], thr: float):
    """(name, threshold, min length): a full pause first, then a gap between words of connected speech."""
    return (("silence", thr, RUN_MIN), ("word-gap", max(thr, gap_threshold(lv)), GAP_MIN))


def _first_run(lv, thr, lo, hi, last: bool):
    """The run nearest the asked edge (the last one in [lo, hi] when moving back, the first when moving forward), of
    either tier: a near gap between words keeps more of what was said than a far full pause. Same place: silence wins."""
    found = []
    for rank, (name, t, n) in enumerate(_tiers(lv, thr)):
        for run in quiet_runs(lv, t, lo, hi, n):
            found.append((-run[1] if last else run[0], rank, name, run, n))
    if not found:
        return None, None, None
    _, _, name, run, n = min(found)
    return name, run, n


def _containing(lv, thr, t):
    """A run of either tier that already holds `t` (the edge sits in a dip just before or after a word)."""
    for name, th, n in _tiers(lv, thr):
        for s, e in quiet_runs(lv, th, max(0.0, t - 0.5), t + 0.5, n):
            if s - 1e-6 <= t <= e + 1e-6:
                return name, (s, e), n
    return None, None, None


def _dip(lv, lo, hi):
    """The quietest 30 ms in [lo, hi]: the best a cut can do in speech with no gap. The edge stays marked not quiet."""
    a, b = max(0, int(lo / HOP)), min(len(lv) - 3, int(hi / HOP))
    if b <= a:
        return None
    i = min(range(a, b), key=lambda k: max(lv[k:k + 3]))
    return to_grid((i + 1.5) * HOP)


def snap_range(lv: list[float], a: float, b: float, dur: float, thr: float) -> dict:
    """A kept range [a, b] of one clip, moved so neither edge sits in a word. Returns {a, b, a_quiet, b_quiet, moved};
    a_quiet / b_quiet name what the edge sits in: "silence", "word-gap" (connected speech, the word has ended) or False."""
    gap = max(thr, gap_threshold(lv))
    na, a_ok = a, ("silence" if is_quiet(lv, a, thr) else False)
    if not a_ok:
        name, run, n = _containing(lv, thr, a)
        if run:                                    # already in a dip: move inside it, just before the voice
            s0, e0 = run
            na, a_ok = to_grid(max(s0 + min(QUIET_WIN, n / 2), min(a, e0 - min(QUIET_WIN, n / 2)))), name
    if not a_ok:
        # move back only for a word that mostly lies inside the range (voiced MID_WORD after a)
        i = max(0, int(a / HOP))
        while i < len(lv) and lv[i] > gap:
            i += 1
        mostly_in = i * HOP - a >= MID_WORD
        name, run, n = _first_run(lv, thr, max(0.0, a - IN_REACH), a, last=True) if mostly_in else (None, None, None)
        if run:                                    # back to the pause before the word, just before the voice starts
            s, e = run
            na, a_ok = to_grid(max(s + min(QUIET_WIN, n / 2), e - min(0.08, n / 2))), name
        else:
            name, run, n = _first_run(lv, thr, a, min(b - 0.2, a + IN_REACH), last=False)
            if run:                                # no pause behind: start after the word instead
                s, e = run
                na, a_ok = to_grid(min(e - min(QUIET_WIN, n / 2), s + min(0.08, n / 2))), name
            else:
                d = _dip(lv, a - (0.4 if mostly_in else 0.0), a + 0.4)
                na = d if d is not None else na
    nb, b_ok = b, ("silence" if is_quiet(lv, b, thr) else False)
    if not b_ok:
        name, run, n = _containing(lv, thr, b)
        if run:                                    # already in a dip: move inside it, just after the voice
            s0, e0 = run
            nb, b_ok = to_grid(min(e0 - min(QUIET_WIN, n / 2), max(b, s0 + END_AIR))), name
    if not b_ok:
        # A range end often guards something left out on purpose (a money claim, a third party). Only a word that was
        # already under way at the asked end (voiced for MID_WORD before it) may finish; a word that only starts there
        # belongs to the left-out part, so the end moves back to the pause before it.
        i = min(len(lv) - 1, int(b / HOP))
        while i > 0 and lv[i - 1] > gap:
            i -= 1
        under_way = b - i * HOP >= MID_WORD
        name, run, n = _first_run(lv, thr, b, min(dur, b + OUT_REACH), last=False) if under_way else (None, None, None)
        if run:                                    # the word finishes; cut in the first pause after it, before any next word
            s, e = run
            nb, b_ok = to_grid(min(e - min(QUIET_WIN, n / 2), s + END_AIR)), name
        else:
            name, run, n = _first_run(lv, thr, max(na + 0.2, b - OUT_REACH), b, last=True)
            if run:                                # no pause ahead in reach: end in the pause before the word
                s, e = run
                nb, b_ok = to_grid(max(s + min(QUIET_WIN, n / 2), min(e - min(QUIET_WIN, n / 2), s + END_AIR))), name
            else:                                  # continuous speech: the quietest moment, still marked not quiet
                d = _dip(lv, b - 0.4, (b + 0.4) if under_way else b)
                nb = d if d is not None else nb
    na, nb = round(na, 3), round(nb, 3)
    return {"a": na, "b": nb, "a_quiet": a_ok, "b_quiet": b_ok, "moved": [round(na - a, 3), round(nb - b, 3)]}
