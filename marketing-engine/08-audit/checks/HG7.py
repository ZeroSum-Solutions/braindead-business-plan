"""HG7: no product name or price renders while name_approved or price_approved is false in 05-brand/brand.json.
Own scan of every pack's text (caption cue text joined), own OCR of every frame of every shipped render, own whisper transcript of every shipped
audio track, own planted-name frame (drawn here, must be caught), a planted cut run here through the production QC OCR gate and rule 6 (must
fail; the clean cut must pass), each pack's qc.json bound to the final's bytes, and the motion-block and QC tests."""
import json
import re
import shutil
import sys
from concurrent.futures import ThreadPoolExecutor
from hashlib import file_digest
from html import unescape
from time import monotonic
from types import ModuleType, SimpleNamespace

from verify import checklib, daylib
from verify.ctx import Cmd


# Name, price and withheld-name rule tests that must each run and pass.
QC_NAME_REQUIRED = ("test_network_import_and_posting_host_are_found", "test_real_code_is_clean", "test_begging_in_any_part_fails",
                    "test_only_banned_phrase_frame_hits_are_second_read_and_non_frame_findings_stay", "test_each_doctored_property_fails_its_own_check",
                    "test_a_forged_approval_row_with_no_audit_record_is_not_ticked", "test_changed_bytes_after_approval_are_not_ticked")

TESS = "/opt/homebrew/bin/tesseract"
# Currency amounts, billing-context rates and standalone price labels; throughput is not a price.
_WORD = r"(?:zero|one|two|three|four|five|six|seven|eight|nine|ten|eleven|twelve|thirteen|fourteen|fifteen|sixteen|seventeen|eighteen|nineteen|twenty|thirty|forty|fifty|sixty|seventy|eighty|ninety|hundred|thousand|million|billion)"
_AMOUNT = rf"(?:\d[\d,.]*|{_WORD}(?:[\s-]+(?:and[\s-]+)?{_WORD})*(?:\s+point(?:\s+{_WORD})+)?)"
_CURRENCY = r"(?:usd|dollars?|bucks?|eur|euros?|gbp|pounds?|quid|cents?|cad|aud)"
_NONMONETARY = r"(?:seconds?|secs?|minutes?|mins?|hours?|hrs?|days?|weeks?|months?|years?|clicks?|steps?|tasks?|attempts?)"
_PERIOD = r"(?:mo|months?|yr|years?|seats?|users?|weeks?|days?|hours?)"
_RATE = rf"{_AMOUNT}(?:\s*/\s*{_PERIOD}|\s+(?:(?:per|a|an|each)\s+{_PERIOD}|monthly|yearly|annually|weekly|daily|hourly))\b"
_BILLING = r"(?:costs?|prices?|pricing|charges?|fees?|rates?|pay|paid|paying|billed|billing|plans?|subscriptions?|rent|lease)"
_OFFER = r"(?:it(?:['’]s|\s+is)|(?:get|start|subscribe|join|sign\s+up)(?:\s+(?:started|access|today|now))?\s+(?:for|at)|(?:available|yours)\s+(?:for|at))"
PRICE = re.compile(rf"[$€£]\s*(?:\d|{_AMOUNT}\b)|\b{_AMOUNT}\s*[$€£]|\b{_CURRENCY}\s*{_AMOUNT}\b|\b{_AMOUNT}\s*{_CURRENCY}\b|"
                   rf"\b(?:prices?|pricing|fees?|charges?)\b(?:\s+(?:is|are|of|at|from|for|starts?|starting|just|only))*\s*[:=]?\s*{_AMOUNT}\b|"
                   rf"\bcosts?\b(?:\s+(?:is|are|of|at|from|for|starts?|starting|just|only))*\s*[:=]?\s*(?>{_AMOUNT}\b)(?![\s-]+{_NONMONETARY}\b)|"
                   rf"\b(?:{_BILLING}|{_OFFER})(?:\s+(?:is|are|of|at|from|for|starts?|starting|just|only|you|us|now))*\s*[:=]?\s*{_RATE}|"
                   rf"\b{_RATE}\s+{_BILLING}\b|^[ \t(]*(?:(?:only|just|from|starting at)\s+)?{_RATE}[ \t)]*[.!]?[ \t]*$", re.I | re.M)
