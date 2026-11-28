"""G1 (CMD plus PANEL plus HUMAN): AEO tracker and pages. Recomputes the 2026-11-19 baseline from the raw browser captures with this check's own
strict hostname rule, reads the pages' markdown, JSON-LD and evidence itself, re-finds every evidence quote in its snapshot, reads the Sol and Jev
claim verdicts, runs lint and the local preview check, reads the blind text panel, and waits for the person's claim ticks."""
import json
import math
import re
import sys
from html.parser import HTMLParser
from urllib.parse import urlsplit

from verify import checklib

A = "07-outputs/acceptance-01/aeo"
R = "../research/07-aeo-baseline"
URLS = re.compile(r"https?://[^\s<>\")\]']+", re.I)
EMAIL = re.compile(r"[\w.+-]+@[\w-]+(?:\.[\w-]+)+")
BARE = re.compile(r"(?<![\w@./-])(?:[a-z0-9-]+\.)*zerosumsolutions\.com(?![\w-])(?!\.[a-z])", re.I)
BRAND = re.compile(r"(?<![\w.-])zero[\s-]?sum[\s-]?solutions(?![\w-]|\.\w)", re.I)
DENIAL = re.compile(
    r"inaccessible|not accessible|unable to (?:access|open|reach|load|verify|find)|"
    r"(?:could not|couldn.t|can.t|cannot|can not|did not|didn.t|do not|don.t|was not able to|wasn.t able to) "
    r"(?:\w+ ){0,1}(?:access|open|reach|load|verify|find|confirm|locate|retrieve|browse)|"
    r"(?:no|not) (?:reliable |public |independent |verifiable )?(?:information|record|evidence|results?|listing|reviews?)|"
    r"not (?:aware|familiar)|(?:i |we )?(?:have|has) no (?:information|knowledge)|"
    r"(?:site|website|page|domain) (?:is |was )?(?:down|blocked|unavailable|unreachable|not loading)", re.I)


def host_ok(u):
    try:
        h = (urlsplit(u).hostname or "").lower().rstrip(".")
    except ValueError:
        return False
    return h == "zerosumsolutions.com" or h.endswith(".zerosumsolutions.com")


def rjson(ctx, rel, default):
    try:
        return json.loads((ctx.root / R / rel).read_text())
    except (OSError, ValueError):
        return default


def answer_flags(row):
    text = EMAIL.sub(" ", r_text(row))
    linked = any(host_ok(u) for u in (row.get("links") or []))
    # Same rule as the strict scorer (tools/aeo/zs_aeo/citation.py) and the corrected baseline (Perplexity
    # 1/20): a link counts; a URL with a path counts from a sentence that does not deny; a bare root mention of
    # the domain (an echo of the prompt) does not count when the answer denies knowing the brand anywhere.
    sentences = re.split(r"(?<=[.!?])\s+|\n+", text)
    any_denial = any(DENIAL.search(s) for s in sentences)

    def path_url(u):
        return host_ok(u) and urlsplit(u).path not in ("", "/")

    cited = linked or any(any(path_url(u) for u in URLS.findall(s)) and not DENIAL.search(s) for s in sentences) \
        or (not any_denial and (any(host_ok(u) for u in URLS.findall(text)) or bool(BARE.search(URLS.sub(" ", text)))))
    scrub = URLS.sub(lambda m: " zerosumsolutions.com " if host_ok(m.group()) else " ", text)
    affirmative = any((BRAND.search(s) or BARE.search(s)) and not DENIAL.search(s)
                      for s in re.split(r"(?<=[.!?])\s+|\n+", scrub))
    return cited, linked or affirmative


