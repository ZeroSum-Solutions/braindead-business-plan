"""D8: hash the packs, exercise the offline review UI, time revisions and supervise render recovery.
All execution uses scratch files with external network and writes outside scratch denied. The human test stays waiting.
"""
import hashlib
import json
import math
import os
import re
import shutil
import signal
import subprocess
import sys
import time
from html.parser import HTMLParser
from pathlib import Path
from types import SimpleNamespace
from urllib.parse import unquote, urlsplit

from verify import checklib, daylib


# Cut-pipeline tests this row needs by name; pytest_part requires each to have run and passed.
D8_REQUIRED = ("test_cuts_on_frame_grid_and_no_word_cut", "test_same_inputs_same_edl", "test_bad_decode_publishes_nothing",
               "test_changed_byte_in_any_file_fails", "test_intact_pack_verifies", "test_block_patch_applies_exactly_once_and_twice_fails",
               "test_a_tick_written_into_redactions_is_refused", "test_pause_without_margin_refuses")

PACK = ["manifest.json", "cut-sheet.md", "edl.json", "qc.json", "judge.json", "redactions.json", "rights.json", "cover.png", "proxy-480.mp4",
        "captions.vtt", "caption-ig.txt", "caption-tiktok.txt", "post-checklist.md", "review.html", "final-9x16.mp4", "proof-shot.png"]
SECTIONS = ["rights", "proof", "captions", "compare", "overlay", "rules", "privacy", "qc", "request", "files"]
ABS = re.compile(r"^\s*(?:[a-z][a-z0-9+.\-]*:)?//", re.I)
NONLOCAL = re.compile(r"^\s*(?:data|blob|javascript|mailto|tel|about):", re.I)
CSS_TOKEN = re.compile(r'''/\*.*?\*/|"(?:\\[\s\S]|[^"\\])*"|'(?:\\[\s\S]|[^'\\])*'|(?:\\(?:[0-9a-f]{1,6}[ \t\r\n\f]?|[^\r\n\f])|[-\w])+|\s+|.''', re.I | re.S)
URL_ATTRS = ("src", "href", "poster", "data", "srcset", "background", "action", "formaction")
# Verifier-owned specification, from 05-brand/claims.md, 'The nine rules'.
RULES = (
    "A person reviews and posts. Agents never publish, schedule or upload.",
    "No revenue, ranking or result promises, in words or on screen.",
    "No prices on screen until the team approves them (price_approved in brand.json). Saying we disagreed on price is fine.",
    "Alex's other business never appears: no name, studio, products, or anything in the background.",
    "No client or tester material without their written permission on the ticket.",
    "No product name until it is picked (ZAB-51; name_approved in brand.json).",
    "No AI avatars and no AI-generated people (ZAB-54 is open).",
    "Blur or cut anything sensitive on screen.",
    "Nothing staged, and nothing out of order that changes what happened.",
)


def rule_text(t):
    return re.findall(r"\w+", t.casefold())


def rules_ok(rows):
    return (len(rows) == len(RULES) and all(isinstance(r, dict) and r.get("n") == i + 1
            and isinstance(r.get("rule"), str) and rule_text(r["rule"]) == rule_text(want)
            for i, (r, want) in enumerate(zip(rows, RULES))))


class Page(HTMLParser):
    """Collects every URL-bearing attribute, style text and script text of a page."""

    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.urls, self.styles, self.scripts, self.ids = [], [], [], set()
        self._in, self.data, self._json_count = None, "", 0

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if a.get("id"):
            self.ids.add(a["id"])
        if a.get("style"):
            self.styles.append(a["style"])
        self.scripts.extend(val for key, val in attrs if key.startswith("on") and val)
        for k in URL_ATTRS:
            val = a.get(k)
            if val is None:
                continue
            vals = [s.strip().split(" ")[0] for s in val.split(",")] if k == "srcset" else [val]
            for u in vals:
                self.urls.append((tag, k, u.strip()))
                if u.strip().lower().startswith("javascript:"):
                    self.scripts.append(u.split(":", 1)[1])
        if tag == "script":
            is_json = a.get("id") == "data" and (a.get("type") or "").strip().lower() == "application/json"
            self._json_count += int(is_json)
            executable = (a.get("type") or "").strip().lower() in ("", "module", "text/javascript", "application/javascript", "text/ecmascript", "application/ecmascript")
            self._in = "json" if is_json else ("script" if executable else None)
        elif tag == "style":
            self._in = "style"

    def handle_endtag(self, tag):
        if tag in ("script", "style"):
            self._in = None

    def handle_data(self, d):
        if self._in == "script":
            self.scripts.append(d)
        elif self._in == "style":
            self.styles.append(d)
        elif self._in == "json":
            self.data += d


JS_SCAN = r'''
const fs = require('fs'), acorn = require('internal/deps/acorn/acorn/dist/acorn');
const apis = new Set(['fetch','XMLHttpRequest','WebSocket','EventSource','importScripts','Worker','SharedWorker']);
const scopes = new WeakMap(), root = {parent:null, fn:true, defs:new Map()};
const trees = JSON.parse(fs.readFileSync(process.argv[1], 'utf8')).map(code =>
  acorn.parse(code, {ecmaVersion:'latest', sourceType:'module', allowReturnOutsideFunction:true}));
const children = n => Object.values(n).flatMap(v => Array.isArray(v) ? v : [v]).filter(v => v && typeof v.type === 'string');
const key = n => n.computed ? (n.property.type === 'Literal' ? n.property.value : null) : n.property.name;
function bind(p, init, s) {
  if (!p) return;
  if (p.type === 'Identifier') {
    if (!s.defs.has(p.name)) s.defs.set(p.name, []);
    if (init) s.defs.get(p.name).push(init);
  } else if (p.type === 'ObjectPattern') {
    for (const v of p.properties) if (v.type === 'Property') bind(v.value, init ?
      {type:'MemberExpression',object:init,property:v.key,computed:v.computed || v.key.type === 'Literal'} : null, s);
  } else if (p.type === 'AssignmentPattern') bind(p.left, init || p.right, s);
  else for (const c of children(p)) bind(c, null, s);
}
function build(n, s) {
  if (n.type === 'FunctionDeclaration' || n.type === 'ClassDeclaration') bind(n.id, n, s);
  if (/^(?:Function|ArrowFunction)/.test(n.type)) {
    s = {parent:s, fn:true, defs:new Map()};
    if (n.id) bind(n.id, null, s);
    n.params.forEach(p => bind(p, null, s));
  } else if (['BlockStatement','CatchClause','ForStatement','ForInStatement','ForOfStatement','SwitchStatement'].includes(n.type)) {
    s = {parent:s, fn:false, defs:new Map()};
    if (n.param) bind(n.param, null, s);
  }
  scopes.set(n, s);
  if (n.type === 'VariableDeclaration') {
    let target = s;
    if (n.kind === 'var') while (!target.fn) target = target.parent;
    for (const d of n.declarations) bind(d.id, d.init, target);
  }
  if (n.type === 'ImportDeclaration') n.specifiers.forEach(p => bind(p.local, null, s));
  children(n).forEach(c => build(c, s));
}
function value(n, s, seen = new Set()) {
  if (!n || seen.has(n)) return [];
  seen = new Set(seen); seen.add(n); s = scopes.get(n) || s;
  if (n.type === 'Identifier') {
    let owner = s;
    while (owner && !owner.defs.has(n.name)) owner = owner.parent;
    if (owner) return owner.defs.get(n.name).flatMap(v => value(v, owner, seen));
    return apis.has(n.name) ? ['network'] : ['window','globalThis','self'].includes(n.name) ? ['global'] :
      n.name === 'navigator' ? ['navigator'] : [];
  }
  if (n.type === 'ChainExpression') return value(n.expression, s, seen);
  if (n.type === 'CallExpression') return value(n.callee, s, seen).flatMap(o => o && o.bindTarget ? [o.bindTarget] : []);
  if (n.type === 'ObjectExpression') return [n];
  if (n.type === 'MemberExpression') return value(n.object, s, seen).flatMap(o => {
    const k = key(n);
    if (o === 'network' || o.bindTarget) return ['call','apply'].includes(k) ? [o] : k === 'bind' ? [{bindTarget:o}] : [];
    if (o === 'global') return apis.has(k) ? ['network'] : ['window','globalThis','self'].includes(k) ? ['global'] :
      k === 'navigator' ? ['navigator'] : [];
    if (o === 'navigator') return k === 'sendBeacon' ? ['network'] : k === 'serviceWorker' ? ['serviceWorker'] : [];
    if (o === 'serviceWorker') return k === 'register' ? ['network'] : [];
    if (typeof o === 'object') return o.properties.filter(p => p.type === 'Property' &&
      (p.computed || p.key.type === 'Literal' ? p.key.value : p.key.name) === k).flatMap(p => value(p.value, scopes.get(p), seen));
    return [];
  });
  if (n.type === 'ConditionalExpression') return [...value(n.consequent,s,seen),...value(n.alternate,s,seen)];
  if (n.type === 'LogicalExpression') return [...value(n.left,s,seen),...value(n.right,s,seen)];
  if (n.type === 'SequenceExpression') return value(n.expressions.at(-1),s,seen);
  return [];
}
trees.forEach(t => build(t, root));
let hits = 0;
function walk(n) {
  if (['CallExpression','NewExpression'].includes(n.type) && value(n.callee,scopes.get(n)).includes('network')) hits++;
  if (['ImportExpression','ImportDeclaration','ExportNamedDeclaration','ExportAllDeclaration'].includes(n.type) && n.source) {
    if (typeof n.source.value !== 'string' || /^(?:[a-z][a-z0-9+.\-]*:)?\/\//i.test(n.source.value)) hits++;
  }
  children(n).forEach(walk);
}
trees.forEach(walk);
console.log(JSON.stringify({hits}));
'''


