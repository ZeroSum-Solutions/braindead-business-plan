"""E3: independent name/price scans, planted QC rule checks and bound canvas export evidence."""
import json
import mimetypes
import re
import shutil
import sys
import time
import unicodedata
import xml.etree.ElementTree as ET
from concurrent.futures import ThreadPoolExecutor
from copy import copy
from email import policy
from email.parser import BytesParser
from html.parser import HTMLParser
from types import SimpleNamespace
from urllib.parse import quote, unquote, urlsplit

from verify import checklib, daylib


# QC tests this row needs by name; pytest_part requires each to have run and passed.
QC_REQUIRED = ("test_clean_passes_everything", "test_each_doctored_property_fails_its_own_check", "test_empty_frame_fails_safe_zone",
               "test_outside_band_fails_inside_passes", "test_font_check", "test_late_caption_shows_up",
               "test_overlapping_chunks_fail", "test_begging_in_any_part_fails", "test_lost_negation_is_caught",
               "test_a_forged_approval_row_with_no_audit_record_is_not_ticked")

O = "07-outputs/acceptance-01"
WORD = r"(?:zero|one|two|three|four|five|six|seven|eight|nine|ten|eleven|twelve|thirteen|fourteen|fifteen|sixteen|seventeen|eighteen|nineteen|twenty|thirty|forty|fifty|sixty|seventy|eighty|ninety|hundred|thousand|million|billion)"
AMOUNT = rf"(?:\d[\d,.]*|{WORD}(?:[\s-]+(?:and[\s-]+)?{WORD})*)"
NONMONEY_UNIT = r"(?:seconds?|minutes?|hours?|days?|weeks?|months?|years?|met(?:er|re)s?|kilomet(?:er|re)s?|miles?|grams?|kilograms?|lit(?:er|re)s?|bytes?)"
MONEY_AMOUNT = rf"(?!{AMOUNT}\s+(?:of|{NONMONEY_UNIT})\b){AMOUNT}\b"
MONEY_SYMBOL = r"[$€£¥￥]"
CURRENCY = (r"(?:usd|(?:(?:u\.?s\.?|united\s+states|canadian|australian|new\s+zealand|hong\s+kong|singapore)\s+)?dollars?|"
            r"eur|euros?|gbp|pounds?\s+sterling|british\s+pounds?|cents?|cad|aud|chf|jpy|yen|cny|rmb|yuan)")
PERIOD = r"(?:mo|months?|yr|years?|seats?|users?|weeks?|days?|hours?)"
CADENCE = rf"(?:\s*/\s*{PERIOD}\b|\s+(?:(?:per|a|an|each)\s+{PERIOD}|monthly|yearly|annually|weekly|daily|hourly)\b)"
FINANCE = r"(?:prices?|pricing|fees?|billed|billing|rates?)"
MONEY_LINK = r"(?:is|are|was|were|at|from|only|just|now|you|us|me|them|will|be|pay|costs?|of|a|an|flat|fixed|total|about|around|roughly|approximately|nearly|under|over|up\s+to|at\s+(?:least|most)|between|comes?\s+to|works?\s+out\s+to|runs?)"
MONEY_PREFIX = (rf"(?:\s+(?:for|of)\s+[^\n.!?;:]+?\s+(?:is|are|was|were|starts?\s+at|starting\s+at)\b)?"
                rf"\s*(?:{MONEY_LINK}\b\s*|[:=]\s*|{AMOUNT}\s+(?:and|to)\s*)*")
