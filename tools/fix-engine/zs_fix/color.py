"""WCAG contrast maths and the contrast fixer: the closest colour to the brand colour that passes (ZAB-212).

The fixer keeps the hue and saturation of the text colour and moves only its lightness, darker or lighter, by the
smallest step that reaches the target ratio, so the brand still reads as the brand.
"""
import colorsys
import re

HEX = re.compile(r"#([0-9a-f]{3}|[0-9a-f]{6})\b", re.I)


def parse(c):
    """'#abc', '#aabbcc' or 'rgb(r, g, b)' -> (r, g, b) in 0..255, or None."""
    c = (c or "").strip().lower()
    m = HEX.fullmatch(c)
    if m:
        h = m.group(1)
        if len(h) == 3:
            h = "".join(x * 2 for x in h)
        return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))
    m = re.fullmatch(r"rgba?\(\s*(\d+)\s*,\s*(\d+)\s*,\s*(\d+)(?:\s*,\s*[\d.]+)?\s*\)", c)
    if m:
        return tuple(min(255, int(x)) for x in m.groups())
    return None


def hexof(rgb):
    return "#" + "".join(f"{max(0, min(255, round(v))):02x}" for v in rgb)


def _lin(v):
    v = v / 255
    return v / 12.92 if v <= 0.04045 else ((v + 0.055) / 1.055) ** 2.4


def luminance(rgb):
    r, g, b = (_lin(v) for v in rgb)
    return 0.2126 * r + 0.7152 * g + 0.0722 * b


def ratio(a, b):
    la, lb = sorted((luminance(a), luminance(b)), reverse=True)
    return (la + 0.05) / (lb + 0.05)


def fix(fg, bg, target=4.5):
    """The closest passing text colour, or None if the pair already passes. Returns (hex, new_ratio)."""
    if ratio(fg, bg) >= target:
        return None
    h, l, s = colorsys.rgb_to_hls(*(v / 255 for v in fg))
    best = None
    for direction in (-1, 1):
        for step in range(1, 101):
            nl = l + direction * step / 100
            if not 0 <= nl <= 1:
                break
            cand = tuple(v * 255 for v in colorsys.hls_to_rgb(h, nl, s))
            r = ratio(cand, bg)
            if r >= target:
                if best is None or step < best[0]:
                    best = (step, hexof(cand), round(r, 2))
                break
    if best is None:   # neither direction gets there with this hue: fall back to black or white
        black, white = (0, 0, 0), (255, 255, 255)
        c = black if ratio(black, bg) >= ratio(white, bg) else white
        return hexof(c), round(ratio(c, bg), 2)
    return best[1], best[2]


EXPLAIN = re.compile(r"foreground colou?r:\s*(#[0-9a-f]{3,6}|rgba?\([^)]*\)).*?background colou?r:\s*(#[0-9a-f]{3,6}|rgba?\([^)]*\))"
                     r".*?(?:expected contrast ratio of\s*([\d.]+))?", re.I | re.S)


def parse_explanation(text):
    """Lighthouse's color-contrast explanation -> (fg, bg, target) or None."""
    m = EXPLAIN.search(text or "")
    if not m:
        return None
    fg, bg = parse(m.group(1)), parse(m.group(2))
    t = re.search(r"expected contrast ratio of\s*([\d.]+)", text or "", re.I)
    if not fg or not bg:
        return None
    return fg, bg, float(t.group(1)) if t else 4.5
