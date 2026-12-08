"""Accessibility report, manual checklist and fix kit (markdown).

Rules from our HTML checks and from Lighthouse (axe-core) map to one plain fix each. We never call a site "ADA
compliant": automated checks find part of the problems, and the manual pass covers what they can't.
"""
SEV = {"critical": 0, "serious": 1, "moderate": 2, "minor": 3}
# rule -> (who it affects, the fix, platform note). Lighthouse ids and our own ids share this table.
FIX = {
    "img-alt": ("blind people using screen readers", "Give every meaningful image a short alt text that says what it shows or does; use alt=\"\" for decoration.", "Shopify, Squarespace, Wix and WordPress all have an alt-text field on each image."),
    "image-alt": ("blind people using screen readers", "Same as img-alt: alt text on every meaningful image.", ""),
    "input-image-alt": ("screen-reader users", "Image buttons need alt text that says what the button does.", ""),
    "form-label": ("screen-reader and voice-control users", "Give every field a visible <label> tied to it (for/id). A placeholder is not a label.", "Form builders (Squarespace, Wix, Shopify contact form) have a label setting per field; turn labels on."),
    "label": ("screen-reader and voice-control users", "Every form field needs a label.", ""),
    "select-name": ("screen-reader users", "Every dropdown needs a label.", ""),
    "control-name": ("screen-reader users", "Every link and button needs a name: visible text, or aria-label on icon-only ones (\"Open menu\", \"Instagram\").", "Icon buttons in themes (cart, menu, social) are the usual cause; most themes have a label setting, otherwise a small theme edit."),
    "link-name": ("screen-reader users", "Every link needs text or an aria-label.", ""),
    "button-name": ("screen-reader users", "Every button needs text or an aria-label.", ""),
    "html-lang": ("screen readers (wrong pronunciation)", "Set the page language: <html lang=\"en\">.", "A site-wide language setting on most platforms."),
    "html-has-lang": ("screen readers", "Set <html lang=\"en\">.", ""),
    "page-title": ("everyone using tabs, screen readers", "Give every page a unique, descriptive <title>.", ""),
    "document-title": ("screen readers", "Give every page a <title>.", ""),
    "h1": ("screen-reader users who jump by heading", "One <h1> per page naming what the page is about.", ""),
    "heading-order": ("screen-reader users who jump by heading", "Don't skip heading levels (h2 then h4); use headings for structure, not for size.", "Change the text style instead of the heading level when you only want bigger text."),
    "empty-heading": ("screen-reader users", "Remove empty headings or give them text.", ""),
    "zoom-blocked": ("people with low vision", "Let people zoom: remove user-scalable=no and maximum-scale from the viewport tag.", "A theme file edit (theme.liquid, header code injection)."),
    "meta-viewport": ("people with low vision", "Allow zoom in the viewport tag.", ""),
    "iframe-title": ("screen-reader users", "Give every embedded frame (map, video, booking widget) a title.", ""),
    "frame-title": ("screen-reader users", "Give every iframe a title.", ""),
    "autoplay": ("screen-reader users, people with attention or anxiety conditions", "Don't autoplay sound; if video autoplays, mute it and give a pause control.", ""),
    "tabindex": ("keyboard users", "Remove tabindex values above 0; let the page order set the tab order.", ""),
    "duplicate-id": ("assistive technology", "Make every id unique on the page.", ""),
    "duplicate-id-aria": ("assistive technology", "ids that labels point to must be unique.", ""),
    "skip-link": ("keyboard users", "Add a \"Skip to content\" link as the first link, visible when focused.", "Many themes have one built in; check it works."),
    "bypass": ("keyboard users", "Add a skip link or proper landmarks.", ""),
    "vague-link": ("screen-reader users who list links", "Say where a link goes (\"See our pricing\"), not \"click here\" or \"read more\".", ""),
    "color-contrast": ("people with low vision or colour blindness", "Text needs a contrast ratio of at least 4.5:1 (3:1 for large text) against its background.", "Usually a brand-colour choice in the theme's colour settings: darken the text or lighten the background."),
    "link-in-text-block": ("people with colour blindness", "Links inside text need more than colour to stand out: underline them.", ""),
    "list": ("screen-reader users", "Lists must contain only list items.", ""),
    "listitem": ("screen-reader users", "List items must sit inside a list.", ""),
    "target-size": ("people with motor impairments, phone users", "Make tap targets at least 24×24 px, with space between them.", ""),
    "landmark-one-main": ("screen-reader users", "Wrap the main content in <main>.", ""),
    "region": ("screen-reader users", "Put all content inside landmarks (header, nav, main, footer).", ""),
    "aria-allowed-attr": ("screen-reader users", "Remove ARIA attributes the element's role doesn't allow.", ""),
    "aria-hidden-focus": ("keyboard and screen-reader users", "Hidden content must not be focusable.", ""),
    "label-content-name-mismatch": ("voice-control users (they say what they see)", "The accessible name must start with the visible text: if a button shows \"Till Death, $95\", its aria-label can't say something else.", "Usually an aria-label set in the theme code; make it repeat the visible text, or remove it."),
    "broken-link": ("everyone", "Fix or remove links to pages that don't exist.", ""),
    "video-caption": ("deaf and hard-of-hearing people", "Add captions to every video with speech.", "YouTube and Vimeo captions count; auto-captions need a human check."),
}
WCAG = {"color-contrast": "1.4.3", "label-content-name-mismatch": "2.5.3", "image-alt": "1.1.1", "input-image-alt": "1.1.1",
        "link-name": "2.4.4, 4.1.2", "button-name": "4.1.2", "label": "1.3.1, 4.1.2", "select-name": "4.1.2",
        "html-has-lang": "3.1.1", "html-lang-valid": "3.1.1", "document-title": "2.4.2", "heading-order": "1.3.1",
        "meta-viewport": "1.4.4", "frame-title": "4.1.2", "bypass": "2.4.1", "list": "1.3.1", "listitem": "1.3.1",
        "target-size": "2.5.8", "link-in-text-block": "1.4.1", "video-caption": "1.2.2", "aria-hidden-focus": "4.1.2",
        "duplicate-id-aria": "4.1.2", "aria-allowed-attr": "4.1.2", "aria-required-attr": "4.1.2", "tabindex": "2.4.3"}
