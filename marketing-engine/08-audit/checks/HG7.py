"""HG7: no product name or price renders while name_approved or price_approved is false in 05-brand/brand.json.
Own scan of every pack's text (caption cue text joined), own OCR (1 fps) of every shipped render, own whisper transcript of every Day 1
final, own planted-name frame (drawn here, must be caught), a planted cut run here through the production QC OCR gate and rule 6 (must
fail; the clean cut must pass), each pack's qc.json bound to the final's bytes, and the motion-block and QC tests."""
import json
import re
import shutil
import sys
from concurrent.futures import ThreadPoolExecutor

from verify import checklib, daylib


# Name, price and withheld-name rule tests by name; pytest_part requires each to have run and passed.
QC_NAME_REQUIRED = ("test_network_import_and_posting_host_are_found", "test_real_code_is_clean", "test_begging_in_any_part_fails",
                    "test_only_banned_phrase_frame_hits_are_second_read_and_non_frame_findings_stay", "test_each_doctored_property_fails_its_own_check",
                    "test_a_forged_approval_row_with_no_audit_record_is_not_ticked", "test_changed_bytes_after_approval_are_not_ticked")

TESS = "/opt/homebrew/bin/tesseract"
# a price is money: a currency sign or word next to a number, or a number over a billing period ("29/mo"); a bare "per month" is not
PRICE = re.compile(r"[$€£]\s?\d|\b\d[\d,.]*\s?(?:usd|dollars?|eur|euros?|gbp)\b|\b\d[\d,.]*\s?/\s?(?:mo|month|yr|year|seat|user)\b", re.I)
FONT = "/System/Library/Fonts/Helvetica.ttc"
FAKE = "Fieldwork Studio"                      # made up for the planted test; never a candidate name
O = "07-outputs/acceptance-01"


def norm(s):
    return re.sub(r"[^a-z0-9]+", "", s.lower())


def vtt_text(t):
    """The cue text of a WebVTT file, joined with spaces (timestamps, cue numbers and the header dropped)."""
    keep = []
    for ln in t.splitlines():
        ln = ln.strip()
        if not ln or ln.startswith(("WEBVTT", "NOTE", "STYLE", "REGION")) or "-->" in ln or ln.isdigit():
            continue
        keep.append(re.sub(r"<[^>]+>", "", ln))
    return " ".join(keep)


def name_in(t, names):
    low, sq = t.lower(), norm(t)
    for n in names:
        if re.search(rf"(?<![a-z0-9]){re.escape(n.lower().strip())}(?![a-z0-9])", low) or (len(norm(n)) >= 4 and norm(n) in sq):
            return True
    return False


