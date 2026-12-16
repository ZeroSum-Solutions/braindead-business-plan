"""The client review page (ZAB-218): for each product (security, accessibility) an audit view with one score and a
plain reason for it, and a fix sprint where every change shows the problem on the real site next to the suggested
fix, sorted Fix first / Should fix / Nice to have, with Fix or Ignore on each (and a way to ask for something else),
the score with and without it, and a warning to confirm before ignoring a security, legal or safety item.

build() turns the audits, the fix plan and its previews into page data; write() renders review-page.html with it
and copies the screenshots. Decisions come back as JSON (the page's "Copy my decisions") and decide() writes them
into plan.json: fix -> approved, ignore -> rejected, redesign -> redesign with the owner's note.
Everything is written outside git, like the plan.
"""
import json
import os
import re
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))
TEMPLATE = os.path.join(HERE, "review-page.html")

SEC_WEIGHT = {"high": 15, "medium": 6, "low": 2, "info": 0}
A11Y_WEIGHT = {"critical": 12, "serious": 8, "moderate": 4, "minor": 1}
SEV_TIER = {"high": "first", "critical": "first", "medium": "should", "serious": "should", "moderate": "should",
            "low": "nice", "minor": "nice", "info": "nice"}


def band(score):
    return "Strong" if score >= 90 else "Good" if score >= 75 else "Fair" if score >= 60 else "Needs work"


def _host(url):
    return re.sub(r"^https?://[^/]+", "", url or "") or "/"


# --- security ---------------------------------------------------------------------------------------------------
# group: (finding ids, tier override or None, kind, title, why, what we'd do, lose-points phrase)
# {d} domain, {reg} registrar, {mail} mail provider. Kind: setting (we change it), owner (only they can).
SEC_GROUPS = [
    ("https", ("https", "http-redirect", "cert-expiry"), "first", "setting", "Visitors can't always reach the site safely over HTTPS",
     "Browsers warn visitors away from sites without a working certificate, and anything typed can be read on the way.",
     "fix the certificate and send every http:// visit to https://.", "the site isn't always served safely over HTTPS"),
    ("mixed", ("mixed-content", "form-http"), "first", "setting", "Some parts of the page load without encryption",
     "Anything loaded over http:// can be changed on the way, and forms sent that way can be read.",
     "load every file and send every form over https://.", "some content loads without encryption"),
    ("spf", ("spf-present", "spf-single", "spf-all", "spf-lookups", "spf-depth"), "first", "setting",
     "Your email settings don't say who may send as you",
     "Without a correct SPF record, mail from you is more likely to land in spam, and fakes are harder to stop.",
     "publish one SPF record that lists the services that really send your mail.", "your email sender list (SPF) is missing or broken"),
    ("dmarc", ("dmarc-present", "dmarc-policy", "dmarc-pct", "dmarc-reports", "dmarc-sp"), "first", "setting",
     "Anyone can send email that looks like it's from you",
     "Your email policy doesn't tell inboxes to stop fakes, so a message pretending to be from @{d} still gets delivered.",
     "tighten the policy in steps (spam folder, then block), watching the reports for 2 to 4 weeks at each step so your "
     "real email keeps arriving.", "anyone can send email that looks like it came from you"),
    ("lock", ("domain-lock",), "first", "owner", "Your domain isn't locked against transfer",
     "Without the lock, anyone who gets into your registrar account can move {d} to another company, taking your site "
     "and email with it.", "", "your domain isn't locked against being moved"),
    ("renew", ("domain-expiry",), "first", "owner", "Your domain runs out soon",
     "If the domain lapses, the site and your email stop working and someone else can buy it.", "", "your domain runs out soon"),
    ("takeover", ("sub-takeover",), "first", "setting", "Someone could take over one of your subdomains",
     "A DNS record points at a service you no longer use; whoever claims it there can put any page on your address.",
     "delete or reconnect the record.", "a subdomain could be taken over"),
    ("scripts-bad", ("script-compromised",), "first", "setting", "Your pages load code from a hijacked site",
     "That code can change your pages or steal what visitors type.", "remove it; modern browsers don't need it.",
     "your pages load code from a hijacked site"),
    ("software", ("generator", "cms-current"), "first", "setting", "Your site software is out of date",
     "Old versions have known holes that are attacked automatically.", "back up, then update the software, theme and plugins.",
     "the site software is out of date"),
    ("bots", ("forms-bots",), None, "setting", "Your forms have no human check",
     "Bots fill unprotected forms with spam, and some use them to send junk mail in your name.",
     "add Cloudflare Turnstile (free, no puzzles for real people) and check every answer on the server.",
     "your forms have no human check"),
    ("headers", ("hsts", "hsts-age", "frame", "nosniff", "csp", "referrer"), "should", "setting", "Add standard browser protections",
     "Protections most sites have are missing. The main one: another site could show your pages inside its own and trick "
     "visitors into clicking (clickjacking).", "add them to the site's settings, then check every page, the cart and the "
     "forms still work before it goes live.", "a few standard browser protections are missing"),
    ("cookies", ("cookie-secure", "cookie-httponly"), "should", "setting", "A cookie isn't locked to secure connections",
     "It can be read by page scripts or sent without encryption.", "mark it Secure and HttpOnly. Visitors see no change.",
     "a cookie isn't locked down"),
    ("dkim", ("dkim", "dkim-strength"), "should", "setting", "Your email isn't signed, or the signing key is weak",
     "Signed mail proves it came from you and helps it reach the inbox.", "turn on DKIM at {mail} with a 2048-bit key.",
     "email signing (DKIM) is missing or weak"),
    ("dangling", ("sub-dangling",), "should", "setting", "A DNS record points at something that's gone",
     "Old records are easy to forget and can be claimed by someone else later.", "delete the record.", "an old DNS record points at nothing"),
    ("scripts", ("script-outdated", "script-sri"), None, "setting", "Some code from other sites is outdated or unpinned",
     "Old libraries have known bugs; unpinned files could be swapped without you knowing.",
     "update the libraries and pin each file with an integrity check.", "some outside code is outdated or unpinned"),
    ("leak", ("version-leak",), "nice", "setting", "Your server shows its software version",
     "It tells attackers exactly which known holes to try.", "hide the version.", "the server shows its version"),
    ("dnssec", ("dnssec",), "nice", "owner", "Turn on DNSSEC",
     "It stops someone forging where your domain points. Rare, but a single switch.", "", "DNSSEC is off"),
    ("caa", ("caa",), "nice", "setting", "Say which company may issue your certificates",
     "Only the company that issues yours now would be allowed to issue one for {d}.", "add one DNS record.", "no certificate rule (CAA)"),
    ("mailtls", ("mta-sts-policy",), "nice", "setting", "Make email to you always travel encrypted",
     "Your encrypted-delivery policy is only in testing.", "switch it on after two clean weeks of reports.", "encrypted delivery isn't enforced"),
    ("pq", ("pq-kex",), "nice", "setting", "Turn on post-quantum encryption",
     "Protects today's traffic from being decrypted by future quantum computers.", "switch it on at the host.", "no post-quantum encryption"),
]
# not scored, offered when the check is open
SEC_INFO = [
    ("sectxt", "security-txt", "setting", "Tell people how to report a security problem",
     "If someone finds a problem on your site, a security.txt file tells them who to email instead of posting it publicly.",
     "publish a small security.txt file."),
    ("mtasts", "mta-sts", "setting", "Make email to you always travel encrypted",
     "Most mail is encrypted already; this makes it a rule and sends you a report if delivery ever falls back.",
     "publish an encrypted-delivery policy and turn on reports."),
]
SEC_GOOD = [  # (finding ids all ok, phrase)
    (("https", "http-redirect"), "HTTPS everywhere"), (("pq-kex",), "post-quantum encryption"),
    (("forms-bots",), "a human check on every public form"), (("script-compromised", "script-outdated"), "no hijacked or outdated code"),
    (("sub-takeover", "sub-dangling"), "no subdomain anyone could take over"), (("spf-present", "dkim"), "SPF and DKIM email signing set up"),
    (("hsts",), "browsers told to always use HTTPS"), (("domain-expiry",), "domain paid up"),
]
OWNER_GUIDES = {"two-step-login": "first", "access-review": "nice", "password-manager": "nice", "backup-restore": "nice"}
OWNER_TITLE = {"two-step-login": "Turn on two-step login for the accounts that run your business",
               "access-review": "Remove people and apps that no longer need access", "password-manager": "Use a password manager",
               "backup-restore": "Check your backups by restoring one"}
