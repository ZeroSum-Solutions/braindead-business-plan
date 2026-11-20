"""The offline review index: `O/review.html` and `O/manifest.json`.

One page that lists every example output of acceptance-01 and the evidence behind the score, each by its relative path
and SHA-256, so a reviewer can open it with no network and no server. The page uses no script and no outside file.
`check` reads the page back and proves three things from the bytes: every link resolves to a file, every link's
SHA-256 equals the file's, and every manifest entry is linked.

Phase 1 runs before the checks and lists O only. Phase 2 runs after the score is written and adds the evidence files.
`score.json` is not linked (it holds this index's result); `manifest.json` carries `o_digest`, the digest of O.
"""
from __future__ import annotations

import html
import json
import os
import posixpath
import re
from html.parser import HTMLParser
from urllib.parse import quote, unquote, urlsplit
from pathlib import Path

from _lib.atomic import atomic_write_bytes, atomic_write_json
from _lib.hashing import sha256_bytes, sha256_file, sha256_json

ACCEPT = "acceptance-01"
SKIP_NAMES = {"review.html", "manifest.json", ".DS_Store"}
SKIP_DIRS = {"__pycache__"}
KINDS = {".mp4": "video", ".png": "image", ".jpg": "image", ".html": "page", ".md": "text", ".txt": "text", ".json": "data",
         ".jsonl": "data", ".vtt": "captions", ".eml": "email", ".jsonld": "data", ".xml": "data", ".fp": "data"}
GROUP_ORDER = ["day01", "product", "stills", "week", "calendar", "intel", "aeo", "email", "learning"]


def o_files(O: Path) -> list[Path]:
    out = []
    for dp, dn, fn in os.walk(O):
        dn[:] = sorted(d for d in dn if d not in SKIP_DIRS)
        for f in sorted(fn):
            if f in SKIP_NAMES and Path(dp) == O:
                continue
            if f == ".DS_Store":
                continue
            out.append(Path(dp) / f)
    return out


def a_files(root: Path, name: str = ACCEPT) -> list[Path]:
    A = root / "08-audit" / name
    out = []
    for name in ("scorecard.md", "astra-scorecard.md", "decisions.jsonl"):
        if (A / name).is_file():
            out.append(A / name)
    if (A / "checks").is_dir():
        out += sorted((A / "checks").glob("*.json"))
        out += sorted((A / "checks").glob("*.md"))          # I4-comparison.md: the code score against Astra, row by row
    for extra in (root / "08-audit" / "findings.jsonl",):
        if extra.is_file():
            out.append(extra)
    return out


def rel_to(O: Path, p: Path) -> str:
    """The path of p relative to O, without following symlinks inside O (a link is listed where it sits)."""
    return posixpath.relpath(Path(os.path.abspath(p)).as_posix(), Path(os.path.abspath(O)).as_posix())


def entry(O: Path, p: Path) -> dict:
    return {"path": rel_to(O, p), "sha256": sha256_file(p), "bytes": p.stat().st_size,
            "kind": KINDS.get(p.suffix.lower(), "file")}


def o_digest(entries: list[dict]) -> str:
    return sha256_json(sorted((e["path"], e["sha256"]) for e in entries))


def digest_of_outputs(root: Path) -> str:
    """The digest the Astra scorecard and the HG8 second pass compare: O without the index files."""
    O = Path(root) / "07-outputs" / ACCEPT
    return o_digest([entry(O, p) for p in o_files(O)])


def group(path: str) -> str:
    head = path.split("/", 1)[0]
    if head.startswith(".."):
        return "evidence"
    return head if "/" in path else "top level"


def _fmt(n: int) -> str:
    for u in ("B", "KB", "MB", "GB"):
        if n < 1024 or u == "GB":
            return f"{n:.0f} {u}" if u == "B" else f"{n:.1f} {u}"
        n /= 1024
    return f"{n} B"