GENERIC = ("", "See the rule's explanation in the Lighthouse report and fix each listed element.", "")

CHECKLIST = [
    ("Keyboard", [
        "Tab through each page from the top: every link, button and field is reached, in a sensible order.",
        "You can always see where the focus is (an outline or highlight).",
        "Menus, pop-ups, carousels and the cart open, work and close with the keyboard alone (Enter, Space, Esc, arrows).",
        "Nothing traps the focus (you can always Tab or Esc out).",
        "The booking or checkout flow can be finished with the keyboard alone."]),
    ("Screen reader (VoiceOver: Cmd+F5 on a Mac; on iPhone, Settings → Accessibility)", [
        "The page title and the h1 are read first and make sense.",
        "The headings list (VO+U → Headings) reads like an outline of the page.",
        "Images are described usefully, decorative ones are skipped.",
        "Form fields announce their label; errors are announced and say how to fix them.",
        "Buttons and links say what they do (no \"button\", \"link\", \"click here\" alone)."]),
    ("Zoom and small screens", [
        "At 200% browser zoom, nothing is cut off or overlaps, and no sideways scrolling is needed for text.",
        "On a 320 px wide screen (a small phone), everything still works.",
        "Text spacing can be increased without text disappearing."]),
    ("Colour, motion and media", [
        "No information is given by colour alone (required fields, errors, links).",
        "Brand colours pass contrast (check with a contrast checker on the theme colours).",
        "Videos with speech have captions; audio has a transcript.",
        "Nothing flashes more than three times a second; moving content can be paused."]),
]


TITLES = {"html-lang": "Page language not set", "page-title": "Page has no title", "img-alt": "Images without alt text",
          "form-label": "Form fields without labels", "control-name": "Links or buttons with no name",
          "h1": "Missing or repeated main heading (h1)", "heading-order": "Heading levels skipped",
          "empty-heading": "Empty headings", "zoom-blocked": "Zoom is blocked", "iframe-title": "Embedded frames without titles",
          "autoplay": "Sound plays automatically", "tabindex": "Custom tab order (tabindex above 0)",
          "duplicate-id": "Repeated element ids", "skip-link": "No skip-to-content link", "vague-link": "Vague link text"}
WEIGHT = {"critical": 12, "serious": 8, "moderate": 4, "minor": 1}


def esc(text, n=140):
    """Text from an audited page, made safe for markdown: no backticks, pipes, angle brackets or link brackets."""
    t = " ".join(str(text or "").split())[:n]
    return t.replace("`", "'").replace("|", "/").replace("<", "‹").replace(">", "›").replace("[", "(").replace("]", ")")


