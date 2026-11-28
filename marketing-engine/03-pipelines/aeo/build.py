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
        o, {"@type": "WebPage", "@id": f"{origin}/#webpage", "url": f"{origin}/", "name": pagebuild.org_copy(org, "hub_title"),
            "description": pagebuild.org_copy(org, "hub_description"),
            "inLanguage": "en-US", "about": {"@id": o["@id"]}, "publisher": {"@id": o["@id"]}}]}
    subs = {"TITLE": html.escape(pagebuild.org_copy(org, "hub_title")),
            "DESCRIPTION": html.escape(pagebuild.org_copy(org, "hub_description"), quote=True),
            "CANONICAL": f"{origin}/", "SITE_NAME": html.escape(o["name"]), "OG_IMAGE": org["og_image"],
            "JSONLD_SCRIPTS": pagebuild.ld_scripts(ld), "LIST": items,
            "LOGO": o["logo"]["url"], "ORG_NAME": html.escape(o["name"]),
            "ORG_CITY": html.escape(o["address"]["addressLocality"]), "H1": html.escape(pagebuild.org_copy(org, "hub_title")),
            "INTRO": html.escape(pagebuild.org_copy(org, "hub_intro"))}
    out = _tpl("hub-page.html")
    for k, v in subs.items():
        out = out.replace("{{" + k + "}}", v)
    if "{{" in out:
        raise pagebuild.PageError("hub template placeholder left unfilled")
    return out


def build_all(out: Path, *, preview_origin: str, org: dict | None = None) -> dict:
    from _lib.atomic import atomic_write_text
    org = org if org is not None else pagebuild.load_org()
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


def site_fixes(out: Path, org: dict | None = None) -> list[str]:
    """Files for the live site (real URLs). A person publishes them; nothing here posts anything."""
    from _lib.atomic import atomic_write_text
    org = org if org is not None else pagebuild.load_org()
    pages = [p for _, p in load_pages(out)]
    d = out / "site-fixes"
    files = {
        "llms.txt": pagebuild.llms_txt(pages, org),
        "sitemap.xml": pagebuild.sitemap_xml(pages, org),
        "rss.xml": pagebuild.rss_xml(pages, org),
        "robots.txt": pagebuild.robots_txt(org),
        "organization.jsonld": json.dumps({"@context": "https://schema.org", **org["organization"]}, indent=2, ensure_ascii=False) + "\n",
        "APPLY.txt": pagebuild.org_copy(org, "apply_text"),
    }
    written = []
    for name, text in files.items():
        atomic_write_text(d / name, text)
        written.append(str(d / name))
    return written