OWNER_WHY = {"two-step-login": "Most break-ins start with a stolen password. A second step (a code on your phone) stops nearly all of them.",
             "access-review": "Old staff, freelancers and apps that still have access are an easy way in.",
             "password-manager": "One strong, different password per account, without remembering them.",
             "backup-restore": "A backup you've never restored may not work when you need it."}


def _who(acts, kind):
    t = {a["target"] for a in acts}
    if kind == "owner" or t & {"owner", "registrar"}:
        return "You, with our guide"
    if t & {"dns"}:
        return "Our agents, after you approve"
    if t & {"platform"}:
        return "Our agents, in your site builder"
    return "Our agents do it"


def _sec_body(gid, f_by_id, facts, d):
    if gid == "dmarc":
        addr = f"hello@{d}"
        mail = lambda verdict, tone: {"type": "mail", "note": "Example of a fake email", "from": f"{d} <{addr}>",
                                       "subject": "Your order is on hold: update your card", "verdict": verdict, "tone": tone}
        return {"type": "pair", "now": mail("Delivered to the inbox", "bad"), "sug": mail("Sent to spam, then blocked", "good")}
    if gid in ("lock", "dnssec"):
        setting = "Transfer lock" if gid == "lock" else "DNSSEC"
        tog = lambda on, v, tone: {"type": "toggle", "label": d, "setting": setting, "on": on, "verdict": v, "tone": tone}
        return {"type": "pair", "now": tog(False, "Can be moved away" if gid == "lock" else "Off", "bad"),
                "sug": tog(True, "Locked: moving it needs you to unlock first" if gid == "lock" else "On", "good")}
    if gid == "headers":
        rows = [("frame", "Shown inside other sites", "allowed", "blocked"), ("csp", "Content rules", "none", "your own files only"),
                ("nosniff", "File-type guessing", "on", "off"), ("referrer", "Shares full page address", "yes", "only your domain"),
                ("hsts", "Always use HTTPS", "not told", "for two years")]
        rows = [r for r in rows if r[0] in f_by_id]
        return {"type": "pair", "now": {"type": "rows", "rows": [[r[1], r[2], "bad"] for r in rows]},
                "sug": {"type": "rows", "rows": [[r[1], r[3], "good"] for r in rows]}}
    return None


def _registrar_steps(reg, d, setting):
    where = reg.replace(" LLC", "").replace(" Inc.", "").replace(" II", "") or "your registrar"
    return [f"Sign in to {where}.", f"Open {d}, then its settings.", f"Turn on {setting}."]


