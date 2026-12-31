"""Are the site's public forms protected from bots? (ZAB-217)

Contact, signup and login forms without a human check (Cloudflare Turnstile, reCAPTCHA, hCaptcha, Friendly Captcha)
or a honeypot field fill the owner's inbox with spam and let bots try passwords. We read every public page we can
find (home page links and the sitemap), open the ones with form fields in a browser, and submit nothing.
"""
import re
from html.parser import HTMLParser
from urllib.parse import urljoin, urlparse

from .collect import UA

WIDGETS = (  # (name, pattern over tag/class/src text)
    ("Cloudflare Turnstile", r"challenges\.cloudflare\.com/turnstile|cf-turnstile"),
    ("reCAPTCHA", r"google\.com/recaptcha|recaptcha\.net|gstatic\.com/recaptcha|g-recaptcha|grecaptcha"),
    ("hCaptcha", r"hcaptcha\.com|h-captcha"),
    ("Friendly Captcha", r"friendlycaptcha|frc-captcha"),
    ("ALTCHA", r"altcha"),
)
HONEYPOT = re.compile(r"honeypot|_gotcha|bot[-_]?field|^hp[-_]|[-_]hp$|^b_[0-9a-f]{10,}|leave this (field )?(blank|empty)", re.I)
# names honeypots usually take: a field a person never sees, so only a bot fills it
TRAP_NAMES = re.compile(r"^(website|url|homepage|home_page|web|fax|company_url|address3|nickname|middle_name|confirm_email)$", re.I)
PAGE_LINK =re.compile(r"contact|get[-_ ]in[-_ ]touch|enquir|inquir|subscribe|newsletter|sign[-_ ]?up|register|join|login|log[-_ ]in|sign[-_ ]in|account", re.I)
# Platforms that run their own spam filter on forms they host
PLATFORM_FILTER = {"shopify": "Shopify adds hCaptcha to its contact and signup forms",
                   "squarespace": "Squarespace filters form spam itself",
                   "wix": "Wix filters form spam itself", "webflow": "Webflow filters form spam (reCAPTCHA can be added)"}


def widget_in(text):
    return [name for name, rx in WIDGETS if re.search(rx, text or "", re.I)]