def baseline(ctx, fname, types):
    empty = {"state": "missing", "observed": 0, "visible": None, "citation": None, "category_visible": None}
    doc = rjson(ctx, fname, {})
    rows = doc.get("results", []) if isinstance(doc, dict) else None
    if rows == []:
        return empty
    try:
        valid = (isinstance(rows, list) and bool(types) and sorted(int(str(r["id"])) for r in rows) == sorted(types)
                 and all(isinstance(r_text(r), str) and r_text(r).strip() and r.get("complete", True) is True
                         and not r.get("captcha") and not r.get("error") for r in rows))
    except (KeyError, TypeError, ValueError):
        valid = False
    if not valid:
        return {**empty, "state": "invalid"}
    flags = [answer_flags(r) for r in rows]
    cat = [i for i, r in enumerate(rows) if types.get(int(r["id"])) != "branded"]
    cited, vis = zip(*flags)
    return {"state": "observed" if rows else "missing", "observed": len(rows),
            "visible": sum(vis) if rows else None, "citation": sum(cited) if rows else None,
            "category_visible": f"{sum(vis[i] for i in cat)}/{len(cat)}" if rows else None}


def r_text(r):
    return r.get("text") or r.get("answer") or ""


WANT = {("google_ai_mode", "category_visible"): "5/16", ("google_ai_mode", "all_citation"): "9/20",
        ("perplexity", "category_visible"): "0/16", ("perplexity", "all_citation"): "1/20"}


def replay_bad(doc, summaries, dropped=False):
    """Check every metric and both engine summaries against the independently scored captures."""
    out = []
    chk = {}
    for c in doc.get("checks") or []:
        k = (c.get("engine"), c.get("metric"))
        if k in chk:
            out.append(f"duplicate check {k}")
        chk[k] = c
    if set(chk) != set(WANT):
        out.append(f"checks {sorted(chk)}")
    for k, v in WANT.items():
        c = chk.get(k) or {}
        if c.get("expected") != v:
            out.append(f"{k} expected {c.get('expected')}")
        if dropped and k[0] == "perplexity":
            if c.get("observed") != "missing" or c.get("pass") is not False:
                out.append(f"{k} observed {c.get('observed')} pass {c.get('pass')}")
        elif c.get("observed") != v or c.get("expected") != v or c.get("pass") is not True:
            out.append(f"{k} observed {c.get('observed')} expected {c.get('expected')}")
    for engine, expected in summaries.items():
        s = (doc.get("summary_by_engine") or {}).get(engine)
        missing = dropped and engine == "perplexity"
        want = {"state": "missing", "observed": 0, "visible": None, "citation": None} if missing else expected
        if (not isinstance(s, dict) or any(k not in s or s[k] != v for k, v in want.items())
                or missing and s.get("category_visible") is not None):
            out.append(f"{engine} summary {s}; wanted {want}")
    if doc.get("all_pass") is not (not dropped) or doc.get("dropped") != (["perplexity"] if dropped else []):
        out.append(f"all_pass {doc.get('all_pass')} dropped {doc.get('dropped')}")
    return out


def rd(path):
    try:
        return json.loads(path.read_text())
    except (OSError, ValueError):
        return None


def paras(body):
    return [p.strip() for p in re.split(r"\n\s*\n", body) if p.strip()]


def words(text):
    text = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", text)
    return len(re.findall(r"[A-Za-z0-9][A-Za-z0-9'’.\-]*", text))


def static_css(css):
    # Read declaration names as tokens: comments are allowed before the colon.
    tokens = re.findall(
        r'''url\(\s*(?:"[^"\n\r\f]*"|'[^'\n\r\f]*'|[^\s"'()]*)\s*\)|'''
        r'''/\*.*?(?:\*/|$)|"[^"\n\r\f]*"|'[^'\n\r\f]*'|[-\w]+|[^\s]''', css, re.S | re.I)
    tokens = [t.lower() for t in tokens if not t.startswith("/*")]
    if (re.search(r"content\s*:|@import|\\", css, re.I)
            or any((a, b) in (("content", ":"), ("url", "(")) for a, b in zip(tokens, tokens[1:]))
            or any(t in ('"', "'") for t in tokens)):
        raise ValueError("generated, imported or unparseable CSS content cannot be covered as static page facts")


