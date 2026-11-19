"""F2 (CMD plus Jev): three covers at 1080x1920 with the title inside the centre 1080x1350 zone. This check measures the title with its own
OCR of each PNG and reads the title back with fresh Jev calls on a 180x320 downscale and a 160 px centred thumbnail it cuts itself, scoring
the true title against near-miss titles. The pipeline's recorded readback is re-hashed too."""
import html as htmllib
import re
from difflib import SequenceMatcher
from statistics import median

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


def src_title(ctx, n):
    """The title as written in the editable cover source: the text of the data-role="title" element, tags read as word breaks."""
    h = ctx.text(f"{S}/source/{n[:-4]}.html")
    m = re.search(r"""<(\w+)[^>]*data-role=["']title["'][^>]*>(.*?)</\1>""", h, re.S)
    return re.sub(r"\s+", " ", htmllib.unescape(re.sub(r"<[^>]+>", " ", m.group(2)))).strip() if m else ""


def same_word(tok, w):
    """Whole-word match with OCR tolerance: exact for short words, else a close spelling (a dropped first letter still matches)."""
    return tok == w or (len(tok) >= 3 and len(w) >= 3 and SequenceMatcher(None, tok, w).ratio() >= 0.75)


def jev_choice(ref, png, options, timeout=90.0):
    """One fresh TypeSafe Jev multiple-choice call (checklib.jev_noul only asks yes/no questions; per-option yes/no
    probabilities are not comparable). Same `jev-decide` CLI and clean environment as checklib. Returns
    (choice, {label: probability}) or None on any failure."""
    import json
    import subprocess
    from _lib import envsafe
    crit = dict(options)
    crit["unreadable"] = "No event can be told from the cover."
    q = {"ev": {"type": "choice", "criteria": crit,
                "instructions": "The image in state key frame is a small social video cover. Which option is the event or news the cover "
                                "announces? Judge only from the words and numbers printed on it."}}
    payload = json.dumps({"state": {"frame": ref}, "questions": q, "timeout": timeout, "images": {ref: str(png)}})
    env, _ = envsafe.clean_env(keep=("TYPESAFE_API_KEY",))
    try:
        r = subprocess.run(["jev-decide"], input=payload, capture_output=True, text=True, timeout=timeout + 40, env=env)
        a = json.loads(r.stdout).get("answers", {}).get("ev") if r.returncode == 0 else None
        probs = {k: float(v) for k, v in (a.get("probabilities") or {}).items()}
        return (a.get("choice"), probs) if set(probs) == set(crit) else None
    except (OSError, ValueError, KeyError, TypeError, AttributeError, subprocess.TimeoutExpired):
        return None