def security_product(audit, facts, plan_acts):
    d = audit["domain"]
    reg = ((facts or {}).get("rdap") or {}).get("registrar", "")
    mail = {"google": "Google", "microsoft": "Microsoft 365"}.get(audit.get("mail_provider"), "your mail provider")
    fs = audit["findings"]
    f_by_id = {f["id"]: f for f in fs if not f["ok"]}
    acts = [a for a in plan_acts if a["source"] == "security"]
    items, used = [], set()
    for gid, ids, tier, kind, title, why, do, lose in SEC_GROUPS:
        bad = [f_by_id[i] for i in ids if i in f_by_id and f_by_id[i]["severity"] != "info"]
        if not bad:
            continue
        used |= {f["id"] for f in bad}
        pts = sum(SEC_WEIGHT[f["severity"]] for f in bad)
        sev = max((f["severity"] for f in bad), key=lambda s: SEC_WEIGHT[s])
        mine = [a for a in acts if a["finding"] in ids or a["finding"] == gid
                or (gid == "headers" and a["finding"] == "headers") or (gid == "cookies" and a["finding"] == "cookies")
                or (gid == "dmarc" and a["finding"] == "dmarc") or (gid == "spf" and a["finding"] in ("spf", "spf-depth"))]
        fmt = lambda s: s.format(d=d, reg=reg, mail=mail)
        it = {"id": f"sec-{gid}", "tier": tier or SEV_TIER[sev], "kind": kind, "title": fmt(title), "why": fmt(why),
              "pts": f"+{pts} security", "points": pts, "lose": lose, "who": _who(mine, kind),
              "where": "Your domain's settings" if kind == "owner" or gid in ("dmarc", "spf", "dkim", "caa", "dangling") else "Your site",
              "do": fmt(do), "actions": [a["id"] for a in mine], "body": _sec_body(gid, f_by_id, facts, d)}
        if kind == "owner" and gid in ("lock", "dnssec", "renew"):
            it["steps"] = _registrar_steps(reg, d, {"lock": "the transfer lock", "dnssec": "DNSSEC", "renew": "auto-renew"}[gid])
            it["where"] = reg or "Your registrar"
            it["note"] = "We never ask for your password. You do this step; we check it worked."
        items.append(it)
    open_info = {f["id"] for f in fs if not f["ok"] and f["severity"] == "info"}
    for gid, fid, kind, title, why, do in SEC_INFO:
        if fid in open_info:
            items.append({"id": f"sec-{gid}", "tier": "nice", "kind": kind, "title": title, "why": why, "pts": "Not scored",
                          "points": 0, "who": "Our agents do it", "where": "Your site" if gid == "sectxt" else "Your domain's settings",
                          "do": do, "actions": [a["id"] for a in acts if a["finding"] == fid], "body": None})
    for a in acts:
        g = (a.get("change") or {}).get("guide")
        if a["target"] == "owner" and g in OWNER_GUIDES:
            items.append({"id": f"sec-owner-{g}", "tier": OWNER_GUIDES[g], "kind": "owner", "title": OWNER_TITLE.get(g, a["title"]),
                          "why": OWNER_WHY[g], "pts": "Not scored: we can't see it from outside", "points": 0,
                          "who": "You, with our guide", "where": "Your accounts", "do": "", "actions": [a["id"]], "body": None})
    lk = ((facts or {}).get("lookalikes") or {}).get("registered", [])
    others = [x for x in lk if not x.get("confirmed") and not x.get("probably_yours")]
    if others:
        names = ", ".join(x["name"] for x in others[:5])
        mailers = [x["name"] for x in others if x.get("mail")]
        items.append({"id": "sec-lookalike", "tier": "nice", "kind": "setting", "title": f"Watch {len(others)} lookalike domain"
                      + ("s" if len(others) > 1 else ""), "why": "Others own these" + (f"; {', '.join(mailers)} can send email" if mailers else "")
                      + ". We'll tell you if any starts copying your site or emailing your customers.", "pts": "Not scored: you don't control them",
                      "points": 0, "who": "We watch them for you", "where": names, "do": "", "actions": [], "body": None})
    ok = {f["id"] for f in fs if f["ok"]}
    good = [p for ids, p in SEC_GOOD if all(i in ok for i in ids)]
    forms = (facts or {}).get("forms") or {}
    checked = ["Email and domain records, the certificate and the site's settings"]
    if forms.get("pages"):
        checked.append(f"{len(forms['pages'])} public pages and their forms")
    if lk or (facts or {}).get("lookalikes"):
        checked.append(f"{(facts.get('lookalikes') or {}).get('checked', 0)} lookalike domain names")
    hidden = forms.get("not_public") or []
    if hidden:
        checked.append(f"{len(hidden)} hidden or gated pages are listed, not scored")
    p = _product("sec", "Security", audit["score"], items, good, checked, d, audit.get("date", ""), audit.get("incomplete"))
    p["steps"] = sec_steps(audit)
    return p


# --- accessibility ----------------------------------------------------------------------------------------------
A11Y_COPY = {  # rule: (tier or None, title, why, what we'd do, lose phrase, redesign options)
    "keyboard-focus-visible": ("first", "Keyboard users can't see which button they're on",
        "People who can't use a mouse move through the page with the Tab key. On these elements nothing visible shows "
        "where they are, so they can't tell what Enter will press.",
        "add a clear focus ring in a colour from your site that shows only for keyboard users. Mouse and touch visitors see no change.",
        "keyboard users can't see which button they're on", ["Use a different colour", "Thicker ring", "Underline instead of a ring"]),
    "keyboard-trap": ("first", "Keyboard users get stuck", "Once focus is inside this part of the page, Tab can't move out of it.",
        "let Tab and Shift+Tab move out, and Escape close it.", "keyboard users get stuck", None),
    "keyboard-click-only": ("first", "Some controls only work with a mouse", "They can't be reached or pressed with the keyboard.",
        "make them real buttons or links.", "some controls only work with a mouse", None),
    "keyboard-focus-hidden": (None, "Focused items hide behind a fixed bar", "Keyboard users can't see the item they're on.",
        "keep focused items on screen, clear of the bar.", "focused items hide behind a fixed bar", None),
    "color-contrast": (None, "Some text is too faint to read", "Text needs 4.5 to 1 contrast against its background for people with low vision.",
        "", "some text is too faint to read", ["Darker still", "Same as the text around it"]),
    "label-content-name-mismatch": (None, "Screen readers name things differently from what's on screen",
        "People using voice control say what they see. When the hidden name starts differently, the command doesn't work.",
        "start each hidden name with the words on screen. Nothing visible changes.", "screen readers hear different names than people see", None),
    "heading-order": (None, "Some pages skip a heading level",
        "Screen-reader users jump between headings to find their way; a skipped level makes the outline look broken.",
        "change the headings to the right level and keep their look exactly as it is.", "a heading level is skipped", None),
    "skip-link": (None, "Some pages have no “Skip to content” link",
        "Keyboard and screen-reader users have to step through the whole menu on every page.",
        "add a skip link that only appears when someone presses Tab.", "some pages have no skip link", None),
    "image-alt": (None, "Some images have no description", "Screen readers say nothing useful about them.",
        "write a short description for each; you approve the wording.", "images have no description", None),
}


