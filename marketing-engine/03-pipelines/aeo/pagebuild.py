"""Page source (page.md) to the three artefacts an answer engine reads: index.html, schema.jsonld, and
the preview site files (robots.txt, llms.txt, sitemap.xml, rss.xml).

page.md layout (strict, so lint can check it):

    ---
    slug: ...            url slug under /answers/
    title: ...           10-70 characters
    description: ...     50-200 characters
    prompt_id: 17        the baseline prompt this page answers
    published: 2026-11-19
    modified: 2026-11-19
    ---
    # H1 (a statement)
    One short intro paragraph.

    ## A question that ends with a question mark?
    The direct answer: one paragraph of 40 to 60 words.

    Optional detail: paragraphs, "- " bullets and "1. " numbered steps.

The Organization entity is one object shared by every page (same @id); see org.json in this folder.
"""
from __future__ import annotations

import html
import json
import re
from pathlib import Path

ORG_FILE = Path(__file__).with_name("org.json")


class PageError(ValueError):
    pass


_REQUIRED_STR = ("site", "site_lastmod", "og_image")
_REQUIRED_ORG_STR = ("@id", "name", "url", "description", "disambiguatingDescription")
COPY_KEYS = ("hub_title", "hub_description", "hub_intro", "footer_blurb", "apply_text")


def validate_org(data, label: str = "org") -> dict:
    """Check every field the builders read, with its type, before any output is written."""
    def bad(msg: str):
        raise PageError(f"{label}: {msg}")

    if not isinstance(data, dict):
        bad("must be a JSON object")
    for k in _REQUIRED_STR:
        if not isinstance(data.get(k), str) or not data[k].strip():
            bad(f"{k!r} must be a non-empty string")
    pages = data.get("site_pages")
    if not isinstance(pages, list) or not all(
            isinstance(x, (list, tuple)) and len(x) == 2 and all(isinstance(y, str) and y for y in x) for x in pages):
        bad("'site_pages' must be a list of [path, label] string pairs")
    o = data.get("organization")
    if not isinstance(o, dict):
        bad("'organization' must be an object")
    for k in _REQUIRED_ORG_STR:
        if not isinstance(o.get(k), str) or not o[k].strip():
            bad(f"organization.{k} must be a non-empty string")
    logo = o.get("logo")
    if not isinstance(logo, dict) or not isinstance(logo.get("url"), str) or not logo["url"]:
        bad("organization.logo.url must be a non-empty string")
    addr = o.get("address")
    if not isinstance(addr, dict) or not isinstance(addr.get("addressLocality"), str) or not addr["addressLocality"]:
        bad("organization.address.addressLocality must be a non-empty string")
    copy_ = data.get("copy", {})
    if not isinstance(copy_, dict) or any(k not in COPY_KEYS or not isinstance(v, str) for k, v in copy_.items()):
        bad(f"'copy' must be an object of strings with keys from {', '.join(COPY_KEYS)}")
    return data


def load_org(path: str | Path | None = None) -> dict:
    """The shared Organization entity. No argument: the org.json beside this file (the default). A path
    (the CLI's --org) must be a regular file that passes validate_org. Nothing is kept between calls."""
    if path is None:
        return json.loads(ORG_FILE.read_text(encoding="utf-8"))
    p = Path(path).expanduser()
    if not p.is_file():
        raise PageError(f"--org {path}: not a file")
    try:
        data = json.loads(p.read_text(encoding="utf-8"))
    except (OSError, ValueError) as exc:
        raise PageError(f"--org {path}: unreadable or not JSON ({exc})") from exc
    return validate_org(data, f"--org {path}")


def org_copy(org: dict, key: str) -> str:
    """Text the builders print around the facts. The org file's own `copy` entry wins; a file without it
    gets neutral wording built from its name and city, never another client's text."""
    given = (org.get("copy") or {}).get(key)
    if given:
        return given
    name = org["organization"]["name"]
    city = org["organization"]["address"]["addressLocality"]
    site = org["site"]
    return {
        "hub_title": f"Answers from {name}",
        "hub_description": f"Short answers to questions people ask about {name}, with the public source of every fact.",
        "hub_intro": "Questions owners ask, with a short direct answer under each and the public source of every fact.",
        "footer_blurb": f"{name} is based in {city}.",
        "apply_text": (f"Site fixes for {site}. A person publishes these; nothing here has been posted.\n\n"
                       "llms.txt, sitemap.xml, rss.xml, robots.txt: place at the site root.\n"
                       "organization.jsonld: use it as the one shared Organization entity in the site head.\n"
                       "Answer pages: publish pages/<slug>/index.html at /answers/<slug> only after a person ticks every row in claims.md.\n"),
    }[key]


