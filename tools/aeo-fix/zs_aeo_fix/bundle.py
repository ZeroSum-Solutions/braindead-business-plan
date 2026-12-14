"""Build the fix bundle: every agent-side fix for one site, platform-neutral, from the facts file and the live pages.

The rule is additive: the bundle only adds what a page is missing (a JSON-LD type, a canonical, an Open Graph
property, an author). It never replaces what the client already has, and it never writes visible copy. Copy that
needs rewriting (titles, descriptions, alt text, answer blocks) is listed under `needs_approval` for the copy step
(Devin's `engine aeo` drafts, the owner approves). FAQ markup is only added where the question is already
visible on the page.

Adapters (zs_aeo_fix/adapters) turn the bundle into changes on one platform. `verify` checks the live site
against it afterwards.
"""
import hashlib
import json
import os
import re
from datetime import date, datetime, timezone
from email.utils import format_datetime
from urllib.parse import unquote, urlsplit
from xml.sax.saxutils import escape, quoteattr

PAGE_LIKE = {"WebPage", "AboutPage", "ContactPage", "FAQPage", "QAPage", "CollectionPage", "ItemPage", "Article",
             "BlogPosting", "NewsArticle", "ProfilePage", "CheckoutPage", "SearchResultsPage", "MedicalWebPage", "Blog",
             "RealEstateListing"}
# Top-level types that are not the business itself. Anything else at the top level (Store, Dentist, Restaurant,
# Hotel, NGO, LegalService...) is taken as the client's own entity, so we add no second Organization.
NOT_ORG = PAGE_LIKE | {"WebSite", "BreadcrumbList", "Product", "ProductGroup", "ItemList", "Offer", "AggregateOffer",
                       "Event", "SaleEvent", "Person", "ImageObject", "VideoObject", "Review", "AggregateRating", "HowTo",
                       "Recipe", "SiteNavigationElement", "SearchAction", "Service", "Course", "JobPosting", "Thing",
                       "CreativeWork", "WPHeader", "WPFooter", "WPSideBar", "Brand", "Question", "Answer"}
BUNDLE_VERSION = 2
CTRL = re.compile(r"[\x00-\x08\x0b\x0c\x0e-\x1f]")


def digest(text):
    """Of the text with LF line ends, so a file git checked out with CRLF is still recognised as the one we wrote."""
    return hashlib.sha256(text.replace("\r\n", "\n").encode("utf-8")).hexdigest()


def _host(url):
    return (urlsplit(url if "//" in url else "//" + url).hostname or "").lower().removeprefix("www.")


def path_of(url):
    return unquote(urlsplit(url).path or "/")


def _slug(url):
    p = re.sub(r"\.html?$", "", path_of(url).strip("/"))
    return re.sub(r"[^a-z0-9]+", "-", p.lower()).strip("-") or "index"


def short_title(page, facts):
    t = page["title"] or page["h1"] or path_of(page["url"])
    for sep in (" | ", " – ", " — ", " · "):
        if sep in t:
            parts = [x for x in t.split(sep) if x.strip() and x.strip() != facts["name"]]
            t = parts[0] if parts else t.split(sep)[0]
    return t.strip()


def service_nodes(facts, org_id):
    """Agent-readable offers (ZAB-132): each service with its price and, where there is one, a booking action."""
    provider = {"@id": org_id} if org_id else {"@type": facts["type"], "name": facts["name"], "url": facts["url"] + "/"}
    out = []
    for i, sv in enumerate(facts.get("services", [])):
        n = {"@type": "Service", "@id": f"{facts['url']}/#service-{i + 1}", "name": sv["name"], "provider": provider}
        if sv["description"]:
            n["description"] = sv["description"]
        if sv["url"]:
            n["url"] = sv["url"]
        if "price" in sv:
            note = sv["price_note"]
            spec = {"@type": "PriceSpecification", "priceCurrency": sv["currency"]}
            spec["minPrice" if note.startswith("from") else "price"] = sv["price"]
            if "per " in note:   # "per month", "from ... per hour"
                spec["@type"] = "UnitPriceSpecification"
                spec["unitText"] = note.split("per ", 1)[1].upper()
            n["offers"] = {"@type": "Offer", "priceSpecification": spec, "url": sv["url"] or facts["url"] + "/"}
        if sv["booking_url"]:
            n["potentialAction"] = {"@type": "ReserveAction", "target": {"@type": "EntryPoint", "urlTemplate": sv["booking_url"]}}
        out.append(n)
    return out


