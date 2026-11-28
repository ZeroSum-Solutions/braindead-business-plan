"""Plain, pure statistics helpers (SS-041, ZAB-162): noise band, change verdict, facts-accuracy check.

Standard library only. Nothing here reads files or the network, and no command calls it yet."""
import unicodedata
from math import sqrt

Z95 = 1.96  # two-sided 95 percent
EPS = 1e-9  # intervals that only touch (up to float error) count as overlapping


def wilson_interval(successes, n, z=Z95):
    """Wilson score interval (low, high) for a proportion of `successes` out of `n`.
    centre = (p + z^2/2n) / (1 + z^2/n); half = z * sqrt(p(1-p)/n + z^2/4n^2) / (1 + z^2/n).
    n == 0 gives the whole range (0.0, 1.0): no data, no claim. Bounds are clamped to [0, 1]."""
    if n < 0 or successes < 0 or successes > n:
        raise ValueError(f"need 0 <= successes <= n, got {successes}/{n}")
    if n == 0:
        return (0.0, 1.0)
    p = successes / n
    denom = 1 + z * z / n
    centre = (p + z * z / (2 * n)) / denom
    half = z * sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / denom
    return (max(0.0, centre - half), min(1.0, centre + half))


def noise_band(successes, n, z=Z95):
    """The rate with its Wilson interval: {"rate", "low", "high", "n"}. `rate` is None when n == 0."""
    low, high = wilson_interval(successes, n, z)
    return {"rate": successes / n if n else None, "low": low, "high": high, "n": n}


def change_verdict(old, new, z=Z95):
    """Compare two runs' rates. `old` and `new` are (successes, n) pairs.
    "improved" when the new interval lies wholly above the old one, "worse" when wholly below,
    otherwise "within noise" (the intervals overlap or touch, or either run has no samples)."""
    lo_old, hi_old = wilson_interval(*old, z=z)
    lo_new, hi_new = wilson_interval(*new, z=z)
    if lo_new > hi_old + EPS:
        return "improved"
    if hi_new < lo_old - EPS:
        return "worse"
    return "within noise"


def _norm(value):
    """NFKC and casefold; keep letters (any script) and digits, and keep "." or "," only between two digits,
    so $19.99 and $1999 differ while spacing, symbols and other punctuation are ignored."""
    t = unicodedata.normalize("NFKC", str(value)).casefold()
    out = []
    for i, ch in enumerate(t):
        if ch.isalnum() or (ch in ".," and 0 < i < len(t) - 1 and t[i - 1].isdigit() and t[i + 1].isdigit()):
            out.append(ch)
    return "".join(out)


def facts_accuracy(observed, verified):
    """Compare facts an engine stated (`observed`) with verified facts (`verified`), both {name: value}.
    A value is compared after Unicode, case, spacing and punctuation are normalized (see `_norm`); a verified value may be a list of
    accepted spellings. Returns lists of names:
      correct      stated and equal to the verified value
      wrong        stated and different from the verified value (the only finding a report may call wrong)
      unverified   stated, but no verified fact exists to compare (never counted as wrong)
      not_stated   verified, but the engine did not state it
    plus `checked` (correct + wrong) and `accuracy` (correct / checked, None when nothing was checked).
    Text matching is strict on purpose: a person reads each "wrong" before it leaves the building."""
    correct, wrong, unverified = [], [], []
    for name in sorted(observed):
        if name not in verified:
            unverified.append(name)
            continue
        want = verified[name]
        accepted = {_norm(v) for v in (want if isinstance(want, (list, tuple, set)) else [want])}
        (correct if _norm(observed[name]) in accepted else wrong).append(name)
    not_stated = sorted(set(verified) - set(observed))
    checked = len(correct) + len(wrong)
    return {"correct": correct, "wrong": wrong, "unverified": unverified, "not_stated": not_stated,
            "checked": checked, "accuracy": len(correct) / checked if checked else None}
