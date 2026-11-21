"""engine aeo build: page.md to index.html + schema.jsonld, the local preview site, and the real-URL site fixes."""
from __future__ import annotations

import copy
import html
import json
from datetime import date
from pathlib import Path

from . import pagebuild

TEMPLATES = Path(__file__).resolve().parents[2] / "06-templates" / "aeo"


def _tpl(name: str) -> str:
    return (TEMPLATES / name).read_text(encoding="utf-8")


def load_pages(out: Path) -> list[tuple[Path, dict]]:
    from .lint import page_dirs
    return [(d, pagebuild.parse((d / "page.md").read_text(encoding="utf-8"))) for d in page_dirs(out)]


def local_org(org: dict, origin: str) -> dict:
    o = copy.deepcopy(org)
    o["site"] = origin
    o["site_pages"] = [["/", "Answers hub"]]
    o["site_lastmod"] = date.today().isoformat()
    return o


def hub_html(pages: list[dict], org: dict, origin: str) -> str:
    items = "\n".join(
        f'<li><a href="/answers/{p["meta"]["slug"]}">{html.escape(p["meta"]["title"])}</a>'
        f'<span class="d">{html.escape(p["meta"]["description"])}</span></li>' for p in pages)
    o = org["organization"]
    ld = {"@context": "https://schema.org", "@graph": [
        o, {"@type": "WebPage", "@id": f"{origin}/#webpage", "url": f"{origin}/", "name": "Answers from Zero Sum Solutions",
            "description": "Short answers to questions owners ask about fixing one costly workflow inside software they already pay for.",
            "inLanguage": "en-US", "about": {"@id": o["@id"]}, "publisher": {"@id": o["@id"]}}]}
    subs = {"TITLE": "Answers from Zero Sum Solutions",
            "DESCRIPTION": "Short answers to questions owners ask about fixing one costly workflow inside software they already pay for.",
            "CANONICAL": f"{origin}/", "SITE_NAME": html.escape(o["name"]), "OG_IMAGE": org["og_image"],
            "JSONLD_SCRIPTS": pagebuild.ld_scripts(ld), "LIST": items,
            "LOGO": o["logo"]["url"], "ORG_NAME": html.escape(o["name"]),
            "ORG_CITY": html.escape(o["address"]["addressLocality"]), "H1": "Answers from Zero Sum Solutions",
            "INTRO": "Questions owners ask, with a short direct answer under each and the public source of every fact."}
    out = _tpl("hub-page.html")
    for k, v in subs.items():
        out = out.replace("{{" + k + "}}", v)
    if "{{" in out:
        raise pagebuild.PageError("hub template placeholder left unfilled")
    return out


def build_all(out: Path, *, preview_origin: str) -> dict:
    from _lib.atomic import atomic_write_text
    org = pagebuild.load_org()
    tpl = _tpl("answer-page.html")
    built = []
    pages = []
    for d, page in load_pages(out):
        atomic_write_text(d / "index.html", pagebuild.render_html(page, org, template=tpl))
        atomic_write_text(d / "schema.jsonld", json.dumps(pagebuild.graph(page, org), indent=2, ensure_ascii=False) + "\n")
        built.append(str(d / "index.html"))
        pages.append(page)
    lorg = local_org(org, preview_origin)
    prev = out / "preview"
    n = 0
    for (d, page) in zip([d for d, _ in load_pages(out)], pages):
        # the preview copy points the page's own URLs at the local origin; the shared Organization keeps its real @id
        text = (d / "index.html").read_text(encoding="utf-8").replace(f"{org['site']}/answers/", f"{preview_origin}/answers/")
        atomic_write_text(prev / "answers" / page["meta"]["slug"] / "index.html", text)
        n += 1
    atomic_write_text(prev / "index.html", hub_html(pages, org, preview_origin)); n += 1
    atomic_write_text(prev / "robots.txt", pagebuild.robots_txt(lorg)); n += 1
    atomic_write_text(prev / "llms.txt", pagebuild.llms_txt(pages, lorg)); n += 1
    atomic_write_text(prev / "sitemap.xml", pagebuild.sitemap_xml(pages, lorg)); n += 1
    atomic_write_text(prev / "rss.xml", pagebuild.rss_xml(pages, lorg)); n += 1
    return {"pages": built, "preview": str(prev), "files": n}


def site_fixes(out: Path) -> list[str]:
    """Files for the live site (real URLs). A person publishes them; nothing here posts anything."""
    from _lib.atomic import atomic_write_text
    org = pagebuild.load_org()
    pages = [p for _, p in load_pages(out)]
    d = out / "site-fixes"
    files = {
        "llms.txt": pagebuild.llms_txt(pages, org),
        "sitemap.xml": pagebuild.sitemap_xml(pages, org),
        "rss.xml": pagebuild.rss_xml(pages, org),
        "robots.txt": pagebuild.robots_txt(org),
        "organization.jsonld": json.dumps({"@context": "https://schema.org", **org["organization"]}, indent=2, ensure_ascii=False) + "\n",
        "APPLY.txt": (
            "Site fixes for zerosumsolutions.com, found by 'npx aeo.js@latest check' on 2026-11-19 (score 73).\n"
            "A person publishes these (Meagan, ZAB-69). Nothing here has been posted.\n\n"
            "llms.txt, sitemap.xml, rss.xml, robots.txt: place at the site root. The sitemap adds lastmod to every URL.\n"
            "organization.jsonld: replace the one-line ProfessionalService block in the site head with this shared entity. It adds\n"
            "an @id, a logo, sameAs and a disambiguating sentence so engines do not confuse the studio with other 'Zero Sum' names.\n"
            "Answer pages: publish pages/<slug>/index.html at /answers/<slug> only after a person ticks every row in claims.md.\n"),
    }
    written = []
    for name, text in files.items():
        atomic_write_text(d / name, text)
        written.append(str(d / name))
    return written
