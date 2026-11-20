"""E3: independent name/price scans, planted QC rule checks and bound canvas export evidence."""
import json
import re
import shutil
import sys
from email import policy
from email.parser import BytesParser
from html.parser import HTMLParser
from types import SimpleNamespace

from verify import checklib, daylib


# QC tests this row needs by name; pytest_part requires each to have run and passed.
QC_REQUIRED = ("test_clean_passes_everything", "test_each_doctored_property_fails_its_own_check", "test_empty_frame_fails_safe_zone",
               "test_outside_band_fails_inside_passes", "test_font_check", "test_late_caption_shows_up",
               "test_overlapping_chunks_fail", "test_begging_in_any_part_fails", "test_lost_negation_is_caught",
               "test_a_forged_approval_row_with_no_audit_record_is_not_ticked")

O = "07-outputs/acceptance-01"
WORD = r"(?:zero|one|two|three|four|five|six|seven|eight|nine|ten|eleven|twelve|thirteen|fourteen|fifteen|sixteen|seventeen|eighteen|nineteen|twenty|thirty|forty|fifty|sixty|seventy|eighty|ninety|hundred|thousand|million|billion)"
AMOUNT = rf"(?:\d[\d,.]*|{WORD}(?:[\s-]+(?:and[\s-]+)?{WORD})*)"
CURRENCY = r"(?:usd|dollars?|eur|euros?|gbp|pounds?|cents?|cad|aud)"
PERIOD = r"(?:mo|months?|yr|years?|seats?|users?|weeks?|days?|hours?)"
CADENCE = rf"(?:\s*/\s*{PERIOD}\b|\s+(?:(?:per|a|an|each)\s+{PERIOD}|monthly|yearly|annually|weekly|daily|hourly)\b)"
FINANCE = r"(?:costs?|prices?|pricing|pays?|paying|paid|charges?|fees?|billed|billing|subscriptions?|subscribe|tiers?|rates?)"
PRICE = re.compile(rf"[$€£]\s*(?:\d|{AMOUNT}\b)|\b{CURRENCY}\s*{AMOUNT}\b|\b{AMOUNT}\s*(?:{CURRENCY}\b|[$€£])|"
                   rf"\b{FINANCE}\b[^\n.!?;]*?\b{AMOUNT}{CADENCE}|"
                   rf"\b(?:starts?\s+at|starting\s+at)\s+{AMOUNT}{CADENCE}|"
                   rf"\b(?:only|just|from|starts?\s+at|starting(?:\s+at)?)\s+\d[\d,.]*{CADENCE}|"
                   rf"^[ \t]*\d[\d,.]*{CADENCE}[ \t]*[.!]?[ \t]*$", re.I | re.M)
CANVAS_VERB = r"(?:made|built|designed|created|exported|generated|rendered|drawn)"
CANVAS = re.compile(rf"\b{CANVAS_VERB}\s+(?:in|with|by|using|from)\s+(?:the\s+|our\s+)?canvas\b|"
                    rf"\bcanvas[\s\u2010-\u2015-]+{CANVAS_VERB}\b", re.I)
TESS = "/opt/homebrew/bin/tesseract"
URL = re.compile(r"https?://[^\s\"'<>()\[\]]+")
FILMS = ("film-16x9.mp4", "vertical-9x16.mp4", "film-1x1.mp4")
PLANT_NAME = "Fieldwork Studio"
DRAW = ("import sys\nfrom PIL import Image, ImageDraw, ImageFont\nim = Image.new('RGB', (1080, 1920), 'white')\nd = ImageDraw.Draw(im)\n"
        "d.text((60, 800), sys.argv[2], fill='black', font=ImageFont.load_default(size=80))\nim.save(sys.argv[1])\n")


class HTMLText(HTMLParser):
    """Decode entities, preserve inline word fragments and separate block text."""
    BLOCK = {"p", "div", "br", "li", "ul", "ol", "section", "article", "header", "footer", "h1", "h2", "h3", "h4", "h5", "h6", "tr", "td", "th"}

    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.text, self.hidden = [], []

    def handle_starttag(self, tag, attrs):
        if tag in {"script", "style", "template"}:
            self.hidden.append(tag)
        if tag in self.BLOCK and not self.hidden:
            self.text.append(" ")

    def handle_endtag(self, tag):
        if self.hidden and tag == self.hidden[-1]:
            self.hidden.pop()
        if tag in self.BLOCK and not self.hidden:
            self.text.append(" ")

    def handle_data(self, data):
        if not self.hidden:
            self.text.append(data)