def _shots_for(a, img):
    ctx = a.get("preview_context")
    pair = ctx or (a.get("preview") or {}).get("desktop")
    if not pair:
        return None
    return {"label": a.get("preview_label") or _host(a.get("page")), "before": img(pair[0]), "after": img(pair[1])}


def a11y_product(audit, plan_acts, img, site=""):
    acts = [a for a in plan_acts if a["source"] == "accessibility"]
    items = []
    for iss in audit.get("issues", []):
        rule = iss["rule"]
        tier, title, why, do, lose, alt = A11Y_COPY.get(rule, (None, iss.get("title") or rule, "", "", iss.get("title", rule).lower(), None))
        pts = A11Y_WEIGHT.get(iss["severity"], 0)
        mine = [a for a in acts if a["finding"] == rule and not a.get("optional")]
        pages = iss.get("pages") or []
        it = {"id": f"a11y-{rule}", "tier": tier or SEV_TIER.get(iss["severity"], "should"), "kind": "design", "title": title,
              "why": why or f"{iss.get('count', 0)} element(s) on {len(pages)} page(s).", "pts": f"+{pts} accessibility", "points": pts,
              "lose": lose, "who": _who(mine, "design"), "where": f"{len(pages)} page" + ("s" if len(pages) != 1 else ""),
              "do": do, "alt": alt, "actions": [a["id"] for a in mine], "body": None}
        shots = [s for s in (_shots_for(a, img) for a in mine) if s]
        if shots:
            it["body"] = {"type": "shots", "shots": shots}
        if rule == "keyboard-focus-visible" and mine:
            cols = sorted({(a["change"].get("props") or {}).get("outline-color", "") for a in mine} - {""})
            if cols:
                it["do"] = (f"add a 2px ring in {' or '.join(cols)} (whichever stands out on each element) that shows only for "
                            "keyboard users. Mouse and touch visitors see no change.")
        if rule == "color-contrast" and mine:
            props = mine[0]["change"].get("props", {})
            o = props.get("opacity")
            if o and "color" not in props:
                it["do"] = ("show it at full strength, in your own colour." if o == "1" else
                            f"fade it to {round(float(o) * 100)}% instead, so it stays quieter than the text around it but becomes readable.")
            elif props.get("color"):
                it["do"] = f"use {props['color']}, the closest shade of the same colour that passes."
        if rule == "label-content-name-mismatch":
            names = next((a.get("preview_names") for a in mine if a.get("preview_names")), None)
            if names:
                n = names[0]
                it["body"] = {"type": "pair", "now": {"type": "rows", "rows": [["On screen", n["after"], ""], ["Heard", n["before"], "bad"]]},
                              "sug": {"type": "rows", "rows": [["On screen", n["after"], ""], ["Heard", n["after"], "good"]]}}
        if rule == "heading-order":
            ex = (iss.get("examples") or [""])[0]
            lv = re.findall(r"h([1-6])", ex.lower())
            if len(lv) == 2:
                it["body"] = {"type": "pair", "now": {"type": "rows", "rows": [[f"H{lv[0]}", "page title", ""], [f"H{lv[1]}", "next heading", "bad"]]},
                              "sug": {"type": "rows", "rows": [[f"H{lv[0]}", "page title", ""], [f"H{int(lv[0]) + 1}", "next heading", "good"]]}}
        if len(pages) <= 3:
            it["where"] = ", ".join(_host(p) for p in pages)
        items.append(it)
    by_state = {}
    for a in acts:
        if a.get("optional"):
            by_state.setdefault(a["change"].get("state", ""), []).append(a)
    for state, group in by_state.items():
        s = next((x for x in (_shots_for(a, img) for a in group) if x), None)
        o = (group[0]["change"].get("props") or {}).get("opacity")
        do = ("show them at full strength; the sold label and greyed photo still show they're gone." if o == "1" else
              f"fade them a little less ({round(float(o) * 100)}%) so they still look {state} but can be read." if o else "")
        items.append({"id": f"a11y-optional-{re.sub(r'[^a-z0-9]+', '-', state)}", "tier": "nice", "kind": "design",
                      "title": f"Optional: make {state} labels easier to read", "pts": "Not scored: a design choice", "points": 0,
                      "why": f"Your {state} labels are faded on purpose. The rules don't require contrast for {state} items, so this is your call.",
                      "who": "Our agents do it", "where": f"{state.capitalize()} items", "do": do,
                      "alt": ["Fade a little less", "Keep the fade, darken the text"],
                      "actions": [a["id"] for a in group], "body": {"type": "shots", "shots": [s]} if s else None})
    rules = {i["rule"] for i in audit.get("issues", [])}
    good = []
    if audit.get("lighthouse_avg"):
        good.append(f"Lighthouse accessibility {audit['lighthouse_avg']} on average, {audit.get('lighthouse_min')} at worst")
    kb = [e.get("keyboard") or {} for e in audit.get("explored", [])]
    if kb and not any(k.get("trap") for k in kb) and "keyboard-trap" not in rules:
        good.append("keyboard users never get stuck")
    if not rules & {"image-alt", "input-image-alt", "label", "form-label", "control-name"}:
        good.append("no missing image descriptions or form labels found")
    if "skip-link" not in rules:
        good.append("a skip link on every page")
    elif any(k.get("skip_link") for k in kb):
        good.append("a skip link on most pages")
    checked = [f"{len(audit.get('pages', []))} pages opened in a real browser, one of each kind"]
    if kb:
        checked.append("every page tabbed through by keyboard only")
    if any(len(e.get("states", [])) > 1 for e in audit.get("explored", [])):
        checked.append("menus, filters and views opened, the way a visitor would")
    if audit.get("hidden"):
        checked.append(f"{len(audit['hidden'])} hidden pages are listed, not scored")
    p = _product("a11y", "Accessibility", audit["score"], items, good, checked, site, "", audit.get("incomplete"))
    p["steps"] = a11y_steps(audit)
    return p


