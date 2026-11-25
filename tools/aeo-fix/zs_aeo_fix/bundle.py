"""Build the fix bundle: every agent-side fix for one site, platform-neutral, from the facts file and the live pages.

The rule is additive: the bundle only adds what a page is missing (a JSON-LD type, a canonical, Open Graph, an
author). It never replaces what the client already has, and it never writes visible copy. Copy that needs
rewriting (titles, descriptions, alt text, answer blocks) is listed under `needs_approval` for the copy step
(Devin's `engine aeo` drafts, the owner approves).

Adapters (zs_aeo_fix/adapters) turn the bundle into changes on one platform. `verify` checks the live site
against it afterwards.
"""
import json
import os
import re
from datetime import date
from email.utils import format_datetime
from datetime import datetime, timezone
from urllib.parse import urlsplit
from xml.sax.saxutils import escape

ORG_LIKE = {"Organization", "LocalBusiness", "Store", "OnlineStore", "ProfessionalService", "Corporation",
            "HomeAndConstructionBusiness", "FoodEstablishment", "HealthAndBeautyBusiness", "EntertainmentBusiness",
            "SportsActivityLocation"}
PAGE_LIKE = {"WebPage", "AboutPage", "ContactPage", "FAQPage", "CollectionPage", "ItemPage", "Article", "BlogPosting",
             "NewsArticle", "ProfilePage", "CheckoutPage", "SearchResultsPage"}
BUNDLE_VERSION = 1


def path_of(url):
    return urlsplit(url).path or "/"


def slug(url):
    p = path_of(url).strip("/")
    p = re.sub(r"\.html?$", "", p)
    return re.sub(r"[^a-z0-9]+", "-", p.lower()).strip("-") or "index"


def short_title(page, facts):
    t = page["title"] or page["h1"] or path_of(page["url"])
    for sep in (" | ", " – ", " — ", " · "):
        if sep in t:
            parts = [x for x in t.split(sep) if x.strip() and x.strip() != facts["name"]]
            t = parts[0] if parts else t.split(sep)[0]
    return t.strip()


def org_node(facts):
    base = facts["url"]
    n = {"@type": facts["type"], "@id": base + "/#organization", "name": facts["name"], "url": base + "/",
         "description": facts["description"]}
    for src, dst in (("logo", "logo"), ("image", "image"), ("email", "email"), ("phone", "telephone"),
                     ("alternate_name", "alternateName")):
        if facts.get(src):
            n[dst] = facts[src]
    if facts.get("same_as"):
        n["sameAs"] = facts["same_as"]
    if facts.get("founder"):
        n["founder"] = {"@type": "Person", "name": facts["founder"]}
    if facts.get("area_served"):
        n["areaServed"] = facts["area_served"]
    addr = facts.get("address")
    if isinstance(addr, dict) and addr:
        n["address"] = {"@type": "PostalAddress", **{k: v for k, v in addr.items() if v}}
    return n


def website_node(facts):
    base = facts["url"]
    return {"@type": "WebSite", "@id": base + "/#website", "name": facts["name"], "url": base + "/",
            "publisher": {"@id": base + "/#organization"}}


def graph(nodes):
    return {"@context": "https://schema.org", "@graph": nodes}


def faq_for(page, facts, is_faq_page):
    """FAQ entries that belong on this page: those pinned to its path, or every unpinned one on the FAQ page."""
    p = path_of(page["url"])
    out = [qa for qa in facts["faq"] if qa["page"] and path_of(qa["page"]) == p]
    if is_faq_page:
        out += [qa for qa in facts["faq"] if not qa["page"]]
    return out


def update_dates(pages, previous, today):
    """{url: {"hash", "modified"}}: the date moves only when the page's visible text changes."""
    dates = dict(previous or {})
    for pg in pages:
        old = dates.get(pg["url"])
        if not old or old.get("hash") != pg["content_hash"]:
            dates[pg["url"]] = {"hash": pg["content_hash"], "modified": today}
    return dates


