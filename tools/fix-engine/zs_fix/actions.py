"""Turn audit findings into proposed changes ("actions"). Nothing here changes a site.

Every action is a suggestion: it starts as "proposed", is applied only after the owner approves it, and visible
changes (colour, font, copy, alt text, labels, structure) carry "visual": true so the audit shows a before and after
preview first.

An action:
  {"id", "source": "security"|"accessibility", "finding", "title", "why", "target", "kind", "change", "visual",
   "page", "status": "proposed"}
target: where the change is made, and so who or what makes it:
  site-files  our agents edit the site's files (code and static sites, and Mish builder output)
  headers     our agents edit the host's header config (vercel.json, _headers, .htaccess)
  dns         our agents add the record at the DNS host, through delegate access (runbook)
  registrar   our agents change the registrar setting, through delegate access (runbook)
  platform    our agents make the change in the site builder's admin (Shopify, Squarespace, Wix, Webflow; runbook)
  agent       needs an agent's judgment on the live page (rewording, restructuring); still approved first
  owner       only the owner can do it: a plain step-by-step guide (ZAB-199)
"""
import re
from collections import defaultdict

from . import color

HOSTED = {"shopify", "squarespace", "wix", "webflow", "godaddy"}


def _a(aid, source, finding, title, why, target, kind, change, visual=False, page=""):
    return {"id": aid, "source": source, "finding": finding, "title": title, "why": why, "target": target,
            "kind": kind, "change": change, "visual": visual, "page": page, "status": "proposed"}