_TIME = r"(?:\d{2,}:)?[0-5]\d:[0-5]\d\.\d{3}"
_TIMING = re.compile(rf"{_TIME}[ \t]+-->[ \t]+{_TIME}(?:[ \t]+.*)?")
FONT = "/System/Library/Fonts/Helvetica.ttc"
FAKE = "Fieldwork Studio"                      # made up for the planted test; never a candidate name


class BoundedCtx:
    """Share one command budget, below the driver's 1200 s limit; exhaustion is missing evidence."""
    def __init__(self, ctx, seconds=1000):
        self.ctx, self.until = ctx, monotonic() + seconds

    def __getattr__(self, name):
        return getattr(self.ctx, name)

    def sh(self, argv, **kw):
        remaining = self.until - monotonic()
        if remaining <= 0:
            c = Cmd(list(argv), 124, "HG7 time budget exhausted: evidence incomplete", 0, timed_out=True)
            self.ctx.commands.append(c.record())
            return c
        kw["timeout"] = min(kw.get("timeout", 300), remaining)
        return self.ctx.sh(argv, **kw)


def ocr_images(ctx, imgs, cache):
    """Reuse only byte-identical images, retaining evidence for every frame and every failure."""
    keys, todo = [], {}
    for label, path in imgs:
        with path.open("rb") as f:
            key = file_digest(f, "sha256").digest()
        keys.append((label, key))
        if key not in cache:
            todo.setdefault(key, path)

    def ocr(item):
        key, path = item
        c = ctx.sh([TESS, str(path), "-", "--psm", "11"], timeout=60, cache=False)
        return key, (c.ok, c.out if c.ok else "")
    with ThreadPoolExecutor(max_workers=8) as ex:
        cache.update(ex.map(ocr, todo.items()))
    return [(label, *cache[key]) for label, key in keys]


def bounded_gate(ctx, production):
    # Private production module: bound its ffmpeg/OCR calls without changing shared imports or gate logic.
    gate = ModuleType("hg7_planted")
    gate.__file__ = production.__file__
    exec(compile(ctx.text(production.__file__), production.__file__, "exec"), vars(gate))

    def sh(argv, **kw):
        c = ctx.sh(argv, timeout=60, cache=False)
        if not c.ok:
            raise RuntimeError("planted QC subprocess failed or exhausted HG7's budget")
        return SimpleNamespace(returncode=c.rc, stdout=c.stdout if c.stdout is not None else c.out, stderr=c.out)
    gate.subprocess = SimpleNamespace(run=sh)
    return gate


def norm(s):
    return re.sub(r"[^a-z0-9]+", "", s.lower())


def vtt_text(t):
    """Join displayed cue payloads, excluding identifiers, settings and metadata blocks."""
    blocks = re.split(r"\n[ \t]*\n", t.lstrip("\ufeff").replace("\r\n", "\n").replace("\r", "\n"))
    if not re.match(r"WEBVTT(?:[ \t]|$)", blocks[0].split("\n", 1)[0]):
        raise ValueError("missing WebVTT header")
    keep = []
    for block in blocks[1:]:
        lines = block.splitlines()
        if not lines or re.match(r"(?:NOTE(?:[ \t]|$)|STYLE$|REGION$)", lines[0]):
            continue
        timing = 0 if "-->" in lines[0] else 1
        if timing >= len(lines) or not _TIMING.fullmatch(lines[timing]):
            raise ValueError("invalid WebVTT cue timing")
        keep.extend(unescape(re.sub(r"<[^>]+>", "", ln)).strip() for ln in lines[timing + 1:])
    return " ".join(keep)


def name_in(t, names):
    low = t.lower()
    for n in names:
        pattern = re.escape(n.lower().strip())
        if len(norm(n)) >= 4:
            pattern += "|" + r"[^a-z0-9]*".join(norm(n))
        if re.search(rf"(?<![a-z0-9])(?:{pattern})(?![a-z0-9])", low):
            return True
    return False


def video_frames(ctx, video, directory):
    """Decode without temporal sampling and verify the frame count independently."""
    p = ctx.sh(["ffprobe", "-v", "error", "-select_streams", "v:0", "-count_frames", "-show_entries", "stream=nb_read_frames",
                "-of", "json", str(video)], timeout=180, cache=False)
    streams = (checklib.cmd_json(p).get("streams") or []) if p.ok else []
    expected = str(streams[0].get("nb_read_frames", "")) if streams else ""
    c = ctx.sh(["ffmpeg", "-nostdin", "-loglevel", "error", "-xerror", "-y", "-i", str(video), "-map", "0:v:0",
                "-vf", "scale='min(2160,iw*2)':-2,format=gray", "-fps_mode", "passthrough", str(directory / "f%08d.png")], timeout=180, cache=False)
    frames = sorted(directory.glob("f*.png"))
    return frames, c.ok and expected.isdigit() and int(expected) > 0 and len(frames) == int(expected)