def script_network(ctx, scripts):
    """Parse without executing; literal text is ignored but template expressions are visited."""
    tmp = checklib.tempdir("d8-js-")
    try:
        source = tmp / "scripts.json"
        source.write_text(json.dumps(scripts))
        argv, env = isolated(tmp, ["node", "--expose-internals", "-e", JS_SCAN, source])
        c = ctx.sh(argv, env=env, cwd=tmp, timeout=30, cache=False)
        return [] if c.ok and c.json().get("hits") == 0 else ["script network API or JavaScript parse failure"]
    except Exception:
        return ["JavaScript scan unavailable"]
    finally:
        checklib.rmtree(tmp)


def num(x):
    return x if isinstance(x, (int, float)) and not isinstance(x, bool) and math.isfinite(x) else None


def local_file(base, name):
    p = (base / unquote(urlsplit(name).path)).resolve()
    return p if p.is_relative_to(base.resolve()) and p.is_file() else None


def css_unescape(text):
    def replace(m):
        if m[1]:
            code = int(m[1], 16)
            return chr(code) if 0 < code <= 0x10ffff else "\ufffd"
        return "" if m[2] in "\r\n\f" else m[2]
    return re.sub(r"\\(?:([0-9a-f]{1,6})[ \t\r\n\f]?|([\s\S]))", replace, text, flags=re.I)


def css_refs(text):
    tokens = [m[0] for m in CSS_TOKEN.finditer(text) if not m[0].isspace() and not m[0].startswith("/*")]
    i = 0
    while i < len(tokens):
        imported = tokens[i] == "@" and i+1 < len(tokens) and css_unescape(tokens[i+1]).casefold() == "import"
        if imported:
            i += 2
        wrapped = i+1 < len(tokens) and css_unescape(tokens[i]).casefold() == "url" and tokens[i+1] == "("
        if not imported and not wrapped:
            i += 1
            continue
        i += 2 if wrapped else 0
        if i >= len(tokens):
            raise ValueError("missing CSS destination")
        token = tokens[i]
        if len(token) >= 2 and token[0] in "\"'" and token[-1] == token[0]:
            url = css_unescape(token[1:-1])
            i += 1
        elif wrapped:
            start = i
            while i < len(tokens) and tokens[i] != ")":
                if tokens[i] == "(":
                    raise ValueError("invalid CSS destination")
                i += 1
            url = css_unescape("".join(tokens[start:i]))
        else:
            raise ValueError("invalid CSS import")
        if not url or (wrapped and (i >= len(tokens) or tokens[i] != ")")):
            raise ValueError("incomplete CSS destination")
        i += int(wrapped)
        yield url, imported


def style_assets(ctx, base, styles):
    pending, seen, bad = list(styles), set(), []
    while pending:
        parent, text = pending.pop()
        try:
            for url, imported in css_refs(text):
                u = urlsplit(url)
                if not imported and (u.scheme == "data" or (not u.path and url.startswith("#"))):
                    continue
                f = (parent / unquote(u.path)).resolve()
                if u.scheme or u.netloc or not u.path or not f.is_relative_to(base.resolve()) or not f.is_file():
                    bad.append(f"css destination: {url[:40]}")
                elif imported and f not in seen:
                    seen.add(f)
                    pending.append((f.parent, ctx.text(f)))
                else:
                    ctx.sha(f)
        except (OSError, ValueError):
            bad.append("CSS destination scan failed")
    return bad


def isolated(tmp, argv, *, render_server=False):
    """OS enforcement also covers nested render tools and computed browser requests."""
    if not shutil.which("sandbox-exec"):
        raise RuntimeError("sandbox-exec is required to deny network and writes outside scratch")
    tmp = tmp.resolve()
    profile = tmp / "sandbox.sb"
    local = ""
    if render_server:
        # HyperFrames serves its own assets to Chromium; subscription/model proxies remain denied.
        deny = ''.join(f'(require-not (remote ip "localhost:{port}"))' for port in (8000, 8765, 11434, 11455, 11456, 11458))
        local = ('(allow network-bind network-inbound (local ip "localhost:*"))'
                 f'(allow network-outbound (require-all (remote ip "localhost:*"){deny}))')
    profile.write_text('(version 1)(allow default)(deny network*)(deny file-write*)' + local +
                       f'(allow file-write* (subpath {json.dumps(str(tmp))}) (literal "/dev/null"))')
    env = {k: str(tmp) for k in ("HOME", "TMPDIR", "XDG_CACHE_HOME", "XDG_CONFIG_HOME", "UV_CACHE_DIR", "npm_config_cache")}
    env.update(PYTHONDONTWRITEBYTECODE="1", UV_OFFLINE="1", UV_PYTHON_DOWNLOADS="never", npm_config_offline="true",
               ZS_ENGINE_ROOT=str(tmp), ZS_CUT_LANE="acceptance-01")
    browser_cache = Path.home() / "Library/Caches/ms-playwright"
    if browser_cache.is_dir():
        env["PLAYWRIGHT_BROWSERS_PATH"] = str(browser_cache)
    python_install = Path.home() / ".local/share/uv/python"
    if python_install.is_dir():
        env["UV_PYTHON_INSTALL_DIR"] = str(python_install)
    if render_server:
        # Clone installed caches into scratch: offline tools may update locks and metadata there.
        uv = next((p for p in (Path(os.environ.get("UV_CACHE_DIR", Path.home()/".cache/uv")),
                               Path.home()/"Library/Caches/uv") if p.is_dir()), None)
        for source, name in ((uv, "uv-cache"), (Path.home()/".npm", "npm-cache")):
            dest = tmp / name
            if source is None or not source.is_dir():
                raise RuntimeError(f"installed {name} is required for offline execution")
            if not dest.exists():
                from _lib import envsafe
                c = subprocess.run(["/bin/cp", "-cR", str(source), str(dest)], env=envsafe.tool_env(),
                                   stdin=subprocess.DEVNULL, capture_output=True, timeout=300)
                if c.returncode:
                    raise RuntimeError(f"cannot clone {name} into scratch")
            env["UV_CACHE_DIR" if name == "uv-cache" else "npm_config_cache"] = str(dest)
    return ["sandbox-exec", "-f", str(profile), *map(str, argv)], env