PRICE = re.compile(rf"{MONEY_SYMBOL}\s*(?:\d|{AMOUNT}\b)|\b{CURRENCY}\s*{AMOUNT}\b|\b{AMOUNT}\s*(?:{CURRENCY}\b|{MONEY_SYMBOL})|"
                   rf"\b{FINANCE}\b{MONEY_PREFIX}{MONEY_AMOUNT}(?:{CADENCE}|\s+pounds?\b)?|"
                   rf"\b(?:costs?|pays?|paying|paid|charges?)\b{MONEY_PREFIX}{MONEY_AMOUNT}(?:\s+(?:hundred|thousand|million|billion)\b)?"
                   rf"(?:{CADENCE}|\s+(?:pounds?|for|each|total|upfront|including|plus)\b|(?=\s*(?:[.!?;,](?!\d)|\Z)))|"
                   rf"\b(?:subscriptions?|subscribe|memberships?|tiers?)\b{MONEY_PREFIX}(?:(?=\d){MONEY_AMOUNT}|{MONEY_AMOUNT}(?:{CADENCE}|\s+pounds?\b|(?=[ \t]*(?:[.!?;,\n]|$))))|"
                   rf"\b(?:solo|starter|basic|standard|plus|pro|premium|business|enterprise)(?:\s+(?:plans?|tiers?))?(?:\s*:\s*|\s+(?:(?:is|are|was|were)\s+)?){AMOUNT}{CADENCE}|"
                   rf"\b\w+\s+(?:plan|tier)(?:\s*:\s*|\s+){AMOUNT}{CADENCE}|"
                   rf"(?:^|[.!?;:,\n])\s*(?:only|just|from)\s+{AMOUNT}(?:{CADENCE}|\s+pounds?\b)|"
                   rf"\b(?:for\s+(?:(?:only|just)\s+)?|at\s+(?:only|just)\s+){AMOUNT}{CADENCE}|"
                   rf"\b(?:starts?\s+at|starting\s+at)\s+{AMOUNT}{CADENCE}|"
                   rf"\b(?:only|just|from|starts?\s+at|starting(?:\s+at)?)\s+\d[\d,.]*{CADENCE}|"
                   rf"^[ \t]*\d[\d,.]*{CADENCE}[ \t]*[.!]?[ \t]*$", re.I | re.M)
CANVAS_VERB = r"(?:made|built|designed|created|exported|generated|rendered|drawn)"
CANVAS_PREP = r"(?:in|on|with|by|using|from|via)"
CANVAS_ACTION = (r"(?:to\s+(?:\w+ly\s+)*(?:make|build|design|create|export|generate|render|draw)|"
                 r"for\s+(?:making|building|designing|creating|exporting|generating|rendering|drawing))")
CANVAS = re.compile(rf"\b{CANVAS_VERB}(?:\s+(?!(?:and|but|or|nor|{CANVAS_VERB})\b)[\w'’-]+)*?\s+{CANVAS_PREP}\s+(?:the\s+|our\s+)?canvas\b|"
                    rf"\bcanvas[\s\u2010-\u2015-]+{CANVAS_VERB}\b|"
                    rf"\b(?:use[ds]?|using)\s+(?:the\s+|our\s+)?canvas\s+{CANVAS_ACTION}\b|"
                    rf"\bcanvas\s+(?:(?:is|are|was|were|has|have|had|be|been|being|gets?|got|will|would|can|could|may|might|must|should|not|never|only|\w+ly|\w+n['’]t)\s+)*used\s+{CANVAS_ACTION}\b", re.I)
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


def html_text(text, ctx=None, source=None):
    return rendered_html(text, ctx, source)


def subtitle_text(text):
    text = re.sub(r"<\d{2}:\d{2}:\d{2}\.\d{3}>|\{\\[^}]*\}", "", text)
    parsed = HTMLText()
    parsed.feed(text)
    parsed.close()
    return " ".join("".join(parsed.text).split())


