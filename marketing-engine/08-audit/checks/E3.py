"""E3 (CMD): name and price gates. brand.json flags are read here; every shipped text under 07-outputs (captions, scenes, alt text, HTML sources,
claims, emails) is scanned by this check's own price and name regexes, and every delivered film, slide and cover by its own OCR; the planted-name test is
re-run here through the HG7 gate in a temp dir; canvas-made claims in shipped text must carry a project ID, an export receipt and a tool trace, or be absent."""
import json
import re
import sys

from verify import checklib, daylib


# QC tests this row needs by name; pytest_part requires each to have run and passed.
QC_REQUIRED = ("test_clean_passes_everything", "test_each_doctored_property_fails_its_own_check", "test_empty_frame_fails_safe_zone",
               "test_outside_band_fails_inside_passes", "test_font_check", "test_late_caption_shows_up",
               "test_overlapping_chunks_fail", "test_begging_in_any_part_fails", "test_lost_negation_is_caught",
               "test_a_forged_approval_row_with_no_audit_record_is_not_ticked")

O = "07-outputs/acceptance-01"
PRICE = re.compile(r"[$€£]\s?\d|\b\d[\d,.]*\s?(?:usd|dollars?|eur|gbp)\b|\b\d[\d,.]*\s?/\s?(?:mo|month|yr|year|seat|user)\b|\bper\s+(?:month|seat|user|year)\b", re.I)
CANVAS = re.compile(r"\b(?:made|built|designed|created|exported|generated|rendered|drawn)\s+(?:in|with|by|using)\s+(?:the\s+|our\s+)?canvas\b", re.I)
TESS = "/opt/homebrew/bin/tesseract"
URL = re.compile(r"https?://[^\s\"'<>()\[\]]+")
FILMS = ("film-16x9.mp4", "vertical-9x16.mp4", "film-1x1.mp4")
PLANT_NAME = "Fieldwork Studio"
DRAW = ("import sys\nfrom PIL import Image, ImageDraw, ImageFont\nim = Image.new('RGB', (1080, 1920), 'white')\nd = ImageDraw.Draw(im)\n"
        "d.text((60, 800), sys.argv[2], fill='black', font=ImageFont.load_default(size=80))\nim.save(sys.argv[1])\n")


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
    price_hits, name_hits, canvas_hits = [], [], []
    for p in files:
        t = p.read_text("utf-8", "ignore")
        m = PRICE.search(URL.sub("", t))
        if not price_ok and m:
            price_hits.append(f"{p.relative_to(O_)}: {m.group(0)}")
        if name_in(t):
            name_hits.append(str(p.relative_to(O_)))
        if CANVAS.search(t):
            canvas_hits.append(str(p.relative_to(O_)))
    empty = [g for g, v in groups.items() if not v]
    parts.append(("this check's own price regex finds no price, and no withheld name, in any shipped text (film plans, claims and fidelity of v1 and v2, slides and covers, AEO pages, emails, day scripts and captions)",
                  not empty and not price_hits and not name_hits, f"{len(files)} files scanned; empty groups {empty}; price {price_hits[:3]}; name {name_hits[:3]}"))
    # own OCR of every delivered film (v1 and v2, three formats) and every slide and cover; a failed decode or OCR fails the part
    tmp = checklib.tempdir("e3-")
    ocr_hits, errs, nimg = [], [], 0
    try:
        jobs = []
        for d, fps in (("product", None), ("product/v2", 0.25)):
            for n in FILMS:
                rate = fps or (0.5 if n == "film-16x9.mp4" else 0.25)
                jobs.append((f"{O}/{d}/{n}", rate))
        for k, (rel, rate) in enumerate(jobs):
            dur = float(((checklib.probe(ctx, rel) or {}).get("format") or {}).get("duration", 0) or 0)
            out = tmp / f"j{k}"
            out.mkdir()
            a = ctx.sh(["ffmpeg", "-nostdin", "-loglevel", "error", "-y", "-i", str(ctx.path(rel)), "-vf", f"fps={rate},format=gray", str(out / "f%03d.png")], timeout=180, cache=False)
            got = sorted(out.glob("f*.png"))
            want = int(dur * rate)
            if not a.ok or dur <= 0 or len(got) < max(want - 1, 1):
                errs.append(f"{rel}: {len(got)} frames for {dur:.1f} s at {rate} fps (exit {a.rc})")
            jobs[k] = (rel, got)
        imgs = [(f"{rel}#{p.name}", p) for rel, got in jobs for p in got]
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
    finally:
        checklib.rmtree(tmp)
    parts.append(("this check's own OCR of every delivered film (v1 and v2, all three formats, frame count matching each probed length) and every slide and cover finds no price and no withheld name; every decode and OCR succeeded",
                  nimg > 0 and not errs and not ocr_hits and any("slide-" in w for w, _ in imgs), f"{nimg} images; errors {errs[:3]}; hits {ocr_hits[:3]}"))
    # planted: the scanner must catch a planted price and canvas claim, and not a plain line
    parts.append(("planted lines: a price, a per-month price, a linked price and a 'made in the canvas' claim are caught by this scan; a plain line is not",
                  all([PRICE.search("From $29 a seat"), PRICE.search("12 USD"), PRICE.search("9 per month"), PRICE.search(URL.sub("", '<a href="https://x.test">$29</a>')), CANVAS.search("Made in the canvas by an agent")])
                  and not PRICE.search("A customer asks. A person decides.") and not CANVAS.search("A screen capture of the canvas in use")
                  and bool(name_rx(["Keel"])[0].search("keel")) and not name_rx(["Keel"])[0].search("make elements"), ""))
    # canvas claims need a record naming the file with a project ID, an export receipt and a tool trace that exist
    recs = [r for r in ctx.jsonl("data/canvas-claims.jsonl") if isinstance(r, dict)]
    extra = ctx.json(f"{O}/canvas-claims.json", None)
    recs += [r for r in (extra if isinstance(extra, list) else (extra or {}).get("claims", []) if isinstance(extra, dict) else []) if isinstance(r, dict)]

    def backed(hit):
        return any(str(r.get("file", "")).endswith(hit) and str(r.get("project_id") or "").strip()
                   and all(isinstance(r.get(k), str) and r.get(k).strip() and ctx.exists(r[k]) for k in ("export_receipt", "tool_trace")) for r in recs)
    bad = [h for h in canvas_hits if not backed(h)]
    parts.append(("every shipped text that says something was made in the canvas has a record naming that file with a project ID, an existing export receipt and an existing tool trace; with none, no such claim is shipped",
                  not bad, f"canvas claims in shipped text {canvas_hits[:3]}; unbacked {bad[:3]}; {len(recs)} records"))
    # the planted-name test, re-run here through the HG7 gate QC rule 6 uses, in a temp dir (the real brand.json is not touched)
    pt = checklib.tempdir("e3-plant-")
    try:
        brand = dict(b, name_candidates=[PLANT_NAME], name_approved=False, price_approved=False)
        (pt / "brand.json").write_text(json.dumps(brand))
        pol = hg7.load_policy(str(pt / "brand.json"), str(ctx.path("05-brand/claims.md")))
        cap_hit = [f for f in hg7.scan_texts([("caption", f"Say hello to {PLANT_NAME}."), ("hook", "A customer asks.")], pol) if "withheld product name" in f]
        price_hit = [f for f in hg7.scan_texts([("caption", "From $29 a month.")], pol) if "price" in f]
        ctrl = hg7.scan_texts([("caption", "A customer asks. A person decides.")], pol)
        frames = {}
        for tag, text in (("planted", PLANT_NAME.upper()), ("control", "A PERSON DECIDES")):
            png, mp4 = pt / f"{tag}.png", pt / f"{tag}.mp4"
            d = ctx.sh(["python3", "-c", DRAW, str(png), text], timeout=60, cache=False)
            v = ctx.sh(["ffmpeg", "-nostdin", "-loglevel", "error", "-y", "-loop", "1", "-i", str(png), "-t", "2", "-r", "30", "-pix_fmt", "yuv420p", str(mp4)], timeout=60, cache=False) if d.ok else d
            if v.ok:
                f, n, _ = hg7.ocr_gate(mp4, pol, every_s=1.0, workdir=pt / f"{tag}-ocr")
                frames[tag] = ([x for x in f if "withheld product name" in x], n, [x for x in f if x.startswith("ocr")])
        ok = (bool(cap_hit) and bool(price_hit) and not ctrl and "planted" in frames and "control" in frames
              and bool(frames["planted"][0]) and frames["planted"][1] > 0 and not frames["control"][0] and not frames["control"][2] and frames["control"][1] > 0)
        detail = f"caption hit {bool(cap_hit)}; price hit {bool(price_hit)}; control {ctrl[:1]}; frames {({k: (len(v[0]), v[1]) for k, v in frames.items()})}"
    except Exception as exc:
        ok, detail = False, f"{type(exc).__name__}: {exc}"
    finally:
        checklib.rmtree(pt)
    parts.append(("planted name re-run here: a planted caption and a planted frame with a withheld name, and a planted price, fail the HG7 gate of QC rule 6; clean controls pass", ok, detail))
    vs = daylib.versions(ctx)
    parts.append(("Day 1 has pack versions to check", bool(vs), str(vs)))
    for v in vs:
        qc = daylib.qc_for(ctx, v)
        es = [e for e in checklib.qc_checks(qc, "D6") if e.get("id") in ("rules.name", "rules.price")]
        final = ctx.sha(daylib.rel(v, "final-9x16.mp4"))
        parts.append((f"{v} qc.json rules.name and rules.price both present and passing, and the qc.json describes the final bytes on disk",
                      len(es) == 2 and all(e.get("pass") for e in es) and bool(final) and qc.get("sha256") == final, f"qc sha matches final {bool(final) and qc.get('sha256') == final}"))
    parts.append(checklib.pytest_part(ctx, "pytest 03-pipelines/qc/tests", "03-pipelines/qc/tests", min_tests=10, require=QC_REQUIRED))
    return ctx.all_of(parts)
