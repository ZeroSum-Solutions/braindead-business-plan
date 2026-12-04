"""Are the site's public forms protected from bots? (ZAB-217)

Contact, signup and login forms without a human check (Cloudflare Turnstile, reCAPTCHA, hCaptcha, Friendly Captcha)
or a honeypot field fill the owner's inbox with spam and let bots try passwords. We read the home page and up to
three of its own contact / signup / login pages, the way a visitor loads them; nothing is submitted.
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
    for f in p.forms:
        k = kind_of(f)
        if k in ("search", "other") or not f["fields"]:
            continue
        w = widget_in(" ".join(f["widget"])) or (["(response field)"] if f["widget"] else []) or page_w \
            or [f"{n} (loads when a visitor starts on the form)" for n in later]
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
                cache[u] = widget_in((r.body or "")[:2_000_000]) if r.status == 200 else []
            found += cache[u]
        return sorted(set(found))
    return look


def form_pages(base, links, domain, limit=3):
    seen, out = set(), []
    for href in links:
        u = urljoin(base, href)
        pu = urlparse(u)
        host = (pu.hostname or "").lower()
        if pu.scheme not in ("http", "https") or not (host == domain or host.endswith("." + domain)):
            continue
        key = pu.path.rstrip("/") or "/"
        if key == "/" or key in seen or not PAGE_LINK.search(key):
            continue
        seen.add(key)
        out.append(f"{pu.scheme}://{pu.netloc}{pu.path}")
        if len(out) >= limit:
            break
    return out


def collect_forms(web, domain, fetch, rendered=None, rendered_page=None):
    """Forms on the home page and on up to three of its contact/signup/login pages.
    `rendered` is the home page's browser-pass result; `rendered_page(url)` runs the browser pass on another page."""
    h = web.get("https", {})
    base = h.get("final_url") or f"https://{domain}/"
    pages = []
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
    for url in form_pages(base, links + (rendered or {}).get("links", []), domain):
        r = rendered_page(url) if rendered_page else None
        if r and r.get("forms_html") is not None:
            add(url, r["forms_html"], "browser", r)
            continue
        resp = fetch.get(url, ua=UA, accept="text/html,*/*")
        if resp.status == 200:
            add(url, resp.body, "page")
        else:
            pages.append({"url": url, "source": f"status {resp.status}", "forms": []})
    return {"pages": pages}


def form_checks(fm, platform, web):
    from .checks import _f
    if not fm:
        return []
    # a store's or site's own password gate is a deliberate closed state (ZAB-216), not a public form
    forms = [(p["url"], f) for p in fm.get("pages", []) for f in p["forms"] if not re.search(r"/password\b", f.get("action", ""))]
    where = ", ".join(urlparse(p["url"]).path or "/" for p in fm.get("pages", []))
    if not forms:
        return [_f("forms-bots", "forms", "info", True, "Public forms are protected from bots",
                   f"no contact, signup or login forms found (looked at: {where})")]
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
                  (f"no human check: {desc(bare)}. Bots can fill these, so the inbox gets spam and logins get password guessing." + edge)
                  if bare else "protected: " + "; ".join(sorted({p for _, f in forms for p in f['protection']} or {"honeypot"}))
                  + " (whether the server checks each answer can't be seen from outside; we confirm it in the fix sprint)",
                  "bots"))
    if hp_only:
        out.append(_f("forms-honeypot", "forms", "info", False, "Honeypot-only forms (stops simple bots, not smarter ones)",
                      desc(hp_only), ""))
    return out