def subtitle_file(ctx, path):
    if path.suffix.lower() in {".scc", ".ass", ".ssa"}:
        decoded = ctx.sh(["ffmpeg", "-nostdin", "-loglevel", "error", "-xerror", "-protocol_whitelist", "file",
                          "-i", str(path), "-map", "0:s:0", "-f", "srt", "pipe:1"], timeout=60, cache=False)
        if not decoded.ok:
            raise checklib.MeasureError(f"subtitle decode failed: {ctx.rel(path)}; exit {decoded.rc}")
        return subtitle_text(decoded.stdout)
    if path.suffix.lower() in {".ttml", ".dfxp"}:
        def cue(node):
            boundary = " " if node.tag.rsplit("}", 1)[-1] in {"p", "div", "br"} else ""
            return boundary + (node.text or "") + "".join(cue(c) + (c.tail or "") for c in node) + boundary
        try:
            root = ET.fromstring(path.read_bytes())
            return "\n".join(cue(p) for p in root.iter() if p.tag.rsplit("}", 1)[-1] == "p")
        except ET.ParseError as exc:
            raise checklib.MeasureError(f"subtitle XML decode failed: {ctx.rel(path)}") from exc
    try:
        return subtitle_text(path.read_text("utf-8-sig"))
    except UnicodeError as exc:
        raise checklib.MeasureError(f"subtitle text decode failed: {ctx.rel(path)}") from exc