BROWSER = r'''
import json, sys
from pathlib import Path
from urllib.parse import unquote, urlsplit
from playwright.sync_api import sync_playwright
pack, expected, cache = Path(sys.argv[1]).resolve(), json.loads(sys.argv[2]), sys.argv[3]
attempts, errors, results = [], [], {}
with sync_playwright() as pw:
    browser = pw.chromium.launch(headless=True, downloads_path=cache, args=["--disable-background-networking", "--no-proxy-server"])
    cx = browser.new_context(accept_downloads=False, service_workers="block", viewport={"width":1280,"height":1000})
    cx.expose_binding("__d8net", lambda source, kind: attempts.append(str(kind)))
    cx.add_init_script(r"""(() => {
      const deny = kind => { window.__d8net(kind); throw Error('D8 blocked network'); };
      window.fetch = () => { deny('fetch'); };
      for (const k of ['XMLHttpRequest','WebSocket','EventSource','Worker','SharedWorker']) window[k] = function(){deny(k)};
      navigator.sendBeacon = () => { deny('beacon'); };
      if(navigator.serviceWorker) navigator.serviceWorker.register = () => { deny('service worker'); };
      window.__d8media = [];
      const record = (v,kind) => window.__d8media.push({id:v.id,kind,src:v.currentSrc,t:v.currentTime,
        clock:performance.now(),paused:v.paused,seeking:v.seeking,rate:v.playbackRate});
      for (const kind of ['play','pause','seeking','seeked']) document.addEventListener(kind, e => {
        if(e.target instanceof HTMLMediaElement) record(e.target,kind);
      }, true);
      setInterval(()=>document.querySelectorAll('#vCut,#vOrig').forEach(v=>record(v,'progress')),50);
    })()""")
    def route(r):
        u = urlsplit(r.request.url)
        if u.scheme == 'file' and Path(unquote(u.path)).resolve().is_relative_to(pack):
            r.continue_()
        elif u.scheme in ('data','blob'):
            r.continue_()
        else:
            attempts.append('request'); r.abort()
    cx.route('**/*', route)
    p = cx.new_page()
    p.on('pageerror', lambda e: errors.append('page script error'))
    p.on('download', lambda d: d.cancel())
    p.set_default_timeout(5000)
    def test(name, fn):
        try:
            fn(); results[name] = True
        except Exception as exc:
            results[name] = False; errors.append(name + ': ' + type(exc).__name__)
    def require(b):
        if not b: raise AssertionError()
    def media_url(url, names):
        u=urlsplit(url)
        require(u.scheme=='file' and not u.query and not u.fragment and
                Path(unquote(u.path)).resolve() in [(pack/n).resolve() for n in names])
    def binding(video, names):
        media_url(video.evaluate('(v)=>v.currentSrc'), names)
    p.goto((pack/'review.html').as_uri(), wait_until='load', timeout=20000)
    def sections():
        for s in expected['sections']:
            e=p.locator('#'+s); require(e.is_visible() and bool(e.inner_text().strip()))
        require(p.locator('#rightsDl').inner_text().strip())
        require(p.locator('#proofImg').evaluate('(e)=>e.complete && e.naturalWidth>0'))
        require(p.locator('#words').inner_text().strip())
    test('sections', sections)
    def replay():
        cuts=expected['edl']['cuts']; require(len(cuts)>0)
        rows=p.locator('#cutRows tr'); require(rows.count()==len(cuts))
        rules=p.locator('#ruleRows tr'); require(rules.count()==9)
        for i,r in enumerate(expected['rules']):
            row=rules.nth(i); require(row.is_visible())
            cells=row.locator('td'); require(cells.count()>=2 and cells.nth(1).is_visible())
            norm=lambda t: __import__('re').findall(r'\w+',t.casefold())
            require(cells.nth(0).inner_text().strip()==str(i+1) and norm(cells.nth(1).inner_text())==norm(r['rule']))
        p.wait_for_function("['vCut','vOrig'].every(id=>{let v=document.getElementById(id);return v&&v.readyState>=2&&v.videoWidth>0})")
        binding(p.locator('#vCut'), ['proxy-480.mp4','final-9x16.mp4'])
        binding(p.locator('#vOrig'), ['original-excerpts-360.mp4'])
        duration=p.locator('#vCut').evaluate('(v)=>v.duration')
        require(abs(duration-expected['edl']['duration'])<=0.1)
        for i,c in enumerate(cuts):
            row=rows.nth(i); require(row.is_visible())
            tc=row.locator('td').nth(1).inner_text().strip().split(':')
            require(abs(float(tc[-1])+60*float(tc[-2])-c['out_t'])<=0.05)
            a,b=max(0,c['out_t']-2),min(duration,c['out_t']+2)
            ex=expected['excerpts']['cuts'][i]
            require(abs(ex['before']['src_e']-c['src_before'])<0.05 and abs(ex['after']['src_s']-c['src_after'])<0.05)
            origin=ex['before']['x_s']+max(0,ex['before']['src_e']-ex['before']['src_s']-(c['out_t']-a))
            p.evaluate("document.querySelectorAll('video').forEach(v=>{v.pause();v.muted=true;v.currentTime=0});window.__d8media=[]")
            row.locator('button').click()
            binding(p.locator('#vCut'), ['proxy-480.mp4','final-9x16.mp4'])
            binding(p.locator('#vOrig'), ['original-excerpts-360.mp4'])
            p.wait_for_function('(b)=>{let v=document.getElementById("vCut");return v.paused&&v.currentTime>=b-0.05}', arg=b, timeout=8500)
            events=p.evaluate('window.__d8media')
            for e in events:
                if e['id'] in ('vCut','vOrig'):
                    media_url(e['src'], ['proxy-480.mp4','final-9x16.mp4'] if e['id']=='vCut' else ['original-excerpts-360.mp4'])
            cp=[e for e in events if e['id']=='vCut' and e['kind']=='play']
            op=[e for e in events if e['id']=='vOrig' and e['kind']=='play']
            require(cp and abs(cp[0]['t']-a)<0.15 and op and abs(op[0]['t']-origin)<0.15)
            end=p.locator('#vCut').evaluate('(v)=>v.currentTime')
            require(b-0.05<=end<=b+0.35 and events[-1]['clock']-cp[0]['clock']>=(b-a-0.4)*1000)
            require(any(e['id']=='vOrig' and e['kind']=='seeked' and abs(e['t']-ex['after']['x_s'])<0.35 for e in events))
            oe=[e for e in events if e['id']=='vOrig' and e['clock']>=op[0]['clock']]
            join=next(e['clock'] for e in oe if e['kind']=='seeked' and abs(e['t']-ex['after']['x_s'])<0.35)
            def played(samples, start, end):
                spans=[]; seconds=0
                for x,y in zip(samples,samples[1:]):
                    dt=(y['clock']-x['clock'])/1000; advance=y['t']-x['t']
                    if (x['paused'] or x['seeking'] or y['seeking'] or abs(x['rate']-1)>0.01 or abs(y['rate']-1)>0.01
                            or not 0<dt<=0.25 or not 0<advance<=dt+0.1 or abs(advance-dt)>0.1): continue
                    lo,hi=max(start,x['t']),min(end,y['t'])
                    if hi>lo:
                        spans.append((lo,hi)); seconds+=dt*(hi-lo)/advance
                covered=0; edge=start
                for lo,hi in sorted(spans):
                    covered+=max(0,hi-max(lo,edge)); edge=max(edge,hi)
                need=end-start-min(0.35,(end-start)/5)
                require(end>start and covered>=need and seconds>=need)
                require(not any(e['kind']=='pause' and e['t']<end-0.15 for e in samples))
            played([e for e in events if e['id']=='vCut' and e['clock']>=cp[0]['clock']], a, b)
            played([e for e in oe if e['clock']<join], origin,
                   ex['before']['x_s']+ex['before']['src_e']-ex['before']['src_s'])
            played([e for e in oe if e['clock']>=join], ex['after']['x_s'],
                   ex['after']['x_s']+min(b-c['out_t'],ex['after']['src_e']-ex['after']['src_s']))
            binding(p.locator('#vCut'), ['proxy-480.mp4','final-9x16.mp4'])
            binding(p.locator('#vOrig'), ['original-excerpts-360.mp4'])
    test('replay', replay)
    def overlays():
        for label,kind in (('TikTok','tiktok'),('Instagram','reels')):
            phone=p.locator('#overlay .phone').filter(has=p.get_by_role('heading', name=__import__('re').compile(label)))
            require(phone.count()==1 and phone.is_visible())
            require(phone.locator('video').evaluate('(v)=>v.videoWidth>0 && v.getBoundingClientRect().width>0'))
            binding(phone.locator('video'), ['proxy-480.mp4','final-9x16.mp4'])
            svg=phone.locator('svg'); require(svg.is_visible() and svg.get_attribute('viewBox')=='0 0 1080 1920')
            video=phone.locator('video').bounding_box(); overlay=svg.bounding_box()
            require(video and overlay and all(abs(video[k]-overlay[k])<=1 for k in ('x','y','width','height')))
            corners=svg.evaluate('(s)=>[[0,0],[1080,0],[1080,1920],[0,1920]].map(([x,y])=>{let p=new DOMPoint(x,y).matrixTransform(s.getScreenCTM());return [p.x,p.y]})')
            require(all(abs(x-(video['x']+u*video['width']))<=1 and abs(y-(video['y']+v*video['height']))<=1
                        for (x,y),(u,v) in zip(corners, ((0,0),(1,0),(1,1),(0,1)))))
            rects=phone.locator('svg rect').evaluate_all("""(rs)=>rs.map(r=>{
              let b=r.getBoundingClientRect(),s=getComputedStyle(r),opacity=1,shown=true;
              for(let e=r;e;e=e.parentElement){let c=getComputedStyle(e);opacity*=+c.opacity;shown&&=c.display!=='none'}
              const ctx=document.createElement('canvas').getContext('2d',{willReadFrequently:true});
              const paint=(color,alpha)=>{
                if(color==='none'||color.startsWith('url('))return false;
                ctx.clearRect(0,0,1,1);ctx.fillStyle='transparent';ctx.fillStyle=color;ctx.fillRect(0,0,1,1);
                return ctx.getImageData(0,0,1,1).data[3]/255*alpha*opacity>=0.05;
              };
              return {x:+r.getAttribute('x'),y:+r.getAttribute('y'),w:+r.getAttribute('width'),h:+r.getAttribute('height'),
                rendered:{x:b.x,y:b.y,width:b.width,height:b.height},
                fill:paint(s.fill,+s.fillOpacity),stroke:+parseFloat(s.strokeWidth)>0&&paint(s.stroke,+s.strokeOpacity),
                visible:shown&&b.width>0&&b.height>0&&s.visibility==='visible'};
            })""")
            zones=expected['zones']; bands=zones['platform_clear_bands'][kind]['bands_px']
            for band in bands+[zones['adopted']['caption_band']]:
                require(any(r['visible'] and abs(r['x']-band['x'][0])<1 and abs(r['y']-band['y'][0])<1
                            and abs(r['w']-(band['x'][1]-band['x'][0]))<1 and abs(r['h']-(band['y'][1]-band['y'][0]))<1
                            and all(abs(r['rendered'][k]-want)<=1 for k,want in (
                                ('x',video['x']+band['x'][0]/1080*video['width']),
                                ('y',video['y']+band['y'][0]/1920*video['height']),
                                ('width',(band['x'][1]-band['x'][0])/1080*video['width']),
                                ('height',(band['y'][1]-band['y'][0])/1920*video['height'])))
                            and (r['fill'] or r['stroke']) for r in rects))
            require(any(r['visible'] and r['fill'] and r['w']>=1000 and r['h']>=200 for r in rects))
    test('overlays', overlays)
    def request():
        note=p.locator('#request textarea'); require(note.is_visible())
        for value in ('restore the word at 00:12','restore the word at 00:08'):
            note.fill(value); p.locator('#mkCmd').click()
            cmd=p.locator('#cmd'); require(cmd.is_visible() and 'cut revise' in cmd.inner_text() and value in cmd.inner_text())
    test('request', request)
    def links_and_events():
        for value in p.locator('[src],[href],[poster],[action],[formaction]').evaluate_all('(es)=>es.flatMap(e=>["src","href","poster","action","formaction"].filter(k=>e.hasAttribute(k)).map(k=>({tag:e.tagName,k,v:e.getAttribute(k)})))'):
            u=urlsplit(value['v'])
            if u.scheme in ('http','https') and value['tag']=='A' and value['k']=='href': continue
            if u.scheme in ('data','blob') or not u.path: continue
            require(not u.scheme and (pack/unquote(u.path)).resolve().is_relative_to(pack) and (pack/unquote(u.path)).is_file())
        controls=p.locator('button,input,textarea,select,[onclick],[onmouseover],[onfocus],[role=button],a[href^="#"]')
        for i in range(controls.count()):
            e=controls.nth(i)
            if not e.is_visible() or not e.is_enabled(): continue
            e.hover(); e.focus()
            tag=e.evaluate('(e)=>e.tagName')
            if tag in ('TEXTAREA','INPUT') and e.get_attribute('type') not in ('checkbox','radio','button','submit'):
                e.fill('restore the word at 00:12')
            elif tag=='SELECT':
                e.select_option(index=0)
            else: e.click()
            if tag in ('BUTTON','TEXTAREA','INPUT') or e.get_attribute('role')=='button':
                e.press('Enter'); e.press('Space')
        p.wait_for_timeout(300)
        p.evaluate("document.querySelectorAll('video').forEach(v=>v.pause())")
    test('links_events', links_and_events)
    results['offline']=not attempts
    print(json.dumps({'checks':results,'attempts':len(attempts),'errors':errors}))
    browser.close()
'''


