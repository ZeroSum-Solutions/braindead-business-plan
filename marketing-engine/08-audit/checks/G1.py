"""G1 (CMD plus PANEL plus HUMAN): AEO tracker and pages. Recomputes the 2026-11-19 baseline from the raw browser captures with this check's own
strict hostname rule, reads the pages' markdown, JSON-LD and evidence itself, re-finds every evidence quote in its snapshot, reads the Sol and Jev
claim verdicts, runs lint and the local preview check, reads the blind text panel, and waits for the person's claim ticks."""
import json
import re
from urllib.parse import urlsplit

from verify import checklib

A = "07-outputs/acceptance-01/aeo"
R = "../research/07-aeo-baseline"
URLS = re.compile(r"https?://[^\s<>\")\]']+", re.I)
EMAIL = re.compile(r"[\w.+-]+@[\w-]+(?:\.[\w-]+)+")
BARE = re.compile(r"(?<![\w@./-])(?:[a-z0-9-]+\.)*zerosumsolutions\.com(?![\w-])(?!\.[a-z])", re.I)
BRAND = re.compile(r"zero[\s-]?sum\s+solutions|zerosumsolutions|\bzero sum\b", re.I)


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


def baseline(ctx, fname, types):
    rows = (rjson(ctx, fname, {}) or {}).get("results", [])
    cited = [any(host_ok(u) for u in (r.get("links") or [])) or any(host_ok(u) for u in URLS.findall(EMAIL.sub(" ", r_text(r)))) or bool(BARE.search(EMAIL.sub(" ", r_text(r)))) for r in rows]
    cat = [i for i, r in enumerate(rows) if types.get(int(r["id"])) != "branded"]
    vis = [i for i in cat if cited[i] or BRAND.search(r_text(rows[i]))]
    return f"{len(vis)}/{len(cat)}", f"{sum(cited)}/{len(rows)}"


def r_text(r):
    return r.get("text") or r.get("answer") or ""


WANT = {("google_ai_mode", "category_visible"): "5/16", ("google_ai_mode", "all_citation"): "9/20",
        ("perplexity", "category_visible"): "0/16", ("perplexity", "all_citation"): "2/20"}


def replay_bad(doc, dropped=False):
    """Read a replay report: every expected metric present once; with Perplexity dropped, Perplexity is 'missing' (state missing,
    visible and citation null, both of its checks observed 'missing' and failing) and Google still reproduces its two numbers."""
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
        if dropped and k[0] == "perplexity":
            if c.get("observed") != "missing" or c.get("pass") is not False:
                out.append(f"{k} observed {c.get('observed')} pass {c.get('pass')}")
        elif c.get("observed") != v or c.get("expected") != v or c.get("pass") is not True:
            out.append(f"{k} observed {c.get('observed')} expected {c.get('expected')}")
    pe = (doc.get("summary_by_engine") or {}).get("perplexity")
    if dropped:
        if not isinstance(pe, dict) or pe.get("state") != "missing" or pe.get("visible") is not None or pe.get("citation") is not None:
            out.append(f"perplexity summary {pe}")
        if doc.get("all_pass") is not False or doc.get("dropped") != ["perplexity"]:
            out.append(f"all_pass {doc.get('all_pass')} dropped {doc.get('dropped')}")
    elif doc.get("all_pass") is not True or (pe or {}).get("category_visible") != "0/16":
        out.append(f"all_pass {doc.get('all_pass')}")
    return out


def rd(path):
    try:
        return json.loads(path.read_text())
    except (OSError, ValueError):
        return None


def paras(body):
    return [p.strip() for p in re.split(r"\n\s*\n", body) if p.strip()]


def claims_part(ctx, pages):
    """Rebuild the claim verdicts from the current claims.md and evidence.md and the raw stores (Sol verdicts keyed by a fingerprint
    of prompt, claim and evidence; Jev answers keyed by a fingerprint of claim and quotes), instead of trusting claim-check.json."""
    name = "every current claim (all claims.md rows of the three pages) has a fresh-fingerprint Sol verdict of exactly 'supported' from gpt-6.1-sol and a Jev p(supported) of 0.5 or more; none unsourced; claim-check.json agrees"
    try:
        from aeo import claimcheck
        out = ctx.path(A)
        cps = claimcheck.collect(out)
        sol = json.loads((out / "claim-check-sol.json").read_text())
        jev = {k: float(v) for k, v in (json.loads((out / "jev-answers.json").read_text()).get("by_fingerprint") or {}).items()}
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


def preview_part(ctx):
    """Run `engine aeo preview-check` (serves the preview and runs npx aeo.js@latest check) on a scratch copy of the aeo folder, on a free port."""
    import shutil
    import socket
    name = "npx aeo.js check on the local preview, run now in a scratch copy: exit 0, no failed checks, score 90 or more, four pages"
    tmp = checklib.tempdir("g1-prev-")
    try:
        cp = tmp / "aeo"
        shutil.copytree(ctx.path(A), cp)
        (cp / "aeojs-check.json").unlink(missing_ok=True)
        with socket.socket() as so:
            so.bind(("127.0.0.1", 0))
            port = so.getsockname()[1]
        r = ctx.engine("aeo", "preview-check", "--out", str(cp), "--port", str(port), timeout=420, cache=False)
        aj = rd(cp / "aeojs-check.json") or {}
        ok = (r.ok and aj.get("exit_code") == 0 and aj.get("pass") is True and not aj.get("failed_checks") and isinstance(aj.get("score"), (int, float))
              and aj["score"] >= 90 and (aj.get("pages_checked") or 0) >= 4)
        return (name, ok, f"exit {r.rc}; aeo.js exit {aj.get('exit_code')}; score {aj.get('score')}; pages {aj.get('pages_checked')}; failed {(aj.get('failed_checks') or [])[:2]}")
    finally:
        checklib.rmtree(tmp)