# --- audits that report measured checks (UI, UX): one builder for both ------------------------------------------
MEASURED_TIER = {"high": "first", "medium": "should", "low": "nice"}
VIEW_WIDTH = {"phone": 390, "tablet": 820, "desktop": 1440}
LENS_WORDS = {"human": "Matters to visitors", "agent": "Matters to software and AI assistants", "both": "Matters to visitors and to software acting for them"}
SHOT_CUT = 12000   # the capture cuts very long pages here: nothing below it is in the picture


def _crop(example, asset):
    """Where to look on the picture of the page: a window around the element, in the page's own pixels."""
    rect, shot, size = example.get("rect"), example.get("screenshot"), example.get("size")
    if not rect or not shot or size not in VIEW_WIDTH or rect[1] + rect[3] > SHOT_CUT or rect[2] <= 0 or rect[3] <= 0:
        return None
    src = asset(shot)
    if not src:
        return None
    vw = VIEW_WIDTH[size]
    w = min(vw, max(360 if size == "phone" else 640, rect[2] + 80))
    h = min(460, max(200, rect[3] + 90))
    x = max(0, min(vw - w, rect[0] + rect[2] / 2 - w / 2))
    y = max(0, rect[1] + rect[3] / 2 - h / 2)
    return {"src": src, "view": vw, "win": [round(x), round(y), round(w), round(h)], "mark": [round(v) for v in rect],
            "label": f"{size.capitalize()}: {example.get('text') or example.get('detail', '')}"[:70], "detail": example.get("detail", "")}


def measured_product(key, name, audit, asset):
    """A product for the review page from an audit made of measured checks (tools/ui-audit, tools/ux-audit).
    `asset(relative path in the capture) -> path the page can load`, or "" when the file is not there."""
    items = []
    for f in audit.get("findings", []):
        where = f"{f['count']} place{'s' if f['count'] != 1 else ''} on {len(f['pages'])} page{'s' if len(f['pages']) != 1 else ''}, {' and '.join(f['sizes']) if len(f['sizes']) < 3 else 'every screen size'}"
        notes = list(f.get("also_notes") or []) + [f"Based on: {f['src']}."]
        problem = f.get("problem") or f["title"]
        it = {"id": f"{key}-{f['id']}", "tier": MEASURED_TIER[f["severity"]], "kind": "design", "title": problem,
              "why": f["why"], "pts": f"+{f['points']} {name.lower()}", "points": f["points"], "lose": problem[0].lower() + problem[1:],
              "who": LENS_WORDS.get(f["lens"], ""), "where": where, "do": f["fix"][0].lower() + f["fix"][1:], "note": " ".join(notes), "actions": [],
              "alt": None, "body": None, "examples": [{"where": f"{e['size']}, {e['page']}", "what": e.get("text", ""), "detail": e.get("detail", "")} for e in f.get("examples", [])[:6]]}
        crops = [c for c in (_crop(e, asset) for e in f.get("examples", [])[:4]) if c]
        clip = next((asset(e["clip"]) for e in f.get("examples", []) if e.get("clip")), "")
        if crops:
            it["body"] = {"type": "crops", "crops": crops}
        elif clip:
            it["body"] = {"type": "clip", "src": clip, "caption": "The page as it loaded and was scrolled"}
        if f.get("risk"):
            it["risk"] = f["risk"]
        items.append(it)
    good = [p["title"][0].lower() + p["title"][1:] for p in audit.get("passed", [])][:5]
    n = len(audit.get("pages", []))
    checked = [f"{audit.get('checks_run', 0)} of {audit.get('checks_total', 0)} checks on {n} page{'s' if n != 1 else ''}, at {', '.join(audit.get('sizes', []))} size"]
    if audit.get("seen"):
        s = audit["seen"]
        checked.append(f"Watched in use: {s.get('animations', 0)} animations, {s.get('layout_jumps', 0)} layout jumps, {s.get('media_started', 0)} self-starting sounds or videos")
    if audit.get("walkthrough"):
        checked.append("Walked through like a visitor: the menu, the main button, getting in touch, finding what you offer, a form, a missing page")
    if audit.get("not_checked"):
        k = len(audit["not_checked"])
        checked.append(f"{k} check{'s' if k != 1 else ''} did not apply or could not run; {'they are' if k != 1 else 'it is'} listed, not passed")
    p = _product(key, name, audit.get("score"), items, good, checked, audit.get("site", ""), audit.get("date", ""))
    areas = {}
    for row, status in [(f, "fail" if f["severity"] == "high" else "warn") for f in audit.get("findings", [])] + [(x, "pass") for x in audit.get("passed", [])] \
            + [(x, "skip") for x in audit.get("not_checked", [])]:
        areas.setdefault(row["area"], []).append({"status": status, "title": row.get("problem") if status in ("fail", "warn") and row.get("problem") else row["title"],
                                                   "detail": row.get("reason") or (row["why"] if status in ("fail", "warn") else "")})
    p["steps"] = [{"title": area, "asks": "", "checks": rows, "status": _status_of(rows), "summary": _summary(rows, _status_of(rows))} for area, rows in areas.items()]
    p["palette"] = audit.get("palette")
    p["opportunities"] = audit.get("opportunities") or []
    p["person_checks"] = audit.get("person_checks") or []
    p["limits"] = audit.get("limits") or []
    p["clips"] = [c for c in (asset(c) for c in audit.get("clips", [])) if c]
    if audit.get("walkthrough"):
        p["walk"] = audit["walkthrough"]
    if audit.get("cool"):
        p["cool"] = audit["cool"]
    return p


# --- step by step: every check and its result (the "Everything we checked" list) ---------------------------------
SEC_STEPS = (  # (area, step title, what it asks)
    ("email", "Email: can someone send mail as you?", "SPF, DKIM and DMARC tell inboxes which mail is really from you."),
    ("domain", "Domain: is it safe from being taken?", "Who can move, let lapse or redirect your domain name."),
    ("web", "Website: secure connection and settings", "HTTPS, the certificate and the browser protections your site turns on."),
    ("forms", "Forms: protected from bots?", "Contact, signup and login forms on every public page we could find."),
    ("scripts", "Outside scripts: what your pages load", "Code from other companies that runs on your pages."),
    ("software", "Site software: up to date?", "The platform, theme and plugins your site runs on."),
    ("subdomains", "Subdomains: anything left behind?", "Names under your domain from public certificate logs."),
    ("lookalike", "Lookalike domains", "Names one typo away from yours that someone else could use."),
    ("crypto", "Post-quantum readiness", "Whether connections are ready for future quantum computers."),
)
SEV_STATUS = {"high": "fail", "medium": "warn", "low": "warn", "info": "note"}