def page_fixes(page, facts, dates, home_url, faq_page_url):
    base = facts["url"]
    url = page["url"]
    have = set(page["ld_top_types"])
    nodes, tags, approval = [], [], []
    page_id = url + "#webpage"
    if not have & PAGE_LIKE:
        wp = {"@type": "WebPage", "@id": page_id, "url": url, "name": page["title"] or page["h1"],
              "isPartOf": {"@id": base + "/#website"}, "about": {"@id": base + "/#organization"},
              "dateModified": dates[url]["modified"]}
        if page["description"]:
            wp["description"] = page["description"]
        if facts.get("founder"):
            wp["author"] = {"@type": "Person", "name": facts["founder"]}
        nodes.append(wp)
    if url != home_url and "BreadcrumbList" not in page["ld_types"]:
        nodes.append({"@type": "BreadcrumbList", "@id": url + "#breadcrumb", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": facts["name"], "item": home_url},
            {"@type": "ListItem", "position": 2, "name": short_title(page, facts), "item": url}]})
    qas = faq_for(page, facts, url == faq_page_url)
    if qas and "FAQPage" not in page["ld_types"]:
        nodes.append({"@type": "FAQPage", "@id": url + "#faq", "mainEntity": [
            {"@type": "Question", "name": qa["q"], "acceptedAnswer": {"@type": "Answer", "text": qa["a"]}} for qa in qas]})
    if not page["has_canonical"]:
        tags.append({"tag": "link", "rel": "canonical", "href": url})
    if not page["has_og"]:
        tags += [{"tag": "meta", "property": "og:url", "content": url},
                 {"tag": "meta", "property": "og:type", "content": "website"},
                 {"tag": "meta", "property": "og:site_name", "content": facts["name"]}]
        if page["title"]:
            tags.append({"tag": "meta", "property": "og:title", "content": page["title"]})
        if page["description"]:
            tags.append({"tag": "meta", "property": "og:description", "content": page["description"]})
        if facts.get("image"):
            tags.append({"tag": "meta", "property": "og:image", "content": facts["image"]})
    if not page["has_author"] and facts.get("founder"):
        tags.append({"tag": "meta", "name": "author", "content": facts["founder"]})
    if not 20 <= page["title_len"] <= 65:
        approval.append({"what": "title", "now": page["title"], "why": f"{page['title_len']} characters; aim for 20-65"})
    if not 70 <= page["description_len"] <= 160:
        approval.append({"what": "description", "now": page["description"],
                         "why": f"{page['description_len']} characters; aim for 70-160"})
    if page["images_without_alt"]:
        approval.append({"what": "alt", "why": f"{page['images_without_alt']} images have no alt text"})
    if not any(t in ("h2", "h3") and x.endswith("?") for t, x in page["blocks"]):
        approval.append({"what": "answer_blocks", "why": "no question headings with a 40-60 word answer"})
    return {"url": url, "path": path_of(url), "slug": slug(url), "jsonld": nodes, "head_tags": tags,
            "needs_approval": approval}


def markdown(page, facts):
    out = [f"# {page['h1'] or short_title(page, facts)}", ""]
    if page["description"]:
        out += [f"> {page['description']}", ""]
    for t, x in page["blocks"]:
        if t == "h1" and x == page["h1"]:
            continue
        out += [("## " if t in ("h1", "h2") else "### " if t == "h3" else "") + x, ""]
    out.append(f"Source: {page['url']}")
    return "\n".join(out).rstrip() + "\n"


def llms_txt(pages, facts):
    lines = [f"# {facts['name']}", "", f"> {facts['description']}", "", "## Pages", ""]
    for pg in pages:
        lines.append(f"- [{short_title(pg, facts)}]({pg['url']})" + (f": {pg['description']}" if pg["description"] else ""))
    if facts["faq"]:
        lines += ["", "## Questions", ""] + [f"- {qa['q']} {qa['a']}" for qa in facts["faq"]]
    return "\n".join(lines) + "\n"


