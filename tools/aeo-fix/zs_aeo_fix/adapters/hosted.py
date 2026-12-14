"""Hosted builders (Wix, Squarespace) and Shopify: a runbook of exact steps, with the exact text to paste.

The client does none of it. They invite ZeroSum's account once (ACCESS below); our browser agent, signed in as
ZeroSum, carries out each step in the platform's dashboard and `verify` checks the live site afterwards. Steps a
platform cannot do are listed under `not_possible`, so the client report never claims them.

Platform facts were checked on 2026-11-25 from public docs and guides; the ones marked "confirm" are to be
checked on the first client of that platform and then fixed here.
"""
import json
import os
import re

from . import MARK_CLOSE, MARK_OPEN, head_block, safe_json

ACCESS = {
    "wix": "Client: Settings > Roles & Permissions > Invite people > ZeroSum's email, role Website Manager "
           "(Admin (Co-owner) if Custom Code turns out to be locked for that role: confirm).",
    "squarespace": "Client: Settings > Permissions & ownership > Invite contributor > ZeroSum's email, role "
                   "Administrator (only administrators can use code injection). Code injection needs a paid plan "
                   "(Core or above: confirm).",
    "shopify": "ZeroSum sends a collaborator request from our Shopify Partner account; the client approves it in "
               "Settings > Users > Collaborators. Permissions: Themes, Pages, Online Store preferences. No password is shared.",
}


def _block(bundle, page=None, site=True):
    nodes = (bundle["site_jsonld"] if site else []) + (page["jsonld"] if page else [])
    tags = page["head_tags"] if page else []
    return head_block(nodes, tags)


def _bare_jsonld(nodes):
    """Wix's per-page Structured Data field takes the JSON itself, without the script tag."""
    return safe_json({"@context": "https://schema.org", "@graph": nodes}, indent=1)


def wix(bundle):
    steps = [{"where": "Wix dashboard", "do": "Confirm ZeroSum's invite is accepted and the role is right.", "access": ACCESS["wix"]},
             {"where": "Marketing & SEO > SEO > AI crawler setting (Wix: 'Blocking AI crawlers from your site')",
              "do": "Make sure no AI crawler is blocked (ZeroSum default: allow all known AI crawlers). Note what was set before."}]
    site = _block(bundle)
    if site:
        steps.append({"where": "Settings > Custom Code > + Add Custom Code",
                      "do": "Paste the code. Name: 'ZeroSum AEO: site'. Add code to pages: All pages, load once. Place code in: Head.",
                      "paste": site})
    for pg in bundle["pages"]:
        if pg["jsonld"]:
            steps.append({"where": f"Pages > {pg['path']} > SEO basics > Advanced SEO > Structured data markup > Add new markup",
                          "do": "Paste the markup and save.", "paste": _bare_jsonld(pg["jsonld"]), "page": pg["url"]})
        if pg["head_tags"]:
            steps.append({"where": f"Pages > {pg['path']} > SEO basics > Advanced SEO > Additional tags",
                          "do": "Add each tag (Wix usually sets canonical and og: itself; skip any it already shows).",
                          "paste": head_block([], pg["head_tags"]), "page": pg["url"]})
    if "robots.txt" in bundle["files"]:
        sitemap = next(l for l in bundle["files"]["robots.txt"].splitlines() if l.lower().startswith("sitemap:"))
        steps.append({"where": "Marketing & SEO > SEO > SEO Tools > Robots.txt Editor",
                      "do": "Keep every rule the client has. If there is no Sitemap line, add this one at the end. "
                            "Blocked AI crawlers are handled in the AI crawler setting above, not here.",
                      "paste": sitemap + "\n"})
    steps.append({"where": "Marketing & SEO > SEO settings", "do": "Look for an llms.txt setting (confirm). If there is one, paste the text.",
                  "paste": bundle["files"]["llms.txt"]})
    not_possible = ["Markdown twins: Wix cannot serve extra files.",
                    "Sitemap: Wix writes its own sitemap with lastmod; nothing to do.",
                    "Feed: only from a Wix Blog (it has RSS built in); custom feeds cannot be served."]
    return steps, not_possible


def squarespace(bundle):
    steps = [{"where": "Squarespace", "do": "Confirm ZeroSum's invite is accepted with the Administrator role.",
              "access": ACCESS["squarespace"]},
             {"where": "Settings > Crawlers",
              "do": "Untick 'Block known artificial intelligence crawlers' and 'Block search engine crawlers' "
                    "(ZeroSum default: allow all known AI crawlers). Note what was set before."}]
    site = _block(bundle)
    if site:
        steps.append({"where": "Settings > Developer tools > Code injection > Header",
                      "do": "Append the code below what is already there (do not delete the client's code). Save.",
                      "paste": site})
    for pg in bundle["pages"]:
        block = _block(bundle, pg, site=False)
        if block:
            steps.append({"where": f"Pages > {pg['path']} > gear > Advanced > Page header code injection",
                          "do": "Append the code and save.", "paste": block, "page": pg["url"]})
    steps.append({"where": "SEO panel > SEO settings > LLMS.txt (version 7.1 sites; added July 2026: confirm)",
                  "do": "Turn it on and paste the text. On 7.0 sites skip this step.", "paste": bundle["files"]["llms.txt"]})
    not_possible = ["robots.txt: Squarespace writes it and does not allow edits.",
                    "Markdown twins: Squarespace cannot serve extra files.",
                    "Sitemap: Squarespace writes its own sitemap with lastmod; nothing to do.",
                    "Feed: only from a blog collection (RSS built in); custom feeds cannot be served."]
    return steps, not_possible