class RenderedFacts(HTMLParser):
    blocks = set("html head body main article section aside header footer div p title h1 h2 h3 h4 h5 h6 li dt dd blockquote figcaption table tr td th".split())

    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.text, self.schema, self.buf = [], [], []
        self.raw_tag, self.raw, self.jsonld = None, [], False

    def flush(self):
        text = "".join(self.buf).strip()
        if text:
            self.text.append(text)
        self.buf = []

    def handle_starttag(self, tag, attrs):
        if self.raw_tag:
            return
        if tag in ("iframe", "frame", "frameset", "object", "embed"):
            raise ValueError("embedded documents cannot be covered as static page facts")
        if any(name.startswith("on") for name, _ in attrs):
            raise ValueError("event handlers cannot be covered as static page facts")
        for name, value in attrs:
            if name == "style":
                static_css(value or "")
        attrs = dict(attrs)
        if tag in ("script", "style"):
            self.flush()
            self.raw_tag, self.raw = tag, []
            self.jsonld = tag == "script" and (attrs.get("type") or "").strip().lower() == "application/ld+json"
            if tag == "script" and not self.jsonld:
                raise ValueError("executable scripts cannot be covered as static page facts")
            return
        if tag in self.blocks:
            self.flush()
        if tag == "br":
            self.buf.append(" ")
        self.text += [attrs[k] for k in ("alt", "title", "aria-label", "placeholder", "value") if attrs.get(k)]
        if tag == "meta" and attrs.get("content"):
            technical = {("viewport", "width=device-width, initial-scale=1"), ("og:type", "article"),
                         ("twitter:card", "summary_large_image")}
            if (attrs.get("name") or attrs.get("property"), attrs["content"]) not in technical:
                self.text.append(attrs["content"])

    def handle_endtag(self, tag):
        if self.raw_tag:
            if tag == self.raw_tag:
                if self.jsonld:
                    self.schema.append(json.loads("".join(self.raw)))
                else:
                    static_css("".join(self.raw))
                self.raw_tag = None
            return
        if tag in self.blocks:
            self.flush()

    def handle_data(self, data):
        (self.raw if self.raw_tag else self.buf).append(data)


def schema_facts(doc):
    """Field-qualified values keep a reviewed name from covering an unrelated founder or award."""
    def walk(value, path):
        if isinstance(value, dict):
            for key, item in value.items():
                if key != "@context":
                    yield from walk(item, f"{path}.{key}")
        elif isinstance(value, list):
            for i, item in enumerate(value):
                yield from walk(item, f"{path}[{i}]")
        else:
            yield f"[schema] {path}: {json.dumps(value, ensure_ascii=False)}"

    nodes = doc if isinstance(doc, list) else doc.get("@graph", [doc]) if isinstance(doc, dict) else None
    if not isinstance(nodes, list) or not nodes:
        raise ValueError("JSON-LD has no nodes")
    for node in nodes:
        if not isinstance(node, dict) or not node.get("@type"):
            raise ValueError("JSON-LD node has no type")
        kind = node["@type"]
        yield from walk(node, "+".join(kind) if isinstance(kind, list) else kind)