CSS = """
:root{--canvas:#050505;--card:#0f0f0f;--edge:#191919;--rule:#282828;--muted:#7a7a7a;--support:#9b9b9b;--heading:#fafafa;--accent:#847dff;--ok:#9bd7b0;--bad:#ff8c8c;--wait:#f3c969}
@media (prefers-color-scheme:light){:root{--canvas:#fafafa;--card:#fff;--edge:#ececec;--rule:#d8d8d8;--muted:#6b6b6b;--support:#4a4a4a;--heading:#0a0a0a;--accent:#4f46e5;--ok:#1d6b3a;--bad:#a31515;--wait:#8a6100}}
*{box-sizing:border-box}html{-webkit-text-size-adjust:100%}
body{margin:0;background:var(--canvas);color:var(--support);font:15px/1.55 -apple-system,"Helvetica Neue",Arial,sans-serif}
main{max-width:1100px;margin:0 auto;padding:40px 16px 96px}
h1{font:300 clamp(34px,6vw,56px)/1.05 "Cormorant Garamond",Georgia,serif;color:var(--heading);margin:0 0 8px;letter-spacing:-.01em}
h2{font:400 22px/1.2 "Cormorant Garamond",Georgia,serif;color:var(--heading);margin:44px 0 12px}
p{margin:6px 0}.lede{max-width:70ch}
.tiles{display:grid;grid-template-columns:repeat(auto-fit,minmax(160px,1fr));gap:12px;margin:24px 0}
.tile{background:var(--card);border:1px solid var(--edge);border-radius:14px;padding:14px 16px}
.tile b{display:block;font:300 34px/1 "Cormorant Garamond",Georgia,serif;color:var(--heading)}
.tile span{font-size:12px;color:var(--muted);text-transform:uppercase;letter-spacing:.08em}
details{background:var(--card);border:1px solid var(--edge);border-radius:14px;margin:10px 0;padding:0 16px}
summary{cursor:pointer;padding:14px 0;color:var(--heading);font-weight:500;list-style:none}
summary::-webkit-details-marker{display:none}summary small{color:var(--muted);font-weight:400;margin-left:8px}
table{width:100%;border-collapse:collapse;font-size:13px;margin:0 0 14px}
th{text-align:left;color:var(--muted);font-weight:400;font-size:11px;text-transform:uppercase;letter-spacing:.08em;padding:6px 8px;border-bottom:1px solid var(--rule)}
td{padding:7px 8px;border-bottom:1px solid var(--edge);vertical-align:top;word-break:break-word}
td.n,th.n{text-align:right;white-space:nowrap}td.h{font:12px ui-monospace,Menlo,monospace;color:var(--muted)}
a{color:var(--accent);text-decoration:none}a:hover{text-decoration:underline}a:focus-visible{outline:2px solid var(--accent);outline-offset:2px}
.ok{color:var(--ok)}.bad{color:var(--bad)}.wait{color:var(--wait)}
code{font:12px ui-monospace,Menlo,monospace;color:var(--heading)}
.scroll{overflow-x:auto}
"""


def _row_link(e: dict) -> str:
    p = e["path"]
    return (f'<tr><td><a href="{html.escape(quote(p, safe="/"), quote=True)}" data-sha256="{e["sha256"]}">{html.escape(p)}</a></td>'
            f'<td>{e["kind"]}</td><td class="n">{_fmt(e["bytes"])}</td><td class="h" title="{e["sha256"]}">{e["sha256"][:16]}</td></tr>')