def html_text(text):
    parsed = HTMLText()
    parsed.feed(text)
    parsed.close()
    return "".join(parsed.text)


def email_text(raw):
    message = BytesParser(policy=policy.default).parsebytes(raw)
    texts = []
    for part in message.walk():
        texts.extend(str(value) for _, value in part.items())
        if part.get_content_maintype() == "text":
            text = part.get_content(errors="strict")
            texts.append(html_text(text) if part.get_content_subtype() == "html" else text)
    return "\n".join(texts)


def final_frames(ctx, video, out):
    p = ctx.sh(["ffprobe", "-v", "error", "-select_streams", "v:0", "-count_frames", "-show_entries", "stream=nb_read_frames",
                "-of", "json", str(video)], timeout=180, cache=False)
    streams = checklib.cmd_json(p).get("streams", []) if p.ok else []
    expected = str(streams[0].get("nb_read_frames", "")) if streams else ""
    c = ctx.sh(["ffmpeg", "-nostdin", "-loglevel", "error", "-xerror", "-y", "-i", str(video), "-map", "0:v:0",
                "-vf", "format=gray", "-fps_mode", "passthrough", str(out / "f%08d.png")], timeout=180, cache=False)
    frames = sorted(out.glob("f*.png"))
    return frames, c.ok and expected.isdigit() and int(expected) > 0 and len(frames) == int(expected)


def transcript(ctx, video, work, version):
    from cut import common
    wav, stem = work / f"{version}.wav", work / f"{version}-transcript"
    model = common.whisper_model()
    a = ctx.sh(["ffmpeg", "-nostdin", "-loglevel", "error", "-y", "-i", str(video), "-map", "0:a:0", "-vn", "-ar", "16000", "-ac", "1", str(wav)], timeout=120, cache=False)
    w = ctx.sh([shutil.which("whisper-cli") or "/opt/homebrew/bin/whisper-cli", "-m", str(model), "-f", str(wav), "-l", "en", "-np", "-otxt", "-of", str(stem)], timeout=240, cache=False) if a.ok else a
    text = stem.with_suffix(".txt").read_text(errors="replace") if w.ok and stem.with_suffix(".txt").is_file() else ""
    if not text.strip():
        raise checklib.MeasureError("audio decode or transcription failed or returned no text")
    return text


def canvas_backed(ctx, hit, records):
    """Record names claim file and asset; proofs bind project_id/file/sha256 with ok=true and trace tool canvas.export."""
    base, claim = ctx.path(O).resolve(), (ctx.path(O) / hit).resolve()

    def names(value, target):
        return isinstance(value, str) and bool(value.strip()) and target in (ctx.path(value).resolve(), (base / value).resolve())

    for r in records:
        project = r.get("project_id")
        if not names(r.get("file"), claim) or not isinstance(project, str) or not project.strip():
            continue
        asset_ref = r.get("asset")
        if not isinstance(asset_ref, str) or not asset_ref.strip():
            continue
        asset = ctx.path(asset_ref).resolve()
        if claim.suffix.lower() in {".mp4", ".png"} and asset != claim:
            continue
        digest = ctx.sha(asset) if asset.is_relative_to(base) else None
        paths = [ctx.path(r[k]) for k in ("export_receipt", "tool_trace") if isinstance(r.get(k), str) and r[k].strip()]
        if not digest or len(paths) != 2 or paths[0].resolve() == paths[1].resolve() or not all(p.is_file() for p in paths):
            continue

        def bound(row):
            return (isinstance(row, dict) and row.get("project_id") == project and names(row.get("file"), asset)
                    and row.get("sha256") == digest and row.get("ok") is True)

        try:
            receipt = json.loads(ctx.text(paths[0]))
            trace_text = ctx.text(paths[1])
            try:
                trace = json.loads(trace_text)
                trace = trace if isinstance(trace, list) else [trace]
            except ValueError:
                trace = [json.loads(ln) for ln in trace_text.splitlines() if ln.strip()]
            if bound(receipt) and any(bound(row) and row.get("tool") == "canvas.export" for row in trace):
                return True
        except (OSError, ValueError):
            continue
    return False


