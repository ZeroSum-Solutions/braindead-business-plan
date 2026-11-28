"""engine aeo lint: the checks an answer page must pass (SPEC 3.4 P7, RUBRIC G1).

A page folder holds page.md, index.html, schema.jsonld, evidence.md and claims.md. Lint reads all five.
It never ticks a claim: a person's tick is `[x] <name> <YYYY-MM-DD>` in the last column of claims.md.
"""
from __future__ import annotations

import json
import re
from pathlib import Path

from . import pagebuild

MIN_ANSWER, MAX_ANSWER = 40, 60
TICK_RE = re.compile(r"^\[x\]\s+\S.*\d{4}-\d{2}-\d{2}\s*$", re.I)


# ---- rules from the brand files ----------------------------------------------------------------
def brand_rules() -> dict:
    from _lib import paths
    root = paths.engine_root()
    text = (root / "05-brand" / "claims.md").read_text(encoding="utf-8")
    m = re.search(r"```json\n(.*?)\n```", text, re.S)
    rules = json.loads(m.group(1))
    brand = json.loads((root / "05-brand" / "brand.json").read_text(encoding="utf-8"))
    withheld = [v for v in [brand.get("name"), brand.get("product_name"), *brand.get("name_candidates", [])] if v]
    return {"banned_phrases": rules["banned_phrases"], "banned_patterns": rules["banned_patterns"],
            "price_patterns": rules["price_patterns"], "price_approved": bool(brand.get("price_approved")),
            "name_approved": bool(brand.get("name_approved")), "withheld_names": withheld}


def banned_hits(text: str, rules: dict | None = None) -> list[str]:
    rules = rules or brand_rules()
    hits: list[str] = []
    low = text.lower()
    for ph in rules["banned_phrases"]:
        pat = re.escape(ph.lower())
        pat = (r"(?<![a-z0-9])" if ph[0].isalnum() else "") + pat + (r"(?![a-z0-9])" if ph[-1].isalnum() else "")
        if re.search(pat, low):
            hits.append(f"banned phrase: {ph}")
    for rx in rules["banned_patterns"]:
        if re.search(rx, text, re.I):
            hits.append(f"banned pattern: {rx}")
    if not rules["price_approved"]:
        for rx in rules["price_patterns"]:
            if re.search(rx, text, re.I):
                hits.append(f"price while price_approved is false: {rx}")
    if not rules["name_approved"]:
        for n in rules["withheld_names"]:
            if n.lower() in low:
                hits.append(f"withheld product name: {n}")
    return hits


# ---- text helpers ------------------------------------------------------------------------------
def norm(s: str) -> str:
    s = s.replace("’", "'").replace("‘", "'").replace("“", '"').replace("”", '"')
    return re.sub(r"\s+", " ", s).strip()


def sentences(text: str) -> list[str]:
    text = pagebuild.plain(text)
    parts = re.split(r"(?<=[.?!])\s+(?=[A-Z0-9\"'])", text)
    return [p.strip() for p in parts if p.strip()]


def page_sentences(page: dict) -> list[str]:
    """Every sentence of body text a reader can quote: intro, each answer and each detail block or bullet."""
    out: list[str] = []
    if page["intro"]:
        out += sentences(page["intro"])
    for s in page["sections"]:
        out += sentences(s["answer"])
        for b in s["detail"]:
            got = pagebuild.list_items(b)
            if got:
                for item in got[1]:
                    out += sentences(item)
            else:
                out += sentences(b)
    return out


def page_dirs(out_root: Path) -> list[Path]:
    base = out_root / "pages"
    return sorted(p for p in base.glob("*") if (p / "page.md").is_file()) if base.is_dir() else []


# ---- evidence and claims files -----------------------------------------------------------------
def parse_evidence(md: str) -> dict[str, dict]:
    out: dict[str, dict] = {}
    for m in re.finditer(r"^## (E\d+)\s*\n((?:- .*\n?)+)", md, re.M):
        e = {}
        for line in m.group(2).splitlines():
            k, _, v = line[2:].partition(":")
            e[k.strip()] = v.strip()
        q = e.get("quote", "")
        if q.startswith('"') and q.endswith('"') and len(q) >= 2:
            q = q[1:-1]
        e["quote"] = q
        out[m.group(1)] = e
    return out


def parse_claims(md: str) -> list[dict]:
    rows = []
    for line in md.splitlines():
        if not line.startswith("|") or line.startswith("|---") or line.lower().startswith("| id "):
            continue
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if len(cells) < 5:
            continue
        rows.append({"id": cells[0], "claim": cells[1], "evidence": [x.strip() for x in cells[2].split(",") if x.strip()],
                     "agent_check": cells[3], "tick": cells[4], "ticked": bool(TICK_RE.match(cells[4]))})
    return rows


