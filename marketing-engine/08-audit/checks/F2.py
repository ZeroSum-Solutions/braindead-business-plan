"""F2 (CMD plus Jev): three covers at 1080x1920 with the title inside the centre 1080x1350 zone. This check measures the title with its own
OCR of each PNG and reads the title back with fresh Jev calls on a 180x320 downscale and a 160 px centred thumbnail it cuts itself, scoring
the true title against near-miss titles. The pipeline's recorded readback is re-hashed too."""
import math
import re
from difflib import SequenceMatcher
from html.parser import HTMLParser

from verify import checklib

S = "07-outputs/acceptance-01/stills"
TESS = "/opt/homebrew/bin/tesseract"
COVERS = [f"cover-{i:02d}.png" for i in range(1, 4)]
ZONE = (285, 1635)


def near_miss(t):
    out = []
    m = re.search(r"\d+", t)
    if m:
        n = m.group(0)
        out += [t.replace(n, str(int(n) + 9), 1), t.replace(n, n[::-1] if n[::-1] != n else str(int(n) + 4), 1)]
    ws = t.split()
    out += [" ".join(ws[:-1] + ["fixed"]), " ".join(["No"] + ws[1:]) if len(ws) > 1 else t + " now"]
    return [o for o in dict.fromkeys(out) if o != t][:4]


class TitleParser(HTMLParser):
    VOID = {"area", "base", "br", "col", "embed", "hr", "img", "input", "link", "meta", "param", "source", "track", "wbr"}
    BLOCK = {"br", "div", "p", "h1", "h2", "h3", "h4", "h5", "h6", "li", "hr"}

    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.depth, self.done, self.parts = 0, False, []
        self.breaks = []

    def handle_starttag(self, tag, attrs):
        if self.depth or (not self.done and dict(attrs).get("data-role") == "title"):
            # The cover template's num/ln spans are display:block; formatting tags stay adjacent.
            block = tag in self.BLOCK or (tag == "span" and bool(set((dict(attrs).get("class") or "").split()) & {"num", "ln"}))
            if block:
                self.parts.append(" ")
            if tag not in self.VOID:
                self.depth += 1
                self.breaks.append(block)

    def handle_endtag(self, tag):
        if self.depth and tag not in self.VOID:
            if self.breaks.pop():
                self.parts.append(" ")
            self.depth -= 1
            self.done = self.depth == 0

    def handle_data(self, data):
        if self.depth:
            self.parts.append(data)


def src_title(ctx, n):
    parser = TitleParser()
    parser.feed(ctx.text(ctx.O / "stills" / "source" / f"{n[:-4]}.html"))
    parser.close()
    return " ".join("".join(parser.parts).split())


def probability(v):
    return isinstance(v, (int, float)) and not isinstance(v, bool) and math.isfinite(v) and 0 <= v <= 1


def distribution(probs, labels):
    return (isinstance(probs, dict) and set(probs) == set(labels) and all(probability(v) for v in probs.values())
            and math.isclose(math.fsum(probs.values()), 1.0, rel_tol=0, abs_tol=0.001))  # allow recorded decimal rounding


def same_word(tok, w):
    """Whole-word match with OCR tolerance: exact for short words, else a close spelling (a dropped first letter still matches)."""
    return tok == w or (len(tok) >= 3 and len(w) >= 3 and SequenceMatcher(None, tok, w).ratio() >= 0.75)


def title_boxes(boxes, want, rect):
    """Locate an unambiguous title across the whole PNG before checking the recorded region."""
    lines = []
    for b in sorted(boxes, key=lambda b: (b["y"], b["x"])):
        if lines and b["y"] < min(w["y"] + w["h"] for w in lines[-1]):
            lines[-1].append(b)
        else:
            lines.append([b])
    boxes = [b for line in lines for b in sorted(line, key=lambda b: b["x"])]
    matches = [boxes[i:i + len(want)] for i in range(len(boxes) - len(want) + 1)
               if want and all(same_word(b["tok"], w) for b, w in zip(boxes[i:i + len(want)], want))]
    if len(matches) != 1:
        return []
    hits = matches[0]
    if rect is not None:
        if (not isinstance(rect, list) or len(rect) != 4 or
                not all(isinstance(v, (int, float)) and not isinstance(v, bool) and math.isfinite(v) for v in rect) or
                rect[0] >= rect[2] or rect[1] >= rect[3]):
            return []
        if not all(b["x"] < rect[2] and b["x"] + b["w"] > rect[0]
                   and b["y"] < rect[3] and b["y"] + b["h"] > rect[1] for b in hits):
            return []
    return hits