def run(ctx):
    parts = []
    bad = []
    titles = {}
    audit = ctx.json(f"{S}/audit.json", {}) or {}
    for n in COVERS:
        v = checklib.video_stream(checklib.probe(ctx, f"{S}/{n}") or {})
        if (v.get("width"), v.get("height")) != (1080, 1920):
            bad.append(f"{n} {v.get('width')}x{v.get('height')}")
        titles[n] = src_title(ctx, n)
        blocks = ((audit.get("files", {}).get(n) or {}).get("audit") or {}).get("blocks", [])
        at = next((b.get("text", "") for b in blocks if b.get("role") == "title"), "")
        if not titles[n] or at.lower().split() != titles[n].lower().split():
            bad.append(f"{n} source title {titles[n]!r} vs audit {at!r}")
    parts.append(("cover-01.png to cover-03.png exist and are 1080x1920 (ffprobe here); each title is read from its editable source HTML and the pipeline's audit names the same title", not bad, f"wrong {bad}; titles {list(titles.values())}"))
    outside = []
    for n in COVERS:
        c = ctx.sh([TESS, str(ctx.path(f"{S}/{n}")), "-", "--psm", "11", "tsv"], timeout=90)
        want = list(dict.fromkeys(w.lower() for w in re.findall(r"[A-Za-z0-9]+", titles[n])))
        boxes = []
        for ln in c.out.splitlines()[1:]:
            f = ln.split("\t")
            if len(f) >= 12 and f[11].strip() and re.search(r"[A-Za-z0-9]", f[11]):
                boxes.append({"x": int(f[6]), "y": int(f[7]), "w": int(f[8]), "h": int(f[9]), "conf": float(f[10] or -1), "tok": re.sub(r"[^a-z0-9]", "", f[11].lower()), "raw": f[11]})
        hits = [b for b in boxes if b["conf"] >= 30 and any(same_word(b["tok"], w) for w in want)]
        found = {w for w in want for b in hits if same_word(b["tok"], w)}
        if not c.ok or len(found) < max(1, (len(want) + 1) // 2):
            outside.append(f"{n} OCR (exit {c.rc}) read {len(found)} of {len(want)} title words")
            continue
        th = 0.5 * median(b["h"] for b in hits)     # title-sized text: at least half the height of the title words read
        for b in boxes:
            if b["conf"] >= 20 and b["h"] >= th and (b["y"] < ZONE[0] or b["y"] + b["h"] > ZONE[1] or b["x"] < 0 or b["x"] + b["w"] > 1080):
                outside.append(f"{n} '{b['raw']}' y {b['y']}-{b['y'] + b['h']}")
    parts.append(("the title (whole words of the source title, read by this check's OCR) and every title-sized word on the cover sit inside the centre 1080x1350 zone (y 285 to 1635), and the OCR reads at least half the title words", not outside, f"{outside[:3]}"))
    tmp = checklib.tempdir("f2-")
    try:
        res, evres = [], []
        for n in COVERS:
            t = titles[n]
            opts = [t] + near_miss(t)
            for tag, vf in (("180x320", "scale=180:320:flags=bicubic,scale=360:640:flags=bicubic"), ("thumb160", "crop=1080:1350:0:285,scale=160:200:flags=bicubic,scale=320:400:flags=bicubic")):
                png = tmp / f"{n[:-4]}-{tag}.png"
                fr = ctx.sh(["ffmpeg", "-nostdin", "-loglevel", "error", "-y", "-i", str(ctx.path(f"{S}/{n}")), "-vf", vf, "-frames:v", "1", str(png)], timeout=60, cache=False)
                a = None
                if t and fr.ok and png.is_file():
                    q = {f"o{i}": {"type": "noul", "instructions": f'The image is in state key frame. Does the large title text in the image read exactly "{o}"?'} for i, o in enumerate(opts)}
                    a = checklib.jev_noul({f"f2-{n[6:8]}-{tag}"[:32]: png}, q)
                ok = bool(a) and a.get("o0", 0) >= 0.6 and all(a.get(f"o{i}", 1) <= 0.4 for i in range(1, len(opts)))
                res.append((n[:8], tag, ok, a and round(a.get("o0", -1), 2), a and max([a.get(f"o{i}", 0) for i in range(1, len(opts))] or [0])))
                if tag == "180x320":
                    # event options come from the editable beat.json (true event plus its distractors), not from jev.json
                    covers = (ctx.json(f"{S}/source/beat.json", {}) or {}).get("covers") or []
                    bc = covers[int(n[6:8]) - 1] if len(covers) >= int(n[6:8]) and isinstance(covers[int(n[6:8]) - 1], dict) else {}
                    texts = sorted({bc.get("event") or ""} | set(bc.get("event_distractors") or []) - {""})
                    eo = {f"o{i}": t for i, t in enumerate(texts, 1)}
                    tl = next((k for k, t in eo.items() if t == bc.get("event")), None)
                    b = jev_choice(f"f2-{n[6:8]}-event", png, eo) if fr.ok and png.is_file() and tl and len(eo) >= 3 else None
                    pr = b[1] if b else {}
                    eok = bool(b) and b[0] == tl and pr.get(tl, 0) >= 0.6 and all(v <= 0.4 for k, v in pr.items() if k != tl)
                    evres.append((n[:8], eok, b and round(pr.get(tl, -1), 2), b and round(max(v for k, v in pr.items() if k != tl), 2)))
        parts.append(("fresh Jev calls read each cover's exact title (from the source) at 180x320 and as the centre 1080x1350 profile-grid crop at 160 px wide (true title 0.6 or more, every near-miss title 0.4 or less)", len(res) == 6 and all(r[2] for r in res), "; ".join(f"{a} {b} ok={c} true {d} worst-miss {e}" for a, b, c, d, e in res)))
        parts.append(("fresh Jev calls on this check's own 180x320 downscale identify each cover's event (true event 0.6 or more, every other event option 0.4 or less)", len(evres) == 3 and all(r[1] for r in evres), "; ".join(f"{a} ok={b} true {c} worst-other {d}" for a, b, c, d in evres)))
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
            return (r.get("passed") is True and tl in (r.get("options") or {}) and r.get("choice") == tl and pr.get(tl, 0) >= 0.6
                    and all(v <= 0.4 for k, v in pr.items() if k != tl) and bool(r.get("sent_file")) and ctx.sha(f"{S}/{r.get('sent_file')}") == r.get("sent_sha256"))
        rec.append(c.get("png_sha256") == ctx.sha(f"{S}/{n}") and set(rb) >= {"180x320", "thumb160"} and all(judged(r) for r in rb.values())
                   and (rb.get("180x320") or {}).get("options", {}).get((rb.get("180x320") or {}).get("true_label")) == titles[n]
                   and judged({**ev, "sent_file": (rb.get("180x320") or {}).get("sent_file")})
                   and ev.get("sent_sha256") == (rb.get("180x320") or {}).get("sent_sha256"))
    ctl = jv.get("control", {})
    parts.append(("the recorded readback and event identification for each cover bind the current PNG and the exact images sent (SHA-256), choose the true option at 0.6 or more with every other option 0.4 or less, and the readback's true option is the source title; the control (wrong image) read 'unreadable'", all(rec) and ctl.get("passed") is True and ctl.get("read") == "unreadable" and ctl.get("choice") == "unreadable", f"{rec}; control {ctl.get('read')}"))
    parts.append(checklib.manifest_part(ctx, S, "stills manifest.json: every listed input and output re-hashes", min_outputs=9))
    return ctx.all_of(parts)