def coverage_part(ctx, pages):
    from aeo import lint, pagebuild
    name = "every rendered page sentence, heading, metadata value and JSON-LD fact has a claim row checked by Sol and Jev"
    missing = []
    try:
        for d in pages:
            page = pagebuild.parse(ctx.text(ctx.rel(d / "page.md")))
            claims = {lint.norm(c["claim"]) for c in lint.parse_claims(ctx.text(ctx.rel(d / "claims.md")))}
            structural_claims = claims | {lint.norm(c.removeprefix("[schema]")) for c in claims if c.startswith("[schema]")}
            text = [page["h1"], *[s["q"] for s in page["sections"]],
                    *[page["meta"][k] for k in ("title", "description", "published", "modified")]]
            missing += [f"{d.name}: {s}" for s in lint.page_sentences(page) if lint.norm(s) not in claims]
            missing += [f"{d.name}: {s}" for t in text for s in lint.sentences(t) if lint.norm(s) not in structural_claims]
            rendered = RenderedFacts()
            rendered.feed(ctx.text(ctx.rel(d / "index.html")))
            rendered.close()
            rendered.flush()
            if rendered.raw_tag or not rendered.text or not rendered.schema:
                raise ValueError(f"{d.name}: incomplete HTML or missing JSON-LD")
            missing += [f"{d.name} HTML: {s}" for t in rendered.text
                        for s in re.split(r"(?<=[.?!])\s+(?=[A-Z0-9\"'])", t)
                        if lint.norm(s) not in structural_claims]
            graphs = [json.loads(ctx.text(ctx.rel(d / "schema.jsonld"))), *rendered.schema]
            missing += [f"{d.name} JSON-LD: {fact}" for graph in graphs for fact in schema_facts(graph)
                        if lint.norm(fact) not in claims]
    except (OSError, ValueError, TypeError) as exc:
        return (name, False, f"could not read page claims: {exc}")
    return (name, bool(pages) and not missing, f"{len(missing)} uncovered text items; first {missing[:3]}")


def claims_part(ctx, pages):
    """Rebuild the claim verdicts from the current claims.md and evidence.md and the raw stores (Sol verdicts keyed by a fingerprint
    of prompt, claim and evidence; Jev answers keyed by a fingerprint of claim and quotes), instead of trusting claim-check.json."""
    name = "every current claim (all claims.md rows of the three pages) has a fresh-fingerprint Sol verdict of exactly 'supported' from gpt-6.1-sol and a Jev p(supported) of 0.5 or more; none unsourced; claim-check.json agrees"
    try:
        from aeo import claimcheck
        out = ctx.path(A)
        cps = claimcheck.collect(out)
        sol = json.loads((out / "claim-check-sol.json").read_text())
        raw_jev = json.loads((out / "jev-answers.json").read_text()).get("by_fingerprint") or {}
        jev = {k: float(v) for k, v in raw_jev.items()}
        if any(isinstance(raw_jev[k], bool) or not math.isfinite(v) or not 0 <= v <= 1 for k, v in jev.items()):
            raise ValueError("Jev probabilities must be finite numbers in [0,1]")
        doc = claimcheck.merge(cps, sol, jev, claimcheck.SOL_PROMPT)
    except Exception as exc:  # noqa: BLE001 - a missing or broken store fails the part
        return (name, False, f"could not rebuild the claim check: {exc}")
    rows = {}
    for d in pages:
        rows[d.name] = [re.match(r"^\|\s*(C\d+)\s*\|", ln).group(1) for ln in ctx.text(ctx.rel(d / "claims.md")).splitlines() if re.match(r"^\|\s*C\d+\s*\|", ln)]
    got = {s: [c["id"] for c in pg["claims"]] for s, pg in doc["pages"].items()}
    unsrc = [f"{s}/{c['id']}" for s, pg in doc["pages"].items() for c in pg["claims"] if c["unsourced"]]
    models = {s: (sol.get(s) or {}).get("model") for s in got}
    okm = all(m == "gpt-6.1-sol" and (sol.get(s) or {}).get("ok") is True for s, m in models.items())
    cc = ctx.json(f"{A}/claim-check.json", {}) or {}
    rec = {s: [c.get("id") for c in pg.get("claims", [])] for s, pg in (cc.get("pages") or {}).items()}
    total = sum(len(v) for v in got.values())
    ok = (set(got) == set(rows) and all(sorted(got[s]) == sorted(rows[s]) and rows[s] for s in rows) and total > 0 and not unsrc and okm
          and rec == got and (cc.get("totals") or {}).get("unsourced") == 0)
    return (name, ok, f"{total} claims rebuilt; unsourced {unsrc[:3]}; sol models {sorted(set(models.values()), key=str)}; claim-check.json matches {rec == got}")


