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
import re

MARK_OPEN = "<!-- zs-aeo: added by ZeroSum (tools/aeo-fix) -->"
MARK_CLOSE = "<!-- /zs-aeo -->"
OURS = re.compile(r"\r?\n?" + re.escape(MARK_OPEN) + r".*?" + re.escape(MARK_CLOSE), re.S)
OUR_SCRIPT = re.compile(r"<script\b[^>]*\bdata-zs-aeo\b[^>]*>.*?</script\s*>", re.S | re.I)


def strip_ours(src):
    """The page without what an earlier run of ours added: the marked block, and our JSON-LD script where a
    platform dropped the comment markers. The crawl reads a page this way, so a rebuild still sees what the
    client's own page is missing. Known limit: tags pasted into a Wix per-page field carry no mark."""
    return OUR_SCRIPT.sub("", OURS.sub("", src))


JSON_STRING = re.compile(r'"(?:[^"\\]|\\.)*"')
UNSAFE = {"<": "\\u003c", ">": "\\u003e", "&": "\\u0026", "{": "\\u007b", "}": "\\u007d"}


def safe_json(obj, **kw):
    """JSON whose strings carry no <, >, & or braces: client text can never close or confuse the script tag
    (HTML) or open a Liquid tag (Shopify). Structural braces are untouched; the parsed value is identical."""
    text = json.dumps(obj, ensure_ascii=False, **kw)
    return JSON_STRING.sub(lambda m: "".join(UNSAFE.get(c, c) for c in m.group(0)), text)


def ld_script(nodes):
    if not nodes:
        return ""
    text = safe_json({"@context": "https://schema.org", "@graph": nodes}, separators=(",", ":"))
    return f'<script type="application/ld+json" data-zs-aeo>{text}</script>'


def attr(v):
    return html.escape(str(v), quote=True).replace("{", "&#123;").replace("}", "&#125;")


def tag_html(t):
    attrs = " ".join(f'{k}="{attr(v)}"' for k, v in t.items() if k != "tag")
    return f"<{t['tag']} {attrs}/>"


def head_block(nodes, tags, extra=()):
    lines = [tag_html(t) for t in tags] + list(extra)
    s = ld_script(nodes)
    if s:
        lines.append(s)
    if not lines:
        return ""
    return MARK_OPEN + "\n" + "\n".join(lines) + "\n" + MARK_CLOSE
