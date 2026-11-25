"""Brand tokens to CSS for the stills templates. One source: 05-brand/brand.json (a rebrand = edit it, re-render).

Fonts are linked with relative URLs, so an editable source file opens correctly from its own folder and a
changed brand file changes every still on the next build.
"""
from __future__ import annotations

import json
import os
from pathlib import Path

from _lib.paths import engine_root

BRAND_REL = "05-brand/brand.json"


def load_brand(root: Path | None = None) -> dict:
    root = root or engine_root()
    return json.loads((root / BRAND_REL).read_text(encoding="utf-8"))


def font_faces(brand: dict, from_dir: Path, root: Path | None = None) -> str:
    """@font-face rules whose URLs are relative to `from_dir` (the folder of the HTML that links them)."""
    root = root or engine_root()
    t = brand["type"]
    d, body, mono = t["display"], t["body"], t["mono"]
    faces = [
        (d["family"], "normal", "300 700", d["file_normal"]),
        (d["family"], "italic", "300 700", d["file_italic"]),
        (body["family"], "normal", "100 900", body["file"]),
        (mono["family"], "normal", "100 700", mono["file"]),
    ]
    out = []
    for fam, style, weight, rel in faces:
        # brand.json names files as assets/fonts/...; the real files live in 05-brand/fonts/
        name = Path(rel).name
        target = root / "05-brand" / "fonts" / name
        if not target.is_file():
            raise FileNotFoundError(f"font file missing: {target}")
        url = Path(os.path.relpath(target, from_dir)).as_posix()
        out.append(f'@font-face{{font-family:"{fam}";font-style:{style};font-weight:{weight};'
                   f'src:url("{url}") format("woff2");font-display:block}}')
    return "\n".join(out)


def tokens_css(brand: dict) -> str:
    c, t, r = brand["color"], brand["type"], brand["radius"]
    lines = [f"--{k.replace('_', '-')}:{v};" for k, v in c.items()]
    lines += [
        f'--font-display:"{t["display"]["family"]}","{t["display"]["fallback"]}",serif;',
        f'--font-body:"{t["body"]["family"]}",system-ui,sans-serif;',
        f'--font-mono:"{t["mono"]["family"]}",ui-monospace,monospace;',
        f'--mono-track:{t["mono"]["tracking_em"]}em;',
        f'--r-action:{r["action"]}px;--r-card:{r["card"]}px;',
        f'--display-weight:{t["display"]["weight"]};',
        f'--body-weight:{t["body"]["weight"]};--body-strong:{t["body"]["weight_strong"]};',
    ]
    return ":root{" + "".join(lines) + "}"


def css_block(brand: dict, from_dir: Path, root: Path | None = None) -> str:
    return font_faces(brand, from_dir, root) + "\n" + tokens_css(brand)


def hex_to_rgb(h: str) -> tuple[int, int, int]:
    h = h.lstrip("#")
    return int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16)


def contrast(fg: str, bg: str) -> float:
    def lum(rgb):
        out = []
        for v in rgb:
            s = v / 255
            out.append(s / 12.92 if s <= 0.03928 else ((s + 0.055) / 1.055) ** 2.4)
        return 0.2126 * out[0] + 0.7152 * out[1] + 0.0722 * out[2]
    a, b = lum(hex_to_rgb(fg)), lum(hex_to_rgb(bg))
    hi, lo = max(a, b), min(a, b)
    return (hi + 0.05) / (lo + 0.05)
