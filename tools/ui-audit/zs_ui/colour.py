"""Colour: what palette a page uses, measured from its styles, and what that suggests.

Two kinds of output, kept apart:
- **Checks** (scored, in checks.py): things that are wrong for a reason anyone can verify, such as a button that
  doesn't stand out from its background (WCAG 1.4.11) or text that disappears for a colour-blind visitor.
- **Opportunities** (not scored): where the palette could work harder. These are judgement, drawn from the colour
  guide (`colour-guide.md`), and a designer decides. Taste never costs points.

The palette is the *designed* one: the colours set in the page's styles for backgrounds, text, buttons and borders,
weighted by how much of the page each covers. Photographs are left out on purpose: they are content, not palette.
"""
import colorsys
import re

FAMILIES = (("red", 345, 15), ("orange", 15, 45), ("yellow", 45, 70), ("green", 70, 165), ("teal", 165, 200), ("blue", 200, 255),
            ("purple", 255, 290), ("pink", 290, 345))
# Viénot, Brettel & Mollon (1999) dichromat simulation, applied to linear RGB.
CVD = {"protan": ((0.11238, 0.88762, 0.0), (0.11238, 0.88762, 0.0), (0.00401, -0.00401, 1.0)),
       "deutan": ((0.29275, 0.70725, 0.0), (0.29275, 0.70725, 0.0), (-0.02234, 0.02234, 1.0))}


def rgb(c):
    m = re.findall(r"[\d.]+", c or "")
    if len(m) < 3:
        return None
    a = float(m[3]) if len(m) > 3 else 1.0
    return (float(m[0]), float(m[1]), float(m[2]), a)


def hexa(c):
    return "#%02x%02x%02x" % tuple(int(round(max(0, min(255, v)))) for v in c[:3])


def family(c):
    """'neutral' for greys, near-blacks and near-whites; otherwise the hue family."""
    h, l, s = colorsys.rgb_to_hls(c[0] / 255, c[1] / 255, c[2] / 255)
    if s < 0.15 or l < 0.08 or l > 0.95:
        return "neutral"
    deg = h * 360
    for name, lo, hi in FAMILIES:
        if (lo <= deg < hi) if lo < hi else (deg >= lo or deg < hi):
            return name
    return "red"


def _lin(v):
    v /= 255
    return v / 12.92 if v <= 0.04045 else ((v + 0.055) / 1.055) ** 2.4


def _unlin(v):
    v = max(0.0, min(1.0, v))
    return 255 * (v * 12.92 if v <= 0.0031308 else 1.055 * v ** (1 / 2.4) - 0.055)


def simulate(c, kind):
    """The colour as someone with red-blind (protan) or green-blind (deutan) vision sees it."""
    lin = [_lin(v) for v in c[:3]]
    return tuple(_unlin(sum(m * v for m, v in zip(row, lin))) for row in CVD[kind]) + (1.0,)


def _lum(c):
    return 0.2126 * _lin(c[0]) + 0.7152 * _lin(c[1]) + 0.0722 * _lin(c[2])


def ratio(a, b):
    hi, lo = sorted((_lum(a), _lum(b)), reverse=True)
    return (hi + 0.05) / (lo + 0.05)


def _bucket(c):
    return tuple(int(round(v / 16) * 16) for v in c[:3])   # near-identical shades count as one colour


def palette(layout):
    """{"colours": [{"hex", "family", "share", "role"}], "neutral_share", "families": {name: share}, "accents": [...]}.
    Shares are of the measured area: each element's box in its background colour, plus a button's own fill; text and
    borders count for their role, not for area."""
    area, roles, uses = {}, {}, {}
    def add(c, a, role):
        if not c or c[3] < 0.5:
            return
        k = _bucket(c)
        area[k] = area.get(k, 0) + a
        roles.setdefault(k, set()).add(role)
        uses[k] = uses.get(k, 0) + 1
    for e in (x for x in layout.get("elements", []) if not x.get("decor")):
        s, (x, y, w, h) = e.get("style") or {}, e["rect"]
        bg = (s.get("bg") or {}).get("color")
        if bg:
            add(rgb(bg), w * h, "background")
        if s.get("ownbg"):
            add(rgb(s["ownbg"]), w * h, "fill")
        if e.get("text") and s.get("color"):
            add(rgb(s["color"]), max(1, w * h * 0.12), "link" if e["kind"] == "link" else "button text" if e["kind"] == "button" else "text")
        if s.get("border"):
            add(rgb(s["border"]), max(1, (w + h) * 2), "border")
    total = sum(area.values()) or 1
    cols = sorted(({"hex": hexa(k), "rgb": list(k), "family": family(k), "share": round(a / total, 4), "roles": sorted(roles[k]), "uses": uses[k]}
                   for k, a in area.items()), key=lambda c: -c["share"])
    fams = {}
    for c in cols:
        fams[c["family"]] = round(fams.get(c["family"], 0) + c["share"], 4)
    accents = [c for c in cols if c["family"] != "neutral"]
    return {"colours": cols[:12], "neutral_share": fams.get("neutral", 0), "families": dict(sorted(fams.items(), key=lambda kv: -kv[1])),
            "accent_families": sorted({c["family"] for c in accents if c["uses"] >= 2 or c["share"] >= 0.01}), "accents": accents[:6]}