def media_snapshot(ctx, tmp, path, stem):
    """Decode every preview frame and audio sample at a common comparison size."""
    import numpy as np
    rgb, pcm = tmp / (stem + ".rgb"), tmp / (stem + ".pcm")
    c = scratch_sh(ctx, tmp, ["ffmpeg", "-nostdin", "-v", "error", "-xerror", "-y", "-i", path,
                            "-map", "0:v:0", "-vf", "scale=108:192:flags=area,fps=30,format=rgb24", "-f", "rawvideo", rgb,
                            "-map", "0:a:0", "-ac", "1", "-ar", "16000", "-f", "f32le", pcm], timeout=180, cache=False)
    if not c.ok:
        raise ValueError("reference/preview media did not decode")
    frames = np.fromfile(rgb, dtype=np.uint8).reshape(-1, 192 * 108 * 3)
    audio = np.fromfile(pcm, dtype="<f4")
    if not len(frames) or not len(audio) or not np.isfinite(audio).all():
        raise ValueError("empty or nonfinite decoded media")
    return frames, audio


def same_media(expected, actual):
    import numpy as np
    ev, ea = expected
    av, aa = actual
    if ev.shape != av.shape or abs(len(ea)-len(aa)) > 512:
        return False, "decoded video/audio lengths differ"
    worst, least = 0.0, 1.0
    for start in range(0, len(ev), 30):
        a, b = ev[start:start+30].astype(float), av[start:start+30].astype(float)
        worst = max(worst, float(np.abs(a-b).mean(axis=1).max()))
        a -= a.mean(axis=1, keepdims=True)
        b -= b.mean(axis=1, keepdims=True)
        norm = np.linalg.norm(a, axis=1)*np.linalg.norm(b, axis=1)
        detailed = np.std(a, axis=1) > 2
        if detailed.any():
            least = min(least, float(((a*b).sum(axis=1)/np.maximum(1e-12, norm))[detailed].min()))
    audio_score = 1.0
    for start in range(0, min(len(ea), len(aa)), 8000):
        end = min(start+8000, len(ea), len(aa))
        a = ea[start:end].astype(float)
        # AAC delay and trim rounding may move samples by up to 40 ms, not change their content.
        region = aa[max(0, start-640):min(len(aa), end+640)].astype(float)
        energy = np.r_[0.0, np.cumsum(region*region)]
        power, windows = np.dot(a, a), np.maximum(0, energy[len(a):]-energy[:-len(a)])
        if power/len(a) <= 1e-8:
            score = 1.0 if windows.min()/len(a) <= 1e-8 else -1.0
        else:
            scores = np.correlate(region, a, "valid")/np.sqrt(np.maximum(1e-12, power*windows))
            scores[np.abs(np.sqrt(windows/power)-1) > 0.15] = -1
            score = float(scores.max())
        audio_score = min(audio_score, score)
    ok = worst <= 5 and least >= 0.97 and audio_score >= 0.97
    return bool(ok), f"frame error {worst:.3f}, correlation {least:.3f}, audio correlation {audio_score:.3f}"


def media_fingerprint(ctx, tmp, path, stem):
    """Full-resolution decoded stream hashes, held in memory across the killed render."""
    dst = tmp / (stem + ".streamhash")
    c = scratch_sh(ctx, tmp, ["ffmpeg", "-nostdin", "-v", "error", "-xerror", "-y", "-i", path,
                            "-map", "0:v:0", "-map", "0:a:0", "-c:v", "rawvideo", "-pix_fmt", "rgb24",
                            "-c:a", "pcm_s32le", "-f", "streamhash", "-hash", "sha256", dst], timeout=300, cache=False)
    rows = tuple(dst.read_text().splitlines()) if c.ok and dst.is_file() else ()
    if len(rows) != 2 or any(not re.fullmatch(rf"{i},{kind},SHA256=[0-9a-f]{{64}}", row)
                             for i, (kind, row) in enumerate(zip(("v", "a"), rows))):
        raise ValueError("decoded canonical/recovered stream fingerprints unavailable")
    return rows


# Preserve each masking round's encode: combining rounds changes decoded recovery hashes.
MASK_REPLAY = '''
def replay_masks(clip, expected, work, *, keep_audio=False):
    from cut import sensitive as sens
    scan = sens.scan
    def checked_scan(*args, **kw):
        result = scan(*args, **kw)
        if result['frames'] <= 0 or result['ocr_frames'] != result['frames']:
            raise ValueError('mask validation requires complete local OCR')
        return result
    sens.scan = checked_scan
    try:
        out, _, actual, _ = sens.mask_loop(clip, work, work / 'validated.mp4', use_jev=False, keep_audio=keep_audio)
    finally:
        sens.scan = scan
    if actual != expected:
        raise ValueError('recorded masks differ from independently derived source masks')
    return out
'''


def preview_media(ctx, tmp, pack, edl, excerpts):
    """Compare the bound previews to the final and source windows, never to their own receipts."""
    try:
        inputs = json.loads((pack / "inputs.json").read_text())
        src = inputs["source"]
        source = local_file(ctx.path("assets/raw/day-01"), src["file"])
        if not source or ctx.sha(source) != src["sha256"] or excerpts["source_sha256"] != src["sha256"]:
            raise ValueError("original source binding failed")
        work = tmp / "preview-media"
        work.mkdir()
        pctx = SimpleNamespace(path=ctx.path, sha=ctx.sha, sh=lambda argv, **kw: scratch_sh(ctx, tmp, argv, **kw))
        duration = float(checklib.probe(pctx, source)["format"]["duration"])
        windows = []
        if not edl["cuts"] or len(excerpts["cuts"]) != len(edl["cuts"]):
            raise ValueError("missing source windows")
        for cut, ex in zip(edl["cuts"], excerpts["cuts"]):
            for side, a, b in (("before", max(0, cut["src_before"]-2), cut["src_before"]),
                               ("after", cut["src_after"], min(duration, cut["src_after"]+2))):
                a, b = round(a*30)/30, round(b*30)/30
                if not 0 <= a < b <= duration+1/30 or abs(ex[side]["src_s"]-a) > 0.001 or abs(ex[side]["src_e"]-b) > 0.001:
                    raise ValueError("excerpt window is not two seconds beside the canonical cut")
                windows.append((a, b))
        merged = []
        for a, b in sorted(set(windows)):
            if merged and a <= merged[-1][1]+1e-6:
                merged[-1][1] = max(merged[-1][1], b)
            else:
                merged.append([a, b])
        intervals, offset = [], 0.0
        for a, b in merged:
            intervals.append({"src_s": a, "src_e": b, "x_s": offset})
            offset += b-a
        if len(intervals) != len(excerpts["intervals"]) or any(abs(iv[k]-got[k]) > 0.001
                for iv, got in zip(intervals, excerpts["intervals"]) for k in iv):
            raise ValueError("excerpt timeline differs from independently merged source windows")
        for ex in excerpts["cuts"]:
            for side in ("before", "after"):
                w = ex[side]
                if not any(iv["src_s"]-1e-6 <= w["src_s"] < iv["src_e"] and
                           abs(w["x_s"]-(iv["x_s"]+w["src_s"]-iv["src_s"])) <= 0.001 for iv in intervals):
                    raise ValueError("replay offset does not map to its source window")
        masks = (excerpts.get("scan") or {}).get("masks", [])
        if not isinstance(masks, list):
            raise ValueError("excerpt masks must be a list")
        graph = []
        for i, (a, b) in enumerate(merged):
            scale = "" if masks else ",scale=108:192:flags=area"
            start, end = (f"{t:.4f}" if masks else f"{t:.6f}" for t in (a, b))
            graph += [f"[0:v]trim=start={start}:end={end},setpts=PTS-STARTPTS{scale}[v{i}]",
                      f"[0:a]atrim=start={start}:end={end},asetpts=PTS-STARTPTS[a{i}]"]
        graph.append("".join(f"[v{i}][a{i}]" for i in range(len(merged))) + f"concat=n={len(merged)}:v=1:a=1[v][a]")
        reference = work / ("source-excerpts.mp4" if masks else "source-excerpts.mkv")
        codecs = (["-c:v", "libx264", "-preset", "fast", "-crf", "16", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "96k"]
                  if masks else ["-c:v", "ffv1", "-c:a", "pcm_s16le"])
        c = scratch_sh(ctx, tmp, ["ffmpeg", "-nostdin", "-v", "error", "-xerror", "-y", "-i", source,
                                "-filter_complex", ";".join(graph), "-map", "[v]", "-map", "[a]", "-r", "30",
                                *codecs, reference], timeout=180, cache=False)
        if not c.ok:
            raise ValueError("canonical source excerpts did not decode")
        if masks:
            child = MASK_REPLAY + '''
import json, sys
from pathlib import Path
sys.path.insert(0, sys.argv[1])
replay_masks(Path(sys.argv[2]), json.loads(sys.argv[3]), Path(sys.argv[4]), keep_audio=True)
'''
            masked = work / "mask-replay"
            c = scratch_sh(ctx, tmp, [sys.executable, "-c", child, ctx.path("03-pipelines"), reference, json.dumps(masks), masked],
                           timeout=900, cache=False)
            if not c.ok:
                raise ValueError("excerpt masks could not be independently validated")
            reference = masked / "validated.mp4"
            proxy = work / "source-proxy.mp4"
            c = scratch_sh(ctx, tmp, ["ffmpeg", "-nostdin", "-v", "error", "-xerror", "-y", "-i", reference,
                                     "-vf", "scale=360:640:flags=lanczos,setsar=1", "-c:v", "libx264", "-preset", "slow",
                                     "-b:v", "110k", "-maxrate", "165k", "-bufsize", "300k", "-pix_fmt", "yuv420p", "-r", "30",
                                     "-c:a", "aac", "-b:a", "28k", "-ac", "1", "-movflags", "+faststart", proxy], timeout=180, cache=False)
            if not c.ok:
                raise ValueError("masked source proxy did not encode")
            reference = proxy
        final = pack / "final-9x16.mp4"
        ctx.sha(final)
        proposed, pd = same_media(media_snapshot(ctx, tmp, final, "final"),
                                 media_snapshot(ctx, tmp, pack / "proxy-480.mp4", "proxy"))
        original, od = same_media(media_snapshot(ctx, tmp, reference, "source-excerpts"),
                                 media_snapshot(ctx, tmp, pack / "original-excerpts-360.mp4", "excerpts"))
        return proposed and original, f"proposed {proposed}: {pd}; original {original}: {od}"
    except Exception as exc:
        return False, f"preview comparison failed: {type(exc).__name__}: {str(exc)[:140]}"