# --- security ---------------------------------------------------------------------------------------------------
def from_security(res, facts, report_to, contact):
    import os
    import sys
    here = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
    sys.path.insert(0, os.path.join(here, "sec-audit"))
    from zs_sec.fixkit import HEADERS, proposed_dmarc, proposed_spf, security_txt   # noqa: E402
    failed = {f["id"]: f for f in res["findings"] if not f["ok"] and f["severity"] != "info"}
    d, plat = res["domain"], res.get("platform", "unknown")
    out = []
    if failed.keys() & {"spf-present", "spf-single", "spf-all", "spf-lookups"}:
        spf, why = proposed_spf(facts, res.get("mail_provider", "none"))
        out.append(_a("sec-spf", "security", "spf", "Publish one SPF record", why, "dns", "dns_txt",
                      {"name": d, "value": spf, "replaces": "any existing v=spf1 record"}))
    if failed.keys() & {"dmarc-present", "dmarc-policy", "dmarc-pct", "dmarc-reports", "dmarc-sp"}:
        steps, why = proposed_dmarc(facts, report_to)
        out.append(_a("sec-dmarc", "security", "dmarc", "Publish DMARC (in stages)", why, "dns", "dns_txt",
                      {"name": f"_dmarc.{d}", "value": steps[0], "later": steps[1:], "replaces": "any existing v=DMARC1 record"}))
    if "dkim" in failed:
        out.append(_a("sec-dkim", "security", "dkim", "Turn on DKIM signing at the mail provider",
                      "signed mail proves it really came from you", "platform", "provider_setting",
                      {"provider": res.get("mail_provider"), "then": "add the TXT record the provider gives"}))
    if "caa" in failed:
        issuer = (facts.get("tls") or {}).get("issuer", "")
        ca = {"Let's Encrypt": "letsencrypt.org", "Google Trust Services": "pki.goog", "Sectigo Limited": "sectigo.com",
              "DigiCert Inc": "digicert.com"}.get(issuer, "letsencrypt.org")
        out.append(_a("sec-caa", "security", "caa", "Say which authority may issue certificates", f"the site's certificate comes from {issuer or '?'}",
                      "dns", "dns_caa", {"name": d, "value": f'0 issue "{ca}"'}))
    for fid, setting, title in (("domain-lock", "transfer-lock", "Turn on the domain transfer lock"),
                                ("domain-expiry", "auto-renew", "Renew the domain and turn on auto-renew"),
                                ("dnssec", "dnssec", "Turn on DNSSEC")):
        if fid in failed:
            out.append(_a(f"sec-{setting}", "security", fid, title, {"domain-lock": "without it, someone who gets into the registrar account can move the domain away",
                                                                     "domain-expiry": failed[fid]["detail"],
                                                                     "dnssec": "stops forged DNS answers for your domain"}[fid], "registrar", "registrar_setting",
                          {"setting": setting, "registrar": (facts.get("rdap") or {}).get("registrar", "")}))
    hdr_ids = {"hsts", "hsts-age", "frame", "nosniff", "referrer", "csp"}
    if failed.keys() & hdr_ids:
        want = {k: v for k, v in HEADERS}
        out.append(_a("sec-headers", "security", "headers", "Add security headers",
                      ", ".join(sorted(failed.keys() & hdr_ids)) + " missing or weak",
                      "platform" if plat in HOSTED else "headers", "http_headers",
                      {"headers": want, "csp": "report-only first, from the sources the site really uses (agent task)",
                       "platform": plat, "platform_allows": plat not in HOSTED}))
    if "security-txt" in {f["id"] for f in res["findings"] if not f["ok"]}:
        from datetime import date
        out.append(_a("sec-securitytxt", "security", "security-txt", "Publish security.txt",
                      "tells people how to report a problem to you", "platform" if plat in HOSTED else "site-files", "file",
                      {"path": ".well-known/security.txt", "content": security_txt(d, contact, date.today())}))
    if "mixed-content" in failed or "form-http" in failed:
        out.append(_a("sec-https-links", "security", "mixed-content", "Load everything over https://",
                      failed.get("mixed-content", failed.get("form-http"))["detail"], "site-files", "url_upgrade", {}))
    if "cookie-secure" in failed or "cookie-httponly" in failed:
        out.append(_a("sec-cookies", "security", "cookies", "Mark cookies Secure and HttpOnly",
                      failed.get("cookie-secure", failed.get("cookie-httponly"))["detail"], "agent", "agent_task",
                      {"task": "find the code or middleware that sets the cookie and add Secure; HttpOnly; SameSite=Lax"}))
    if "generator" in failed:
        out.append(_a("sec-cms", "security", "generator", "Update the site software and hide its version",
                      failed["generator"]["detail"], "platform", "agent_task", {"task": "update CMS, theme and plugins; remove the generator tag"}))
    if "pq-kex" in failed:
        out.append(_a("sec-pq", "security", "pq-kex", "Turn on post-quantum key exchange", failed["pq-kex"]["detail"],
                      "platform" if plat in HOSTED or plat in ("vercel", "netlify", "cloudflare-pages") else "agent",
                      "agent_task", {"task": "host setting, or nginx ssl_ecdh_curve X25519MLKEM768:X25519:secp256r1"}))
    out += _deep_security(failed, facts, plat)
    for i, (step, guide) in enumerate((("Turn on two-step login on the email, registrar, site, payment, bank and social accounts", "two-step-login"),
                                       ("Remove people and apps that no longer need access", "access-review"),
                                       ("Use a password manager", "password-manager"),
                                       ("Check backups and try one restore", "backup-restore")), 1):
        out.append(_a(f"sec-owner-{i}", "security", "owner", step, "only the account owner can do this", "owner", "owner_step",
                      {"guide": guide}))
    return out


