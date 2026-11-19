"""D7: twelve motion blocks. Files, real references, five 1080x1920 frames, a LIVE `npx hyperframes@0.9.70 check` run by this check per block
on a scratch stage built from a scratch copy, an independent tween scan, brand tokens (a sync of a scratch copy changes nothing), a LIVE rebrand
render per block (saved frames that drift from a fresh render fail), the Day 1 block count, and the blind panel on the stills pack."""
import json
import re
import shutil
import struct
from urllib.parse import urlparse

from verify import checklib, daylib

M = "06-templates/motion"
EXPECT = ["checklist-reveal", "counter", "day-label", "end-question", "hook-title", "lower-third",
          "name-reveal", "quote-card", "screen-frame-zoom", "split-compare", "timeline", "word-caption"]
MB = f"{M}/_tools/mb"
HF = "hyperframes@0.9.70"
RESERVED = re.compile(r"(^|\.)(example\.(com|net|org)|invalid|test|example|localhost|local)$", re.I)


def real_url(u):
    """An https URL with a public-looking host (not a reserved example, test or local name, not a bare IP)."""
    try:
        h = urlparse(str(u)).hostname or ""
    except ValueError:
        return False
    return str(u).startswith("https://") and "." in h and not RESERVED.search(h) and not re.fullmatch(r"[\d.]+|\[?[0-9a-f:]+\]?", h)


def png_size(p):
    try:
        b = p.read_bytes()[:24]
        return struct.unpack(">II", b[16:24]) if b[:8] == b"\x89PNG\r\n\x1a\n" else None
    except OSError:
        return None