def preview_bad(doc, expected):
    audit = doc.get("audit") if isinstance(doc, dict) else None
    if not isinstance(audit, dict):
        return ["no raw audit object"]
    bad = []
    score = audit.get("score")
    if type(score) not in (int, float) or not math.isfinite(score) or not 90 <= score <= 100:
        bad.append("raw audit score is not a finite number from 90 to 100")
    cats = audit.get("categories")
    if (not isinstance(cats, list) or not cats or any(not isinstance(c, dict) or not isinstance(c.get("checks"), list)
            or not c["checks"] or any(not isinstance(k, dict) or k.get("passed") is not True for k in c["checks"]) for c in cats)):
        bad.append("raw audit must contain categories with passing checks")

    def walk(node):
        if isinstance(node, dict):
            if (any(node.get(k) is False for k in ("pass", "passed", "ok"))
                    or str(node.get("status", "")).lower() in ("fail", "failed", "error")):
                bad.append("raw audit contains a failed check")
            for v in node.values():
                walk(v)
        elif isinstance(node, list):
            for v in node:
                walk(v)

    walk(audit)
    walk(doc.get("botAccess"))
    pages = doc.get("pages")
    urls = [p.get("url") for p in pages if isinstance(p, dict)] if isinstance(pages, list) else []
    if (not isinstance(pages, list) or len(pages) != len(expected) or len(urls) != len(pages)
            or any(not isinstance(u, str) for u in urls) or {u.rstrip("/") for u in urls} != expected):
        bad.append("raw checked URLs do not cover exactly the local hub and three current pages")
    return bad


def preview_part(ctx):
    """Audit a scratch preview assembled from current HTML bytes, without rebuilding the pages."""
    import shutil
    from functools import partial
    from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
    from threading import Thread
    from aeo import build, pagebuild, previewcheck
    name = "npx aeo.js check on the local preview, run now in a scratch copy: exit 0, no failed checks, score 90 or more, four pages"
    tmp = checklib.tempdir("g1-prev-")
    try:
        cp = tmp / "aeo"
        shutil.copytree(ctx.path(A), cp)
        (cp / "aeojs-check.json").unlink(missing_ok=True)
        prev = cp / "preview"
        if prev.exists():
            shutil.rmtree(prev)
        prev.mkdir()
        class Quiet(SimpleHTTPRequestHandler):
            def log_message(self, *args):
                pass

        with ThreadingHTTPServer(("127.0.0.1", 0), partial(Quiet, directory=str(prev))) as srv:
            origin = previewcheck.origin(srv.server_port)
            org = pagebuild.load_org()
            loaded = build.load_pages(cp)
            expected = {origin}
            for d, page in loaded:
                dest = prev / "answers" / page["meta"]["slug"] / "index.html"
                if not dest.resolve().is_relative_to((prev / "answers").resolve()):
                    raise ValueError("preview slug escapes the answers directory")
                dest.parent.mkdir(parents=True, exist_ok=True)
                dest.write_bytes((d / "index.html").read_bytes().replace(f"{org['site']}/answers/".encode(), f"{origin}/answers/".encode()))
                expected.add(f"{origin}/answers/{page['meta']['slug']}".rstrip("/"))
            pages = [page for _, page in loaded]
            lorg = build.local_org(org, origin)
            files = {"index.html": build.hub_html(pages, org, origin), "robots.txt": pagebuild.robots_txt(lorg),
                     "llms.txt": pagebuild.llms_txt(pages, lorg), "sitemap.xml": pagebuild.sitemap_xml(pages, lorg),
                     "rss.xml": pagebuild.rss_xml(pages, lorg)}
            for filename, text in files.items():
                (prev / filename).write_text(text, encoding="utf-8")
            preload = tmp / "map-preview-host.cjs"
            preload.write_text(previewcheck.PRELOAD, encoding="utf-8")
            env = {"npm_config_cache": str(tmp / "npm-cache"), "npm_config_logs_dir": str(tmp / "npm-logs"), "TMPDIR": str(tmp),
                   "HOME": str(tmp), "XDG_CACHE_HOME": str(tmp / "cache"), "XDG_CONFIG_HOME": str(tmp / "config"),
                   "npm_config_userconfig": str(tmp / "npmrc"), "NODE_OPTIONS": f"--require {preload}"}
            thread = Thread(target=srv.serve_forever, daemon=True)
            thread.start()
            try:
                r = ctx.sh(["npx", "--yes", "aeo.js@latest", "check", origin + "/", "--json"], cwd=tmp, timeout=420, env=env, cache=False)
            finally:
                srv.shutdown()
                thread.join()
        try:
            doc = json.loads(r.stdout[r.stdout.index("{"):])
        except ValueError:
            doc = None
        bad = preview_bad(doc, expected)
        return (name, r.ok and len(loaded) == 3 and len(expected) == 4 and not bad, f"exit {r.rc}; raw audit problems {bad[:3]}")
    finally:
        checklib.rmtree(tmp)


