"""Fill the stills templates, write the editable sources and render PNGs with agent-browser.

The page is the source of truth: text is real HTML text, so the DOM audit (render.AUDIT_JS) reads the
words, sizes and boxes that the PNG shows. The audit is written next to the PNG, keyed by the PNG's hash.
"""
from __future__ import annotations

import html
import json
import re
import uuid
from pathlib import Path

from _lib.paths import engine_root

from . import procs, tokens

CAROUSEL_SIZE = (1080, 1350)
COVER_SIZE = (1080, 1920)
CENTRE_ZONE = {"x": [0, 1080], "y": [285, 1635]}      # the 1080x1350 centre of a 1080x1920 cover
MARGIN = 90

_PH_RAW = re.compile(r"\{\{\{\s*(\w+)\s*\}\}\}")
_PH = re.compile(r"\{\{\s*(\w+)\s*\}\}")
_ACCENT = re.compile(r"\*([^*\n]+)\*")


def fill(template: str, values: dict) -> str:
    """{{name}} is HTML-escaped, {{{name}}} is raw. A placeholder with no value is an error."""
    def raw(m):
        if m.group(1) not in values:
            raise KeyError(f"template placeholder {m.group(1)} has no value")
        return str(values[m.group(1)])

    def esc(m):
        if m.group(1) not in values:
            raise KeyError(f"template placeholder {m.group(1)} has no value")
        return html.escape(str(values[m.group(1)]), quote=True)
    return _PH.sub(esc, _PH_RAW.sub(raw, template))


def inline(text: str) -> str:
    """Escape, then turn *word* into the accent <em>. One accent marker pair per phrase is the style."""
    return _ACCENT.sub(lambda m: f"<em>{m.group(1)}</em>", html.escape(text, quote=False))


def plain(text: str) -> str:
    return text.replace("*", "")


# ---- carousel ----------------------------------------------------------------------------------
def _cells(total: int, full: int = 0, open_: int = 0) -> str:
    out = []
    for i in range(total):
        cls = "cell full" if i < full else ("cell open" if i < full + open_ else "cell")
        out.append(f'<i class="{cls}"></i>')
    return "".join(out)


def _rows(rows: list[dict]) -> str:
    return "\n".join(f'<div class="row"><span class="lab" data-role="label">{html.escape(r["label"])}</span>'
                     f'<span class="num" data-role="number">{html.escape(str(r["num"]))}</span></div>' for r in rows)


def carousel_body(slide: dict) -> dict:
    lay = slide["layout"]
    if lay == "hook":
        return {"headline": inline(slide["headline"]), "body": inline(slide["body"]), "cells": _cells(45, full=45)}
    if lay == "rows":
        return {"headline": inline(slide["headline"]), "rows": _rows(slide["rows"])}
    if lay == "stats":
        a, b = slide["stats"]
        return {"a_num": a["num"], "a_label": a["label"], "b_num": b["num"], "b_label": b["label"],
                "body": inline(slide["body"])}
    if lay == "zero":
        return {"num": slide["num"], "headline": inline(slide["headline"]), "body": inline(slide["body"])}
    if lay == "tally":
        return {"headline": inline(slide["headline"]), "cells": _cells(45, full=44, open_=1),
                "body": inline(slide["body"])}
    if lay == "question":
        return {"headline": inline(slide["headline"])}
    raise ValueError(f"unknown carousel layout {lay!r}")


def carousel_html(slide: dict, index: int, total: int, kicker: str, out_dir: Path, root: Path | None = None) -> str:
    root = root or engine_root()
    tdir = root / "06-templates/stills/carousel-v1"
    brand = tokens.load_brand(root)
    layout_tpl = (tdir / "layouts" / f"{slide['layout']}.html").read_text(encoding="utf-8")
    body = fill(layout_tpl, carousel_body(slide))
    seam = slide.get("seam")
    progress = "".join(f'<i class="{"now" if n == index else ("done" if n < index else "")}"></i>'
                       for n in range(1, total + 1))
    return fill((tdir / "template.html").read_text(encoding="utf-8"), {
        "title": f"Slide {index} of {total}: {plain(slide.get('headline', slide.get('num', '')))}",
        "tokens_css": tokens.css_block(brand, out_dir, root),
        "style_css": (tdir / "style.css").read_text(encoding="utf-8"),
        "layout": slide["layout"], "index": index, "total": total, "kicker": kicker,
        "index_label": f"{index:02d}/{total:02d}",
        "seam": f'<div class="seam {seam}" aria-hidden="true"></div>' if seam else "",
        "body": body, "progress": progress,
    })


