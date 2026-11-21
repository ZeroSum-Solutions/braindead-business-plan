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


def snap_range(lv: list[float], a: float, b: float, dur: float, thr: float) -> dict:
    """A kept range [a, b] of one clip, moved so neither edge sits in a word. Returns {a, b, a_quiet, b_quiet, moved}."""
    na, a_ok = a, is_quiet(lv, a, thr)
    if not a_ok:
        # mirror of the end rule: move back only for a word that mostly lies inside the range (voiced MID_WORD after a)
        i = max(0, int(a / HOP))
        while i < len(lv) and lv[i] > thr:
            i += 1
        mostly_in = i * HOP - a >= MID_WORD
        runs = quiet_runs(lv, thr, max(0.0, a - IN_REACH), a) if mostly_in else []
        if runs:                                   # back to the pause before the word, just before the voice starts
            s, e = runs[-1]
            na, a_ok = to_grid(max(s + QUIET_WIN, e - 0.08)), True
        else:
            runs = quiet_runs(lv, thr, a, min(b - 0.2, a + IN_REACH))
            if runs:                               # no pause behind: start after the word instead
                s, e = runs[0]
                na, a_ok = to_grid(min(e - QUIET_WIN, s + 0.08)), True
    nb, b_ok = b, is_quiet(lv, b, thr)
    if not b_ok:
        # A range end often guards something left out on purpose (a money claim, a third party). Only a word that was
        # already under way at the asked end (voiced for MID_WORD before it) may finish; a word that only starts there
        # belongs to the left-out part, so the end moves back to the pause before it.
        i = min(len(lv) - 1, int(b / HOP))
        while i > 0 and lv[i - 1] > thr:
            i -= 1
        under_way = b - i * HOP >= MID_WORD
        runs = quiet_runs(lv, thr, b, min(dur, b + OUT_REACH)) if under_way else []
        if runs:                                   # the word finishes; cut in the first pause after it, before any next word
            s, e = runs[0]
            nb, b_ok = to_grid(min(e - QUIET_WIN, s + 0.12)), True
        else:
            runs = quiet_runs(lv, thr, max(na + 0.2, b - OUT_REACH), b)
            if runs:                               # no pause ahead in reach: end in the pause before the word
                s, e = runs[-1]
                nb, b_ok = to_grid(max(s + QUIET_WIN, min(e - QUIET_WIN, s + 0.12))), True
    na, nb = round(na, 3), round(nb, 3)
    return {"a": na, "b": nb, "a_quiet": a_ok, "b_quiet": b_ok, "moved": [round(na - a, 3), round(nb - b, 3)]}