def merge(pages):
    """One row per rule across pages: {rule, severity, wcag, title, pages: [url], count, examples}."""
    rows = {}
    for p in pages:
        if p.get("error"):
            continue
        for i in p.get("static", []):
            r = rows.setdefault(i["rule"], {"rule": i["rule"], "severity": i["severity"], "wcag": i["wcag"], "title": TITLES.get(i["rule"], ""),
                                            "pages": [], "count": 0, "examples": [], "source": "page check"})
            r["pages"].append(p["url"])
            r["count"] += i["count"]
            r["examples"] += [e for e in i["examples"] if e not in r["examples"]][: 5 - len(r["examples"])]
        for f in (p.get("lighthouse") or {}).get("fails", []):
            r = rows.setdefault(f["rule"], {"rule": f["rule"], "severity": "serious", "wcag": WCAG.get(f["rule"], ""), "title": f["title"],
                                            "pages": [], "count": 0, "examples": [], "source": "axe-core (Lighthouse)"})
            if p["url"] not in r["pages"]:
                r["pages"].append(p["url"])
            r["count"] += f["count"]
            r["examples"] += [e for e in f["examples"] if e and e not in r["examples"]][: 5 - len(r["examples"])]
    return sorted(rows.values(), key=lambda r: (SEV.get(r["severity"], 9), -len(r["pages"]), r["rule"]))


def incomplete_reason(pages, checked):
    """Why there is no score, and what to do about it, in plain words."""
    if not checked:
        errs = "; ".join(f"{p['url']}: {p.get('error')}" for p in pages[:3]) or "no pages"
        return {"why": f"No page could be read ({errs}).",
                "fix": "Open the site in a browser. If the pages load there, the host may be blocking automated checks: "
                       "run the audit again later, and if it keeps happening, allow our checker in the host's bot settings."}
    errs = [p["lighthouse"]["error"] for p in checked if (p.get("lighthouse") or {}).get("error")]
    tries = max([(p.get("lighthouse") or {}).get("attempts") or 1 for p in checked])
    why = (f"The automated browser checks (colour contrast, names, ARIA) failed on every page, "
           f"{'once' if tries == 1 else f'{tries} tries'} each: {errs[0] if errs else 'unknown error'}.")
    if any("npx" in e for e in errs):
        fix = "Our side: Node.js isn't installed on the machine that ran the audit. Install it and run the audit again."
    elif any("longer than" in e for e in errs):
        fix = ("The pages took too long to load in the test browser. Check the site isn't unusually slow (big images or "
               "videos, many scripts), then run the audit again; if it loads quickly in a normal browser, the host may "
               "be slowing automated visits.")
    elif any("blocked address" in e for e in errs):
        fix = "The site's address points at a private network, so it can't be tested from outside. Check the DNS settings."
    else:
        fix = ("The test browser couldn't finish loading the pages. Run the audit again; if it fails again, check the "
               "site loads in a normal browser, and tell us so we can look at the browser log.")
    return {"why": why, "fix": fix}


def summary(result):
    """result: scan() output ({"pages", "hidden", "broken"}) or a bare list of pages (older saves)."""
    if isinstance(result, list):
        result = {"pages": result, "hidden": [], "broken": []}
    pages = result["pages"]
    scores = [p["lighthouse"]["score"] for p in pages if (p.get("lighthouse") or {}).get("score") is not None]
    rows = merge(pages)
    broken = result.get("broken", [])
    if broken:
        rows.append({"rule": "broken-link", "severity": "moderate", "wcag": "2.4.4", "title": "Linked pages that don't exist",
                     "pages": [b["url"] for b in broken], "count": len(broken), "examples": [b["url"] for b in broken[:5]],
                     "source": "page check"})
    checked = [p for p in pages if not p.get("error")]
    ran_lh = [p for p in checked if "lighthouse" in p]
    # no score from checks that didn't run: no page read, or Lighthouse (contrast, names, ARIA) failed on every page
    complete = bool(checked) and (not ran_lh or any(not p["lighthouse"].get("error") for p in ran_lh))
    score = max(0, 100 - sum(WEIGHT.get(r["severity"], 0) for r in rows)) if complete else None
    lh_failed = [p for p in ran_lh if p["lighthouse"].get("error")]
    return {"score": score, "complete": complete, "partial": bool(complete and lh_failed),
            "lighthouse_ran": len(ran_lh) - len(lh_failed), "lighthouse_tried": len(ran_lh), "incomplete": None if complete else incomplete_reason(pages, checked), "pages": [p["url"] for p in pages if not p.get("error")],
            "lighthouse_avg": round(sum(scores) / len(scores)) if scores else None,
            "lighthouse_min": min(scores) if scores else None, "issues": rows,
            "hidden": result.get("hidden", []),
            "by_severity": {k: sum(1 for r in rows if r["severity"] == k) for k in SEV},
            "errors": [f"{p['url']}: {p['error']}" for p in pages if p.get("error")] +
                      [f"{p['url']}: {p['lighthouse']['error']}" for p in pages if (p.get("lighthouse") or {}).get("error")]}