# ---- cover -------------------------------------------------------------------------------------
COVER_VARS = {"num-size": r"\d{2,4}(?:\.\d+)?px", "num-gap": r"\d{1,3}(?:\.\d+)?px", "ln-size": r"\d{2,3}(?:\.\d+)?px",
              "cover-weight": r"[1-9]00"}


class UnsafeSource(ValueError):
    pass


def checked_vars(v: object) -> dict:
    """Cover variables go into a <style> block. Only the named layout variables, each with a plain number
    value, are accepted; any other name or value (markup, braces, quotes, url(), content) is refused."""
    if not isinstance(v, dict):
        raise UnsafeSource(f"cover vars must be an object, not {type(v).__name__}")
    out = {}
    for k, val in v.items():
        pat = COVER_VARS.get(k)
        if pat is None:
            raise UnsafeSource(f"cover var {k!r} is not allowed (allowed: {', '.join(sorted(COVER_VARS))})")
        if not isinstance(val, str) or not re.fullmatch(pat, val):
            raise UnsafeSource(f"cover var {k!r} has value {val!r}; it must match {pat}")
        out[k] = val
    return out


def cover_html(cover: dict, index: int, out_dir: Path, root: Path | None = None) -> str:
    root = root or engine_root()
    tdir = root / "06-templates/stills/cover-v1"
    brand = tokens.load_brand(root)
    parts = []
    if cover.get("num"):
        parts.append(f'<span class="num">{html.escape(cover["num"])}</span>')
    for ln in cover["lines"]:
        parts.append(f'<span class="ln">{inline(ln)}</span>')
    css_vars = ";".join(f"--{k}:{val}" for k, val in checked_vars(cover.get("vars", {})).items())
    graphic = '<div class="phone" data-decor="phone-outline" aria-hidden="true"></div>' if cover.get("graphic") == "phone-outline" else ""
    return fill((tdir / "template.html").read_text(encoding="utf-8"), {
        "title": f"Cover {index}: {cover['title']}",
        "tokens_css": tokens.css_block(brand, out_dir, root),
        "style_css": (tdir / "style.css").read_text(encoding="utf-8"),
        "vars": css_vars, "index": index, "kicker": cover["kicker"], "footer": cover["footer"],
        "title_html": "".join(parts), "graphic": graphic,
    })