class _Forms(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.forms, self.cur, self.links, self.blob, self.scripts = [], None, [], [], []

    def handle_starttag(self, tag, attrs):
        a = {k.lower(): (v or "") for k, v in attrs}
        if tag == "script" and a.get("src"):
            self.scripts.append(a["src"])
        if tag in ("script", "iframe", "div") and (a.get("src") or a.get("class") or a.get("data-sitekey")):
            self.blob.append(" ".join([a.get("src", ""), a.get("class", ""), "sitekey" if a.get("data-sitekey") else ""]))
        if tag == "a" and a.get("href"):
            self.links.append(a["href"])
        if tag == "form":
            self.cur = {"action": a.get("action", "")[:200], "method": a.get("method", "get").lower(), "fields": [],
                        "role": a.get("role", ""), "widget": [], "honeypot": False}
            self.forms.append(self.cur)
        elif self.cur is not None and tag in ("input", "textarea", "select"):
            t = a.get("type", "text" if tag == "input" else tag).lower()
            name = a.get("name", "") or a.get("id", "")
            unseen = a.get("data-zs-unseen") == "1" or "display:none" in a.get("style", "").replace(" ", "") \
                or a.get("aria-hidden") == "true" or (a.get("tabindex") == "-1" and a.get("autocomplete") == "off")
            if HONEYPOT.search(name) or (t != "hidden" and unseen and (TRAP_NAMES.search(name) or a.get("tabindex") == "-1")):
                self.cur["honeypot"] = True
                return
            if name in ("cf-turnstile-response", "g-recaptcha-response", "h-captcha-response", "frc-captcha-solution"):
                self.cur["widget"].append(name)
            if t not in ("hidden", "submit", "button", "image", "reset"):
                self.cur["fields"].append({"type": t, "name": name[:40]})
        elif self.cur is not None and re.search("|".join(rx for _, rx in WIDGETS), " ".join(a.values()), re.I):
            self.cur["widget"].append(" ".join(a.values())[:80])

    def handle_endtag(self, tag):
        if tag == "form":
            self.cur = None


def kind_of(form):
    """'search', 'login', 'signup', 'contact' or 'other'."""
    types = [f["type"] for f in form["fields"]]
    names = " ".join(f["name"].lower() for f in form["fields"]) + " " + form.get("action", "").lower()
    if form.get("role") == "search" or "search" in types or re.search(r"(^|\W)(q|s|search|query)(\W|$)", names) and len(types) <= 2:
        return "search"
    if "password" in types:
        return "signup" if types.count("password") > 1 or re.search(r"regist|signup|sign_up|create", names) else "login"
    if "textarea" in types:
        return "contact"
    if "email" in types or re.search(r"email|subscribe|newsletter", names):
        return "signup"
    return "other"


def parse_forms(html, page_widgets=None, script_widgets=None, scripts=()):
    """Forms that take input, each with its human check and honeypot. `page_widgets`: checks seen loaded on the page;
    `script_widgets(srcs)`: checks the page's own scripts (`scripts` plus any in `html`) load later, for example
    once a visitor starts typing."""
    p = _Forms()
    try:
        p.feed(html or "")
    except Exception:   # malformed HTML must not stop the audit
        pass
    page_w = widget_in(" ".join(p.blob)) + list(page_widgets or [])
    later = script_widgets(list(scripts) + p.scripts) if script_widgets and not page_w and p.forms else []
    out = []
    real = [f for f in p.forms if kind_of(f) not in ("search", "other") and f["fields"]]
    for f in p.forms:
        k = kind_of(f)
        if k in ("search", "other") or not f["fields"]:
            continue
        own = widget_in(" ".join(f["widget"])) or (["(response field)"] if f["widget"] else [])
        # a check found elsewhere on the page covers the form only when it is the page's one form: with several, a
        # check inside the contact form says nothing about the login form next to it
        # a page-wide invisible check (reCAPTCHA v3, a script-loaded widget) covers every form; it's only doubtful
        # when another form on the page has its own visible check and this one doesn't
        others_own = any(widget_in(" ".join(g["widget"])) or g["widget"] for g in real if g is not f)
        shared = (page_w or [f"{n} (loads when a visitor starts on the form)" for n in later]) if len(real) == 1 or not others_own else []
        w = own or shared
        out.append({"kind": k, "action": f["action"], "fields": len(f["fields"]), "protection": sorted(set(w)),
                    "honeypot": f["honeypot"]})
    return out, p.links


def own_script_widgets(domain, fetch, cache=None, limit=15):
    """A function srcs -> check names, reading the site's own scripts for a human check they load later."""
    cache = {} if cache is None else cache

    def look(srcs, base=f"https://{domain}/"):
        found = []
        for s in srcs:
            u = urljoin(base, s)
            host = (urlparse(u).hostname or "").lower()
            if not (host == domain or host.endswith("." + domain)):
                continue
            if u not in cache:
                if len(cache) >= limit:
                    continue
                r = fetch.get(u, ua=UA, accept="*/*")
                fhost = (urlparse(getattr(r, "url", "") or u).hostname or "").lower()
                ours = fhost == domain or fhost.endswith("." + domain)   # a redirect off the site isn't its own script
                cache[u] = widget_in((r.body or "")[:2_000_000]) if r.status == 200 and ours else []
            found += cache[u]
        return sorted(set(found))
    return look


MAX_PAGES = 150      # public pages read (a quick fetch each)
MAX_BROWSER = 12     # of those, pages opened in a browser (about 20 s each): the ones with form fields or form-like names
PER_SECTION = 2      # pages built from one template (/mugs/01, /mugs/02, ...) repeat: browse two, read the rest


def _same_site(u, domain):
    host = (urlparse(u).hostname or "").lower()
    return urlparse(u).scheme in ("http", "https") and (host == domain or host.endswith("." + domain))


def site_pages(base, links, domain, fetch, limit=MAX_PAGES):
    """The site's own pages from the home page's links and its sitemap, form-like names first. Returns
    (urls, total found)."""
    found = []
    r = fetch.get(urljoin(base, "/sitemap.xml"), ua=UA, accept="application/xml,text/xml")
    sm = re.findall(r"<loc>\s*([^<\s]+)\s*</loc>", r.body or "") if r.status == 200 else []
    seen = set()
    for href in list(links) + sm:
        u = urljoin(base, href).split("#")[0]
        if not _same_site(u, domain) or re.search(r"\.(jpe?g|png|gif|webp|svg|pdf|zip|xml|css|js|ico|mp4)$", u, re.I):
            continue
        pu = urlparse(u)
        key = pu.path.rstrip("/") or "/"
        if key == "/" or key in seen:
            continue
        seen.add(key)
        found.append(f"{pu.scheme}://{pu.netloc}{pu.path}")
    found.sort(key=lambda u: 0 if PAGE_LINK.search(urlparse(u).path) else 1)
    return found[:limit], len(found)


FIELD = re.compile(r"<(form|textarea)\b|<input\b(?![^>]*type=[\"']?(hidden|submit|button|search)\b)", re.I)


def collect_forms(web, domain, fetch, rendered=None, rendered_page=None):
    """Forms on the home page and every public page of the site we can find (links and sitemap, up to MAX_PAGES).
    Pages with form fields or form-like names are opened in a browser (up to MAX_BROWSER), so forms that scripts
    build count too. `rendered`: the home page's browser pass; `rendered_page(url)` runs it on another page."""
    h = web.get("https", {})
    base = h.get("final_url") or f"https://{domain}/"
    pages, skipped = [], []
    own = own_script_widgets(domain, fetch)

    def add(url, html, source, ex=None):
        ex = ex or {}
        srcs = [s.get("src", "") for s in ex.get("scripts") or []]
        seen = widget_in(" ".join(srcs + list(ex.get("focus_loaded") or [])))
        forms, links = parse_forms(html, seen, own, srcs)
        pages.append({"url": url[:200], "source": source, "forms": forms})
        return links
    if rendered and rendered.get("forms_html") is not None:
        links = add(base, rendered["forms_html"], "browser", rendered)
    else:
        links = add(base, h.get("body"), "page")
    urls, total = site_pages(base, links + (rendered or {}).get("links", []), domain, fetch)
    browsed, per = 0, {}
    for url in urls:
        resp = fetch.get(url, ua=UA, accept="text/html,*/*")
        final = urlparse(resp.url or url)
        if not _same_site(resp.url or url, domain):   # redirected to another site: not the client's page
            skipped.append(url)
            continue
        if resp.status != 200 or ((final.path.rstrip("/") or "/") == "/" and (urlparse(url).path.rstrip("/") or "/") != "/"):
            skipped.append(url)   # hidden (sent home), gated or broken: not a public page (ZAB-216)
            continue
        wants = FIELD.search(resp.body or "") or PAGE_LINK.search(urlparse(url).path)
        section = urlparse(url).path.strip("/").split("/")[0] if "/" in urlparse(url).path.strip("/") else urlparse(url).path
        if wants and rendered_page and browsed < MAX_BROWSER and per.get(section, 0) < PER_SECTION:
            browsed += 1
            per[section] = per.get(section, 0) + 1
            r = rendered_page(url)
            if r and r.get("forms_html") is not None:
                add(url, r["forms_html"], "browser", r)
                continue
        add(url, resp.body, "page")
    return {"pages": pages, "found": total + 1, "read": len(urls) + 1, "browsed": browsed + (1 if rendered else 0),
            "not_public": skipped[:20]}


def form_checks(fm, platform, web):
    from .checks import _f
    if not fm:
        return []
    # a store's or site's own password gate is a deliberate closed state (ZAB-216), not a public form
    forms = [(p["url"], f) for p in fm.get("pages", []) for f in p["forms"] if not re.search(r"/password\b", f.get("action", ""))]
    public = len(fm.get("pages", []))
    where = f"{public} public page(s) checked" + (f" of {fm['found']} found" if fm.get("found", 0) > fm.get("read", 0) else "") \
        + (f"; {len(fm['not_public'])} hidden or gated, not checked" if fm.get("not_public") else "")
    if not forms:
        return [_f("forms-bots", "forms", "info", True, "Public forms are protected from bots",
                   f"no contact, signup or login forms found ({where})")]
    bare = [(u, f) for u, f in forms if not f["protection"] and not f["honeypot"]]
    hp_only = [(u, f) for u, f in forms if not f["protection"] and f["honeypot"]]
    hd = {k.lower(): v for k, v in (web.get("https", {}).get("headers") or {}).items()}
    edge = " The site runs behind Cloudflare: Bot Fight Mode may already filter some bots (check the dashboard)." \
        if "cf-ray" in hd else ""
    if platform in PLATFORM_FILTER and bare:
        return [_f("forms-bots", "forms", "info", True, "Public forms are protected from bots",
                   f"{PLATFORM_FILTER[platform]}; make sure it's on in the settings ({len(bare)} form(s))")]

    def desc(items):
        return "; ".join(f"{f['kind']} form on {urlparse(u).path or '/'}" for u, f in items[:5])
    out = []
    sev = "medium" if any(f["kind"] in ("contact", "signup", "login") for _, f in bare) else "low"
    out.append(_f("forms-bots", "forms", sev, not bare, "Public forms have a human check (Cloudflare Turnstile or similar)",
                  (f"no human check: {desc(bare)} ({where}). Bots can fill these, so the inbox gets spam and logins get password guessing." + edge)
                  if bare else "protected: " + "; ".join(sorted({p.split(" (")[0] for _, f in forms for p in f['protection']} or {"honeypot"}))
                  + f" on all {len(forms)} form(s)"
                  + f" ({where}; whether the server checks each answer can't be seen from outside: we confirm it in the fix sprint)",
                  "bots"))
    if hp_only:
        out.append(_f("forms-honeypot", "forms", "info", False, "Honeypot-only forms (stops simple bots, not smarter ones)",
                      desc(hp_only), ""))
    return out