def render(O: Path, files: list[dict], evidence: list[dict], digest: str, summary: dict | None, waiting: list[dict]) -> str:
    groups: dict[str, list[dict]] = {}
    for e in files:
        groups.setdefault(group(e["path"]), []).append(e)
    names = [g for g in GROUP_ORDER if g in groups] + sorted(g for g in groups if g not in GROUP_ORDER)
    title = html.escape(O.name.replace("-", " ").title()) + " review"
    parts = [f"<!doctype html><html lang=en><head><meta charset=utf-8><meta name=viewport content=\"width=device-width,initial-scale=1\">"
             f"<title>{title}</title><style>{CSS}</style></head><body><main>",
             f"<h1>{title}</h1>",
             "<p class=lede>Every example output, by relative path and SHA-256. Open this page from the folder it sits in. "
             "It needs no network, no script and no server. Footage is rehearsal footage, labelled internal rehearsal.</p>"]
    tiles = [(str(len(files)), "output files"), (_fmt(sum(e["bytes"] for e in files)), "total size"), (digest[:12], "outputs digest")]
    if summary:
        t = summary["totals"]
        tiles = [(f'{t["earned"]} / {t["possible"]}', "score (pass 98)"), (f'{t["gates_green"]} / {t["gates_total"]}', "hard gates green"),
                 (str(len(t["waiting_on_person"])), "rows waiting on a person")] + tiles
    parts.append("<div class=tiles>" + "".join(f"<div class=tile><b>{html.escape(a)}</b><span>{html.escape(b)}</span></div>" for a, b in tiles) + "</div>")
    if summary:
        t = summary["totals"]
        res = "PASS" if t["pass"] else "NOT PASSED"
        parts.append(f"<p>Run <code>{html.escape(summary['run_id'])}</code> finished {html.escape(summary['finished_at'])} UTC. Result: "
                     f"<b class={'ok' if t['pass'] else 'bad'}>{res}</b>. Failed rows: {html.escape(', '.join(t['failed_rows']) or 'none')}.</p>")
    if waiting:
        parts.append("<h2>Waiting on a person</h2><div class=scroll><table><tr><th>Record<th>Who<th>What they supply</tr>")
        for w in waiting:
            parts.append(f"<tr><td><code>{html.escape(str(w.get('id', '')))}</code><td>{html.escape(', '.join(w.get('who') or []) if isinstance(w.get('who'), list) else str(w.get('who', '')))}"
                         f"<td>{html.escape(str(w.get('what', ''))[:260])}</tr>")
        parts.append("</table></div>")
    parts.append("<h2>Example outputs</h2>")
    for g in names:
        es = groups[g]
        size = sum(e["bytes"] for e in es)
        parts.append(f"<details{' open' if g == 'day01' else ''}><summary>{html.escape(g)}<small>{len(es)} files, {_fmt(size)}</small></summary>"
                     "<div class=scroll><table><tr><th>Path<th>Kind<th class=n>Size<th>SHA-256</tr>" + "".join(_row_link(e) for e in es) + "</table></div></details>")
    if evidence:
        parts.append("<h2>Evidence behind the score</h2>"
                     f"<details open><summary>checks, scorecard, decisions<small>{len(evidence)} files</small></summary>"
                     "<div class=scroll><table><tr><th>Path<th>Kind<th class=n>Size<th>SHA-256</tr>" + "".join(_row_link(e) for e in evidence) + "</table></div></details>")
    parts.append(f"<p style=\"margin-top:40px;font-size:12px;color:var(--muted)\">Outputs digest <code>{digest}</code>. "
                 "Check the page against the files: <code>bin/engine verify index-check</code>.</p></main></body></html>")
    return "".join(parts)


def build(root: Path, phase: int = 1, summary: dict | None = None, waiting: list[dict] | None = None,
          *, name: str = ACCEPT) -> dict:
    root = Path(root)
    O = root / "07-outputs" / name
    O.mkdir(parents=True, exist_ok=True)
    files = [entry(O, p) for p in o_files(O)]
    digest = o_digest(files)
    evidence = [entry(O, p) for p in a_files(root, name)] if phase >= 2 else []
    if summary is None and phase >= 2:
        sp = root / "08-audit" / name / "score.json"
        if sp.is_file():
            try:
                summary = json.loads(sp.read_text(encoding="utf-8"))
            except ValueError:
                summary = None
    if waiting is None:
        waiting = []
        dp = root / "08-audit" / name / "decisions.jsonl"
        if dp.is_file():
            for ln in dp.read_text(encoding="utf-8").splitlines():
                try:
                    r = json.loads(ln)
                except ValueError:
                    continue
                if r.get("kind") in ("outstanding", "external"):
                    waiting.append(r)
    manifest = {"schema": "review-manifest-v1", "acceptance": name, "base": f"07-outputs/{name}", "phase": phase,
                "o_digest": digest, "file_count": len(files), "files": files, "evidence": evidence,
                "note": "paths are relative to the folder holding review.html; ../../ reaches the repo root evidence"}
    atomic_write_json(O / "manifest.json", manifest)
    atomic_write_bytes(O / "review.html", render(O, files, evidence, digest, summary, waiting).encode("utf-8"))
    return check(root, name)


_CSS_ESC = r"\\(?:[0-9a-fA-F]{1,6}(?:\r\n|[ \t\r\n\f])?|[^\r\n\f])"
_CSS_STRING = rf'''"(?:[^"\\\r\n\f]|{_CSS_ESC}|\\(?:\r\n|[\r\n\f]))*(?:"|$)|'(?:[^'\\\r\n\f]|{_CSS_ESC}|\\(?:\r\n|[\r\n\f]))*(?:'|$)'''
_CSS_TOKEN = re.compile(rf"(?P<comment>/\*.*?(?:\*/|$))|(?P<string>{_CSS_STRING})|(?P<ident>(?:[\w-]|{_CSS_ESC})+)|(?P<other>[^\s])", re.S)
_CSS_UNESCAPE = re.compile(r"\\(?:([0-9a-fA-F]{1,6})(?:\r\n|[ \t\r\n\f])?|(\r\n|[\r\n\f])|(.))", re.S)