def run(ctx):
    ctx = BoundedCtx(ctx)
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
        # Own OCR of every decoded frame; failed or incomplete decode and failed OCR fail the part.
        vids = sorted(p for p in ctx.O.rglob("*.mp4") if not p.name.startswith(("proxy-", "original-excerpts")) and "seeded" not in p.parts)
        stills = sorted(list((ctx.O / "stills").glob("*.png")) + list((ctx.O / "day01").glob("v*/cover.png")))
        dec_bad, cache = [], {}
        got = ocr_images(ctx, [(ctx.rel(p), p) for p in stills], cache)
        for k, vp in enumerate(vids):
            ctx.sha(vp)
            d = tmp / f"v{k}"
            d.mkdir()
            fr, complete = video_frames(ctx, vp, d)
            if not complete:
                dec_bad.append(ctx.rel(vp))
            got += ocr_images(ctx, [(f"{ctx.rel(vp)}@frame {i + 1}", f) for i, f in enumerate(fr)], cache)
            checklib.rmtree(d)
        ocr_bad = [k for k, ok, _ in got if not ok]
        ph = [k for k, ok, t in got if ok and not price_ok and PRICE.search(t)]
        nh = [k for k, ok, t in got if ok and not name_ok and name_in(t, names)]
        dv = daylib.versions(ctx)
        parts.append(("own OCR of every frame of every shipped render (every Day 1 final, product film, still and cover) finds no withheld name and no price",
                      len(vids) >= len(dv) >= 1 and len(got) >= 20 * len(dv) and not dec_bad and not ocr_bad and not ph and not nh,
                      f"{len(vids)} videos, {len(stills)} stills, {len(got)} images; failed decode {dec_bad[:2]}; failed OCR {ocr_bad[:2]}; price {ph[:3]}; name {nh[:3]}"))
        # Transcribe every audio stream; empty text needs a successful, explicitly empty segment report.
        tr_bad, th, transcribed = [], [], 0
        try:
            sys.path.insert(0, str(ctx.root / "03-pipelines"))
            from cut import common as cm
            model = str(cm.whisper_model())
        except Exception as exc:                        # no model: the transcript part fails
            model, tr_bad = None, [f"model: {type(exc).__name__}"]
        for k, vp in enumerate(vids if model else []):
            ctx.sha(vp)
            p = ctx.sh(["ffprobe", "-v", "error", "-select_streams", "a", "-show_entries", "stream=index", "-of", "json", str(vp)], timeout=120, cache=False)
            streams = (checklib.cmd_json(p).get("streams") or []) if p.ok else []
            if not streams or any(type(s.get("index")) is not int or s["index"] < 0 for s in streams):
                tr_bad.append(f"{ctx.rel(vp)}: audio probe or no audio")
                continue
            for s in streams:
                index = s["index"]
                label = f"{ctx.rel(vp)} audio {index}"
                wav, stem = tmp / f"a{k}-{index}.wav", tmp / f"a{k}-{index}-tr"
                a = ctx.sh(["ffmpeg", "-nostdin", "-loglevel", "error", "-xerror", "-y", "-i", str(vp), "-map", f"0:{index}", "-vn", "-ar", "16000", "-ac", "1", str(wav)], timeout=120, cache=False)
                w = ctx.sh([shutil.which("whisper-cli") or "/opt/homebrew/bin/whisper-cli", "-m", model, "-f", str(wav), "-l", "en", "-np", "-otxt", "-oj", "-of", str(stem)], timeout=240, cache=False) if a.ok else a
                tx = stem.with_suffix(".txt").read_text(errors="replace") if w.ok and stem.with_suffix(".txt").is_file() else None
                if tx is not None and not tx.strip():
                    try:
                        report = json.loads(stem.with_suffix(".json").read_text())
                    except (OSError, ValueError):
                        report = None
                    if not isinstance(report, dict) or report.get("transcription") != []:
                        tx = None
                if tx is None:
                    tr_bad.append(label)
                    continue
                transcribed += 1
                if (not name_ok and name_in(tx, names)) or (not price_ok and PRICE.search(tx)):
                    th.append(f"{label}: {tx.strip()[:60]!r}")
        parts.append(("own transcript of every shipped video's audio tracks (whisper-cli here) holds no withheld name and no price", bool(dv) and bool(vids) and transcribed >= len(vids) and not tr_bad and not th,
                      f"{len(vids)} videos, {transcribed} transcripts; failed {tr_bad[:3]}; hits {th[:2]}"))
        # own planted test: a frame that shows a name and a price must be caught by this check's scanner, a plain frame must not
        draw_py = ("import sys\nfrom PIL import Image, ImageDraw, ImageFont\nim = Image.new('RGBA', (1080, 400), (0, 0, 0, 255))\n"
                   "ImageDraw.Draw(im).text((30, 150), sys.argv[1], fill='white', font=ImageFont.truetype(sys.argv[3], 64))\nim.save(sys.argv[2])\n")
        (tmp / "draw.py").write_text(draw_py)
        draw_bad = []

        def drawn(txt, out):
            # the verifier's own interpreter (it carries Pillow); no package download, nothing written outside the temp folder
            d = ctx.sh([sys.executable, "-I", "-B", str(tmp / "draw.py"), txt, str(out), FONT], timeout=60, cache=False)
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
            hg7 = bounded_gate(ctx, hg7)
            bd = tmp / "brand"
            bd.mkdir()
            shutil.copyfile(ctx.path("05-brand/claims.md"), bd / "claims.md")
            tb = dict(b, name=None, product_name=None, name_candidates=[FAKE], name_approved=False)
            (bd / "brand.json").write_text(json.dumps(tb), encoding="utf-8")
            pol = hg7.load_policy(str(bd / "brand.json"), str(bd / "claims.md"))
            v1 = ctx.path(daylib.rel("v1", "final-9x16.mp4"))
            ov = tmp / "overlay.png"
            d = ctx.sh([sys.executable, "-I", "-B", str(tmp / "draw.py"), FAKE, str(ov), FONT], timeout=60, cache=False)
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
        c = ctx.sh([sys.executable, "-I", "-B", str(ctx.path("06-templates/motion/_tools/mb")), "lint-copy"], timeout=120, cwd=tmp)
        parts.append(("motion block defaults hold no banned claim and no price (mb lint-copy)", c.ok and "PASS" in c.out, c.out.strip()[-80:]))

        def test_sh(argv, **kw):
            # Preserve checklib's test requirements; contain dependency and test caches, including nested uv calls.
            return ctx.sh(argv, cwd=tmp, env={"TMPDIR": str(tmp), "UV_CACHE_DIR": str(tmp / "uv-cache"),
                          "UV_PYTHON_INSTALL_DIR": str(tmp / "python"), "XDG_CACHE_HOME": str(tmp / "cache"),
                          "PYTHONDONTWRITEBYTECODE": "1", "PYTHONPATH": str(ctx.root / "03-pipelines")}, **kw)
        parts.append(checklib.pytest_part(SimpleNamespace(sh=test_sh), "pytest 03-pipelines/qc/tests (name and price rules, withheld names)",
                                          str(ctx.path("03-pipelines/qc/tests")), min_tests=10, extra=("--basetemp", str(tmp / "pytest")), require=QC_NAME_REQUIRED))
    finally:
        checklib.rmtree(tmp)
    for v in daylib.versions(ctx):
        qc = daylib.qc_for(ctx, v)
        ents = [e for e in checklib.qc_checks(qc, "D6") if e.get("id") in ("rules.name", "rules.price")]
        same = bool(ctx.sha(daylib.rel(v, "final-9x16.mp4"))) and qc.get("sha256") == ctx.sha(daylib.rel(v, "final-9x16.mp4"))
        parts.append((f"{v} qc.json rules.name and rules.price pass and the qc.json is about the final bytes on disk", same and len(ents) == 2 and all(e.get("pass") for e in ents),
                      f"{len(ents)} entries; qc sha matches final {same}"))
    if monotonic() >= ctx.until:
        parts.append(("HG7 evidence collection completed within the driver limit", False, "time budget exhausted; evidence incomplete"))
    return ctx.all_of(parts)
