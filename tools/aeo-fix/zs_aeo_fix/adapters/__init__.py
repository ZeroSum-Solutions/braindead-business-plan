"""Platform adapters: turn a fix bundle into changes on one platform.

static      patch HTML files in a repo or export, write the site files (llms.txt, feed, sitemap, markdown twins)
shopify     theme files (a snippet plus one line in layout/theme.liquid) pushed with the Shopify CLI
wix         a runbook the browser agent carries out in the Wix dashboard, signed in as ZeroSum
squarespace a runbook the browser agent carries out in Squarespace, signed in as ZeroSum

The client never does the fixes. Their one step is to invite ZeroSum's account (access.py says which role on
each platform). Every adapter also reports what the platform cannot do, so the work order and the client report
stay honest.
"""
import html
import json

MARK_OPEN = "<!-- zs-aeo: added by ZeroSum (tools/aeo-fix) -->"
MARK_CLOSE = "<!-- /zs-aeo -->"


def ld_script(nodes):
    if not nodes:
        return ""
    text = json.dumps({"@context": "https://schema.org", "@graph": nodes}, ensure_ascii=False, separators=(",", ":"))
    text = text.replace("</", "<\\/")   # a JSON string can never close the script tag
    return f'<script type="application/ld+json" data-zs-aeo>{text}</script>'


def tag_html(t):
    attrs = " ".join(f'{k}="{html.escape(str(v), quote=True)}"' for k, v in t.items() if k != "tag")
    return f"<{t['tag']} {attrs}/>"


def head_block(nodes, tags, extra=()):
    lines = [tag_html(t) for t in tags] + list(extra)
    s = ld_script(nodes)
    if s:
        lines.append(s)
    if not lines:
        return ""
    return MARK_OPEN + "\n" + "\n".join(lines) + "\n" + MARK_CLOSE