def _status_of(rows):
    if not rows or all(r["status"] == "skip" for r in rows):
        return "skip"
    for s in ("fail", "warn", "note"):
        if any(r["status"] == s for r in rows):
            return s
    return "pass"


def _summary(rows, status):
    passed = sum(1 for r in rows if r["status"] == "pass")
    if status == "skip":
        return "Not checked"
    if status == "pass":
        return "The check passed" if len(rows) == 1 else f"All {len(rows)} checks passed"
    bad = [r["title"] for r in rows if r["status"] in ("fail", "warn")]
    head = f"{passed} of {len(rows)} passed"
    return head + (f". Needs work: {bad[0]}" + (f" and {len(bad) - 1} more" if len(bad) > 1 else "") if bad else ". Notes only, nothing scored")


def sec_steps(audit):
    """One step per area of the security audit, each with every check's result."""
    fs = audit.get("findings", [])
    steps = []
    for area, title, asks in SEC_STEPS:
        rows = [{"title": f["title"], "status": "pass" if f["ok"] else SEV_STATUS.get(f["severity"], "note"),
                 "detail": f.get("detail", "")} for f in fs if f.get("area") == area]
        if not rows and area not in ("email", "domain", "web"):
            continue
        st = _status_of(rows)
        steps.append({"title": title, "asks": asks, "status": st, "summary": _summary(rows, st), "checks": rows})
    steps.append({"title": "Your accounts (only you can check)", "asks": "Things nobody can see from outside.", "status": "owner",
                  "summary": "Not checked: we give you a short guide for each",
                  "checks": [{"title": t, "status": "owner", "detail": ""} for t in (
                      "Two-step login on email, domain registrar, website platform, payments, bank and social accounts",
                      "Who has access: ex-staff, old freelancers, apps granted long ago",
                      "Backups of the site and mailbox, and whether a restore has ever been tried")]})
    return steps


A11Y_STATIC = (  # our own page checks: rule, plain title
    ("page-title", "Each page has a title"), ("html-lang", "The page says what language it's in"),
    ("img-alt", "Images have descriptions"), ("form-label", "Form fields have labels"),
    ("control-name", "Buttons and links have names"), ("h1", "One main heading per page"),
    ("heading-order", "Headings don't skip levels"), ("empty-heading", "No empty headings"),
    ("zoom-blocked", "People can zoom in"), ("iframe-title", "Embedded frames are named"),
    ("autoplay", "Nothing plays sound by itself"), ("tabindex", "Tab order follows the page"),
    ("duplicate-id", "No duplicate ids"), ("skip-link", "A “Skip to content” link"),
    ("vague-link", "Link text says where it goes"))
A11Y_SEV_STATUS = {"critical": "fail", "serious": "fail", "moderate": "warn", "minor": "warn"}
# the same problem found by both checkers is listed once under axe-core's rule (zs_a11y SAME_AS)
A11Y_TWINS = {"iframe-title": ("frame-title",), "img-alt": ("image-alt",), "form-label": ("label",),
              "page-title": ("document-title",), "html-lang": ("html-has-lang",), "control-name": ("link-name", "button-name"),
              "zoom-blocked": ("meta-viewport",)}