def rendered_html(html, ctx=None, source=None):
    """Scan visible layout and pixels; fulfill local resources from hashed bytes, never the network."""
    from _lib import envsafe
    from playwright.sync_api import sync_playwright
    tmp = checklib.tempdir("e3-html-")
    try:
        env = envsafe.tool_env()
        env.update({k: str(tmp) for k in ("HOME", "TMPDIR", "XDG_CACHE_HOME", "XDG_CONFIG_HOME")})
        with sync_playwright() as pw:
            context = pw.chromium.launch_persistent_context(str(tmp / "profile"), headless=True, offline=True,
                service_workers="block", accept_downloads=False, downloads_path=str(tmp), traces_dir=str(tmp), env=env,
                args=["--single-process", "--no-zygote", "--in-process-gpu", "--disable-background-networking", "--host-resolver-rules=MAP * ~NOTFOUND"])
            try:
                blocked, loaded, snapshots, texts = [], [], [], []
                url = "https://e3.invalid/" + (quote(ctx.rel(source)) if ctx is not None and source is not None else "document.html")
                def block(route):
                    request = route.request
                    if request.url == url and request.method == "GET" and not loaded:
                        loaded.append(True)
                        route.fulfill(status=200, content_type="text/html; charset=utf-8", body=html)
                        return
                    target = urlsplit(request.url)
                    if ctx is not None and target.scheme == "https" and target.netloc == "e3.invalid" and request.method == "GET" and not request.is_navigation_request():
                        asset = (ctx.root / unquote(target.path).lstrip("/")).resolve()
                        if asset.is_relative_to(ctx.root.resolve()) and asset.is_file():
                            ctx.sha(asset)
                            route.fulfill(status=200, content_type=mimetypes.guess_type(asset.name)[0] or "application/octet-stream", body=asset.read_bytes())
                            return
                    blocked.append(True)
                    route.abort()
                def block_socket(socket):
                    blocked.append(True)
                    socket.close()
                context.route("**/*", block)
                context.route_web_socket("**/*", block_socket)
                page = context.pages[0]
                for width, height in ((1280, 720), (390, 844)):
                    page.set_viewport_size({"width": width, "height": height})
                    loaded.clear()
                    page.goto(url, wait_until="load", timeout=15000)
                    page.evaluate("async () => { await document.fonts.ready; }")
                    snapshot = context.new_cdp_session(page).send("DOMSnapshot.captureSnapshot", {"computedStyles": [
                        "visibility", "opacity", "font-size", "color", "-webkit-text-fill-color", "content-visibility", "display"]})
                    controls = page.locator("input,textarea,select").evaluate_all("""els => els
                        .filter(e => e.checkVisibility({checkOpacity:true, checkVisibilityCSS:true}) &&
                            !['hidden','password','checkbox','radio','file','image','range','color'].includes(e.type))
                        .map(e => e.tagName === 'SELECT' ? Array.from(e.selectedOptions, o => o.text).join(' ') : e.value)""")
                    if blocked:
                        raise checklib.MeasureError("HTML requires blocked resources; rendered text is incomplete")
                    if page.locator("img").evaluate_all("els => els.some(e => e.checkVisibility() && (!e.complete || !e.naturalWidth))"):
                        raise checklib.MeasureError("HTML image decode failed; rendered pixels are incomplete")
                    visual = page.locator("img,svg,math,canvas,video,iframe,object,embed,input[type=image]").count() or page.evaluate("""() =>
                        [...document.querySelectorAll('*')].some(e => [null,'::before','::after','::marker'].some(p => {
                            const s = getComputedStyle(e, p);
                            return ['background-image','border-image-source','list-style-image','mask-image','content']
                                .some(k => s.getPropertyValue(k).includes('url('));
                        }))""")
                    pixel_text = ""
                    if visual:
                        pixels = tmp / "page.png"
                        page.screenshot(path=str(pixels), full_page=True, timeout=15000)
                        ocr = ctx.sh([TESS, str(pixels), "-", "--psm", "11"], timeout=60,
                                     env={"OMP_THREAD_LIMIT": "1"}, cache=False)
                        if not ocr.ok:
                            raise checklib.MeasureError(f"HTML pixel OCR failed: exit {ocr.rc}")
                        pixel_text = ocr.out
                    if blocked:
                        raise checklib.MeasureError("HTML requires blocked resources; rendered pixels are incomplete")
                    snapshots.append(snapshot)
                    texts.extend((*controls, pixel_text))
            finally:
                context.close()
        for snapshot in snapshots:
            strings = snapshot["strings"]
            for doc in snapshot["documents"]:
                nodes, layout = doc["nodes"], doc["layout"]
                children, text = {}, {}
                for i, parent in enumerate(nodes["parentIndex"]):
                    children.setdefault(parent, []).append(i)
                styles = {n: [strings[s] for s in v] for n, v in zip(layout["nodeIndex"], layout["styles"])}
                for node, value, bounds in zip(layout["nodeIndex"], layout["text"], layout["bounds"]):
                    s, ancestor, hidden = styles[node], node, False
                    while ancestor >= 0:
                        a = styles.get(ancestor)
                        hidden |= bool(a and (float(a[1]) == 0 or a[5] == "hidden"))
                        ancestor = nodes["parentIndex"][ancestor]
                    if value >= 0 and not hidden and s[0] == "visible" and float(s[2].removesuffix("px")) > 0 and min(bounds[2:]) > 0 \
                            and not any(re.search(r"^rgba\(.*?,\s*0(?:\.0*)?\)$|/\s*0(?:\.0*)?\)$", c) for c in s[3:5]):
                        text[node] = text.get(node, "") + strings[value]
                pseudo = nodes.get("pseudoType", {"index": [], "value": []})
                order = {i: {"before": -1, "marker": -1, "after": 1}.get(strings[v], 0) for i, v in zip(pseudo["index"], pseudo["value"])}
                def walk(node, separate=False):
                    display = styles[node][6] if nodes["nodeType"][node] == 1 and styles.get(node) else ""
                    block = (bool(display) and not display.startswith("inline") and display not in {"contents", "none"}) \
                        or strings[nodes["nodeName"][node]].lower() == "br" or (separate and node in order)
                    return (" " if block else "") + text.get(node, "") + "".join(walk(c, separate) for c in sorted(children.get(node, []), key=lambda c: order.get(c, 0))) + (" " if block else "")
                texts.extend((walk(0), walk(0, True)))
        return "\n".join(texts)
    except checklib.MeasureError:
        raise
    except Exception as exc:
        raise checklib.MeasureError(f"HTML rendering failed: {type(exc).__name__}") from exc
    finally:
        checklib.rmtree(tmp)


