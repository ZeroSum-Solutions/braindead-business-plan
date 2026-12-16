"""Confirm a contrast finding against the picture of the page.

Styles say what colour text and its background were *set* to. They miss what is actually behind the text when that
is a picture, a gradient, a canvas or a layer placed there by position. So a low-contrast finding from styles is
checked on the screenshot: the two main colours inside the element's box are read from the pixels, and the finding
stands only if they really are too close. Needs ffmpeg; without it (or beyond the screenshot's height) the finding
is kept and marked as not confirmed on the picture.
"""
import shutil
import subprocess

from . import colour


def main_colours(png, rect, scale=1, run=None):
    """(background, text) as RGB tuples read from the element's box, or None. Background is the most common colour;
    text is the colour furthest from it in lightness that covers at least 2% of the box."""
    x, y, w, h = [int(round(v * scale)) for v in rect]
    if w < 4 or h < 4 or x < 0 or y < 0:
        return None
    ff = shutil.which("ffmpeg")
    if not run and not ff:
        return None
    ow, oh = min(64, w), min(32, h)
    run = run or (lambda: subprocess.run([ff, "-v", "error", "-i", png, "-vf", f"crop={w}:{h}:{x}:{y},scale={ow}:{oh}", "-frames:v", "1", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"],
                                         capture_output=True, timeout=30).stdout)
    raw = run()
    if len(raw) < 3 * 16:
        return None
    counts = {}
    for i in range(0, len(raw) - 2, 3):
        k = (raw[i] // 16 * 16 + 8, raw[i + 1] // 16 * 16 + 8, raw[i + 2] // 16 * 16 + 8)
        counts[k] = counts.get(k, 0) + 1
    total = sum(counts.values())
    bg = max(counts, key=counts.get)
    rest = [k for k, n in counts.items() if n / total >= 0.02 and k != bg]
    if not rest:
        return (bg + (1.0,), None)
    fg = max(rest, key=lambda k: colour.ratio(k + (1.0,), bg + (1.0,)))
    return (bg + (1.0,), fg + (1.0,))


def confirm_low_contrast(hits, shot_path, viewport, max_height=12000, run=None):
    """Split style-based contrast hits into (confirmed, cleared, unseen).
    - cleared: the picture shows at least the contrast the text needs.
    - unseen: the picture shows one flat colour where the styles put the text, so the text was not drawn there when
      the page was captured (a hidden slide, a state mid-animation). Not a contrast failure; a person checks.
    - confirmed: the picture agrees, or could not be read (no ffmpeg, or below the screenshot's height); these say which."""
    scale = 2 if viewport[0] <= 480 else 1
    confirmed, cleared, unseen = [], [], []
    for h in hits:
        need = 3.0 if "needs 3:1" in h.get("detail", "") else 4.5
        rect = h.get("rect")
        seen = main_colours(shot_path, rect, scale, run) if rect and shot_path and rect[1] + rect[3] <= max_height else None
        if not seen:
            confirmed.append(dict(h, detail=h["detail"] + " (from the page's styles; not confirmed on the picture)"))
            continue
        if seen[1] is None:
            unseen.append(h)
            continue
        r = colour.ratio(seen[1], seen[0])
        if r >= need * 0.92:   # the picture is anti-aliased and bucketed: allow a small margin
            cleared.append(h)
        else:
            confirmed.append(dict(h, detail=f"contrast about {r:.1f}:1 on the page as drawn, needs {need:g}:1"))
    return confirmed, cleared, unseen