# --- checks (scored) ---------------------------------------------------------------------------------------------
def _hit(e, detail):
    return {"sel": e.get("sel", ""), "text": (e.get("text") or "")[:80], "rect": e.get("rect"), "detail": detail}


def buttons_blend_in(l):
    """A filled button whose fill is under 3:1 against what is behind it, with no border to mark its edge (WCAG 1.4.11)."""
    out = []
    for e in (x for x in l.get("elements", []) if not x.get("decor")):
        s = e.get("style") or {}
        fill, behind = rgb(s.get("ownbg")), rgb((s.get("bg") or {}).get("color"))
        if e["kind"] not in ("button", "link") or not fill or fill[3] < 0.99 or not behind or s.get("border") or e["rect"][3] < 28:
            continue
        r = ratio(fill, behind)
        if 1.05 < r < 3:   # 1.0 means the "fill" is just the page colour: a text button, judged as text
            out.append(_hit(e, f"its fill is {r:.1f}:1 against the background; a button's edge needs 3:1"))
    return out


def _dist(a, b):
    return sum((x - y) ** 2 for x, y in zip(a[:3], b[:3])) ** 0.5


def alike_to_colour_blind(l):
    """Two colours the page uses to tell things apart that look the same to red-blind or green-blind visitors.
    (Lightness contrast survives colour blindness; what is lost is the difference between hues. So this looks at
    pairs of accent colours, not at text against its background.)"""
    accents = [c for c in palette(l)["accents"] if c["family"] != "neutral"]
    out = []
    for i, a in enumerate(accents):
        for b in accents[i + 1:]:
            if a["family"] == b["family"] or _dist(a["rgb"], b["rgb"]) < 90:
                continue
            for kind, who in (("protan", "red-blind"), ("deutan", "green-blind")):
                if _dist(simulate(tuple(a["rgb"]) + (1.0,), kind), simulate(tuple(b["rgb"]) + (1.0,), kind)) < 40:
                    out.append({"sel": "body", "text": f"{a['hex']} and {b['hex']}", "rect": None,
                                "detail": f"{a['hex']} ({a['family']}) and {b['hex']} ({b['family']}) look almost the same to {who} visitors"})
                    break
    return out[:6]


def competing_accents(l):
    p = palette(l)
    fams = p["accent_families"]
    return [{"sel": "body", "text": ", ".join(fams), "rect": None, "detail": f"{len(fams)} colour families are used as accents: " + ", ".join(fams)}] if len(fams) > 3 else []


# --- opportunities (not scored) ----------------------------------------------------------------------------------
def opportunities(layout):
    """Where the palette could work harder. Each: {"id", "title", "idea", "seen", "guide"}; `guide` names the entry
    in colour-guide.md. Judgement, not a verdict: a designer decides, and none of these cost points."""
    p, out = palette(layout), []
    fams = p["accent_families"]
    top = p["colours"][0] if p["colours"] else None
    if not fams:
        out.append({"id": "no-accent", "title": "Give the eye one place to land", "guide": "one-accent",
                    "seen": "The page is all greys, black and white: no colour marks the main step.",
                    "idea": "Pick one accent colour and use it for the main button and almost nowhere else."})
    elif len(fams) == 1 and p["neutral_share"] >= 0.6:
        out.append({"id": "unexpected-pop", "title": "Try one small, unexpected pop of colour", "guide": "unexpected-pop",
                    "seen": f"The palette is neutrals plus {fams[0]}. It is consistent, and can read as flat.",
                    "idea": "Add a single small element in a colour from outside the palette (a tag, an underline, one icon). In interiors this is the \"unexpected red\" rule of thumb. Use it once."})
    if p["neutral_share"] < 0.5 and len(fams) >= 2:
        out.append({"id": "let-one-lead", "title": "Let one colour lead", "guide": "sixty-thirty-ten",
                    "seen": f"Colour covers {round((1 - p['neutral_share']) * 100)}% of the page across {len(fams)} families, so nothing stands out as the accent.",
                    "idea": "Aim for roughly 60% one calm base, 30% a supporting colour, 10% accent, and keep the accent for actions."})
    if top and top["rgb"] in ([0, 0, 0], [255, 255, 255]) and top["share"] > 0.4:
        pure = "black" if top["rgb"] == [0, 0, 0] else "white"
        other = any(c["rgb"] == ([255, 255, 255] if pure == "black" else [0, 0, 0]) and "text" in c["roles"] for c in p["colours"])
        if other:
            out.append({"id": "soften-extremes", "title": f"Soften pure {pure}", "guide": "avoid-pure-extremes",
                        "seen": f"Pure {pure} background with pure {'white' if pure == 'black' else 'black'} text: the strongest possible contrast.",
                        "idea": "Step both a little toward grey (for example #0f0f0f and #f0f0f0). It reads as calmer and still passes contrast easily."})
    return out