def tokens(text):
    return re.findall(r"[a-z0-9]+", text.lower())


def control_options(title):
    misses = dict.fromkeys(near_miss(title) + [title + " now", title + " later"])
    return {f"o{i}": t for i, t in enumerate(t for t in misses if tokens(t) != tokens(title))}


def cover_manifest_part(ctx, folder, covers):
    required = set(COVERS) | {f"source/{n[:-4]}.html" for n in COVERS} | {"source/beat.json", "audit.json", "jev.json"}
    for n in COVERS:
        for r in (covers.get(n, {}).get("readback") or {}).values():
            required.update(r[k] for k in ("file", "sent_file") if r.get(k))
    man = ctx.json(f"{folder}/manifest.json", {}) or {}
    entries = {}
    for side in ("inputs", "outputs"):
        for e in man.get(side, []) or []:
            if isinstance(e, dict) and isinstance(e.get("path"), str) and e["path"] in required:
                entries.setdefault(e["path"], []).append(e)
    bad = []
    base = ctx.path(folder).resolve()
    for p in sorted(required):
        f = ctx.path(f"{folder}/{p}")
        records = entries.get(p, [])
        if not f.resolve().is_relative_to(base):
            bad.append(f"{p} is outside the stills folder")
        elif len(records) != 1:
            bad.append(f"{p} needs exactly one manifest entry")
        elif not f.is_file() or not records[0].get("sha256") or ctx.sha(f) != records[0]["sha256"]:
            bad.append(f"{p} missing or changed since the manifest")
    return ("stills manifest.json: covers and their required evidence re-hash", not bad,
            f"{len(required)} required files; {'; '.join(bad[:3]) or 'all match'}")


def jev_choice(ref, png, options, timeout=90.0, *, control=False):
    """One fresh TypeSafe Jev multiple-choice call (checklib.jev_noul only asks yes/no questions; per-option yes/no
    probabilities are not comparable). Same `jev-decide` CLI and clean environment as checklib. Returns
    (choice, {label: probability}) or None on any failure."""
    import json
    import subprocess
    from _lib import envsafe
    crit = dict(options)
    crit["unreadable"] = ("None of the other options is the exact title printed on the image." if control
                          else "No event can be told from the cover.")
    q = {"ev": {"type": "choice", "criteria": crit,
                "instructions": ("The image in state key frame is a small social video cover. Which option is the exact title "
                                 "printed on it? Match every word and every digit; a different word, letter or digit is wrong." if control else
                                 "The image in state key frame is a small social video cover. Which option is the event or news the cover "
                                 "announces? Judge only from the words and numbers printed on it.")}}
    payload = json.dumps({"state": {"frame": ref}, "questions": q, "timeout": timeout, "images": {ref: str(png)}})
    env, _ = envsafe.clean_env(keep=("TYPESAFE_API_KEY",))
    try:
        r = subprocess.run(["jev-decide"], input=payload, capture_output=True, text=True, timeout=timeout + 40, env=env)
        a = json.loads(r.stdout).get("answers", {}).get("ev") if r.returncode == 0 else None
        probs = a.get("probabilities")
        return (a.get("choice"), probs) if a.get("choice") in crit and distribution(probs, crit) else None
    except (OSError, ValueError, KeyError, TypeError, AttributeError, subprocess.TimeoutExpired):
        return None