def canvas_claim(text):
    negation = r"(?:not(?!\s+only\b)|never|neither|nor|without|\w+n['’]t)"
    for match in CANVAS.finditer(text):
        prefix = text[:match.start()]
        before = re.search(rf"\b{negation}\s+(?:(?:\w+ly|ever|even|been|be|being|fully|before)\s+)*$", prefix, re.I)
        inside = re.search(rf"\b(?:not(?!\s+only\b)|never)\s+(?:\w+ly\s+)*{CANVAS_PREP}\b", match.group(), re.I)
        passive_negated = re.search(rf"\b{negation}\s+(?:(?:\w+ly|ever|even|been|be|being|fully)\s+)*used\b", match.group(), re.I)
        if not before and not inside and not passive_negated:
            return True
    return False


def email_text(raw, ctx=None, source=None):
    message = BytesParser(policy=policy.default).parsebytes(raw)
    texts = []
    for part in message.walk():
        texts.extend(str(value) for _, value in part.items())
        if part.get_content_maintype() == "text":
            text = part.get_content(errors="strict")
            texts.append(html_text(text, ctx, source) if part.get_content_subtype() == "html" else text)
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


def embedded_subtitles(ctx, video):
    ctx.sha(video)
    probe = ctx.sh(["ffprobe", "-v", "error", "-protocol_whitelist", "file", "-select_streams", "s",
                    "-show_entries", "stream=index", "-of", "json", str(video)], timeout=60, cache=False)
    try:
        streams = json.loads(probe.stdout if probe.stdout is not None else probe.out)["streams"] if probe.ok else None
        if not isinstance(streams, list) or any(not isinstance(s, dict) or type(s.get("index")) is not int or s["index"] < 0 for s in streams) \
                or len({s["index"] for s in streams}) != len(streams):
            raise ValueError("incomplete stream inventory")
    except (ValueError, KeyError, TypeError) as exc:
        raise checklib.MeasureError(f"embedded subtitle probe failed: {ctx.rel(video)}") from exc
    texts = []
    for stream in streams:
        index = stream["index"]
        decoded = ctx.sh(["ffmpeg", "-nostdin", "-loglevel", "error", "-xerror", "-protocol_whitelist", "file",
                          "-i", str(video), "-map", f"0:{index}", "-f", "srt", "pipe:1"], timeout=60, cache=False)
        if not decoded.ok:
            raise checklib.MeasureError(f"embedded subtitle decode failed or unsupported stream: {ctx.rel(video)}#{index}; exit {decoded.rc}")
        texts.append((index, subtitle_text(decoded.stdout if decoded.stdout is not None else decoded.out)))
    return texts


def transcript(ctx, video, work, version):
    """Map all audio: the WAV muxer rejects multiple streams instead of silently skipping one."""
    from cut import common
    wav, stem = work / f"{version}.wav", work / f"{version}-transcript"
    model = common.whisper_model()
    a = ctx.sh(["ffmpeg", "-nostdin", "-loglevel", "error", "-y", "-i", str(video), "-map", "0:a", "-vn", "-ar", "16000", "-ac", "1", str(wav)], timeout=120, cache=False)
    w = ctx.sh([shutil.which("whisper-cli") or "/opt/homebrew/bin/whisper-cli", "-m", str(model), "-f", str(wav), "-l", "en", "-np", "-otxt", "-oj", "-of", str(stem)], timeout=240, cache=False) if a.ok else a
    if not a.ok or not w.ok or not stem.with_suffix(".txt").is_file():
        raise checklib.MeasureError("audio decode or transcription failed or produced no output")
    text = stem.with_suffix(".txt").read_text(errors="replace")
    if not text.strip():
        result = json.loads(stem.with_suffix(".json").read_text())
        segments = result.get("transcription") if isinstance(result, dict) else None
        if not isinstance(segments, list) or any(not isinstance(s, dict) or not isinstance(s.get("text"), str) or s["text"].strip() for s in segments):
            raise checklib.MeasureError("empty transcript without verified absence of speech")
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


def name_text(text):
    text = "".join(c for c in unicodedata.normalize("NFKC", text).casefold()
                   if unicodedata.category(c) != "Cf" and c != "\u034f" and not "\ufe00" <= c <= "\ufe0f"
                   and not "\U000e0100" <= c <= "\U000e01ef")
    return " ".join(text.split())