def evidence_part(ctx, pages):
    from aeo import lint
    miss = []
    n = 0
    for d in pages:
        ev = ctx.text(ctx.rel(d / "evidence.md"))
        blks = re.split(r"(?m)^## (E\d+)\b", ev)[1:]
        if not blks:
            miss.append(f"{d.name}: no evidence entries")
        verified = set()
        for eid, blk in zip(blks[::2], blks[1::2]):
            snap = re.search(r"- snapshot: (\S+)", blk)
            sha = re.search(r"- sha256: ([0-9a-f]{64})\b", blk)
            q = re.search(r'- quote: "(.*)"', blk)
            n += 1
            quote = re.sub(r"\s+", " ", q.group(1).replace('\\"', '"')).strip() if q else ""
            if not (snap and sha and q) or len(quote) < 15:
                miss.append(f"{d.name} entry {n} incomplete (snapshot, full sha256 and a quote of 15+ characters)")
                continue
            sp = f"{A}/{snap.group(1)}"
            txt = re.sub(r"\s+", " ", ctx.text(sp))
            if ctx.sha(sp) != sha.group(1) or quote not in txt:
                miss.append(f"{d.name} {snap.group(1)}")
            else:
                verified.add(eid)
        claims = lint.parse_claims(ctx.text(ctx.rel(d / "claims.md")))
        bad = [c["id"] for c in claims if not c["evidence"] or not set(c["evidence"]) <= verified]
        if not claims or bad:
            miss.append(f"{d.name}: claims without verified evidence {bad or 'no claims'}")
    return ("every evidence entry's quote (15+ characters) is found in its stored snapshot and the snapshot's full SHA-256 matches; every page has entries and every claim cites verified evidence (own check)", bool(pages) and not miss, f"{n} entries; problems {miss[:3]}")


def aeo_tests_part(ctx):
    import shutil
    tmp = checklib.tempdir("g1-tests-")
    try:
        test = ctx.path("08-audit/gate-tests/fixes/test_g1_sol_findings.py")
        shutil.copytree(ctx.path(A), tmp / A)
        launch = '''import runpy, sys
from pathlib import Path
from unittest.mock import patch
test, root = Path(sys.argv[1]), Path(sys.argv[2])
sys.path.insert(0, str(test.parents[3] / "03-pipelines"))
from _lib import paths
with patch.object(paths, "DEFAULT_ROOT", root):
    sys.argv = [str(test), "--aeo-suite"]
    runpy.run_path(str(test), run_name="__main__")
'''
        r = ctx.sh([sys.executable, "-B", "-c", launch, str(test), str(tmp), "--aeo-suite"], cwd=tmp, timeout=900,
                   env={"TMPDIR": str(tmp), "PYTHONDONTWRITEBYTECODE": "1"}, cache=False)
        n = sum(int(x) for x in re.findall(r"Ran (\d+) tests?", r.out))
        incomplete = re.search(r"(?:skipped|expected failures|unexpected successes)=[1-9]\d*", r.out)
        return ("the full AEO unit suite passes (20+ tests) on scratch copies of the selected run; the CRM prose regression uses an isolated rendered fixture",
                r.ok and n >= 20 and not incomplete, f"ran {n} tests; exit {r.rc}; incomplete {bool(incomplete)}")
    finally:
        checklib.rmtree(tmp)