def report(s, site, day):
    out = [f"# Accessibility audit: {esc(site)}", "",
           f"Checked {day} against WCAG 2.2 level AA. Automated checks (axe-core rules through Lighthouse, plus our page "
           "checks) find part of the problems; the manual checklist below covers the rest. This is not a legal "
           "certification and does not make a site \"ADA compliant\".", "",
           (f"**Score: {s['score']}/100** on {len(s['pages'])} public page(s)" if s.get("score") is not None else
            "**Incomplete: no score.** " + esc(s["incomplete"]["why"], 400))
           + (f" · Lighthouse accessibility {s['lighthouse_avg']} average, lowest {s['lighthouse_min']}" if s["lighthouse_avg"] is not None else ""), ""]
    if s.get("score") is None:
        out += ["**What to do:** " + s["incomplete"]["fix"], ""]
    if s.get("partial"):
        out += [f"**Partly checked:** the browser checks ran on {s['lighthouse_ran']} of {s['lighthouse_tried']} pages; "
                "the rest are under Not checked. The score covers what ran.", ""]
    bs = s["by_severity"]
    out += [f"Issues: {bs['critical']} critical · {bs['serious']} serious · {bs['moderate']} moderate · {bs['minor']} minor "
            "(the score loses 12 / 8 / 4 / 1 per issue type)", "", "## Issues", ""]
    for n, r in enumerate(s["issues"], 1):
        ex = esc(r["examples"][0], 100) if r["examples"] else ""
        out.append(f"{n}. **{r['severity']}** · {esc(r['title'] or r['rule'], 120)}" + (f" (WCAG {r['wcag']})" if r["wcag"] else "")
                   + f" — {r['count']} element(s) on {len(r['pages'])} page(s)" + (f"; e.g. `{ex}`" if ex else ""))
    if not s["issues"]:
        out.append("No issues found by the automated checks. Do the manual checklist before calling the site accessible.")
    out += ["", "## Pages scored", ""] + [f"- {esc(u, 200)}" for u in s["pages"]]
    if s.get("hidden"):
        out += ["", "## Hidden or gated pages (intentional, not scored)", "",
                "These are linked or listed in the sitemap but aren't open to the public right now, so they can't be "
                "checked. Audit them when they go live.", ""]
        out += [f"- {esc(h['url'], 200)}: {esc(h['how'], 120)} ({h['found']})" for h in s["hidden"]]
    if s["errors"]:
        out += ["", "## Not checked", ""] + [f"- {esc(e, 200)}" for e in s["errors"]]
    out += ["", "## Manual checklist (a person does this; record pass / fail / notes)", ""]
    for name, items in CHECKLIST:
        out += [f"### {name}", ""] + [f"- [ ] {i}" for i in items] + [""]
    return "\n".join(out)


def fixkit(s, site, platform=""):
    out = [f"# Accessibility fix kit: {esc(site)}", "",
           "We make these changes on the site; the owner approves any visible copy (alt text, labels, link wording). "
           "No overlay widgets: they don't fix the site and don't protect against claims.", ""]
    for n, r in enumerate(s["issues"], 1):
        who, fix, note = FIX.get(r["rule"], GENERIC)
        out += [f"## {n}. {esc(r['title'] or r['rule'], 120)} ({r['severity']}{', WCAG ' + r['wcag'] if r['wcag'] else ''})", "",
                f"- **Fix:** {fix}"]
        if who:
            out.append(f"- **Who it affects:** {who}")
        if note:
            out.append(f"- **On the platform:** {note}")
        out.append(f"- **Where:** {len(r['pages'])} page(s), {r['count']} element(s): " + "; ".join(esc(u, 120) for u in r["pages"][:3]))
        out += [f"  - `{esc(e)}`" for e in r["examples"][:3]] + [""]
    out += ["## After the fixes", "",
            "- Rerun this audit, then do the manual checklist again.",
            "- Publish an accessibility statement: what standard you aim for (WCAG 2.2 AA), known gaps, and how to "
            "reach you if something doesn't work. Owner approves the wording.",
            "- Re-check monthly: every new page, product or theme update can add problems.", ""]
    return "\n".join(out)