def _deep_security(failed, facts, plat):
    """Actions for subdomains, outside scripts, site software and email details (ZAB-203 to 207)."""
    out = []
    for p in (facts.get("subdomains") or {}).get("names", []):
        if ("sub-takeover" in failed or "sub-dangling" in failed) and (p.get("target_missing") or p.get("unclaimed_page")):
            out.append(_a("sec-sub-" + re.sub(r"[^a-z0-9-]", "-", p["name"]), "security", "sub-takeover" if p.get("service") else "sub-dangling",
                          f"Delete the DNS record for {p['name']}", f"it points at {p['cname']}, which no longer exists or is unclaimed",
                          "dns", "dns_delete", {"name": p["name"], "type": "CNAME", "value": p["cname"],
                                                "unless": "the service is still used: then reconnect the name in its settings"}))
    if "spf-depth" in failed:
        out.append(_a("sec-spf-depth", "security", "spf-depth", "Bring SPF under 10 lookups", failed["spf-depth"]["detail"],
                      "dns", "agent_task", {"task": "drop senders no longer used, or replace includes with their ip4/ip6 ranges"}))
    if "dkim-strength" in failed:
        out.append(_a("sec-dkim-rotate", "security", "dkim-strength", "Switch to a 2048-bit DKIM key", failed["dkim-strength"]["detail"],
                      "platform", "provider_setting", {"provider": "mail provider", "then": "publish the new key, switch, remove the old"}))
    if "mta-sts-policy" in failed:
        out.append(_a("sec-mta-sts", "security", "mta-sts-policy", "Enforce the MTA-STS policy", failed["mta-sts-policy"]["detail"],
                      "agent", "agent_task", {"task": "set mode: enforce in the mta-sts.txt policy file after two clean weeks of TLS reports"}))
    if "script-compromised" in failed:
        out.append(_a("sec-script-hijacked", "security", "script-compromised", "Remove the hijacked script",
                      failed["script-compromised"]["detail"], "site-files", "agent_task",
                      {"task": "delete the polyfill.io-family script tag; modern browsers don't need it"}))
    if "script-sri" in failed:
        out.append(_a("sec-script-sri", "security", "script-sri", "Pin scripts from public code sites", failed["script-sri"]["detail"],
                      "site-files", "agent_task", {"task": "add integrity and crossorigin=anonymous to each tag", "hashes": facts.get("sri") or {}}))
    if "script-outdated" in failed:
        out.append(_a("sec-script-update", "security", "script-outdated", "Update outdated code libraries",
                      failed["script-outdated"]["detail"], "site-files", "agent_task", {"task": "update each library, then re-test the pages"}))
    if "forms-bots" in failed:
        out.append(_a("sec-forms-turnstile", "security", "forms-bots", "Add a human check (Cloudflare Turnstile) to the forms",
                      failed["forms-bots"]["detail"], "site-files", "agent_task",
                      {"task": "add the Turnstile widget to each form and verify the token server-side before handling it",
                       "needs": "the owner's Turnstile site key and secret (owner guide: turnstile-key)",
                       "pages": [p["url"] for p in (facts.get("forms") or {}).get("pages", []) if p.get("forms")]}))
    if "cms-current" in failed:
        out.append(_a("sec-cms-update", "security", "cms-current", "Update the site software", failed["cms-current"]["detail"],
                      "platform", "agent_task", {"task": "back up, then update core, theme and plugins in the admin"}))
    return out


# --- accessibility ----------------------------------------------------------------------------------------------
def _last_compound(selector):
    """'body > main > div.grid > span.mug__no' -> 'span.mug__no'. A class-level rule covers repeated elements."""
    part = re.split(r"\s*[> +~]\s*", (selector or "").strip())[-1]
    return re.sub(r":nth-[a-z-]+\([^)]*\)", "", part) or selector


def pattern_of(snippet, selector):
    """A group key for repeated elements: tag plus first class from the element's HTML ('button.mug'), else the
    last part of the selector without attribute or position filters."""
    from .htmledit import snippet_attrs
    tag, attrs = snippet_attrs(snippet or "")
    if tag:
        cls = [c for c in attrs.get("class", "").split() if not c.startswith(("is-", "has-", "js-"))]
        if cls:
            return f"{tag}.{cls[0]}"
        typ = attrs.get("type", "").lower()
        if tag == "input" and re.fullmatch(r"[a-z]+", typ or ""):   # a bare "input" would mean every field
            return f"input[type={typ}]"
        return tag
    last = _last_compound(selector)
    return re.sub(r"\[[^\]]*\]", "", last) or last


def focus_outline_color(sh):
    """An outline colour people can see: the element's own fill when it stands out from what's behind it, else its
    text colour, else black or white."""
    behind = color.parse(sh.get("behind") or "") or (255, 255, 255)
    for c in (sh.get("own"), sh.get("text")):
        rgb = color.parse(c or "")
        if rgb and color.ratio(rgb, behind) >= 3:
            return color.hexof(rgb)
    return "#000000" if color.ratio((0, 0, 0), behind) >= color.ratio((255, 255, 255), behind) else "#ffffff"