def a11y_steps(audit):
    issues = {i["rule"]: i for i in audit.get("issues", [])}
    pages = audit.get("pages", [])
    steps = []
    hidden, errors = audit.get("hidden", []), audit.get("errors", [])
    rows = [{"title": p, "status": "pass", "detail": "public page, checked"} for p in pages]
    rows += [{"title": h["url"], "status": "note", "detail": f"{h['how']}: listed, not scored"} for h in hidden]
    rows += [{"title": x["url"], "status": "note", "detail": f"the same page as {x['same_as']}: checked once"}
             for x in audit.get("duplicates", [])]
    broken = issues.get("broken-link")
    if broken:
        rows += [{"title": u, "status": "warn", "detail": "linked but doesn't exist"} for u in broken.get("pages", [])]
    st = "warn" if broken else ("pass" if pages else "fail")
    steps.append({"title": "Finding the pages", "asks": "The home page, its menu links and the sitemap; hidden and members-only pages are listed, not scored.",
                  "status": st, "summary": f"{len(pages)} public page(s) checked" + (f", {len(hidden)} hidden or gated" if hidden else "")
                  + (f", {len(broken['pages'])} broken link(s)" if broken else ""), "checks": rows})
    lh = audit.get("page_scores") or []
    if lh or audit.get("lighthouse_avg") is not None or errors:
        rows = [{"title": x["url"], "status": "fail" if x.get("error") else ("pass" if (x.get("score") or 0) >= 90 else "warn"),
                 "detail": x.get("error") or f"Lighthouse accessibility {x.get('score')} of 100"} for x in lh]
        rows += [{"title": e, "status": "fail", "detail": "not checked"} for e in errors if not lh]
        st = _status_of(rows) if rows else ("pass" if (audit.get("lighthouse_min") or 0) >= 90 else "warn")
        found = [i for i in audit.get("issues", []) if "axe" in (i.get("source") or "")]
        for i in found:   # a high page score can still hide a serious problem: the step shows what the checker found
            rows.append({"title": A11Y_COPY.get(i["rule"], (0, i.get("title") or i["rule"]))[1],
                         "status": A11Y_SEV_STATUS.get(i["severity"], "warn"),
                         "detail": f"found by the browser checks: {i['count']} element(s) on {len(i['pages'])} page(s)"})
        if found:
            st = _status_of(rows)
        steps.append({"title": "Automated browser checks (axe-core through Lighthouse)",
                      "asks": "Colour contrast, names for buttons and links, ARIA and dozens more rules, in a real browser.",
                      "status": st, "summary": (f"Average {audit['lighthouse_avg']}, lowest {audit.get('lighthouse_min')}"
                                                if audit.get("lighthouse_avg") is not None else "Didn't run") +
                      (f"; {len(found)} problem type(s) found" if found else "; no problems found") +
                      (f"; {len(errors)} page(s) not checked" if errors else ""), "checks": rows})
    read = bool(pages)   # nothing read: the checks below didn't run, so nothing can show as passed
    rows = []
    for rule, title in A11Y_STATIC:
        i = issues.get(rule) or next((issues[t] for t in A11Y_TWINS.get(rule, ()) if t in issues), None)
        rows.append({"title": title, "status": A11Y_SEV_STATUS.get(i["severity"], "warn") if i else "pass",
                     "detail": (f"{i['count']} on {len(i['pages'])} page(s)" + (f", e.g. {i['examples'][0]}" if i.get("examples") else ""))
                     if i else "passed on every page"})
    st = _status_of(rows) if read else "skip"
    steps.append({"title": "Our page checks", "asks": "Structure and wording rules read from each page as visitors get it.",
                  "status": st, "summary": _summary(rows, st), "checks": rows if read else []})
    ex = audit.get("explored", [])
    if ex:
        rows = []
        for e in ex:
            k = e.get("keyboard") or {}
            stops = k.get("stops", (k.get("summary") or {}).get("stops"))
            if e.get("error") or k.get("error") or stops is None:   # the run didn't finish: not a pass
                rows.append({"title": e["url"], "status": "skip",
                             "detail": "keyboard run didn't finish" + (f": {e.get('error') or k.get('error')}" if e.get("error") or k.get("error") else "")})
                continue
            bad = [r for r in ("keyboard-focus-visible", "keyboard-trap", "keyboard-click-only", "keyboard-focus-hidden")
                   if r in issues and e["url"] in issues[r].get("pages", [])]
            rows.append({"title": e["url"], "status": "fail" if bad else "pass",
                         "detail": (f"{k.get('stops', (k.get('summary') or {}).get('stops', '?'))} Tab stops" if k else "keyboard run didn't complete")
                         + ("; " + ", ".join(A11Y_COPY.get(b, (0, b))[1].lower() for b in bad) if bad else "; focus visible, no traps")})
        st = _status_of(rows)
        steps.append({"title": "Keyboard only", "asks": "Every page used with the Tab key alone, the way someone who can't use a mouse does.",
                      "status": st, "summary": _summary(rows, st), "checks": rows})
        rows = [{"title": e["url"], "status": "pass", "detail": ", ".join(e.get("states") or ["default view"])} for e in ex]
        steps.append({"title": "Menus, tabs and views opened", "asks": "We used the page's own controls (never buy, submit or sign in) and checked each view.",
                      "status": "pass", "summary": f"{sum(len(e.get('states') or [1]) for e in ex)} views checked on {len(ex)} page(s)", "checks": rows})
    rows = [{"title": A11Y_COPY.get(r, (0, i.get("title") or r))[1], "status": A11Y_SEV_STATUS.get(i["severity"], "warn"),
             "detail": f"{i['severity']}: {i['count']} element(s) on {len(i['pages'])} page(s)"} for r, i in issues.items()]
    st = (_status_of(rows) if rows else "pass") if read else "skip"
    steps.append({"title": "Result: every issue found", "asks": "All problems from the steps above, most serious first.",
                  "status": st, "summary": f"{len(rows)} issue type(s)" if rows else ("No issues found by the automated checks" if read else "Not checked: no page could be read"),
                  "checks": rows})
    steps.append({"title": "A person's check (manual checklist)", "asks": "Screen reader, zoom to 400% and real tasks: no tool can do these.",
                  "status": "owner", "summary": "Not done yet: part of the fix sprint", "checks": []})
    return steps



# --- shared -----------------------------------------------------------------------------------------------------
def _sentence(parts):
    parts = [p for p in parts if p]
    if not parts:
        return ""
    return parts[0] if len(parts) == 1 else ", ".join(parts[:-1]) + " and " + parts[-1]


RISK_KINDS = ("security", "legal", "safety")
RISK_LABEL = {"security": "Security risk", "legal": "Legal risk", "safety": "Safety risk"}
A11Y_RISK = ("This fails the accessibility standard (WCAG 2.2 AA), so some visitors can't use this part of your site. Laws in many "
             "places, such as the ADA in the United States, are enforced against failures like this. This is not legal advice.")


def risk_of(key, item):
    """What ignoring this item exposes the owner to, or None: {"kind", "label", "warning"}. Shown on the card, and the
    owner must confirm it before an Ignore counts. Only scored problems in the top two tiers carry one; a design
    choice or good practice never does. `safety` is for audits that find a danger to people (none yet)."""
    if item.get("risk"):   # an audit may set its own
        k = item["risk"].get("kind")
        return dict(item["risk"], label=RISK_LABEL[k]) if k in RISK_KINDS else None
    if not item.get("points") or item.get("tier") not in ("first", "should"):
        return None
    if key == "sec":
        return {"kind": "security", "label": RISK_LABEL["security"],
                "warning": "If you ignore this, the gap stays open. " + (item.get("why") or "").strip()}
    if key == "a11y":
        return {"kind": "legal", "label": RISK_LABEL["legal"], "warning": A11Y_RISK}
    return None


def impact_of(score, item):
    """The score now, with this one fix, and the points it is worth. None when the item isn't scored."""
    if score is None or not item.get("points"):
        return None
    return {"now": score, "fixed": min(100, score + item["points"]), "points": item["points"]}