def name_rx(names):
    """Withheld names on word boundaries (no 'Keel' inside 'make elements'); a multi-word name also matches with any separator."""
    out = []
    for n in names:
        words = re.findall(r"[^\W_]+", name_text(n))
        if not words:
            raise checklib.MeasureError("nonempty withheld name has no matcher")
        unspaced = any(unicodedata.name(c, "").startswith(("CJK", "HIRAGANA", "KATAKANA", "HANGUL")) for c in "".join(words))
        out.append(re.compile(("" if unspaced else r"(?<!\w)") + r"[\W_]{0,3}".join(map(re.escape, words)) + ("" if unspaced else r"(?!\w)")))
    return out


def _run(ctx):
    sys.path.insert(0, str(ctx.root / "06-templates" / "motion" / "_tools"))
    import hg7
    parts = []
    b = ctx.json("05-brand/brand.json", {}) or {}
    name_ok, price_ok = b.get("name_approved") is True, b.get("price_approved") is True
    names = [n for n in [b.get("name"), b.get("product_name"), *(b.get("name_candidates") or [])] if isinstance(n, str) and n.strip()]
    nrx = name_rx(names)

    def name_in(t):
        if name_ok:
            return False
        t = name_text(t)
        return any(r.search(t) for r in nrx)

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
    subtitles = {p for p in O_.rglob("*") if p.is_file() and p.suffix.lower() in {".vtt", ".srt", ".ass", ".ssa", ".ttml", ".dfxp", ".sbv", ".scc"}}
    files = sorted({p for g in groups.values() for p in g} | subtitles)
    price_hits, name_hits, canvas_hits = [], [], set()
    for p in files:
        ctx.sha(p)
        t = subtitle_file(ctx, p) if p in subtitles else email_text(p.read_bytes(), ctx, p) if p.suffix == ".eml" else p.read_text("utf-8", "ignore")
        if p.suffix == ".html":
            t = html_text(t, ctx, p)
        m = PRICE.search(URL.sub("", t))
        if not price_ok and m:
            price_hits.append(f"{p.relative_to(O_)}: {m.group(0)}")
        if name_in(t):
            name_hits.append(str(p.relative_to(O_)))
        if canvas_claim(t):
            canvas_hits.add(str(p.relative_to(O_)))
    empty = [g for g, v in groups.items() if not v]
    parts.append(("this check's own price regex finds no price, and no withheld name, in any shipped text (film plans, claims and fidelity of v1 and v2, slides and covers, AEO pages, emails, day scripts, captions and every shipped subtitle)",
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
        def read_image(item):
            where, p = item
            return where, ctx.sh([TESS, str(p), "-", "--psm", "11"], timeout=60,
                                 env={"OMP_THREAD_LIMIT": "1"}, cache=False)

        with ThreadPoolExecutor(max_workers=8) as pool:
            for where, c in pool.map(read_image, imgs):
                nimg += 1
                if not c.ok:
                    errs.append(f"{where}: tesseract exit {c.rc}")
                    continue
                m = PRICE.search(c.out)
                if not price_ok and m:
                    ocr_hits.append(f"{where}: price {m.group(0)}")
                if name_in(c.out):
                    ocr_hits.append(f"{where}: withheld name")
                if canvas_claim(c.out):
                    canvas_hits.add(where.split("#", 1)[0])
        tr_bad, tr_hits, sub_bad, sub_hits, nsub = [], [], [], [], 0
        for rel, tag in films:
            try:
                text = transcript(ctx, ctx.path(rel), tmp, tag)
                if name_in(text) or (not price_ok and PRICE.search(text)):
                    tr_hits.append(rel)
                if canvas_claim(text):
                    canvas_hits.add(str(ctx.path(rel).relative_to(O_)))
            except Exception as exc:
                tr_bad.append(f"{rel}: {type(exc).__name__}")
            try:
                for index, text in embedded_subtitles(ctx, ctx.path(rel)):
                    nsub += 1
                    if name_in(text) or (not price_ok and PRICE.search(text)):
                        sub_hits.append(f"{rel}#{index}")
                    if canvas_claim(text):
                        canvas_hits.add(str(ctx.path(rel).relative_to(O_)))
            except checklib.MeasureError as exc:
                sub_bad.append(str(exc))
        parts.append(("own transcript of every delivered product film (v1, v2, all three formats) and Day 1 final holds no withheld name or price; multiple audio streams are rejected", bool(vs) and not tr_bad and not tr_hits,
                      f"{len(films)} films; errors {tr_bad[:3]}; hits {tr_hits[:3]}"))
        parts.append(("every embedded subtitle stream of every delivered product film and Day 1 final is decoded and scanned for withheld names, prices and canvas claims; unsupported streams fail",
                      bool(vs) and not sub_bad and not sub_hits, f"{len(films)} films; {nsub} subtitle streams; errors {sub_bad[:3]}; hits {sub_hits[:3]}"))
    finally:
        checklib.rmtree(tmp)
    parts.append(("this check's own OCR of every frame of every delivered film (v1 and v2, all three formats and every Day 1 final), and every slide and cover finds no price and no withheld name; every decode and OCR succeeded",
                  bool(vs) and nimg > 0 and not errs and not ocr_hits and any("slide-" in w for w, _ in imgs), f"{nimg} images; errors {errs[:3]}; hits {ocr_hits[:3]}"))
    # planted: the scanner must catch a planted price and canvas claim, and not a plain line
    parts.append(("planted lines: prices and made-in, exported-from and canvas-made claims are caught by this scan; plain lines are not",
                  all(PRICE.search(t) for t in ("From $29 a seat", "12 USD", "Only 29 €", "9 per month", "29 US dollars per month", "twenty-nine U.S. dollars", "The price is nine per month", "The price is 29.", "Price: 29 CHF.", "Price: ¥2900", "Membership is 29 per month.", "Try Pro: 29/month today.", "Pro 29/month", "Pro is 29/month.", "Welcome. Only nine per month.", "Pay two pounds.", "We charge two per month.", "We charge 29.", "This work costs two dollars per hour.", URL.sub("", '<a href="https://x.test">$29</a>')))
                  and all(canvas_claim(t) for t in ("Made in the canvas by an agent", "Exported from the canvas", "Canvas-made", "This film was made on our canvas", "Made entirely in the canvas", "We used the canvas to create this film.", "The canvas was used to create this film.", "This film was created via the canvas."))
                  and not any(PRICE.search(t) for t in ("A customer asks. A person decides.", "We publish two updates per month", "We ship one a day", "We review 9 per month", "Our plan is two per week.", "The parcel weighs two pounds.", "Our subscription lets us publish two per week.", "The subscription is one of our existing tools.", "This work costs two hours.", "We charge two phones at once.", "We pay two developers."))
                  and not any(canvas_claim(t) for t in ("A screen capture of the canvas in use", "This film was not made in the canvas", "We did not use the canvas to create this film.", "The canvas was not used to create this film.", "The canvas wasn't used to create this film.", "The canvas has never been used to create this film.", "This film was not created via the canvas.", "This film was created not via the canvas."))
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


def run(ctx):
    measured, deadline = copy(ctx), time.monotonic() + 900

    def command(argv, **kw):
        left = deadline - time.monotonic()
        if left <= 0:
            raise checklib.MeasureError("E3 runtime budget exhausted; verification incomplete")
        result = ctx.sh(argv, **{**kw, "timeout": min(kw.get("timeout", 300), left), "cache": False})
        if time.monotonic() >= deadline:
            raise checklib.MeasureError("E3 runtime budget exhausted; verification incomplete")
        return result

    measured.sh = command
    try:
        return _run(measured)
    except checklib.MeasureError as exc:
        return ctx.all_of([("E3 completes every required measurement within its runtime budget", False, str(exc))])