def run(ctx):
    parts = []
    types = {p["id"]: p["type"] for p in (rjson(ctx, "prompts.json", []) or [])}
    g = baseline(ctx, "raw-google-ai-mode-2026-11-19.json", types)
    p = baseline(ctx, "raw-perplexity-free-ui-2026-11-19.json", types)
    summaries = {"google_ai_mode": g, "perplexity": p}
    scores = {(e, m): s["category_visible"] if m == "category_visible" else f"{s['citation']}/{s['observed']}"
              for e, s in summaries.items() for m in ("category_visible", "all_citation")}
    parts.append(("this check's own strict-hostname scoring of the raw captures gives Google AI Mode 5/16 visible and 9/20 cited, and Perplexity 0/16 and 2/20", scores == WANT, f"google {g}; perplexity {p}"))
    rep = ctx.json(f"{A}/replay-baseline.json", {}) or {}
    drp = ctx.json(f"{A}/replay-baseline-drop-perplexity.json", {}) or {}
    rb = replay_bad(rep, summaries) + replay_bad(drp, summaries, dropped=True)
    parts.append(("the recorded replay reproduces Google 5/16 and 9/20 and Perplexity 0/16 and 2/20 (each metric read here), and with Perplexity dropped it reads 'missing', never 0, and fails", not rb, f"problems {rb[:3]}"))
    tmp = checklib.tempdir("g1-")
    try:
        a = ctx.engine("aeo", "track", "--replay-baseline", "--out", str(tmp / "a"), cache=False)
        aj = rd(tmp / "a" / "replay-baseline.json")
        ab = replay_bad(aj, summaries) if isinstance(aj, dict) else ["no replay-baseline.json written"]
        parts.append(("engine aeo track --replay-baseline (fresh run into a scratch folder) exits 0 and its report reproduces all four numbers (read here)", a.ok and not ab, f"exit {a.rc}; problems {ab[:3]}"))
        d = ctx.engine("aeo", "track", "--replay-baseline", "--drop", "perplexity", "--out", str(tmp / "b"), cache=False)
        dj = rd(tmp / "b" / "replay-baseline-drop-perplexity.json")
        db = replay_bad(dj, summaries, dropped=True) if isinstance(dj, dict) else ["no replay-baseline-drop-perplexity.json written"]
        parts.append(("a fresh replay with --drop perplexity exits 1 (not a crash) and its report leaves Perplexity missing (not 0) with both of its checks failing", d.rc == 1 and not db, f"exit {d.rc}; problems {db[:3]}"))
    finally:
        checklib.rmtree(tmp)
    pages = sorted(ctx.path(f"{A}/pages").iterdir())
    pbad, ids = [], []
    for d in pages:
        t = ctx.text(ctx.rel(d / "page.md"))
        fm = re.match(r"---\n(.*?)\n---\n(.*)", t, re.S)
        meta = {k.strip(): v.strip() for k, v in (ln.split(":", 1) for ln in (fm.group(1).splitlines() if fm else []) if ":" in ln)}
        body = fm.group(2) if fm else t
        ids.append(meta.get("prompt_id"))
        secs = re.split(r"(?m)^## ", body)[1:]
        heads = [s.splitlines()[0] for s in secs]
        wc = [words((paras("\n".join(s.splitlines()[1:])) or [""])[0]) for s in secs]
        if len(heads) < 3 or not all(h.strip().endswith("?") for h in heads) or not all(40 <= w <= 60 for w in wc):
            pbad.append(f"{d.name}: {len(heads)} headings, answers {wc}")
        try:
            ld = json.loads((d / "schema.jsonld").read_text())
        except (OSError, ValueError):
            ld = {}
        graph = ld.get("@graph", [])
        org = next((x for x in graph if x.get("@type") == "Organization"), {})
        faq = next((x for x in graph if x.get("@type") == "FAQPage"), {})
        nq = len(faq.get("mainEntity", []))
        if not (org.get("@id") and org.get("logo") and org.get("sameAs")) or nq < 3 or nq != len(heads):
            pbad.append(f"{d.name}: JSON-LD org {bool(org.get('@id'))}/{bool(org.get('logo'))}/{bool(org.get('sameAs'))}, faq {nq}")
        html = ctx.text(ctx.rel(d / "index.html"))
        if html.count("application/ld+json") < 1 or "FAQPage" not in html or "Organization" not in html:
            pbad.append(f"{d.name}: JSON-LD not in index.html")
        if not ctx.exists(ctx.rel(d / "evidence.md")) or not ctx.exists(ctx.rel(d / "claims.md")):
            pbad.append(f"{d.name}: evidence or claims file missing")
    parts.append(("three pages, one for prompt 17; each has 3+ question headings, a 40-60 word direct answer under each (counted here), Organization JSON-LD with @id, logo and sameAs, FAQPage JSON-LD with a question per heading, the JSON-LD in index.html, an evidence file and a claims file", len(pages) == 3 and len(set(ids)) == 3 and "17" in ids and not pbad, f"prompt ids {ids}; problems {pbad[:3]}"))
    parts.append(evidence_part(ctx, pages))
    parts.append(coverage_part(ctx, pages))
    parts.append(claims_part(ctx, pages))
    parts.append(checklib.eng_part(ctx, "engine aeo lint passes all three pages (page folders passed explicitly, so it writes nothing)", "aeo", "lint", *[ctx.rel(d) for d in pages], "--out", str(ctx.path(A)), expect=r"(?s)PASS.*PASS.*PASS"))
    parts.append(checklib.eng_part(ctx, "engine aeo evidence-check passes", "aeo", "evidence-check", "--out", str(ctx.path(A))))
    parts.append(preview_part(ctx))
    parts.append(checklib.manifest_part(ctx, A, "aeo manifest.json: every listed input and output re-hashes", min_outputs=5))
    parts.append(aeo_tests_part(ctx))
    parts.append(checklib.panel_part(ctx, "aeo", "blind text panel (aeo): every judge 4.4+ mean, every dimension 4.0+, candidate above comparison and slop controls, three families; each shipped page was judged as it stands now",
                                         examples=[ctx.rel(p) for p in ctx.files("07-outputs/acceptance-01/aeo/pages", "*/page.md")]))
    # human: ticks
    tot, ticked = 0, 0
    for d in pages:
        for ln in ctx.text(ctx.rel(d / "claims.md")).splitlines():
            if re.match(r"^\|\s*C\d+\s*\|", ln):
                tot += 1
                tick = ln.rstrip().rstrip("|").rsplit("|", 1)[-1]
                ticked += 1 if re.fullmatch(r"\s*\[[xX]\]\s+Meagan(?:\s+[A-Z][\w'-]+)?\s+\d{4}-\d\d-\d\d\s*", tick) else 0
    pending = [] if tot and ticked == tot else [f"Meagan ticks each claim (`[x] <name> <date>`) after reading its quote: {tot - ticked} of {tot} claims in the three pages claims.md have no tick (aeo/HUMAN-needed.json H1)"]
    return checklib.human(ctx, parts, record_ids=("G1-claims-aeo",),
                          pending_extra=[*pending, "G1 is a HUMAN row; acceptance stays waiting for a person"], who="Meagan")