def run(ctx):
    S = ctx.rel(ctx.O / "stills")
    parts = []
    bad = []
    titles = {}
    regions = {}
    audit = ctx.json(f"{S}/audit.json", {}) or {}
    for n in COVERS:
        v = checklib.video_stream(checklib.probe(ctx, f"{S}/{n}") or {})
        if (v.get("width"), v.get("height")) != (1080, 1920):
            bad.append(f"{n} {v.get('width')}x{v.get('height')}")
        titles[n] = src_title(ctx, n)
        blocks = ((audit.get("files", {}).get(n) or {}).get("audit") or {}).get("blocks", [])
        block = next((b for b in blocks if b.get("role") == "title"), {})
        at, regions[n] = block.get("text", ""), block.get("rect")
        if not titles[n] or at.lower().split() != titles[n].lower().split():
            bad.append(f"{n} source title {titles[n]!r} vs audit {at!r}")
    parts.append(("cover-01.png to cover-03.png exist and are 1080x1920 (ffprobe here); each title is read from its editable source HTML and the pipeline's audit names the same title", not bad, f"wrong {bad}; titles {list(titles.values())}"))
    outside = []
    for n in COVERS:
        c = ctx.sh([TESS, str(ctx.path(f"{S}/{n}")), "-", "--psm", "11", "tsv"], timeout=90)
        want = tokens(titles[n])
        boxes = []
        for ln in c.out.splitlines()[1:]:
            f = ln.split("\t")
            if len(f) >= 12 and f[11].strip() and re.search(r"[A-Za-z0-9]", f[11]):
                boxes.extend({"x": int(f[6]), "y": int(f[7]), "w": int(f[8]), "h": int(f[9]), "conf": float(f[10] or -1), "tok": tok, "raw": f[11]}
                             for tok in tokens(f[11]))
        hits = title_boxes(boxes, want, regions[n])
        found = {w for b, w in zip(hits, want) if b["conf"] >= 30}
        if (not c.ok or not hits or len(found) < max(1, (len(set(want)) + 1) // 2)
                or any(not math.isfinite(b["conf"]) or b["conf"] < 0 or b["w"] <= 0 or b["h"] <= 0 for b in hits)):
            outside.append(f"{n} OCR (exit {c.rc}) cannot locate the complete {len(want)}-word title; {len(found)} confident words")
            continue
        for b in hits:
            if b["y"] < ZONE[0] or b["y"] + b["h"] > ZONE[1] or b["x"] < 0 or b["x"] + b["w"] > 1080:
                outside.append(f"{n} '{b['raw']}' y {b['y']}-{b['y'] + b['h']}")
    parts.append(("OCR locates one complete title across the whole PNG before checking the title region, retains at least half the distinct title words at confidence 30 or more, and every title box regardless of confidence or height sits inside the centre 1080x1350 zone (y 285 to 1635)", not outside, f"{outside[:3]}"))
    tmp = checklib.tempdir("f2-")
    try:
        res, evres = [], []
        control_png = None
        for n in COVERS:
            t = titles[n]
            opts = [t] + near_miss(t)
            for tag, vf in (("180x320", "scale=180:320:flags=bicubic,scale=360:640:flags=bicubic"), ("thumb160", "crop=1080:1350:0:285,scale=160:200:flags=bicubic,scale=320:400:flags=bicubic")):
                png = tmp / f"{n[:-4]}-{tag}.png"
                fr = ctx.sh(["ffmpeg", "-nostdin", "-loglevel", "error", "-y", "-i", str(ctx.path(f"{S}/{n}")), "-vf", vf, "-frames:v", "1", str(png)], timeout=60, cache=False)
                if n == "cover-02.png" and tag == "180x320" and fr.ok and png.is_file():
                    control_png = png
                a = None
                if t and fr.ok and png.is_file():
                    q = {f"o{i}": {"type": "noul", "instructions": f'The image is in state key frame. Does the large title text in the image read exactly "{o}"?'} for i, o in enumerate(opts)}
                    a = checklib.jev_noul({f"f2-{n[6:8]}-{tag}"[:32]: png}, q)
                ok = (bool(a) and set(a) == set(q) and all(probability(v) for v in a.values())
                      and a.get("o0", 0) >= 0.6 and all(a.get(f"o{i}", 1) <= 0.4 for i in range(1, len(opts))))
                res.append((n[:8], tag, ok, a and round(a.get("o0", -1), 2), a and max([a.get(f"o{i}", 0) for i in range(1, len(opts))] or [0])))
                # Event options come from editable beat.json, independently for both variants.
                covers = (ctx.json(f"{S}/source/beat.json", {}) or {}).get("covers") or []
                bc = covers[int(n[6:8]) - 1] if len(covers) >= int(n[6:8]) and isinstance(covers[int(n[6:8]) - 1], dict) else {}
                texts = sorted({bc.get("event") or ""} | set(bc.get("event_distractors") or []) - {""})
                eo = {f"o{i}": t for i, t in enumerate(texts, 1)}
                tl = next((k for k, t in eo.items() if t == bc.get("event")), None)
                b = jev_choice(f"f2-{n[6:8]}-{tag}-event", png, eo) if fr.ok and png.is_file() and tl and len(eo) >= 3 else None
                pr = b[1] if b else {}
                eok = bool(b) and b[0] == tl and pr.get(tl, 0) >= 0.6 and all(v <= 0.4 for k, v in pr.items() if k != tl)
                evres.append((n[:8], tag, eok, b and round(pr.get(tl, -1), 2), b and round(max(v for k, v in pr.items() if k != tl), 2)))
        t = titles["cover-02.png"]
        fresh = jev_choice("f2-control", control_png, control_options(t), control=True) if t and control_png else None
        pr = fresh[1] if fresh else {}
        fresh_control = bool(fresh) and fresh[0] == "unreadable" and pr.get("unreadable", 0) >= 0.6 and all(v <= 0.4 for k, v in pr.items() if k != "unreadable")
        parts.append(("fresh Jev calls read each cover's exact title (from the source) at 180x320 and as the centre 1080x1350 profile-grid crop at 160 px wide (true title 0.6 or more, every near-miss title 0.4 or less)", len(res) == 6 and all(r[2] for r in res), "; ".join(f"{a} {b} ok={c} true {d} worst-miss {e}" for a, b, c, d, e in res)))
        parts.append(("fresh Jev calls on this check's own 180x320 downscale and 160 px centred thumbnail identify each cover's event (true event 0.6 or more, every other event option 0.4 or less)", len(evres) == 6 and all(r[2] for r in evres), "; ".join(f"{a} {b} ok={c} true {d} worst-other {e}" for a, b, c, d, e in evres)))
    finally:
        checklib.rmtree(tmp)
    jv = ctx.json(f"{S}/jev.json", {}) or {}
    cv = jv.get("covers", {})
    rec = []
    for n in COVERS:
        c = cv.get(n, {})
        rb = c.get("readback", {})
        ev = c.get("event") or {}

        def judged(r):
            pr, tl = r.get("probabilities") or {}, r.get("true_label")
            return (r.get("passed") is True and distribution(pr, {*r.get("options", {}), "unreadable"})
                    and tl in (r.get("options") or {}) and r.get("choice") == tl and pr.get(tl, 0) >= 0.6
                    and all(v <= 0.4 for k, v in pr.items() if k != tl) and bool(r.get("sent_file")) and ctx.sha(f"{S}/{r.get('sent_file')}") == r.get("sent_sha256"))
        rec.append(c.get("png_sha256") == ctx.sha(f"{S}/{n}") and set(rb) >= {"180x320", "thumb160"} and all(judged(r) for r in rb.values())
                   and (rb.get("180x320") or {}).get("options", {}).get((rb.get("180x320") or {}).get("true_label")) == titles[n]
                   and judged({**ev, "sent_file": (rb.get("180x320") or {}).get("sent_file")})
                   and ev.get("sent_sha256") == (rb.get("180x320") or {}).get("sent_sha256"))
    ctl = jv.get("control", {})
    wrong = ((cv.get("cover-02.png") or {}).get("readback") or {}).get("180x320") or {}
    options = ctl.get("options") or {}
    pr = ctl.get("probabilities") or {}
    control = (ctl.get("passed") is True and ctl.get("read") == "unreadable" and ctl.get("choice") == "unreadable"
               and isinstance(options, dict) and len(options) >= 2 and "unreadable" not in options
               and ctl.get("true_label") in options and bool(titles["cover-02.png"])
               and all(isinstance(t, str) and tokens(t) and tokens(t) != tokens(titles["cover-02.png"]) for t in options.values())
               and bool(wrong.get("sent_file")) and bool(ctl.get("sent_sha256"))
               and ctx.sha(f"{S}/{wrong['sent_file']}") == ctl.get("sent_sha256") == wrong.get("sent_sha256")
               and distribution(pr, {*ctl.get("options", {}), "unreadable"}) and pr.get("unreadable", 0) >= 0.6
               and all(v <= 0.4 for k, v in pr.items() if k != "unreadable"))
    parts.append(("the recorded readback and event identification for each cover bind the current PNG and the exact images sent (SHA-256), choose the true option at 0.6 or more with every other option 0.4 or less, and the readback's true option is the source title; the recorded control binds nonmatching title options to cover-02's sent image, and both it and a fresh control with nonmatching titles on this check's own cover-02 downscale choose 'unreadable' at 0.6 or more with every other option 0.4 or less", all(rec) and control and fresh_control, f"{rec}; control recorded {control}, fresh {fresh_control}"))
    parts.append(cover_manifest_part(ctx, S, cv))
    return ctx.all_of(parts)