def browser_probe(ctx, v, edl):
    tmp = checklib.tempdir("d8-browser-")
    try:
        pack = tmp / "pack"
        shutil.copytree(ctx.path(daylib.rel(v)), pack)
        expected = {"sections": SECTIONS, "edl": edl, "rules": [{"rule": r} for r in RULES], "excerpts": ctx.json(daylib.rel(v, "excerpts.json"), {}),
                    "zones": ctx.json("05-brand/safe-zones.json", {})}
        argv, env = isolated(tmp, ["python3", "-c", BROWSER, str(pack), json.dumps(expected), str(tmp)])
        c = ctx.sh(argv, timeout=60 + 10 * len(edl.get("cuts", [])), env=env, cwd=tmp, cache=False)
        result = c.json() if c.ok else {"errors": [f"browser exit {c.rc}"]}
        media_ok, detail = preview_media(ctx, tmp, pack, edl, expected["excerpts"])
        result.setdefault("checks", {})["media"] = media_ok
        result["media_detail"] = detail
        return result
    except Exception as exc:  # a missing browser or incomplete exercise is a failure
        return {"errors": [type(exc).__name__]}
    finally:
        checklib.rmtree(tmp)


def review_parts(ctx, v):
    parts = []
    t = ctx.text(daylib.rel(v, "review.html"))
    pg = Page()
    try:
        pg.feed(t or "")
        pg.close()
        parsed = True
    except Exception:  # noqa: BLE001 - an unparsable page is not offline-proven
        parsed = False
    ext = [f"<{tag} {k}={u[:40]}>" for tag, k, u in pg.urls if ABS.match(u) and not (tag == "a" and k == "href")]
    base = ctx.path(daylib.rel(v))
    styles = [(base, s) for s in pg.styles]
    for tag, key, url in pg.urls:
        f = local_file(base, url) if url and not urlsplit(url).scheme and not ABS.match(url) else None
        if f and ((tag == "script" and key == "src") or f.suffix.lower() == ".js"):
            pg.scripts.append(ctx.text(f))
        if f and f.suffix.lower() == ".css":
            styles.append((f.parent, ctx.text(f)))
    ext += style_assets(ctx, base, styles)
    ext += script_network(ctx, pg.scripts)
    loc = sorted({re.split(r"[?#]", u)[0] for _tag, _k, u in pg.urls if u and not ABS.match(u) and not NONLOCAL.match(u) and re.split(r"[?#]", u)[0]})
    gone = [u for u in loc if not local_file(base, u)]
    try:
        data = json.loads(pg.data) if pg._json_count == 1 else {}
    except ValueError:
        data = {}
    data = data if isinstance(data, dict) else {}
    edl = ctx.json(daylib.rel(v, "edl.json"), {}) or {}
    ec = [c for c in (edl.get("cuts") or []) if isinstance(c, dict)]
    dc = [c for c in (data.get("cuts") or []) if isinstance(c, dict)]
    off = [i for i, (a, b) in enumerate(zip(dc, ec)) if num(a.get("out_t")) is None or num(b.get("out_t")) is None or abs(a["out_t"] - b["out_t"]) > 0.05]
    rules = data.get("rules") if isinstance(data.get("rules"), list) else []
    browser = browser_probe(ctx, v, edl) if bool(t) and parsed and not ext and not gone else {}
    checks = browser.get("checks") or {}
    detail = f"canonical rules {rules_ok(rules)}; browser checks {checks}; media {browser.get('media_detail')}; errors {browser.get('errors', [])[:3]}"
    parts.append((f"{v} review.html is offline (all scripts and handlers scanned, network blocked and observed during interactions) and every local link resolves",
                  bool(t) and parsed and not ext and not gone and checks.get("offline") is True and checks.get("links_events") is True,
                  f"external {ext[:3]}; unresolved {gone[:3]}; {detail}"))
    parts.append((f"{v} review.html has every visible section (rights, proof, captions, compare, overlay, rules, privacy, QC, request, files)",
                  parsed and not (set(SECTIONS) - pg.ids) and checks.get("sections") is True, detail))
    parts.append((f"{v} review.html displays nine named rules and every cut of edl.json at the same time (0.05 s), each replayed in the browser 2 s either side",
                  rules_ok(rules) and len(dc) == len(ec) > 0 and not off and checks.get("replay") is True and checks.get("media") is True, detail))
    parts.append((f"{v} review.html has the IG and TikTok overlay crops and the 'restore the word at 00:12' request box",
                  bool(data.get("zones")) and checks.get("overlays") is True and checks.get("request") is True and checks.get("media") is True, detail))
    fsha = ctx.sha(daylib.rel(v, "final-9x16.mp4"))
    parts.append((f"{v} review.html names the digest of the final it describes, and it matches the bytes on disk",
                  bool(fsha) and data.get("final_sha256") == fsha, str(data.get("final_sha256"))[:16]))
    return parts


def pack_parts(ctx, v):
    d = ctx.path(daylib.rel(v))
    miss = [n for n in PACK if not local_file(d, n) or ctx.path(daylib.rel(v, n)).stat().st_size == 0]
    man = ctx.json(daylib.rel(v, "manifest.json"), {}) or {}
    outs = man.get("outputs")
    outs = outs if isinstance(outs, list) else []
    invalid, drift, named = [], [], set()
    for o in outs:
        if not isinstance(o, dict) or not isinstance(o.get("path"), str) or not o["path"]:
            invalid.append("malformed output")
            continue
        name = o["path"]
        p = d / name
        if (name in named or Path(name).is_absolute() or ".." in Path(name).parts or urlsplit(name).scheme
                or not p.resolve().is_relative_to(d.resolve()) or not p.is_file() or p.is_symlink()
                or not isinstance(o.get("sha256"), str) or not re.fullmatch(r"[0-9a-f]{64}", o["sha256"])):
            invalid.append(name)
        elif ctx.sha(p) != o["sha256"]:
            drift.append(name)
        named.add(name)
    on_disk = sorted(str(p.relative_to(d)) for p in d.rglob("*") if p.is_file()) if d.is_dir() else []
    unlisted = [p for p in on_disk if p != "manifest.json" and p not in named]
    ai = bool(man.get("ai_generated"))
    return [(f"{v} pack holds every SPEC 3.4 P4 file, every file in the pack is a manifest output, and every manifest output re-hashes",
             not miss and bool(outs) and not invalid and not drift and not unlisted,
             f"missing {miss}; invalid outputs {invalid[:4]}; changed since manifest {drift}; not in manifest {unlisted[:4]}; {len(outs)} outputs"),
            (f"{v} post-checklist.md carries the AI label step when ai_generated is true", (not ai) or "AI label" in ctx.text(daylib.rel(v, "post-checklist.md")), f"ai_generated {ai}")]