def website_node(facts, org_id):
    base = facts["url"]
    n = {"@type": "WebSite", "@id": base + "/#website", "name": facts["name"], "url": base + "/"}
    if org_id:
        n["publisher"] = {"@id": org_id}
    return n


def _norm(s):
    return " ".join(re.sub(r"[^\w\s]", " ", s.lower()).split())


def visible_faq(page, facts):
    """FAQ entries whose question and approved answer are both already visible on this page (pinned ones only on
    their own page). Markup never says something the page does not."""
    text = _norm(page["text"])
    p = path_of(page["url"])
    return [qa for qa in facts["faq"]
            if (not qa["page"] or path_of(qa["page"]) == p) and _norm(qa["q"]) in text and _norm(qa["a"]) in text]


def update_dates(pages, previous, today):
    """{url: {"hash", "modified"}}. With no earlier bundle the date is unknown (None), never invented; after that
    it moves only when the page's visible text changes."""
    dates = dict(previous or {})
    for pg in pages:
        old = dates.get(pg["url"])
        if not old:   # first build: unknown; a page new since the last build appeared today
            dates[pg["url"]] = {"hash": pg["content_hash"], "modified": None if previous is None else today}
        elif old.get("hash") != pg["content_hash"]:
            dates[pg["url"]] = {"hash": pg["content_hash"], "modified": today}
    return dates


def page_fixes(page, facts, dates, home_url, ids, faq_used):
    url = page["url"]
    have = set(page["ld_top_types"])
    nodes, tags, approval = [], [], []
    if not have & PAGE_LIKE:
        wp = {"@type": "WebPage", "@id": url + "#webpage", "url": url, "name": page["title"] or page["h1"]}
        if ids.get("website"):
            wp["isPartOf"] = {"@id": ids["website"]}
        if ids.get("org"):
            wp["about"] = {"@id": ids["org"]}
        if dates[url]["modified"]:
            wp["dateModified"] = dates[url]["modified"]
        if page["description"]:
            wp["description"] = page["description"]
        if facts.get("author"):
            wp["author"] = {"@type": "Person", "name": facts["author"]}
        nodes.append(wp)
    if url != home_url and "BreadcrumbList" not in page["ld_types"]:
        nodes.append({"@type": "BreadcrumbList", "@id": url + "#breadcrumb", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": facts["name"], "item": home_url},
            {"@type": "ListItem", "position": 2, "name": short_title(page, facts), "item": url}]})
    qas = [] if "FAQPage" in page["ld_types"] else visible_faq(page, facts)
    if qas:
        faq_used.update(qa["q"] for qa in qas)
        nodes.append({"@type": "FAQPage", "@id": url + "#faq", "mainEntity": [
            {"@type": "Question", "name": qa["q"], "acceptedAnswer": {"@type": "Answer", "text": qa["a"]}} for qa in qas]})
    if not page["has_canonical"]:
        tags.append({"tag": "link", "rel": "canonical", "href": url})
    og = {"og:url": url, "og:type": "website", "og:site_name": facts["name"], "og:title": page["title"],
          "og:description": page["description"], "og:image": facts.get("image", "")}
    tags += [{"tag": "meta", "property": k, "content": v} for k, v in og.items() if v and k not in page["meta_keys"]]
    if not page["has_author"] and facts.get("author"):
        tags.append({"tag": "meta", "name": "author", "content": facts["author"]})
    if not 20 <= page["title_len"] <= 65:
        approval.append({"what": "title", "now": page["title"], "why": f"{page['title_len']} characters; aim for 20-65"})
    if not 70 <= page["description_len"] <= 160:
        approval.append({"what": "description", "now": page["description"],
                         "why": f"{page['description_len']} characters; aim for 70-160"})
    if page["images_without_alt"]:
        approval.append({"what": "alt", "why": f"{page['images_without_alt']} images have no alt text"})
    if not any(t in ("h2", "h3") and x.endswith("?") for t, x in page["blocks"]):
        approval.append({"what": "answer_blocks", "why": "no question headings with a 40-60 word answer"})
    return {"url": url, "path": path_of(url), "home": url == home_url, "jsonld": nodes, "head_tags": tags,
            "needs_approval": approval}