def run(ctx):
    parts = []
    root = ctx.path(M)
    names = sorted(p.name for p in root.iterdir() if p.is_dir() and (p / "block.html").is_file()) if root.is_dir() else []
    parts.append(("exactly the twelve named blocks exist", names == EXPECT, f"{len(names)} found; missing {sorted(set(EXPECT) - set(names))}; extra {sorted(set(names) - set(EXPECT))}"))

    # files, reference, frames
    bad = []
    for n in names:
        d = root / n
        for f in ("block.html", "params.schema.json", "reference.json"):
            if not (d / f).is_file():
                bad.append(f"{n}/{f}")
        try:
            ref = json.loads((d / "reference.json").read_text())
            rs = ref.get("references", [])
            if not rs or not all(isinstance(r, dict) and real_url(r.get("url", "")) and r.get("what_we_took") and r.get("rights") for r in rs):
                bad.append(f"{n}/reference.json lacks a real https url (no example, test or local host), what_we_took and rights")
        except (OSError, ValueError):
            bad.append(f"{n}/reference.json unreadable")
        try:
            json.loads((d / "params.schema.json").read_text())
        except (OSError, ValueError):
            bad.append(f"{n}/params.schema.json unreadable")
        for pct in (0, 25, 50, 75, 100):
            if png_size(d / f"frame-{pct:03d}.png") != (1080, 1920):
                bad.append(f"{n}/frame-{pct:03d}.png is not a 1080x1920 PNG")
    parts.append(("every block has block.html, params.schema.json, a reference.json with https url, what_we_took and rights, and five 1080x1920 frame PNGs", not bad, "; ".join(bad[:5])))

    # live hyperframes check, run by this check on one scratch project per block (staged from a scratch copy: nothing is written in the tree)
    work = checklib.tempdir("d7-stage-")
    try:
        copy, stage = work / "motion", work / "stage"
        shutil.copytree(root, copy, symlinks=True, ignore=shutil.ignore_patterns("frame-*.png", "contact-sheet.png", "_reports", "_tests", "__pycache__"))
        st = ctx.sh([str(ctx.path(MB)), "stage", "--root", str(copy), "--stage", str(stage), "--brand", str(ctx.path("05-brand/brand.json"))], timeout=240, cache=False)
        fails = []
        for n in names:
            c = ctx.sh(["npx", "--yes", HF, "check", str(stage / n), "--no-cache"], timeout=240, cache=False)
            if not st.ok or not (stage / n).is_dir() or not c.ok or "outside_safe_zone" in c.out:
                fails.append(f"{n} (exit {c.rc})")
        parts.append((f"npx {HF} check passes for every block, run here on a scratch stage (no outside_safe_zone finding)", bool(names) and st.ok and not fails,
                      f"{len(names) - len(fails)} of {len(names)} pass; failed {fails[:4]}"))
    finally:
        checklib.rmtree(work)

    # tween scan, independent of mb lint
    lin = []
    for n in names:
        t = re.sub(r"<!--.*?-->", "", ctx.text(f"{M}/{n}/block.html"), flags=re.S)
        t = re.sub(r"/\*.*?\*/", "", t, flags=re.S)
        t = re.sub(r"(?m)^\s*//.*$", "", t)
        for m in re.finditer(r"ease\s*:\s*[\"'`](none|linear|power0[\w.]*|linear\.\w+)[\"'`]|\b(?:Linear|Power0)\.ease\w*", t, re.I):
            lin.append(f"{n}: gsap ease {m.group(0)[:30]}")
        for m in re.finditer(r"(?:transition|animation)[\w-]*\s*:[^;{}]*\blinear\b(?!-)", t, re.I | re.S):
            if "constant-motion" not in t[max(0, m.start() - 200):m.start()]:
                lin.append(f"{n}: css linear")
        for m in re.finditer(r"scale\(\s*0\s*\)|transition\s*:\s*all\b", t):
            lin.append(f"{n}: scale(0) or transition all")
    parts.append(("an independent scan finds no linear tween, scale(0) or transition: all in any block", not lin, "; ".join(lin[:4])))
    for sub in ("lint-motion", "lint-copy", "validate"):
        c = ctx.sh([str(ctx.path(MB)), sub], timeout=120, cache=False)
        parts.append((f"mb {sub} passes", c.ok and "PASS" in c.out, c.out.strip().splitlines()[-1][:120] if c.out.strip() else ""))

    # tokens come from brand.json: a sync of a scratch copy changes no byte
    brand = ctx.json("05-brand/brand.json", {}) or {}
    accent = (brand.get("color") or {}).get("accent", "")
    no_tok = [n for n in names if accent and accent.lower() not in ctx.text(f"{M}/{n}/block.html").lower()]
    parts.append(("every block carries the brand.json accent colour in its brand region", bool(accent) and not no_tok, f"accent {accent}; missing in {no_tok}"))
    tmp = checklib.tempdir("d7-sync-")
    try:
        for n in names:
            (tmp / n).mkdir()
            shutil.copy(root / n / "block.html", tmp / n / "block.html")
        if (root / "_shared").is_dir():
            shutil.copytree(root / "_shared", tmp / "_shared", symlinks=True)
        c = ctx.sh([str(ctx.path(MB)), "sync", "--root", str(tmp), "--brand", str(ctx.path("05-brand/brand.json"))], timeout=120, cache=False)
        drift = [n for n in names if (tmp / n / "block.html").read_bytes() != (root / n / "block.html").read_bytes()]
        parts.append(("a fresh sync from brand.json (scratch copy) changes no block: tokens are read from brand.json, none are stale", c.ok and not drift, f"drifted {drift}"))
    finally:
        checklib.rmtree(tmp)

    # live rebrand: change one token in a COPY of brand.json, re-render, every block must differ and the control must not
    notch = []
    for n in names:
        c = ctx.sh([str(ctx.path(MB)), "rebrand-test", "--only", n], timeout=300, cache=False)
        row = next((l for l in c.out.splitlines() if l.startswith(n)), "")
        if not c.ok or not re.search(r"\s[1-5]/5\s+0\.00\s+CHANGED", row):
            notch.append(f"{n}: {row.strip()[:80] or c.out.strip()[-80:]}")
        stale = [l for l in c.out.splitlines() if l.startswith(f"note: {n}:") and "saved frame PNGs differ" in l]
        if stale:
            notch.append(f"{n}: saved frame PNGs are stale against a fresh render ({stale[0][len(n) + 8:][:60]})")
    parts.append(("live rebrand test: changing color.accent changes at least one of the five frames of every block (mb rule: CHANGED), the control render differs by 0.00, "
                  "and the saved frame PNGs match a fresh render", bool(names) and not notch, "; ".join(notch[:3])))

    # Day 1 uses at least six blocks
    tpl = ctx.json("06-templates/video/daily-v1/plan.example.json", {}) or {}
    tpl_blocks = sorted({b.get("block") for b in tpl.get("blocks", []) if isinstance(b, dict) and isinstance(b.get("block"), str)})
    parts.append(("the daily-v1 template plan names at least six distinct blocks", len(tpl_blocks) >= 6 and set(tpl_blocks) <= set(EXPECT), str(tpl_blocks)))
    used = {}
    for v in daylib.versions(ctx):
        rec = None
        for f in ("plan.json", "blocks.json"):
            if ctx.exists(daylib.rel(v, f)):
                rec = ctx.json(daylib.rel(v, f), {})
                break
        if rec is None:
            edl = ctx.json(daylib.rel(v, "edl.json"), {}) or {}
            rec = {"blocks": edl.get("blocks") or (edl.get("settings") or {}).get("blocks")}
        bl = rec.get("blocks") if isinstance(rec, dict) else None
        ids = {(b.get("block") if isinstance(b, dict) else b) for b in (bl if isinstance(bl, list) else [])}
        used[v] = sorted(x for x in ids if isinstance(x, str) and x in EXPECT and x in names)
    parts.append(("the Day 1 pack records the blocks it used, at least six distinct installed blocks (a record in the pack, not a plan example)",
                  bool(used) and all(len(u) >= 6 for u in used.values()), f"recorded per version {used}; the pack has no plan.json or blocks.json" if not any(used.values()) else str(used)))
    parts.append(checklib.panel_part(ctx, "motion", "blind vision panel (motion block stills pack): every judge 4.4+ mean, every dimension 4.0+, candidate above comparison and slop controls, three families"))
    return ctx.all_of(parts)