def change_parts(ctx):
    m1, m2, m3 = (ctx.sha(daylib.rel(v, "manifest.json")) for v in ("v1", "v2", "v3"))
    c2 = ctx.json(f"{daylib.DAY}/change-request-v2.json", {}) or {}
    c3 = ctx.json(f"{daylib.DAY}/change-request-v3.json", {}) or {}
    w2, w3 = num(c2.get("wall_s")), num(c3.get("wall_s"))
    have = all(isinstance(m, str) and re.fullmatch(r"[0-9a-f]{64}", m) for m in (m1, m2, m3))
    ok2 = (have and c2.get("from_version") == 1 and c2.get("to_version") == 2 and w2 is not None and 0 < w2 <= 600
           and c2.get("v1_manifest_sha256") == m1 and c2.get("v2_manifest_sha256") == m2 and c2.get("v1_unchanged") is True)
    # change-request files name the from-version manifest v1_manifest_sha256 and the to-version manifest v2_manifest_sha256
    ok3 = (have and c3.get("from_version") == 2 and c3.get("to_version") == 3 and w3 is not None and 0 < w3 <= 300
           and c3.get("v1_manifest_sha256") == m2 and c3.get("v2_manifest_sha256") == m3 and c2.get("v1_manifest_sha256") == m1
           and c3.get("v1_unchanged") is True and isinstance(c3.get("resolved"), list) and bool(c3["resolved"]))
    return [("a change request made v2 from v1 in 10 minutes or less and v1 is byte-for-byte intact (manifest hashes on record equal the files now)", ok2,
             f"from/to {c2.get('from_version')}/{c2.get('to_version')}; wall {c2.get('wall_s')} s; v1 hash match {c2.get('v1_manifest_sha256') == m1}; v2 hash match {c2.get('v2_manifest_sha256') == m2}"),
            ("a one-caption change made v3 from v2 in 5 minutes or less ('restore the word at 00:08'), v1 and v2 intact", ok3,
             f"from/to {c3.get('from_version')}/{c3.get('to_version')}; wall {c3.get('wall_s')} s; {len(c3.get('resolved') or [])} resolved; "
             f"v2 hash match {c3.get('v1_manifest_sha256') == m2}; v3 hash match {c3.get('v2_manifest_sha256') == m3}; v1 intact {c2.get('v1_manifest_sha256') == m1}")]


def approval_part(ctx):
    """Re-runs cut.seeded.approval_demo here against copies in a scratch root (its rehearsal store and its output file stay in the scratch root)."""
    from cut import seeded
    tmp = checklib.tempdir("d8-approval-")
    try:
        for rel in ("02-stack/budget.json", "02-stack/versions.lock.json", "05-brand/people.json"):
            (tmp / rel).parent.mkdir(parents=True, exist_ok=True)
            shutil.copy(ctx.path(rel), tmp / rel)
        for v in ("v1", "v2"):
            dst = tmp / daylib.DAY / v
            dst.mkdir(parents=True)
            for n in ("manifest.json", "final-9x16.mp4", "cover.png", "caption-ig.txt"):
                shutil.copy(ctx.path(daylib.rel(v, n)), dst / n)
        day = int(re.search(r"day(\d+)$", daylib.DAY).group(1))
        ad = seeded.approval_demo(day, tmp)
        allowed = [s.get("allowed") for s in ad.get("steps", [])]
        ok = (allowed == [True, False, False, False, True, False] and ad.get("digests_differ") is True and "payload.final_sha256" in (ad.get("changed_fields") or [])
              and ad.get("tick_follows_ledger_only") is True)
        detail = f"allowed {allowed}; digests differ {ad.get('digests_differ')}; changed {len(ad.get('changed_fields') or [])} fields; tick follows ledger {ad.get('tick_follows_ledger_only')}"
    except Exception as exc:  # noqa: BLE001 - a demo that cannot run proves nothing
        ok, detail = False, f"{type(exc).__name__}: {str(exc)[:120]}"
    finally:
        checklib.rmtree(tmp)
    return ("approval demo re-run here on copies of v1 and v2: v1 approved by a person, then refused for v2 before and after it is registered, v1 refused once v2 "
            "exists, v2 allowed by its own reply, and the tick follows the ledger", ok, detail)


def scratch_root(ctx, tmp):
    """A scratch engine root: code, brand, stack, templates and the raw footage are links to the real ones; data, the transcript cache and the v1 pack are copies."""
    for d in ("bin", "00-research", "01-plan", "02-stack", "03-pipelines", "04-agents", "05-brand", "06-templates", "08-audit"):
        if ctx.path(d).exists():
            os.symlink(ctx.path(d), tmp / d)
    shutil.copytree(ctx.path("data"), tmp / "data")
    (tmp / "assets" / "renders" / "day-01").mkdir(parents=True)
    os.symlink(ctx.path("assets/raw"), tmp / "assets" / "raw")
    for extra in ("INDEX.json",):
        if ctx.path(f"assets/{extra}").is_file():
            shutil.copy(ctx.path(f"assets/{extra}"), tmp / "assets" / extra)
    shutil.copytree(ctx.path("assets/renders/day-01/_cache"), tmp / "assets" / "renders" / "day-01" / "_cache")
    work = tmp / "assets/renders/day-01/v1"
    work.mkdir()
    for name in ("plan.json", "ingest.json"):
        shutil.copy(ctx.path(f"assets/renders/day-01/v1/{name}"), work / name)
    shutil.copytree(ctx.path(daylib.rel("v1")), tmp / daylib.DAY / "v1")
    return tmp


def pack_snapshot(day):
    packs = {}
    for pack in sorted(day.glob("v*")):
        if not re.fullmatch(r"v\d+", pack.name) or not pack.is_dir():
            continue
        files = {}
        for p in sorted(pack.rglob("*")):
            if p.is_symlink():
                raise ValueError("pack contains a symlink")
            if p.is_file():
                files[p.relative_to(pack).as_posix()] = ctx_sha(p)
        packs[pack.name] = files
    return packs


def restoration_target(base):
    candidates = [(abs(c["out_t"] - 8), r) for c in base.get("cuts", []) for r in base.get("removed", [])
                  if r.get("words") and abs(c["src_before"] - r["src_s"]) <= 0.001]
    return min(candidates, key=lambda c: c[0])[1] if candidates else None


def restoration_ok(base, new, vtt):
    """Resolve the nearest removed spoken stretch to 00:08 from the pre-revision edit, not its receipt."""
    target = restoration_target(base)
    if target is None:
        return False
    old, added = (base.get("settings") or {}).get("restore_src", []), (new.get("settings") or {}).get("restore_src", [])
    if (not any(num(x) is not None and abs(x-target["src_s"]) <= 0.001 for x in added)
            or any(num(x) is not None and abs(x-target["src_s"]) <= 0.001 for x in old)):
        return False
    def tokens(t):
        return re.findall(r"\w+", t.casefold())
    def seconds(t):
        h, m, s = t.split(":")
        return 3600 * int(h) + 60 * int(m) + float(s)
    cues = [(seconds(s), seconds(e), tokens(text)) for s, e, text in re.findall(
        r"(\d+:\d{2}:\d{2}\.\d+) --> (\d+:\d{2}:\d{2}\.\d+)[^\n]*\n(.*?)(?=\n\s*\n|\Z)", vtt, re.S)]
    for w in target["words"]:
        if any(r["src_s"] < w["e"] and r["src_e"] > w["s"] for r in new.get("removed", [])):
            return False
        matches = [n for n in new.get("words", []) if tokens(n["w"]) == tokens(w["w"])
                   and abs(n["src_s"]-w["s"]) <= 0.005 and abs(n["src_e"]-w["e"]) <= 0.005]
        if len(matches) != 1:
            return False
        n = matches[0]
        segments = [s for s in new.get("segments", []) if s["src_in"] <= w["s"] and s["src_out"] >= w["e"]
                    and abs(n["s"] - (s["out_in"] + w["s"] - s["src_in"])) <= 0.005
                    and abs(n["e"] - (s["out_in"] + w["e"] - s["src_in"])) <= 0.005]
        if not segments or not any(s-0.005 <= n["s"] < e and any(ts[i:i+len(tokens(w["w"]))] == tokens(w["w"])
                                   for i in range(len(ts))) for s, e, ts in cues):
            return False
    return True


def revision_reference(ctx, base, edl, ver):
    """Freeze the requested source words before running the producer; never learn them from its revised EDL."""
    try:
        inputs = ctx.json(base / "inputs.json", {})
        src, tr = inputs["source"], inputs["transcript_ref"]
        source = local_file(ctx.path("assets/raw/day-01"), src["file"])
        cache = local_file(ctx.root, tr["cache"])
        if not source or ctx.sha(source) != src["sha256"] or not cache or ctx.sha(cache) != tr["cache_sha256"]:
            return None
        if ver == 2:
            from cut import takes
            mapped, _ = takes.map_takes(ctx.json(cache), inputs["script"]["lines"])
            take = next(t for t in mapped if t["id"] == "L3-t3")
            words = [take["words"][a["h"]] for a in take["align"]["items"] if a["h"] is not None]
        else:
            words = (restoration_target(edl) or {}).get("words", [])
        return {"source": source, "sha256": src["sha256"], "words": words} if words else None
    except (OSError, ValueError, KeyError, TypeError, StopIteration):
        return None