def name_rx(names):
    """Withheld names on word boundaries (no 'Keel' inside 'make elements'); a multi-word name also matches with any separator."""
    out = []
    for n in names:
        words = re.findall(r"[a-z0-9]+", n.lower())
        if words:
            out.append(re.compile(r"(?<![a-z0-9])" + r"[^a-z0-9]{0,3}".join(map(re.escape, words)) + r"(?![a-z0-9])"))
    return out


def run(ctx):
    sys.path.insert(0, str(ctx.root / "06-templates" / "motion" / "_tools"))
    import hg7
    parts = []
    b = ctx.json("05-brand/brand.json", {}) or {}
    name_ok, price_ok = b.get("name_approved") is True, b.get("price_approved") is True
    names = [n for n in [b.get("name"), b.get("product_name"), *(b.get("name_candidates") or [])] if isinstance(n, str) and n.strip()]
    nrx = name_rx(names)

    def name_in(t):
        return not name_ok and any(r.search(t.lower()) for r in nrx)

    parts.append(("brand.json holds name_approved and price_approved as real booleans", isinstance(b.get("name_approved"), bool) and isinstance(b.get("price_approved"), bool),
                  f"name_approved {b.get('name_approved')}, price_approved {b.get('price_approved')}, {len(names)} withheld names on file"))
    O_ = ctx.path(O)
    groups = {
        "product film plans, claims and fidelity (v1, v2)": [q for d in ("product", "product/v2") for n in ("scenes.json", "claims.md", "fidelity.md") for q in [O_ / d / n] if q.is_file()],
        "slides and covers": [*(O_ / "stills").glob("alt.json"), *(O_ / "stills/source").glob("*.html")],
        "AEO pages": [p for p in (O_ / "aeo/pages").rglob("*") if p.is_file() and p.suffix in (".md", ".html", ".json") and p.name != "evidence.md"],
        "emails": list((O_ / "email").glob("*.eml")),
        "day scripts": list((O_ / "week").glob("day-0?.md")),
        "day 1 captions": [*(O_ / "day01").rglob("captions.vtt"), *(O_ / "day01").rglob("caption-*.txt")],
    }
    files = sorted({p for g in groups.values() for p in g})
    price_hits, name_hits, canvas_hits = [], [], set()
    for p in files:
        ctx.sha(p)
        t = email_text(p.read_bytes()) if p.suffix == ".eml" else p.read_text("utf-8", "ignore")
        if p.suffix == ".html":
            t = html_text(t)
        m = PRICE.search(URL.sub("", t))
        if not price_ok and m:
            price_hits.append(f"{p.relative_to(O_)}: {m.group(0)}")
        if name_in(t):
            name_hits.append(str(p.relative_to(O_)))
        if CANVAS.search(t):
            canvas_hits.add(str(p.relative_to(O_)))
    empty = [g for g, v in groups.items() if not v]
    parts.append(("this check's own price regex finds no price, and no withheld name, in any shipped text (film plans, claims and fidelity of v1 and v2, slides and covers, AEO pages, emails, day scripts and captions)",
                  not empty and not price_hits and not name_hits, f"{len(files)} files scanned; empty groups {empty}; price {price_hits[:3]}; name {name_hits[:3]}"))
    # own OCR of every delivered film (v1 and v2, three formats) and every slide and cover; a failed decode or OCR fails the part
    tmp = checklib.tempdir("e3-")
    ocr_hits, errs, nimg = [], [], 0
    vs = daylib.versions(ctx)
    try:
        films = [(f"{O}/{d}/{n}", f"product-{i}-{j}") for i, d in enumerate(("product", "product/v2")) for j, n in enumerate(FILMS)]
        films += [(daylib.rel(v, "final-9x16.mp4"), v) for v in vs]
        jobs = []
        for k, (rel, _) in enumerate(films):
            out = tmp / f"j{k}"
            out.mkdir()
            ctx.sha(rel)
            got, complete = final_frames(ctx, ctx.path(rel), out)
            if not complete:
                errs.append(f"{rel}: incomplete frame decode ({len(got)} frames)")
            jobs.append((rel, got))
        imgs = [(f"{ctx.path(rel).relative_to(O_)}#{p.name}", p) for rel, got in jobs for p in got]
        imgs += [(str(p.relative_to(O_)), p) for p in sorted([*(O_ / "stills").glob("slide-*.png"), *(O_ / "stills").glob("cover-*.png"), *(O_ / "day01").glob("v*/cover.png")])]
        for where, p in imgs:
            nimg += 1
            c = ctx.sh([TESS, str(p), "-", "--psm", "11"], timeout=60, cache=False)
            if not c.ok:
                errs.append(f"{where}: tesseract exit {c.rc}")
                continue
            m = PRICE.search(c.out)
            if not price_ok and m:
                ocr_hits.append(f"{where}: price {m.group(0)}")
            if name_in(c.out):
                ocr_hits.append(f"{where}: withheld name")
            if CANVAS.search(c.out):
                canvas_hits.add(where.split("#", 1)[0])
        tr_bad, tr_hits = [], []
        for rel, tag in films:
            try:
                text = transcript(ctx, ctx.path(rel), tmp, tag)
                if name_in(text) or (not price_ok and PRICE.search(text)):
                    tr_hits.append(rel)
                if CANVAS.search(text):
                    canvas_hits.add(str(ctx.path(rel).relative_to(O_)))
            except Exception as exc:
                tr_bad.append(f"{rel}: {type(exc).__name__}")
        parts.append(("own transcript of every delivered product film (v1, v2, all three formats) and Day 1 final holds no withheld name or price", bool(vs) and not tr_bad and not tr_hits,
                      f"{len(films)} films; errors {tr_bad[:3]}; hits {tr_hits[:3]}"))
    finally:
        checklib.rmtree(tmp)
    parts.append(("this check's own OCR of every frame of every delivered film (v1 and v2, all three formats and every Day 1 final), and every slide and cover finds no price and no withheld name; every decode and OCR succeeded",
                  bool(vs) and nimg > 0 and not errs and not ocr_hits and any("slide-" in w for w, _ in imgs), f"{nimg} images; errors {errs[:3]}; hits {ocr_hits[:3]}"))
    # planted: the scanner must catch a planted price and canvas claim, and not a plain line
    parts.append(("planted lines: prices and made-in, exported-from and canvas-made claims are caught by this scan; plain lines are not",
                  all([PRICE.search("From $29 a seat"), PRICE.search("12 USD"), PRICE.search("Only 29 €"), PRICE.search("9 per month"), PRICE.search("The price is nine per month"), PRICE.search(URL.sub("", '<a href="https://x.test">$29</a>'))])
                  and all(CANVAS.search(t) for t in ("Made in the canvas by an agent", "Exported from the canvas", "Canvas-made"))
                  and not any(PRICE.search(t) for t in ("A customer asks. A person decides.", "We publish two updates per month", "We ship one a day", "We review 9 per month", "Our plan is two per week.")) and not CANVAS.search("A screen capture of the canvas in use")
                  and bool(name_rx(["Keel"])[0].search("keel")) and not name_rx(["Keel"])[0].search("make elements"), ""))
    # Canvas claims need successful, hash-bound export evidence for the named project and asset.
    recs = [r for r in ctx.jsonl("data/canvas-claims.jsonl") if isinstance(r, dict)]
    extra = ctx.json(f"{O}/canvas-claims.json", None)
    recs += [r for r in (extra if isinstance(extra, list) else (extra or {}).get("claims", []) if isinstance(extra, dict) else []) if isinstance(r, dict)]

    canvas_hits = sorted(canvas_hits)
    bad = [h for h in canvas_hits if not canvas_backed(ctx, h, recs)]
    parts.append(("every shipped text that says something was made in the canvas has a record naming that file with a project ID, a successful export receipt and a canvas.export tool trace bound to the exact asset and current bytes; with none, no such claim is shipped",
                  not bad, f"canvas claims in source text, OCR and audio {canvas_hits[:3]}; unbacked {bad[:3]}; {len(recs)} records"))
    # the planted-name test, re-run here through the HG7 gate QC rule 6 uses, in a temp dir (the real brand.json is not touched)
    pt = checklib.tempdir("e3-plant-")
    try:
        from qc import checks as ck
        brand = dict(b, name=None, product_name=None, name_candidates=[PLANT_NAME], name_approved=False, price_approved=False)
        (pt / "brand.json").write_text(json.dumps(brand))
        pol = hg7.load_policy(str(pt / "brand.json"), str(ctx.path("05-brand/claims.md")))
        cap_hit = [f for f in hg7.scan_texts([("caption", f"Say hello to {PLANT_NAME}."), ("hook", "A customer asks.")], pol) if "withheld product name" in f]
        price_hit = [f for f in hg7.scan_texts([("caption", "From $29 a month.")], pol) if "price" in f]
        ctrl = hg7.scan_texts([("caption", "A customer asks. A person decides.")], pol)
        frames = {}
        for tag, text in (("planted", PLANT_NAME.upper()), ("control", "A PERSON DECIDES")):
            png, mp4 = pt / f"{tag}.png", pt / f"{tag}.mp4"
            d = ctx.sh([sys.executable, "-I", "-B", "-c", DRAW, str(png), text], timeout=60, cache=False)
            v = ctx.sh(["ffmpeg", "-nostdin", "-loglevel", "error", "-y", "-loop", "1", "-i", str(png), "-t", "2", "-r", "30", "-pix_fmt", "yuv420p", str(mp4)], timeout=60, cache=False) if d.ok else d
            if v.ok:
                frames[tag] = hg7.ocr_gate(mp4, pol, every_s=1.0, workdir=pt / f"{tag}-ocr")

        def rule6(texts, findings=(), n=0):
            rows, _ = ck.rules(texts, brand_path=pt / "brand.json", claims_path=ctx.path("05-brand/claims.md"),
                               frame_findings=list(findings), frames_checked=n, sensitive={"unmasked_hits": 0, "frames": n},
                               rights={"internal_rehearsal": True}, ai_generated=False, rehearsal=True, postable=False, consent=None,
                               script={"lines": []}, code_root=ctx.root / "03-pipelines")
            return {key: next(r["pass"] for r in rows if r["id"] == key) for key in ("rules.name", "rules.price")}

        qc_cap = rule6([("caption", f"Say hello to {PLANT_NAME}.")])
        qc_price = rule6([("caption", "From $29 a month.")])
        qc_ctrl = rule6([("caption", "A customer asks. A person decides.")])
        qc_frames = {tag: rule6([], f, n) for tag, (f, n, _) in frames.items()}
        ok = (bool(cap_hit) and bool(price_hit) and not ctrl and "planted" in frames and "control" in frames
              and any("withheld product name" in f for f in frames["planted"][0]) and not frames["control"][0]
              and all(n > 0 and tool == "tesseract" and not any(f.startswith("ocr") for f in found) for found, n, tool in frames.values())
              and qc_cap["rules.name"] is False and qc_price["rules.price"] is False and all(v is True for v in qc_ctrl.values())
              and qc_frames["planted"]["rules.name"] is False and all(v is True for v in qc_frames["control"].values()))
        detail = f"QC caption {qc_cap}; price {qc_price}; control {qc_ctrl}; frames {qc_frames}"
    except Exception as exc:
        ok, detail = False, f"{type(exc).__name__}: {exc}"
    finally:
        checklib.rmtree(pt)
    parts.append(("planted name re-run here: a planted caption and a planted frame with a withheld name, and a planted price, fail the HG7 gate of QC rule 6; clean controls pass", ok, detail))
    parts.append(("Day 1 has pack versions to check", bool(vs), str(vs)))
    for v in vs:
        qc = daylib.qc_for(ctx, v)
        es = [e for e in checklib.qc_checks(qc, "D6") if e.get("id") in ("rules.name", "rules.price")]
        final = ctx.sha(daylib.rel(v, "final-9x16.mp4"))
        parts.append((f"{v} qc.json rules.name and rules.price both present and passing, and the qc.json describes the final bytes on disk",
                      len(es) == 2 and all(e.get("pass") for e in es) and bool(final) and qc.get("sha256") == final, f"qc sha matches final {bool(final) and qc.get('sha256') == final}"))
    tests = checklib.tempdir("e3-tests-")
    try:
        def test_sh(argv, **kw):
            return ctx.sh(argv, cwd=tests, env={"TMPDIR": str(tests), "UV_CACHE_DIR": str(tests / "uv-cache"),
                          "UV_PYTHON_INSTALL_DIR": str(tests / "python"), "XDG_CACHE_HOME": str(tests / "cache"),
                          "PYTHONDONTWRITEBYTECODE": "1", "PYTHONPATH": str(ctx.root / "03-pipelines")}, **kw)
        parts.append(checklib.pytest_part(SimpleNamespace(sh=test_sh), "pytest 03-pipelines/qc/tests", str(ctx.path("03-pipelines/qc/tests")),
                                          min_tests=10, extra=("--basetemp", str(tests / "pytest")), require=QC_REQUIRED))
    finally:
        checklib.rmtree(tests)
    return ctx.all_of(parts)