def check_evidence(page_dir: Path, out_root: Path) -> dict:
    from _lib import hashing
    ev = parse_evidence((page_dir / "evidence.md").read_text(encoding="utf-8")) if (page_dir / "evidence.md").is_file() else {}
    entries = []
    for eid, e in sorted(ev.items(), key=lambda kv: int(kv[0][1:])):
        problem = None
        snap = out_root / e.get("snapshot", "")
        if not e.get("snapshot") or not snap.is_file():
            problem = f"snapshot file missing: {e.get('snapshot')}"
        else:
            if hashing.sha256_file(snap) != e.get("sha256"):
                problem = "snapshot sha256 does not match the file"
            elif not e.get("quote"):
                problem = "empty quote"
            elif norm(e["quote"]) not in norm(snap.read_text(encoding="utf-8")):
                problem = "quote not found in the snapshot"
        if not re.match(r"^https://", e.get("url", "")):
            problem = problem or "url is not https"
        if not re.match(r"^\d{4}-\d{2}-\d{2}$", e.get("fetched", "")):
            problem = problem or "fetched date missing"
        entries.append({"id": eid, "url": e.get("url"), "ok": problem is None, "problem": problem})
    return {"entries": entries, "ok": bool(entries) and all(x["ok"] for x in entries)}


# ---- page lint ---------------------------------------------------------------------------------
def _ld_nodes(graph: dict) -> list[dict]:
    return graph.get("@graph", [graph]) if isinstance(graph, dict) else []


def _has_type(node: dict, t: str) -> bool:
    ty = node.get("@type")
    return t in ty if isinstance(ty, list) else ty == t