def revision_media(ctx, tmp, base, new, edl, reference):
    """Match decoded speech and footage to the frozen source, with the old render as a negative control."""
    if not reference:
        return False, "requested source words could not be resolved before revision"
    try:
        import numpy as np
        source = reference["source"]
        if ctx_sha(source) != reference["sha256"]:
            return False, "source changed during revision"
        work = tmp / ("measure-" + new.name)
        work.mkdir()
        def decode(path, name, *args):
            dst = work / name
            c = scratch_sh(ctx, tmp, ["ffmpeg", "-nostdin", "-v", "error", "-xerror", "-y", *args[:2], "-i", path,
                                     *args[2:], dst], timeout=120, cache=False)
            if not c.ok or not dst.is_file() or not dst.stat().st_size:
                raise ValueError("media sample did not decode")
            return dst
        def audio(path, name):
            return np.fromfile(decode(path, name, "-ss", "0", "-vn", "-ac", "1", "-ar", "16000", "-f", "f32le"), dtype="<f4").astype(float)
        raw, revised, previous = (audio(p, n) for p, n in ((source, "source.pcm"), (new / "final-9x16.mp4", "new.pcm"),
                                                         (base / "final-9x16.mp4", "base.pcm")))
        def correlation(a, b):
            a, b = a - a.mean(), b - b.mean()
            norm = np.linalg.norm(a) * np.linalg.norm(b)
            return float(np.dot(a, b) / norm) if norm > 1e-10 else -1.0
        def speech(samples, start, target):
            a, b = round(start * 16000), round(start * 16000) + len(target)
            margin = 640  # 40 ms for AAC delay/resampling; the requested word itself must match.
            if a < 0 or b > len(samples) or len(target) < 160 or np.std(target) < 1e-5:
                return -1.0
            region = samples[max(0, a-margin):min(len(samples), b+margin)]
            t = target - target.mean()
            sums = np.r_[0.0, np.cumsum(region)]
            sq = np.r_[0.0, np.cumsum(region**2)]
            n = len(t)
            energy = np.maximum(0, sq[n:]-sq[:-n]-(sums[n:]-sums[:-n])**2/n)
            return float(np.max(np.correlate(region, t, "valid") / np.maximum(1e-12, np.sqrt(energy)*np.linalg.norm(t))))
        mapped, audio_scores = [], []
        for w in reference["words"]:
            matches = [n for n in edl.get("words", []) if rule_text(n["w"]) == rule_text(w["w"])
                       and abs(n["src_s"]-w["s"]) <= 0.005 and abs(n["src_e"]-w["e"]) <= 0.005]
            if len(matches) != 1:
                return False, "requested word missing or duplicated in revised mapping"
            n = matches[0]
            segments = [s for s in edl.get("segments", []) if s["src_in"] <= w["s"] and s["src_out"] >= w["e"]
                        and abs(n["s"]-(s["out_in"]+w["s"]-s["src_in"])) <= 0.005
                        and abs(n["e"]-(s["out_in"]+w["e"]-s["src_in"])) <= 0.005]
            if len(segments) != 1 or n["e"] <= n["s"]:
                return False, "requested word has no unique source-to-output mapping"
            target = raw[round(w["s"]*16000):round(w["e"]*16000)]
            audio_scores.append((speech(revised, n["s"], target), speech(previous, n["s"], target)))
            mapped.append((w, n, segments[0]))
        if not all(a >= 0.90 for a, _ in audio_scores) or not any(a-b >= 0.05 for a, b in audio_scores):
            return False, f"source speech match/old-render distinction failed ({min(a for a, _ in audio_scores):.3f})"
        # Daily-v1's borders expose footage outside the caption, day-label and motion-block regions.
        mask = np.ones((192, 108), dtype=bool)
        mask[24:150, :96] = False
        def frame(path, at, name, transform=""):
            p = decode(path, name, "-ss", f"{at:.6f}", "-an", "-frames:v", "1", "-vf",
                       transform + "scale=108:192:flags=area,format=gray", "-f", "rawvideo")
            pixels = np.fromfile(p, dtype=np.uint8).reshape(192, 108).astype(float)
            # Remove the row-wise dark scrim without erasing spatial detail.
            for row, keep in zip(pixels, mask):
                row -= row[keep].mean()
                row /= max(1e-6, row[keep].std())
            return pixels[mask]
        scores = []
        for i in sorted({0, len(mapped)//2, len(mapped)-1}):
            w, n, s = mapped[i]
            at, src_at = (n["s"]+n["e"])/2, (w["s"]+w["e"])/2
            z, duration = s["zoom"], edl["duration"]
            if num(z) is None or z < 1 or num(duration) is None or duration <= 0:
                return False, "invalid footage transform"
            width = int(1080*(1+0.16*at/duration)/2)*2
            transform = (f"crop=w=trunc(iw/{z}/2)*2:h=trunc(ih/{z}/2)*2,scale=1080:1920:flags=lanczos,"
                         f"scale={width}:-2:flags=bicubic,crop=1080:1920,")
            actual = frame(new / "final-9x16.mp4", at, f"new-{i}.gray")
            old = frame(base / "final-9x16.mp4", at, f"old-{i}.gray")
            refs = [frame(source, src_at+shift/30, f"source-{i}-{shift}.gray", transform) for shift in (-1, 0, 1)]
            scores.append((max(correlation(actual, r) for r in refs), max(correlation(old, r) for r in refs)))
        # Speech proves the revision changed; stationary source footage can match both renders.
        old_matches = all(b >= 0.90 for _, b in scores)
        ok = all(a >= 0.90 for a, _ in scores) and (old_matches or any(a-b >= 0.05 for a, b in scores))
        return ok, f"source speech {min(a for a, _ in audio_scores):.3f}; source frames {min(a for a, _ in scores):.3f}; frames distinguish old render {any(a-b >= 0.05 for a, b in scores)}"
    except Exception as exc:
        return False, f"media comparison failed: {type(exc).__name__}"


EDL_REPLAY_CHILD = '''import json, runpy, sys
from pathlib import Path
root, version, output = Path(sys.argv[1]), sys.argv[2], Path(sys.argv[3])
sys.path.insert(0, str(root / "03-pipelines"))
from cut import edl as edlmod
built, build = [], edlmod.build_edl
def capture(*args, **kwargs):
    result = build(*args, **kwargs)
    built.append(result)
    return result
edlmod.build_edl = capture
sys.argv = [str(root / "bin/engine.py"), "--root", str(root), "cut", "replay", "--day", "01", "--version", version]
try:
    runpy.run_path(sys.argv[0], run_name="__main__")
except SystemExit as exc:
    if exc.code not in (None, 0):
        raise
if len(built) != 1:
    raise ValueError("cut replay did not rebuild exactly one EDL")
output.write_text(json.dumps(built[0], sort_keys=True))
'''


def edl_replay_part(ctx, tmp):
    name = "current engine cut replay rebuilds the canonical EDL from stored inputs offline, independently compared, packs intact"
    try:
        day = tmp / daylib.DAY
        before = pack_snapshot(day)
        ver = max(int(v[1:]) for v in before)
        canonical = json.loads((day / f"v{ver}/edl.json").read_text())
        work = tmp / f"edl-replay-v{ver}"
        work.mkdir()
        rebuilt = work / "rebuilt.json"
        c = scratch_sh(ctx, tmp, [sys.executable, "-c", EDL_REPLAY_CHILD, tmp, ver, rebuilt], timeout=600, cache=False)
        same = rebuilt.is_file() and json.loads(rebuilt.read_text()) == canonical
        intact = pack_snapshot(day) == before
        return name, bool(c.ok and same and intact), f"v{ver}; exit {c.rc}; independently identical EDL {same}; packs intact {intact}"
    except Exception as exc:
        return name, False, f"{type(exc).__name__}: {str(exc)[:160]}"


RENDER_CHILD = MASK_REPLAY + '''import json, sys
from pathlib import Path
sys.path.insert(0, sys.argv[1])
from cut import render
pack, plan, ingest, work, final, masks_file = map(Path, sys.argv[2:])
edl = json.loads((pack / "edl.json").read_text())
i = json.loads(ingest.read_text())
masks = json.loads(masks_file.read_text())
kw = {"masker": lambda clip: replay_masks(clip, masks, work / "mask-replay")} if masks else {}
render.render_final(edl, json.loads(plan.read_text()), Path(i["video"]), Path(i["audio48"]), work, final, **kw)
'''


def stop_child(p):
    if p is not None and p.poll() is None:
        if os.getpgid(p.pid) != p.pid:
            raise RuntimeError("render child is not its process group leader")
        os.killpg(p.pid, signal.SIGKILL)
        p.wait(timeout=30)


def render_process(ctx, tmp, argv, env, log, timeout):
    from _lib import envsafe
    from verify.ctx import Cmd
    start = time.monotonic()
    p = None
    timed_out = False
    try:
        with log.open("w") as output:
            p = subprocess.Popen(argv, env=envsafe.tool_env({**os.environ, **env}), cwd=tmp, stdin=subprocess.DEVNULL,
                                 stdout=output, stderr=subprocess.STDOUT, start_new_session=True)
            try:
                p.wait(timeout=timeout)
            except subprocess.TimeoutExpired:
                timed_out = True
    finally:
        stop_child(p)
    c = Cmd(argv, p.returncode, log.read_text(errors="replace"), time.monotonic()-start, timed_out=timed_out)
    ctx.commands.append(c.record())
    return c


def scratch_sh(ctx, tmp, argv, **kw):
    argv, env = isolated(tmp, argv)
    return ctx.sh(argv, env=env, cwd=tmp, **kw)


def recovery_part(ctx, tmp):
    name = "independently killed render leaves no final; same-EDL replay matches frozen canonical audio and frames in one file, no partials or external/model calls"
    p = None
    try:
        day = tmp / daylib.DAY
        packs = pack_snapshot(day)
        ver = max(int(v[1:]) for v in packs)
        pack, work = day / f"v{ver}", tmp / "assets/renders/day-01" / f"v{ver}"
        edl_hash = ctx_sha(pack / "edl.json")
        inputs_hash = {n: ctx_sha(work / n) for n in ("plan.json", "ingest.json")}
        sc = tmp / "recovery-independent"
        out = sc / "out"
        out.mkdir(parents=True)
        final, stage = out / "final-9x16.mp4", sc / "work/staging"
        child = sc / "render.py"
        child.write_text(RENDER_CHILD)
        canonical = pack / "final-9x16.mp4"
        red = ctx.json(pack / "redactions.json", {}) or {}
        masks = red.get("masks", [])
        if not isinstance(masks, list) or (masks and red.get("video_sha256") != ctx_sha(canonical)):
            raise ValueError("render masks are malformed or not bound to canonical bytes")
        masks_file = sc / "masks.json"
        masks_file.write_text(json.dumps(masks))
        expected_media = media_fingerprint(ctx, tmp, canonical, "recovery-expected") if canonical.is_file() else None
        argv, env = isolated(tmp, [sys.executable, child, tmp / "03-pipelines", pack, work / "plan.json", work / "ingest.json", sc / "work", final, masks_file], render_server=True)
        from _lib import envsafe
        with (sc / "killed.log").open("w") as log:
            p = subprocess.Popen(argv, env=envsafe.tool_env({**os.environ, **env}), cwd=tmp, stdin=subprocess.DEVNULL,
                                 stdout=log, stderr=subprocess.STDOUT, start_new_session=True)
            start = time.monotonic()
            while p.poll() is None and time.monotonic() - start < 300:
                if any(f.is_file() and f.stat().st_size > 0 for f in stage.glob("*.partial*")):
                    break
                time.sleep(0.1)
            active = p.poll() is None and any(f.is_file() and f.stat().st_size > 0 for f in stage.glob("*.partial*"))
            if not active:
                raise RuntimeError("no active render with partial media observed")
            stop_child(p)
            killed = p.returncode == -signal.SIGKILL and not final.exists() and not list(out.iterdir())
        replay = render_process(ctx, tmp, argv, env, sc / "replay.log", 1500)
        files = sorted(f.name for f in out.iterdir())
        partials = list(sc.rglob("*.partial*"))
        probe_ctx = SimpleNamespace(path=ctx.path, sha=ctx.sha, sh=lambda argv, **kw: scratch_sh(ctx, tmp, argv, **kw))
        probe = checklib.probe(probe_ctx, final)
        duration = float((probe or {}).get("format", {}).get("duration", 0))
        expected = json.loads((pack / "edl.json").read_text())["duration"]
        decode_argv, decode_env = isolated(tmp, ["ffmpeg", "-nostdin", "-v", "error", "-xerror", "-i", str(final), "-map", "0:v:0", "-map", "0:a:0", "-f", "null", "-"])
        decode = ctx.sh(decode_argv, env=decode_env, timeout=900, cwd=tmp, cache=False)
        matches, media_detail = False, "canonical reference absent or replay did not decode"
        if expected_media is not None and decode.ok and not decode.out.strip():
            recovered = media_fingerprint(ctx, tmp, final, "recovery-actual")
            matches = recovered == expected_media
            media_detail = f"full decoded frames {recovered[0] == expected_media[0]}; audio {recovered[1] == expected_media[1]}"
        intact = (pack_snapshot(day) == packs and ctx_sha(pack / "edl.json") == edl_hash
                  and all(ctx_sha(work / n) == h for n, h in inputs_hash.items()))
        ok = (killed and replay.ok and files == ["final-9x16.mp4"] and final.is_file() and final.stat().st_size > 0
              and not partials and not stage.exists() and checklib.video_stream(probe or {}) and checklib.audio_stream(probe or {})
              and duration > 0 and abs(duration-expected) < 0.1 and decode.ok and not decode.out.strip() and matches and intact)
        return name, bool(ok), f"SIGKILL verified {killed}; replay exit {replay.rc}; files {files}; decode {decode.ok}; duration {duration}; media {matches}: {media_detail}; inputs intact {intact}"
    except Exception as exc:
        return name, False, f"{type(exc).__name__}: {str(exc)[:160]}"
    finally:
        stop_child(p)


def retime_parts(ctx):
    """Re-time a two-step change request and a kill-and-replay in a scratch root, measured by this check's clock."""
    parts = []
    tmp = checklib.tempdir("d8-retime-")
    eng = [sys.executable, str(tmp / "bin/engine.py"), "--root", str(tmp)]
    try:
        scratch_root(ctx, tmp)
        day = tmp / daylib.DAY
        for ver, note, limit in ((2, "use L3-t3", 600), (3, "restore the word at 00:08", 300)):
            before = pack_snapshot(day)
            base = day / f"v{ver - 1}"
            edl_base = json.loads((base / "edl.json").read_text())
            reference = revision_reference(ctx, base, edl_base, ver)
            argv, env = isolated(tmp, eng + ["cut", "revise", "--day", "01", "--note", note], render_server=True)
            t0 = time.monotonic()
            c = render_process(ctx, tmp, argv, env, tmp / f"revise-v{ver}.log", limit + 600)
            wall = time.monotonic() - t0
            after = pack_snapshot(day)
            intact = all(after.get(v) == hashes for v, hashes in before.items())
            new = day / f"v{ver}"
            cr = {}
            try:
                cr = json.loads((day / f"change-request-v{ver}.json").read_text())
            except (OSError, ValueError):
                pass
            fin_new = new / "final-9x16.mp4"
            edl_new = json.loads((new / "edl.json").read_text()) if (new / "edl.json").is_file() else {}
            made = fin_new.is_file() and ctx_sha(fin_new) != before.get(base.name, {}).get("final-9x16.mp4")
            if ver == 2:
                pn, pb = edl_new.get("picked_takes") or [], edl_base.get("picked_takes") or []
                changed = "L3-t3" in pn and pn != pb
                what = "the requested L3-t3 take is present in decoded audio and frames and in the EDL"
            else:
                changed = restoration_ok(edl_base, edl_new, (new / "captions.vtt").read_text() if (new / "captions.vtt").is_file() else "")
                what = "the independently resolved removed word at 00:08 is restored in decoded media, source segments and timed captions"
            media_ok, media_detail = revision_media(ctx, tmp, base, new, edl_new, reference)
            vp = ctx_verify(new)
            parts.append((f"v{ver} made by `engine cut revise` in a scratch root in {limit} s or less, timed by this check (limit {limit} s): {what}; new pack verifies, v{ver - 1} untouched, a new file",
                          c.ok and wall <= limit and made and changed and media_ok and vp and intact and cr.get("v1_unchanged") is True,
                          f"exit {c.rc}; wall {wall:.2f} s (pipeline says {cr.get('wall_s')}); new final {made}; change shown {changed}; media {media_ok}: {media_detail}; pack verifies {vp}; independently intact {intact}"))
    except Exception as exc:  # noqa: BLE001 - a timing run that cannot run proves nothing
        parts.append(("v2, v3 and the kill-and-replay re-timed in a scratch root", False, f"{type(exc).__name__}: {str(exc)[:160]}"))
    finally:
        parts.append(edl_replay_part(ctx, tmp))
        parts.append(recovery_part(ctx, tmp))
        checklib.rmtree(tmp)
    return parts


def ctx_sha(p):
    h = hashlib.sha256()
    with p.open("rb") as f:
        for block in iter(lambda: f.read(1024 * 1024), b""):
            h.update(block)
    return h.hexdigest()


def ctx_verify(pack):
    from cut import run as runmod
    try:
        return bool(runmod.verify_pack(pack).get("ok"))
    except Exception:  # noqa: BLE001
        return False


def pipeline_tests(ctx):
    tmp = checklib.tempdir("d8-tests-")
    try:
        scratch_root(ctx, tmp)
        def sh(argv, **kw):
            argv, env = isolated(tmp, argv, render_server=True)
            return ctx.sh(argv, env=env, cwd=tmp, **kw)
        return checklib.pytest_part(SimpleNamespace(sh=sh), "pytest 03-pipelines/cut/tests (revise, replay, pack, review page)",
                                   "03-pipelines/cut/tests", min_tests=20, require=D8_REQUIRED)
    except Exception as exc:
        return "cut pipeline tests in scratch", False, type(exc).__name__
    finally:
        checklib.rmtree(tmp)


def run(ctx):
    parts = []
    vs = daylib.versions(ctx)
    parts.append(("Day 1 has the v1 and v2 pack folders (rubric: D checks run on v1 and v2; every version present is measured; the one-caption change is checked below)", "v1" in vs and "v2" in vs, str(vs)))
    for v in vs:
        parts.extend(pack_parts(ctx, v))
        parts.extend(review_parts(ctx, v))
    parts.extend(change_parts(ctx))
    f1, f2 = ctx.sha(daylib.rel("v1", "final-9x16.mp4")), ctx.sha(daylib.rel("v2", "final-9x16.mp4"))
    parts.append(("v1 and v2 are different files: an approval bound to v1's bytes cannot cover v2", bool(f1) and bool(f2) and f1 != f2, f"{str(f1)[:12]} vs {str(f2)[:12]}"))
    if "v1" in vs and "v2" in vs:
        parts.append(approval_part(ctx))
    else:
        parts.append(("approval demo re-run here on copies of v1 and v2", False, f"needs v1 and v2; have {vs}"))
    rt = ctx.json(f"{daylib.DAY}/recovery-test.json", {}) or {}
    rp, ak = rt.get("replay", {}) or {}, rt.get("after_kill", {}) or {}
    er = rt.get("edl_replay") or {}
    parts.append(("recovery-test.json on record (written by `engine cut recover`) shows a killed render leaves no final, and the replay one canonical file: nothing partial left, same EDL, no model call",
                  rt.get("ok") is True and ak.get("final_exists") is False and rp.get("files_in_out_dir") == ["final-9x16.mp4"] and not rp.get("partials_left")
                  and rp.get("decodes") is True and er.get("identical_edl") is True and er.get("model_calls") == 0,
                  f"kill exit {ak.get('exit')}, replay files {rp.get('files_in_out_dir')}, edl identical {er.get('identical_edl')}"))
    parts.extend(retime_parts(ctx))
    parts.append(pipeline_tests(ctx))
    return checklib.human(ctx, parts, record_ids=("D8-timed-review",), pending_extra=("the timed review requires a person",),
                          who="a reviewer who did not build the pack, plus a second person with a stopwatch")