def parse(md: str) -> dict:
    m = re.match(r"^---\n(.*?)\n---\n(.*)$", md, re.S)
    if not m:
        raise PageError("page.md must start with a --- front matter block")
    meta: dict = {}
    for line in m.group(1).splitlines():
        if not line.strip():
            continue
        k, _, v = line.partition(":")
        meta[k.strip()] = v.strip()
    for k in ("slug", "title", "description", "prompt_id", "published", "modified"):
        if not meta.get(k):
            raise PageError(f"front matter is missing {k!r}")
    body = m.group(2).strip("\n")
    h1s = re.findall(r"^# (.+)$", body, re.M)
    if len(h1s) != 1:
        raise PageError(f"exactly one H1 is needed, found {len(h1s)}")
    parts = re.split(r"^## (.+)$", body, flags=re.M)
    head = parts[0]
    intro = re.sub(r"^# .+$", "", head, flags=re.M).strip()
    sections = []
    for i in range(1, len(parts), 2):
        q, rest = parts[i].strip(), parts[i + 1].strip("\n")
        blocks = [b.strip("\n") for b in re.split(r"\n\s*\n", rest.strip()) if b.strip()]
        sections.append({"q": q, "answer": blocks[0] if blocks else "", "detail": blocks[1:]})
    return {"meta": meta, "h1": h1s[0], "intro": intro, "sections": sections}