def shopify_files(bundle):
    """snippets/zs-aeo.liquid: our block per page path, plus the site block on every page.

    Blocks carry no Liquid: safe_json and the tag escaping turn every brace in client text into an escape. Paths
    are matched without a trailing slash; a path with a quote cannot be written as a Liquid string and is left
    out. Stores with locale prefixes (/fr/...) match only the primary language for now."""
    parts = ["{%- comment -%} Added by ZeroSum (tools/aeo-fix). Rebuilt from the fix bundle; do not edit by hand. {%- endcomment -%}",
             "{%- assign zs_path = request.path -%}",
             "{%- assign zs_last = zs_path | slice: -1 -%}",
             "{%- if zs_path.size > 1 and zs_last == '/' -%}{%- assign zs_path = zs_path | remove_last: '/' -%}{%- endif -%}",
             "{%- case zs_path -%}"]
    for pg in bundle["pages"]:
        block = _block(bundle, pg, site=False)
        path = pg["path"] if pg["path"] == "/" else pg["path"].rstrip("/")
        if block and not re.search(r"[\"'{}%]", path):
            parts += [f'{{%- when "{path}" -%}}', block]
    parts.append("{%- endcase -%}")
    site = _block(bundle)
    if site:
        parts.append(site)
    return {"snippets/zs-aeo.liquid": "\n".join(parts) + "\n"}


def shopify(bundle):
    steps = [
        {"where": "Shopify", "do": "Confirm the collaborator request is approved.", "access": ACCESS["shopify"]},
        {"where": "Online Store > Themes > live theme > ... > Duplicate", "do": "Work on the copy, never the live theme."},
        {"where": "Theme copy: templates/robots.txt.liquid (if it exists)",
         "do": "Remove any Disallow lines aimed at AI crawlers (ZeroSum default: allow all known AI crawlers). "
               "Then check the live robots.txt: the audit's bots check names any bot still blocked."},
        {"where": "Shopify CLI", "do": "Pull the copy, add snippets/zs-aeo.liquid from this bundle, and add "
               "{% render 'zs-aeo' %} just before </head> in layout/theme.liquid. Push only those two files: "
               "shopify theme push --theme <copy id> --only snippets/zs-aeo.liquid --only layout/theme.liquid"},
        {"where": "Theme preview", "do": "Run verify against the preview link; then the client (or we, with their OK) publishes the copy."},
        {"where": "Online Store > Preferences or an llms.txt app (confirm)",
         "do": "Publish llms.txt. Shopify's own support for it is new: confirm the method on the first store.",
         "paste": bundle["files"]["llms.txt"]},
    ]
    not_possible = ["Markdown twins: need an app proxy (later: our Shopify app).",
                    "Sitemap: Shopify writes its own; nothing to do.",
                    "Feed: Shopify blogs have Atom feeds built in; link the blog."]
    return steps, not_possible


PLATFORMS = {"wix": wix, "squarespace": squarespace, "shopify": shopify}


def runbook(bundle, platform):
    steps, not_possible = PLATFORMS[platform](bundle)
    return {"platform": platform, "site": bundle["site"], "steps": [dict(n=i + 1, **s) for i, s in enumerate(steps)],
            "not_possible": not_possible, "then": "python3 -m zs_aeo_fix verify --bundle <dir>"}


def runbook_md(rb):
    out = [f"# {rb['platform'].title()} runbook: {rb['site']}", "",
           "The browser agent does every step, signed in as ZeroSum. The client only accepts the invite.", ""]
    for s in rb["steps"]:
        out += [f"## {s['n']}. {s['where']}", "", s["do"], ""]
        if s.get("access"):
            out += [f"Access: {s['access']}", ""]
        if s.get("paste"):
            out += ["```", s["paste"].rstrip(), "```", ""]
    out += ["## Not possible on this platform", ""] + [f"- {x}" for x in rb["not_possible"]] + ["", f"Then: `{rb['then']}`", ""]
    return "\n".join(out)


def write(rb, out_dir, files=None):
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, f"runbook-{rb['platform']}.json"), "w") as f:
        json.dump(rb, f, indent=1, ensure_ascii=False)
    with open(os.path.join(out_dir, f"runbook-{rb['platform']}.md"), "w") as f:
        f.write(runbook_md(rb))
    for rel, text in (files or {}).items():
        p = os.path.join(out_dir, rb["platform"], rel)
        os.makedirs(os.path.dirname(p), exist_ok=True)
        with open(p, "w") as f:
            f.write(text)


__all__ = ["ACCESS", "runbook", "runbook_md", "shopify_files", "write", "MARK_OPEN", "MARK_CLOSE"]
