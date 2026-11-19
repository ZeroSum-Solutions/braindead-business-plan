"""F1 (CMD plus PANEL): the six-slide carousel. Sizes by ffprobe, words and text height by this check's own OCR of each PNG, font sizes
from the editable source HTML, headline and question from the sources, alt.json against the PNG bytes and the OCR text, and the vision panel."""
import re
from html.parser import HTMLParser

from verify import checklib

S = "07-outputs/acceptance-01/stills"
TESS = "/opt/homebrew/bin/tesseract"
SLIDES = [f"slide-{i:02d}.png" for i in range(1, 7)]


def words(t):
    return re.findall(r"[A-Za-z0-9][A-Za-z0-9'’\-/%.]*", t)


def ocr(ctx, rel):
    c = ctx.sh([TESS, str(ctx.path(rel)), "-", "--psm", "11", "tsv"], timeout=90)
    rows = []
    for ln in c.out.splitlines()[1:]:
        f = ln.split("\t")
        if len(f) >= 12 and f[11].strip():
            rows.append({"x": int(f[6]), "y": int(f[7]), "w": int(f[8]), "h": int(f[9]), "conf": float(f[10] or -1), "text": f[11].strip()})
    return rows


VOID = {"br", "img", "hr", "meta", "link", "input", "source", "wbr", "area", "base", "col", "embed", "param", "track"}


class _Text(HTMLParser):
    """Visible text of a page (no style/script/head) and the text of every element with a data-role, nesting handled."""
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.stack, self.roles, self.body, self.skip = [], {}, [], 0

    def handle_starttag(self, tag, attrs):
        if tag in VOID:
            return
        a = dict(attrs)
        if tag in ("style", "script", "head", "title"):
            self.skip += 1
        self.stack.append((tag, a.get("data-role"), []))

    def handle_endtag(self, tag):
        if tag in VOID:
            return
        while self.stack:
            t, r, buf = self.stack.pop()
            if t in ("style", "script", "head", "title"):
                self.skip = max(0, self.skip - 1)
            if r and r not in self.roles:
                self.roles[r] = " ".join(buf)
            if self.stack:
                self.stack[-1][2].extend(buf)
            if t == tag:
                break

    def handle_data(self, d):
        if self.skip or not d.strip():
            return
        self.body.append(d)
        if self.stack:
            self.stack[-1][2].append(d)


def parse_html(h):
    p = _Text()
    p.feed(h)
    p.close()
    while p.stack:
        p.handle_endtag(p.stack[-1][0])
    return p


def role(html, r):
    return re.sub(r"\s+", " ", parse_html(html).roles.get(r, "")).strip()


def toks(t):
    return [re.sub(r"[^a-z0-9%]", "", w.lower()) for w in words(t) if re.sub(r"[^a-z0-9%]", "", w.lower())]


def in_order(src, ocr_toks):
    """How many of the source words appear as whole OCR tokens, in order."""
    i = n = 0
    for w in src:
        try:
            i = ocr_toks.index(w, i) + 1
            n += 1
        except ValueError:
            continue
    return n


PX = {"px": 1.0, "rem": 16.0, "em": 16.0, "pt": 4 / 3}


def css_sizes(h):
    """Every font size the source declares (font-size and the font shorthand, px/rem/em/pt, decimals, each value inside clamp/min/max/var)."""
    css = " ".join(re.findall(r"<style[^>]*>(.*?)</style>", h, re.S | re.I) + re.findall(r'style\s*=\s*"([^"]*)"', h) + re.findall(r"style\s*=\s*'([^']*)'", h))
    out = []
    for prop, val in re.findall(r"(?<![\w-])(font-size|font)\s*:\s*([^;}]+)", css, re.I):
        if prop.lower() == "font":
            val = val.split("/")[0]
        nums = re.findall(r"(\d+(?:\.\d+)?)(px|rem|em|pt)\b", val, re.I)
        out += [float(x) * PX[u.lower()] for x, u in nums]
        if prop.lower() == "font-size" and not nums and not re.search(r"var\(", val):
            out.append(-1.0)       # a keyword or percentage size this check cannot measure counts as too small
    return out