def _md_line(x):
    return "\\" + x if re.match(r"^(#|>|[-+*] |\d+\. )", x) else x


def markdown(page, facts):
    out = [f"# {page['h1'] or short_title(page, facts)}", ""]
    if page["description"]:
        out += [f"> {page['description']}", ""]
    for t, x in page["blocks"]:
        if t == "h1" and x == page["h1"]:
            continue
        out += [("## " + x if t in ("h1", "h2") else "### " + x if t == "h3" else _md_line(x)), ""]
    out.append(f"Source: {page['url']}")
    return "\n".join(out).rstrip() + "\n"


def _one_line(s):
    return " ".join(s.split())


def llms_txt(pages, facts, published=None):
    """`published`: the FAQ questions that are live on a page; the rest are not listed (None lists all)."""
    lines = [f"# {facts['name']}", "", f"> {_one_line(facts['description'])}", "", "## Pages", ""]
    for pg in pages:
        lines.append(f"- [{short_title(pg, facts)}]({pg['url']})" + (f": {_one_line(pg['description'])}" if pg["description"] else ""))
    faq = [qa for qa in facts["faq"] if published is None or qa["q"] in published]
    if faq:
        lines += ["", "## Questions", ""] + [f"- {_one_line(qa['q'])} {_one_line(qa['a'])}" for qa in faq]
    return "\n".join(lines) + "\n"


def _x(s):
    return escape(CTRL.sub("", s))


def feed_xml(facts):
    if not facts["news"]:
        return None
    def rfc(d):
        return format_datetime(datetime.fromisoformat(d).replace(tzinfo=timezone.utc))
    items = "".join(
        f"<item><title>{_x(n['title'])}</title><link>{_x(n['url'])}</link><guid>{_x(n['url'])}</guid>"
        f"<pubDate>{rfc(n['date'])}</pubDate>" + (f"<description>{_x(n['summary'])}</description>" if n["summary"] else "")
        + "</item>" for n in facts["news"])
    base = facts["url"]
    return ('<?xml version="1.0" encoding="UTF-8"?>\n<rss version="2.0" xmlns:atom="http://www.w3.org/2005/Atom"><channel>'
            f"<title>{_x(facts['name'])}</title><link>{_x(base)}/</link><description>{_x(facts['description'])}</description>"
            f'<atom:link href={quoteattr(base + "/feed.xml")} rel="self" type="application/rss+xml"/>{items}</channel></rss>\n')


def sitemap_xml(pages, dates):
    rows = "".join(f"<url><loc>{_x(p['url'])}</loc>" + (f"<lastmod>{dates[p['url']]['modified']}</lastmod>" if dates[p['url']]["modified"] else "")
                   + "</url>" for p in pages)
    return f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">{rows}</urlset>\n'


def failed_checks(audit):
    return {c["id"] for c in (audit or {}).get("checks", []) if not c.get("passed")}


def org_from_jsonld(doc, facts):
    """The Organization node from `zs_aeo_fix jsonld` (main's builder, verified facts only). Main owns the
    Organization; the bundle only gives it a stable @id so pages and services can point at it."""
    if not isinstance(doc, dict) or doc.get("@type") not in ("Organization", "LocalBusiness"):
        raise ValueError("--org-jsonld must be the output of `zs_aeo_fix jsonld` (an Organization or LocalBusiness)")
    url = doc.get("url")
    if isinstance(url, str) and url.strip():   # a block built for another client must never land in this one's markup
        if _host(url) != _host(facts["url"]):
            raise ValueError(f"--org-jsonld is for {url}, not {facts['url']}")
    elif _norm(str(doc.get("name") or "")) != _norm(facts["name"]):
        raise ValueError(f"--org-jsonld has no url and its name is not {facts['name']!r}: it may belong to another site")
    node = {k: v for k, v in doc.items() if k != "@context"}
    node.setdefault("@id", facts["url"] + "/#organization")
    return node


def ours_after(previous):
    """{site path: [sha256 of every text we wrote there]}: the earlier bundle's list plus its own files and
    markdown twins. `apply` refreshes a file only when its text is one of these; anything else is the client's."""
    ours = {k: list(v) for k, v in (previous.get("ours") or {}).items()}
    texts = dict(previous.get("files") or {})
    for p in previous.get("pages") or []:
        md = (previous.get("markdown") or {}).get(p.get("url"))
        if md is not None and p.get("slug"):
            texts["md/" + p["slug"] + ".md"] = md
    for rel, text in texts.items():
        ours[rel] = sorted(set(ours.get(rel, [])) | {digest(text)})
    return ours