def feed_xml(facts):
    if not facts["news"]:
        return None
    def rfc(d):
        return format_datetime(datetime.fromisoformat(d).replace(tzinfo=timezone.utc))
    items = "".join(
        f"<item><title>{escape(n['title'])}</title><link>{escape(n['url'])}</link><guid>{escape(n['url'])}</guid>"
        f"<pubDate>{rfc(n['date'])}</pubDate>" + (f"<description>{escape(n['summary'])}</description>" if n["summary"] else "")
        + "</item>" for n in facts["news"])
    base = facts["url"]
    return ('<?xml version="1.0" encoding="UTF-8"?>\n<rss version="2.0" xmlns:atom="http://www.w3.org/2005/Atom"><channel>'
            f"<title>{escape(facts['name'])}</title><link>{escape(base)}/</link>"
            f"<description>{escape(facts['description'])}</description>"
            f'<atom:link href="{escape(base)}/feed.xml" rel="self" type="application/rss+xml"/>{items}</channel></rss>\n')


def sitemap_xml(pages, dates):
    rows = "".join(f"<url><loc>{escape(p['url'])}</loc><lastmod>{dates[p['url']]['modified']}</lastmod></url>" for p in pages)
    return f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">{rows}</urlset>\n'


def failed_checks(audit):
    return {c["id"] for c in (audit or {}).get("checks", []) if not c.get("passed")}


def build(facts, pages, audit=None, previous_dates=None, today=None):
    if not pages:
        raise ValueError("no live pages: nothing to fix (check the address, or whether the site is in launch mode)")
    today = today or date.today().isoformat()
    home_url = pages[0]["url"]
    dates = update_dates(pages, previous_dates, today)
    faq_page = next((p["url"] for p in pages if "faq" in path_of(p["url"]).lower()), home_url)
    site_has_org = any(set(p["ld_top_types"]) & ORG_LIKE for p in pages)
    site_nodes = ([] if site_has_org else [org_node(facts)]) + (
        [] if any("WebSite" in p["ld_top_types"] for p in pages) else [website_node(facts)])
    failed = failed_checks(audit)
    files = {"llms.txt": llms_txt(pages, facts), "sitemap.xml": sitemap_xml(pages, dates)}
    feed = feed_xml(facts)
    if feed:
        files["feed.xml"] = feed
    if "robots" in failed:
        files["robots.txt"] = f"User-agent: *\nAllow: /\n\nSitemap: {facts['url']}/sitemap.xml\n"
    notes = []
    if not feed:
        notes.append("No news items in the facts file, so no feed. Add drops, launches or posts to `news`.")
    if "bots" in failed:
        notes.append("Some AI crawlers are blocked: fix robots.txt or the host's bot protection (see the work order).")
    return {
        "version": BUNDLE_VERSION, "site": facts["url"], "name": facts["name"], "built_on": today,
        "facts_approved": {"by": facts["approved_by"], "on": facts["approved_on"]},
        "site_jsonld": site_nodes,
        "pages": [page_fixes(p, facts, dates, home_url, faq_page) for p in pages],
        "markdown": {p["url"]: markdown(p, facts) for p in pages},
        "files": files, "dates": dates, "notes": notes,
    }


def write(bundle, out_dir):
    os.makedirs(os.path.join(out_dir, "files"), exist_ok=True)
    os.makedirs(os.path.join(out_dir, "md"), exist_ok=True)
    for name, text in bundle["files"].items():
        with open(os.path.join(out_dir, "files", name), "w") as f:
            f.write(text)
    for p in bundle["pages"]:
        with open(os.path.join(out_dir, "md", p["slug"] + ".md"), "w") as f:
            f.write(bundle["markdown"][p["url"]])
    with open(os.path.join(out_dir, "bundle.json"), "w") as f:
        json.dump(bundle, f, indent=1, ensure_ascii=False)
        f.write("\n")


def read(out_dir):
    with open(os.path.join(out_dir, "bundle.json")) as f:
        b = json.load(f)
    if b.get("version") != BUNDLE_VERSION:
        raise ValueError(f"bundle version {b.get('version')} is not {BUNDLE_VERSION}; rebuild it")
    return b