def lint_page(page_dir: Path, *, out_root: Path, require_tick: bool = False, org: dict | None = None) -> dict:
    checks: list[dict] = []

    def add(name: str, ok: bool, detail: str = "") -> None:
        checks.append({"check": name, "pass": bool(ok), "detail": detail if not ok else (detail or "ok")})

    org = org if org is not None else pagebuild.load_org()
    rules = brand_rules()
    try:
        md = (page_dir / "page.md").read_text(encoding="utf-8")
        page = pagebuild.parse(md)
    except (OSError, pagebuild.PageError) as exc:
        add("page.md parses", False, str(exc))
        return _result(page_dir, checks, 0)
    meta = page["meta"]
    add("page.md parses", True, f"slug {meta['slug']}, prompt {meta['prompt_id']}")
    add("title 10-70 chars", 10 <= len(meta["title"]) <= 70, f"{len(meta['title'])} chars")
    add("description 50-200 chars", 50 <= len(meta["description"]) <= 200, f"{len(meta['description'])} chars")
    qs = [s["q"] for s in page["sections"]]
    add("question headings (>=3, all end with ?)", len(qs) >= 3 and all(q.endswith("?") for q in qs),
        f"{len(qs)} headings; not questions: {[q for q in qs if not q.endswith('?')]}")
    counts = [(s["q"], pagebuild.words(s["answer"])) for s in page["sections"]]
    bad = [f"{w} words under '{q[:50]}'" for q, w in counts if not MIN_ANSWER <= w <= MAX_ANSWER]
    add("direct answer 40-60 words under every heading", not bad and bool(counts),
        "; ".join(bad) or ", ".join(str(w) for _, w in counts))
    lists = [s["q"] for s in page["sections"] if (s["answer"].lstrip().startswith(("- ", "* ", "#")) or re.match(r"\s*\d{1,2}\.\s", s["answer"]))]
    add("answer is a paragraph, not a list", not lists, f"list first under: {lists}")

    # built files agree with the source
    html_p, ld_p = page_dir / "index.html", page_dir / "schema.jsonld"
    tpl = (Path(__file__).resolve().parents[2] / "06-templates" / "aeo" / "answer-page.html").read_text(encoding="utf-8")
    want_html = pagebuild.render_html(page, org, template=tpl)
    add("index.html matches page.md (rebuild gives identical bytes)", html_p.is_file() and html_p.read_text(encoding="utf-8") == want_html,
        "index.html missing or stale; run engine aeo build")
    graph = pagebuild.graph(page, org)
    try:
        have_ld = json.loads(ld_p.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        have_ld = None
    add("schema.jsonld matches page.md", have_ld == graph, "schema.jsonld missing or stale")
    try:
        in_html = pagebuild.ld_nodes_from_html(html_p.read_text(encoding="utf-8")) if html_p.is_file() else None
    except ValueError:
        in_html = None
    add("JSON-LD blocks inside index.html (one per node)", in_html == graph["@graph"], "script blocks missing or different")

    nodes = _ld_nodes(graph)
    orgs = [n for n in nodes if _has_type(n, "Organization")]
    o = orgs[0] if orgs else {}
    logo = o.get("logo")
    logo_ok = isinstance(logo, dict) and str(logo.get("url", "")).startswith("https://") or isinstance(logo, str) and logo.startswith("https://")
    add("Organization has @id, name, logo, sameAs", bool(o.get("@id")) and bool(o.get("name")) and logo_ok
        and isinstance(o.get("sameAs"), list) and len(o["sameAs"]) >= 1 and all(str(u).startswith("https://") for u in o["sameAs"]),
        f"@id={o.get('@id')} name={o.get('name')} logo={'ok' if logo_ok else 'missing'} sameAs={o.get('sameAs')}")
    add("Organization @id is the one shared entity", o.get("@id") == org["organization"]["@id"] and o == org["organization"],
        "Organization differs from org.json")
    faq = next((n for n in nodes if _has_type(n, "FAQPage")), None)
    ents = (faq or {}).get("mainEntity", [])
    want = [(s["q"], pagebuild.plain(s["answer"])) for s in page["sections"]]
    got = [(e.get("name"), (e.get("acceptedAnswer") or {}).get("text")) for e in ents]
    add("FAQPage lists every heading with the page's own answer text", faq is not None and got == want,
        f"FAQPage entries {len(got)} vs headings {len(want)}")
    web = next((n for n in nodes if _has_type(n, "WebPage")), None)
    add("WebPage node present with canonical url", bool(web) and web.get("url") == pagebuild.page_url(meta, org),
        f"url {web and web.get('url')}")
    canon = re.search(r'<link rel="canonical" href="([^"]+)"', want_html)
    add("canonical link", bool(canon) and canon.group(1) == pagebuild.page_url(meta, org), "")

    # words that may not appear
    text_all = " ".join([meta["title"], meta["description"], page["h1"], page["intro"], *qs,
                         *[s["answer"] + " " + " ".join(s["detail"]) for s in page["sections"]]])
    hits = banned_hits(text_all, rules)
    add("no banned phrase, price or product name", not hits, "; ".join(hits))

    # claims and evidence
    ev_md = (page_dir / "evidence.md")
    cl_md = (page_dir / "claims.md")
    claims = parse_claims(cl_md.read_text(encoding="utf-8")) if cl_md.is_file() else []
    ev = parse_evidence(ev_md.read_text(encoding="utf-8")) if ev_md.is_file() else {}
    add("evidence.md and claims.md exist", ev_md.is_file() and cl_md.is_file() and bool(ev) and bool(claims), "missing or empty")
    sents = page_sentences(page)
    cl_text = {norm(c["claim"]) for c in claims}
    uncovered = [s for s in sents if norm(s) not in cl_text]
    add("every sentence of the page is a claim row", not uncovered, f"{len(uncovered)} uncovered, first: {uncovered[:1]}")
    sset = {norm(s) for s in sents}
    orphan = [c["id"] for c in claims if not c["claim"].startswith("[schema]") and norm(c["claim"]) not in sset]
    add("no claim row for text that is not on the page", not orphan, f"orphans {orphan}")
    noev = [c["id"] for c in claims if not c["evidence"] or any(e not in ev for e in c["evidence"])]
    add("every claim cites evidence that exists", not noev, f"claims without valid evidence: {noev}")
    sch = " ".join(c["claim"] for c in claims if c["claim"].startswith("[schema]"))
    miss = [u for u in [*(o.get("sameAs") or []), (logo or {}).get("url") if isinstance(logo, dict) else logo] if u and u not in sch]
    add("schema facts (logo, each sameAs) have a claim row", not miss, f"no [schema] claim names {miss}")
    evc = check_evidence(page_dir, out_root)
    add("evidence quotes found in stored snapshots (sha256 verified)", evc["ok"],
        "; ".join(f"{e['id']}: {e['problem']}" for e in evc["entries"] if not e["ok"]) or f"{len(evc['entries'])} entries")
    pending = sum(1 for c in claims if not c["ticked"])
    if require_tick:
        add("a person ticked every claim (HUMAN)", pending == 0 and bool(claims), f"{pending} of {len(claims)} claims have no tick")
    return _result(page_dir, checks, pending)


def _result(page_dir: Path, checks: list[dict], pending: int) -> dict:
    passed = sum(1 for c in checks if c["pass"])
    return {"page": page_dir.name, "pass": all(c["pass"] for c in checks), "passed": passed, "total": len(checks),
            "pending_ticks": pending, "checks": checks}