def build(facts, pages, audit=None, previous_dates=None, today=None, org_jsonld=None, previous=None):
    """`previous`: the earlier bundle of this site (its page dates and the list of files we wrote)."""
    if not pages:
        raise ValueError("no live pages: nothing to fix (check the address, or whether the site is in launch mode)")
    if previous is not None:
        if _host(str(previous.get("site") or "")) != _host(facts["url"]):
            raise ValueError(f"--previous is a bundle for {previous.get('site')}, not {facts['url']}")
        previous_dates = previous["dates"]
    if audit and audit.get("base") and _host(str(audit["base"])) != _host(facts["url"]):
        raise ValueError(f"--audit is for {audit['base']}, not {facts['url']}")
    if org_jsonld:
        org_from_jsonld(org_jsonld, facts)   # checked even when the site has its own and ours is not used
    home = next((p for p in pages if p.get("home")), None)
    home_url = home["url"] if home else facts["url"] + "/"
    today = today or date.today().isoformat()
    dates = update_dates(pages, previous_dates, today)
    tops = {t for p in pages for t in p["ld_top_types"]}
    site_nodes, ids = [], {}
    if not tops - NOT_ORG and org_jsonld:   # the Organization comes from main's verified-facts builder only
        node = org_from_jsonld(org_jsonld, facts)
        site_nodes.append(node)
        ids["org"] = node["@id"]
    if "WebSite" not in tops:
        site_nodes.append(website_node(facts, ids.get("org")))
        ids["website"] = facts["url"] + "/#website"
    if "Service" not in tops:
        site_nodes += service_nodes(facts, ids.get("org"))
    faq_used, slugs = set(), {}
    fixes = []
    for p in pages:
        fx = page_fixes(p, facts, dates, home_url, ids, faq_used)
        s, n = _slug(p["url"]), 1
        while (s if n == 1 else f"{s}-{n}") in slugs:   # a, a, a-2: every slug is issued once
            n += 1
        fx["slug"] = s if n == 1 else f"{s}-{n}"
        slugs[fx["slug"]] = True
        fixes.append(fx)
    failed = failed_checks(audit)
    published = {qa["q"] for p in pages for qa in visible_faq(p, facts)}
    files = {"llms.txt": llms_txt(pages, facts, published), "sitemap.xml": sitemap_xml(pages, dates)}
    feed = feed_xml(facts)
    if feed:
        files["feed.xml"] = feed
    if "robots" in failed:
        files["robots.txt"] = f"User-agent: *\nAllow: /\n\nSitemap: {facts['url']}/sitemap.xml\n"
    notes = []
    if not tops - NOT_ORG and not org_jsonld:
        notes.append("The site has no Organization markup. Build it from verified facts with `zs_aeo_fix jsonld` and "
                     "pass it as --org-jsonld; the bundle does not write one itself.")
    if not feed:
        notes.append("No news items in the facts file, so no feed. Add drops, launches or posts to `news`.")
    unused = [qa["q"] for qa in facts["faq"] if qa["q"] not in published]
    if unused:
        notes.append(f"{len(unused)} FAQ entries are not on any live page with their approved answer, so they are not "
                     "marked up or listed in llms.txt. Publish them first (copy step, owner approves): " + "; ".join(unused))
    if previous_dates is None:
        notes.append("First build: page dates are unknown, so no dateModified or lastmod yet. Rerun with --previous.")
    if "bots" in failed:
        notes.append("Some AI crawlers are blocked: fix robots.txt or the host's bot protection (see the work order).")
    return {
        "version": BUNDLE_VERSION, "site": facts["url"], "name": facts["name"], "built_on": today,
        "facts_approved": {"by": facts["approved_by"], "on": facts["approved_on"]},
        "site_jsonld": site_nodes, "pages": fixes,
        "markdown": {p["url"]: markdown(p, facts) for p in pages},
        "files": files, "dates": dates, "first_build": previous_dates is None, "notes": notes,
        "ours": ours_after(previous) if previous else {},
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