def words(text: str) -> int:
    return len(re.findall(r"[A-Za-z0-9][A-Za-z0-9'’.\-]*", re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", text)))


def _inline(text: str) -> str:
    t = html.escape(text, quote=False)
    t = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", t)
    t = re.sub(r"\[([^\]]+)\]\((https?://[^)]+|/[^)]*)\)", lambda m: f'<a href="{html.escape(m.group(2))}">{m.group(1)}</a>', t)
    return t


_NUM_ITEM = re.compile(r"^\s*\d{1,2}\.\s+")


def list_items(b: str) -> tuple[str, list[str]] | None:
    """('ul' | 'ol', item texts) when every line of the block is a bullet or a numbered step, else None."""
    lines = b.splitlines()
    if lines and all(ln.lstrip().startswith("- ") for ln in lines):
        return "ul", [ln.lstrip()[2:] for ln in lines]
    if lines and all(_NUM_ITEM.match(ln) for ln in lines):
        return "ol", [_NUM_ITEM.sub("", ln, count=1) for ln in lines]
    return None


def _block(b: str) -> str:
    lines = b.splitlines()
    got = list_items(b)
    if got:
        tag, items = got
        return f"<{tag}>" + "".join(f"<li>{_inline(t)}</li>" for t in items) + f"</{tag}>"
    return f"<p>{_inline(' '.join(lines))}</p>"


def page_url(meta: dict, org: dict) -> str:
    return f"{org['site']}/answers/{meta['slug']}"


def graph(page: dict, org: dict) -> dict:
    """The JSON-LD graph: Organization (shared @id), WebPage, FAQPage. Answers are the page's own text."""
    meta = page["meta"]
    url = page_url(meta, org)
    org_node = {k: v for k, v in org["organization"].items()}
    faq = {"@type": "FAQPage", "@id": f"{url}#faq", "mainEntity": [
        {"@type": "Question", "name": s["q"],
         "acceptedAnswer": {"@type": "Answer", "text": plain(s["answer"])}} for s in page["sections"]]}
    web = {"@type": "WebPage", "@id": f"{url}#webpage", "url": url, "name": meta["title"],
           "description": meta["description"], "inLanguage": "en-US", "datePublished": meta["published"],
           "dateModified": meta["modified"], "about": {"@id": org_node["@id"]},
           "publisher": {"@id": org_node["@id"]}, "mainEntity": {"@id": f"{url}#faq"}}
    return {"@context": "https://schema.org", "@graph": [org_node, web, faq]}


def ld_scripts(graph: dict) -> str:
    """One <script type=application/ld+json> per node. Answer-engine scanners read each block's top-level @type, and a
    single @graph block hides Organization, WebPage and FAQPage from them. The @id links keep the nodes connected."""
    ctx = graph["@context"]
    blocks = []
    for node in graph["@graph"]:
        body = json.dumps({"@context": ctx, **node}, indent=2, ensure_ascii=False).replace("</", "<\\/")
        blocks.append(f'<script type="application/ld+json">\n{body}\n</script>')
    return "\n".join(blocks)


def ld_nodes_from_html(doc: str) -> list[dict]:
    """The nodes found in a page's JSON-LD script blocks, without @context, in page order."""
    out = []
    for m in re.finditer(r'<script type="application/ld\+json">\s*(.*?)\s*</script>', doc, re.S):
        node = json.loads(m.group(1).replace("<\\/", "</"))
        node.pop("@context", None)
        out.append(node)
    return out


def plain(text: str) -> str:
    return re.sub(r"\*\*(.+?)\*\*", r"\1", re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", text)).replace("\n", " ").strip()


def render_html(page: dict, org: dict, *, template: str) -> str:
    meta = page["meta"]
    url = page_url(meta, org)
    body = [f"<h1>{_inline(page['h1'])}</h1>", f'<p class="updated">Updated {meta["modified"]}</p>']
    if page["intro"]:
        body.append(f'<p class="intro">{_inline(page["intro"])}</p>')
    for s in page["sections"]:
        body.append(f'<section><h2>{html.escape(s["q"], quote=False)}</h2>\n<p class="answer">{_inline(s["answer"])}</p>')
        body += [_block(b) for b in s["detail"]]
        body.append("</section>")
    subs = {"TITLE": html.escape(meta["title"]), "DESCRIPTION": html.escape(meta["description"], quote=True),
            "CANONICAL": url, "SITE": org["site"], "SITE_NAME": html.escape(org["organization"]["name"]),
            "OG_IMAGE": org["og_image"], "LOGO": org["organization"]["logo"]["url"],
            "PUBLISHED": meta["published"], "MODIFIED": meta["modified"], "JSONLD_SCRIPTS": ld_scripts(graph(page, org)),
            "BODY": "\n".join(body), "ORG_NAME": html.escape(org["organization"]["name"]),
            "ORG_BLURB": html.escape(org_copy(org, "footer_blurb")),
            "ORG_CITY": html.escape(org["organization"]["address"]["addressLocality"])}
    out = template
    for k, v in subs.items():
        out = out.replace("{{" + k + "}}", v)
    left = re.findall(r"\{\{[A-Z_]+\}\}", out)
    if left:
        raise PageError(f"template placeholders left unfilled: {sorted(set(left))}")
    return out


def llms_txt(pages: list[dict], org: dict) -> str:
    o = org["organization"]
    lines = [f"# {o['name']}", "", f"> {o['description']}", "",
             f"{o['disambiguatingDescription']}", "", "## Answers", ""]
    for p in pages:
        lines.append(f"- [{p['meta']['title']}]({page_url(p['meta'], org)}): {p['meta']['description']}")
    lines += ["", "## Site", ""]
    for path, label in org["site_pages"]:
        lines.append(f"- [{label}]({org['site']}{path})")
    return "\n".join(lines) + "\n"


def sitemap_xml(pages: list[dict], org: dict) -> str:
    items = [(org["site"] + p, org["site_lastmod"]) for p, _ in org["site_pages"]]
    items += [(page_url(p["meta"], org), p["meta"]["modified"]) for p in pages]
    rows = "".join(f"  <url><loc>{html.escape(u)}</loc><lastmod>{d}</lastmod></url>\n" for u, d in items)
    return f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{rows}</urlset>\n'


def rss_xml(pages: list[dict], org: dict) -> str:
    o = org["organization"]
    items = "".join(
        f"  <item><title>{html.escape(p['meta']['title'])}</title><link>{page_url(p['meta'], org)}</link>"
        f"<guid>{page_url(p['meta'], org)}</guid><pubDate>{_rfc822(p['meta']['published'])}</pubDate>"
        f"<description>{html.escape(p['meta']['description'])}</description></item>\n" for p in pages)
    return ('<?xml version="1.0" encoding="UTF-8"?>\n<rss version="2.0"><channel>\n'
            f"  <title>{html.escape(o['name'])}: answers</title><link>{org['site']}/answers</link>\n"
            f"  <description>{html.escape(o['description'])}</description><language>en-us</language>\n{items}</channel></rss>\n")


def _rfc822(d: str) -> str:
    from datetime import datetime, timezone
    return datetime.strptime(d, "%Y-%m-%d").replace(tzinfo=timezone.utc).strftime("%a, %d %b %Y 00:00:00 +0000")


def robots_txt(org: dict) -> str:
    return f"User-Agent: *\nAllow: /\n\nSitemap: {org['site']}/sitemap.xml\n"