def run(ctx):
    parts = []
    types = {p["id"]: p["type"] for p in (rjson(ctx, "prompts.json", []) or [])}
    g = baseline(ctx, "raw-google-ai-mode-2026-11-19.json", types)
    p = baseline(ctx, "raw-perplexity-free-ui-2026-11-19.json", types)
    parts.append(("this check's own strict-hostname scoring of the raw captures gives Google AI Mode 5/16 visible and 9/20 cited, and Perplexity 0/16 and 2/20", g == ("5/16", "9/20") and p == ("0/16", "2/20"), f"google {g}; perplexity {p}"))
    rep = ctx.json(f"{A}/replay-baseline.json", {}) or {}
    drp = ctx.json(f"{A}/replay-baseline-drop-perplexity.json", {}) or {}
    rb = replay_bad(rep) + replay_bad(drp, dropped=True)
    parts.append(("the recorded replay reproduces Google 5/16 and 9/20 and Perplexity 0/16 and 2/20 (each metric read here), and with Perplexity dropped it reads 'missing', never 0, and fails", not rb, f"problems {rb[:3]}"))
    tmp = checklib.tempdir("g1-")
    try:
        a = ctx.engine("aeo", "track", "--replay-baseline", "--out", str(tmp / "a"), cache=False)
        aj = rd(tmp / "a" / "replay-baseline.json")
        ab = replay_bad(aj) if isinstance(aj, dict) else ["no replay-baseline.json written"]
        parts.append(("engine aeo track --replay-baseline (fresh run into a scratch folder) exits 0 and its report reproduces all four numbers (read here)", a.ok and not ab, f"exit {a.rc}; problems {ab[:3]}"))
        d = ctx.engine("aeo", "track", "--replay-baseline", "--drop", "perplexity", "--out", str(tmp / "b"), cache=False)
        dj = rd(tmp / "b" / "replay-baseline-drop-perplexity.json")
        db = replay_bad(dj, dropped=True) if isinstance(dj, dict) else ["no replay-baseline-drop-perplexity.json written"]
        parts.append(("a fresh replay with --drop perplexity exits 1 (not a crash) and its report leaves Perplexity missing (not 0) with both of its checks failing", d.rc == 1 and not db, f"exit {d.rc}; problems {db[:3]}"))
    finally:
        checklib.rmtree(tmp)
    pages = sorted(ctx.path(f"{A}/pages").iterdir())
    pbad, ids = [], []
    for d in pages:
        t = ctx.text(ctx.rel(d / "page.md"))
        fm = re.match(r"---\n(.*?)\n---\n(.*)", t, re.S)
        meta = dict(ln.split(": ", 1) for ln in (fm.group(1).splitlines() if fm else []) if ": " in ln)
        body = fm.group(2) if fm else t
        ids.append(meta.get("prompt_id"))
        secs = re.split(r"(?m)^## ", body)[1:]
        heads = [s.splitlines()[0] for s in secs]
        wc = [len(re.findall(r"[A-Za-z0-9][A-Za-z0-9'’\-]*", (paras("\n".join(s.splitlines()[1:])) or [""])[0])) for s in secs]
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
    # evidence quotes, own check
    miss = []
    n = 0
    for d in pages:
        ev = ctx.text(ctx.rel(d / "evidence.md"))
        blks = re.split(r"(?m)^## E\d+", ev)[1:]
        if not blks:
            miss.append(f"{d.name}: no evidence entries")
        for blk in blks:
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
    parts.append(("every evidence entry's quote (15+ characters) is found in its stored snapshot and the snapshot's full SHA-256 matches; every page has entries (own check)", n >= 6 and not miss, f"{n} entries; problems {miss[:3]}"))
    parts.append(claims_part(ctx, pages))
    parts.append(checklib.eng_part(ctx, "engine aeo lint passes all three pages (page folders passed explicitly, so it writes nothing)", "aeo", "lint", *[ctx.rel(d) for d in pages], expect=r"(?s)PASS.*PASS.*PASS"))
    parts.append(checklib.eng_part(ctx, "engine aeo evidence-check passes", "aeo", "evidence-check"))
    parts.append(preview_part(ctx))
    parts.append(checklib.manifest_part(ctx, A, "aeo manifest.json: every listed input and output re-hashes", min_outputs=5))
    parts.append(checklib.tests_part(ctx, "engine test --only aeo", "aeo", min_tests=20))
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
    return checklib.human(ctx, parts, record_ids=("G1-claims-aeo",), pending_extra=pending, who="Meagan")
