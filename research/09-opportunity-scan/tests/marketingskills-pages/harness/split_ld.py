#!/usr/bin/env python3
"""split_ld.py <in.html> <out.html>: turn one @graph JSON-LD block into separate top-level blocks
(aeo.js 0.0.16 does not read @graph and wants @type Organization exactly)."""
import re, json, sys
src, dst = sys.argv[1], sys.argv[2]
t = open(src).read()
pat = re.compile(r'<script type="application/ld\+json">([\s\S]*?)</script>')
def repl(m):
    d = json.loads(m.group(1))
    items = d.get("@graph", [d])
    out = []
    for it in items:
        it = {"@context": "https://schema.org", **it}
        out.append('<script type="application/ld+json">\n' + json.dumps(it, indent=2, ensure_ascii=False) + '\n</script>')
    return "\n".join(out)
t = pat.sub(repl, t)
open(dst, "w").write(t)