def _css_unescape(text: str) -> str:
    def replace(match):
        if match[1]:
            code = int(match[1], 16)
            return chr(code) if 0 < code <= 0x10ffff and not 0xd800 <= code <= 0xdfff else "\ufffd"
        return "" if match[2] else match[3]
    return _CSS_UNESCAPE.sub(replace, text)


def _css_resources(text: str):
    # Tokenise before decoding: an escaped quote or parenthesis is part of its
    # token, never a new string boundary. Comments separate tokens as in CSS.
    tokens = [m for m in _CSS_TOKEN.finditer(text) if m.lastgroup != "comment"]
    functions = []
    for i, token in enumerate(tokens):
        kind, value = token.lastgroup, _css_unescape(token[0])
        if kind == "other" and value == "(":
            function = (_css_unescape(tokens[i - 1][0]).lower()
                        if i and tokens[i - 1].lastgroup == "ident" else "")
            if function in ("var", "env", "attr") and any(f in ("image", "image-set", "-webkit-image-set") for f in functions):
                yield f"unsupported image resource substitution: {function}()"
            functions.append(function)
        elif kind == "other" and value == ")" and functions:
            functions.pop()
        elif kind == "string" and functions and functions[-1] in ("image", "image-set", "-webkit-image-set"):
            # These functions accept bare string URLs; type("image/png") is metadata.
            yield _css_unescape(token[0][1:-1] if token[0].endswith(token[0][0]) else token[0][1:])
        if (kind == "other" and value == "@" and i + 2 < len(tokens)
                and tokens[i + 1].lastgroup == "ident" and _css_unescape(tokens[i + 1][0]).lower() == "import"
                and tokens[i + 2].lastgroup == "string"):
            raw = tokens[i + 2][0]
            yield _css_unescape(raw[1:-1] if raw.endswith(raw[0]) else raw[1:])
        elif (kind == "ident" and value.lower() == "url" and i + 1 < len(tokens)
              and tokens[i + 1].lastgroup == "other" and tokens[i + 1][0] == "("):
            end = i + 2
            while end < len(tokens) and not (tokens[end].lastgroup == "other" and tokens[end][0] == ")"):
                end += 1
            raw = text[tokens[i + 1].end():tokens[end].start() if end < len(tokens) else len(text)].strip(" \t\r\n\f")
            if raw.startswith(('"', "'")):
                raw = raw[1:-1] if len(raw) > 1 and raw.endswith(raw[0]) else raw[1:]
            # In an unquoted url(), /*...*/ is URL text, not a CSS comment.
            yield _css_unescape(raw)


_URLISH = re.compile(r"^\s*(?:[a-z][a-z0-9+.\-]*:|//)", re.I)
_LOAD_ATTRS = {"src", "srcset", "poster", "data", "action", "formaction", "background", "xlink:href", "manifest", "ping", "content"}
_VOID_TAGS = {"area", "base", "br", "col", "embed", "hr", "img", "input", "link", "meta", "param", "source", "track", "wbr"}