def carousel_gates(ctx):
    """`engine stills check --json` covers slides and covers together; F1 needs only the carousel. Every gate must have run and every
    problem that does not name a cover (or the cover control) fails this part."""
    name = "engine stills check: all of its gates ran and none reports a problem with a slide (cover problems belong to F2)"
    r = ctx.engine("stills", "check", "--json", timeout=600)
    doc = r.json()
    gates = (doc or {}).get("gates") if isinstance(doc, dict) else None
    if not isinstance(gates, list):
        return (name, False, f"exit {r.rc}; no JSON report")
    probs = [f"{g.get('gate')}: {p}" for g in gates for p in (g.get("problems") or []) if not re.match(r"\s*(cover-\d\d|control)\b", str(p))]
    return (name, len(gates) >= 12 and not probs, f"exit {r.rc}; {len(gates)} gates; slide problems {probs[:3]}")


def run(ctx):
    parts = []
    bad_size = []
    for n in SLIDES:
        v = checklib.video_stream(checklib.probe(ctx, f"{S}/{n}") or {})
        if (v.get("width"), v.get("height")) != (1080, 1350):
            bad_size.append(f"{n} {v.get('width')}x{v.get('height')}")
    parts.append(("slide-01.png to slide-06.png exist and are 1080x1350 (ffprobe here)", not bad_size, f"wrong {bad_size}"))
    over, small, ocr_words, ocr_toks = [], [], {}, {}
    for n in SLIDES:
        rows = ocr(ctx, f"{S}/{n}") if ctx.exists(f"{S}/{n}") else []
        read = [r for r in rows if r["conf"] >= 30 and re.search(r"[A-Za-z0-9]", r["text"])]
        good = [r for r in read if r["conf"] >= 60]
        ocr_words[n] = " ".join(r["text"] for r in read)
        ocr_toks[n] = toks(ocr_words[n])
        src = parse_html(ctx.text(f"{S}/source/{n[:-4]}.html"))
        nw, ns = sum(len(words(r["text"])) for r in read), len(words(" ".join(src.body)))
        if not rows or nw > 30 or ns > 30 or ns == 0:
            over.append(f"{n} OCR {nw} source {ns}")
        # a word with a capital, digit or ascender at 40 px has a box at least 27 px high; a word with only x-height letters at least 14 px
        low = [r for r in good if len(r["text"]) >= 2 and re.search(r"[A-Za-z0-9]", r["text"])
               and (r["h"] < 27 if re.search(r"[A-Z0-9bdfhklt]", r["text"]) else r["h"] < 14)]
        if low:
            small.append(f"{n} '{low[0]['text']}' {low[0]['h']} px")
    parts.append(("30 words or fewer on each slide, counted both from the visible text of the editable source and from this check's OCR of the PNG (every word read, one-letter words included)", not over, f"over {over}"))
    parts.append(("every confidently read word on each slide has a box tall enough for text of 40 px or more (own OCR boxes: 27 px with a capital, digit or ascender, 14 px for x-height-only words)", not small, f"small {small[:3]}"))
    css_small = []
    for i, n in enumerate(SLIDES, 1):
        h = ctx.text(f"{S}/source/slide-{i:02d}.html")
        sizes = css_sizes(h)
        if not sizes or min(sizes) < 40:
            css_small.append(f"slide-{i:02d} min {min(sizes) if sizes else None}")
    parts.append(("the editable source HTML of every slide declares only font sizes of 40 px or more (px, rem, em, pt, font shorthand and clamp values)", not css_small, f"{css_small}"))
    h1 = role(ctx.text(f"{S}/source/slide-01.html"), "headline")
    h6 = role(ctx.text(f"{S}/source/slide-06.html"), "headline")
    t1, t6 = toks(h1), toks(h6)
    parts.append(("slide 1 headline is 9 words or fewer (from the source) and the PNG's OCR reads its words as whole words in order (3, or all when shorter)", 0 < len(t1) <= 9 and in_order(t1, ocr_toks["slide-01.png"]) >= min(3, len(t1)), f"{len(words(h1))} words: {h1[:60]!r}"))
    QW = r"(?i)[\"'“‘(\s]*(what|which|where|who|whom|whose|how|when|why|would|could|will|won't|shall|should|can|can't|do|does|did|don't|doesn't|didn't|is|isn't|are|aren't|was|wasn't|were|weren't|have|has|had|haven't|hasn't|may|might|must|need|ready|want|anyone|any)\b"
    parts.append(("the last slide's headline is a real question (ends with ?, starts with an interrogative or auxiliary) and the PNG's OCR reads it (whole words in order)", bool(t6) and h6.rstrip("\"'”’) ").endswith("?") and bool(re.match(QW, h6)) and in_order(t6, ocr_toks["slide-06.png"]) >= min(3, len(t6)), f"{h6!r}"))
    # alt.json against the bytes
    alt = ctx.json(f"{S}/alt.json", {}) or {}
    items = {i.get("file"): i for i in alt.get("items", [])}
    bad_alt, weak = [], []
    for n in SLIDES:
        it = items.get(n, {})
        if not it or it.get("png_sha256") != ctx.sha(f"{S}/{n}") or (it.get("width"), it.get("height")) != (1080, 1350) or len(it.get("alt", "")) < 80:
            bad_alt.append(n)
        ro = [w for w in toks(" ".join(it.get("reading_order", []))) if len(w) >= 3]
        seen = sum(1 for w in ro if w in ocr_toks[n])
        at = set(toks(it.get("alt", "")))
        shared = {w for w in ocr_toks[n] if len(w) >= 3 and w in at}
        if len(ro) < 3 or seen / len(ro) < 0.6 or len(shared) < 3:
            weak.append(f"{n} order {seen}/{len(ro)}; alt shares {len(shared)} OCR words")
    alts = [items.get(n, {}).get("alt") for n in SLIDES]
    parts.append(("alt.json has an entry per slide that binds the PNG's SHA-256, is a real description (80+ chars, all different) that shares 3+ words with this check's OCR of the slide, and its reading order (words of 3+ letters) is found as whole OCR words (60% or more)", not bad_alt and not weak and len(set(alts)) == 6, f"bad {bad_alt}; weak {weak}"))
    jres = []
    for i, n in enumerate(SLIDES):
        own, other = alts[i], alts[(i + 1) % 6]
        a = None
        if ctx.exists(f"{S}/{n}") and own and other and own != other:
            q = {"own": {"type": "noul", "instructions": f'The image is in state key frame. Does this alt text accurately describe the image: "{own}"?'},
                 "other": {"type": "noul", "instructions": f'The image is in state key frame. Does this alt text accurately describe the image: "{other}"?'}}
            a = checklib.jev_noul({f"f1-alt-{n[6:8]}": ctx.path(f"{S}/{n}")}, q)
        jres.append((n[6:8], bool(a) and a.get("own", 0) >= 0.6 and a.get("other", 1) <= 0.4, a and round(a.get("own", -1), 2), a and round(a.get("other", -1), 2)))
    parts.append(("fresh Jev calls on each slide PNG: its own alt text describes it (0.6 or more) and the next slide's alt text does not (0.4 or less)", len(jres) == 6 and all(r[1] for r in jres), "; ".join(f"{a} ok={b} own {c} other {d}" for a, b, c, d in jres)))
    src = [f"{S}/source/slide-{i:02d}.html" for i in range(1, 7)] + [f"{S}/source/beat.json"]
    parts.append(("editable sources (six slide HTML files and beat.json) are present and listed in the manifest with their hashes", all(ctx.exists(f) for f in src) and all(any(o.get("path", "").endswith(f.split("stills/")[1]) and o.get("sha256") == ctx.sha(f) for o in (ctx.json(f"{S}/manifest.json", {}) or {}).get("inputs", []) + (ctx.json(f"{S}/manifest.json", {}) or {}).get("outputs", [])) for f in src), ""))
    parts.append(checklib.manifest_part(ctx, S, "stills manifest.json: every listed input and output re-hashes", min_outputs=9))
    parts.append(carousel_gates(ctx))
    parts.append(checklib.tests_part(ctx, "engine test --only stills", "stills", min_tests=20))
    parts.append(checklib.panel_part(ctx, "still", "blind vision panel (still): every judge 4.4+ mean, every dimension 4.0+, candidate above comparison and slop controls, three families"))
    return ctx.all_of(parts)