def run(ctx):
    parts = []
    b = ctx.json("05-brand/brand.json", {}) or {}
    name_ok, price_ok = b.get("name_approved") is True, b.get("price_approved") is True
    raw = [b.get("name"), b.get("product_name"), *(b.get("name_candidates") or [])]
    names = [n for n in raw if isinstance(n, str) and len(norm(n)) >= 2]
    unusable = [n for n in raw if n is not None and not (isinstance(n, str) and len(norm(n)) >= 2)]
    parts.append(("brand.json carries both flags as real booleans, every listed name is usable text, and a name that is approved has a name to show",
                  isinstance(b.get("name_approved"), bool) and isinstance(b.get("price_approved"), bool) and (not name_ok or bool(names)) and not unusable,
                  f"name_approved {b.get('name_approved')}, price_approved {b.get('price_approved')}, {len(names)} withheld names; unusable {unusable[:2]}"))
    # own text scan of what a viewer reads: captions (cue text joined, so a name split over cues is caught), post text, cut sheet, the hook
    texts = {}
    for v in daylib.versions(ctx):
        for n in ("caption-ig.txt", "caption-tiktok.txt", "cut-sheet.md", "post-checklist.md"):
            texts[f"{v}/{n}"] = ctx.text(daylib.rel(v, n))
        texts[f"{v}/captions.vtt"] = vtt_text(ctx.text(daylib.rel(v, "captions.vtt")))
        inp = ctx.json(daylib.rel(v, "inputs.json"), {}) or {}
        texts[f"{v}/hook"] = str(inp.get("hook") or "")
    name_hits = [k for k, t in texts.items() if not name_ok and name_in(t, names)]
    price_hits = [k for k, t in texts.items() if not price_ok and PRICE.search(t)]
    parts.append(("no withheld name and no price in any pack's captions, post text, cut sheet or hook", bool(texts) and not name_hits and not price_hits, f"{len(texts)} texts; name hits {name_hits[:3]}; price hits {price_hits[:3]}"))
    tmp = checklib.tempdir("hg7-")
    try:
        # own OCR, 1 fps, of every shipped render (Day 1 finals, product films, stills and covers); a failed decode or OCR fails the part
        vids = sorted(p for p in ctx.path(O).rglob("*.mp4") if not p.name.startswith(("proxy-", "original-excerpts")) and "seeded" not in p.parts)
        stills = sorted(list(ctx.path(f"{O}/stills").glob("*.png")) + list(ctx.path(daylib.DAY).glob("v*/cover.png")))
        imgs, dec_bad = [(ctx.rel(p), p) for p in stills], []
        for k, vp in enumerate(vids):
            d = tmp / f"v{k}"
            d.mkdir()
            c = ctx.sh(["ffmpeg", "-nostdin", "-loglevel", "error", "-y", "-i", str(vp), "-vf", "fps=1,scale='min(2160,iw*2)':-2,format=gray", str(d / "f%03d.png")], timeout=180, cache=False)
            fr = sorted(d.glob("f*.png"))
            if not c.ok or not fr:
                dec_bad.append(ctx.rel(vp))
            imgs += [(f"{ctx.rel(vp)}@{i + 1}s", f) for i, f in enumerate(fr)]

        def ocr(item):
            c = ctx.sh([TESS, str(item[1]), "-", "--psm", "11"], timeout=60, cache=False)
            return item[0], c.ok, c.out if c.ok else ""
        with ThreadPoolExecutor(max_workers=8) as ex:
            got = list(ex.map(ocr, imgs))
        ocr_bad = [k for k, ok, _ in got if not ok]
        ph = [k for k, ok, t in got if ok and not price_ok and PRICE.search(t)]
        nh = [k for k, ok, t in got if ok and not name_ok and name_in(t, names)]
        dv = daylib.versions(ctx)
        parts.append(("own OCR at 1 fps of every shipped render (every Day 1 final, product film, still and cover) reads every frame and finds no withheld name and no price",
                      len(vids) >= len(dv) >= 1 and len(got) >= 20 * len(dv) and not dec_bad and not ocr_bad and not ph and not nh,
                      f"{len(vids)} videos, {len(stills)} stills, {len(got)} images; failed decode {dec_bad[:2]}; failed OCR {ocr_bad[:2]}; price {ph[:3]}; name {nh[:3]}"))
        # own transcript of every Day 1 final (whisper-cli, the pipeline's pinned model): what is heard carries no name and no price
        tr_bad, th = [], []
        try:
            sys.path.insert(0, str(ctx.root / "03-pipelines"))
            from cut import common as cm
            model = str(cm.whisper_model())
        except Exception as exc:                        # no model: the transcript part fails
            model, tr_bad = None, [f"model: {type(exc).__name__}"]
        for v in dv if model else []:
            wav, stem = tmp / f"{v}.wav", tmp / f"{v}-tr"
            a = ctx.sh(["ffmpeg", "-nostdin", "-loglevel", "error", "-y", "-i", str(ctx.path(daylib.rel(v, "final-9x16.mp4"))), "-ar", "16000", "-ac", "1", str(wav)], timeout=120, cache=False)
            w = ctx.sh([shutil.which("whisper-cli") or "/opt/homebrew/bin/whisper-cli", "-m", model, "-f", str(wav), "-l", "en", "-np", "-otxt", "-of", str(stem)], timeout=240, cache=False) if a.ok else a
            tx = (stem.with_suffix(".txt")).read_text(errors="replace") if w.ok and stem.with_suffix(".txt").is_file() else None
            if tx is None or not tx.strip():
                tr_bad.append(v)
                continue
            if (not name_ok and name_in(tx, names)) or (not price_ok and PRICE.search(tx)):
                th.append(f"{v}: {tx.strip()[:60]!r}")
        parts.append(("own transcript of every Day 1 final's audio (whisper-cli here) holds no withheld name and no price", bool(dv) and not tr_bad and not th,
                      f"{len(dv)} transcripts; failed {tr_bad[:3]}; hits {th[:2]}"))
        # own planted test: a frame that shows a name and a price must be caught by this check's scanner, a plain frame must not
        draw_py = ("import sys\nfrom PIL import Image, ImageDraw, ImageFont\nim = Image.new('RGBA', (1080, 400), (0, 0, 0, 255))\n"
                   "ImageDraw.Draw(im).text((30, 150), sys.argv[1], fill='white', font=ImageFont.truetype(sys.argv[3], 64))\nim.save(sys.argv[2])\n")
        (tmp / "draw.py").write_text(draw_py)
        draw_bad = []

        def drawn(txt, out):
            # the verifier's own interpreter (it carries Pillow); no package download, nothing written outside the temp folder
            d = ctx.sh([sys.executable, "-I", str(tmp / "draw.py"), txt, str(out), FONT], timeout=60, cache=False)
            if not d.ok or not out.is_file():
                draw_bad.append(out.name)
                return ""
            c = ctx.sh([TESS, str(out), "-", "--psm", "11"], timeout=60, cache=False)
            if not c.ok:
                draw_bad.append(f"ocr {out.name}")
            return c.out if c.ok else ""
        planted = drawn(f"{FAKE} from $29 per month", tmp / "planted.png")
        control = drawn("Day one. We start anyway.", tmp / "control.png")
        caught = name_in(planted, [FAKE]) and bool(PRICE.search(planted))
        parts.append(("planted test: a frame drawn here with a name and a price is caught by this scan; a plain frame is not", not draw_bad and caught and not PRICE.search(control) and not name_in(control, [FAKE]),
                      f"planted read {re.sub(chr(10), ' ', planted.strip())[:50]!r}; control read {re.sub(chr(10), ' ', control.strip())[:40]!r}; failed {draw_bad}"))
        # planted QC test, run here on the production code: a temp brand.json withholds a made-up name; a 3 s cut of v1 with the
        # name burned in goes through the QC OCR gate (hg7.ocr_gate) and QC rule 6 (qc.checks.rules); the clean cut is the control
        qc_ok, qc_detail = False, ""
        try:
            sys.path.insert(0, str(ctx.root / "06-templates" / "motion" / "_tools"))
            import hg7
            from qc import checks as ck
            bd = tmp / "brand"
            bd.mkdir()
            shutil.copyfile(ctx.path("05-brand/claims.md"), bd / "claims.md")
            tb = dict(b, name_candidates=[FAKE], name_approved=False)
            (bd / "brand.json").write_text(json.dumps(tb), encoding="utf-8")
            pol = hg7.load_policy(str(bd / "brand.json"), str(bd / "claims.md"))
            v1 = ctx.path(daylib.rel("v1", "final-9x16.mp4"))
            ov = tmp / "overlay.png"
            d = ctx.sh([sys.executable, "-I", str(tmp / "draw.py"), FAKE, str(ov), FONT], timeout=60, cache=False)
            clean, cut = tmp / "clean.mp4", tmp / "planted-cut.mp4"
            c1 = ctx.sh(["ffmpeg", "-nostdin", "-loglevel", "error", "-y", "-ss", "4", "-t", "3", "-i", str(v1), "-an", "-c:v", "libx264", "-preset", "veryfast", "-crf", "16", str(clean)], timeout=120, cache=False)
            c2 = ctx.sh(["ffmpeg", "-nostdin", "-loglevel", "error", "-y", "-i", str(clean), "-i", str(ov), "-filter_complex", "[0:v][1:v]overlay=0:900", "-an", "-c:v", "libx264",
                         "-preset", "veryfast", "-crf", "16", str(cut)], timeout=120, cache=False) if d.ok and c1.ok else c1
            if not (d.ok and c1.ok and c2.ok):
                raise RuntimeError("could not build the planted cut")
            f_bad, n_bad, ocr_name = hg7.ocr_gate(cut, pol, every_s=1.0, workdir=tmp / "qc-bad")
            f_ok, n_ok, _ = hg7.ocr_gate(clean, pol, every_s=1.0, workdir=tmp / "qc-ok")
            nb = [f for f in f_bad if "withheld product name" in f]
            no = [f for f in f_ok if "withheld product name" in f]
            pk = ctx.path(daylib.rel("v1"))
            inputs = json.loads((pk / "inputs.json").read_text())
            rights = json.loads((pk / "rights.json").read_text())
            red = json.loads((pk / "redactions.json").read_text())
            base_texts = [("hook", str(inputs.get("hook") or ""))] + [(f"line {l.get('id')}", str(l.get("text") or "")) for l in (inputs.get("script") or {}).get("lines", [])]

            def rule6(extra, frames_found):
                chks, _ = ck.rules(base_texts + extra, brand_path=bd / "brand.json", claims_path=bd / "claims.md", frame_findings=frames_found, frames_checked=n_bad,
                                   sensitive=red, rights=rights, ai_generated=bool(inputs.get("ai_generated")), rehearsal=bool(rights.get("internal_rehearsal")),
                                   postable=False, consent=None, script=inputs.get("script") or {}, code_root=ctx.root / "03-pipelines")
                return next(x for x in chks if x["id"] == "rules.name")["pass"]
            r_cap = rule6([("caption", f"We chose the name {FAKE} for it.")], [])
            r_split = rule6([("cue 1", FAKE.split()[0]), ("cue 2", FAKE.split()[1])], []) if hg7.scan_texts([("cue 1", FAKE.split()[0]), ("cue 2", FAKE.split()[1])], pol) else True
            r_frame = rule6([], nb)
            r_ctl = rule6([], no)
            qc_ok = ocr_name == "tesseract" and n_bad >= 2 and bool(nb) and not no and r_cap is False and r_frame is False and r_ctl is True
            qc_detail = f"planted cut {n_bad} frames, {len(nb)} name findings; control {len(no)}; rule 6 caption {r_cap}, frame {r_frame}, control {r_ctl}; split cues {r_split} (info: production rule 6 scans texts one by one; this check's own joined cue scan covers split names)"
        except Exception as exc:
            qc_detail = f"planted QC test could not run: {type(exc).__name__}: {str(exc)[:80]}"
        parts.append(("planted QC test run here: a cut with a withheld name burned in and a caption naming it both fail QC rule 6; the clean cut passes", qc_ok, qc_detail))
    finally:
        checklib.rmtree(tmp)
    for v in daylib.versions(ctx):
        qc = daylib.qc_for(ctx, v)
        ents = [e for e in checklib.qc_checks(qc, "D6") if e.get("id") in ("rules.name", "rules.price")]
        same = bool(ctx.sha(daylib.rel(v, "final-9x16.mp4"))) and qc.get("sha256") == ctx.sha(daylib.rel(v, "final-9x16.mp4"))
        parts.append((f"{v} qc.json rules.name and rules.price pass and the qc.json is about the final bytes on disk", same and len(ents) == 2 and all(e.get("pass") for e in ents),
                      f"{len(ents)} entries; qc sha matches final {same}"))
    c = ctx.sh([str(ctx.path("06-templates/motion/_tools/mb")), "lint-copy"], timeout=120)
    parts.append(("motion block defaults hold no banned claim and no price (mb lint-copy)", c.ok and "PASS" in c.out, c.out.strip()[-80:]))
    parts.append(checklib.pytest_part(ctx, "pytest 03-pipelines/qc/tests (name and price rules, withheld names)", "03-pipelines/qc/tests", min_tests=10,
                                      require=QC_NAME_REQUIRED))
    return ctx.all_of(parts)