class _Links(HTMLParser):
    """Links and every way the page could load something: href/src and the other loading attributes, srcset, inline
    style attributes, <style> blocks (url() and @import), <meta http-equiv=refresh>, and script tags."""

    def __init__(self):
        super().__init__()
        self.links: list[tuple[str, str | None]] = []
        self.bad: list[str] = []
        self.external: list[str] = []
        self.scripts = 0
        self._in_style = False

    def _css(self, text: str) -> None:
        for v in _css_resources(text or ""):
            if v and not v.startswith("#"):
                self.external.append(f"css:{v}")      # the page loads nothing: any CSS resource is a finding

    def handle_starttag(self, tag, attrs):
        # HTMLParser treats foreign <style> as raw text, unlike browsers.
        if tag in ("svg", "math"):
            self.bad.append(f"{tag}: foreign content is not allowed")
        seen = set()
        for name, _ in attrs:
            name = name.lower()
            if name in seen:
                self.bad.append(f"{tag}[{name}]: duplicate attribute")
                return
            seen.add(name)
        d = {k.lower(): (v or "") for k, v in attrs}
        if tag in ("iframe", "frame", "object", "embed") or "srcdoc" in d:
            self.external.append(f"{tag}: embedded documents are not allowed")
        if tag == "script":
            self.scripts += 1
        if tag == "style":
            self._in_style = True
        if tag == "link" and d.get("href"):
            self.external.append(f"link:{d['href']}")  # stylesheets, preloads, icons: none is allowed
        if tag == "meta" and d.get("http-equiv", "").lower() == "refresh":
            self.external.append(f"meta refresh:{d.get('content', '')[:80]}")
        self._css(d.get("style", ""))
        for k, v in d.items():
            if k.startswith("on"):
                self.scripts += 1                     # an event handler is script
                continue
            if k == "href" and tag == "a":
                if v.startswith("#"):
                    continue
                if _URLISH.match(v):
                    self.external.append(v)
                else:
                    self.links.append((v, d.get("data-sha256")))
                continue
            if k == "content":
                continue
            if k in _LOAD_ATTRS or k == "href":
                for part in (v.split(",") if k == "srcset" else [v]):
                    part = part.strip()
                    if part and not part.startswith("#"):
                        self.external.append(f"{tag}[{k}]:{part[:80]}")

    def handle_endtag(self, tag):
        if tag == "style":
            self._in_style = False

    def handle_startendtag(self, tag, attrs):
        # Browsers ignore the self-closing slash on non-void HTML elements.
        if tag not in _VOID_TAGS:
            self.bad.append(f"{tag}: self-closing non-void element is not allowed")
        super().handle_startendtag(tag, attrs)

    def handle_data(self, data):
        if self._in_style:
            self._css(data)


def check(root: Path, name: str = ACCEPT) -> dict:
    """Read the page and the manifest back from disk and prove every link. `name` is the --run name (default acceptance-01)."""
    root = Path(root)
    O = root / "07-outputs" / name
    page, man = O / "review.html", O / "manifest.json"
    res = {"page": rel_to(root, page) if page.exists() else None, "ok": False, "links": 0, "resolved": 0, "hash_ok": 0,
           "bad": [], "unlinked": [], "external": [], "scripts": 0}
    if not page.is_file() or not man.is_file():
        res["bad"].append("review.html or manifest.json is missing")
        return res
    try:
        manifest = json.loads(man.read_text(encoding="utf-8"))
    except ValueError:
        res["bad"].append("manifest.json is not JSON")
        return res
    p = _Links()
    p.feed(page.read_text(encoding="utf-8"))
    res["bad"].extend(p.bad)
    res["external"], res["scripts"], res["links"] = p.external, p.scripts, len(p.links)
    by_path = {e["path"]: e for e in manifest.get("files", []) + manifest.get("evidence", [])}
    linked = set()
    root_r = root.resolve()
    for raw, want in p.links:
        parts = urlsplit(raw)
        if parts.scheme or parts.netloc or parts.query or parts.fragment:
            res["bad"].append(f"{raw}: not a plain relative file path")
            continue
        href = unquote(parts.path)
        target = (O / href).resolve()
        if not target.is_relative_to(root_r):
            res["bad"].append(f"{raw}: points outside the repo")
            continue
        if not target.is_file():
            res["bad"].append(f"{href}: no such file")
            continue
        res["resolved"] += 1
        got = sha256_file(target)
        if want != got:
            res["bad"].append(f"{href}: link says {str(want)[:12]}, file is {got[:12]}")
            continue
        if by_path.get(href, {}).get("sha256") != got:
            res["bad"].append(f"{href}: manifest disagrees with the file")
            continue
        res["hash_ok"] += 1
        linked.add(href)
    res["unlinked"] = sorted(set(by_path) - linked)[:20]
    if int(manifest.get("phase") or 0) >= 2:                 # phase 2 must list every evidence file the run wrote
        need = {rel_to(O, q) for q in a_files(root, name)}
        ev = {e.get("path") for e in manifest.get("evidence", [])}
        if not need or need - ev:
            res["bad"].append(f"evidence files missing from the phase-2 index: {sorted(need - ev)[:3] or 'none listed'}")
    seen_now = {rel_to(O, q) for q in o_files(O)}
    extra = sorted(seen_now - set(by_path))[:20]
    if extra:
        res["bad"].append(f"{len(extra)} output files are not in the manifest, first: {extra[0]}")
    if manifest.get("o_digest") != o_digest([entry(O, q) for q in o_files(O)]):
        res["bad"].append("o_digest in the manifest is stale")
    res["ok"] = not res["bad"] and not res["unlinked"] and not res["external"] and not res["scripts"] and res["links"] > 0
    return res