def focus_action(n, pattern, g):
    sh = g["shots"]
    blends = bool(sh.get("blend"))
    col = focus_outline_color(sh)
    return _a(f"a11y-focus-{n}", "accessibility", "keyboard-focus-visible", f"Make keyboard focus visible on {pattern}",
              ("its focus outline is the same colour as the page behind it" if blends else "nothing changes when it gets keyboard focus")
              + "; people using a keyboard can't see where they are", "site-files", "css_override",
              {"selector": f"{pattern}:focus-visible", "props": {"outline-style": "solid", "outline-width": "2px",
                                                                "outline-offset": "3px", "outline-color": col}},
              True, sorted(g["pages"])[0])


def from_accessibility(saved):
    """saved: the a11y tool's pages.json ({"pages": [...], ...})."""
    out = []
    contrast = defaultdict(lambda: {"pages": set(), "n": 0})
    names = defaultdict(lambda: {"pages": set(), "snippets": []})
    other = defaultdict(lambda: {"pages": set(), "nodes": [], "title": ""})
    focus = defaultdict(lambda: {"pages": set()})
    for p in saved.get("pages", []):
        if p.get("error"):
            continue
        url = p["url"]
        explored = bool((p.get("explore") or {}).get("states"))
        # the explore pass covers the same rules in every view and knows element states: it replaces Lighthouse's list
        sources = [] if explored else [(f, None) for f in (p.get("lighthouse") or {}).get("fails", [])]
        for st in (p.get("explore") or {}).get("states", []):   # views opened by the explore pass (ZAB-216)
            view = None if st.get("how") == "load" else {"label": st["label"], "path": st.get("path", "")}
            for v in st.get("violations", []):
                sources.append(({"rule": v["id"], "title": v.get("help", ""), "nodes": [
                    {"selector": n["target"], "snippet": n["html"], "explanation": n.get("summary", ""),
                     "state": n.get("state", ""), "state_sel": n.get("state_sel", ""), "shots": n.get("shots")}
                    for n in v.get("nodes", [])]}, view))
        for f, view in sources:
            for node in f.get("nodes", []):
                if f["rule"] == "color-contrast":
                    pe = color.parse_explanation(node.get("explanation"))
                    if not pe:
                        continue
                    fg, bg, target = pe
                    key = (pattern_of(node["snippet"], node["selector"]), color.hexof(fg), color.hexof(bg), target,
                           node.get("state", ""), node.get("state_sel", ""))
                    contrast[key]["pages"].add(url)
                    contrast[key]["n"] += 1
                    if view and not contrast[key].get("view"):   # seen in a view where it is on screen: preview there
                        contrast[key]["view"] = view
                elif f["rule"] == "label-content-name-mismatch":
                    g = names[pattern_of(node["snippet"], node["selector"])]
                    g["pages"].add(url)
                    if view and not g.get("view"):
                        g["view"] = view
                    if node["snippet"] not in g["snippets"]:
                        g["snippets"].append(node["snippet"])
                elif f["rule"] == "keyboard-focus-visible" and node.get("shots"):
                    g = focus[pattern_of(node["snippet"], node["selector"])]
                    g["pages"].add(url)
                    g["shots"] = g.get("shots") or node["shots"]
                elif f["rule"] in ("image-alt", "input-image-alt"):
                    out.append(_a(f"a11y-alt-{len(out)}", "accessibility", f["rule"], "Add alt text",
                                  "screen readers say nothing useful about this image", "site-files", "attr_set",
                                  {"snippet": node["snippet"], "attr": "alt", "value": None, "note": "agent drafts the text from the image; owner approves"},
                                  True, url))
                elif f["rule"] in ("html-has-lang", "html-lang-valid"):
                    out.append(_a("a11y-lang", "accessibility", f["rule"], "Set the page language", "screen readers pick the right voice",
                                  "site-files", "html_lang", {"lang": "en"}, False, url))
                elif f["rule"] == "meta-viewport":
                    out.append(_a(f"a11y-zoom-{len(out)}", "accessibility", f["rule"], "Let people zoom", "people with low vision need to zoom",
                                  "site-files", "meta_viewport", {"content": "width=device-width, initial-scale=1"}, True, url))
                else:
                    g = other[f["rule"]]
                    g["title"] = f.get("title") or f["rule"]
                    g["pages"].add(url)
                    g["nodes"].append({"selector": node.get("selector"), "snippet": node.get("snippet")})
        for i in p.get("static", []):
            if i["rule"] in ("heading-order", "h1", "empty-heading", "control-name", "form-label", "skip-link", "vague-link",
                             "iframe-title", "autoplay", "tabindex", "duplicate-id", "zoom-blocked", "html-lang", "page-title", "img-alt"):
                if i["rule"] in other or any(a["finding"] in (i["rule"], {"img-alt": "image-alt", "html-lang": "html-has-lang", "zoom-blocked": "meta-viewport"}.get(i["rule"]))
                       and a["page"] == url for a in out):
                    continue   # Lighthouse already gave this element-level action
                out.append(_a(f"a11y-{i['rule']}-{len(out)}", "accessibility", i["rule"], i["rule"].replace("-", " ").capitalize(),
                              "; ".join(i["examples"][:2]), "agent", "agent_task", {"examples": i["examples"]},
                              i["rule"] not in ("duplicate-id", "tabindex", "iframe-title"), url))
    for n, (pattern, g) in enumerate(sorted(names.items())):
        out.append(_a(f"a11y-names-{n}", "accessibility", "label-content-name-mismatch",
                      f"Make the spoken name of {pattern} match its visible text",
                      f"{len(g['snippets'])} element(s): voice-control users say what they see, so the name a screen reader "
                      "announces must start with the words on screen", "site-files", "aria_label_match",
                      {"pattern": pattern, "snippets": g["snippets"], "view": g.get("view")}, True, sorted(g["pages"])[0]))
    for n, (pattern, g) in enumerate(sorted(focus.items())):
        out.append(focus_action(n, pattern, g))
    for rule, g in sorted(other.items()):
        out.append(_a(f"a11y-{rule}", "accessibility", rule, g["title"], f"{len(g['nodes'])} element(s) on {len(g['pages'])} page(s)",
                      "agent", "agent_task", {"nodes": g["nodes"][:50], "pages": sorted(g["pages"])}, True, sorted(g["pages"])[0]))
    for n, ((sel, fg, bg, target, state, state_sel), v) in enumerate(sorted(contrast.items(), key=lambda kv: -kv[1]["n"])):
        fixed = color.fix(color.parse(fg), color.parse(bg), target)
        if not fixed:
            continue
        new, r = fixed
        ratio_now = round(color.ratio(color.parse(fg), color.parse(bg)), 2)
        if state:
            # a deliberate state (sold out, disabled): styled that way on purpose, and WCAG's contrast rule doesn't apply
            # to inactive items. Offer an optional change scoped to that state only; the normal look is untouched.
            a = _a(f"a11y-state-contrast-{n}", "accessibility", "color-contrast",
                   f"Optional: make {state} {sel} labels easier to read",
                   f"{v['n']} element(s) are in the {state} state and faded on purpose ({fg} on {bg}, {ratio_now}:1). WCAG doesn't "
                   f"require contrast for {state} items, so this is a choice, not a fix. Only {state} items change",
                   "site-files", "css_override",
                   {"selector": f"{state_sel} {sel}" if state_sel else sel, "props": {"color": new}, "was": fg, "background": bg,
                    "target": target, "elements": v["n"], "view": v.get("view"), "state": state, "probe_selector": sel},
                   True, sorted(v["pages"])[0])
            a["optional"] = True
            out.append(a)
            continue
        out.append(_a(f"a11y-contrast-{n}", "accessibility", "color-contrast", f"Raise text contrast on {sel}",
                      f"{fg} on {bg} is {ratio_now}:1; it needs {target}:1. "
                      f"{new} is the closest shade of the same colour that passes ({r}:1)",
                      "site-files", "css_override", {"selector": sel, "props": {"color": new}, "was": fg, "background": bg, "target": target,
                                                     "elements": v["n"], "view": v.get("view")}, True, sorted(v["pages"])[0]))
    return out


def plan(sec=None, a11y=None, report_to="dmarc-reports@REPLACE.example", contact="security@REPLACE.example"):
    acts = []
    if sec:
        acts += from_security(sec["audit"], sec["facts"], report_to, contact)
    if a11y:
        acts += from_accessibility(a11y)
    ids = set()
    for a in acts:   # ids must be unique for approve/apply
        base, n = a["id"], 2
        while a["id"] in ids:
            a["id"] = f"{base}-{n}"
            n += 1
        ids.add(a["id"])
    return acts