def _product(key, name, score, items, good, checked, site, date, incomplete=None):
    order = {"first": 0, "should": 1, "nice": 2}
    items.sort(key=lambda i: (order[i["tier"]], -i["points"]))
    for i in items:
        i["risk"] = risk_of(key, i)
        i["impact"] = impact_of(score, i)
    if score is None:   # a check didn't run (ZAB-195): say why and what to do, never show a score
        inc = incomplete or {"why": "Part of the audit didn't run.", "fix": "Run the audit again."}
        return {"key": key, "name": name, "score": None, "band": "Incomplete",
                "headline": "Incomplete: no score yet.", "why": f"{inc['why']} What to do: {inc['fix']}",
                "gain": None, "good": good, "checked": checked, "items": items, "site": site, "date": date, "incomplete": inc}
    first = [i for i in items if i["tier"] == "first"]
    after_first = min(100, score + sum(i["points"] for i in first))
    total = min(100, score + sum(i["points"] for i in items))
    losers = [i["lose"] for i in items if i.get("lose") and i["points"]][:3]   # items are already in importance order
    why = ((f"Working well: {_sentence(good[:3])}. " if good else "") +
           (f"You lose points because {_sentence(losers)}." if losers else "Nothing scored is open."))
    n = len(first)
    word = ["No", "One", "Two", "Three", "Four", "Five", "Six", "Seven", "Eight", "Nine"][n] if n < 10 else str(n)
    head = (f"{band(score)} shape. " + (f"{'One change matters' if n == 1 else f'{word} changes matter'} most." if n else
                                         "Nothing urgent; a few things are worth doing."))
    return {"key": key, "name": name, "score": score, "band": band(score), "headline": head, "why": why,
            "gain": {"first": after_first, "all": total} if items else None, "good": good, "checked": checked,
            "items": items, "site": site, "date": date}


def build(site, plan, img, sec=None, a11y=None, ui=None, ux=None, asset=None):
    """sec: {"audit", "facts"}; a11y: the accessibility audit.json; ui, ux: their audit.json; img: plan preview file
    name -> page image path; asset: a file in the capture -> a path the page can load."""
    acts = (plan or {}).get("actions", [])
    asset = asset or (lambda rel: "")
    products = []
    if ui:
        products.append(measured_product("ui", "User interface", ui, asset))
    if ux:
        products.append(measured_product("ux", "User experience", ux, asset))
    if sec:
        products.append(security_product(sec["audit"], sec.get("facts") or {}, acts))
    if a11y:
        products.append(a11y_product(a11y, acts, img, site))
    date = (sec or {}).get("audit", {}).get("date", "") or (ui or {}).get("date", "") or (ux or {}).get("date", "")
    return {"site": site, "plan": (plan or {}).get("plan_id", ""), "date": date, "products": products}


def render(data):
    with open(TEMPLATE, encoding="utf-8") as f:
        page = f.read()
    blob = json.dumps(data, ensure_ascii=False).replace("</", "<\\/").replace("<!--", "<\\!--")
    # the site name goes in first, so "{{SITE}}" inside audit text (in the data block) is left as written
    return page.replace("{{SITE}}", re.sub(r"[<>&\"']", "", data["site"])).replace("/*REVIEW_DATA*/null", blob)


def write(out_dir, site, plan, preview_dir, sec=None, a11y=None, ui=None, ux=None):
    os.makedirs(os.path.join(out_dir, "img"), exist_ok=True)
    copied = {}

    def asset_from(folder):
        """Copy a screenshot or clip out of a capture folder into the page's own folder, once."""
        root = os.path.realpath(folder)

        def asset(rel):
            src = os.path.realpath(os.path.join(root, rel or ""))
            if not rel or os.path.commonpath([src, root]) != root or not os.path.isfile(src):
                return ""
            if src not in copied:
                dest = re.sub(r"[^A-Za-z0-9._-]+", "-", os.path.relpath(src, root))
                shutil.copyfile(src, os.path.join(out_dir, "img", dest))
                copied[src] = f"img/{dest}"
            return copied[src]
        return asset

    def img(name):
        src = os.path.join(preview_dir or "", os.path.basename(name))
        if not preview_dir or not os.path.exists(src):
            return ""
        if name not in copied:
            dest = os.path.splitext(os.path.basename(name))[0] + os.path.splitext(name)[1]
            shutil.copyfile(src, os.path.join(out_dir, "img", dest))
            copied[name] = f"img/{dest}"
        return copied[name]

    cap = (ui or ux or {}).get("capture")
    data = build(site, plan, img, sec, a11y, ui, ux, asset_from(cap) if cap else None)
    with open(os.path.join(out_dir, "index.html"), "w", encoding="utf-8") as f:
        f.write(render(data))
    return data


def decide(plan, decisions):
    """Write the owner's choices into the plan. Returns {status: count}. Decisions made on the review page of another
    plan (an earlier audit, where the same ids can mean other elements) are refused."""
    if not isinstance(decisions, dict):
        raise ValueError("the decisions file isn't the JSON the review page gives")
    if plan.get("plan_id") and decisions.get("plan") != plan["plan_id"]:
        raise ValueError(f"these decisions are for plan {decisions.get('plan') or '(none)'}, not {plan['plan_id']}: "
                         "make the review page again from this plan and decide there")
    by_id = {a["id"]: a for a in plan.get("actions", [])}
    # "fix" and "ignore" are the page's words; "accept" and "reject" are the same choices from pages made before
    status = {"fix": "approved", "accept": "approved", "ignore": "rejected", "reject": "rejected", "redesign": "redesign"}
    counts = {}
    for item_id, d in (decisions.get("decisions") or {}).items():
        if not isinstance(d, dict):
            continue
        v = d.get("v")
        if v not in status or not isinstance(d.get("actions"), list):
            continue
        risk = d.get("risk") if d.get("risk") in RISK_KINDS else None
        if status[v] == "rejected" and risk and d.get("ack") is not True:
            # an Ignore of a security, legal or safety item counts only once the owner has confirmed the warning
            counts["ignore_not_confirmed"] = counts.get("ignore_not_confirmed", 0) + 1
            continue
        for aid in d["actions"]:
            a = by_id.get(aid)
            if not a or a["status"] in ("applied",):
                continue
            a["status"] = status[v]
            if status[v] == "rejected" and risk:
                a["owner_ignored_risk"] = risk   # on record: the owner saw the warning and chose to leave it
            else:
                a.pop("owner_ignored_risk", None)
            note = " ".join(x for x in (d.get("alt") or "", d.get("note") or "") if x).strip()
            if note:
                a["owner_note"] = note[:1000]
            elif "owner_note" in a:
                del a["owner_note"]
            counts[a["status"]] = counts.get(a["status"], 0) + 1
    return counts