# ---- browser -----------------------------------------------------------------------------------
AUDIT_JS = r"""
(async () => {
  await document.fonts.ready;
  const root = document.getElementById('slide') || document.getElementById('cover');
  const norm = s => s.replace(/\s+/g, ' ').trim();
  const rr = b => [Math.round(b.left), Math.round(b.top), Math.round(b.right), Math.round(b.bottom)];
  const r = e => rr(e.getBoundingClientRect());
  const alphaOf = c => { const m = c.match(/rgba?\(([^)]*)\)/); if (!m) return 1; const p = m[1].split(',').map(x => parseFloat(x)); return p.length > 3 ? p[3] : 1; };
  const effAlpha = el => { let a = 1; for (let e = el; e && e !== document.documentElement; e = e.parentElement) { a *= parseFloat(getComputedStyle(e).opacity); } return a; };
  const groups = [...root.querySelectorAll('.row, .stat')];
  const blocks = [...root.querySelectorAll('[data-role]')].map(e => {
    const g = e.closest('.row, .stat');
    return {role: e.getAttribute('data-role'), text: norm(e.innerText), rect: r(e),
      size: parseFloat(getComputedStyle(e).fontSize), group: g ? groups.indexOf(g) : null,
      overflow: ((e.clientWidth > 0 && e.scrollWidth > e.clientWidth + 1) ||
                 (e.clientHeight > 0 && e.scrollHeight > e.clientHeight + 1 && getComputedStyle(e).overflowY !== 'visible'))};   // wider than its box, or clipped; tight display line-height alone is not clipping
  });
  const runs = [];
  const walker = document.createTreeWalker(root, NodeFilter.SHOW_TEXT);
  let n;
  while ((n = walker.nextNode())) {
    const t = norm(n.textContent);
    if (!t) continue;
    const el = n.parentElement, cs = getComputedStyle(el);
    const range = document.createRange(); range.selectNodeContents(n);
    const b = range.getBoundingClientRect();
    const host = el.closest('[data-role]');
    runs.push({text: t, size: parseFloat(cs.fontSize), weight: cs.fontWeight, color: cs.color,
               alpha: Math.round(alphaOf(cs.color) * effAlpha(el) * 1000) / 1000,
               visible: cs.visibility !== 'hidden' && cs.display !== 'none',
               family: cs.fontFamily.split(',')[0].replace(/["']/g, ''),
               role: host ? host.getAttribute('data-role') : null,
               rect: rr(b)});
  }
  // generated content (::before / ::after) is text the DOM walk cannot see: list every one that is not empty
  const pseudo = [];
  for (const e of [root, ...root.querySelectorAll('*')]) {
    for (const w of ['::before', '::after']) {
      const c = getComputedStyle(e, w).content;
      if (c && c !== 'none' && c !== 'normal' && c !== '""' && c !== "''") pseudo.push({el: e.className || e.tagName, which: w, content: c});
    }
  }
  const decor = [...root.querySelectorAll('[data-decor]')].map(e => ({name: e.getAttribute('data-decor'), rect: r(e)}));
  const fonts = [...document.fonts].filter(f => f.status === 'loaded').map(f => f.family.replace(/["']/g, '') + ' ' + f.style);
  return JSON.stringify({w: innerWidth, h: innerHeight, blocks, runs, pseudo, decor, fonts_loaded: fonts,
    fonts_ok: document.fonts.check('300 40px "Lyondisplay App"') && document.fonts.check('500 40px Inter') && document.fonts.check('500 40px "Roboto Mono"')});
})()
"""


class BrowserError(RuntimeError):
    pass


def _ab(session: str, *args: str, stdin: str | None = None, timeout: float = 90.0) -> str:
    cmd = ["agent-browser", "--session", session, *args]
    r = procs.run(cmd, input=stdin, timeout=timeout)
    if r.returncode != 0:
        raise BrowserError(f"agent-browser {args[0]} failed: {(r.stderr or r.stdout).strip()[:300]}")
    return r.stdout


def render_pages(jobs: list[tuple[Path, Path, tuple[int, int]]]) -> list[dict]:
    """jobs = [(html, png, (w, h))]. Returns one audit dict per job (same order). Own session, closed after."""
    session = "stills-" + uuid.uuid4().hex[:8]
    audits: list[dict] = []
    try:
        for src, dst, (w, h) in jobs:
            _ab(session, "set", "viewport", str(w), str(h))
            _ab(session, "open", src.resolve().as_uri())
            out = _ab(session, "eval", "--stdin", stdin=AUDIT_JS)
            line = out.strip().splitlines()[-1] if out.strip() else ""
            try:
                val = json.loads(line)
                audit = json.loads(val) if isinstance(val, str) else val
            except json.JSONDecodeError as exc:
                raise BrowserError(f"audit output is not JSON for {src.name}: {line[:120]}") from exc
            dst.parent.mkdir(parents=True, exist_ok=True)
            _ab(session, "screenshot", str(dst.resolve()))
            audits.append(audit)
    finally:
        procs.run(["agent-browser", "--session", session, "close"], timeout=30)
    return audits


def png_size(path: Path) -> tuple[int, int]:
    with open(path, "rb") as fh:
        head = fh.read(24)
    if head[:8] != b"\x89PNG\r\n\x1a\n" or head[12:16] != b"IHDR":
        raise ValueError(f"{path} is not a PNG")
    return int.from_bytes(head[16:20], "big"), int.from_bytes(head[20:24], "big")
