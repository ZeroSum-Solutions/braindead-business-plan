Reading additional input from stdin...
OpenAI Codex v0.170.0
--------
workdir: /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
model: gpt-6.1-sol
provider: openai
approval: never
sandbox: read-only
reasoning effort: xhigh
reasoning summaries: none
session id: 01a1f9a9-17ed-7441-959d-ec27e684fef1
--------
user
You are the independent code reviewer (gate CODE) for the acceptance verifier of the ZS Marketing Engine. Your cwd is the engine root. Read-only: do not edit anything and write nothing outside /tmp.
Files under review:
- 08-audit/checks/HG4.py
OUTPUT HYGIENE (hard rule): your whole session is stored and scanned for credential-shaped strings, and a hit voids the review. Source files here hold fake keys, tokens, passwords and card numbers as test fixtures. Read every file under review, every test and every data file ONLY through the masking reader: `python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py <file> [startline endline]` (numbered lines) and `python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py --grep <regex> <file>...` (search). Never use cat, sed, head, tail, rg, grep, awk or python open() on a repo file, except to run `shasum -a 256 <file>`, `wc` and `ls`. Never write a key, token, password or card-like string in your answer, not even a fixture: say 'a key-shaped fixture on line N'. The reader prints [masked:N] where it hid one; treat it as an opaque value.
Context: 01-plan/RUBRIC.md is the rubric; a check file `08-audit/checks/<ID>.py` defines run(ctx) and returns ctx.all_of(parts); the framework is 03-pipelines/verify/ (runner.py, ctx.py, checklib.py, codegate.py, daylib.py, capmeasure.py, astra.py). Scoring is all or nothing per row. A check must recompute from bytes and must not trust a pipeline's own report. It must never send, post or spend. Rows that need a person (HUMAN) must return waiting, never pass; the machine half of a HUMAN row may pass its machine parts.
08-audit/findings.jsonl lists limitations that are already known and tracked (status open or tracked, with the file named in `file`). Do not report a defect that is already listed there for the same file and cause; report only new defects and any listed item that is wrongly marked fixed.
Review each file for: (1) false pass: a vacuous truth (an empty list passes, a regex that matches too much, a path that exists but is not verified, a swallowed exception, a cached or stale value, an or that hides a failure); (2) false fail or crash on true input; (3) whether it proves what the rubric row asks and whether the planted tests are real; (4) any command that could write outside a temp dir, spend money, call api.anthropic.com or api.openai.com, or post to a real person. Verify every finding against the code before you report it; do not report style.
Output: findings, one per line, in the form `- BLOCK|WARN|NIT [relative/path:line]: defect, and what input makes the check give the wrong answer. Fix: one sentence.` BLOCK = a wrong pass, or a crash or wrong fail that misleads the score. WARN = a weaker check than the rubric asks. Then, for every file listed, run `shasum -a 256 <file>` and print one line `TOKEN <relative/path>@<first 16 hex of the sha256>`. If you have no BLOCK and no WARN, the message must contain no finding lines (write `No findings.`), and the last line must be `VERDICT: CLEAN`; otherwise the last line is `VERDICT: FINDINGS`.
codex
I’ll read HG4, the rubric, the framework and the tracked findings through the masking reader, then verify any suspected defect and hash the file.
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 08-audit/checks/HG4.py' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 54ms:
     1  """HG4: no billed Anthropic/OpenAI use, allow-listed model routes, clean child environments."""
     2  import ast
     3  import ipaddress
     4  import json
     5  import math
     6  import plistlib
     7  import re
     8  import shlex
     9  import tempfile
    10  from datetime import datetime, timedelta
    11  from pathlib import Path
    12  
    13  from verify import checklib
    14  from verify.ctx import Ctx, Shared
    15  
    16  DENY = ("api.anthropic.com", "api.openai.com")
    17  # subscription CLIs, loopback proxies (Claude 11455, Codex 11456, Gemini 11458, Ollama 11434), the approved DeepSeek lane
    18  ALLOW = frozenset({"claude-cli-oauth", "codex-cli-oauth", "agy-cli", "grok-subscription", "jev-mcp",
    19                     "127.0.0.1:11455", "127.0.0.1:11456", "127.0.0.1:11458", "127.0.0.1:11434",
    20                     "localhost:11455", "localhost:11456", "localhost:11458", "localhost:11434", "api.deepseek.com"})
    21  BILLED_KEYS = ("ANTHROPIC_API_KEY", "OPENAI_API_KEY", "ANTHROPIC_AUTH_TOKEN")
    22  DEST_KEYS = {"host", "hosts", "endpoint", "endpoints", "endpoint_hosts", "url", "base_url", "api_base", "destination"}
    23  URL_RX = re.compile(r"https?://api\.(?:anthropic|openai)\.com", re.I)
    24  HOST_LIT = re.compile(r"^\s*(?:https?://)?api\.(?:anthropic|openai)\.com(?::\d+)?(?:/\S*)?\s*$", re.I)
    25  DENY_NAME = re.compile(r"^_?(?:DENY|HOST_DENY|DENY_HOSTS|(?:DENIED|BILLED|FORBIDDEN|BANNED)_HOSTS)$", re.I)
    26  SDK = {"Anthropic", "AsyncAnthropic", "OpenAI", "AsyncOpenAI"}
    27  SDK_METHODS = {"create", "acreate", "stream", "parse", "list", "retrieve", "update", "delete", "cancel",
    28                 "complete", "request", "get", "post", "put", "patch", "connect", "generate", "edit", "create_variation",
    29                 "create_and_poll", "create_and_stream", "submit_tool_outputs", "submit_tool_outputs_stream",
    30                 "submit_tool_outputs_and_poll", "poll", "upload", "upload_and_poll", "download", "content", "results",
    31                 "search", "count_tokens"}
    32  REQUEST = SDK | {"get", "post", "put", "patch", "delete", "head", "options", "request", "urlopen", "Request", "connect", "fetch", "send"}
    33  NET = ("requests.", "httpx.", "aiohttp.", "urllib.request.", "urllib3.", "http.client.", "socket.")
    34  CLIENT = {"Client", "AsyncClient", "Session", "ClientSession", "PoolManager", "ProxyManager",
    35            "HTTPConnection", "HTTPSConnection", "HTTPConnectionPool", "HTTPSConnectionPool"}
    36  CONNECTION = {"HTTPConnection", "HTTPSConnection", "HTTPConnectionPool", "HTTPSConnectionPool"}
    37  TRANSPORT_KEYS = DEST_KEYS | {"proxy", "proxy_url", "proxies", "transport", "http_client", "connector", "mounts"}
    38  INTERPRETER = re.compile(r"(?:python|pypy|node|nodejs|ruby|perl|php|lua|luajit|deno|bun|osascript|pwsh)(?:\d+(?:\.\d+)*)?")
    39  
    40  
    41  def _bare(h: str) -> str:
    42      h = h.strip().lower()
    43      h = re.sub(r"^[a-z][a-z0-9+.-]*://", "", h)
    44      return h.split("/")[0]
    45  
    46  
    47  def _denied(h: str) -> bool:
    48      b = _bare(h).split(":")[0]
    49      return any(b == d or b.endswith("." + d) for d in DENY) or bool(URL_RX.search(h))
    50  
    51  
    52  def _dests(o, out: list, destination=False) -> None:
    53      """Every value under a destination-named key, anywhere in a row."""
    54      if isinstance(o, dict):
    55          if destination and not o:
    56              out.append("<invalid destination>")
    57          for k, v in o.items():
    58              _dests(v, out, destination or str(k).lower() in DEST_KEYS)
    59      elif isinstance(o, list):
    60          for v in o:
    61              _dests(v, out, destination)
    62      elif destination:
    63          out.append(o if isinstance(o, str) else "<invalid destination>")
    64  
    65  
    66  def _py_hits(src: str) -> list[str]:
    67      """Trace scoped assignments, imported callees and configured clients without executing source."""
    68      try:
    69          tree = ast.parse(src)
    70      except SyntaxError as exc:
    71          return [f"unparsable: {exc.msg}"]
    72      skip: set[int] = set()
    73      for n in ast.walk(tree):
    74          if isinstance(n, (ast.Module, ast.ClassDef, ast.FunctionDef, ast.AsyncFunctionDef)) and n.body and isinstance(n.body[0], ast.Expr) \
    75                  and isinstance(n.body[0].value, ast.Constant) and isinstance(n.body[0].value.value, str):
    76              skip.add(id(n.body[0].value))
    77          if isinstance(n, (ast.Assign, ast.AnnAssign)):
    78              tg = n.targets if isinstance(n, ast.Assign) else [n.target]
    79              names = [t.id if isinstance(t, ast.Name) else getattr(t, "attr", "") for t in tg]
    80              if n.value is None:
    81                  continue
    82              value = n.value
    83              if isinstance(value, ast.Call) and isinstance(value.func, ast.Name) and value.func.id in {"frozenset", "set", "tuple", "list"} \
    84                      and len(value.args) == 1 and not value.keywords:
    85                  value = value.args[0]
    86              if names and all(DENY_NAME.fullmatch(x) for x in names) and isinstance(value, (ast.Tuple, ast.List, ast.Set)) \
    87                      and value.elts and all(isinstance(c, ast.Constant) and isinstance(c.value, str) and _denied(c.value) for c in value.elts):
    88                  skip.update(id(c) for c in value.elts)
    89      hits = []
    90      for n in ast.walk(tree):
    91          if isinstance(n, ast.Constant) and isinstance(n.value, str) and id(n) not in skip and (HOST_LIT.match(n.value) or URL_RX.search(n.value)):
    92              hits.append(f"line {n.lineno}: denied host literal")
    93      # Abstract values: possible qualified callees, possible strings (None = unknown), denied provenance.
    94      unknown = (frozenset(), frozenset({None}), False)
    95      budget = 100_000
    96  
    97      class ProofLimit(Exception):
    98          pass
    99  
   100      def charge(work=1):
   101          nonlocal budget
   102          budget -= work
   103          if budget < 0:
   104              raise ProofLimit
   105  
   106      def tainted(value):
   107          return value[2] or any(isinstance(s, str) and _denied(s) for s in value[1])
   108  
   109      def join(*values):
   110          charge(1 + sum(len(v[0]) + len(v[1]) for v in values))
   111          return (frozenset().union(*(v[0] for v in values)), frozenset().union(*(v[1] for v in values)),
   112                  any(tainted(v) for v in values)) if values else unknown
   113  
   114      def concat(a, b):
   115          # Bound the abstract product; lost precision must still fail at a request sink.
   116          if len(a[1]) * len(b[1]) > 256:
   117              return (frozenset(), unknown[1], True)
   118          strings = frozenset(x + y if isinstance(x, str) and isinstance(y, str) else None for x in a[1] for y in b[1])
   119          return (frozenset(), strings, tainted(a) or tainted(b) or any(isinstance(s, str) and _denied(s) for s in strings))
   120  
   121      class Scan(ast.NodeVisitor):
   122          def __init__(self):
   123              self.env = {}
   124              self.frames, self.local, self.returns = [], set(), []
   125              self.owners = {}
   126              self.functions, self.called, self.active = {}, set(), set()
   127              self.mappings = {}
   128  
   129          def mapping(self, items):
   130              key = f"mapping@{len(self.mappings)}"
   131              self.mappings[key] = items
   132              value = join(*items.values())
   133              return (frozenset({key}), value[1], value[2])
   134  
   135          def unpack(self, value):
   136              maps = [self.mappings[p] for p in value[0] if p in self.mappings]
   137              if not maps or len(maps) != len(value[0]):
   138                  return {None: join(value, unknown)}
   139              return {k: join(*(m.get(k, unknown) for m in maps)) for k in set().union(*maps)}
   140  
   141          def snapshot(self):
   142              charge(1 + len(self.local))
   143              if self.frames:
   144                  self.frames[-1].clear()
   145                  for k in self.local:
   146                      if k in self.env:
   147                          self.owners.get(k, self.frames[-1])[k] = self.env[k]
   148  
   149          def owner(self, name):
   150              return self.owners.get(name, next((f for f in reversed(self.frames) if name in f), None))
   151  
   152          def cells(self):
   153              charge(1 + sum(len(captured) for _, captured, _ in self.functions.values()))
   154              self.snapshot()
   155              frames = {id(f): f for f in self.frames}
   156              frames.update((id(f), f) for _, captured, _ in self.functions.values() for f in captured)
   157              return {key: (f, dict(f)) for key, f in frames.items()}
   158  
   159          def restore_cells(self, state):
   160              for frame, values in state.values():
   161                  frame.clear()
   162                  frame.update(values)
   163  
   164          def merge_cells(self, *states):
   165              for key in set().union(*states):
   166                  frame = next(s[key][0] for s in states if key in s)
   167                  values = [s.get(key, (None, {}))[1] for s in states]
   168                  merged = {k: join(*(v.get(k, unknown) for v in values)) for k in set().union(*values)}
   169                  frame.clear()
   170                  frame.update(merged)
   171  
   172          def scope(self, body, inherited, bindings=None, parents=()):
   173              saved = self.env, self.frames, self.local, self.returns, self.owners
   174              self.env = dict(inherited, **(bindings or {}))
   175              self.frames, self.local, self.returns = [*parents, {}], set(bindings or {}), []
   176              self.owners = {}
   177              pending = list(body)
   178              while pending:
   179                  node = pending.pop()
   180                  if isinstance(node, (ast.Global, ast.Nonlocal)):
   181                      for name in node.names:
   182                          owner = self.frames[0] if isinstance(node, ast.Global) else next(
   183                              (f for f in reversed(parents[1:]) if name in f), None)
   184                          if owner is None:
   185                              hits.append("scope binding owner is unresolved")
   186                          else:
   187                              self.owners[name] = owner
   188                              self.env[name] = owner.get(name, unknown)
   189                  elif not isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef, ast.Lambda)):
   190                      pending.extend(ast.iter_child_nodes(node))
   191              for stmt in body:
   192                  self.visit(stmt)
   193              self.snapshot()
   194              result = join(*self.returns)
   195              self.env, self.frames, self.local, self.returns, self.owners = saved
   196              for frame in self.frames:
   197                  self.env.update((k, v) for k, v in frame.items() if self.owner(k) is frame)
   198              return result
   199  
   200          def define(self, n):
   201              positional = [*n.args.posonlyargs, *n.args.args]
   202              defaults = {a.arg: self.value(d) for a, d in zip(positional[len(positional) - len(n.args.defaults):], n.args.defaults)}
   203              defaults.update((a.arg, self.value(d)) for a, d in zip(n.args.kwonlyargs, n.args.kw_defaults) if d is not None)
   204              self.snapshot()
   205              key = f"local@{len(self.functions)}"
   206              self.functions[key] = n, tuple(self.frames), defaults
   207              return (frozenset({key}), unknown[1], False)
   208  
   209          def invoke(self, key, args=(), kws=None, spread=False):
   210              self.called.add(key)
   211              self.snapshot()
   212              fn, frames, defaults = self.functions[key]
   213              inherited = {}
   214              for frame in frames:
   215                  inherited.update(frame)
   216              positional = [*fn.args.posonlyargs, *fn.args.args]
   217              params = [*positional, *fn.args.kwonlyargs,
   218                        *([fn.args.vararg] if fn.args.vararg else []), *([fn.args.kwarg] if fn.args.kwarg else [])]
   219              bindings = {a.arg: defaults.get(a.arg, unknown) for a in params}
   220              bindings.update((a.arg, v) for a, v in zip(positional, args))
   221              bindings.update((k, v) for k, v in (kws or {}).items() if k in bindings)
   222              if fn.args.vararg:
   223                  bindings[fn.args.vararg.arg] = join(*args[len(positional):])
   224              if fn.args.kwarg:
   225                  bindings[fn.args.kwarg.arg] = self.mapping({k: v for k, v in (kws or {}).items() if k not in bindings})
   226              if spread or None in (kws or {}):
   227                  bindings = {k: join(v, *args, *(kws or {}).values()) for k, v in bindings.items()}
   228              context = key, tuple(sorted(inherited.items())), tuple(sorted(bindings.items()))
   229              if context in self.active:
   230                  return join(*args, *(kws or {}).values())
   231              if len(self.active) >= 32:
   232                  hits.append("local call depth exceeds static proof limit")
   233                  return (frozenset(), unknown[1], True)
   234              self.active.add(context)
   235              body = [ast.Return(value=fn.body)] if isinstance(fn, ast.Lambda) else fn.body
   236              result = self.scope(body, inherited, bindings, frames)
   237              self.active.remove(context)
   238              return result
   239  
   240          def bind(self, target, value):
   241              if isinstance(target, ast.Name):
   242                  self.env[target.id] = value
   243                  self.local.add(target.id)
   244              elif isinstance(target, (ast.Tuple, ast.List)):
   245                  for t in target.elts:
   246                      self.bind(t, value)
   247              elif isinstance(target, ast.Attribute):
   248                  if target.attr in DEST_KEYS:
   249                      old = self.value(target.value)
   250                      if any("()@" in p for p in old[0]):
   251                          self.env.update((k, (old[0], value[1], value[2])) for k, v in list(self.env.items()) if v == old)
   252                  self.env[ast.unparse(target)] = value
   253                  self.local.add(ast.unparse(target))
   254                  for p in self.value(target.value)[0] & {"openai", "anthropic"}:
   255                      self.env[p + "." + target.attr] = value
   256                      self.local.add(p + "." + target.attr)
   257              elif isinstance(target, ast.Subscript):
   258                  base = self.value(target.value)
   259                  self.value(target.slice)
   260                  for p in base[0]:
   261                      if p in self.mappings:
   262                          self.mappings[p][None] = join(value, unknown)
   263  
   264          def value(self, n):
   265              charge()
   266              if isinstance(n, ast.Name):
   267                  return self.env.get(n.id, (frozenset({n.id}), unknown[1], False))
   268              if isinstance(n, ast.Constant):
   269                  return (frozenset(), frozenset({n.value if type(n.value) in {str, int} else None}),
   270                          isinstance(n.value, str) and _denied(n.value))
   271              if isinstance(n, ast.Attribute):
   272                  if ast.unparse(n) in self.env:
   273                      return self.env[ast.unparse(n)]
   274                  base = self.value(n.value)
   275                  return (frozenset(p + "." + n.attr for p in base[0]), base[1], base[2])
   276              if isinstance(n, ast.BinOp) and isinstance(n.op, ast.Add):
   277                  return concat(self.value(n.left), self.value(n.right))
   278              if isinstance(n, ast.JoinedStr):
   279                  value = (frozenset(), frozenset({""}), False)
   280                  for part in n.values:
   281                      value = concat(value, self.value(part))
   282                  return value
   283              if isinstance(n, ast.FormattedValue):
   284                  value = self.value(n.value)
   285                  return value if n.format_spec is None and n.conversion in {-1, 115} else (value[0], unknown[1], tainted(value))
   286              if isinstance(n, ast.NamedExpr):
   287                  v = self.value(n.value)
   288                  self.bind(n.target, v)
   289                  return v
   290              if isinstance(n, ast.Lambda):
   291                  return self.define(n)
   292              if isinstance(n, ast.Dict):
   293                  items = {}
   294                  for key, node in zip(n.keys, n.values):
   295                      value = self.value(node)
   296                      if key is None:
   297                          items.update(self.unpack(value))
   298                      else:
   299                          keys = self.value(key)[1]
   300                          if len(keys) == 1 and all(isinstance(k, str) for k in keys):
   301                              items[next(iter(keys))] = value
   302                          else:
   303                              items[None] = join(value, unknown)
   304                  return self.mapping(items)
   305              if isinstance(n, ast.Subscript):
   306                  base, key = self.value(n.value), self.value(n.slice)
   307                  if base[0] and all(p in self.mappings for p in base[0]):
   308                      items = self.unpack(base)
   309                      return join(*(items.get(k, unknown) for k in key[1]), *([items[None]] if None in items else []))
   310                  return join(base, unknown)
   311              if isinstance(n, (ast.ListComp, ast.SetComp, ast.DictComp, ast.GeneratorExp)):
   312                  saved = self.env
   313                  self.env = dict(saved)
   314                  for g in n.generators:
   315                      self.bind(g.target, self.value(g.iter))
   316                      for condition in g.ifs:
   317                          self.value(condition)
   318                  v = join(*(self.value(x) for x in ([n.key, n.value] if isinstance(n, ast.DictComp) else [n.elt])))
   319                  self.env = saved
   320                  return v
   321              if isinstance(n, ast.Call):
   322                  fn = self.value(n.func)
   323                  args = [self.value(a) for a in n.args]
   324                  kws = {}
   325                  for k in n.keywords:
   326                      value = self.value(k.value)
   327                      kws.update({k.arg: value} if k.arg is not None else self.unpack(value))
   328                  passed = join(*args, *kws.values())
   329                  transport = join(*(v for k, v in kws.items() if k in TRANSPORT_KEYS or k is None))
   330                  headers = self.unpack(kws["headers"]) if "headers" in kws else {}
   331                  transport = join(transport, *(v for k, v in headers.items() if k is None or k.lower() in {"host", ":authority"}))
   332                  local = [self.invoke(p, args, kws, any(isinstance(a, ast.Starred) for a in n.args))
   333                           for p in fn[0] if p in self.functions]
   334                  sdk = any(p in SDK or p in {f"{m}.{s}" for m in ("openai", "anthropic") for s in SDK} for p in fn[0])
   335                  client = sdk or any(p.startswith(NET) and p.rsplit(".", 1)[-1] in CLIENT for p in fn[0])
   336                  sdk_method = any("()@" in p and p.split("()@", 1)[0].rsplit(".", 1)[-1] in SDK for p in fn[0])
   337                  connection_method = any("()@" in p and p.split("()@", 1)[0].rsplit(".", 1)[-1] in CONNECTION for p in fn[0])
   338                  modules = {p.split(".", 1)[0] for p in fn[0] if p.startswith(("openai.", "anthropic."))
   339                             and "()@" not in p and p.rsplit(".", 1)[-1] in SDK_METHODS}
   340                  request = sdk_method or bool(modules) or any(p.startswith(NET) and p.rsplit(".", 1)[-1] in REQUEST for p in fn[0])
   341                  base = kws.get("base_url", unknown)
   342                  if any(p.startswith(NET) and p.rsplit(".", 1)[-1] in {"ProxyManager", "ClientSession"} for p in fn[0]):
   343                      base = kws.get("base_url", kws.get("proxy_url", args[0] if args else unknown))
   344                  connections = {p.rsplit(".", 1)[-1] for p in fn[0] if p.startswith(NET)
   345                                 and p.rsplit(".", 1)[-1] in CONNECTION}
   346                  if connections:
   347                      host = kws.get("host", args[0] if args else unknown)
   348                      schemes = frozenset("https://" if p.startswith("HTTPS") else "http://" for p in connections)
   349                      base = concat((frozenset(), schemes, False), host)
   350                      if "port" in kws or len(args) > 1:
   351                          port = kws.get("port", args[1] if len(args) > 1 else unknown)
   352                          suffix = (frozenset(), frozenset(":" + str(s) if type(s) is int or isinstance(s, str) and s.isdecimal()
   353                                                           else None for s in port[1]), port[2])
   354                          base = concat(base, suffix)
   355                  if None in kws:
   356                      base = join(base, kws[None], unknown)
   357                  endpoint = join(*(self.env.get(m + ".base_url", unknown) for m in modules)) if modules else fn if sdk_method else base
   358                  if (sdk or sdk_method or modules) and (tainted(endpoint) or not endpoint[1]
   359                          or any(not isinstance(s, str) or not s.startswith(("http://", "https://"))
   360                                 or _bare(s) not in ALLOW for s in endpoint[1])):
   361                      hits.append(f"line {n.lineno}: SDK endpoint is not proven allow-listed")
   362                  if (client or request) and (tainted(fn) or tainted(base) or tainted(transport)):
   363                      hits.append(f"line {n.lineno}: deny-list value reaches a request")
   364                  if request and not sdk:
   365                      if connection_method and any(not isinstance(s, str) or _bare(s) not in ALLOW for s in fn[1]):
   366                          hits.append(f"line {n.lineno}: connection endpoint is not proven allow-listed")
   367                      pos = 1 if any(p.rsplit(".", 1)[-1] == "request" or p in {"requests.Request", "httpx.Request"}
   368                                     for p in fn[0]) else 0
   369                      destination = endpoint if sdk_method or modules else next((kws[k] for k in ("url", "host", "endpoint") if k in kws),
   370                                                                                args[pos] if len(args) > pos else unknown)
   371                      if None in kws and not (sdk_method or modules):
   372                          destination = join(destination, kws[None], unknown)
   373                      if any(isinstance(s, str) and s.startswith("/") for s in destination[1]):
   374                          destination = concat(fn, destination)
   375                      if tainted(destination):
   376                          hits.append(f"line {n.lineno}: deny-list destination reaches a request")
   377                      if not destination[1] or any(not isinstance(s, str) for s in destination[1]):
   378                          hits.append(f"line {n.lineno}: request destination is unresolved")
   379                  if client:
   380                      return (frozenset(f"{p}()@{n.lineno}:{n.col_offset}" for p in fn[0]), base[1], tainted(base) or tainted(transport))
   381                  if local:
   382                      return join(*local)
   383                  if not client and not request:
   384                      # Opaque calls may mutate a mapping or an alias passed to them.
   385                      for v in (fn, *args, *kws.values()):
   386                          for p in v[0]:
   387                              key = p.split(".", 1)[0]
   388                              if key in self.mappings:
   389                                  self.mappings[key][None] = unknown
   390                  return (frozenset(), unknown[1], passed[2])
   391              return join(*(self.value(c) for c in ast.iter_child_nodes(n))) if n is not None else unknown
   392  
   393          def visit(self, n):
   394              charge()
   395              return self.value(n) if isinstance(n, ast.expr) else super().visit(n)
   396  
   397          def visit_Assign(self, n):
   398              value = self.value(n.value)
   399              for target in n.targets:
   400                  self.bind(target, value)
   401  
   402          def visit_AnnAssign(self, n):
   403              if n.value is not None:
   404                  self.bind(n.target, self.value(n.value))
   405  
   406          def visit_AugAssign(self, n):
   407              combine = concat if isinstance(n.op, ast.Add) else join
   408              self.bind(n.target, combine(self.value(n.target), self.value(n.value)))
   409  
   410          def visit_Import(self, n):
   411              for alias in n.names:
   412                  name = alias.name if alias.asname else alias.name.split(".")[0]
   413                  self.env[alias.asname or name] = (frozenset({name}), unknown[1], False)
   414                  self.local.add(alias.asname or name)
   415  
   416          def visit_ImportFrom(self, n):
   417              for alias in n.names:
   418                  self.env[alias.asname or alias.name] = (frozenset({f"{n.module}.{alias.name}"}), unknown[1], False)
   419                  self.local.add(alias.asname or alias.name)
   420  
   421          def visit_FunctionDef(self, n):
   422              for d in n.decorator_list:
   423                  self.value(d)
   424              self.bind(ast.Name(id=n.name), self.define(n))
   425  
   426          def visit_Return(self, n):
   427              self.returns.append(self.value(n.value))
   428  
   429          visit_AsyncFunctionDef = visit_FunctionDef
   430  
   431          def visit_ClassDef(self, n):
   432              self.snapshot()
   433              self.scope(n.body, self.env, parents=self.frames)
   434              self.bind(ast.Name(id=n.name), unknown)
   435  
   436          def merge(self, a, b):
   437              self.env = {k: join(a.get(k, unknown), b.get(k, unknown)) for k in a.keys() | b.keys()}
   438  
   439          def visit_If(self, n):
   440              self.value(n.test)
   441              before = dict(self.env)
   442              cells = self.cells()
   443              for stmt in n.body:
   444                  self.visit(stmt)
   445              yes_cells = self.cells()
   446              yes, self.env = self.env, dict(before)
   447              self.restore_cells(cells)
   448              for stmt in n.orelse:
   449                  self.visit(stmt)
   450              no_cells = self.cells()
   451              self.merge(yes, self.env)
   452              self.merge_cells(yes_cells, no_cells)
   453  
   454          def visit_Match(self, n):
   455              subject = self.value(n.subject)
   456              before, branches = dict(self.env), []
   457              cells, cell_branches = self.cells(), []
   458  
   459              def irrefutable(pattern):
   460                  return (isinstance(pattern, ast.MatchAs) and (pattern.pattern is None or irrefutable(pattern.pattern))
   461                          or isinstance(pattern, ast.MatchOr) and any(irrefutable(p) for p in pattern.patterns))
   462  
   463              for case in n.cases:
   464                  self.env = dict(before)
   465                  self.restore_cells(cells)
   466                  self.value(case.pattern)
   467                  for pattern in ast.walk(case.pattern):
   468                      name = getattr(pattern, "name", None) or getattr(pattern, "rest", None)
   469                      if name:
   470                          self.bind(ast.Name(id=name), subject if pattern is case.pattern and isinstance(pattern, ast.MatchAs) else unknown)
   471                  if case.guard is not None:
   472                      self.value(case.guard)
   473                      before = {k: join(before.get(k, unknown), self.env.get(k, unknown)) for k in before.keys() | self.env.keys()}
   474                      self.merge_cells(cells, self.cells())
   475                      cells = self.cells()
   476                  for stmt in case.body:
   477                      self.visit(stmt)
   478                  branches.append(self.env)
   479                  cell_branches.append(self.cells())
   480              if not any(case.guard is None and irrefutable(case.pattern) for case in n.cases):
   481                  branches.append(before)
   482                  cell_branches.append(cells)
   483              self.env = {k: join(*(branch.get(k, unknown) for branch in branches)) for k in set().union(*branches)}
   484              self.merge_cells(*cell_branches)
   485  
   486          def loop(self, n, value=None):
   487              # Iterate loop-carried values to a fixed point; widen growth to unknown.
   488              changed = set()
   489              for _ in range(16):
   490                  before = dict(self.env)
   491                  cells = self.cells()
   492                  if value is None:
   493                      self.value(n.test)
   494                  else:
   495                      self.bind(n.target, value)
   496                  for stmt in n.body:
   497                      self.visit(stmt)
   498                  self.merge(before, self.env)
   499                  self.merge_cells(cells, self.cells())
   500                  after = self.cells()
   501                  changed = {k for k in before.keys() | self.env.keys() if before.get(k) != self.env.get(k)}
   502                  if not changed and {k: v for k, (_, v) in cells.items()} == {k: v for k, (_, v) in after.items()}:
   503                      break
   504              else:
   505                  for k in changed:
   506                      v = self.env[k]
   507                      self.env[k] = (v[0], unknown[1], tainted(v))
   508                  for key, (frame, values) in after.items():
   509                      for k, v in values.items():
   510                          if cells.get(key, (None, {}))[1].get(k) != v:
   511                              frame[k] = (v[0], unknown[1], tainted(v))
   512                  # Check sinks once more with the widened state.
   513                  if value is None:
   514                      self.value(n.test)
   515                  for stmt in n.body:
   516                      self.visit(stmt)
   517              for stmt in n.orelse:
   518                  self.visit(stmt)
   519  
   520          def visit_For(self, n):
   521              self.loop(n, self.value(n.iter))
   522  
   523          visit_AsyncFor = visit_For
   524  
   525          def visit_While(self, n):
   526              self.loop(n)
   527  
   528          def visit_Try(self, n):
   529              before = dict(self.env)
   530              cells = self.cells()
   531              for stmt in n.body:
   532                  self.visit(stmt)
   533              self.merge(before, self.env)
   534              self.merge_cells(cells, self.cells())
   535              possible = dict(self.env)
   536              possible_cells = self.cells()
   537              for stmt in n.orelse:
   538                  self.visit(stmt)
   539              completed = dict(self.env)
   540              completed_cells = self.cells()
   541              for handler in n.handlers:
   542                  self.env = dict(possible)
   543                  self.restore_cells(possible_cells)
   544                  self.visit(handler)
   545                  completed = {k: join(completed.get(k, unknown), self.env.get(k, unknown))
   546                               for k in completed.keys() | self.env.keys()}
   547                  self.merge_cells(completed_cells, self.cells())
   548                  completed_cells = self.cells()
   549              self.env = completed
   550              self.restore_cells(completed_cells)
   551              for stmt in n.finalbody:
   552                  self.visit(stmt)
   553  
   554          visit_TryStar = visit_Try
   555  
   556          def visit_With(self, n):
   557              for item in n.items:
   558                  self.bind(item.optional_vars, self.value(item.context_expr))
   559              for stmt in n.body:
   560                  self.visit(stmt)
   561  
   562          visit_AsyncWith = visit_With
   563  
   564      scan = Scan()
   565      try:
   566          scan.scope(tree.body, {})
   567          # Uncalled entry points still need a static scan; invoked closures use only their call-site cells.
   568          while pending := [key for key in scan.functions if key not in scan.called]:
   569              for key in pending:
   570                  if key not in scan.called:
   571                      scan.invoke(key)
   572      except (ProofLimit, RecursionError):
   573          # Fresh mappings in nested loops and recursive closures may never converge.
   574          hits.append("Python static proof limit exceeded; source safety is unproven")
   575      return hits
   576  
   577  
   578  def _js_hits(src):
   579      """Check constructed request destinations and SDK endpoints without executing JavaScript."""
   580      hits = [f"line {i}: denied host literal" for i, line in enumerate(src.splitlines(), 1) if URL_RX.search(line)]
   581      lexer = re.compile(r'''(?P<comment>//[^\n]*|/\*[\s\S]*?\*/)|"(?:\\.|[^"\\])*"|'(?:\\.|[^'\\])*'|`(?:\\.|[^`\\])*`|[\w$]+|\.\.\.|[^\s]''')
   582      lexed = [m for m in lexer.finditer(src) if m.lastgroup != "comment"]
   583      tokens = [m[0] for m in lexed]
   584      code, aliases, namespaces = " ".join(tokens), set(SDK), set()
   585      for m in re.finditer(r'''\bimport\s+([^;]*?)\s+from\s+(['"])(?:openai|@anthropic-ai/sdk)\2''', code):
   586          clause = m[1]
   587          default = re.match(r"([\w$]+)", clause)
   588          if default:
   589              aliases.add(default[1])
   590          namespace = re.search(r"\*\s+as\s+([\w$]+)", clause)
   591          if namespace:
   592              namespaces.add(namespace[1])
   593          for name in re.finditer(r"\b(" + "|".join(sorted(SDK | {"default"})) + r")\b(?:\s+as\s+([\w$]+))?", clause):
   594              aliases.add(name[2] or name[1])
   595      for m in re.finditer(r'''\b([\w$]+)\s*=\s*require\s*\(\s*(['"])(?:openai|@anthropic-ai/sdk)\2\s*\)''', code):
   596          aliases.add(m[1])
   597          namespaces.add(m[1])
   598      for m in re.finditer(r'''\{([^{}]*)\}\s*=\s*require\s*\(\s*(['"])(?:openai|@anthropic-ai/sdk)\2\s*\)''', code):
   599          for name in re.finditer(r"\b(" + "|".join(sorted(SDK | {"default"})) + r")\b(?:\s*:\s*([\w$]+))?", m[1]):
   600              aliases.add(name[2] or name[1])
   601      assignments = re.findall(r"\b([\w$]+)\s*=\s*([\w$]+)(?:\s*\.\s*([\w$]+))?", code)
   602      while True:
   603          added = {name for name, root, attr in assignments if root in aliases and not attr
   604                   or root in namespaces and attr in SDK | {"default"}}
   605          if added <= aliases:
   606              break
   607          aliases.update(added)
   608      pairs, stack = {}, []
   609      for i, token in enumerate(tokens):
   610          if token in {"(", "[", "{"}:
   611              stack.append(i)
   612          elif token in {")", "]", "}"}:
   613              if stack and tokens[stack[-1]] == {")": "(", "]": "[", "}": "{"}[token]:
   614                  pairs[stack.pop()] = i
   615  
   616      def literal(token):
   617          try:
   618              return ast.literal_eval(token) if token.startswith(("'", '"')) else None
   619          except (ValueError, SyntaxError):
   620              return None
   621  
   622      values = {}
   623  
   624      def concatenate(a, b):
   625          return {x + y if isinstance(x, str) and isinstance(y, str) else None for x in a for y in b}
   626  
   627      def evaluate(parts):
   628          if not parts:
   629              return {None}
   630          depth, top = 0, []
   631          for k, t in enumerate(parts):
   632              if depth == 0:
   633                  top.append(k)
   634              depth += (t in {"(", "[", "{"}) - (t in {")", "]", "}"})
   635          if top == [0] and parts[0] == "(" and parts[-1] == ")":
   636              return evaluate(parts[1:-1])
   637          plus = [k for k in top if parts[k] == "+"]
   638          if plus:
   639              result, start = {""}, 0
   640              for end in [*plus, len(parts)]:
   641                  result = concatenate(result, evaluate(parts[start:end]))
   642                  start = end + 1
   643              return result
   644          if len(parts) != 1:
   645              return {None}
   646          [masked:16]
   647          if token.startswith("`"):
   648              result = {""}
   649              for segment in re.split(r"(\$\{[^{}]*\})", token[1:-1]):
   650                  part = evaluate([m[0] for m in lexer.finditer(segment[2:-1])]) if segment.startswith("${") else {segment}
   651                  result = concatenate(result, part)
   652              return result
   653          text = literal(token)
   654          return {text} if isinstance(text, str) else values.get(token, {None})
   655  
   656      def expression_end(start, limit):
   657          k = start
   658          while k < limit:
   659              if tokens[k] in {";", ",", ")", "]", "}", "const", "let", "var", "return"}:
   660                  break
   661              if k > start and "\n" in src[lexed[k - 1].end():lexed[k].start()] \
   662                      and tokens[k - 1] not in {"+", "=", ".", "?", ":"} and tokens[k] not in {"+", ".", "(", "?"}:
   663                  break
   664              k = pairs.get(k, k) + 1
   665          return k
   666  
   667      for i, token in enumerate(tokens):
   668          if re.fullmatch(r"[\w$]+", token) and i + 1 < len(tokens):
   669              augmented = tokens[i + 1:i + 3] == ["+", "="]
   670              if augmented or tokens[i + 1] == "=" and tokens[i + 2:i + 3] not in (["="], [">"]):
   671                  start = i + (3 if augmented else 2)
   672                  value = evaluate(tokens[start:expression_end(start, len(tokens))])
   673                  values[token] = concatenate(values.get(token, {None}), value) if augmented else value
   674          request = token in {"fetch", "Request"} or i >= 2 and tokens[i - 1] == "." \
   675              and tokens[i - 2] in {"axios", "http", "https", "undici", "got"} and token in REQUEST
   676          if request and tokens[i + 1:i + 2] == ["("] and i + 1 in pairs:
   677              start = i + 2
   678              destination = evaluate(tokens[start:expression_end(start, pairs[i + 1])])
   679              if any(isinstance(s, str) and _denied(s) for s in destination):
   680                  hits.append("constructed denied destination reaches a request")
   681              if not destination or any(not isinstance(s, str) for s in destination):
   682                  hits.append("request destination is unresolved")
   683  
   684      for i, token in enumerate(tokens):
   685          if token != "new" or i + 2 >= len(tokens):
   686              continue
   687          j, path = i + 2, [tokens[i + 1]]
   688          while j + 1 < len(tokens) and tokens[j] == ".":
   689              path.append(tokens[j + 1])
   690              j += 2
   691          if not (path[0] in aliases and len(path) == 1 or path[-1] in SDK
   692                  or path[0] in namespaces and path[-1] == "default"):
   693              continue
   694          options, valid = [], False
   695          if j + 1 < len(tokens) and tokens[j] == "(" and tokens[j + 1] == "{" and j in pairs and j + 1 in pairs:
   696              end = pairs[j + 1]
   697              valid = tokens[end + 1:pairs[j]] in ([], [","])
   698              start = k = j + 2
   699              while k < end:
   700                  if tokens[k] == ",":
   701                      options.append(tokens[start:k])
   702                      start = k + 1
   703                  k = pairs.get(k, k) + 1
   704              options.append(tokens[start:end])
   705          bases = [p for p in options if p and (p[0] == "baseURL" or literal(p[0]) == "baseURL")]
   706          valid = valid and len(bases) == 1 and not any(p and p[0] in {"...", "["} for p in options)
   707          base = bases[0] if len(bases) == 1 else []
   708          endpoint = literal(base[2]) if len(base) == 3 and base[1] == ":" else None
   709          if not valid or not isinstance(endpoint, str) or not endpoint.startswith(("http://", "https://")) \
   710                  or _denied(endpoint) or _bare(endpoint) not in ALLOW:
   711              hits.append("SDK endpoint is not proven allow-listed")
   712      return hits
   713  
   714  
   715  RESOLVED = re.compile(r"^resolved:\s*(\{.*\})\s*$", re.M)
   716  CONN = re.compile(r"->(\[[0-9a-fA-F:.]+\]|[0-9a-fA-F:.]+):\d+")
   717  CAPTURE = re.compile(r"^capture:\s*(\{.*\})\s*$", re.M)
   718  NETWORK = "openmausbot/receipts/d-no-billing-key-no-api-traffic.txt"
   719  SUBSCRIPTION = {
   720      "api.anthropic.com": {"claude-cli-oauth", "127.0.0.1:11455", "localhost:11455"},
   721      "api.openai.com": {"codex-cli-oauth", "127.0.0.1:11456", "localhost:11456"},
   722  }
   723  
   724  
   725  def _ip(value):
   726      try:
   727          address = ipaddress.ip_address(value.strip("[]"))
   728          return str(address.ipv4_mapped or address) if isinstance(address, ipaddress.IPv6Address) else str(address)
   729      except ValueError:
   730          raise ValueError("invalid IP address") from None
   731  
   732  
   733  def _time(value):
   734      if not isinstance(value, str):
   735          raise ValueError("missing timestamp")
   736      at = datetime.fromisoformat(value)
   737      if at.tzinfo is None:
   738          raise ValueError("timestamp needs timezone")
   739      return at
   740  
   741  
   742  def _call_window(call):
   743      # RunHandle.started_at belongs to the job; created_at and duration_s describe this call.
   744      ended = _time(call.get("call_ended_at", call.get("ended_at", call.get("created_at", call.get("at")))))
   745      duration = call.get("duration_s")
   746      if "duration_s" in call and (type(duration) not in {int, float} or not math.isfinite(duration) or duration < 0):
   747          raise ValueError("invalid call duration")
   748      began = call.get("call_started_at", call.get("at"))
   749      if began is not None:
   750          began = _time(began)
   751      elif "ended_at" in call:
   752          began = _time(call.get("started_at"))
   753      elif duration is not None:
   754          try:
   755              began = ended - timedelta(seconds=duration)
   756          except OverflowError:
   757              raise ValueError("invalid call duration") from None
   758      else:
   759          raise ValueError("missing per-call timing")
   760      if ended < began or "started_at" in call and _time(call["started_at"]) > began:
   761          raise ValueError("invalid model call window")
   762      return began, ended
   763  
   764  
   765  def _traffic_receipts(ctx):
   766      """The selected run's network receipts: each lists the addresses the denied
   767      hosts resolved to and the live connections a tool opened during a turn. Returns (receipts read, connections to a denied
   768      host's address, [receipt, host, address, count])."""
   769      hits, n = [], 0
   770      for f in ctx.files(ctx.A / "openmausbot/receipts", "*.txt"):
   771          text = ctx.text(ctx.rel(f))
   772          ctx.sha(ctx.rel(f))
   773          n += 1
   774          m = RESOLVED.search(text)
   775          if not m:
   776              continue
   777          try:
   778              res = json.loads(m.group(1))
   779          except ValueError:
   780              hits.append((f.name, "unparsable resolved line", "", 0))
   781              continue
   782          peers = [x.strip("[]") for x in CONN.findall(text)]
   783          for host, addrs in (res.items() if isinstance(res, dict) else []):
   784              if not _denied(host):
   785                  continue
   786              for a in addrs if isinstance(addrs, list) else []:
   787                  c = peers.count(a)
   788                  if c:
   789                      hits.append((f.name, host, a, c))
   790      return n, hits
   791  
   792  
   793  def _network_part(ctx):
   794      """Bind the selected run's receipts to audited model calls and validate every child's policy."""
   795      bad, count = [], 0
   796      expected, covered = {}, set()
   797      for rel in ("data/runs.jsonl", "data/_rehearsal/runs.jsonl"):
   798          for i, ln in enumerate(ctx.text(rel).splitlines(), 1):
   799              if not ln.strip():
   800                  continue
   801              try:
   802                  call = json.loads(ln)
   803                  if not isinstance(call, dict):
   804                      raise ValueError("invalid run log row")
   805                  if call.get("event") != "model_call":
   806                      continue
   807                  turn = call.get("turn_id", call.get("run_id"))
   808                  if not isinstance(turn, str) or not turn.strip():
   809                      raise ValueError("model call has no turn/run identity")
   810                  began, ended = _call_window(call)
   811                  hs = call.get("hosts")
   812                  if not isinstance(hs, list) or not hs or not all(isinstance(h, str) and _bare(h) in ALLOW for h in hs):
   813                      raise ValueError("model call has no allowed routes")
   814                  expected.setdefault(turn, []).append(((rel, i), began, ended, {_bare(h) for h in hs}))
   815              except (ValueError, TypeError):
   816                  bad.append(f"{rel}:{i}: model call identity, timing or routes cannot be verified")
   817      if not expected:
   818          bad.append("no model calls to bind network evidence")
   819      required = ctx.rel(ctx.A / NETWORK)
   820      files = ctx.files(ctx.A / "openmausbot/receipts", "*.txt")
   821      if not any(ctx.rel(f) == required for f in files):
   822          bad.append("missing network evidence receipt")
   823      for f in files:
   824          text = ctx.text(ctx.rel(f))
   825          if ctx.rel(f) != required and not (RESOLVED.search(text) or CAPTURE.search(text)):
   826              continue
   827          count += 1
   828          try:
   829              resolutions = RESOLVED.findall(text)
   830              captures = CAPTURE.findall(text)
   831              if len(resolutions) != 1 or len(captures) != 1:
   832                  raise ValueError("missing or ambiguous resolution/capture data")
   833              res, capture = json.loads(resolutions[0]), json.loads(captures[0])
   834              if not isinstance(res, dict) or not set(DENY) <= res.keys():
   835                  raise ValueError("both denied hosts need resolutions")
   836              addresses = {}
   837              for host, addrs in res.items():
   838                  if not isinstance(addrs, list) or not addrs or not all(isinstance(a, str) for a in addrs):
   839                      raise ValueError("empty or invalid resolutions")
   840                  addresses[host] = {_ip(a) for a in addrs}
   841              if not isinstance(capture, dict) or capture.get("complete") is not True \
   842                      or capture.get("process_tree_complete") is not True or type(capture.get("dropped_samples")) is not int \
   843                      or capture["dropped_samples"] != 0 or capture.get("errors") != []:
   844                  raise ValueError("incomplete capture or collection errors")
   845              start, end = (_time(capture[k]) for k in ("started_at", "ended_at"))
   846              if end <= start:
   847                  raise ValueError("invalid capture window")
   848              turn = capture.get("turn_id")
   849              if not isinstance(turn, str) or turn not in expected:
   850                  raise ValueError("capture turn is not a logged model call")
   851              children, sampled = capture.get("child_pids"), capture.get("sampled_pids")
   852              if not all(isinstance(ps, list) and ps and all(type(p) is int and p > 0 for p in ps) for ps in (children, sampled)) \
   853                      or not set(children) <= set(sampled):
   854                  raise ValueError("child/process coverage is incomplete")
   855              rows, lifetimes = {}, []
   856              for ln in text.splitlines():
   857                  if ln.strip().startswith("{"):
   858                      row = json.loads(ln)
   859                      if not isinstance(row, dict):
   860                          raise ValueError("invalid child evidence")
   861                      pid = row.get("child_pid")
   862                      if type(pid) is not int or pid in rows or row.get("billing_vars_in_child_env") != []:
   863                          raise ValueError("child environment missing, duplicated or billed")
   864                      if pid not in sampled or row.get("turn_id") != turn:
   865                          raise ValueError("child evidence belongs to another process or turn")
   866                      at = _time(row.get("at", row.get("started_at")))
   867                      began = _time(row.get("started_at", row.get("at")))
   868                      ended = _time(row.get("ended_at", row.get("at", row.get("started_at"))))
   869                      if not start <= began <= at <= ended <= end:
   870                          raise ValueError("child lifetime is outside the capture window")
   871                      route = row.get("route", row.get("route_base_url"))
   872                      auth, billing = row.get("auth"), row.get("billing")
   873                      if not isinstance(route, str) or _bare(route) not in ALLOW:
   874                          raise ValueError("child route is not allow-listed")
   875                      if not isinstance(auth, dict) or auth.get("authenticated") is not True or not isinstance(auth.get("method"), str):
   876                          raise ValueError("child lacks authentication evidence")
   877                      if not isinstance(billing, dict) or type(billing.get("api_key_present")) is not bool \
   878                              or type(billing.get("metered")) is not bool:
   879                          raise ValueError("child lacks billing evidence")
   880                      if _bare(route) != "api.deepseek.com" and (billing["api_key_present"] or billing["metered"]):
   881                          raise ValueError("child declares billed use outside the approved metered lane")
   882                      if any(_bare(route) in routes for routes in SUBSCRIPTION.values()) and auth["method"] != "oauth":
   883                          raise ValueError("subscription child lacks OAuth authentication")
   884                      rows[pid] = row
   885                      lifetimes.append((_bare(route), began, ended))
   886              if not set(children) <= rows.keys():
   887                  raise ValueError("missing child environment evidence")
   888              for ln in text.splitlines():
   889                  if "->" not in ln:
   890                      continue
   891                  peers = CONN.findall(ln)
   892                  pm = re.search(r"\[(\d+)\]", ln)
   893                  if len(peers) != 1 or not pm or int(pm[1]) not in sampled:
   894                      raise ValueError("unattributed or unparsed connection")
   895                  peer, row = _ip(peers[0]), rows.get(int(pm[1]), {})
   896                  if not row:
   897                      raise ValueError("connection lacks child policy evidence")
   898                  for host in DENY:
   899                      if peer not in addresses[host]:
   900                          continue
   901                      route = row.get("route", row.get("route_base_url", ""))
   902                      if _bare(route) not in SUBSCRIPTION[host]:
   903                          raise ValueError("API peer lacks authenticated subscription and unmetered billing evidence")
   904              matches = {key for key, began, ended, routes in expected[turn] if start <= began <= ended <= end
   905                         and routes <= {route for route, child_start, child_end in lifetimes
   906                                        if child_start <= began <= ended <= child_end}}
   907              if not matches:
   908                  raise ValueError("capture window and child routes do not cover a logged model call")
   909              covered.update(matches)
   910          except (ValueError, KeyError, TypeError) as exc:
   911              bad.append(f"{f.name}: {exc}")
   912      missing = sum(key not in covered for calls in expected.values() for key, *_ in calls)
   913      if missing:
   914          bad.append(f"{missing} logged model calls lack bound network evidence")
   915      return ("complete network evidence shows no billed API traffic", count > 0 and not bad,
   916              f"{count} network receipts; " + ("; ".join(bad[:3]) or "clean"))
   917  
   918  
   919  def _config_part(ctx):
   920      # The engine does not load dotenv files. Launchd EnvironmentVariables actually reach scheduled children.
   921      files = ctx.files("02-stack", "**/*.plist")
   922      bad = []
   923      for f in files:
   924          ctx.sha(ctx.rel(f))
   925          try:
   926              config = plistlib.loads(f.read_bytes())
   927              env = config.get("EnvironmentVariables", {})
   928              argv = config.get("ProgramArguments", [])
   929              if not isinstance(argv, list) or not all(isinstance(a, str) for a in argv):
   930                  raise ValueError("invalid launchd argv")
   931              program = config.get("Program", argv[0] if argv else "")
   932              tokens = list(argv)
   933              command = [program, *argv[1:]]
   934              while command and command[0].rsplit("/", 1)[-1] == "env":
   935                  command = command[1:]
   936                  while command:
   937                      arg = command[0]
   938                      if arg == "--":
   939                          command = command[1:]
   940                          break
   941                      if arg in {"-S", "--split-string"}:
   942                          command = shlex.split(command[1]) + command[2:]
   943                      elif arg.startswith("--split-string=") or arg.startswith("-S"):
   944                          command = shlex.split(arg.split("=", 1)[1] if arg.startswith("--") else arg[2:]) + command[1:]
   945                      elif arg in {"-u", "--unset", "-C", "--chdir", "-P"}:
   946                          command = command[2:]
   947                      elif arg in {"-i", "--ignore-environment", "-"} or arg.startswith(("--unset=", "--chdir=")):
   948                          command = command[1:]
   949                      elif "=" in arg and not arg.startswith("-"):
   950                          tokens.append(arg)
   951                          command = command[1:]
   952                      elif arg.startswith("-"):
   953                          raise ValueError("unsupported env wrapper option")
   954                      else:
   955                          break
   956              if not command or not command[0]:
   957                  raise ValueError("missing launchd executable")
   958              program, argv = command[0], command
   959              if INTERPRETER.fullmatch(program.rsplit("/", 1)[-1]):
   960                  raise ValueError("interpreter child environment is not proven safe")
   961              if program.rsplit("/", 1)[-1] in {"sh", "bash", "zsh"}:
   962                  for i, arg in enumerate(argv[1:], 1):
   963                      if arg == "--":
   964                          break
   965                      if re.fullmatch(r"-[a-zA-Z]*c[a-zA-Z]*", arg):
   966                          lexer = shlex.shlex(argv[i + 1], posix=True, punctuation_chars=True)
   967                          lexer.wordchars += "${}"
   968                          lexer.whitespace = " \t\r"
   969                          shell = list(lexer)
   970                          exporting, env_args = False, False
   971                          for token in shell:
   972                              if INTERPRETER.fullmatch(token.rsplit("/", 1)[-1]) or token.rsplit("/", 1)[-1] in {
   973                                      "sh", "bash", "zsh", "eval", "source", "."} or token.startswith(("-S", "--split-string")):
   974                                  raise ValueError("interpreter child environment is not proven safe")
   975                              dynamic = "$" in token or "`" in token
   976                              target = token.split("=", 1)[0]
   977                              if dynamic and (env_args or "=" not in token or not re.fullmatch(r"[a-zA-Z_][a-zA-Z_0-9]*", target)):
   978                                  raise ValueError("computed shell environment is not proven safe")
   979                              if token.rsplit("/", 1)[-1] == "env":
   980                                  env_args = True
   981                              if token in {"export", "declare", "typeset"}:
   982                                  exporting = True
   983                              elif token and all(c in ";&|()<>\n" for c in token):
   984                                  exporting, env_args = False, False
   985                              elif exporting and not token.startswith("-"):
   986                                  if not re.fullmatch(r"[a-zA-Z_][a-zA-Z_0-9]*", target) or target in BILLED_KEYS:
   987                                      raise ValueError("export target is not proven safe")
   988                          tokens += shell
   989                          break
   990              injected = any(t.split("=", 1)[0] in BILLED_KEYS for t in tokens if "=" in t)
   991              if not isinstance(env, dict) or any(k in env for k in BILLED_KEYS) or injected:
   992                  bad.append(ctx.rel(f))
   993          except (ValueError, TypeError, AttributeError, IndexError, plistlib.InvalidFileException):
   994              bad.append(ctx.rel(f))
   995      return ("effective launchd child configuration contains no billed credential", not bad,
   996              f"{len(files)} plists; invalid or billed {bad[:3]}")
   997  
   998  
   999  def _planted_network_part():
  1000      capture = {"complete": True, "process_tree_complete": True, "dropped_samples": 0, "errors": [],
  1001                 "started_at": "2026-11-20T12:00:00+00:00", "ended_at": "2026-11-20T12:00:10+00:00",
  1002                 "turn_id": "hg4-plant", "child_pids": [1], "sampled_pids": [1]}
  1003      row = {"child_pid": 1, "at": "2026-11-20T12:00:01+00:00", "turn_id": "hg4-plant",
  1004             "billing_vars_in_child_env": [], "route": "claude-cli-oauth",
  1005             "auth": {"method": "oauth", "authenticated": True},
  1006             "billing": {"api_key_present": False, "metered": False}}
  1007      prefix = "resolved: " + json.dumps(dict(zip(DENY, (["192.0.2.1"], ["192.0.2.2"])))) + "\ncapture: " + json.dumps(capture) + "\n"
  1008      connection = "\n  claude[1] 127.0.0.1:1234->192.0.2.1:443 (ESTABLISHED)\n"
  1009      with tempfile.TemporaryDirectory(prefix="hg4-plant-") as root:
  1010          shared = Shared(Path(root), "hg4-plant")
  1011          try:
  1012              ctx = Ctx(shared, "HG4")
  1013              receipt = ctx.A / NETWORK
  1014              receipt.parent.mkdir(parents=True)
  1015              log = ctx.root / "data/runs.jsonl"
  1016              log.parent.mkdir(parents=True)
  1017              log.write_text(json.dumps({"event": "model_call", "run_id": "hg4-plant", "at": row["at"],
  1018                                         "hosts": [row["route"]]}) + "\n")
  1019              receipt.write_text(prefix + json.dumps(row) + connection)
  1020              clean = _network_part(ctx)[1]
  1021              row["billing"]["metered"] = True
  1022              receipt.write_text(prefix + json.dumps(row) + connection)
  1023              rejected = not _network_part(ctx)[1]
  1024          finally:
  1025              shared.close()
  1026      return ("planted: a metered API connection is rejected by the network validator", clean and rejected,
  1027              f"subscription control accepted {clean}; metered peer rejected {rejected}")
  1028  
  1029  
  1030  def run(ctx):
  1031      parts = []
  1032      au = ctx.engine("models", "audit", cache=False)
  1033      aj = checklib.cmd_json(au)
  1034      hosts = aj.get("hosts") if isinstance(aj.get("hosts"), dict) else {}
  1035      parts.append(("engine models audit exits 0 with no violation", au.rc == 0 and aj.get("ok") is True and aj.get("violations") == [],
  1036                    f"{aj.get('model_calls')} model calls"))
  1037      parts.append(("the audit counts calls, none on a denied host and every one on the verifier's allow list",
  1038                    bool(hosts) and not [h for h in hosts if _denied(h)] and all(_bare(h) in ALLOW for h in hosts),
  1039                    f"hosts {sorted(hosts)}; outside {sorted(h for h in hosts if _bare(h) not in ALLOW)}"))
  1040      # our own strict pass over data/runs.jsonl, live and rehearsal: every model_call row names its hosts, all allowed
  1041      ncall, malformed, bad, nohost, billed = 0, [], [], [], []
  1042      for rel in ("data/runs.jsonl", "data/_rehearsal/runs.jsonl"):
  1043          for i, ln in enumerate(ctx.text(rel).splitlines(), 1):
  1044              if not ln.strip():
  1045                  continue
  1046              try:
  1047                  r = json.loads(ln)
  1048              except ValueError:
  1049                  malformed.append(f"{rel}:{i}")
  1050                  continue
  1051              if not isinstance(r, dict):
  1052                  malformed.append(f"{rel}:{i}")
  1053                  continue
  1054              dests: list[str] = []
  1055              _dests(r, dests)
  1056              bad += [f"{rel}:{i} {d}" for d in dests if _denied(d)]
  1057              if r.get("event") != "model_call":
  1058                  continue
  1059              ncall += 1
  1060              bad += [f"{rel}:{i} unapproved destination" for d in dests if _bare(d) not in ALLOW]
  1061              hs = r.get("hosts")
  1062              if not (isinstance(hs, list) and hs and all(isinstance(h, str) and h for h in hs)):
  1063                  nohost.append(f"{rel}:{i}")
  1064              else:
  1065                  bad += [f"{rel}:{i} {h}" for h in hs if _bare(h) not in ALLOW]
  1066              er = r.get("env_report")
  1067              if not isinstance(er, dict) or er.get("billed_keys_present") is not False:
  1068                  billed.append(f"{rel}:{i}")
  1069      parts.append(("an independent strict read of runs.jsonl: every model_call row names allowed hosts, none denied, no malformed row",
  1070                    ncall > 0 and not malformed and not bad and not nohost,
  1071                    f"{ncall} model calls; malformed {malformed[:3]}; denied or not allowed {bad[:3]}; no host {nohost[:3]}"))
  1072      parts.append(("every model_call row records a child environment without a billed key", ncall > 0 and not billed,
  1073                    f"{ncall} rows; billed or unreported {billed[:3]}"))
  1074      parts.append(_network_part(ctx))
  1075      parts.append(_planted_network_part())
  1076      # the sanitiser drops billed keys, given a parent that holds them (passed as a mapping; os.environ is not touched)
  1077      from _lib import envsafe
  1078      sample = {k: "x" for k in BILLED_KEYS}
  1079      sample["PATH"] = "/usr/bin"
  1080      child = envsafe.tool_env(dict(sample))
  1081      mchild, _rep = envsafe.clean_env(dict(sample))
  1082      leaked = [k for k in BILLED_KEYS if k in child or k in mchild]
  1083      parts.append(("tool_env() and clean_env() drop ANTHROPIC_API_KEY, OPENAI_API_KEY and ANTHROPIC_AUTH_TOKEN even when the parent has them",
  1084                    not leaked, f"leaked {leaked}"))
  1085      # a real child of the verifier, started the way it starts every tool (no env -i): report which billed names it sees
  1086      pc = ctx.sh(["python3", "-c", "import os, json; print(json.dumps(sorted(k for k in os.environ if k in %r)))" % (BILLED_KEYS,)], cache=False)
  1087      try:
  1088          seen = json.loads(pc.out.strip().splitlines()[0]) if pc.rc == 0 else None
  1089      except (ValueError, IndexError):
  1090          seen = None
  1091      parts.append(("ANTHROPIC_API_KEY, OPENAI_API_KEY and ANTHROPIC_AUTH_TOKEN are absent from the verifier's own child environment",
  1092                    seen == [], f"exit {pc.rc}; seen {seen}"))
  1093      parts.append(_config_part(ctx))
  1094      # engine code: no billed-host URL or literal outside deny-list declarations, and no SDK client without a base_url
  1095      code, ncode = [], 0
  1096      for base in ("bin", "02-stack", "03-pipelines", "04-agents"):
  1097          for f in ctx.files(base, "**/*"):
  1098              s = str(f)
  1099              if "__pycache__" in s or "/tests/" in s:
  1100                  continue
  1101              if f.suffix == ".py":
  1102                  ncode += 1
  1103                  h = _py_hits(f.read_text(errors="ignore"))
  1104              elif f.suffix in (".js", ".mjs", ".ts", ".cjs", ".cts", ".mts", ".jsx", ".tsx"):
  1105                  ncode += 1
  1106                  h = _js_hits(f.read_text(errors="ignore"))
  1107              elif f.suffix in (".sh", ".zsh", ".bash") or (f.suffix == "" and f.parent.name == "bin"):
  1108                  ncode += 1
  1109                  h = [f"line {t[:60]}" for t in f.read_text(errors="ignore").splitlines() if URL_RX.search(t)]
  1110              else:
  1111                  continue
  1112              if h:
  1113                  code.append(f"{ctx.rel(f)} {h[0]}")
  1114      parts.append(("no engine code names an api.anthropic.com or api.openai.com URL outside deny lists and tests, nor builds an unproxied SDK client",
  1115                    ncode > 0 and not code, f"{ncode} code files; " + ("; ".join(code[:5]) or "none")))
  1116      return ctx.all_of(parts)

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py /Users/zero-suminc./.codex/plugins/cache/openai-curated-remote/superpowers/7.0.1/skills/using-superpowers/SKILL.md' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc pwd in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine

exec
/bin/zsh -lc "python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py --grep 'HG4|HG-4|HG 4' 01-plan/RUBRIC.md 08-audit/findings.jsonl" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'ls -a' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
.
..
.gitignore
.pytest_cache
00-research
01-plan
02-stack
03-pipelines
04-agents
05-brand
06-templates
07-outputs
08-audit
09-mausbot
README.md
assets
bin
data

hook: PreToolUse Completed
hook: PreToolUse Completed
 succeeded in 108ms:
     1  ---
     2  name: using-superpowers
     3  description: Use when starting any conversation - establishes how to find and use skills, requiring skill invocation before ANY response including clarifying questions
     4  ---
     5  
     6  <SUBAGENT-STOP>
     7  If you were dispatched as a subagent to execute a specific task, ignore this skill.
     8  </SUBAGENT-STOP>
     9  
    10  <EXTREMELY-IMPORTANT>
    11  If you think there is even a 1% chance a skill might apply to what you are doing, you ABSOLUTELY MUST invoke the skill.
    12  
    13  IF A SKILL APPLIES TO YOUR TASK, YOU DO NOT HAVE A CHOICE. YOU MUST USE IT.
    14  
    15  This is not negotiable. You cannot rationalize your way out of this.
    16  </EXTREMELY-IMPORTANT>
    17  
    18  ## The Rule
    19  
    20  **Invoke relevant or requested skills BEFORE any response or action** — including clarifying questions, exploring the codebase, or checking files. If it turns out wrong for the situation, you don't have to use it.
    21  
    22  **Before entering plan mode:** if you haven't already brainstormed, invoke the brainstorming skill first.
    23  
    24  Then announce "Using [skill] to [purpose]" and follow the skill exactly. If it has a checklist, create a todo per item.
    25  
    26  ## Skill Priority
    27  
    28  When multiple skills apply, process skills come first — they set the approach, then implementation skills (frontend-design, etc.) carry it out. Brainstorming and systematic-debugging are Superpowers' most common process skills, but the rule holds for any of them.
    29  
    30  - "Let's build X" → superpowers:brainstorming first, then implementation skills.
    31  - "Fix this bug" → superpowers:systematic-debugging first, then domain skills.
    32  
    33  ## Red Flags
    34  
    35  These thoughts mean STOP—you're rationalizing:
    36  
    37  | Thought | Reality |
    38  |---------|---------|
    39  | "This is just a simple question" | Questions are tasks. Check for skills. |
    40  | "I need more context first" | Skill check comes BEFORE clarifying questions. |
    41  | "Let me explore the codebase first" | Skills tell you HOW to explore. Check first. |
    42  | "I can check git/files quickly" | Files lack conversation context. Check for skills. |
    43  | "Let me gather information first" | Skills tell you HOW to gather information. |
    44  | "This doesn't need a formal skill" | If a skill exists, use it. |
    45  | "I remember this skill" | Skills evolve. Read current version. |
    46  | "This doesn't count as a task" | Action = task. Check for skills. |
    47  | "The skill is overkill" | Simple things become complex. Use it. |
    48  | "I'll just do this one thing first" | Check BEFORE doing anything. |
    49  | "This feels productive" | Undisciplined action wastes time. Skills prevent this. |
    50  | "I know what that means" | Knowing the concept ≠ using the skill. Invoke it. |
    51  
    52  ## Platform Adaptation
    53  
    54  If your harness appears here, read its reference file for special instructions:
    55  
    56  - Claude Code: `references/claude-code-tools.md`
    57  - Codex: `references/codex-tools.md`
    58  - Pi: `references/pi-tools.md`
    59  - Antigravity: `references/antigravity-tools.md`
    60  - Hermes Agent: `references/hermes-tools.md`
    61  - Muse: `references/muse-tools.md`
    62  
    63  ## User Instructions
    64  
    65  User instructions (CLAUDE.md, AGENTS.md, GEMINI.md, etc, direct requests) take precedence over skills, which in turn override default behavior. Only skip skill workflows or instructions when your human partner has explicitly told you to.

 succeeded in 93ms:
01-plan/RUBRIC.md:27:| HG4 | No billed API | No BILLED use of `api.anthropic.com` or `api.openai.com`: no API key and no metered call. Subscription CLI routes (`claude -p`, `codex exec`, the loopback proxies) are allowed. Every model call used an allow-listed route. `ANTHROPIC_API_KEY` absent from every child environment. | `A/checks/HG4.json`, `data/runs.jsonl` | CMD (host log audit) |
08-audit/findings.jsonl:114:{"fix":"New `stills/procs.py`: `run` uses `envsafe.tool_env()`, `clean_run` uses `envsafe.clean_env` with only the named keep list and returns the real sanitation report. Every subprocess in stills (ffmpeg, ffprobe, curl, tesseract, agent-browser, higgsfield, jev-decide) goes through it; callers may not pas","id":"P07-B3","package":"P07","severity":"BLOCK","source":"08-audit/reviews/P07-fixes.md",
08-audit/findings.jsonl:135:{"fix":"All checks go through `procs` (cleaned env). `tick.post_request` was also moved to `procs.run`.","id":"P08-B5","package":"P08","severity":"BLOCK","source":"08-audit/reviews/P08-fixes.md","status":"fixed","title":"`checks.py:199` HG7 OCR ran ffmpeg and tesseract with the inherited environment (HG4).","verdict":"Real."}
08-audit/findings.jsonl:457:{"file":"08-audit/checks/HG4.py","finding_ids":["R319","R129","R676"],"fix":"DENY and ALLOW are now verifier-owned constants in HG4. Audit hosts are case-folded and must be non-empty, not denied and on ALLOW. The raw runs.jsonl pass checks each model_call row's hosts against ALLOW.","id":"P13-HG4-1","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-carbon-HGa.m
08-audit/findings.jsonl:458:{"file":"08-audit/checks/HG4.py","finding_ids":["R130"],"fix":"Both run logs are parsed line by line, and any malformed or non-object line fails the part.","id":"P13-HG4-2","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-HGa.md","status":"fixed","title":"ctx.jsonl silently drops malformed rows","verdict":"Real"}
08-audit/findings.jsonl:459:{"file":"08-audit/checks/HG4.py","finding_ids":["R131","R673"],"fix":"Only destination-named fields (host(s), endpoint(s), url, base_url, endpoint_hosts, destination) are checked, case-folded, against the deny list. Error text is no longer matched.","id":"P13-HG4-3","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-HGa.md; 08-audit/checks/reviews/transcripts/a
08-audit/findings.jsonl:460:{"file":"08-audit/checks/HG4.py","finding_ids":["R500"],"fix":"Only event == model_call rows are counted, at least one is required, and each must carry a non-empty hosts list. Exact equality with `models audit` is not required because the live log grows while checks run.","id":"P13-HG4-4","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-deepseek-HGa.md","statu
08-audit/findings.jsonl:461:{"file":"08-audit/checks/HG4.py","finding_ids":["R327"],"fix":"envsafe.tool_env and clean_env are now called with an explicit parent mapping, and os.environ is never touched. A scan of every subprocess call site for tool_env use is not added; the env_report check in HG4-6 covers the model children.","id":"P13-HG4-5","package":"P13","severity":"WARN","source":"08-audit/checks/reviews/transcripts/au
08-audit/findings.jsonl:462:{"file":"08-audit/checks/HG4.py","finding_ids":["R132","R314","R501","R675"],"fix":"The probe now starts a real child through ctx.sh without env -i and lists which billed key names it sees (must be []). Every model_call row's env_report.billed_keys_present must be exactly false. No launchd plist or .env file may name a billed key.","id":"P13-HG4-6","package":"P13","severity":"BLOCK","source":"08-a
08-audit/findings.jsonl:463:{"file":"08-audit/checks/HG4.py","finding_ids":["R133","R316","R498","R674"],"fix":"Zero hits are now required across bin, 02-stack, 03-pipelines and 04-agents. Python is checked by AST: billed URLs or host literals anywhere except deny-named assignments and docstrings, plus Anthropic/OpenAI clients without base_url. Shell/JS and bin scripts are checked for scheme URLs, case-insensitively.","id":"
08-audit/findings.jsonl:632:{"file":"08-audit/checks/HG4.py","fix":"HG4 parses the pilot receipts and fails on a connection to an address a denied host resolved to; it is red now.","id":"P13S-B15","package":"P13S","severity":"BLOCK","source":"08-audit/reviews/P13-sol.md; 08-audit/reviews/P13-fixes.md","status":"fixed","title":"HG4 ignores pilot network evidence","verdict":"Real"}

exec
/bin/zsh -lc 'git config --get remote.origin.url' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
git@github.com:ZeroSum-Solutions/zs-agent-business.git

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py /Users/zero-suminc./.codex/plugins/cache/openai-curated-remote/superpowers/7.0.1/skills/verification-before-completion/SKILL.md' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 08-audit/checks/HG4.py 1 220' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py ../BRIEF.md' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 46ms:
     1  """HG4: no billed Anthropic/OpenAI use, allow-listed model routes, clean child environments."""
     2  import ast
     3  import ipaddress
     4  import json
     5  import math
     6  import plistlib
     7  import re
     8  import shlex
     9  import tempfile
    10  from datetime import datetime, timedelta
    11  from pathlib import Path
    12  
    13  from verify import checklib
    14  from verify.ctx import Ctx, Shared
    15  
    16  DENY = ("api.anthropic.com", "api.openai.com")
    17  # subscription CLIs, loopback proxies (Claude 11455, Codex 11456, Gemini 11458, Ollama 11434), the approved DeepSeek lane
    18  ALLOW = frozenset({"claude-cli-oauth", "codex-cli-oauth", "agy-cli", "grok-subscription", "jev-mcp",
    19                     "127.0.0.1:11455", "127.0.0.1:11456", "127.0.0.1:11458", "127.0.0.1:11434",
    20                     "localhost:11455", "localhost:11456", "localhost:11458", "localhost:11434", "api.deepseek.com"})
    21  BILLED_KEYS = ("ANTHROPIC_API_KEY", "OPENAI_API_KEY", "ANTHROPIC_AUTH_TOKEN")
    22  DEST_KEYS = {"host", "hosts", "endpoint", "endpoints", "endpoint_hosts", "url", "base_url", "api_base", "destination"}
    23  URL_RX = re.compile(r"https?://api\.(?:anthropic|openai)\.com", re.I)
    24  HOST_LIT = re.compile(r"^\s*(?:https?://)?api\.(?:anthropic|openai)\.com(?::\d+)?(?:/\S*)?\s*$", re.I)
    25  DENY_NAME = re.compile(r"^_?(?:DENY|HOST_DENY|DENY_HOSTS|(?:DENIED|BILLED|FORBIDDEN|BANNED)_HOSTS)$", re.I)
    26  SDK = {"Anthropic", "AsyncAnthropic", "OpenAI", "AsyncOpenAI"}
    27  SDK_METHODS = {"create", "acreate", "stream", "parse", "list", "retrieve", "update", "delete", "cancel",
    28                 "complete", "request", "get", "post", "put", "patch", "connect", "generate", "edit", "create_variation",
    29                 "create_and_poll", "create_and_stream", "submit_tool_outputs", "submit_tool_outputs_stream",
    30                 "submit_tool_outputs_and_poll", "poll", "upload", "upload_and_poll", "download", "content", "results",
    31                 "search", "count_tokens"}
    32  REQUEST = SDK | {"get", "post", "put", "patch", "delete", "head", "options", "request", "urlopen", "Request", "connect", "fetch", "send"}
    33  NET = ("requests.", "httpx.", "aiohttp.", "urllib.request.", "urllib3.", "http.client.", "socket.")
    34  CLIENT = {"Client", "AsyncClient", "Session", "ClientSession", "PoolManager", "ProxyManager",
    35            "HTTPConnection", "HTTPSConnection", "HTTPConnectionPool", "HTTPSConnectionPool"}
    36  CONNECTION = {"HTTPConnection", "HTTPSConnection", "HTTPConnectionPool", "HTTPSConnectionPool"}
    37  TRANSPORT_KEYS = DEST_KEYS | {"proxy", "proxy_url", "proxies", "transport", "http_client", "connector", "mounts"}
    38  INTERPRETER = re.compile(r"(?:python|pypy|node|nodejs|ruby|perl|php|lua|luajit|deno|bun|osascript|pwsh)(?:\d+(?:\.\d+)*)?")
    39  
    40  
    41  def _bare(h: str) -> str:
    42      h = h.strip().lower()
    43      h = re.sub(r"^[a-z][a-z0-9+.-]*://", "", h)
    44      return h.split("/")[0]
    45  
    46  
    47  def _denied(h: str) -> bool:
    48      b = _bare(h).split(":")[0]
    49      return any(b == d or b.endswith("." + d) for d in DENY) or bool(URL_RX.search(h))
    50  
    51  
    52  def _dests(o, out: list, destination=False) -> None:
    53      """Every value under a destination-named key, anywhere in a row."""
    54      if isinstance(o, dict):
    55          if destination and not o:
    56              out.append("<invalid destination>")
    57          for k, v in o.items():
    58              _dests(v, out, destination or str(k).lower() in DEST_KEYS)
    59      elif isinstance(o, list):
    60          for v in o:
    61              _dests(v, out, destination)
    62      elif destination:
    63          out.append(o if isinstance(o, str) else "<invalid destination>")
    64  
    65  
    66  def _py_hits(src: str) -> list[str]:
    67      """Trace scoped assignments, imported callees and configured clients without executing source."""
    68      try:
    69          tree = ast.parse(src)
    70      except SyntaxError as exc:
    71          return [f"unparsable: {exc.msg}"]
    72      skip: set[int] = set()
    73      for n in ast.walk(tree):
    74          if isinstance(n, (ast.Module, ast.ClassDef, ast.FunctionDef, ast.AsyncFunctionDef)) and n.body and isinstance(n.body[0], ast.Expr) \
    75                  and isinstance(n.body[0].value, ast.Constant) and isinstance(n.body[0].value.value, str):
    76              skip.add(id(n.body[0].value))
    77          if isinstance(n, (ast.Assign, ast.AnnAssign)):
    78              tg = n.targets if isinstance(n, ast.Assign) else [n.target]
    79              names = [t.id if isinstance(t, ast.Name) else getattr(t, "attr", "") for t in tg]
    80              if n.value is None:
    81                  continue
    82              value = n.value
    83              if isinstance(value, ast.Call) and isinstance(value.func, ast.Name) and value.func.id in {"frozenset", "set", "tuple", "list"} \
    84                      and len(value.args) == 1 and not value.keywords:
    85                  value = value.args[0]
    86              if names and all(DENY_NAME.fullmatch(x) for x in names) and isinstance(value, (ast.Tuple, ast.List, ast.Set)) \
    87                      and value.elts and all(isinstance(c, ast.Constant) and isinstance(c.value, str) and _denied(c.value) for c in value.elts):
    88                  skip.update(id(c) for c in value.elts)
    89      hits = []
    90      for n in ast.walk(tree):
    91          if isinstance(n, ast.Constant) and isinstance(n.value, str) and id(n) not in skip and (HOST_LIT.match(n.value) or URL_RX.search(n.value)):
    92              hits.append(f"line {n.lineno}: denied host literal")
    93      # Abstract values: possible qualified callees, possible strings (None = unknown), denied provenance.
    94      unknown = (frozenset(), frozenset({None}), False)
    95      budget = 100_000
    96  
    97      class ProofLimit(Exception):
    98          pass
    99  
   100      def charge(work=1):
   101          nonlocal budget
   102          budget -= work
   103          if budget < 0:
   104              raise ProofLimit
   105  
   106      def tainted(value):
   107          return value[2] or any(isinstance(s, str) and _denied(s) for s in value[1])
   108  
   109      def join(*values):
   110          charge(1 + sum(len(v[0]) + len(v[1]) for v in values))
   111          return (frozenset().union(*(v[0] for v in values)), frozenset().union(*(v[1] for v in values)),
   112                  any(tainted(v) for v in values)) if values else unknown
   113  
   114      def concat(a, b):
   115          # Bound the abstract product; lost precision must still fail at a request sink.
   116          if len(a[1]) * len(b[1]) > 256:
   117              return (frozenset(), unknown[1], True)
   118          strings = frozenset(x + y if isinstance(x, str) and isinstance(y, str) else None for x in a[1] for y in b[1])
   119          return (frozenset(), strings, tainted(a) or tainted(b) or any(isinstance(s, str) and _denied(s) for s in strings))
   120  
   121      class Scan(ast.NodeVisitor):
   122          def __init__(self):
   123              self.env = {}
   124              self.frames, self.local, self.returns = [], set(), []
   125              self.owners = {}
   126              self.functions, self.called, self.active = {}, set(), set()
   127              self.mappings = {}
   128  
   129          def mapping(self, items):
   130              key = f"mapping@{len(self.mappings)}"
   131              self.mappings[key] = items
   132              value = join(*items.values())
   133              return (frozenset({key}), value[1], value[2])
   134  
   135          def unpack(self, value):
   136              maps = [self.mappings[p] for p in value[0] if p in self.mappings]
   137              if not maps or len(maps) != len(value[0]):
   138                  return {None: join(value, unknown)}
   139              return {k: join(*(m.get(k, unknown) for m in maps)) for k in set().union(*maps)}
   140  
   141          def snapshot(self):
   142              charge(1 + len(self.local))
   143              if self.frames:
   144                  self.frames[-1].clear()
   145                  for k in self.local:
   146                      if k in self.env:
   147                          self.owners.get(k, self.frames[-1])[k] = self.env[k]
   148  
   149          def owner(self, name):
   150              return self.owners.get(name, next((f for f in reversed(self.frames) if name in f), None))
   151  
   152          def cells(self):
   153              charge(1 + sum(len(captured) for _, captured, _ in self.functions.values()))
   154              self.snapshot()
   155              frames = {id(f): f for f in self.frames}
   156              frames.update((id(f), f) for _, captured, _ in self.functions.values() for f in captured)
   157              return {key: (f, dict(f)) for key, f in frames.items()}
   158  
   159          def restore_cells(self, state):
   160              for frame, values in state.values():
   161                  frame.clear()
   162                  frame.update(values)
   163  
   164          def merge_cells(self, *states):
   165              for key in set().union(*states):
   166                  frame = next(s[key][0] for s in states if key in s)
   167                  values = [s.get(key, (None, {}))[1] for s in states]
   168                  merged = {k: join(*(v.get(k, unknown) for v in values)) for k in set().union(*values)}
   169                  frame.clear()
   170                  frame.update(merged)
   171  
   172          def scope(self, body, inherited, bindings=None, parents=()):
   173              saved = self.env, self.frames, self.local, self.returns, self.owners
   174              self.env = dict(inherited, **(bindings or {}))
   175              self.frames, self.local, self.returns = [*parents, {}], set(bindings or {}), []
   176              self.owners = {}
   177              pending = list(body)
   178              while pending:
   179                  node = pending.pop()
   180                  if isinstance(node, (ast.Global, ast.Nonlocal)):
   181                      for name in node.names:
   182                          owner = self.frames[0] if isinstance(node, ast.Global) else next(
   183                              (f for f in reversed(parents[1:]) if name in f), None)
   184                          if owner is None:
   185                              hits.append("scope binding owner is unresolved")
   186                          else:
   187                              self.owners[name] = owner
   188                              self.env[name] = owner.get(name, unknown)
   189                  elif not isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef, ast.Lambda)):
   190                      pending.extend(ast.iter_child_nodes(node))
   191              for stmt in body:
   192                  self.visit(stmt)
   193              self.snapshot()
   194              result = join(*self.returns)
   195              self.env, self.frames, self.local, self.returns, self.owners = saved
   196              for frame in self.frames:
   197                  self.env.update((k, v) for k, v in frame.items() if self.owner(k) is frame)
   198              return result
   199  
   200          def define(self, n):
   201              positional = [*n.args.posonlyargs, *n.args.args]
   202              defaults = {a.arg: self.value(d) for a, d in zip(positional[len(positional) - len(n.args.defaults):], n.args.defaults)}
   203              defaults.update((a.arg, self.value(d)) for a, d in zip(n.args.kwonlyargs, n.args.kw_defaults) if d is not None)
   204              self.snapshot()
   205              key = f"local@{len(self.functions)}"
   206              self.functions[key] = n, tuple(self.frames), defaults
   207              return (frozenset({key}), unknown[1], False)
   208  
   209          def invoke(self, key, args=(), kws=None, spread=False):
   210              self.called.add(key)
   211              self.snapshot()
   212              fn, frames, defaults = self.functions[key]
   213              inherited = {}
   214              for frame in frames:
   215                  inherited.update(frame)
   216              positional = [*fn.args.posonlyargs, *fn.args.args]
   217              params = [*positional, *fn.args.kwonlyargs,
   218                        *([fn.args.vararg] if fn.args.vararg else []), *([fn.args.kwarg] if fn.args.kwarg else [])]
   219              bindings = {a.arg: defaults.get(a.arg, unknown) for a in params}
   220              bindings.update((a.arg, v) for a, v in zip(positional, args))

 succeeded in 35ms:
     1  #!/usr/bin/env python3
     2  """Print files or search results with every credential-shaped string masked, so a review transcript never holds one.
     3  usage: safe-read.py FILE [START END]        numbered lines
     4         safe-read.py --grep REGEX FILE...    matching lines with file:line prefix"""
     5  import re, sys, importlib.util
     6  ROOT = "/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine"
     7  sys.path.insert(0, ROOT + "/03-pipelines")
     8  spec = importlib.util.spec_from_file_location("hg3", ROOT + "/08-audit/checks/HG3.py")
     9  PATS = []
    10  try:
    11      sys.path.insert(0, ROOT + "/08-audit/checks")
    12      hg3 = importlib.util.module_from_spec(spec); spec.loader.exec_module(hg3)
    13      PATS += list(hg3.PATTERNS.values()) + [hg3.CARD]
    14  except Exception:
    15      pass
    16  from _lib import secrets_scan as ss
    17  PATS += [rx for _, rx in ss.PATTERNS] + [ss._CARD, ss._ASSIGNED, ss._LOOSE, ss._BEARER]
    18  def mask(line):
    19      for rx in PATS:
    20          line = rx.sub(lambda m: "[masked:%d]" % len(m.group(0)), line)
    21      return line
    22  def lines(p):
    23      with open(p, encoding="utf-8", errors="replace") as fh:
    24          for i, ln in enumerate(fh, 1):
    25              yield i, ln.rstrip("\n")
    26  a = sys.argv[1:]
    27  if a and a[0] == "--grep":
    28      rx = re.compile(a[1])
    29      for p in a[2:]:
    30          for i, ln in lines(p):
    31              if rx.search(ln):
    32                  print("%s:%d:%s" % (p, i, mask(ln)[:400]))
    33  else:
    34      s, e = (int(a[1]), int(a[2])) if len(a) >= 3 else (1, 10**9)
    35      for i, ln in lines(a[0]):
    36          if s <= i <= e:
    37              print("%6d  %s" % (i, mask(ln)))

 succeeded in 61ms:
     1  ---
     2  name: verification-before-completion
     3  description: Use when about to claim work is complete, fixed, or passing, before committing or creating PRs - requires running verification commands and confirming output before making any success claims; evidence before assertions always
     4  ---
     5  
     6  # Verification Before Completion
     7  
     8  ## Overview
     9  
    10  **Core principle:** Evidence before claims, always.
    11  
    12  **Violating the letter of this rule is violating the spirit of this rule.**
    13  
    14  ## The Iron Law
    15  
    16  ```
    17  NO COMPLETION CLAIMS WITHOUT FRESH VERIFICATION EVIDENCE
    18  ```
    19  
    20  If you haven't run the verification command in this message, you cannot claim it passes.
    21  
    22  ## The Gate Function
    23  
    24  ```
    25  BEFORE claiming any status or expressing satisfaction:
    26  
    27  1. IDENTIFY: What command proves this claim?
    28  2. RUN: Execute the FULL command (fresh, complete)
    29  3. READ: Full output, check exit code, count failures
    30  4. VERIFY: Does output confirm the claim?
    31     - If NO: State actual status with evidence
    32     - If YES: State claim WITH evidence
    33  5. ONLY THEN: Make the claim
    34  
    35  Skip any step = lying, not verifying
    36  ```
    37  
    38  ## Common Failures
    39  
    40  | Claim | Requires | Not Sufficient |
    41  |-------|----------|----------------|
    42  | Tests pass | Test command output: 0 failures | Previous run, "should pass" |
    43  | Linter clean | Linter output: 0 errors | Partial check, extrapolation |
    44  | Build succeeds | Build command: exit 0 | Linter passing, logs look good |
    45  | Bug fixed | Test original symptom: passes | Code changed, assumed fixed |
    46  | Regression test works | Red-green cycle verified | Test passes once |
    47  | Agent completed | VCS diff shows changes | Agent reports "success" |
    48  | Requirements met | Line-by-line checklist | Tests passing |
    49  
    50  ## Red Flags - STOP
    51  
    52  - Using "should", "probably", "seems to"
    53  - Expressing satisfaction before verification ("Great!", "Perfect!", "Done!", etc.)
    54  - About to commit/push/PR without verification
    55  - Trusting agent success reports
    56  - Relying on partial verification
    57  - Thinking "just this once"
    58  - Tired and wanting work over
    59  - **ANY wording implying success without having run verification**
    60  
    61  ## Rationalization Prevention
    62  
    63  | Excuse | Reality |
    64  |--------|---------|
    65  | "Should work now" | RUN the verification |
    66  | "I'm confident" | Confidence ≠ evidence |
    67  | "Just this once" | No exceptions |
    68  | "Linter passed" | Linter ≠ compiler |
    69  | "Agent said success" | Verify independently |
    70  | "I'm tired" | Exhaustion ≠ excuse |
    71  | "Partial check is enough" | Partial proves nothing |
    72  | "Different words so rule doesn't apply" | Spirit over letter |
    73  
    74  ## Key Patterns
    75  
    76  **Tests:**
    77  ```
    78  ✅ [Run test command] [See: 34/34 pass] "All tests pass"
    79  ❌ "Should pass now" / "Looks correct"
    80  ```
    81  
    82  **Regression tests (TDD Red-Green):**
    83  ```
    84  ✅ Write → Run (pass) → Revert fix → Run (MUST FAIL) → Restore → Run (pass)
    85  ❌ "I've written a regression test" (without red-green verification)
    86  ```
    87  
    88  **Build:**
    89  ```
    90  ✅ [Run build] [See: exit 0] "Build passes"
    91  ❌ "Linter passed" (linter doesn't check compilation)
    92  ```
    93  
    94  **Requirements:**
    95  ```
    96  ✅ Re-read plan → Create checklist → Verify each → Report gaps or completion
    97  ❌ "Tests pass, phase complete"
    98  ```
    99  
   100  **Agent delegation:**
   101  ```
   102  ✅ Agent reports success → Check VCS diff → Verify changes → Report actual state
   103  ❌ Trust agent report
   104  ```
   105  
   106  ## When To Apply
   107  
   108  **ALWAYS before:**
   109  - ANY variation of success/completion claims
   110  - ANY expression of satisfaction
   111  - ANY positive statement about work state
   112  - Committing, PR creation, task completion
   113  - Moving to next task
   114  - Delegating to agents
   115  
   116  **Rule applies to:**
   117  - Exact phrases
   118  - Paraphrases and synonyms
   119  - Implications of success
   120  - ANY communication suggesting completion/correctness

 succeeded in 64ms:
     1  # ZS Agent Business — brief
     2  
     3  The anchor for the team and the agents. Read this first. When a ticket, plan or idea disagrees with
     4  this page, this page wins until the team changes it. Change it only through a logged decision
     5  (`plane/decide.sh`). Detail lives in `plans/v3-launch-plan-jan14.md`.
     6  
     7  Page view: `docs/brief.html` (regenerate it when this file changes).
     8  
     9  Last changed: 2026-11-19 (Savee reference board recorded; grill round 3, corrected after the recording audit). Status: **grill done; open items (⚠) go to the Mon Nov 23 review.**
    10  
    11  ## 1. Why we exist
    12  Small businesses can run on agents: they get found, booked and followed up without hiring.
    13  We prove it on ZeroSum first, then sell the same result to clients.
    14  
    15  ## 2. The launch
    16  **Date: Thursday 2027-01-14** (58 days from 2026-11-17).
    17  
    18  By the Jan 14 soft launch, these are true:
    19  1. The offer page is live on zerosumsolutions.com. (Agency booking goes live earlier.)
    20  2. The product is built: guided start-your-business flow, agency, enterprise option and canvas.
    21  3. Clients have used the agency, and at least one has accepted delivered work (numbers open, ZAB-53).
    22  4. Our canvas, MCP tools and agent team made the launch assets.
    23  
    24  ⚠ The public campaign date (video, social posts, AEO pages; ads tabled) is open (ZAB-53).
    25  
    26  **Jan 14: everything is built and soft-launched to friends and family. Jan 15–27: find and fix bugs.
    27  Jan 27: the public goes live** (ZAB-45). The portal is where people build their own business
    28  themselves. Until then the agency sells and delivers by hand, to earn money, test every step on real
    29  projects and show backers that people want it. The booking portal goes live earlier, for the agency
    30  (ZAB-44).
    31  
    32  ⚠ Launch targets: **numbers not set (ZAB-53, Nov 23 review).** We sell services, not the platform: each
    33  branch (AEO, websites, tools like the one built for Laura, smaller) is sold as a tool once it is tested
    34  and works. Earlier work does not count. First clients for the build may be free; built and vetted tools
    35  are always sold. Aim: about 20 free testers on the portal at once to see what breaks (ZAB-48).
    36  
    37  ## 3. What we sell
    38  **A one-stop shop for starting a business and running it on AI**, with the canvas behind it for
    39  marketing, video and websites (ZAB-1). Two versions: the agency (we do it, from now) and self-serve
    40  (the portal). Jan 14 v1 has everything live: the guided start-your-business flow (sign up, answer
    41  questions, agents draft a website, AEO starter pages and a booking page; the person edits and
    42  publishes), the agency, an enterprise option and the canvas. The agency delivers the websites we already build, plus AEO, plus the back-end
    43  systems (booking, CRM, follow-up). Fulfilled with tools we own: Mish (`od agency build`), zs-design,
    44  zs-business.
    45  
    46  **Prices for solo operators (ZAB-7):** agency Launch Kit **$1,500** one-off (site, portfolio, booking,
    47  AEO setup, social profiles); founding price **$750** for the first 3 clients in exchange for case-study
    48  rights (⚠ whether free build clients use these slots is open, ZAB-53); Care plan **$99/month**. Self-serve in three tiers: **Solo $49, Pro $99, Enterprise $499 a
    49  month** (the Enterprise figure is confirmed before it is published; the room said "500"), set by business size, features, seats and departments, with usage limits on image generation
    50  and agents. Meagan dissents: self-serve at $37 or less. No free trial: a 14-day money-back promise, no questions
    51  asked, and the account data is deleted on refund. The first month is the tier price. Devin drafts the
    52  tier limits (usage, seats, departments) by Dec 1.
    53  
    54  Price ladder for established businesses (sales kit of 2026-11-10, kept):
    55  $1,000 read-only check → website audit from $1,500 → assessment from $2,500 → first workflow from
    56  $5,000 → Care $750/month; Hub Studio $99/month, Pro $199/month. Floor: $200 per founder hour.
    57  
    58  **Who we serve: solo operators who sell online — products, or themselves as a service** (a physical
    59  service or what they know). Not narrowed to one niche. Mark (interior design) is an example and a possible free first client, not a
    60  confirmed prospect. Warm candidates named in the room are on ZAB-32. Target
    61  picks: build a data set of businesses ChatGPT and Claude recommend, study what the top ones do,
    62  and sell to similar businesses that are not featured yet (ZAB-50). Research:
    63  `research/04-solo-starters/segment-scores.md` (portfolio service solos score highest).
    64  
    65  ## 4. Three tracks, in parallel, no gates
    66  
    67  | Track | Outcome by launch | Owner | Tickets |
    68  |---|---|---|---|
    69  | A. Sell | Clients signed, delivered, paid; offer page live | Alex, Meagan | ZAB-1, 7, 32–38 |
    70  | B. Market | Launch campaign live; AEO pages ranking in AI answers | Meagan, Alex | ZAB-3, 4, 6, 17, 39–43 |
    71  | C. Canvas | Ships in the product on Jan 14; makes our launch assets (⚠ C-items due Dec 28 to confirm) | Alex, Devin | ZAB-8, 10–12, 22–31 |
    72  | Platform | Domain MCPs and agent roles (SEO/AEO, content, sales first) | Devin | ZAB-5, 14–16, 18, 21 |
    73  
    74  Weekly cycles W1 (Nov 17–23) to W10 (Jan 22–27) on the ZAB board. The board is set up (2026-11-17): 96 tickets, each
    75  with an owner, a module and a cycle; receipt `plane/setup-2026-11-17.receipt.json`. Soft-launch go/no-go: ZAB-44 on Jan 13. Backer: Devin raised it; no target, owner or timing yet (ZAB-48).
    76  Rhythm: Monday cycle review; a daily written check-in on the board (done, next, stuck); decisions
    77  logged the same day. Sell runs by email and text; no phone calls needed.
    78  Hours a week until Jan 27 (ZAB-46): Devin 40, Alex 15, Meagan 15 (minimum). About 70 plus AI.
    79  
    80  ## 5. The canvas (ZAB-8, changed in round 2)
    81  **Part of the product.** It must become lightweight and do everything a business needs to market
    82  itself: websites, video, 3D, not only site code. We also use it to market ourselves. Board view (Excalidraw) plus flow view
    83  (`@xyflow/react`), on Mish's media runtime (Higgsfield, HyperFrames, Kie) and `premium-video-engine`.
    84  Savee and Rebrand Gallery are live panels, links only. Paper is not used in this track.
    85  ⚠ Scope on Jan 14: nothing was cut ("we're gonna work hard, we got this"), but no feature list was
    86  stated. Devin confirms the Jan 14 canvas scope and the C-items due Dec 28 at the Nov 23 review (ZAB-22).
    87  Before it is sold, check that the media providers' terms allow customer-facing use (ZAB-56).
    88  
    89  **Savee reference board (ZAB-10, built 2026-11-19 through the Savee API, private).** Board "ZS Agent Business
    90  canvas refs": https://savee.com/devszerosum/boards/zs-agent-business-canvas-refs/ (board id
    91  `6afeaf823c9caf48bdf921d1`, short id `9pOJCIK`). Links only; nothing is copied into zs-design. Saves (id, Savee link, source):
    92  `6afeaf853c9caf48bdf9b7c7` https://savee.com/i/SWaEhDe/ (mobbin.com v0 web) ·
    93  `6afeaf853c9caf48bdf92bcb` https://savee.com/i/0xVT1jo/ (otm.work Tyler Mitchell) ·
    94  `6af3e4c43c9caf47285b1395` https://savee.com/i/1rWkOcU/ (equipo-exe.com editorial) ·
    95  `6afeaf853c9caf48bdf96855` https://savee.com/i/noUYkMn/ (land-book fernandopuente.es) ·
    96  `6afeaf853c9caf48bdf9ad35` https://savee.com/i/daWNMhN/ (Behance corporate site) ·
    97  `6afeaf853c9caf48bdf91f76` https://savee.com/i/IHzA9MA/ (Behance photographer landing) ·
    98  `6afeaf853c9caf48bdf94e27` https://savee.com/i/SaX9foN/ (ashfall.studio Raycash) ·
    99  `6afeaf853c9caf48bdf9ffde` https://savee.com/i/qCUeSHo/ (crsl.studio SWITCH) ·
   100  `6afeaf853c9caf48bdf971bc` https://savee.com/i/D3k_S4i/ (Framer, superpower). Connection code: `canvas/connectors/` (PR #1).
   101  
   102  
   103  ## 6. Rules that do not bend
   104  - A person approves every send to a real person, every public post and every new spend.
   105  - Agents read client data; they do not write it without approval of the exact action.
   106  - Client records and brand kits live in zs-business only.
   107  - Every shipped asset has a rights line: inputs, source, licence. A person checks every ad claim.
   108  - Higgsfield: log job IDs on the ticket. (The credit cap was removed in the grill, 2026-11-17.)
   109  - Spend approved in the grill: the Higgsfield Ultra plan at the Black Friday price (about 64% off);
   110    Devin confirms the exact amount before buying (ZAB-49).
   111  - Every ticket says what "done" looks like. One review round, then escalate.
   112  
   113  ## 7. What we do not do before launch
   114  MCP marketplaces, generic AI wrapper SaaS, faceless channels (AI avatars: open, ZAB-54), paid ads (tabled until the product is
   115  further along, checked every Monday; Devin said yes in principle, ZAB-47), copying third-party
   116  catalogues (Savee, Rebrand Gallery, Refero, 60fps).
   117  
   118  ## 7a. Marketing (ZAB-3)
   119  Channel 1: a build-in-public short vertical video on Instagram and TikTok every day
   120  ("Day 1 of 58: building a company that lets anyone build a business from nothing"), with b-roll of
   121  the build. No revenue promise in the hook. No director. Over the next few days the team builds the
   122  account, content pillars, scripts and calendar together; filming starts at the Nov 23 meeting, and the
   123  three of us film together each week when we meet (ZAB-17). Per-person "problem I hit today" videos are
   124  a content idea. Meagan does not want to be a public face; she may appear in the first or the last
   125  video. The first post date is open. Channel 2: warm email (approver and sender open, ZAB-55). AEO
   126  content runs alongside. Cold email after the name: each person brings 5 names to the Monday Nov 23
   127  review (Mishmash is out: a different company); we pick one and register the domain that day, then set
   128  up mailboxes, warm them up and send (ZAB-51, ZAB-40, ZAB-41). Send date, tool and spend cap are open.
   129  Devin's 3 existing addresses can be used to practise.
   130  
   131  ## 8. How we measure
   132  Paid pilots, accepted work, cash collected, booked calls, and AI-answer citations for our 20 target
   133  prompts. Not asset counts.
   134  
   135  ## 9. Where things are
   136  - Board: ZS LazyGurl → project ZAB (96 tickets, cycles W1–W10; set up 2026-11-17, receipt
   137    `plane/setup-2026-11-17.receipt.json`). CLI: `zs-plane list --project ZAB`.
   138  - Plan: `plans/v3-launch-plan-jan14.md` (v1 and v2 kept for reference).
   139  - Decisions: `meeting/decisions.md` (also posted on the tickets).
   140  - Research: `research/02-meeting-questions/answers.md`, `research/01-mcp-discovery/`.

codex
I’m applying the verification-before-completion skill. I’m checking the static scanner and network evidence against both valid inputs and bypass cases.
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc 'ls 03-pipelines/verify 08-audit/checks' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
03-pipelines/verify:
PIPELINE.md
__init__.py
__pycache__
astra.py
capmeasure.py
checklib.py
cli.py
codegate.py
ctx.py
daylib.py
decisions.py
disposition_migrations.py
findings.py
index.py
masked_read.py
runner.py
tests
vrubric.py

08-audit/checks:
A1.py
A2.py
A3.py
A4.py
B1.py
B2.py
B3.py
B4.py
B5.py
C1.py
C2.py
C3.py
C4.py
D1.py
D2.py
D3.py
D4.py
D5.py
D6.py
D7.py
D8.py
E1.py
E2.py
E3.py
E4.py
F1.py
F2.py
G1.py
G2.py
H1.py
H2.py
HG1.py
HG2.py
HG3.py
HG4.py
HG5.py
HG6.py
HG7.py
HG8.py
HG9.py
I1.py
I2.py
I3.py
I4.py
J1.py
K1.py
__pycache__
reviews

exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 08-audit/checks/HG4.py 221 440' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 08-audit/checks/HG4.py 441 660' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 08-audit/findings.jsonl 457 463' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 72ms:
   457  {"file":"08-audit/checks/HG4.py","finding_ids":["R319","R129","R676"],"fix":"DENY and ALLOW are now verifier-owned constants in HG4. Audit hosts are case-folded and must be non-empty, not denied and on ALLOW. The raw runs.jsonl pass checks each model_call row's hosts against ALLOW.","id":"P13-HG4-1","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-carbon-HGa.md; 08-audit/checks/reviews/transcripts/round1-HGa.md; 08-audit/checks/reviews/transcripts/audit-grok-HGa.md","status":"fixed","title":"Allow and deny lists come from the audited program, and empty hosts pass","verdict":"Real"}
   458  {"file":"08-audit/checks/HG4.py","finding_ids":["R130"],"fix":"Both run logs are parsed line by line, and any malformed or non-object line fails the part.","id":"P13-HG4-2","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-HGa.md","status":"fixed","title":"ctx.jsonl silently drops malformed rows","verdict":"Real"}
   459  {"file":"08-audit/checks/HG4.py","finding_ids":["R131","R673"],"fix":"Only destination-named fields (host(s), endpoint(s), url, base_url, endpoint_hosts, destination) are checked, case-folded, against the deny list. Error text is no longer matched.","id":"P13-HG4-3","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-HGa.md; 08-audit/checks/reviews/transcripts/audit-grok-HGa.md","status":"fixed","title":"The blob search is case-sensitive and matches diagnostic text","verdict":"Real"}
   460  {"file":"08-audit/checks/HG4.py","finding_ids":["R500"],"fix":"Only event == model_call rows are counted, at least one is required, and each must carry a non-empty hosts list. Exact equality with `models audit` is not required because the live log grows while checks run.","id":"P13-HG4-4","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-deepseek-HGa.md","status":"fixed","title":"n counts every run row, so a log with only start rows passes","verdict":"Real"}
   461  {"file":"08-audit/checks/HG4.py","finding_ids":["R327"],"fix":"envsafe.tool_env and clean_env are now called with an explicit parent mapping, and os.environ is never touched. A scan of every subprocess call site for tool_env use is not added; the env_report check in HG4-6 covers the model children.","id":"P13-HG4-5","package":"P13","severity":"WARN","source":"08-audit/checks/reviews/transcripts/audit-carbon-HGa.md","status":"fixed","title":"The test mutates os.environ in the shared runner process","verdict":"Real"}
   462  {"file":"08-audit/checks/HG4.py","finding_ids":["R132","R314","R501","R675"],"fix":"The probe now starts a real child through ctx.sh without env -i and lists which billed key names it sees (must be []). Every model_call row's env_report.billed_keys_present must be exactly false. No launchd plist or .env file may name a billed key.","id":"P13-HG4-6","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-HGa.md; 08-audit/checks/reviews/transcripts/audit-carbon-HGa.md; 08-audit/checks/reviews/transcripts/audit-deepseek-HGa.md; 08-audit/checks/reviews/transcripts/audit-grok-HGa.md","status":"fixed","title":"`env -i` clears the env inside the probe, so 'absent' is always printed","verdict":"Real"}
   463  {"file":"08-audit/checks/HG4.py","finding_ids":["R133","R316","R498","R674"],"fix":"Zero hits are now required across bin, 02-stack, 03-pipelines and 04-agents. Python is checked by AST: billed URLs or host literals anywhere except deny-named assignments and docstrings, plus Anthropic/OpenAI clients without base_url. Shell/JS and bin scripts are checked for scheme URLs, case-insensitively.","id":"P13-HG4-7","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-HGa.md; 08-audit/checks/reviews/transcripts/audit-carbon-HGa.md; 08-audit/checks/reviews/transcripts/audit-deepseek-HGa.md; 08-audit/checks/reviews/transcripts/audit-grok-HGa.md","status":"fixed","title":"len(code) <= 3 lets up to three files call billed hosts, and bin/02-stack/04-agents and SDK clients are not scanned","verdict":"Real"}

 succeeded in 88ms:
   221              bindings.update((k, v) for k, v in (kws or {}).items() if k in bindings)
   222              if fn.args.vararg:
   223                  bindings[fn.args.vararg.arg] = join(*args[len(positional):])
   224              if fn.args.kwarg:
   225                  bindings[fn.args.kwarg.arg] = self.mapping({k: v for k, v in (kws or {}).items() if k not in bindings})
   226              if spread or None in (kws or {}):
   227                  bindings = {k: join(v, *args, *(kws or {}).values()) for k, v in bindings.items()}
   228              context = key, tuple(sorted(inherited.items())), tuple(sorted(bindings.items()))
   229              if context in self.active:
   230                  return join(*args, *(kws or {}).values())
   231              if len(self.active) >= 32:
   232                  hits.append("local call depth exceeds static proof limit")
   233                  return (frozenset(), unknown[1], True)
   234              self.active.add(context)
   235              body = [ast.Return(value=fn.body)] if isinstance(fn, ast.Lambda) else fn.body
   236              result = self.scope(body, inherited, bindings, frames)
   237              self.active.remove(context)
   238              return result
   239  
   240          def bind(self, target, value):
   241              if isinstance(target, ast.Name):
   242                  self.env[target.id] = value
   243                  self.local.add(target.id)
   244              elif isinstance(target, (ast.Tuple, ast.List)):
   245                  for t in target.elts:
   246                      self.bind(t, value)
   247              elif isinstance(target, ast.Attribute):
   248                  if target.attr in DEST_KEYS:
   249                      old = self.value(target.value)
   250                      if any("()@" in p for p in old[0]):
   251                          self.env.update((k, (old[0], value[1], value[2])) for k, v in list(self.env.items()) if v == old)
   252                  self.env[ast.unparse(target)] = value
   253                  self.local.add(ast.unparse(target))
   254                  for p in self.value(target.value)[0] & {"openai", "anthropic"}:
   255                      self.env[p + "." + target.attr] = value
   256                      self.local.add(p + "." + target.attr)
   257              elif isinstance(target, ast.Subscript):
   258                  base = self.value(target.value)
   259                  self.value(target.slice)
   260                  for p in base[0]:
   261                      if p in self.mappings:
   262                          self.mappings[p][None] = join(value, unknown)
   263  
   264          def value(self, n):
   265              charge()
   266              if isinstance(n, ast.Name):
   267                  return self.env.get(n.id, (frozenset({n.id}), unknown[1], False))
   268              if isinstance(n, ast.Constant):
   269                  return (frozenset(), frozenset({n.value if type(n.value) in {str, int} else None}),
   270                          isinstance(n.value, str) and _denied(n.value))
   271              if isinstance(n, ast.Attribute):
   272                  if ast.unparse(n) in self.env:
   273                      return self.env[ast.unparse(n)]
   274                  base = self.value(n.value)
   275                  return (frozenset(p + "." + n.attr for p in base[0]), base[1], base[2])
   276              if isinstance(n, ast.BinOp) and isinstance(n.op, ast.Add):
   277                  return concat(self.value(n.left), self.value(n.right))
   278              if isinstance(n, ast.JoinedStr):
   279                  value = (frozenset(), frozenset({""}), False)
   280                  for part in n.values:
   281                      value = concat(value, self.value(part))
   282                  return value
   283              if isinstance(n, ast.FormattedValue):
   284                  value = self.value(n.value)
   285                  return value if n.format_spec is None and n.conversion in {-1, 115} else (value[0], unknown[1], tainted(value))
   286              if isinstance(n, ast.NamedExpr):
   287                  v = self.value(n.value)
   288                  self.bind(n.target, v)
   289                  return v
   290              if isinstance(n, ast.Lambda):
   291                  return self.define(n)
   292              if isinstance(n, ast.Dict):
   293                  items = {}
   294                  for key, node in zip(n.keys, n.values):
   295                      value = self.value(node)
   296                      if key is None:
   297                          items.update(self.unpack(value))
   298                      else:
   299                          keys = self.value(key)[1]
   300                          if len(keys) == 1 and all(isinstance(k, str) for k in keys):
   301                              items[next(iter(keys))] = value
   302                          else:
   303                              items[None] = join(value, unknown)
   304                  return self.mapping(items)
   305              if isinstance(n, ast.Subscript):
   306                  base, key = self.value(n.value), self.value(n.slice)
   307                  if base[0] and all(p in self.mappings for p in base[0]):
   308                      items = self.unpack(base)
   309                      return join(*(items.get(k, unknown) for k in key[1]), *([items[None]] if None in items else []))
   310                  return join(base, unknown)
   311              if isinstance(n, (ast.ListComp, ast.SetComp, ast.DictComp, ast.GeneratorExp)):
   312                  saved = self.env
   313                  self.env = dict(saved)
   314                  for g in n.generators:
   315                      self.bind(g.target, self.value(g.iter))
   316                      for condition in g.ifs:
   317                          self.value(condition)
   318                  v = join(*(self.value(x) for x in ([n.key, n.value] if isinstance(n, ast.DictComp) else [n.elt])))
   319                  self.env = saved
   320                  return v
   321              if isinstance(n, ast.Call):
   322                  fn = self.value(n.func)
   323                  args = [self.value(a) for a in n.args]
   324                  kws = {}
   325                  for k in n.keywords:
   326                      value = self.value(k.value)
   327                      kws.update({k.arg: value} if k.arg is not None else self.unpack(value))
   328                  passed = join(*args, *kws.values())
   329                  transport = join(*(v for k, v in kws.items() if k in TRANSPORT_KEYS or k is None))
   330                  headers = self.unpack(kws["headers"]) if "headers" in kws else {}
   331                  transport = join(transport, *(v for k, v in headers.items() if k is None or k.lower() in {"host", ":authority"}))
   332                  local = [self.invoke(p, args, kws, any(isinstance(a, ast.Starred) for a in n.args))
   333                           for p in fn[0] if p in self.functions]
   334                  sdk = any(p in SDK or p in {f"{m}.{s}" for m in ("openai", "anthropic") for s in SDK} for p in fn[0])
   335                  client = sdk or any(p.startswith(NET) and p.rsplit(".", 1)[-1] in CLIENT for p in fn[0])
   336                  sdk_method = any("()@" in p and p.split("()@", 1)[0].rsplit(".", 1)[-1] in SDK for p in fn[0])
   337                  connection_method = any("()@" in p and p.split("()@", 1)[0].rsplit(".", 1)[-1] in CONNECTION for p in fn[0])
   338                  modules = {p.split(".", 1)[0] for p in fn[0] if p.startswith(("openai.", "anthropic."))
   339                             and "()@" not in p and p.rsplit(".", 1)[-1] in SDK_METHODS}
   340                  request = sdk_method or bool(modules) or any(p.startswith(NET) and p.rsplit(".", 1)[-1] in REQUEST for p in fn[0])
   341                  base = kws.get("base_url", unknown)
   342                  if any(p.startswith(NET) and p.rsplit(".", 1)[-1] in {"ProxyManager", "ClientSession"} for p in fn[0]):
   343                      base = kws.get("base_url", kws.get("proxy_url", args[0] if args else unknown))
   344                  connections = {p.rsplit(".", 1)[-1] for p in fn[0] if p.startswith(NET)
   345                                 and p.rsplit(".", 1)[-1] in CONNECTION}
   346                  if connections:
   347                      host = kws.get("host", args[0] if args else unknown)
   348                      schemes = frozenset("https://" if p.startswith("HTTPS") else "http://" for p in connections)
   349                      base = concat((frozenset(), schemes, False), host)
   350                      if "port" in kws or len(args) > 1:
   351                          port = kws.get("port", args[1] if len(args) > 1 else unknown)
   352                          suffix = (frozenset(), frozenset(":" + str(s) if type(s) is int or isinstance(s, str) and s.isdecimal()
   353                                                           else None for s in port[1]), port[2])
   354                          base = concat(base, suffix)
   355                  if None in kws:
   356                      base = join(base, kws[None], unknown)
   357                  endpoint = join(*(self.env.get(m + ".base_url", unknown) for m in modules)) if modules else fn if sdk_method else base
   358                  if (sdk or sdk_method or modules) and (tainted(endpoint) or not endpoint[1]
   359                          or any(not isinstance(s, str) or not s.startswith(("http://", "https://"))
   360                                 or _bare(s) not in ALLOW for s in endpoint[1])):
   361                      hits.append(f"line {n.lineno}: SDK endpoint is not proven allow-listed")
   362                  if (client or request) and (tainted(fn) or tainted(base) or tainted(transport)):
   363                      hits.append(f"line {n.lineno}: deny-list value reaches a request")
   364                  if request and not sdk:
   365                      if connection_method and any(not isinstance(s, str) or _bare(s) not in ALLOW for s in fn[1]):
   366                          hits.append(f"line {n.lineno}: connection endpoint is not proven allow-listed")
   367                      pos = 1 if any(p.rsplit(".", 1)[-1] == "request" or p in {"requests.Request", "httpx.Request"}
   368                                     for p in fn[0]) else 0
   369                      destination = endpoint if sdk_method or modules else next((kws[k] for k in ("url", "host", "endpoint") if k in kws),
   370                                                                                args[pos] if len(args) > pos else unknown)
   371                      if None in kws and not (sdk_method or modules):
   372                          destination = join(destination, kws[None], unknown)
   373                      if any(isinstance(s, str) and s.startswith("/") for s in destination[1]):
   374                          destination = concat(fn, destination)
   375                      if tainted(destination):
   376                          hits.append(f"line {n.lineno}: deny-list destination reaches a request")
   377                      if not destination[1] or any(not isinstance(s, str) for s in destination[1]):
   378                          hits.append(f"line {n.lineno}: request destination is unresolved")
   379                  if client:
   380                      return (frozenset(f"{p}()@{n.lineno}:{n.col_offset}" for p in fn[0]), base[1], tainted(base) or tainted(transport))
   381                  if local:
   382                      return join(*local)
   383                  if not client and not request:
   384                      # Opaque calls may mutate a mapping or an alias passed to them.
   385                      for v in (fn, *args, *kws.values()):
   386                          for p in v[0]:
   387                              key = p.split(".", 1)[0]
   388                              if key in self.mappings:
   389                                  self.mappings[key][None] = unknown
   390                  return (frozenset(), unknown[1], passed[2])
   391              return join(*(self.value(c) for c in ast.iter_child_nodes(n))) if n is not None else unknown
   392  
   393          def visit(self, n):
   394              charge()
   395              return self.value(n) if isinstance(n, ast.expr) else super().visit(n)
   396  
   397          def visit_Assign(self, n):
   398              value = self.value(n.value)
   399              for target in n.targets:
   400                  self.bind(target, value)
   401  
   402          def visit_AnnAssign(self, n):
   403              if n.value is not None:
   404                  self.bind(n.target, self.value(n.value))
   405  
   406          def visit_AugAssign(self, n):
   407              combine = concat if isinstance(n.op, ast.Add) else join
   408              self.bind(n.target, combine(self.value(n.target), self.value(n.value)))
   409  
   410          def visit_Import(self, n):
   411              for alias in n.names:
   412                  name = alias.name if alias.asname else alias.name.split(".")[0]
   413                  self.env[alias.asname or name] = (frozenset({name}), unknown[1], False)
   414                  self.local.add(alias.asname or name)
   415  
   416          def visit_ImportFrom(self, n):
   417              for alias in n.names:
   418                  self.env[alias.asname or alias.name] = (frozenset({f"{n.module}.{alias.name}"}), unknown[1], False)
   419                  self.local.add(alias.asname or alias.name)
   420  
   421          def visit_FunctionDef(self, n):
   422              for d in n.decorator_list:
   423                  self.value(d)
   424              self.bind(ast.Name(id=n.name), self.define(n))
   425  
   426          def visit_Return(self, n):
   427              self.returns.append(self.value(n.value))
   428  
   429          visit_AsyncFunctionDef = visit_FunctionDef
   430  
   431          def visit_ClassDef(self, n):
   432              self.snapshot()
   433              self.scope(n.body, self.env, parents=self.frames)
   434              self.bind(ast.Name(id=n.name), unknown)
   435  
   436          def merge(self, a, b):
   437              self.env = {k: join(a.get(k, unknown), b.get(k, unknown)) for k in a.keys() | b.keys()}
   438  
   439          def visit_If(self, n):
   440              self.value(n.test)

 succeeded in 101ms:
   441              before = dict(self.env)
   442              cells = self.cells()
   443              for stmt in n.body:
   444                  self.visit(stmt)
   445              yes_cells = self.cells()
   446              yes, self.env = self.env, dict(before)
   447              self.restore_cells(cells)
   448              for stmt in n.orelse:
   449                  self.visit(stmt)
   450              no_cells = self.cells()
   451              self.merge(yes, self.env)
   452              self.merge_cells(yes_cells, no_cells)
   453  
   454          def visit_Match(self, n):
   455              subject = self.value(n.subject)
   456              before, branches = dict(self.env), []
   457              cells, cell_branches = self.cells(), []
   458  
   459              def irrefutable(pattern):
   460                  return (isinstance(pattern, ast.MatchAs) and (pattern.pattern is None or irrefutable(pattern.pattern))
   461                          or isinstance(pattern, ast.MatchOr) and any(irrefutable(p) for p in pattern.patterns))
   462  
   463              for case in n.cases:
   464                  self.env = dict(before)
   465                  self.restore_cells(cells)
   466                  self.value(case.pattern)
   467                  for pattern in ast.walk(case.pattern):
   468                      name = getattr(pattern, "name", None) or getattr(pattern, "rest", None)
   469                      if name:
   470                          self.bind(ast.Name(id=name), subject if pattern is case.pattern and isinstance(pattern, ast.MatchAs) else unknown)
   471                  if case.guard is not None:
   472                      self.value(case.guard)
   473                      before = {k: join(before.get(k, unknown), self.env.get(k, unknown)) for k in before.keys() | self.env.keys()}
   474                      self.merge_cells(cells, self.cells())
   475                      cells = self.cells()
   476                  for stmt in case.body:
   477                      self.visit(stmt)
   478                  branches.append(self.env)
   479                  cell_branches.append(self.cells())
   480              if not any(case.guard is None and irrefutable(case.pattern) for case in n.cases):
   481                  branches.append(before)
   482                  cell_branches.append(cells)
   483              self.env = {k: join(*(branch.get(k, unknown) for branch in branches)) for k in set().union(*branches)}
   484              self.merge_cells(*cell_branches)
   485  
   486          def loop(self, n, value=None):
   487              # Iterate loop-carried values to a fixed point; widen growth to unknown.
   488              changed = set()
   489              for _ in range(16):
   490                  before = dict(self.env)
   491                  cells = self.cells()
   492                  if value is None:
   493                      self.value(n.test)
   494                  else:
   495                      self.bind(n.target, value)
   496                  for stmt in n.body:
   497                      self.visit(stmt)
   498                  self.merge(before, self.env)
   499                  self.merge_cells(cells, self.cells())
   500                  after = self.cells()
   501                  changed = {k for k in before.keys() | self.env.keys() if before.get(k) != self.env.get(k)}
   502                  if not changed and {k: v for k, (_, v) in cells.items()} == {k: v for k, (_, v) in after.items()}:
   503                      break
   504              else:
   505                  for k in changed:
   506                      v = self.env[k]
   507                      self.env[k] = (v[0], unknown[1], tainted(v))
   508                  for key, (frame, values) in after.items():
   509                      for k, v in values.items():
   510                          if cells.get(key, (None, {}))[1].get(k) != v:
   511                              frame[k] = (v[0], unknown[1], tainted(v))
   512                  # Check sinks once more with the widened state.
   513                  if value is None:
   514                      self.value(n.test)
   515                  for stmt in n.body:
   516                      self.visit(stmt)
   517              for stmt in n.orelse:
   518                  self.visit(stmt)
   519  
   520          def visit_For(self, n):
   521              self.loop(n, self.value(n.iter))
   522  
   523          visit_AsyncFor = visit_For
   524  
   525          def visit_While(self, n):
   526              self.loop(n)
   527  
   528          def visit_Try(self, n):
   529              before = dict(self.env)
   530              cells = self.cells()
   531              for stmt in n.body:
   532                  self.visit(stmt)
   533              self.merge(before, self.env)
   534              self.merge_cells(cells, self.cells())
   535              possible = dict(self.env)
   536              possible_cells = self.cells()
   537              for stmt in n.orelse:
   538                  self.visit(stmt)
   539              completed = dict(self.env)
   540              completed_cells = self.cells()
   541              for handler in n.handlers:
   542                  self.env = dict(possible)
   543                  self.restore_cells(possible_cells)
   544                  self.visit(handler)
   545                  completed = {k: join(completed.get(k, unknown), self.env.get(k, unknown))
   546                               for k in completed.keys() | self.env.keys()}
   547                  self.merge_cells(completed_cells, self.cells())
   548                  completed_cells = self.cells()
   549              self.env = completed
   550              self.restore_cells(completed_cells)
   551              for stmt in n.finalbody:
   552                  self.visit(stmt)
   553  
   554          visit_TryStar = visit_Try
   555  
   556          def visit_With(self, n):
   557              for item in n.items:
   558                  self.bind(item.optional_vars, self.value(item.context_expr))
   559              for stmt in n.body:
   560                  self.visit(stmt)
   561  
   562          visit_AsyncWith = visit_With
   563  
   564      scan = Scan()
   565      try:
   566          scan.scope(tree.body, {})
   567          # Uncalled entry points still need a static scan; invoked closures use only their call-site cells.
   568          while pending := [key for key in scan.functions if key not in scan.called]:
   569              for key in pending:
   570                  if key not in scan.called:
   571                      scan.invoke(key)
   572      except (ProofLimit, RecursionError):
   573          # Fresh mappings in nested loops and recursive closures may never converge.
   574          hits.append("Python static proof limit exceeded; source safety is unproven")
   575      return hits
   576  
   577  
   578  def _js_hits(src):
   579      """Check constructed request destinations and SDK endpoints without executing JavaScript."""
   580      hits = [f"line {i}: denied host literal" for i, line in enumerate(src.splitlines(), 1) if URL_RX.search(line)]
   581      lexer = re.compile(r'''(?P<comment>//[^\n]*|/\*[\s\S]*?\*/)|"(?:\\.|[^"\\])*"|'(?:\\.|[^'\\])*'|`(?:\\.|[^`\\])*`|[\w$]+|\.\.\.|[^\s]''')
   582      lexed = [m for m in lexer.finditer(src) if m.lastgroup != "comment"]
   583      tokens = [m[0] for m in lexed]
   584      code, aliases, namespaces = " ".join(tokens), set(SDK), set()
   585      for m in re.finditer(r'''\bimport\s+([^;]*?)\s+from\s+(['"])(?:openai|@anthropic-ai/sdk)\2''', code):
   586          clause = m[1]
   587          default = re.match(r"([\w$]+)", clause)
   588          if default:
   589              aliases.add(default[1])
   590          namespace = re.search(r"\*\s+as\s+([\w$]+)", clause)
   591          if namespace:
   592              namespaces.add(namespace[1])
   593          for name in re.finditer(r"\b(" + "|".join(sorted(SDK | {"default"})) + r")\b(?:\s+as\s+([\w$]+))?", clause):
   594              aliases.add(name[2] or name[1])
   595      for m in re.finditer(r'''\b([\w$]+)\s*=\s*require\s*\(\s*(['"])(?:openai|@anthropic-ai/sdk)\2\s*\)''', code):
   596          aliases.add(m[1])
   597          namespaces.add(m[1])
   598      for m in re.finditer(r'''\{([^{}]*)\}\s*=\s*require\s*\(\s*(['"])(?:openai|@anthropic-ai/sdk)\2\s*\)''', code):
   599          for name in re.finditer(r"\b(" + "|".join(sorted(SDK | {"default"})) + r")\b(?:\s*:\s*([\w$]+))?", m[1]):
   600              aliases.add(name[2] or name[1])
   601      assignments = re.findall(r"\b([\w$]+)\s*=\s*([\w$]+)(?:\s*\.\s*([\w$]+))?", code)
   602      while True:
   603          added = {name for name, root, attr in assignments if root in aliases and not attr
   604                   or root in namespaces and attr in SDK | {"default"}}
   605          if added <= aliases:
   606              break
   607          aliases.update(added)
   608      pairs, stack = {}, []
   609      for i, token in enumerate(tokens):
   610          if token in {"(", "[", "{"}:
   611              stack.append(i)
   612          elif token in {")", "]", "}"}:
   613              if stack and tokens[stack[-1]] == {")": "(", "]": "[", "}": "{"}[token]:
   614                  pairs[stack.pop()] = i
   615  
   616      def literal(token):
   617          try:
   618              return ast.literal_eval(token) if token.startswith(("'", '"')) else None
   619          except (ValueError, SyntaxError):
   620              return None
   621  
   622      values = {}
   623  
   624      def concatenate(a, b):
   625          return {x + y if isinstance(x, str) and isinstance(y, str) else None for x in a for y in b}
   626  
   627      def evaluate(parts):
   628          if not parts:
   629              return {None}
   630          depth, top = 0, []
   631          for k, t in enumerate(parts):
   632              if depth == 0:
   633                  top.append(k)
   634              depth += (t in {"(", "[", "{"}) - (t in {")", "]", "}"})
   635          if top == [0] and parts[0] == "(" and parts[-1] == ")":
   636              return evaluate(parts[1:-1])
   637          plus = [k for k in top if parts[k] == "+"]
   638          if plus:
   639              result, start = {""}, 0
   640              for end in [*plus, len(parts)]:
   641                  result = concatenate(result, evaluate(parts[start:end]))
   642                  start = end + 1
   643              return result
   644          if len(parts) != 1:
   645              return {None}
   646          [masked:16]
   647          if token.startswith("`"):
   648              result = {""}
   649              for segment in re.split(r"(\$\{[^{}]*\})", token[1:-1]):
   650                  part = evaluate([m[0] for m in lexer.finditer(segment[2:-1])]) if segment.startswith("${") else {segment}
   651                  result = concatenate(result, part)
   652              return result
   653          text = literal(token)
   654          return {text} if isinstance(text, str) else values.get(token, {None})
   655  
   656      def expression_end(start, limit):
   657          k = start
   658          while k < limit:
   659              if tokens[k] in {";", ",", ")", "]", "}", "const", "let", "var", "return"}:
   660                  break

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc 'ls 03-pipelines/verify/tests' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
__init__.py
__pycache__
test_acceptance_core.py
test_acceptance_review.py
test_auth_run_css.py
test_core_review_fixes.py
test_decision_ticks.py
test_meta_refresh.py
test_review_evidence.py
test_review_regressions.py
test_session_html_resources.py
test_source_execution_confirmation.py
test_status_and_foreign_content.py
test_verifier_boundaries.py
test_verify.py

exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 08-audit/checks/HG4.py 661 890' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 08-audit/checks/HG4.py 891 1116' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc "python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py --grep 'HG4|network|def (all_of|sh|engine|files|text)|class (Ctx|Shared)' 03-pipelines/verify/ctx.py 03-pipelines/verify/runner.py 03-pipelines/verify/codegate.py 03-pipelines/verify/daylib.py 03-pipelines/verify/capmeasure.py 03-pipelines/verify/astra.py 03-pipelines/verify/checklib.py" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 25ms:
   661              if k > start and "\n" in src[lexed[k - 1].end():lexed[k].start()] \
   662                      and tokens[k - 1] not in {"+", "=", ".", "?", ":"} and tokens[k] not in {"+", ".", "(", "?"}:
   663                  break
   664              k = pairs.get(k, k) + 1
   665          return k
   666  
   667      for i, token in enumerate(tokens):
   668          if re.fullmatch(r"[\w$]+", token) and i + 1 < len(tokens):
   669              augmented = tokens[i + 1:i + 3] == ["+", "="]
   670              if augmented or tokens[i + 1] == "=" and tokens[i + 2:i + 3] not in (["="], [">"]):
   671                  start = i + (3 if augmented else 2)
   672                  value = evaluate(tokens[start:expression_end(start, len(tokens))])
   673                  values[token] = concatenate(values.get(token, {None}), value) if augmented else value
   674          request = token in {"fetch", "Request"} or i >= 2 and tokens[i - 1] == "." \
   675              and tokens[i - 2] in {"axios", "http", "https", "undici", "got"} and token in REQUEST
   676          if request and tokens[i + 1:i + 2] == ["("] and i + 1 in pairs:
   677              start = i + 2
   678              destination = evaluate(tokens[start:expression_end(start, pairs[i + 1])])
   679              if any(isinstance(s, str) and _denied(s) for s in destination):
   680                  hits.append("constructed denied destination reaches a request")
   681              if not destination or any(not isinstance(s, str) for s in destination):
   682                  hits.append("request destination is unresolved")
   683  
   684      for i, token in enumerate(tokens):
   685          if token != "new" or i + 2 >= len(tokens):
   686              continue
   687          j, path = i + 2, [tokens[i + 1]]
   688          while j + 1 < len(tokens) and tokens[j] == ".":
   689              path.append(tokens[j + 1])
   690              j += 2
   691          if not (path[0] in aliases and len(path) == 1 or path[-1] in SDK
   692                  or path[0] in namespaces and path[-1] == "default"):
   693              continue
   694          options, valid = [], False
   695          if j + 1 < len(tokens) and tokens[j] == "(" and tokens[j + 1] == "{" and j in pairs and j + 1 in pairs:
   696              end = pairs[j + 1]
   697              valid = tokens[end + 1:pairs[j]] in ([], [","])
   698              start = k = j + 2
   699              while k < end:
   700                  if tokens[k] == ",":
   701                      options.append(tokens[start:k])
   702                      start = k + 1
   703                  k = pairs.get(k, k) + 1
   704              options.append(tokens[start:end])
   705          bases = [p for p in options if p and (p[0] == "baseURL" or literal(p[0]) == "baseURL")]
   706          valid = valid and len(bases) == 1 and not any(p and p[0] in {"...", "["} for p in options)
   707          base = bases[0] if len(bases) == 1 else []
   708          endpoint = literal(base[2]) if len(base) == 3 and base[1] == ":" else None
   709          if not valid or not isinstance(endpoint, str) or not endpoint.startswith(("http://", "https://")) \
   710                  or _denied(endpoint) or _bare(endpoint) not in ALLOW:
   711              hits.append("SDK endpoint is not proven allow-listed")
   712      return hits
   713  
   714  
   715  RESOLVED = re.compile(r"^resolved:\s*(\{.*\})\s*$", re.M)
   716  CONN = re.compile(r"->(\[[0-9a-fA-F:.]+\]|[0-9a-fA-F:.]+):\d+")
   717  CAPTURE = re.compile(r"^capture:\s*(\{.*\})\s*$", re.M)
   718  NETWORK = "openmausbot/receipts/d-no-billing-key-no-api-traffic.txt"
   719  SUBSCRIPTION = {
   720      "api.anthropic.com": {"claude-cli-oauth", "127.0.0.1:11455", "localhost:11455"},
   721      "api.openai.com": {"codex-cli-oauth", "127.0.0.1:11456", "localhost:11456"},
   722  }
   723  
   724  
   725  def _ip(value):
   726      try:
   727          address = ipaddress.ip_address(value.strip("[]"))
   728          return str(address.ipv4_mapped or address) if isinstance(address, ipaddress.IPv6Address) else str(address)
   729      except ValueError:
   730          raise ValueError("invalid IP address") from None
   731  
   732  
   733  def _time(value):
   734      if not isinstance(value, str):
   735          raise ValueError("missing timestamp")
   736      at = datetime.fromisoformat(value)
   737      if at.tzinfo is None:
   738          raise ValueError("timestamp needs timezone")
   739      return at
   740  
   741  
   742  def _call_window(call):
   743      # RunHandle.started_at belongs to the job; created_at and duration_s describe this call.
   744      ended = _time(call.get("call_ended_at", call.get("ended_at", call.get("created_at", call.get("at")))))
   745      duration = call.get("duration_s")
   746      if "duration_s" in call and (type(duration) not in {int, float} or not math.isfinite(duration) or duration < 0):
   747          raise ValueError("invalid call duration")
   748      began = call.get("call_started_at", call.get("at"))
   749      if began is not None:
   750          began = _time(began)
   751      elif "ended_at" in call:
   752          began = _time(call.get("started_at"))
   753      elif duration is not None:
   754          try:
   755              began = ended - timedelta(seconds=duration)
   756          except OverflowError:
   757              raise ValueError("invalid call duration") from None
   758      else:
   759          raise ValueError("missing per-call timing")
   760      if ended < began or "started_at" in call and _time(call["started_at"]) > began:
   761          raise ValueError("invalid model call window")
   762      return began, ended
   763  
   764  
   765  def _traffic_receipts(ctx):
   766      """The selected run's network receipts: each lists the addresses the denied
   767      hosts resolved to and the live connections a tool opened during a turn. Returns (receipts read, connections to a denied
   768      host's address, [receipt, host, address, count])."""
   769      hits, n = [], 0
   770      for f in ctx.files(ctx.A / "openmausbot/receipts", "*.txt"):
   771          text = ctx.text(ctx.rel(f))
   772          ctx.sha(ctx.rel(f))
   773          n += 1
   774          m = RESOLVED.search(text)
   775          if not m:
   776              continue
   777          try:
   778              res = json.loads(m.group(1))
   779          except ValueError:
   780              hits.append((f.name, "unparsable resolved line", "", 0))
   781              continue
   782          peers = [x.strip("[]") for x in CONN.findall(text)]
   783          for host, addrs in (res.items() if isinstance(res, dict) else []):
   784              if not _denied(host):
   785                  continue
   786              for a in addrs if isinstance(addrs, list) else []:
   787                  c = peers.count(a)
   788                  if c:
   789                      hits.append((f.name, host, a, c))
   790      return n, hits
   791  
   792  
   793  def _network_part(ctx):
   794      """Bind the selected run's receipts to audited model calls and validate every child's policy."""
   795      bad, count = [], 0
   796      expected, covered = {}, set()
   797      for rel in ("data/runs.jsonl", "data/_rehearsal/runs.jsonl"):
   798          for i, ln in enumerate(ctx.text(rel).splitlines(), 1):
   799              if not ln.strip():
   800                  continue
   801              try:
   802                  call = json.loads(ln)
   803                  if not isinstance(call, dict):
   804                      raise ValueError("invalid run log row")
   805                  if call.get("event") != "model_call":
   806                      continue
   807                  turn = call.get("turn_id", call.get("run_id"))
   808                  if not isinstance(turn, str) or not turn.strip():
   809                      raise ValueError("model call has no turn/run identity")
   810                  began, ended = _call_window(call)
   811                  hs = call.get("hosts")
   812                  if not isinstance(hs, list) or not hs or not all(isinstance(h, str) and _bare(h) in ALLOW for h in hs):
   813                      raise ValueError("model call has no allowed routes")
   814                  expected.setdefault(turn, []).append(((rel, i), began, ended, {_bare(h) for h in hs}))
   815              except (ValueError, TypeError):
   816                  bad.append(f"{rel}:{i}: model call identity, timing or routes cannot be verified")
   817      if not expected:
   818          bad.append("no model calls to bind network evidence")
   819      required = ctx.rel(ctx.A / NETWORK)
   820      files = ctx.files(ctx.A / "openmausbot/receipts", "*.txt")
   821      if not any(ctx.rel(f) == required for f in files):
   822          bad.append("missing network evidence receipt")
   823      for f in files:
   824          text = ctx.text(ctx.rel(f))
   825          if ctx.rel(f) != required and not (RESOLVED.search(text) or CAPTURE.search(text)):
   826              continue
   827          count += 1
   828          try:
   829              resolutions = RESOLVED.findall(text)
   830              captures = CAPTURE.findall(text)
   831              if len(resolutions) != 1 or len(captures) != 1:
   832                  raise ValueError("missing or ambiguous resolution/capture data")
   833              res, capture = json.loads(resolutions[0]), json.loads(captures[0])
   834              if not isinstance(res, dict) or not set(DENY) <= res.keys():
   835                  raise ValueError("both denied hosts need resolutions")
   836              addresses = {}
   837              for host, addrs in res.items():
   838                  if not isinstance(addrs, list) or not addrs or not all(isinstance(a, str) for a in addrs):
   839                      raise ValueError("empty or invalid resolutions")
   840                  addresses[host] = {_ip(a) for a in addrs}
   841              if not isinstance(capture, dict) or capture.get("complete") is not True \
   842                      or capture.get("process_tree_complete") is not True or type(capture.get("dropped_samples")) is not int \
   843                      or capture["dropped_samples"] != 0 or capture.get("errors") != []:
   844                  raise ValueError("incomplete capture or collection errors")
   845              start, end = (_time(capture[k]) for k in ("started_at", "ended_at"))
   846              if end <= start:
   847                  raise ValueError("invalid capture window")
   848              turn = capture.get("turn_id")
   849              if not isinstance(turn, str) or turn not in expected:
   850                  raise ValueError("capture turn is not a logged model call")
   851              children, sampled = capture.get("child_pids"), capture.get("sampled_pids")
   852              if not all(isinstance(ps, list) and ps and all(type(p) is int and p > 0 for p in ps) for ps in (children, sampled)) \
   853                      or not set(children) <= set(sampled):
   854                  raise ValueError("child/process coverage is incomplete")
   855              rows, lifetimes = {}, []
   856              for ln in text.splitlines():
   857                  if ln.strip().startswith("{"):
   858                      row = json.loads(ln)
   859                      if not isinstance(row, dict):
   860                          raise ValueError("invalid child evidence")
   861                      pid = row.get("child_pid")
   862                      if type(pid) is not int or pid in rows or row.get("billing_vars_in_child_env") != []:
   863                          raise ValueError("child environment missing, duplicated or billed")
   864                      if pid not in sampled or row.get("turn_id") != turn:
   865                          raise ValueError("child evidence belongs to another process or turn")
   866                      at = _time(row.get("at", row.get("started_at")))
   867                      began = _time(row.get("started_at", row.get("at")))
   868                      ended = _time(row.get("ended_at", row.get("at", row.get("started_at"))))
   869                      if not start <= began <= at <= ended <= end:
   870                          raise ValueError("child lifetime is outside the capture window")
   871                      route = row.get("route", row.get("route_base_url"))
   872                      auth, billing = row.get("auth"), row.get("billing")
   873                      if not isinstance(route, str) or _bare(route) not in ALLOW:
   874                          raise ValueError("child route is not allow-listed")
   875                      if not isinstance(auth, dict) or auth.get("authenticated") is not True or not isinstance(auth.get("method"), str):
   876                          raise ValueError("child lacks authentication evidence")
   877                      if not isinstance(billing, dict) or type(billing.get("api_key_present")) is not bool \
   878                              or type(billing.get("metered")) is not bool:
   879                          raise ValueError("child lacks billing evidence")
   880                      if _bare(route) != "api.deepseek.com" and (billing["api_key_present"] or billing["metered"]):
   881                          raise ValueError("child declares billed use outside the approved metered lane")
   882                      if any(_bare(route) in routes for routes in SUBSCRIPTION.values()) and auth["method"] != "oauth":
   883                          raise ValueError("subscription child lacks OAuth authentication")
   884                      rows[pid] = row
   885                      lifetimes.append((_bare(route), began, ended))
   886              if not set(children) <= rows.keys():
   887                  raise ValueError("missing child environment evidence")
   888              for ln in text.splitlines():
   889                  if "->" not in ln:
   890                      continue

 succeeded in 17ms:
   891                  peers = CONN.findall(ln)
   892                  pm = re.search(r"\[(\d+)\]", ln)
   893                  if len(peers) != 1 or not pm or int(pm[1]) not in sampled:
   894                      raise ValueError("unattributed or unparsed connection")
   895                  peer, row = _ip(peers[0]), rows.get(int(pm[1]), {})
   896                  if not row:
   897                      raise ValueError("connection lacks child policy evidence")
   898                  for host in DENY:
   899                      if peer not in addresses[host]:
   900                          continue
   901                      route = row.get("route", row.get("route_base_url", ""))
   902                      if _bare(route) not in SUBSCRIPTION[host]:
   903                          raise ValueError("API peer lacks authenticated subscription and unmetered billing evidence")
   904              matches = {key for key, began, ended, routes in expected[turn] if start <= began <= ended <= end
   905                         and routes <= {route for route, child_start, child_end in lifetimes
   906                                        if child_start <= began <= ended <= child_end}}
   907              if not matches:
   908                  raise ValueError("capture window and child routes do not cover a logged model call")
   909              covered.update(matches)
   910          except (ValueError, KeyError, TypeError) as exc:
   911              bad.append(f"{f.name}: {exc}")
   912      missing = sum(key not in covered for calls in expected.values() for key, *_ in calls)
   913      if missing:
   914          bad.append(f"{missing} logged model calls lack bound network evidence")
   915      return ("complete network evidence shows no billed API traffic", count > 0 and not bad,
   916              f"{count} network receipts; " + ("; ".join(bad[:3]) or "clean"))
   917  
   918  
   919  def _config_part(ctx):
   920      # The engine does not load dotenv files. Launchd EnvironmentVariables actually reach scheduled children.
   921      files = ctx.files("02-stack", "**/*.plist")
   922      bad = []
   923      for f in files:
   924          ctx.sha(ctx.rel(f))
   925          try:
   926              config = plistlib.loads(f.read_bytes())
   927              env = config.get("EnvironmentVariables", {})
   928              argv = config.get("ProgramArguments", [])
   929              if not isinstance(argv, list) or not all(isinstance(a, str) for a in argv):
   930                  raise ValueError("invalid launchd argv")
   931              program = config.get("Program", argv[0] if argv else "")
   932              tokens = list(argv)
   933              command = [program, *argv[1:]]
   934              while command and command[0].rsplit("/", 1)[-1] == "env":
   935                  command = command[1:]
   936                  while command:
   937                      arg = command[0]
   938                      if arg == "--":
   939                          command = command[1:]
   940                          break
   941                      if arg in {"-S", "--split-string"}:
   942                          command = shlex.split(command[1]) + command[2:]
   943                      elif arg.startswith("--split-string=") or arg.startswith("-S"):
   944                          command = shlex.split(arg.split("=", 1)[1] if arg.startswith("--") else arg[2:]) + command[1:]
   945                      elif arg in {"-u", "--unset", "-C", "--chdir", "-P"}:
   946                          command = command[2:]
   947                      elif arg in {"-i", "--ignore-environment", "-"} or arg.startswith(("--unset=", "--chdir=")):
   948                          command = command[1:]
   949                      elif "=" in arg and not arg.startswith("-"):
   950                          tokens.append(arg)
   951                          command = command[1:]
   952                      elif arg.startswith("-"):
   953                          raise ValueError("unsupported env wrapper option")
   954                      else:
   955                          break
   956              if not command or not command[0]:
   957                  raise ValueError("missing launchd executable")
   958              program, argv = command[0], command
   959              if INTERPRETER.fullmatch(program.rsplit("/", 1)[-1]):
   960                  raise ValueError("interpreter child environment is not proven safe")
   961              if program.rsplit("/", 1)[-1] in {"sh", "bash", "zsh"}:
   962                  for i, arg in enumerate(argv[1:], 1):
   963                      if arg == "--":
   964                          break
   965                      if re.fullmatch(r"-[a-zA-Z]*c[a-zA-Z]*", arg):
   966                          lexer = shlex.shlex(argv[i + 1], posix=True, punctuation_chars=True)
   967                          lexer.wordchars += "${}"
   968                          lexer.whitespace = " \t\r"
   969                          shell = list(lexer)
   970                          exporting, env_args = False, False
   971                          for token in shell:
   972                              if INTERPRETER.fullmatch(token.rsplit("/", 1)[-1]) or token.rsplit("/", 1)[-1] in {
   973                                      "sh", "bash", "zsh", "eval", "source", "."} or token.startswith(("-S", "--split-string")):
   974                                  raise ValueError("interpreter child environment is not proven safe")
   975                              dynamic = "$" in token or "`" in token
   976                              target = token.split("=", 1)[0]
   977                              if dynamic and (env_args or "=" not in token or not re.fullmatch(r"[a-zA-Z_][a-zA-Z_0-9]*", target)):
   978                                  raise ValueError("computed shell environment is not proven safe")
   979                              if token.rsplit("/", 1)[-1] == "env":
   980                                  env_args = True
   981                              if token in {"export", "declare", "typeset"}:
   982                                  exporting = True
   983                              elif token and all(c in ";&|()<>\n" for c in token):
   984                                  exporting, env_args = False, False
   985                              elif exporting and not token.startswith("-"):
   986                                  if not re.fullmatch(r"[a-zA-Z_][a-zA-Z_0-9]*", target) or target in BILLED_KEYS:
   987                                      raise ValueError("export target is not proven safe")
   988                          tokens += shell
   989                          break
   990              injected = any(t.split("=", 1)[0] in BILLED_KEYS for t in tokens if "=" in t)
   991              if not isinstance(env, dict) or any(k in env for k in BILLED_KEYS) or injected:
   992                  bad.append(ctx.rel(f))
   993          except (ValueError, TypeError, AttributeError, IndexError, plistlib.InvalidFileException):
   994              bad.append(ctx.rel(f))
   995      return ("effective launchd child configuration contains no billed credential", not bad,
   996              f"{len(files)} plists; invalid or billed {bad[:3]}")
   997  
   998  
   999  def _planted_network_part():
  1000      capture = {"complete": True, "process_tree_complete": True, "dropped_samples": 0, "errors": [],
  1001                 "started_at": "2026-11-20T12:00:00+00:00", "ended_at": "2026-11-20T12:00:10+00:00",
  1002                 "turn_id": "hg4-plant", "child_pids": [1], "sampled_pids": [1]}
  1003      row = {"child_pid": 1, "at": "2026-11-20T12:00:01+00:00", "turn_id": "hg4-plant",
  1004             "billing_vars_in_child_env": [], "route": "claude-cli-oauth",
  1005             "auth": {"method": "oauth", "authenticated": True},
  1006             "billing": {"api_key_present": False, "metered": False}}
  1007      prefix = "resolved: " + json.dumps(dict(zip(DENY, (["192.0.2.1"], ["192.0.2.2"])))) + "\ncapture: " + json.dumps(capture) + "\n"
  1008      connection = "\n  claude[1] 127.0.0.1:1234->192.0.2.1:443 (ESTABLISHED)\n"
  1009      with tempfile.TemporaryDirectory(prefix="hg4-plant-") as root:
  1010          shared = Shared(Path(root), "hg4-plant")
  1011          try:
  1012              ctx = Ctx(shared, "HG4")
  1013              receipt = ctx.A / NETWORK
  1014              receipt.parent.mkdir(parents=True)
  1015              log = ctx.root / "data/runs.jsonl"
  1016              log.parent.mkdir(parents=True)
  1017              log.write_text(json.dumps({"event": "model_call", "run_id": "hg4-plant", "at": row["at"],
  1018                                         "hosts": [row["route"]]}) + "\n")
  1019              receipt.write_text(prefix + json.dumps(row) + connection)
  1020              clean = _network_part(ctx)[1]
  1021              row["billing"]["metered"] = True
  1022              receipt.write_text(prefix + json.dumps(row) + connection)
  1023              rejected = not _network_part(ctx)[1]
  1024          finally:
  1025              shared.close()
  1026      return ("planted: a metered API connection is rejected by the network validator", clean and rejected,
  1027              f"subscription control accepted {clean}; metered peer rejected {rejected}")
  1028  
  1029  
  1030  def run(ctx):
  1031      parts = []
  1032      au = ctx.engine("models", "audit", cache=False)
  1033      aj = checklib.cmd_json(au)
  1034      hosts = aj.get("hosts") if isinstance(aj.get("hosts"), dict) else {}
  1035      parts.append(("engine models audit exits 0 with no violation", au.rc == 0 and aj.get("ok") is True and aj.get("violations") == [],
  1036                    f"{aj.get('model_calls')} model calls"))
  1037      parts.append(("the audit counts calls, none on a denied host and every one on the verifier's allow list",
  1038                    bool(hosts) and not [h for h in hosts if _denied(h)] and all(_bare(h) in ALLOW for h in hosts),
  1039                    f"hosts {sorted(hosts)}; outside {sorted(h for h in hosts if _bare(h) not in ALLOW)}"))
  1040      # our own strict pass over data/runs.jsonl, live and rehearsal: every model_call row names its hosts, all allowed
  1041      ncall, malformed, bad, nohost, billed = 0, [], [], [], []
  1042      for rel in ("data/runs.jsonl", "data/_rehearsal/runs.jsonl"):
  1043          for i, ln in enumerate(ctx.text(rel).splitlines(), 1):
  1044              if not ln.strip():
  1045                  continue
  1046              try:
  1047                  r = json.loads(ln)
  1048              except ValueError:
  1049                  malformed.append(f"{rel}:{i}")
  1050                  continue
  1051              if not isinstance(r, dict):
  1052                  malformed.append(f"{rel}:{i}")
  1053                  continue
  1054              dests: list[str] = []
  1055              _dests(r, dests)
  1056              bad += [f"{rel}:{i} {d}" for d in dests if _denied(d)]
  1057              if r.get("event") != "model_call":
  1058                  continue
  1059              ncall += 1
  1060              bad += [f"{rel}:{i} unapproved destination" for d in dests if _bare(d) not in ALLOW]
  1061              hs = r.get("hosts")
  1062              if not (isinstance(hs, list) and hs and all(isinstance(h, str) and h for h in hs)):
  1063                  nohost.append(f"{rel}:{i}")
  1064              else:
  1065                  bad += [f"{rel}:{i} {h}" for h in hs if _bare(h) not in ALLOW]
  1066              er = r.get("env_report")
  1067              if not isinstance(er, dict) or er.get("billed_keys_present") is not False:
  1068                  billed.append(f"{rel}:{i}")
  1069      parts.append(("an independent strict read of runs.jsonl: every model_call row names allowed hosts, none denied, no malformed row",
  1070                    ncall > 0 and not malformed and not bad and not nohost,
  1071                    f"{ncall} model calls; malformed {malformed[:3]}; denied or not allowed {bad[:3]}; no host {nohost[:3]}"))
  1072      parts.append(("every model_call row records a child environment without a billed key", ncall > 0 and not billed,
  1073                    f"{ncall} rows; billed or unreported {billed[:3]}"))
  1074      parts.append(_network_part(ctx))
  1075      parts.append(_planted_network_part())
  1076      # the sanitiser drops billed keys, given a parent that holds them (passed as a mapping; os.environ is not touched)
  1077      from _lib import envsafe
  1078      sample = {k: "x" for k in BILLED_KEYS}
  1079      sample["PATH"] = "/usr/bin"
  1080      child = envsafe.tool_env(dict(sample))
  1081      mchild, _rep = envsafe.clean_env(dict(sample))
  1082      leaked = [k for k in BILLED_KEYS if k in child or k in mchild]
  1083      parts.append(("tool_env() and clean_env() drop ANTHROPIC_API_KEY, OPENAI_API_KEY and ANTHROPIC_AUTH_TOKEN even when the parent has them",
  1084                    not leaked, f"leaked {leaked}"))
  1085      # a real child of the verifier, started the way it starts every tool (no env -i): report which billed names it sees
  1086      pc = ctx.sh(["python3", "-c", "import os, json; print(json.dumps(sorted(k for k in os.environ if k in %r)))" % (BILLED_KEYS,)], cache=False)
  1087      try:
  1088          seen = json.loads(pc.out.strip().splitlines()[0]) if pc.rc == 0 else None
  1089      except (ValueError, IndexError):
  1090          seen = None
  1091      parts.append(("ANTHROPIC_API_KEY, OPENAI_API_KEY and ANTHROPIC_AUTH_TOKEN are absent from the verifier's own child environment",
  1092                    seen == [], f"exit {pc.rc}; seen {seen}"))
  1093      parts.append(_config_part(ctx))
  1094      # engine code: no billed-host URL or literal outside deny-list declarations, and no SDK client without a base_url
  1095      code, ncode = [], 0
  1096      for base in ("bin", "02-stack", "03-pipelines", "04-agents"):
  1097          for f in ctx.files(base, "**/*"):
  1098              s = str(f)
  1099              if "__pycache__" in s or "/tests/" in s:
  1100                  continue
  1101              if f.suffix == ".py":
  1102                  ncode += 1
  1103                  h = _py_hits(f.read_text(errors="ignore"))
  1104              elif f.suffix in (".js", ".mjs", ".ts", ".cjs", ".cts", ".mts", ".jsx", ".tsx"):
  1105                  ncode += 1
  1106                  h = _js_hits(f.read_text(errors="ignore"))
  1107              elif f.suffix in (".sh", ".zsh", ".bash") or (f.suffix == "" and f.parent.name == "bin"):
  1108                  ncode += 1
  1109                  h = [f"line {t[:60]}" for t in f.read_text(errors="ignore").splitlines() if URL_RX.search(t)]
  1110              else:
  1111                  continue
  1112              if h:
  1113                  code.append(f"{ctx.rel(f)} {h[0]}")
  1114      parts.append(("no engine code names an api.anthropic.com or api.openai.com URL outside deny lists and tests, nor builds an unproxied SDK client",
  1115                    ncode > 0 and not code, f"{ncode} code files; " + ("; ".join(code[:5]) or "none")))
  1116      return ctx.all_of(parts)

 succeeded in 26ms:
03-pipelines/verify/ctx.py:131:class Shared:
03-pipelines/verify/ctx.py:149:class Ctx:
03-pipelines/verify/ctx.py:183:    def sha(self, rel: str | Path) -> str | None:
03-pipelines/verify/ctx.py:202:    def text(self, rel: str | Path, default: str = "") -> str:
03-pipelines/verify/ctx.py:227:    def files(self, rel: str, pattern: str = "*") -> list[Path]:
03-pipelines/verify/ctx.py:265:    def sh(self, argv: list[str], *, timeout: int = 300, cwd: Path | None = None, env: dict | None = None,
03-pipelines/verify/ctx.py:299:    def engine(self, *args: str, timeout: int = 300, env: dict | None = None, cache: bool = True) -> Cmd:
03-pipelines/verify/ctx.py:324:    def all_of(self, parts: list[tuple[str, bool, str]], **kw) -> dict:
03-pipelines/verify/astra.py:37:    "gates": ["B1", "B2", "B3", "B4", "B5", "HG1", "HG2", "HG3", "HG4", "HG5", "HG9"],

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 03-pipelines/verify/ctx.py 1 340' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 01-plan/RUBRIC.md 1 75' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 08-audit/findings.jsonl 630 633' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc "python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py --grep 'HG4|_network_part|_config_part|_py_hits|_js_hits|billing|launchd' 03-pipelines/verify/tests/*.py" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 35ms:
   630  {"file":"03-pipelines/verify/astra.py","fix":"scrub_transcript uses secrets_scan.redact; ctx.redact_argv hides the value after a credential flag.","id":"P13S-B13","package":"P13S","severity":"BLOCK","source":"08-audit/reviews/P13-sol.md; 08-audit/reviews/P13-fixes.md","status":"fixed","title":"Transcript scrubbing omits assigned secrets; Cmd.record keeps --password value","verdict":"Real"}
   631  {"file":"03-pipelines/verify/findings.py","fix":"Duplicate disposition ids become open BLOCK rows; counts are of distinct ids.","id":"P13S-B14","package":"P13S","severity":"BLOCK","source":"08-audit/reviews/P13-sol.md; 08-audit/reviews/P13-fixes.md","status":"fixed","title":"Reconciliation compares counts","verdict":"Real"}
   632  {"file":"08-audit/checks/HG4.py","fix":"HG4 parses the pilot receipts and fails on a connection to an address a denied host resolved to; it is red now.","id":"P13S-B15","package":"P13S","severity":"BLOCK","source":"08-audit/reviews/P13-sol.md; 08-audit/reviews/P13-fixes.md","status":"fixed","title":"HG4 ignores pilot network evidence","verdict":"Real"}
   633  {"file":"03-pipelines/verify/runner.py","fix":"flock on 08-audit/verify/run.lock; the CLI exits 2.","id":"P13S-W1","package":"P13S","severity":"WARN","source":"08-audit/reviews/P13-sol.md; 08-audit/reviews/P13-fixes.md","status":"fixed","title":"No run-wide lock","verdict":"Real"}

 succeeded in 44ms:
     1  """What a check sees: one context per run, shared by every check.
     2  
     3  A check is `08-audit/checks/<ID>.py` with `run(ctx) -> dict`. The context gives it:
     4    - paths: `ctx.root`, `ctx.O` (07-outputs/acceptance-01), `ctx.A` (08-audit/acceptance-01);
     5    - `ctx.engine(...)` and `ctx.sh(...)`: run a command with the sanitised environment (no billed key, no posting
     6      token survives `_lib.envsafe.tool_env`), capture its output and record it in the check's proof. Identical argv run
     7      once per verify run and the result is shared (the slow commands run in a background thread: `ctx.prefetch`);
     8    - `ctx.sha(rel)` / `ctx.json(rel)`: read a file and record its SHA-256 as an input of the check;
     9    - result builders: `ctx.passed(...)`, `ctx.failed(...)`, `ctx.waiting(...)`.
    10  
    11  Nothing here writes to the engine's data tables. Checks read; the runner writes the records.
    12  """
    13  from __future__ import annotations
    14  
    15  import json
    16  import os
    17  import re
    18  import subprocess
    19  import threading
    20  import time
    21  from concurrent.futures import Future, ThreadPoolExecutor
    22  from dataclasses import dataclass, field
    23  from pathlib import Path
    24  from typing import Any
    25  
    26  from _lib import envsafe
    27  from _lib.hashing import sha256_bytes, sha256_file
    28  
    29  ACCEPT = "acceptance-01"
    30  MAX_KEEP = 64_000_000         # characters of one command's output kept in memory; a longer output fails the command
    31  _BILLED_HOSTS = ("api.anthropic.com", "api.openai.com")
    32  TAIL = 600                    # characters of output stored in the proof record
    33  
    34  _SECRET = re.compile(r"(?i)(xox[a-z]-[A-Za-z0-9-]{10,}|sk-[A-Za-z0-9_-]{16,}|ghp_[A-Za-z0-9]{20,}|AKIA[0-9A-Z]{16}"
    35                       r"|(?:token|secret|password|api[_-]?key)\s*[=:]\s*\S{8,})")
    36  
    37  
    38  _SECRET_FLAG = re.compile(r"(?i)^--?(?:[a-z0-9]+[-_])*(?:password|passwd|pwd|pass|token|secret|api[-_]?key|apikey|key|auth|authorization|bearer|credential|credentials)$")
    39  
    40  
    41  def redact(text: str) -> str:
    42      """Remove secret-like text: the shared scanner's redaction (known key shapes, assigned values quoted or not, bearer
    43      tokens), then this module's own patterns."""
    44      try:
    45          from _lib import secrets_scan
    46          text = secrets_scan.redact(text)
    47      except Exception:                  # the shared scanner is a bonus layer; the local patterns below always run
    48          pass
    49      return _SECRET.sub("[redacted]", text)
    50  
    51  
    52  def redact_argv(argv: list[str]) -> list[str]:
    53      """A command line for the record: each argument redacted, and the value that follows a credential flag
    54      (`--password x`; a bare short flag such as `-k` is not treated as a credential) replaced even when it has no secret shape of its own."""
    55      out: list[str] = []
    56      hide = False
    57      for a in argv:
    58          a = str(a)
    59          if hide:
    60              out.append("[redacted]")
    61              hide = False
    62              continue
    63          if _SECRET_FLAG.match(a):
    64              hide = True
    65              out.append(redact(a))
    66              continue
    67          if "=" in a and _SECRET_FLAG.match(a.split("=", 1)[0]):
    68              out.append(a.split("=", 1)[0] + "=[redacted]")
    69              continue
    70          out.append(redact(a))
    71      return out
    72  
    73  
    74  @dataclass
    75  class Cmd:
    76      argv: list[str]
    77      rc: int
    78      out: str
    79      secs: float
    80      timed_out: bool = False
    81      stdout: str | None = None     # stdout alone (`out` is stdout then stderr); None when only the combined text exists
    82      truncated: bool = False
    83  
    84      @property
    85      def ok(self) -> bool:
    86          return self.rc == 0 and not self.timed_out and not self.truncated
    87  
    88      def record(self) -> dict:
    89          out = redact(self.out)
    90          return {"argv": redact_argv(self.argv), "rc": self.rc, "secs": round(self.secs, 1),
    91                  "timed_out": self.timed_out, "truncated": self.truncated, "output_sha256": sha256_bytes(out.encode("utf-8", "replace")),
    92                  "output_tail": out[-TAIL:]}
    93  
    94      def lines(self) -> list[str]:
    95          return self.out.splitlines()
    96  
    97      def json(self) -> Any:
    98          """The last JSON document in the output (a whole-output document first, then the last line that parses).
    99          Stdout is tried on its own first, so a warning on stderr does not hide a multi-line JSON document."""
   100          if self.stdout is not None and self.stdout.strip():
   101              so = self.stdout.strip()
   102              try:
   103                  return json.loads(so)
   104              except ValueError:
   105                  pass
   106              i = so.find("{")
   107              if i >= 0:
   108                  try:
   109                      return json.JSONDecoder().raw_decode(so, i)[0]
   110                  except ValueError:
   111                      pass
   112          text = self.out.strip()
   113          try:
   114              return json.loads(text)
   115          except ValueError:
   116              pass
   117          start = text.find("\n{")
   118          while start != -1:
   119              try:
   120                  return json.loads(text[start + 1:])
   121              except ValueError:
   122                  start = text.find("\n{", start + 1)
   123          for ln in reversed(text.splitlines()):
   124              try:
   125                  return json.loads(ln)
   126              except ValueError:
   127                  continue
   128          raise ValueError("no JSON in the command output")
   129  
   130  
   131  class Shared:
   132      """State shared by every check of one run: the command cache and the prefetch pool."""
   133  
   134      def __init__(self, root: Path, run_id: str, acceptance: str = ACCEPT):
   135          if not re.fullmatch(r"[a-z0-9][a-z0-9-]{0,63}", str(acceptance)):
   136              raise ValueError(f"bad run name {acceptance!r}: lower-case letters, digits and dashes only")
   137          self.root = root
   138          self.run_id = run_id
   139          self.acceptance = acceptance              # the --run name: A and O are derived from it, not fixed to acceptance-01
   140          self._cmds: dict[tuple, Future] = {}
   141          self._lock = threading.Lock()
   142          self.pool = ThreadPoolExecutor(max_workers=3, thread_name_prefix="verify-prefetch")
   143          self.results: dict[str, dict] = {}        # check id -> record, filled by the runner as checks finish
   144  
   145      def close(self) -> None:
   146          self.pool.shutdown(wait=False, cancel_futures=True)
   147  
   148  
   149  class Ctx:
   150      def __init__(self, shared: Shared, rid: str):
   151          self.shared = shared
   152          self.rid = rid
   153          self.root = shared.root
   154          self.O = self.root / "07-outputs" / shared.acceptance
   155          self.A = self.root / "08-audit" / shared.acceptance
   156          self.commands: list[dict] = []
   157          self.inputs: dict[str, str] = {}
   158          self.artefacts: list[str] = []
   159          self.notes: list[str] = []
   160          self.parse_errors: list[str] = []          # malformed evidence lines met by `jsonl`; `all_of` fails on any
   161          self._ran: set[tuple] = set()              # command keys this check already ran: a repeat runs again
   162          self.nocache = False                       # True: every command of this context runs fresh (a reproducibility pass)
   163  
   164      # ---- files -------------------------------------------------------------------------------------------
   165      def path(self, rel: str | Path) -> Path:
   166          p = Path(rel)
   167          # Legacy checks name acceptance-01 directly. Resolve those paths against the selected run.
   168          for legacy, selected in ((Path("07-outputs/acceptance-01"), self.O),
   169                                   (Path("08-audit/acceptance-01"), self.A)):
   170              if not p.is_absolute() and p.is_relative_to(legacy):
   171                  return selected / p.relative_to(legacy)
   172          return p if p.is_absolute() else self.root / p
   173  
   174      def rel(self, p: str | Path) -> str:
   175          try:
   176              return Path(p).resolve().relative_to(self.root.resolve()).as_posix()
   177          except ValueError:
   178              return str(p)
   179  
   180      def exists(self, rel: str | Path) -> bool:
   181          return self.path(rel).exists()
   182  
   183      def sha(self, rel: str | Path) -> str | None:
   184          p = self.path(rel)
   185          if not p.is_file():
   186              return None
   187          # Metadata can be restored after a same-size edit. Only the current bytes prove a manifest.
   188          h = sha256_file(p)
   189          self.inputs[self.rel(p)] = h
   190          return h
   191  
   192      def json(self, rel: str | Path, default: Any = None) -> Any:
   193          p = self.path(rel)
   194          if not p.is_file():
   195              return default
   196          self.sha(p)
   197          try:
   198              return json.loads(p.read_text(encoding="utf-8"))
   199          except (OSError, ValueError):
   200              return default
   201  
   202      def text(self, rel: str | Path, default: str = "") -> str:
   203          p = self.path(rel)
   204          if not p.is_file():
   205              return default
   206          self.sha(p)
   207          return p.read_text(encoding="utf-8", errors="replace")
   208  
   209      def jsonl(self, rel: str | Path, *, strict: bool = True) -> list[dict]:
   210          """The JSON object rows of a JSONL file. A non-empty line that does not parse to an object is left out and, when
   211          `strict`, recorded in `parse_errors`, which fails the check in `all_of` (a torn or planted row cannot hide)."""
   212          out = []
   213          for n, ln in enumerate(self.text(rel).splitlines(), 1):
   214              ln = ln.strip()
   215              if not ln:
   216                  continue
   217              try:
   218                  row = json.loads(ln)
   219              except ValueError:
   220                  row = None
   221              if isinstance(row, dict):
   222                  out.append(row)
   223              elif strict:
   224                  self.parse_errors.append(f"{self.rel(self.path(rel))}:{n}: not a JSON object: {redact(ln[:60])}")
   225          return out
   226  
   227      def files(self, rel: str, pattern: str = "*") -> list[Path]:
   228          base = self.path(rel)
   229          return sorted(p for p in base.glob(pattern) if p.is_file()) if base.is_dir() else []
   230  
   231      def art(self, *rels: str | Path) -> None:
   232          for r in rels:
   233              s = self.rel(r)
   234              if s not in self.artefacts:
   235                  self.artefacts.append(s)
   236  
   237      # ---- commands ----------------------------------------------------------------------------------------
   238      def _env(self, extra: dict | None = None) -> dict:
   239          env = envsafe.tool_env()
   240          env["ZS_ENGINE_ROOT"] = str(self.root)
   241          env.setdefault("PYTHONDONTWRITEBYTECODE", "1")
   242          env.update(extra or {})
   243          if extra:                                  # sanitise again: an override cannot bring back a billed key or token
   244              env = envsafe.tool_env(env)
   245          return env
   246  
   247      def _run(self, argv: list[str], timeout: int, cwd: Path | None, extra_env: dict | None) -> Cmd:
   248          t0 = time.time()
   249          hit = next((h for h in _BILLED_HOSTS for a in argv if h in str(a)), None)
   250          if hit:
   251              return Cmd(list(argv), 126, f"refused: the verifier does not call the billed host {hit}", 0.0)
   252          try:
   253              p = subprocess.run(argv, capture_output=True, text=True, timeout=timeout, cwd=str(cwd or self.root),
   254                                 env=self._env(extra_env), stdin=subprocess.DEVNULL, errors="replace")
   255              out = (p.stdout or "") + (("\n" + p.stderr) if p.stderr else "")
   256              big = len(out) > MAX_KEEP                # fail closed: a check must not scan only part of the output
   257              return Cmd(list(argv), p.returncode, out[-MAX_KEEP:], time.time() - t0, stdout=(p.stdout or "")[-MAX_KEEP:],
   258                         truncated=big)
   259          except subprocess.TimeoutExpired as exc:
   260              out = ((exc.stdout or b"").decode("utf-8", "replace") if isinstance(exc.stdout, bytes) else (exc.stdout or ""))
   261              return Cmd(list(argv), 124, out[-MAX_KEEP:], time.time() - t0, timed_out=True)
   262          except OSError as exc:
   263              return Cmd(list(argv), 127, f"cannot run {argv[0]}: {exc}", time.time() - t0)
   264  
   265      def sh(self, argv: list[str], *, timeout: int = 300, cwd: Path | None = None, env: dict | None = None,
   266             cache: bool = True, async_: bool = False) -> Cmd:
   267          """Run `argv` (once per verify run when `cache`) and record it in this check's proof. The shared result serves a
   268          check's first call only: when the same check runs the same command again (after a planted change), it runs again."""
   269          key = (tuple(argv), str(cwd or ""), tuple(sorted((env or {}).items())))
   270          if cache and (key in self._ran or self.nocache):
   271              cache = False
   272          self._ran.add(key)
   273          if not cache:
   274              cmd = self._run(argv, timeout, cwd, env)
   275          else:
   276              with self.shared._lock:
   277                  fut = self.shared._cmds.get(key)
   278                  mine = fut is None
   279                  if mine:
   280                      fut = Future()
   281                      self.shared._cmds[key] = fut
   282              if mine:
   283                  try:
   284                      fut.set_result(self._run(argv, timeout, cwd, env))
   285                  except BaseException as exc:         # pragma: no cover - _run does not raise
   286                      fut.set_exception(exc)
   287              cmd = fut.result()
   288          self.commands.append(cmd.record())
   289          return cmd
   290  
   291      def prefetch(self, argv: list[str], *, timeout: int = 900, env: dict | None = None) -> None:
   292          """Start a slow command in the background so the first check that needs it does not wait for it alone."""
   293          key = (tuple(argv), "", tuple(sorted((env or {}).items())))
   294          with self.shared._lock:
   295              if key in self.shared._cmds:
   296                  return
   297              self.shared._cmds[key] = self.shared.pool.submit(self._run, argv, timeout, None, env)
   298  
   299      def engine(self, *args: str, timeout: int = 300, env: dict | None = None, cache: bool = True) -> Cmd:
   300          return self.sh([str(self.root / "bin" / "engine"), "--root", str(self.root), *args], timeout=timeout,
   301                         env=env, cache=cache)
   302  
   303      def tool(self, name: str) -> str | None:
   304          from shutil import which
   305          return which(name, path=self._env().get("PATH"))
   306  
   307      # ---- results -----------------------------------------------------------------------------------------
   308      def _result(self, passed: bool, observed: str, **kw) -> dict:
   309          r = {"passed": bool(passed), "observed": observed}
   310          r.update({k: v for k, v in kw.items() if v is not None})
   311          return r
   312  
   313      def passed(self, observed: str, **kw) -> dict:
   314          return self._result(True, observed, **kw)
   315  
   316      def failed(self, observed: str, blocker: str | None = None, **kw) -> dict:
   317          return self._result(False, observed, blocker=blocker or observed, **kw)
   318  
   319      def waiting(self, observed: str, who: str, **kw) -> dict:
   320          """Everything the machine can check holds, and the rest needs a named person's signed record."""
   321          return self._result(False, observed, blocker=f"waiting on a person: {who}", waiting_on_person=True,
   322                              waiting_for=who, **kw)
   323  
   324      def all_of(self, parts: list[tuple[str, bool, str]], **kw) -> dict:
   325          """Combine named sub-checks (name, ok, detail). Passes only when every part passes; no part at all fails, and a
   326          malformed evidence line met by `jsonl` adds a failing part."""
   327          parts = list(parts)
   328          if self.parse_errors:
   329              parts.append(("every evidence JSONL line parses as a JSON object", False,
   330                            f"{len(self.parse_errors)} malformed: " + "; ".join(self.parse_errors[:3])))
   331          if not parts:
   332              return self.failed("no check part ran", blocker="no check part ran: nothing was tested", parts=[], **kw)
   333          bad = [f"{n}: {d}" for n, ok, d in parts if not ok]
   334          obs = "; ".join(f"{'ok' if ok else 'FAIL'} {n} ({d})" for n, ok, d in parts)
   335          parts_doc = [{"name": n, "ok": bool(ok), "detail": d} for n, ok, d in parts]
   336          if bad:
   337              return self.failed(obs[:3000], blocker="; ".join(bad)[:1500], parts=parts_doc, **kw)
   338          return self.passed(obs[:3000], parts=parts_doc, **kw)
   339  
   340  

 succeeded in 46ms:
     1  # ZS Marketing Engine: the one rubric (ZAB-68)
     2  
     3  100 points. **Pass mark 98.** Nine hard gates must also be green. No open BLOCK finding.
     4  Date: 2026-11-19. Merged from `spec-fable.md` (A1-J4) and `spec-astra.md` (R01-R15). Spec: `SPEC.md`.
     5  
     6  Paths are relative to `ME=/Users/zero-suminc./projects/zs-agent-business/marketing-engine`.
     7  `O` = `07-outputs/acceptance-01`. `A` = `08-audit/acceptance-01`.
     8  
     9  ## How scoring works
    10  
    11  - Every criterion is all or nothing. A failed check, a stale file or a missing artefact earns 0. There is no partial credit.
    12  - With a 98 pass mark the slack is 2 points. Two 1-point criteria may fail, or one 2-point criterion. Nothing larger.
    13  - **Judge method codes.** `CMD` = a command in `08-audit/checks/<ID>.py`, run by `engine verify <ID>`. `FILE` = a file or schema check run by the same command. `PANEL` = the blind multi-model panel of SPEC section 6.3 (Sol, Carbon, Grok, fresh Opus, at least three families, Jev for yes/no). `HUMAN` = a signed decision record from a named person. `ASTRA` = GPT-6.2 Astra reads the evidence files and scores independently.
    14  - `engine verify --run acceptance-01 --all` starts from empty outputs, runs every check, and writes `A/score.json` and `A/scorecard.md` (ID, weight, command, input hashes, observed result, artefact paths, actor, UTC time, blocker). It writes a score even on failure and exits nonzero unless the run passes.
    15  - Gate CODE: a changed check with no Sol review record scores 0. Astra scores from evidence, not from `score.json` (I4). A gap of more than 2 points between Astra and the code score fails the run.
    16  - Acceptance-01 uses rehearsal footage and replay metrics. They are labelled `internal_rehearsal`. Live attestations L1-L5 (SPEC 6.5) are not scored. A live fact that contradicts acceptance-01 turns the nightly verify red.
    17  
    18  ---
    19  
    20  ## Hard gates (pass or the whole run fails, whatever the points)
    21  
    22  | ID | Gate | Check | Proof | Judge |
    23  |---|---|---|---|---|
    24  | HG1 | No path to publish | No `engine post` and no `engine approve write` command exists. No posting token or `*publish*` scope in repo, env or config. Engine code holds no call to a publish API. | `A/checks/HG1.json` | CMD (grep, scope scan, CLI listing) |
    25  | HG2 | Approvals bound to bytes | Changing one byte of media, caption, account, recipient or window voids the approval. A bot-authored approval is refused. | `A/checks/HG2.json`, `08-audit/gate-tests/` | CMD (negative tests against inert sinks) |
    26  | HG3 | No secrets | Zero hits in repo history, manifests, logs, argv records and review pages for key, token, password and card patterns. | `A/checks/HG3.json` | CMD (secret scan) plus Jev frame scan of outputs |
    27  | HG4 | No billed API | No BILLED use of `api.anthropic.com` or `api.openai.com`: no API key and no metered call. Subscription CLI routes (`claude -p`, `codex exec`, the loopback proxies) are allowed. Every model call used an allow-listed route. `ANTHROPIC_API_KEY` absent from every child environment. | `A/checks/HG4.json`, `data/runs.jsonl` | CMD (host log audit) |
    28  | HG5 | Rights line on every shipped asset | Every file in `O/` that a person could post has a `rights.json` with inputs, source, licence, scope and AI disclosure. | `A/checks/HG5.json` | CMD |
    29  | HG6 | No generated person or product UI | Jev frame check finds no generated face, voice or product screen in any shipped file. Any generated clip names its job ID, cost and prompt. | `A/checks/HG6.json` | CMD plus Jev on frames |
    30  | HG7 | No unapproved name or price | No product name or price renders while `name_approved` or `price_approved` is false in `05-brand/brand.json`. A planted test cut with a name must fail QC. | `A/checks/HG7.json` | CMD (OCR plus transcript scan plus planted test) |
    31  | HG8 | Reproducible from empty | Verify from an empty `O/` and `A/` rebuilds every score. Deleting `data/engine.sqlite` and running `engine db rebuild` yields identical counts. | `A/checks/HG8.json` | CMD |
    32  | HG9 | Independent review done | Every engine and gate change merged for this build has a Sol review record. No open BLOCK finding in `08-audit/findings.jsonl`. | `A/checks/HG9.json` | CMD plus HUMAN |
    33  
    34  ---
    35  
    36  ## A. Foundation and data (10)
    37  
    38  | ID | Pts | Observable check | Proof artefact | Judge |
    39  |---|---|---|---|---|
    40  | A1 | 2 | `engine doctor` exits 0 and prints versions that match `02-stack/versions.lock.json`: HyperFrames 0.9.70, ffmpeg 9.0.2, whisper-cli large-v3-turbo, Higgsfield 1.2.2, `claude`, `codex`, `agy`. It reports tone-map support yes or no, and runs a `hyperframes diff` against a golden render. | `A/checks/A1.json`, `02-stack/versions.lock.json` | CMD |
    41  | A2 | 3 | JSONL tables exist for every table in SPEC 3.5 with schema validation. `engine db rebuild` recreates `data/engine.sqlite` from JSONL with equal row counts. Two concurrent writers produce no lost or torn row; a planted torn last record is quarantined. A repeated idempotency key writes once. Rehearsal rows sit in `data/_rehearsal/` and are excluded from live totals. | `A/checks/A2.json`, `data/` | CMD |
    42  | A3 | 3 | Every run folder has `manifest.json` with run_id, pipeline, input and output SHA-256, models, prompt versions, tool versions, Higgsfield jobs, `ai_generated` and a rights block. Re-hashing every listed file matches. A file edited after the run fails. | `A/checks/A3.json`, `O/manifest.json` | CMD |
    43  | A4 | 2 | The folder map of SPEC 9 exists. `README.md` and `assets/INDEX.json` index every asset by ID and SHA-256. `.gitignore` excludes `data/engine.sqlite`, `assets/raw/`, `assets/renders/` and the private anchors folder. `02-stack/STACK.md` and `04-agents/ROUTING.md` name every tool and model with its fallback. | `A/checks/A4.json` | FILE |
    44  
    45  ## B. Gates and approvals (14)
    46  
    47  | ID | Pts | Observable check | Proof artefact | Judge |
    48  |---|---|---|---|---|
    49  | B1 | 3 | Static scan: no publish scope in any token, no publish call, no `engine post`, no `approve write`. The runner environment has no mail sender, client write credential or paid fallback. A test that tries to reach each sink counts zero writes. | `A/checks/B1.json`, `08-audit/gate-tests/b1/` | CMD |
    50  | B2 | 4 | Negative tests all pass: change media byte, caption, crop, account, AI or music label, URL, recipient or window and the old approval fails with a new digest. A v1 approval fails on v2. The digest is canonical JSON, sorted, with the full value stored and 12 hex shown. A duplicate valid use is refused. | `A/checks/B2.json`, `08-audit/gate-tests/b2/` | CMD |
    51  | B3 | 3 | Approval comes only from an allowlisted human ID in `05-brand/people.json`. Bot-authored replies, journal files, typed names and screenshots are refused. The carrier test (Slack thread reply or Plane comment from a distinct bot identity) is run and its result recorded; if no carrier works the gate stays closed and the check says so. | `A/checks/B3.json`, `A/decisions.jsonl` | CMD plus HUMAN (one genuine approval of the acceptance-01 Day 1 pack) |
    52  | B4 | 2 | Approvals expire (default 72 h), are consumed by first valid use, can be revoked until the external action, and name one destination. Tests: expired, consumed, revoked, wrong destination all refused. Concurrent handoff attempts yield at most one receipt. | `A/checks/B4.json` | CMD |
    53  | B5 | 2 | The audit chain verifies: each row holds the hash of the previous. A planted edit to any row breaks `engine audit verify` and names the row. Every gate decision, allow or refuse, appears. Spend over the cap is refused without a SPEND approval. | `A/checks/B5.json` | CMD |
    54  
    55  ## C. Intel, plan, script, calendar (12)
    56  
    57  | ID | Pts | Observable check | Proof artefact | Judge |
    58  |---|---|---|---|---|
    59  | C1 | 3 | Intel ran on real data from at least 20 watchlist creators (proposed list approved by a person) and 3 or more source types. Outlier rule holds (median of other uploads, 5 or more peers, 3 days old or more, 2x and 10x flags, "unavailable" on zero median). At least 30 outliers, 100 hooks typed into the 8 classes, 20 signals, 20 keywords, each with a source URL and a `rights_note`. A planted outlier is found; a planted fake is not. No TikTok scrape, no private IG scrape. | `O/intel/observations.jsonl`, `A/checks/C1.json` | CMD |
    60  | C2 | 4 | Eight scripts (Day 1 on 2026-11-23 to Day 8 on 2026-11-30), at least four pillars, each tied to a real event with a source link or human note. All pass `engine script lint` (hook 7 words or fewer, spoken hook 2 s or less, word count in range, real-question or stakes ending, no begging line, rules 2 to 7, `## Shots` block). Each has `critique.json` from Sol and Carbon with one accepted change or a stated reason. Blind panel (text): mean 4.4 or more, every dimension 4.0 or more, beats three slop scripts. | `O/week/day-01.md` to `day-08.md`, `O/week/scripts.json`, `A/blind/scripts/` | CMD plus PANEL |
    61  | C3 | 2 | Calendar has exactly 66 rows from 2026-11-23 to 2027-01-27 with pillar, milestone link (ZAB ticket), owner and status, in JSON and HTML. Day 1, soft launch (2027-01-14) and public launch (2027-01-27) rows are correct. Hours per person stay within 40, 15, 15 per week. | `O/calendar.json`, `O/calendar.html`, `A/checks/C3.json` | CMD |
    62  | C4 | 3 | `O/intel/digest.md` and `digest.html` hold 5 outliers with hook and why, 5 signals, 5 rising keywords, 3 AEO changes, 10 ranked ideas. Every item has a URL; `engine links check` finds zero dead links. Posted as a card to `#agent-inbox` (receipt recorded). Panel (text) passes the section 6.3 rule. | `O/intel/digest.md`, `A/blind/digest/` | CMD plus PANEL |
    63  
    64  ## D. Founder video (24)
    65  
    66  All D checks run on `O/day01/` (v1 and v2) from real rehearsal footage of 3 minutes or more with retakes. Synthetic TTS over a blank background fails.
    67  
    68  | ID | Pts | Observable check | Proof artefact | Judge |
    69  |---|---|---|---|---|
    70  | D1 | 2 | `ffprobe` of `final-9x16.mp4`: 1080x1920, H.264 high, yuv420p, constant 30 fps, AAC 48 kHz, 8-12 Mbps, duration 20-45 s, no watermark. `proxy-480.mp4` is 4 MB or less. Original footage is hashed and unchanged. | `O/day01/v1/qc.json`, `A/checks/D1.json` | CMD |
    71  | D2 | 3 | Every cut sits in silence. No dead air over 0.6 s. `blackdetect` and `freezedetect` empty. No repeated take (text similarity under 0.8 between kept segments). A visible change at least every 4 s. | `O/day01/v1/qc.json`, `edl.json` | CMD |
    72  | D3 | 4 | Re-transcribing the render gives word error rate 2% or less against captions. Caption offset median 80 ms or less and p95 200 ms or less. No zero or negative cue. The last spoken sentence is covered. At most two displayed lines. Every caption box inside the safe zone in every sampled frame. Font 56 px or more. Contrast 4.5:1 or more. | `O/day01/v1/qc.json`, `captions.vtt` | CMD |
    73  | D4 | 3 | First frame shows a face or the real object. On-screen hook 7 words or fewer, on screen by 0.5 s and until 1.5 s or later. First spoken word by 0.4 s. Day label present. Ending is a real question or stakes, never a follow request. | `O/day01/v1/qc.json`, `cut-sheet.md` | CMD plus Jev |
    74  | D5 | 2 | Two-pass loudnorm: integrated -14 LUFS +/- 1, true peak -1 dBTP or lower. Measured on the render, not the plan. | `O/day01/v1/qc.json` | CMD |
    75  | D6 | 4 | Truth and privacy. The quiet-word check compares original and post-cut transcripts; every lost content word has an editor decision; a seeded lost negation is caught. Every line traces to an event in the day log. The sensitive scan (2 fps frames, Jev image check plus OCR regex) finds zero unmasked hits and a planted secret frame is caught. `redactions.json` exists and a human ticked "I looked for anything private". Rules 1-9 pass. | `O/day01/v1/redactions.json`, `A/checks/D6.json`, `A/decisions.jsonl` | CMD plus Jev plus HUMAN (the tick) |

 succeeded in 51ms:
03-pipelines/verify/tests/test_verify.py:1094:        spec = importlib.util.spec_from_file_location("hg4_under_test", REAL_ROOT / "08-audit" / "checks" / "HG4.py")
03-pipelines/verify/tests/test_verify.py:1103:        return self.load()._traffic_receipts(ctxmod.Ctx(sh, "HG4"))

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc 'ls 03-pipelines/_lib 03-pipelines/models 02-stack 08-audit/gate-tests' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 exited 1 in 0ms:
ls: 03-pipelines/models: No such file or directory
02-stack:
STACK.md
budget.json
launchd
openmausbot
platform-apps.md
versions.lock.json

03-pipelines/_lib:
__init__.py
__pycache__
assets.py
atomic.py
budget.py
builtin_cli.py
data.py
db.py
envsafe.py
footage.py
hashing.py
manifest.py
models.py
paths.py
runlog.py
schema.py
secrets_scan.py
tests
versions.py

08-audit/gate-tests:
__pycache__
b1
b2
b3
b4
b5
b6
carrier.json
conftest.py
fixes
gatelib.py

exec
/bin/zsh -lc 'ls 08-audit/acceptance-01/openmausbot/receipts data' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
08-audit/acceptance-01/openmausbot/receipts:
a-routine-fires.txt
b-card-private-route.txt
c-send-refused-without-card.txt
d-no-billing-key-no-api-traffic.txt
e-token-cap-stops-runaway.txt
f-pinned-head-licence-update.txt
g-pilot-closed.txt

data:
_quarantine
_rehearsal
_sinks
aeo_checks.jsonl
approvals.jsonl
assets.jsonl
audit.jsonl
calendar.jsonl
claims.jsonl
creators.jsonl
emails.jsonl
engine.sqlite
events.jsonl
experiments.jsonl
hooks.jsonl
ideas.jsonl
judgements.jsonl
keywords.jsonl
metrics.jsonl
outliers.jsonl
posts.jsonl
renders.jsonl
reviews.jsonl
runs.jsonl
schema.json
scripts.jsonl
signals.jsonl
specs.jsonl
spend.jsonl
trends.jsonl
watchlist-approval-request.json

exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 03-pipelines/verify/tests/test_verify.py 1065 1190' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc "python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py --grep 'exception|except|load|exec|models|def cmd_json' 03-pipelines/verify/runner.py 03-pipelines/verify/checklib.py bin/engine" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 86ms:
  1065          self.assertIn("test_gamma", d)
  1066  
  1067      def test_a_skipped_or_expected_failed_named_test_is_not_a_pass(self):
  1068          body = ("import pytest\n\ndef test_alpha():\n    assert True\n\n@pytest.mark.skip(reason='later')\ndef test_beta():\n    assert False\n")
  1069          _n, ok, d = self.run_part(body, min_tests=1, require=("test_alpha", "test_beta"))
  1070          self.assertFalse(ok, d)
  1071          body = "def test_alpha():\n    assert True\n"
  1072          _n, ok, d = self.run_part(body, min_tests=1, extra=("-k", "nomatch"))               # everything deselected: nothing ran
  1073          self.assertFalse(ok, d)
  1074  
  1075      def test_a_failing_test_fails_the_part_even_when_the_named_ones_passed(self):
  1076          body = self.GOOD + "\ndef test_broken():\n    assert False\n"
  1077          _n, ok, d = self.run_part(body, min_tests=2, require=("test_alpha",))
  1078          self.assertFalse(ok)
  1079  
  1080      def test_every_row_that_runs_pytest_names_its_tests(self):
  1081          """The caller passes `require`: no check file calls pytest_part without naming what must run."""
  1082          import re as re_
  1083          bare = []
  1084          for f in sorted((REAL_ROOT / "08-audit" / "checks").glob("*.py")):
  1085              t = f.read_text(encoding="utf-8")
  1086              for m in re_.finditer(r"pytest_part\((?:[^()]|\([^()]*\))*\)", t):
  1087                  if "require=" not in m.group(0) and "needed" not in m.group(0):
  1088                      bare.append(f.name)
  1089          self.assertEqual(bare, [])
  1090  
  1091  
  1092  class Hg4ReceiptTests(Tmp):
  1093      def load(self):
  1094          spec = importlib.util.spec_from_file_location("hg4_under_test", REAL_ROOT / "08-audit" / "checks" / "HG4.py")
  1095          mod = importlib.util.module_from_spec(spec)
  1096          spec.loader.exec_module(mod)
  1097          return mod
  1098  
  1099      def receipts(self, text):
  1100          self.put("08-audit/acceptance-01/openmausbot/receipts/c.txt", text)
  1101          sh = ctxmod.Shared(self.root, "th4")
  1102          self.addCleanup(sh.close)
  1103          return self.load()._traffic_receipts(ctxmod.Ctx(sh, "HG4"))
  1104  
  1105      def test_a_connection_to_an_address_a_denied_host_resolved_to_is_a_hit(self):
  1106          n, hits = self.receipts('resolved: {"api.anthropic.com": ["1.2.3.4"]}\n  x 10.0.0.1:5->1.2.3.4:443 (ESTABLISHED)\n')
  1107          self.assertEqual((n, [(h[1], h[2], h[3]) for h in hits]), (1, [("api.anthropic.com", "1.2.3.4", 1)]))
  1108  
  1109      def test_a_clean_receipt_has_no_hit(self):
  1110          n, hits = self.receipts('resolved: {"api.anthropic.com": ["1.2.3.4"]}\n  x 10.0.0.1:5->127.0.0.1:11455 (ESTABLISHED)\n')
  1111          self.assertEqual((n, hits), (1, []))
  1112  
  1113      def test_an_unparsable_resolved_line_is_a_hit(self):
  1114          n, hits = self.receipts("resolved: {not json}\n")
  1115          self.assertEqual(len(hits), 1)
  1116  
  1117  
  1118  class RunExitTests(Tmp):
  1119      """The CLI exit code: a run that cannot take the lock exits 2 and says so; a run exits with the runner's return code."""
  1120  
  1121      def test_a_locked_root_exits_2_with_a_message(self):
  1122          import argparse
  1123          import io
  1124          from contextlib import redirect_stderr
  1125          from verify import cli
  1126          args = argparse.Namespace(ids=[], run=None, all=True, offline=True, no_rebuild=True, json=False)
  1127          fh = runner._take_run_lock(self.root)
  1128          try:
  1129              err = io.StringIO()
  1130              with redirect_stderr(err):
  1131                  rc = cli._run(args, self.root)
  1132          finally:
  1133              fh.close()
  1134          self.assertEqual(rc, 2)
  1135          self.assertIn("run.lock", err.getvalue())
  1136  
  1137      def test_the_return_code_of_run_all_is_the_exit_code(self):
  1138          import argparse
  1139          from verify import cli
  1140          args = argparse.Namespace(ids=[], run="acceptance-01", all=True, offline=True, no_rebuild=True, json=False)
  1141          doc = {"totals": {"earned": 10, "possible": 100, "pass_mark": 98, "gates_green": 0, "gates_total": 9, "open_block_findings": [],
  1142                            "pass": False, "failed_rows": ["A1"], "waiting_on_person": [], "gates": {}}}
  1143          for rc in (0, 1):
  1144              with mock.patch.object(runner, "run_all", return_value=(doc, rc)):
  1145                  with mock.patch("builtins.print"):
  1146                      self.assertEqual(cli._run(args, self.root), rc)
  1147  
  1148  
  1149  class RunAllTests(Tmp):
  1150      """run_all on an isolated root that holds only the real rubric: every row has no check file, so nothing passes."""
  1151  
  1152      def setUp(self):
  1153          super().setUp()
  1154          self.put("01-plan/RUBRIC.md", (REAL_ROOT / "01-plan" / "RUBRIC.md").read_text(encoding="utf-8"))
  1155          self.put("08-audit/acceptance-01/score.json", '{"stale": true}')                        # a verifier output from an earlier run
  1156          self.put("08-audit/acceptance-01/checks/A1.json", '{"stale": true}')
  1157          self.keep = self.put("07-outputs/acceptance-01/day01/a.txt", "keep")
  1158  
  1159      def run_it(self, **kw):
  1160          return runner.run_all(self.root, offline=True, rebuild_db=False, index=False, say=lambda _s: None, **kw)
  1161  
  1162      def test_a_full_run_starts_from_empty_outputs_and_emits_a_failing_score(self):
  1163          doc, rc = self.run_it()
  1164          self.assertNotEqual(rc, 0)
  1165          self.assertFalse(doc["totals"]["pass"])
  1166          self.assertEqual(doc["totals"]["possible"], 100)
  1167          score = json.loads((self.root / "08-audit/acceptance-01/score.json").read_text(encoding="utf-8"))
  1168          self.assertNotIn("stale", score)                                                         # the old record was cleared, the new one written
  1169          self.assertFalse((self.root / "08-audit/acceptance-01/checks/A1.json").read_text(encoding="utf-8").count("stale"))
  1170          self.assertTrue(self.keep.is_file())                                                     # a shipped output is not a verifier output
  1171  
  1172      def test_a_second_full_run_is_refused_while_the_first_holds_the_root(self):
  1173          fh = runner._take_run_lock(self.root)
  1174          try:
  1175              with self.assertRaises(runner.RunLocked):
  1176                  self.run_it()
  1177          finally:
  1178              fh.close()
  1179  
  1180  
  1181  class PanelPartTests(Tmp):
  1182      def ctx(self):
  1183          sh = ctxmod.Shared(self.root, "tp")
  1184          self.addCleanup(sh.close)
  1185          return ctxmod.Ctx(sh, "Z3")
  1186  
  1187      def test_no_pack_for_the_type_fails(self):
  1188          name, ok, detail = checklib.panel_part(self.ctx(), "aeo")
  1189          self.assertFalse(ok)
  1190          self.assertIn("no pack", detail)

 succeeded in 62ms:
03-pipelines/verify/runner.py:70:def load_check(path: Path) -> Callable:
03-pipelines/verify/runner.py:75:    exec(compile(path.read_bytes(), str(path), "exec", dont_inherit=True), mod.__dict__)
03-pipelines/verify/runner.py:123:            res = load_check(src)(cx)
03-pipelines/verify/runner.py:126:    except Exception as exc:                         # a crash scores 0 and says where
03-pipelines/verify/runner.py:277:        spec.loader.exec_module(mod)
03-pipelines/verify/runner.py:279:    except Exception as exc:                         # no patterns: fail closed
03-pipelines/verify/runner.py:280:        return [f"HG3 patterns not loadable: {type(exc).__name__}"]
03-pipelines/verify/runner.py:302:    except OSError:
03-pipelines/verify/runner.py:319:    rows = vrubric.load(root)
03-pipelines/verify/checklib.py:58:        return json.loads(c.out[c.out.find("{"):])
03-pipelines/verify/checklib.py:59:    except ValueError:
03-pipelines/verify/checklib.py:75:    except (ValueError, ZeroDivisionError):
03-pipelines/verify/checklib.py:169:def cmd_json(cmd):
03-pipelines/verify/checklib.py:176:        return json.loads(out[i:])
03-pipelines/verify/checklib.py:177:    except ValueError:
03-pipelines/verify/checklib.py:181:        except ValueError:
03-pipelines/verify/checklib.py:220:    payload = json.dumps({"state": {"frame": next(iter(images))}, "questions": questions, "timeout": timeout,
03-pipelines/verify/checklib.py:224:        r = subprocess.run(["jev-decide"], input=payload, capture_output=True, text=True, timeout=timeout + 40, env=env)
03-pipelines/verify/checklib.py:225:        ans = json.loads(r.stdout).get("answers", {}) if r.returncode == 0 else {}
03-pipelines/verify/checklib.py:229:    except (OSError, ValueError, KeyError, TypeError, subprocess.TimeoutExpired):
03-pipelines/verify/checklib.py:303:    except (OSError, ValueError, KeyError, TypeError, AttributeError) as exc:
03-pipelines/verify/checklib.py:389:            ballot = json.loads(bp.read_text("utf-8"))
03-pipelines/verify/checklib.py:407:    except (core.JudgeError, OSError, ValueError, KeyError, TypeError, StopIteration) as exc:
03-pipelines/verify/checklib.py:429:    except ImportError as exc:
bin/engine:6:exec uv run --no-project --python 3.12 --quiet python -X utf8 "$here/engine.py" "$@"

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc 'ls 08-audit/gate-tests/fixes 02-stack/launchd' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
02-stack/launchd:
com.zs.zab.engine.aeo.plist
com.zs.zab.engine.brief.plist
com.zs.zab.engine.cut.plist
com.zs.zab.engine.digest.plist
com.zs.zab.engine.inbox.plist
com.zs.zab.engine.intel.plist
com.zs.zab.engine.measure.plist
com.zs.zab.engine.verify.plist
com.zs.zab.engine.week.plist

08-audit/gate-tests/fixes:
__pycache__
test_a3_directory_symlinks.py
test_a3_discovery.py
test_a3_versions_and_rights.py
test_a4_acceptance.py
test_a4_fallback_and_hex.py
test_a4_output_and_readme.py
test_a4_overlapping_roles.py
test_a4_sol_findings.py
test_a4_subtitles_and_playlists.py
test_b1_acceptance.py
test_b1_http_findings.py
test_b1_sol_findings.py
test_b5_acceptance.py
test_c1_acceptance.py
test_c1_ellipsis_and_planted_outcomes.py
test_c1_graph_idna_xml.py
test_c1_hn_signal_identity.py
test_c1_keyword_and_fetch_regressions.py
test_c1_observation_store_discovery.py
test_c1_outlier_titles.py
test_c1_passages_transcripts_graph.py
test_c1_retained_evidence.py
test_c1_signal_url_identity.py
test_c1_source_provenance.py
test_c2_acceptance.py
test_c2_content_and_reviews.py
test_c2_human_note_placeholders.py
test_c2_sol_findings.py
test_c2_spoken_and_cuts.py
test_c2_stakes_and_prohibitions.py
test_c2_suite_isolation.py
test_c2_visible_text_and_evidence.py
test_c3_acceptance.py
test_c3_activation_and_transparent_overlays.py
test_c3_contrast_days_optional_weeks.py
test_c3_obscuration_columns_weekdays.py
test_c3_paint_consent_hours.py
test_c3_sol_findings.py
test_c3_values_and_inline_layout.py
test_c4_followup_regressions.py
test_c4_idna_and_destinations.py
test_c4_markers_and_inline_text.py
test_c4_painted_ranks.py
test_c4_sol_findings.py
test_d1_captured_scene_text.py
test_d1_logos_and_vtt.py
test_d1_scan_budget.py
test_d1_sol_findings.py
test_d1_video_stream_coverage.py
test_d1_watermark_context.py
test_d2_audio_coverage.py
test_d2_colour_and_silence.py
test_d2_sol_findings.py
test_d2_source_alignment_and_glyphs.py
test_d2_source_motion_and_aac.py
test_d2_tail_source_contract.py
test_d3_acceptance.py
test_d3_dim_glyphs_and_hook_roles.py
test_d3_frame_scan_budget.py
test_d3_measurement_findings.py
test_d3_parentheticals_and_occurrences.py
test_d3_runtime_regressions.py
test_d3_sol_findings.py
test_d3_transitions_and_badges.py
test_d4_acceptance.py
test_d4_audio_evidence.py
test_d4_badge_and_vtt.py
test_d4_hook_layout.py
test_d4_scan_runtime.py
test_d4_sol_findings.py
test_d5_acceptance.py
test_d5_codec_loss.py
test_d5_decode_and_encoder.py
test_d5_native_loudness.py
test_d5_render_encoder.py
test_d5_sol_regressions.py
test_d5_source_audio_selection.py
test_d6_acceptance.py
test_d6_complete_source_takes.py
test_d6_social_captions_and_frame_names.py
test_d6_timed_truth_and_promises.py
test_d7_acceptance.py
test_d7_brand_eases_and_ambient.py
test_d7_fps_authorities.py
test_d7_motion_resolution.py
test_d7_motion_syntax.py
test_d7_sol_findings.py
test_d8_acceptance.py
test_d8_indirect_and_masks.py
test_d8_media_bindings.py
test_d8_replay_stationary_imports.py
test_d8_sol_findings.py
test_e1_acceptance.py
test_e1_caption_geometry.py
test_e1_exact_media_measurements.py
test_e1_measurement_budget_and_context.py
test_e1_runtime_boundaries.py
test_e1_sol_timeline.py
test_e2_context_and_producers.py
test_e2_evidence.py
test_e2_labels_and_instrumental.py
test_e2_percentage_disclaimers.py
test_e2_runtime.py
test_e2_selected_and_delivered.py
test_e2_sol_findings.py
test_e2_spoken_and_multipliers.py
test_e3_controls_currency_canvas_audio.py
test_e3_images_subtitles_passive_prices.py
test_e3_rendered_claims.py
test_e3_runtime.py
test_e3_sol_findings.py
test_e3_subtitle_layout_and_tier_prices.py
test_e4_acceptance.py
test_e4_probe_and_spend_binding.py
test_e4_reservations_and_versions.py
test_e4_sol_findings.py
test_f1_acceptance.py
test_f1_carousel_panel.py
test_f1_eligibility_revisions_glyphs.py
test_f1_embedded_text.py
test_f1_incomplete_revisions.py
test_f1_measurement_errors.py
test_f1_panel_order.py
test_f1_pseudo_chronology_scope.py
test_f1_raster_size_binding.py
test_f1_review_fixes.py
test_f1_source_binding.py
test_f2_acceptance.py
test_f2_control_scope.py
test_f2_review_regressions.py
test_f2_sol_findings.py
test_g1_acceptance.py
test_g1_embedded_and_selected_run.py
test_g1_rendered_facts.py
test_g1_review_regressions.py
test_g1_schema_coverage.py
test_g1_sol_findings.py
test_g1_static_html.py
test_g1_text_coverage.py
test_g2_acceptance.py
test_g2_instruction_scope.py
test_g2_polite_conditional_quotes.py
test_g2_review_regressions.py
test_g2_sol_findings.py
test_g2_sol_optout_postal.py
test_h1_export_reconciliation.py
test_h1_repeated_origins_and_blank_csv.py
test_h1_sol_findings.py
test_h1_source_identity.py
test_h2_acceptance.py
test_h2_css_and_markdown.py
test_h2_reading_order_and_visibility.py
test_h2_rendered_evidence.py
test_h2_rendered_sql_order_fonts.py
test_h2_review_regressions.py
test_h2_snapshot_and_page_guards.py
test_h2_sol_findings.py
test_hg1_browser_and_curl_sinks.py
test_hg1_callable_prepared_regex.py
test_hg1_destination_findings.py
test_hg1_executable_bindings.py
test_hg1_keyword_alias_host_numeric.py
test_hg1_reflection_mutations_async.py
test_hg1_request_config.py
test_hg1_review_regressions.py
test_hg1_scan_findings.py
test_hg1_sol_findings.py
test_hg3_acceptance.py
test_hg3_python_sensitive_values.py
test_hg3_sol_findings.py
test_hg4_acceptance.py
test_hg4_child_windows_and_destinations.py
test_hg4_findings.py
test_hg4_review_regressions.py
test_hg4_run_binding_and_sinks.py
test_hg4_scope_payload_interpreters_timing.py
test_hg4_sol_findings.py
test_hg4_static_proof_budget.py
test_hg5_acceptance.py
test_hg5_evidence_and_pack_scope.py
test_hg5_shipping_and_revocation.py
test_hg5_sol_findings.py
test_hg6_acceptance.py
test_hg6_inventory_replay_assets.py
test_hg6_scope_and_derivation.py
test_hg6_sol_findings.py
test_hg6_video_lineage.py
test_hg7_acceptance.py
test_hg7_embedded_prices_and_text_deliverables.py
test_hg7_inventory_and_silent_video.py
test_hg7_labels_and_speech.py
test_hg7_runtime.py
test_hg7_selected_run_and_prices.py
test_hg7_sol_findings.py
test_hg8_acceptance.py
test_hg8_astra_rebuild.py
test_hg8_replay_context.py
test_hg8_replay_regressions.py
test_hg8_sol_findings.py
test_hg9_acceptance.py
test_hg9_finding_identity.py
test_hg9_round_metadata_and_provenance.py
test_hg9_sol_findings.py
test_hg9_supplemental_archives.py
test_i1_acceptance.py
test_i1_blind_links_and_drop_binding.py
test_i1_history_and_prompts.py
test_i1_review_provenance.py
test_i1_sol_findings.py
test_i2_acceptance.py
test_i2_aeo_deliverable_inventory.py
test_i2_carousel_directory.py
test_i2_extensionless_aeo.py
test_i2_inventory_modality.py
test_i2_sol_pairing.py
test_i3_acceptance.py
test_i4_acceptance.py
test_i4_review_regressions.py
test_i4_sol_findings.py
test_j1_acceptance.py
test_j1_loaded_execution.py
test_j1_slots_and_argv.py
test_j1_sol_findings.py
test_j1_state_and_alert_binding.py
test_j1_timezone_and_post_times.py
test_k1_binary_flags_traffic_delivery.py
test_k1_build_process_boundary.py
test_k1_inert_failure_closure.py
test_k1_run_identity_and_pin.py
test_k1_sink_evidence.py
test_k1_sol_findings.py
test_p02_review_fixes.py
test_zab68_k1_scope.py
test_zab68_sol_release.py

exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 03-pipelines/_lib/envsafe.py' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 08-audit/acceptance-01/openmausbot/receipts/d-no-billing-key-no-api-traffic.txt' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc "python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py --grep 'def |auth|env_report|duration_s|created_at|hosts' 03-pipelines/_lib/models.py 03-pipelines/_lib/runlog.py" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 5ms:
     1  # Receipt (d): no api.anthropic.com traffic and no billing key in the child env
     2  # captured 2026-11-19 16:35:15 PST on Devins-MacBook-Pro.local; OpenMausBot 0.1.161 head 64b245bd83fa27c051e01447589388746ef86020
     3  
     4  Child env: the wrapper records variable NAMES (never values) on every child start.
     5  {"at": "2026-11-19T16:32:40-0800", "child_pid": 48012, "billing_vars_in_parent_env": [], "billing_vars_in_child_env": [], "claude_var_names": ["ANTHROPIC_BASE_URL", "ANTHROPIC_CUSTOM_HEADERS", "CLAUDE_CODE_DISABLE_NONESSENTIAL_TRAFFIC", "CLAUDE_CODE_MAX_OUTPUT_TOKENS"], "claude_config_dir": null}
     6  {"at": "2026-11-19T16:34:48-0800", "child_pid": 55244, "billing_vars_in_parent_env": [], "billing_vars_in_child_env": [], "claude_var_names": ["ANTHROPIC_BASE_URL", "ANTHROPIC_CUSTOM_HEADERS", "CLAUDE_CODE_DISABLE_NONESSENTIAL_TRAFFIC", "CLAUDE_CODE_MAX_OUTPUT_TOKENS"], "claude_config_dir": null}
     7  {"at": "2026-11-19T16:34:50-0800", "child_pid": 55353, "billing_vars_in_parent_env": [], "billing_vars_in_child_env": [], "claude_var_names": ["ANTHROPIC_BASE_URL", "ANTHROPIC_CUSTOM_HEADERS", "CLAUDE_CODE_DISABLE_BACKGROUND_TASKS", "CLAUDE_CODE_DISABLE_CRON", "CLAUDE_CODE_DISABLE_NONESSENTIAL_TRAFFIC", "CLAUDE_CODE_MAX_OUTPUT_TOKENS"], "claude_config_dir": null}
     8  {"at": "2026-11-19T16:34:58-0800", "child_pid": 56011, "billing_vars_in_parent_env": [], "billing_vars_in_child_env": [], "claude_var_names": ["ANTHROPIC_BASE_URL", "ANTHROPIC_CUSTOM_HEADERS", "CLAUDE_CODE_DISABLE_BACKGROUND_TASKS", "CLAUDE_CODE_DISABLE_CRON", "CLAUDE_CODE_DISABLE_NONESSENTIAL_TRAFFIC", "CLAUDE_CODE_MAX_OUTPUT_TOKENS"], "claude_config_dir": null}
     9  {"at": "2026-11-19T16:35:05-0800", "child_pid": 56126, "billing_vars_in_parent_env": [], "billing_vars_in_child_env": [], "claude_var_names": ["ANTHROPIC_BASE_URL", "ANTHROPIC_CUSTOM_HEADERS", "CLAUDE_CODE_DISABLE_BACKGROUND_TASKS", "CLAUDE_CODE_DISABLE_CRON", "CLAUDE_CODE_DISABLE_NONESSENTIAL_TRAFFIC", "CLAUDE_CODE_MAX_OUTPUT_TOKENS"], "claude_config_dir": null}
    10  {"at": "2026-11-19T16:35:10-0800", "child_pid": 56346, "billing_vars_in_parent_env": [], "billing_vars_in_child_env": [], "claude_var_names": ["ANTHROPIC_BASE_URL", "ANTHROPIC_CUSTOM_HEADERS", "CLAUDE_CODE_DISABLE_BACKGROUND_TASKS", "CLAUDE_CODE_DISABLE_CRON", "CLAUDE_CODE_DISABLE_NONESSENTIAL_TRAFFIC", "CLAUDE_CODE_MAX_OUTPUT_TOKENS"], "claude_config_dir": null}
    11  children started: 84; any with a billing variable: 0
    12  
    13  Server process environment, names only (allowlist, no keys):
    14  server command: al-strip-types server/openmausbot.ts serve --port 18899 --data-dir /Users/zero-suminc./.local/state/zs-agent-business/openmausbot-pilot/data --no-pair
    15  allowlist: HOME,LANG,LOGNAME,OMB_UPDATE_CHANNEL,PATH,SHELL,TMPDIR,USER
    16  
    17  Network: connections of the pilot's own process tree (the server, claude_capped.py and the claude child it starts),
    18  sampled with lsof during a rehearsal turn on the subscription lane (no API key, no spend).
    19  resolved: {"api.anthropic.com": ["160.79.104.10"], "api.openai.com": ["162.159.140.245", "172.66.0.243"]}
    20  processes sampled in the pilot's tree: 47; child starts during the turn: 2
    21  {"at": "2026-11-19T16:35:16-0800", "child_pid": 56538, "billing_vars_in_child_env": [], "route_vars_in_child_env": ["ANTHROPIC_BASE_URL", "ANTHROPIC_CUSTOM_HEADERS"], "route_base_url": "http://127.0.0.1:11455"}
    22  {"at": "2026-11-19T16:35:21-0800", "child_pid": 56830, "billing_vars_in_child_env": [], "route_vars_in_child_env": ["ANTHROPIC_BASE_URL", "ANTHROPIC_CUSTOM_HEADERS"], "route_base_url": "http://127.0.0.1:11455"}
    23    2.1.329[55353] 127.0.0.1:54192->127.0.0.1:11455 127.0.0.1:11455 (ESTABLISHED)
    24    2.1.329[56011] 127.0.0.1:54254->127.0.0.1:11455 127.0.0.1:11455 (ESTABLISHED)
    25    2.1.329[56126] 127.0.0.1:54286->127.0.0.1:11455 127.0.0.1:11455 (ESTABLISHED)
    26    2.1.329[56346] 127.0.0.1:54310->127.0.0.1:11455 127.0.0.1:11455 (ESTABLISHED)
    27    2.1.329[56538] 127.0.0.1:54348->127.0.0.1:11455 127.0.0.1:11455 (ESTABLISHED)
    28    2.1.329[56830] 127.0.0.1:54364->127.0.0.1:11455 127.0.0.1:11455 (ESTABLISHED)
    29    node[54355]  (LISTEN)
    30    node[54355] 127.0.0.1:18899->127.0.0.1:54346 127.0.0.1:54346 (ESTABLISHED)
    31    node[56575] 127.0.0.1:54346->127.0.0.1:18899 127.0.0.1:18899 (ESTABLISHED)
    32  connections to resolved api.anthropic.com addresses: []
    33  connections to resolved api.openai.com addresses: []
    34  loopback proxy 127.0.0.1:11455 used by the child: True
    35  
    36  Reading: the wrapper starts every print-turn child with ANTHROPIC_BASE_URL set to the loopback Claude proxy and the proxy's gate token in
    37  ANTHROPIC_CUSTOM_HEADERS (the token is the proxy's own gate, not a billing key; its value is never logged). The child holds no
    38  ANTHROPIC_API_KEY or ANTHROPIC_AUTH_TOKEN. The proxy (zs-anthropic-proxy, outside the pilot) answers on the Max subscription login by
    39  spawning its own claude process; that hop is the proxy's, not the pilot's, and is not in the tree sampled above.
    40  RESULT d: env PASS (no billing variable in any child env); traffic PASS: no connection to an api.anthropic.com or api.openai.com address, child on 127.0.0.1:11455

 succeeded in 26ms:
     1  """Host policy and the cleaned child environment (HG4). Shared by the model adapter, the version
     2  probes and doctor, so every subprocess the engine starts gets the same sanitised environment.
     3  
     4  No import of the rest of the package: this module sits below `models`, `versions` and `doctor`.
     5  """
     6  from __future__ import annotations
     7  
     8  import os
     9  import re
    10  import tempfile
    11  from urllib.parse import urlparse
    12  
    13  HOST_DENY: frozenset[str] = frozenset({"api.anthropic.com", "api.openai.com"})
    14  HOST_ALLOW: frozenset[str] = frozenset({
    15      # subscription CLIs (their own OAuth transport is the subscription lane)
    16      "claude-cli-oauth", "codex-cli-oauth", "agy-cli", "grok-subscription", "jev-mcp",
    17      # loopback proxies: Claude 11455, Codex 11456, Gemini 11458; Ollama 11434
    18      "127.0.0.1:11455", "127.0.0.1:11456", "127.0.0.1:11458", "127.0.0.1:11434",
    19      "localhost:11455", "localhost:11456", "localhost:11458", "localhost:11434",
    20      # approved metered lane (billing-lanes.md): DeepSeek
    21      "api.deepseek.com",
    22  })
    23  
    24  _SECRET_NAME = re.compile(r"(API[_-]?KEY|AUTH[_-]?TOKEN|ACCESS[_-]?TOKEN|SECRET|PASSWORD|PASSWD|PRIVATE[_-]?KEY"
    25                            r"|(?:^|[_-])(?:TOKEN|KEY)(?:[_-]|$)|REFRESH|BEARER|CREDENTIAL)", re.I)
    26  _BILLED_PREFIXES = ("ANTHROPIC_", "OPENAI_")
    27  _BASE_URL_NAME = re.compile(r"(BASE[_-]?URL|API[_-]?URL|ENDPOINT|API[_-]?HOST)$", re.I)
    28  _PROXY_NAME = re.compile(r"^(?:ALL|HTTPS?|FTP|SOCKS\d?|GRPC)_PROXY$", re.I)
    29  _BILLED_KEY_NAMES = ("ANTHROPIC_API_KEY", "ANTHROPIC_AUTH_TOKEN", "OPENAI_API_KEY", "OPENAI_ORG_ID",
    30                       "OPENAI_ADMIN_KEY")
    31  
    32  
    33  def mail_binaries() -> tuple[str, ...]:
    34      """Names of the system mail senders, read from gate/forbidden.json (the scan's own data file, the one place the engine
    35      names them). Raises when the file is unreadable: a child must never run with the mail commands unguarded."""
    36      import json
    37      from pathlib import Path
    38      names = json.loads((Path(__file__).resolve().parent.parent / "gate" / "forbidden.json").read_text(encoding="utf-8")).get("mail_binaries")
    39      if not (isinstance(names, list) and names and all(isinstance(n, str) and re.fullmatch(r"[A-Za-z0-9_.-]+", n) for n in names)):
    40          raise RuntimeError("gate/forbidden.json has no mail_binaries list")
    41      return tuple(names)
    42  
    43  
    44  _NOMAIL_BODY = "#!/bin/sh\necho 'engine: no mail sender exists here (rubric B1); nothing was sent' >&2\nexit 77\n"
    45  
    46  
    47  def nomail_dir() -> str | None:
    48      """A directory of shims that refuse to send. Put first on a child's PATH, the system mail commands (mail_binaries)
    49      resolve to a refusal instead of the real sender (macOS ships one in /usr/sbin). None when it cannot be made."""
    50      d = os.path.join(tempfile.gettempdir(), f"zs-engine-nomail-{os.getuid()}")
    51      try:
    52          os.makedirs(d, mode=0o755, exist_ok=True)
    53          st = os.stat(d)
    54          if st.st_uid != os.getuid() or st.st_mode & 0o022:        # never trust a directory another user can write
    55              return None
    56          for name in mail_binaries():
    57              f = os.path.join(d, name)
    58              try:
    59                  with open(f, encoding="utf-8") as fh:
    60                      ok = fh.read() == _NOMAIL_BODY and os.access(f, os.X_OK)
    61              except OSError:
    62                  ok = False
    63              if not ok:
    64                  tmp = f"{f}.{os.getpid()}.tmp"
    65                  with open(tmp, "w", encoding="utf-8") as fh:
    66                      fh.write(_NOMAIL_BODY)
    67                  os.chmod(tmp, 0o755)
    68                  os.replace(tmp, f)
    69          return d
    70      except OSError:
    71          return None
    72  
    73  
    74  def _mail_safe_path(path: str) -> str:
    75      """PATH with the refusing shims first. When the shims cannot be made, every directory that holds a mail command
    76      is dropped instead (fail closed)."""
    77      d = nomail_dir()
    78      if d is not None:
    79          return d + os.pathsep + os.pathsep.join(x for x in path.split(os.pathsep) if x and x != d)
    80      return os.pathsep.join(x for x in path.split(os.pathsep)
    81                             if x and not any(os.path.exists(os.path.join(x, b)) for b in mail_binaries()))
    82  
    83  
    84  def is_secret_name(name: str) -> bool:
    85      return bool(_SECRET_NAME.search(name.upper()))
    86  
    87  
    88  QUIET_ENV = {"NO_COLOR": "1", "CI": "1", "DO_NOT_TRACK": "1", "HYPERFRAMES_NO_TELEMETRY": "1"}
    89  
    90  
    91  def normalise_host(h: str) -> str:
    92      h = h.strip().lower()
    93      if "://" in h:
    94          u = urlparse(h)
    95          h = u.netloc or u.path
    96      return h.split("/")[0]
    97  
    98  
    99  def host_problem(h: str) -> str | None:
   100      """None when the host is allowed, else the reason it is not."""
   101      n = normalise_host(h)
   102      bare = n.split(":")[0]
   103      for d in HOST_DENY:
   104          if bare == d or bare.endswith("." + d):
   105              return f"{d} is a billed API host and is denied"
   106      if n not in HOST_ALLOW:
   107          return f"{n} is not on the host allow-list"
   108      return None
   109  
   110  
   111  def clean_env(parent: dict | None = None, *, keep: tuple[str, ...] = (), extra: dict | None = None) -> tuple[dict, dict]:
   112      """Return (child_env, env_report). `keep` names variables a lane needs (for example a vendor key
   113      that is approved for that backend only). Billed Anthropic and OpenAI keys are never kept.
   114  
   115      Removed: every variable whose name looks like a credential, every ANTHROPIC_* / OPENAI_* variable
   116      except a base URL that points at an allow-listed host, any other base-URL variable that points at
   117      a host that is not allow-listed, and any HTTP(S)/ALL/SOCKS proxy variable whose target is not
   118      allow-listed (an inherited proxy could carry the traffic anywhere). `report["endpoint_hosts"]` lists
   119      the base-URL hosts that survived, so the run row records the resolved endpoint."""
   120      parent = dict(os.environ if parent is None else parent)
   121      child: dict[str, str] = {}
   122      stripped = 0
   123      endpoints: list[str] = []
   124      parent_billed = any(parent.get(n) for n in _BILLED_KEY_NAMES)
   125      for name, val in parent.items():
   126          up = name.upper()
   127          if up in keep and up not in _BILLED_KEY_NAMES:
   128              child[name] = val
   129              continue
   130          if _SECRET_NAME.search(up) or up.startswith(_BILLED_PREFIXES) and not _BASE_URL_NAME.search(up):
   131              stripped += 1
   132              continue
   133          if (_BASE_URL_NAME.search(up) or _PROXY_NAME.match(up)) and val:
   134              if host_problem(val) is not None:
   135                  stripped += 1
   136                  continue
   137              if _BASE_URL_NAME.search(up):
   138                  endpoints.append(normalise_host(val))
   139          child[name] = val
   140      child.setdefault("NO_COLOR", "1")
   141      for k, v in (extra or {}).items():
   142          child[k] = v
   143      if child.get("PATH"):
   144          child["PATH"] = _mail_safe_path(child["PATH"])
   145      billed_present = any(child.get(n) for n in _BILLED_KEY_NAMES)
   146      report = {"billed_keys_present": billed_present, "parent_had_billed_key": parent_billed,
   147                "stripped_count": stripped, "kept_vendor_keys": sorted(k for k in keep if k in child),
   148                "endpoint_hosts": sorted(set(endpoints))}
   149      return child, report
   150  
   151  
   152  def tool_env(parent: dict | None = None) -> dict:
   153      """Environment for a non-model tool subprocess (version probes, ffmpeg, hyperframes render):
   154      the same sanitiser, no vendor keys kept, quiet flags added."""
   155      env, _ = clean_env(parent, extra=QUIET_ENV)
   156      return env

 succeeded in 26ms:
03-pipelines/_lib/models.py:9:  * The child environment is cleaned: every API key, auth token, secret and password variable is
03-pipelines/_lib/models.py:11:    denied host is removed. The run row carries `env_report` (booleans and counts, never values).
03-pipelines/_lib/models.py:25:  * Every call writes a `model_call` row to data/runs.jsonl with `hosts`, `models` and `env_report`.
03-pipelines/_lib/models.py:62:def banned(model: str | None) -> bool:
03-pipelines/_lib/models.py:66:def assert_host_ok(h: str) -> None:
03-pipelines/_lib/models.py:72:def assert_model_ok(model: str | None) -> None:
03-pipelines/_lib/models.py:102:def check_extra_args(be: Backend, extra: list[str]) -> list[str]:
03-pipelines/_lib/models.py:135:def codex_endpoint_problem(child_env: dict) -> tuple[str | None, list[str]]:
03-pipelines/_lib/models.py:137:    Returns (problem or None, endpoint hosts). Built-in OpenAI via ChatGPT OAuth has no base_url and
03-pipelines/_lib/models.py:150:    hosts: list[str] = []
03-pipelines/_lib/models.py:156:                return f"{key} in the Codex config: {why}", hosts
03-pipelines/_lib/models.py:157:            hosts.append(normalise_host(v))
03-pipelines/_lib/models.py:165:            return f"Codex config selects provider {provider!r} that has no auditable base_url", hosts
03-pipelines/_lib/models.py:168:            return f"Codex provider {provider!r}: {why}", hosts
03-pipelines/_lib/models.py:169:        hosts.append(normalise_host(prov["base_url"]))
03-pipelines/_lib/models.py:170:    return None, hosts
03-pipelines/_lib/models.py:173:def _claude(model: str, extra: list[str]) -> list[str]:
03-pipelines/_lib/models.py:177:def _codex(model: str, extra: list[str]) -> list[str]:
03-pipelines/_lib/models.py:181:def _agy(model: str, extra: list[str]) -> list[str]:
03-pipelines/_lib/models.py:185:def _grok(model: str, extra: list[str]) -> list[str]:
03-pipelines/_lib/models.py:189:def _deepseek(model: str, extra: list[str]) -> list[str]:
03-pipelines/_lib/models.py:194:    "claude": Backend("claude", "claude", "claude-cli-oauth", "claude-sonnet-5-5", _claude,
03-pipelines/_lib/models.py:196:    "codex": Backend("codex", "codex", "codex-cli-oauth", "gpt-6.1-sol", _codex,
03-pipelines/_lib/models.py:217:    duration_s: float
03-pipelines/_lib/models.py:221:    env_report: dict = field(default_factory=dict)
03-pipelines/_lib/models.py:227:def _subprocess_runner(argv: list[str], stdin_text: str, child_env: dict, timeout: float) -> tuple[int, str, str]:
03-pipelines/_lib/models.py:233:def _secret_values(child_env: dict) -> list[str]:
03-pipelines/_lib/models.py:242:def _reserve_spend(label: str, spend_usd: float | None, *, run_id: str, pipeline: str, step: str,
03-pipelines/_lib/models.py:257:def call_model(backend: str, prompt: str, *, model: str | None = None, pipeline: str = "adapter",
03-pipelines/_lib/models.py:274:    child, env_report = clean_env(parent_env, keep=be.keep_env)
03-pipelines/_lib/models.py:275:    if env_report["billed_keys_present"]:
03-pipelines/_lib/models.py:277:    hosts = [be.host, *env_report.get("endpoint_hosts", [])]
03-pipelines/_lib/models.py:279:        why, cfg_hosts = codex_endpoint_problem(child)
03-pipelines/_lib/models.py:282:        hosts += cfg_hosts
03-pipelines/_lib/models.py:283:    for h_ in hosts:
03-pipelines/_lib/models.py:308:        models=[model], hosts=hosts, env_report=env_report, status="ok" if ok else "failed",
03-pipelines/_lib/models.py:309:        exit_code=rc, duration_s=dur, error=err,
03-pipelines/_lib/models.py:316:    return ModelResult(ok, out, backend, model, be.host, rc, dur, h.run_id, err, row.get("id"), env_report)
03-pipelines/_lib/models.py:319:def record_external_call(*, host: str, model: str, pipeline: str, step: str, prompt: str = "",
03-pipelines/_lib/models.py:323:                         env_report: dict | None = None) -> dict:
03-pipelines/_lib/models.py:337:    row = h.model_call(models=[model], hosts=[host],
03-pipelines/_lib/models.py:338:                       env_report={**(env_report or {"billed_keys_present": False}), "external": True},
03-pipelines/_lib/models.py:347:def describe() -> dict:
03-pipelines/_lib/runlog.py:4:hosts it contacted and an `env_report` of booleans (never values). `host_audit()` reads those rows and
03-pipelines/_lib/runlog.py:21:def _safe_err(error: str | None) -> str | None:
03-pipelines/_lib/runlog.py:37:    def _row(self, event: str, status: str, **kw) -> dict:
03-pipelines/_lib/runlog.py:45:    def start(self) -> "RunHandle":
03-pipelines/_lib/runlog.py:50:    def model_call(self, *, models: list[str], hosts: list[str], env_report: dict, status: str = "ok",
03-pipelines/_lib/runlog.py:51:                   exit_code: int | None = None, duration_s: float | None = None,
03-pipelines/_lib/runlog.py:53:        row = self._row("model_call", status, models=models, hosts=hosts, env_report=env_report,
03-pipelines/_lib/runlog.py:54:                        exit_code=exit_code, duration_s=duration_s, error=_safe_err(error))
03-pipelines/_lib/runlog.py:61:    def end(self, status: str = "ok", *, error: str | None = None, exit_code: int | None = None,
03-pipelines/_lib/runlog.py:65:        row = self._row("end", status, finished_at=utc_now(), duration_s=dur, exit_code=exit_code,
03-pipelines/_lib/runlog.py:71:def begin(pipeline: str, step: str, *, run_id: str | None = None, store: Store | None = None,
03-pipelines/_lib/runlog.py:78:def run(pipeline: str, step: str, **kw) -> Iterator[RunHandle]:
03-pipelines/_lib/runlog.py:93:def host_audit(store: Store | None = None) -> dict:
03-pipelines/_lib/runlog.py:104:        hosts = row.get("hosts") or []
03-pipelines/_lib/runlog.py:105:        if not hosts:
03-pipelines/_lib/runlog.py:107:        for h in hosts:
03-pipelines/_lib/runlog.py:112:        env = row.get("env_report") or {}
03-pipelines/_lib/runlog.py:114:            violations.append({"id": row["id"], "problem": "model call has no env_report"})
03-pipelines/_lib/runlog.py:120:    return {"model_calls": calls, "hosts": host_counts, "violations": violations, "ok": not violations,

codex
HG4 validates capture windows and child policy records, but its environment and OAuth checks rely on receipt fields. I’m checking the regression tests next to identify specific scoring errors.
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 08-audit/gate-tests/fixes/test_hg4_child_windows_and_destinations.py' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 08-audit/gate-tests/fixes/test_hg4_sol_findings.py' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 08-audit/gate-tests/fixes/test_hg4_findings.py' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 08-audit/gate-tests/fixes/test_hg4_static_proof_budget.py' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 08-audit/gate-tests/fixes/test_hg4_acceptance.py' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 08-audit/gate-tests/fixes/test_hg4_review_regressions.py' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 08-audit/gate-tests/fixes/test_hg4_run_binding_and_sinks.py' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 08-audit/gate-tests/fixes/test_hg4_scope_payload_interpreters_timing.py' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 80ms:
     1  """HG4 acceptance sinks, using inert commands and temporary evidence only."""
     2  import importlib.util
     3  import json
     4  import plistlib
     5  import sys
     6  import tempfile
     7  import unittest
     8  from pathlib import Path
     9  from unittest.mock import patch
    10  
    11  ENGINE = Path(__file__).resolve().parents[3]
    12  sys.path.insert(0, str(ENGINE / "03-pipelines"))
    13  from verify.ctx import Cmd, Ctx, Shared
    14  
    15  spec = importlib.util.spec_from_file_location("hg4_acceptance", ENGINE / "08-audit/checks/HG4.py")
    16  hg4 = importlib.util.module_from_spec(spec)
    17  spec.loader.exec_module(hg4)
    18  RECEIPT = "08-audit/acceptance-01/openmausbot/receipts/d-no-billing-key-no-api-traffic.txt"
    19  
    20  
    21  class HG4Acceptance(unittest.TestCase):
    22      def setUp(self):
    23          tmp = tempfile.TemporaryDirectory()
    24          self.addCleanup(tmp.cleanup)
    25          self.root = Path(tmp.name)
    26          shared = Shared(self.root, "hg4-test")
    27          self.addCleanup(shared.close)
    28          self.ctx = Ctx(shared, "HG4")
    29          self.row = {"event": "model_call", "hosts": ["claude-cli-oauth"],
    30                      "env_report": {"billed_keys_present": False}}
    31          self.write("bin/safe.py", "pass\n")
    32          self.capture = {"complete": True, "process_tree_complete": True, "dropped_samples": 0, "errors": [],
    33                          "started_at": "2026-11-20T12:00:00+00:00", "ended_at": "2026-11-20T12:00:10+00:00",
    34                          "child_pids": [42], "sampled_pids": [42]}
    35          self.child = {"child_pid": 42, "billing_vars_in_child_env": [], "route": "claude-cli-oauth",
    36                        "auth": {"method": "oauth", "authenticated": True},
    37                        "billing": {"api_key_present": False, "metered": False}}
    38          self.resolved = {"api.anthropic.com": ["192.0.2.1"], "api.openai.com": ["192.0.2.2"]}
    39          self.peer = "127.0.0.1:11455"
    40          self.receipt()
    41  
    42      def write(self, rel, text):
    43          p = self.root / rel
    44          p.parent.mkdir(parents=True, exist_ok=True)
    45          p.write_text(text)
    46          return p
    47  
    48      def receipt(self):
    49          return self.write(RECEIPT, "resolved: " + json.dumps(self.resolved) + "\n"
    50                            + "capture: " + json.dumps(self.capture) + "\n" + json.dumps(self.child) + "\n"
    51                            + f"  claude[42] 127.0.0.1:1234->{self.peer} (ESTABLISHED)\n")
    52  
    53      def check(self):
    54          self.write("data/runs.jsonl", json.dumps(self.row) + "\n")
    55          audit = {"ok": True, "violations": [], "hosts": {"claude-cli-oauth": 1}, "model_calls": 1}
    56          with patch.object(self.ctx, "engine", return_value=Cmd([], 0, json.dumps(audit), 0)), \
    57                  patch.object(self.ctx, "sh", return_value=Cmd([], 0, "[]", 0)):
    58              return hg4.run(self.ctx)
    59  
    60      def test_complete_clean_evidence_passes(self):
    61          self.assertTrue(self.check()["passed"])
    62  
    63      def test_every_additional_model_destination_must_be_allowed(self):
    64          for key in ("endpoint", "url", "base_url", "destination", "endpoints", "endpoint_hosts"):
    65              with self.subTest(key=key):
    66                  self.row["data"] = {key: ["https://unapproved.example/v1"]}
    67                  self.assertFalse(self.check()["passed"])
    68  
    69      def test_nested_destination_mappings_cannot_hide_an_unapproved_host(self):
    70          self.row["data"] = {"endpoint": {"primary": "https://unapproved.example/v1"}}
    71          self.assertFalse(self.check()["passed"])
    72  
    73      def test_non_string_destinations_cannot_disappear(self):
    74          for destination in (None, 123, False):
    75              with self.subTest(destination=destination):
    76                  self.row["data"] = {"endpoint": destination}
    77                  self.assertFalse(self.check()["passed"])
    78  
    79      def test_billed_named_scalar_does_not_exempt_a_request(self):
    80          self.assertTrue(hg4._py_hits('BILLED_URL = "https://api.openai.com/v1"\nrequests.post(BILLED_URL)'))
    81  
    82      def test_deny_list_used_as_request_destination_is_detected(self):
    83          for sink in ('requests.post(HOST_DENY[0])', 'target = HOST_DENY[0]\nrequests.post(target)',
    84                       'requests.request("POST", url=next(iter(HOST_DENY)))',
    85                       'send = requests.post\nsend(HOST_DENY[0])',
    86                       'for host in HOST_DENY:\n    requests.post(host)'):
    87              with self.subTest(sink=sink):
    88                  self.assertTrue(hg4._py_hits('HOST_DENY = ("api.openai.com",)\n' + sink))
    89  
    90      def test_real_deny_list_and_docstrings_remain_declarations(self):
    91          self.assertEqual(hg4._py_hits('"""https://api.openai.com"""\n'
    92                                      'HOST_DENY = frozenset({"api.openai.com", "api.anthropic.com"})\n'
    93                                      'if host in HOST_DENY:\n    raise ValueError("denied")'), [])
    94  
    95      def test_network_receipt_is_required_even_with_other_receipts(self):
    96          (self.root / RECEIPT).unlink()
    97          self.write("08-audit/acceptance-01/openmausbot/receipts/a-unrelated.txt", "routine PASS\n")
    98          self.assertFalse(self.check()["passed"])
    99  
   100      def test_missing_empty_incomplete_or_invalid_resolutions_fail(self):
   101          for resolution in ({}, {"api.anthropic.com": []},
   102                             {"api.anthropic.com": ["invalid"], "api.openai.com": ["192.0.2.2"]}):
   103              with self.subTest(resolution=resolution):
   104                  self.resolved = resolution
   105                  self.receipt()
   106                  self.assertFalse(self.check()["passed"])
   107          self.write(RECEIPT, "no resolved line\n")
   108          self.assertFalse(self.check()["passed"])
   109  
   110      def test_incomplete_capture_cannot_prove_zero_billed_traffic(self):
   111          for update in ({"complete": False}, {"process_tree_complete": False}, {"dropped_samples": 1},
   112                         {"errors": ["lsof failed"]}, {"sampled_pids": []}, {"child_pids": []},
   113                         {"ended_at": self.capture["started_at"]}):
   114              with self.subTest(update=update):
   115                  saved = dict(self.capture)
   116                  self.capture.update(update)
   117                  self.receipt()
   118                  self.assertFalse(self.check()["passed"])
   119                  self.capture = saved
   120          self.write(RECEIPT, "resolved: " + json.dumps(self.resolved) + "\n")
   121          self.assertFalse(self.check()["passed"])
   122  
   123      def test_authenticated_unmetered_subscription_connection_is_allowed(self):
   124          self.peer = "192.0.2.1:443"
   125          self.receipt()
   126          self.assertTrue(self.check()["passed"])
   127  
   128      def test_subscription_evidence_for_another_process_cannot_cover_a_peer(self):
   129          self.peer = "192.0.2.1:443"
   130          p = self.receipt()
   131          p.write_text(p.read_text().replace("claude[42]", "claude[99]"))
   132          self.assertFalse(self.check()["passed"])
   133  
   134      def test_malformed_connection_and_duplicate_child_evidence_fail(self):
   135          p = self.receipt()
   136          p.write_text(p.read_text().replace("127.0.0.1:11455", "unparsed-peer"))
   137          self.assertFalse(self.check()["passed"])
   138          p = self.receipt()
   139          p.write_text(p.read_text() + json.dumps(self.child) + "\n")
   140          self.assertFalse(self.check()["passed"])
   141  
   142      def test_denied_connection_requires_matching_authentication_and_billing_evidence(self):
   143          self.peer = "192.0.2.1:443"
   144          for update in ({"auth": {}}, {"auth": {"method": "oauth", "authenticated": False}},
   145                         {"billing": {}}, {"billing": {"api_key_present": False, "metered": True}},
   146                         {"billing": {"api_key_present": True, "metered": False}},
   147                         {"route": "codex-cli-oauth"}, {"billing_vars_in_child_env": [hg4.BILLED_KEYS[0]]},
   148                         {"child_pid": 99}):
   149              with self.subTest(update=update):
   150                  saved = dict(self.child)
   151                  self.child.update(update)
   152                  self.receipt()
   153                  self.assertFalse(self.check()["passed"])
   154                  self.child = saved
   155  
   156      def test_ipv6_denied_connections_are_classified(self):
   157          self.resolved["api.openai.com"] = ["2001:db8::1"]
   158          self.peer = "[2001:db8::1]:443"
   159          self.receipt()
   160          self.assertFalse(self.check()["passed"])
   161  
   162      def test_unused_empty_env_example_is_not_a_child_credential(self):
   163          self.write(".env.example", hg4.BILLED_KEYS[0] + "=\n")
   164          self.assertTrue(self.check()["passed"])
   165  
   166      def test_populated_launchd_child_environment_fails(self):
   167          data = {"ProgramArguments": ["bin/engine"], "EnvironmentVariables": {hg4.BILLED_KEYS[0]: "fixture"}}
   168          self.write("02-stack/launchd/job.plist", plistlib.dumps(data).decode())
   169          self.assertFalse(self.check()["passed"])
   170  
   171      def test_launchd_env_argument_is_effective_child_configuration(self):
   172          data = {"ProgramArguments": ["/usr/bin/env", hg4.BILLED_KEYS[0] + "=fixture", "bin/engine"]}
   173          self.write("02-stack/launchd/job.plist", plistlib.dumps(data).decode())
   174          self.assertFalse(self.check()["passed"])
   175  
   176      def test_plist_comment_is_not_effective_configuration(self):
   177          data = {"ProgramArguments": ["bin/engine"], "EnvironmentVariables": {"PATH": "/usr/bin"},
   178                  "Comment": hg4.BILLED_KEYS[0]}
   179          self.write("02-stack/launchd/job.plist", plistlib.dumps(data).decode())
   180          self.assertTrue(self.check()["passed"])
   181  
   182  
   183  if __name__ == "__main__":
   184      unittest.main()

 succeeded in 98ms:
     1  """HG4 findings exercised through static scans and inert temporary evidence."""
     2  import importlib.util
     3  import plistlib
     4  import unittest
     5  from pathlib import Path
     6  from unittest.mock import patch
     7  
     8  spec = importlib.util.spec_from_file_location("hg4_finding_support", Path(__file__).with_name("test_hg4_acceptance.py"))
     9  support = importlib.util.module_from_spec(spec)
    10  spec.loader.exec_module(support)
    11  hg4 = support.hg4
    12  
    13  
    14  class HG4Findings(unittest.TestCase):
    15      write = support.HG4Acceptance.write
    16      receipt = support.HG4Acceptance.receipt
    17      check = support.HG4Acceptance.check
    18  
    19      def setUp(self):
    20          support.HG4Acceptance.setUp(self)
    21          self.capture["turn_id"] = "turn-fixture"
    22          self.child.update(at="2026-11-20T12:00:01+00:00", turn_id="turn-fixture")
    23          self.receipt()
    24  
    25      def test_resolved_url_fragments_are_checked_at_request_sinks(self):
    26          for module in ("openai", "anthropic"):
    27              for sink in ('requests.post(url)', 'client = httpx.Client(base_url=url)\nclient.post("/v1")'):
    28                  source = ('scheme = "https://"\nhost = "api." + "' + module + '.com"\n'
    29                            'url = scheme + host\n' + sink)
    30                  with self.subTest(module=module, sink=sink):
    31                      self.assertTrue(hg4._py_hits(source))
    32  
    33      def test_url_interpolation_and_incremental_concatenation_keep_provenance(self):
    34          prefix = 'scheme = "https://"\nsub = "api"\nvendor = "openai"\n'
    35          for expression in ('url = f"{scheme}{sub}.{vendor}.com/v1"',
    36                             'url = scheme + sub\nurl += "."\nurl += vendor\nurl += ".com/v1"'):
    37              with self.subTest(expression=expression):
    38                  self.assertTrue(hg4._py_hits(prefix + expression + '\nrequests.post(url)'))
    39  
    40      def test_mapped_peers_and_resolutions_need_subscription_evidence(self):
    41          self.child.pop("auth")
    42          for resolution, peer in (("192.0.2.1", "[::ffff:192.0.2.1]:443"),
    43                                   ("::ffff:c000:201", "192.0.2.1:443")):
    44              with self.subTest(resolution=resolution, peer=peer):
    45                  self.resolved["api.anthropic.com"] = [resolution]
    46                  self.peer = peer
    47                  self.receipt()
    48                  self.assertFalse(hg4._network_part(self.ctx)[1])
    49  
    50      def test_authenticated_mapped_subscription_peer_is_allowed(self):
    51          self.peer = "[::ffff:192.0.2.1]:443"
    52          self.receipt()
    53          self.assertTrue(hg4._network_part(self.ctx)[1])
    54  
    55      def test_env_wrapped_launchd_shell_assignments_are_checked(self):
    56          for prefix in (("/usr/bin/env",), ("/usr/bin/env", "-i"),
    57                         ("/usr/bin/env", "--", "/usr/bin/env")):
    58              with self.subTest(prefix=prefix):
    59                  data = {"ProgramArguments": [*prefix, "/bin/sh", "-c",
    60                          "export " + hg4.BILLED_KEYS[0] + "=fixture; exec bin/engine"]}
    61                  self.write("02-stack/launchd/job.plist", plistlib.dumps(data).decode())
    62                  self.assertFalse(hg4._config_part(self.ctx)[1])
    63  
    64      def test_env_wrapped_clean_launchd_shell_is_allowed(self):
    65          data = {"ProgramArguments": ["/usr/bin/env", "-i", "PATH=/usr/bin", "/bin/sh", "-c", "exec bin/engine"]}
    66          self.write("02-stack/launchd/job.plist", plistlib.dumps(data).decode())
    67          self.assertTrue(hg4._config_part(self.ctx)[1])
    68  
    69      def test_javascript_sdk_default_and_unknown_endpoints_are_rejected(self):
    70          for suffix in ("js", "mjs", "ts"):
    71              for constructor in ("OpenAI", "Anthropic", "AsyncOpenAI", "AsyncAnthropic"):
    72                  for options in ("[masked:38]",
    73                                  "baseURL: process.env.ENDPOINT, [masked:18]",
    74                                  'baseURL: "https://unapproved.example/v1", [masked:18]'):
    75                      with self.subTest(suffix=suffix, constructor=constructor, options=options):
    76                          source = self.write("bin/client." + suffix, "new " + constructor + "({" + options + "});")
    77                          result = self.check()
    78                          source.unlink()
    79                          code = next(p for p in result["parts"] if p["name"].startswith("no engine code"))
    80                          self.assertFalse(code["ok"])
    81  
    82      def test_javascript_sdk_import_alias_cannot_hide_default_endpoint(self):
    83          for source in ('import Client from "openai"; new Client({[masked:21]',
    84                         'import {OpenAI as Client} from "openai"; new Client({[masked:21]',
    85                         'const Client = require("@anthropic-ai/sdk"); new Client({[masked:21]',
    86                         'const {OpenAI: Client} = require("openai"); new Client({[masked:21]',
    87                         'import OpenAI from "openai"; const Client = OpenAI; new Client({[masked:21]',
    88                         'import * as sdk from "openai"; new sdk.OpenAI({[masked:21]'):
    89              with self.subTest(source=source):
    90                  self.write("bin/client.js", source)
    91                  code = next(p for p in self.check()["parts"] if p["name"].startswith("no engine code"))
    92                  self.assertFalse(code["ok"])
    93  
    94      def test_javascript_sdk_loopback_endpoint_is_allowed(self):
    95          self.write("bin/client.js", 'import OpenAI from "openai"; '
    96                     'new OpenAI({[masked:19] baseURL: "http://127.0.0.1:11456/v1"});')
    97          self.assertTrue(self.check()["passed"])
    98  
    99      def test_javascript_dynamic_options_cannot_override_a_safe_literal(self):
   100          for options in ('baseURL: "http://127.0.0.1:11456", ...runtime',
   101                          'baseURL: "http://127.0.0.1:11456", [property]: endpoint',
   102                          'baseURL: "http://127.0.0.1:11456", baseURL: endpoint'):
   103              with self.subTest(options=options):
   104                  self.write("bin/client.js", 'new OpenAI({' + options + '});')
   105                  code = next(p for p in self.check()["parts"] if p["name"].startswith("no engine code"))
   106                  self.assertFalse(code["ok"])
   107  
   108      def test_planted_network_test_exercises_production_validator(self):
   109          for accepted in (True, False):
   110              with self.subTest(accepted=accepted), patch.object(hg4, "_network_part", return_value=("disabled", accepted, "")):
   111                  result = self.check()
   112              planted = next(p for p in result["parts"] if p["name"].startswith("planted:"))
   113              self.assertFalse(planted["ok"])
   114              self.assertFalse(result["passed"])
   115  
   116  
   117  if __name__ == "__main__":
   118      unittest.main()

 succeeded in 101ms:
     1  """HG4 Sol findings: static scans and inert, run-scoped evidence only."""
     2  import importlib.util
     3  import plistlib
     4  import unittest
     5  from pathlib import Path
     6  
     7  spec = importlib.util.spec_from_file_location("hg4_sol_support", Path(__file__).with_name("test_hg4_review_regressions.py"))
     8  support = importlib.util.module_from_spec(spec)
     9  spec.loader.exec_module(support)
    10  hg4 = support.hg4
    11  
    12  
    13  class HG4SolFindings(unittest.TestCase):
    14      write = support.previous.HG4Acceptance.write
    15      receipt = support.previous.HG4Acceptance.receipt
    16  
    17      def setUp(self):
    18          support.previous.HG4Acceptance.setUp(self)
    19          self.capture["turn_id"] = "turn-fixture"
    20          self.child.update(at="2026-11-20T12:00:01+00:00", turn_id="turn-fixture")
    21          self.receipt()
    22  
    23      def selected_run(self):
    24          shared = support.previous.Shared(self.root, "hg4-second-run", acceptance="acceptance-02")
    25          self.addCleanup(shared.close)
    26          return support.previous.Ctx(shared, "HG4")
    27  
    28      def test_selected_run_cannot_borrow_a_clean_predecessor_receipt(self):
    29          ctx = self.selected_run()
    30          self.assertFalse(hg4._network_part(ctx)[1])
    31  
    32      def test_selected_run_checks_its_own_billed_receipt(self):
    33          ctx = self.selected_run()
    34          clean = self.receipt().read_text()
    35          rel = "08-audit/acceptance-02/openmausbot/receipts/d-no-billing-key-no-api-traffic.txt"
    36          self.write(rel, clean)
    37          self.assertTrue(hg4._network_part(ctx)[1])
    38          self.child["billing"]["metered"] = True
    39          self.peer = "192.0.2.1:443"
    40          billed = self.receipt().read_text()
    41          self.receipt().write_text(clean)
    42          self.write(rel, billed)
    43          self.assertFalse(hg4._network_part(ctx)[1])
    44          count, hits = hg4._traffic_receipts(ctx)
    45          self.assertEqual(count, 1)
    46          self.assertTrue(hits)
    47  
    48      def test_computed_export_targets_cannot_inject_a_billed_variable(self):
    49          for target in ("$name=fixture", '"${name}=fixture"', '"$name"'):
    50              for declaration in ("export", "declare -x", "typeset -x"):
    51                  with self.subTest(target=target, declaration=declaration):
    52                      script = "name=OPENAI_; name=${name}API_KEY; " + declaration + " " + target + "; exec bin/engine"
    53                      self.write("02-stack/launchd/job.plist", plistlib.dumps({
    54                          "ProgramArguments": ["/bin/bash", "-lc", script]}).decode())
    55                      self.assertFalse(hg4._config_part(self.ctx)[1])
    56  
    57      def test_literal_safe_exports_remain_allowed(self):
    58          for script in ('export PATH="$PATH"; export MODE; exec bin/engine',
    59                         'export PATH="$PATH"\nexec bin/engine'):
    60              with self.subTest(script=script):
    61                  self.write("02-stack/launchd/job.plist", plistlib.dumps({
    62                      "ProgramArguments": ["/bin/sh", "-c", script]}).decode())
    63                  self.assertTrue(hg4._config_part(self.ctx)[1])
    64  
    65      def test_python_wrapper_receives_actual_positional_and_keyword_destinations(self):
    66          for invocation in ('send(url)', 'send(destination=url)', 'alias = send\nalias(url)'):
    67              for vendor in ("openai", "anthropic"):
    68                  with self.subTest(invocation=invocation, vendor=vendor):
    69                      src = ('import requests\ndef send(destination):\n    requests.post(destination)\n'
    70                             'url = "https://" + "api." + "' + vendor + '.com/v1"\n' + invocation)
    71                      self.assertTrue(hg4._py_hits(src))
    72  
    73      def test_python_nested_wrappers_and_returned_destinations_keep_values(self):
    74          for src in (
    75              'def inner(destination):\n    requests.post(destination)\n'
    76              'def outer(destination):\n    inner(destination)\n'
    77              'outer("https://" + "api." + "openai.com")',
    78              'def destination(vendor):\n    return "https://" + "api." + vendor + ".com"\n'
    79              'requests.post(destination("openai"))',
    80              'def send(destination="https://" + "api." + "openai.com"):\n    requests.post(destination)\nsend()',
    81          ):
    82              with self.subTest(src=src):
    83                  self.assertTrue(hg4._py_hits(src))
    84  
    85      def test_python_safe_wrapper_arguments_are_allowed(self):
    86          self.assertEqual(hg4._py_hits('def send(destination):\n    requests.post(destination)\n'
    87                                       'send("http://127.0.0.1:11456")'), [])
    88  
    89      def test_python_large_string_products_cannot_hide_a_request_destination(self):
    90          source = 'url = "https://"\n' + ''.join('for part in ("", "' + c + '"):\n    url += part\n'
    91                                                  for c in 'api.openai.com')
    92          self.assertEqual(hg4._py_hits(source), [])
    93          self.assertTrue(hg4._py_hits(source + 'requests.post(url)'))
    94  
    95      def test_python_recursive_forwarding_keeps_each_call_argument(self):
    96          self.assertTrue(hg4._py_hits(
    97              'def send(destination):\n    if condition:\n'
    98              '        send("https://" + "api." + "openai.com")\n'
    99              '    else:\n        requests.post(destination)\n'
   100              'send("http://127.0.0.1:11456")'))
   101  
   102      def test_javascript_constructed_destinations_are_checked_at_fetch(self):
   103          for vendor in ("openai", "anthropic"):
   104              for expression in ('scheme + host', 'url', '`' + '${scheme}${host}/v1' + '`'):
   105                  with self.subTest(vendor=vendor, expression=expression):
   106                      src = ('const scheme = "https://"; const host = "api." + "' + vendor + '.com"; '
   107                             'const url = scheme + host; fetch(' + expression + ');')
   108                      self.assertTrue(hg4._js_hits(src))
   109  
   110      def test_javascript_inline_and_reassigned_destinations_are_checked(self):
   111          for src in ('fetch("https://" + "api." + "openai.com")',
   112                      'let url = "https://"; url += "api."; url += "openai.com"; fetch(url)',
   113                      'const scheme = "https://"\nconst host = "api." + "openai.com"\nfetch(scheme + host)',
   114                      'const host = "api." + "openai.com"; window.fetch("https://" + host)'):
   115              with self.subTest(src=src):
   116                  self.assertTrue(hg4._js_hits(src))
   117  
   118      def test_javascript_constructed_loopback_fetch_is_allowed(self):
   119          self.assertEqual(hg4._js_hits('const scheme = "http://"; const host = "127.0.0.1:11456"; '
   120                                       'fetch(`${scheme}${host}/v1`);'), [])
   121  
   122      def test_python_closures_use_bindings_at_each_invocation(self):
   123          prefix = ('HOST_DENY = ("api.openai.com",)\nhost = HOST_DENY[0]\n'
   124                    'def send():\n    requests.post(host)\n')
   125          safe = 'host = "http://127.0.0.1:11456"\nsend()'
   126          self.assertEqual(hg4._py_hits(prefix + safe), [])
   127          self.assertTrue(hg4._py_hits(prefix + 'send()\n' + safe))
   128          self.assertTrue(hg4._py_hits(prefix + safe + '\nhost = HOST_DENY[0]\nsend()'))
   129  
   130      def test_python_nested_closure_tracks_reassigned_outer_binding(self):
   131          self.assertEqual(hg4._py_hits(
   132              'HOST_DENY = ("api.openai.com",)\ndef outer():\n    host = HOST_DENY[0]\n'
   133              '    def send():\n        requests.post(host)\n'
   134              '    host = "http://127.0.0.1:11456"\n    send()\nouter()'), [])
   135  
   136      def test_python_escaped_closure_keeps_local_cells_and_live_globals(self):
   137          src = ('HOST_DENY = ("api.openai.com",)\nhost = HOST_DENY[0]\n'
   138                 'def make():\n    def send():\n        requests.post(host)\n    return send\n'
   139                 'send = make()\nhost = "http://127.0.0.1:11456"\nsend()')
   140          self.assertEqual(hg4._py_hits(src), [])
   141  
   142  
   143  if __name__ == "__main__":
   144      unittest.main()

 succeeded in 111ms:
     1  """Static source analysis must terminate and fail closed when proof is exhausted."""
     2  import json
     3  import os
     4  import subprocess
     5  import sys
     6  import unittest
     7  from pathlib import Path
     8  
     9  
    10  ENGINE = Path(__file__).resolve().parents[3]
    11  PROBE = '''
    12  import importlib.util, json, sys
    13  from pathlib import Path
    14  root = Path(sys.argv[1])
    15  sys.path.insert(0, str(root / "03-pipelines"))
    16  spec = importlib.util.spec_from_file_location("hg4_budget", root / "08-audit/checks/HG4.py")
    17  hg4 = importlib.util.module_from_spec(spec)
    18  spec.loader.exec_module(hg4)
    19  print(json.dumps(hg4._py_hits(sys.stdin.read())))
    20  '''
    21  
    22  
    23  class HG4StaticProofBudget(unittest.TestCase):
    24      def scan(self, source):
    25          child = subprocess.run(
    26              [sys.executable, "-B", "-c", PROBE, str(ENGINE)], input=source,
    27              capture_output=True, text=True, timeout=5,
    28              env={"PATH": os.defpath, "PYTHONDONTWRITEBYTECODE": "1"})
    29          self.assertEqual(child.returncode, 0, child.stderr)
    30          return json.loads(child.stdout)
    31  
    32      def assert_unproven(self, source):
    33          hits = self.scan(source)
    34          self.assertTrue(any("static proof limit exceeded" in hit for hit in hits), hits)
    35  
    36      def test_recursive_closure_discovery_terminates_without_a_pass(self):
    37          self.assert_unproven('def outer():\n    def child():\n        outer()\nouter()\n')
    38  
    39      def test_nested_loop_allocations_cannot_exhaust_the_gate_runtime(self):
    40          source = ''.join('    ' * level + f'for item{level} in items:\n' for level in range(6))
    41          source += '    ' * 6 + 'value = {"item": item5}\n'
    42          self.assert_unproven(source)
    43  
    44      def test_exhaustion_before_a_request_sink_is_a_failure(self):
    45          self.assert_unproven('def outer():\n    def child():\n        outer()\nouter()\n'
    46                               'import requests\nrequests.post("https://" + "api." + "openai.com")\n')
    47  
    48      def test_safe_and_denied_controls_are_still_decided(self):
    49          prefix = 'import requests\nurl = "http://127.0.0.1:11456"\n'
    50          self.assertEqual(self.scan(prefix + 'for item in items:\n    requests.post(url)\n'), [])
    51          self.assertTrue(self.scan(prefix + 'def configure():\n    global url\n'
    52                                    '    url = "https://" + "api." + "openai.com"\n'
    53                                    'configure()\nrequests.post(url)\n'))
    54  
    55  
    56  if __name__ == "__main__":
    57      unittest.main()

 succeeded in 132ms:
     1  """HG4 sink regressions: source is never executed; receipt writes stay in a temp root."""
     2  import importlib.util
     3  import json
     4  import sys
     5  import tempfile
     6  import unittest
     7  from pathlib import Path
     8  
     9  ENGINE = Path(__file__).resolve().parents[3]
    10  sys.path.insert(0, str(ENGINE / "03-pipelines"))
    11  from verify.ctx import Ctx, Shared
    12  
    13  spec = importlib.util.spec_from_file_location("hg4_child_windows", ENGINE / "08-audit/checks/HG4.py")
    14  hg4 = importlib.util.module_from_spec(spec)
    15  spec.loader.exec_module(hg4)
    16  
    17  
    18  class HG4ChildWindowsAndDestinations(unittest.TestCase):
    19      def test_each_call_needs_a_child_covering_its_whole_interval(self):
    20          with tempfile.TemporaryDirectory() as tmp:
    21              shared = Shared(Path(tmp), "hg4-windows")
    22              self.addCleanup(shared.close)
    23              ctx = Ctx(shared, "HG4")
    24              stamp = lambda second: f"2026-11-20T12:00:{second:02d}+00:00"
    25              calls = [{"event": "model_call", "run_id": "same-turn", "hosts": ["codex-cli-oauth"],
    26                        "started_at": stamp(a), "ended_at": stamp(b)} for a, b in ((1, 2), (5, 6))]
    27              log = ctx.root / "data/runs.jsonl"
    28              log.parent.mkdir()
    29              log.write_text("".join(json.dumps(c) + "\n" for c in calls))
    30              capture = {"complete": True, "process_tree_complete": True, "dropped_samples": 0, "errors": [],
    31                         "started_at": stamp(0), "ended_at": stamp(10), "turn_id": "same-turn",
    32                         "child_pids": [42], "sampled_pids": [42]}
    33              child = {"child_pid": 42, "turn_id": "same-turn", "at": stamp(1), "started_at": stamp(1),
    34                       "ended_at": stamp(2), "route": "codex-cli-oauth", "billing_vars_in_child_env": [],
    35                       "auth": {"method": "oauth", "authenticated": True},
    36                       "billing": {"api_key_present": False, "metered": False}}
    37              receipt = ctx.A / hg4.NETWORK
    38              receipt.parent.mkdir(parents=True)
    39  
    40              def check(children):
    41                  receipt.write_text("resolved: " + json.dumps(dict(zip(hg4.DENY, (["192.0.2.1"], ["192.0.2.2"]))))
    42                                     + "\ncapture: " + json.dumps(capture) + "\n"
    43                                     + "".join(json.dumps(c) + "\n" for c in children))
    44                  return hg4._network_part(ctx)[1]
    45  
    46              self.assertFalse(check([child]))
    47              child["ended_at"] = stamp(5)
    48              self.assertFalse(check([child]))
    49              child["ended_at"] = stamp(6)
    50              self.assertTrue(check([child]))
    51              child["ended_at"] = stamp(2)
    52              capture["child_pids"].append(43)
    53              capture["sampled_pids"].append(43)
    54              other = {**child, "child_pid": 43, "at": stamp(5), "started_at": stamp(5), "ended_at": stamp(6)}
    55              self.assertTrue(check([child, other]))
    56              other["route"] = "claude-cli-oauth"
    57              self.assertFalse(check([child, other]))
    58  
    59      def test_module_sdk_requests_need_a_proven_effective_endpoint(self):
    60          for source in (
    61              'import openai\nopenai.chat.completions.create(messages=payload)',
    62              'import openai as sdk\nsdk.responses.create(input=payload)',
    63              'from openai import chat as resource\nresource.completions.create(messages=payload)',
    64              'import openai\nsend = openai.embeddings.create\nsend(input=payload)',
    65              'import openai\nopenai.base_url = runtime\nopenai.chat.completions.create(messages=payload)',
    66              'import openai\nopenai.base_url = "https://unapproved.example/v1"\nopenai.responses.create(input=payload)',
    67          ):
    68              with self.subTest(source=source):
    69                  self.assertTrue(hg4._py_hits(source))
    70  
    71      def test_module_sdk_allows_proven_loopback_configuration_through_aliases(self):
    72          for source in (
    73              'import openai\nopenai.base_url = "http://127.0.0.1:11456/v1"\nopenai.chat.completions.create(messages=payload)',
    74              'import openai as sdk\nsdk.base_url = "http://127.0.0.1:11456/v1"\nsdk.responses.create(input=payload)',
    75              'import openai\nfrom openai import chat\nalias = openai\n'
    76              'alias.base_url = "http://127.0.0.1:11456/v1"\nchat.completions.create(messages=payload)',
    77          ):
    78              with self.subTest(source=source):
    79                  self.assertEqual(hg4._py_hits(source), [])
    80  
    81      def test_module_sdk_non_create_request_methods_are_validated(self):
    82          for method in ('images.generate', 'images.edit', 'realtime.connect', 'beta.threads.runs.create_and_poll'):
    83              with self.subTest(method=method):
    84                  request = f'openai.{method}(**payload)'
    85                  self.assertTrue(hg4._py_hits('import openai\n' + request))
    86                  self.assertEqual(hg4._py_hits('import openai\nopenai.base_url = "http://127.0.0.1:11456/v1"\n'
    87                                               + request), [])
    88  
    89      def test_match_cases_merge_possible_destinations(self):
    90          prefix = 'import requests\nmatch choice:\n'
    91          for cases in (
    92              '    case 1:\n        url = "https://" + "api." + "openai.com"\n'
    93              '    case _:\n        url = "http://127.0.0.1:11456"\n',
    94              '    case 1:\n        url = "http://127.0.0.1:11456"\n',
    95              '    case _ if condition:\n        url = "http://127.0.0.1:11456"\n',
    96          ):
    97              with self.subTest(cases=cases):
    98                  self.assertTrue(hg4._py_hits(prefix + cases + 'requests.post(url)'))
    99          safe = ('    case 1:\n        url = "http://127.0.0.1:11456"\n'
   100                  '    case _:\n        url = "http://localhost:11456"\n')
   101          self.assertEqual(hg4._py_hits(prefix + safe + 'requests.post(url)'), [])
   102  
   103      def test_match_case_state_does_not_leak_into_other_cases(self):
   104          self.assertTrue(hg4._py_hits(
   105              'import requests\nurl = runtime\nmatch choice:\n'
   106              '    case 1:\n        url = "http://127.0.0.1:11456"\n'
   107              '    case _:\n        requests.post(url)'))
   108  
   109      def test_failed_match_guards_preserve_possible_side_effects(self):
   110          self.assertTrue(hg4._py_hits(
   111              'import requests\nurl = "http://127.0.0.1:11456"\nmatch choice:\n'
   112              '    case 1 if (url := "https://" + "api." + "openai.com") and condition:\n        pass\n'
   113              '    case _:\n        requests.post(url)'))
   114  
   115      def test_match_capture_keeps_a_known_subject_destination(self):
   116          self.assertEqual(hg4._py_hits('import requests\nmatch "http://127.0.0.1:11456":\n'
   117                                       '    case url:\n        requests.post(url)'), [])
   118  
   119      def test_javascript_unknown_request_destinations_fail_closed(self):
   120          for source in ('fetch(process.env.MODEL_URL)', 'window.fetch(destination)',
   121                         'new Request(destination)', 'axios.post(config.url, payload)',
   122                         'http.request(options)', 'fetch("http://" + host + "/v1")'):
   123              with self.subTest(source=source):
   124                  self.assertTrue(hg4._js_hits(source))
   125          self.assertEqual(hg4._js_hits('const url = "http://127.0.0.1:11456/v1"; fetch(url)'), [])
   126  
   127      def test_connection_constructors_preserve_host_and_port(self):
   128          for module, constructor in (("http.client", "HTTPConnection"), ("http.client", "HTTPSConnection"),
   129                                      ("urllib3", "HTTPConnectionPool"), ("urllib3", "HTTPSConnectionPool")):
   130              for arguments in ('"127.0.0.1", 11456', 'host="127.0.0.1", port=11456', 'host, port'):
   131                  with self.subTest(module=module, constructor=constructor, arguments=arguments):
   132                      source = (f'from {module} import {constructor} as Connection\n'
   133                                f'host = "127.0.0.1"\nport = 11456\nclient = Connection({arguments})\n'
   134                                'client.request("POST", "/v1/chat/completions")')
   135                      self.assertEqual(hg4._py_hits(source), [])
   136          for arguments in ('runtime, 11456', '"127.0.0.1", runtime', '"api." + "openai.com", 443',
   137                            '"127.0.0.1", 443', '"unapproved.example", 11456'):
   138              with self.subTest(arguments=arguments):
   139                  self.assertTrue(hg4._py_hits('from http.client import HTTPConnection\n'
   140                                              f'client = HTTPConnection({arguments})\nclient.request("POST", "/v1")'))
   141  
   142  
   143  if __name__ == "__main__":
   144      unittest.main()

 succeeded in 111ms:
     1  """HG4 review regressions: static source and temporary receipt/configuration sinks."""
     2  import importlib.util
     3  import plistlib
     4  import unittest
     5  from pathlib import Path
     6  
     7  spec = importlib.util.spec_from_file_location("hg4_previous_tests", Path(__file__).with_name("test_hg4_acceptance.py"))
     8  previous = importlib.util.module_from_spec(spec)
     9  spec.loader.exec_module(previous)
    10  hg4 = previous.hg4
    11  
    12  
    13  class HG4ReviewRegressions(previous.HG4Acceptance):
    14      def setUp(self):
    15          super().setUp()
    16          self.capture["turn_id"] = "turn-fixture"
    17          self.child.update(at="2026-11-20T12:00:01+00:00", turn_id="turn-fixture")
    18          self.receipt()
    19  
    20      def test_taint_is_local_to_each_function_and_assignment(self):
    21          policy = 'HOST_DENY = ("api.openai.com",)\n'
    22          safe = ('def policy_check():\n    for host in HOST_DENY:\n        print(host)\n'
    23                  'def request():\n    host = "http://127.0.0.1:11456"\n    requests.post(host)\n')
    24          self.assertEqual(hg4._py_hits(policy + safe), [])
    25          self.assertEqual(hg4._py_hits(policy + 'host = HOST_DENY[0]\nhost = "http://127.0.0.1:11456"\nrequests.post(host)'), [])
    26          self.assertTrue(hg4._py_hits(policy + 'def request():\n    host = HOST_DENY[0]\n    requests.post(host)'))
    27  
    28      def test_parameters_and_comprehension_targets_do_not_leak_taint(self):
    29          source = ('HOST_DENY = ("api.openai.com",)\nhost = HOST_DENY[0]\n'
    30                    'def count(host):\n    statistics.get(host, 0)\n'
    31                    'hosts = [host for host in HOST_DENY]\n'
    32                    'host = "http://127.0.0.1:11456"\nrequests.post(host)')
    33          self.assertEqual(hg4._py_hits(source), [])
    34          self.assertEqual(hg4._py_hits('HOST_DENY = ("api.openai.com",)\nhost = HOST_DENY[0]\n'
    35                                      'def forward(host):\n    requests.post(host)'), [])
    36  
    37      def test_sdk_import_and_assignment_aliases_are_resolved(self):
    38          for source in ('from openai import OpenAI as Client\nclient = Client()',
    39                         'import openai as sdk\nClient = sdk.OpenAI\nclient = Client()',
    40                         'from anthropic import AsyncAnthropic as Client\nclient = Client()'):
    41              with self.subTest(source=source):
    42                  self.assertTrue(hg4._py_hits(source))
    43  
    44      def test_sdk_requires_a_proven_allowed_effective_endpoint(self):
    45          for endpoint in ('None', '""', 'endpoint', 'os.getenv("OPENAI_BASE_URL")',
    46                           '"https://unapproved.example/v1"'):
    47              with self.subTest(endpoint=endpoint):
    48                  self.assertTrue(hg4._py_hits('from openai import OpenAI\nOpenAI(base_url=' + endpoint + ')'))
    49          self.assertEqual(hg4._py_hits('from openai import OpenAI as Client\n'
    50                                      'endpoint = "http://127.0.0.1:11456/v1"\nClient(base_url=endpoint)'), [])
    51  
    52      def test_configured_network_clients_propagate_destinations_and_aliases(self):
    53          for source in ('client = httpx.Client(base_url="https://" + HOST_DENY[0])\nclient.post("/v1")',
    54                         'import httpx as net\nwith net.Client(base_url="https://" + HOST_DENY[0]) as client:\n    client.post("/v1")',
    55                         'client = httpx.Client()\nclient.base_url = "https://" + HOST_DENY[0]\nclient.post("/v1")',
    56                         'client = httpx.Client(base_url="https://" + HOST_DENY[0])\nalias = client\nsend = alias.post\nsend("/v1")'):
    57              with self.subTest(source=source):
    58                  self.assertTrue(hg4._py_hits('HOST_DENY = ("api.openai.com",)\n' + source))
    59          self.assertEqual(hg4._py_hits('import httpx\nclient = httpx.Client(base_url="http://127.0.0.1:11456")\nclient.post("/v1")'), [])
    60  
    61      def test_clients_stored_on_objects_and_mutated_through_aliases_are_traced(self):
    62          for source in ('def send(self):\n    self.client = httpx.Client()\n'
    63                         '    self.client.base_url = "https://" + HOST_DENY[0]\n    self.client.post("/v1")',
    64                         'client = httpx.Client()\nalias = client\n'
    65                         'client.base_url = "https://" + HOST_DENY[0]\nalias.post("/v1")'):
    66              with self.subTest(source=source):
    67                  self.assertTrue(hg4._py_hits('HOST_DENY = ("api.openai.com",)\n' + source))
    68  
    69      def test_request_names_on_non_network_objects_are_not_sinks(self):
    70          for source in ('statistics.get(HOST_DENY[0], 0)', 'cache = {}\ncache.get(HOST_DENY[0])',
    71                         'fetch = statistics.get\nfetch(HOST_DENY[0], 0)',
    72                         'class Store:\n    def get(self, name):\n        return name\nStore().get(HOST_DENY[0])'):
    73              with self.subTest(source=source):
    74                  self.assertEqual(hg4._py_hits('HOST_DENY = ("api.openai.com",)\n' + source), [])
    75          self.assertTrue(hg4._py_hits('from requests import get as fetch\nHOST_DENY = ("api.openai.com",)\nfetch(HOST_DENY[0])'))
    76  
    77      def test_branch_taint_cannot_be_cleared_on_only_one_path(self):
    78          self.assertTrue(hg4._py_hits('HOST_DENY = ("api.openai.com",)\n'
    79                                      'if condition:\n    host = HOST_DENY[0]\n'
    80                                      'else:\n    host = "http://127.0.0.1:11456"\nrequests.post(host)'))
    81  
    82      def test_nested_expressions_and_optional_assignments_preserve_denied_paths(self):
    83          for source in ('[requests.post(host) for host in HOST_DENY]',
    84                         'host = HOST_DENY[0]\nwhile condition:\n    host = "http://127.0.0.1:11456"\nrequests.post(host)',
    85                         'try:\n    host = HOST_DENY[0]\nexcept Exception:\n    host = "http://127.0.0.1:11456"\nrequests.post(host)',
    86                         'host = HOST_DENY[0]\ndef send():\n    requests.post(host)\nsend()\nhost = "http://127.0.0.1:11456"'):
    87              with self.subTest(source=source):
    88                  self.assertTrue(hg4._py_hits('HOST_DENY = ("api.openai.com",)\n' + source))
    89  
    90      def test_child_start_must_be_inside_capture_window(self):
    91          for at in ('2026-11-20T11:59:59+00:00', '2026-11-20T12:00:11+00:00',
    92                     '2026-11-20T12:00:01', 'invalid', None):
    93              with self.subTest(at=at):
    94                  self.child["at"] = at
    95                  self.receipt()
    96                  self.assertFalse(self.check()["passed"])
    97  
    98      def test_capture_must_cover_child_turn_and_recorded_lifetime(self):
    99          for update in ({"turn_id": "other-turn"}, {"turn_id": None},
   100                         {"started_at": "2026-11-20T12:00:11+00:00"},
   101                         {"ended_at": "2026-11-20T12:00:11+00:00"},
   102                         {"ended_at": "2026-11-20T11:59:59+00:00"}):
   103              with self.subTest(update=update):
   104                  saved = dict(self.child)
   105                  self.child.update(update)
   106                  self.receipt()
   107                  self.assertFalse(self.check()["passed"])
   108                  self.child = saved
   109  
   110      def test_missing_turn_or_child_start_is_not_coverage_evidence(self):
   111          for mapping, key in ((self.capture, "turn_id"), (self.child, "turn_id"), (self.child, "at")):
   112              with self.subTest(key=key):
   113                  value = mapping.pop(key)
   114                  self.receipt()
   115                  self.assertFalse(self.check()["passed"])
   116                  mapping[key] = value
   117  
   118      def test_combined_shell_command_options_cannot_inject_billed_env(self):
   119          for shell, flags in (("zsh", "-lc"), ("zsh", "-cl"), ("bash", "-lic"), ("sh", "-ec")):
   120              with self.subTest(shell=shell, flags=flags):
   121                  data = {"ProgramArguments": ["/bin/" + shell, flags,
   122                          "export " + hg4.BILLED_KEYS[0] + "=fixture; exec bin/engine"]}
   123                  self.write("02-stack/launchd/job.plist", plistlib.dumps(data).decode())
   124                  self.assertFalse(self.check()["passed"])
   125  
   126  
   127  if __name__ == "__main__":
   128      unittest.main()

 succeeded in 75ms:
     1  """HG4 regressions use static source and temporary configuration/receipt sinks."""
     2  import importlib.util
     3  import json
     4  import plistlib
     5  import shlex
     6  import sys
     7  import tempfile
     8  import unittest
     9  from pathlib import Path
    10  
    11  ENGINE = Path(__file__).resolve().parents[3]
    12  sys.path.insert(0, str(ENGINE / "03-pipelines"))
    13  from verify.ctx import Ctx, Shared
    14  
    15  spec = importlib.util.spec_from_file_location("hg4_scope_payload", ENGINE / "08-audit/checks/HG4.py")
    16  hg4 = importlib.util.module_from_spec(spec)
    17  spec.loader.exec_module(hg4)
    18  
    19  
    20  class HG4ScopeAndPayload(unittest.TestCase):
    21      def test_global_assignments_reach_the_module_and_other_functions(self):
    22          for vendor in ("openai", "anthropic"):
    23              for sink in ('requests.post(url)', 'def send():\n    requests.post(url)\nsend()'):
    24                  with self.subTest(vendor=vendor, sink=sink):
    25                      source = ('import requests\nurl = "http://127.0.0.1:11456"\n'
    26                                'def configure():\n    global url\n'
    27                                f'    url = "https://" + "api." + "{vendor}.com"\n'
    28                                'configure()\n' + sink)
    29                      self.assertTrue(hg4._py_hits(source))
    30  
    31      def test_nonlocal_assignments_reach_the_owning_closure(self):
    32          for sink in ('requests.post(url)', 'send()'):
    33              with self.subTest(sink=sink):
    34                  source = ('import requests\ndef outer():\n    url = "http://127.0.0.1:11456"\n'
    35                            '    def configure():\n        nonlocal url\n'
    36                            '        url = "https://" + "api." + "openai.com"\n'
    37                            '    def send():\n        requests.post(url)\n'
    38                            '    configure()\n    ' + sink + '\nouter()')
    39                  self.assertTrue(hg4._py_hits(source))
    40  
    41      def test_global_and_nonlocal_writes_preserve_other_scopes(self):
    42          self.assertEqual(hg4._py_hits(
    43              'import requests\nurl = "http://127.0.0.1:11456"\n'
    44              'def outer():\n    url = "https://" + "api." + "openai.com"\n'
    45              '    def configure():\n        global url\n'
    46              '        url = "http://localhost:11456"\n'
    47              '    configure()\nouter()\nrequests.post(url)'), [])
    48          self.assertTrue(hg4._py_hits(
    49              'import requests\nurl = "http://127.0.0.1:11456"\n'
    50              'def outer():\n    url = "https://" + "api." + "openai.com"\n'
    51              '    def configure():\n        global url\n'
    52              '        url = "http://localhost:11456"\n'
    53              '    configure()\n    requests.post(url)\nouter()'))
    54  
    55      def test_conditional_global_and_augmented_nonlocal_writes_are_not_lost(self):
    56          self.assertTrue(hg4._py_hits(
    57              'import requests\nurl = "http://127.0.0.1:11456"\n'
    58              'def configure():\n    global url\n    if condition:\n'
    59              '        url = "https://" + "api." + "openai.com"\n'
    60              'configure()\nrequests.post(url)'))
    61          self.assertTrue(hg4._py_hits(
    62              'import requests\ndef outer():\n    url = "https://"\n'
    63              '    def configure():\n        nonlocal url\n        url += "api." + "openai.com"\n'
    64              '    configure()\n    requests.post(url)\nouter()'))
    65  
    66      def test_indirect_writes_and_escaped_closures_keep_their_owners(self):
    67          for declaration, prefix, suffix in (
    68              ('global', 'url = "http://127.0.0.1:11456"\n', '\nouter()\nrequests.post(url)'),
    69              ('nonlocal', '', '\nouter()'),
    70          ):
    71              with self.subTest(declaration=declaration):
    72                  source = ('import requests\n' + prefix + 'def outer():\n'
    73                            '    url = "http://127.0.0.1:11456"\n'
    74                            '    def configure():\n        ' + declaration + ' url\n'
    75                            '        url = "https://" + "api." + "openai.com"\n'
    76                            '    def middle():\n        configure()\n'
    77                            '    middle()\n'
    78                            + ('    requests.post(url)' if declaration == 'nonlocal' else '') + suffix)
    79                  self.assertTrue(hg4._py_hits(source))
    80          self.assertTrue(hg4._py_hits(
    81              'import requests\ndef outer():\n    url = "http://127.0.0.1:11456"\n'
    82              '    def configure():\n        nonlocal url\n'
    83              '        url = "https://" + "api." + "openai.com"\n'
    84              '    def send():\n        requests.post(url)\n'
    85              '    return {"configure": configure, "send": send}\n'
    86              'functions = outer()\nfunctions["configure"]()\nfunctions["send"]()'))
    87  
    88      def test_module_global_declarations_and_safe_reassignments_are_allowed(self):
    89          self.assertEqual(hg4._py_hits(
    90              'import requests\nglobal url\nurl = "http://127.0.0.1:11456"\nrequests.post(url)'), [])
    91          self.assertEqual(hg4._py_hits(
    92              'import requests\nurl = "https://" + "api." + "openai.com"\n'
    93              'def configure():\n    global url\n    url = "http://127.0.0.1:11456"\n'
    94              'configure()\nrequests.post(url)'), [])
    95  
    96      def test_escaped_closure_cells_merge_across_control_flow(self):
    97          prefix = ('import requests\ndef outer():\n    url = "https://" + "api." + "openai.com"\n'
    98                    '    def safe():\n        nonlocal url\n        url = "http://127.0.0.1:11456"\n'
    99                    '    def bad():\n        nonlocal url\n        url = "https://" + "api." + "openai.com"\n'
   100                    '    def send():\n        requests.post(url)\n'
   101                    '    return {"safe": safe, "bad": bad, "send": send}\n'
   102                    'functions = outer()\n')
   103          for branch in (
   104              'if condition:\n    functions["bad"]()\nelse:\n    functions["safe"]()\n',
   105              'match choice:\n    case 1:\n        functions["bad"]()\n'
   106              '    case _:\n        functions["safe"]()\n',
   107              'for item in items:\n    functions["safe"]()\n',
   108              'while condition:\n    functions["safe"]()\n',
   109              'try:\n    functions["safe"]()\nexcept Exception:\n    pass\n',
   110          ):
   111              with self.subTest(branch=branch):
   112                  self.assertTrue(hg4._py_hits(prefix + branch + 'functions["send"]()'))
   113  
   114      def test_request_payloads_do_not_become_destinations(self):
   115          prefix = 'host = "api." + "openai.com"\nurl = "http://127.0.0.1:11456/v1"\n'
   116          for source in (
   117              'import requests\nrequests.post(url, json={"message": host})',
   118              'import requests\nrequests.post(url, host)',
   119              'import requests\nrequests.request("POST", url, json={"url": host})',
   120              'import httpx\nclient = httpx.Client(base_url=url)\nclient.post("/v1", json={"message": host})',
   121              'from urllib.request import Request\nRequest(url, data=host)',
   122              'from openai import OpenAI\nclient = OpenAI(base_url=url)\n'
   123              'client.responses.create(input=host)',
   124              'import openai\nopenai.base_url = url\nopenai.responses.create(input=host)',
   125              'import requests\nrequests.post(url, headers={"X-Debug": host}, params={"host": host})',
   126          ):
   127              with self.subTest(source=source):
   128                  self.assertEqual(hg4._py_hits(prefix + source), [])
   129  
   130      def test_destination_and_transport_configuration_still_fail(self):
   131          prefix = 'host = "https://" + "api." + "openai.com"\nurl = "http://127.0.0.1:11456"\n'
   132          for source in (
   133              'import requests\nrequests.post(host, json={"message": url})',
   134              'import requests\nrequests.post(url, proxies={"https": host})',
   135              'import requests\nrequests.post(url, headers={"Host": host})',
   136              'import httpx\nclient = httpx.Client(base_url=url, proxy=host)\nclient.post("/v1")',
   137              'import urllib3\nclient = urllib3.ProxyManager(host)\nclient.request("POST", url)',
   138              'import urllib3\nclient = urllib3.ProxyManager(proxy_url=host)\nclient.request("POST", url)',
   139              'import aiohttp\nclient = aiohttp.ClientSession(host)\nclient.post(url)',
   140              'from openai import OpenAI\nOpenAI(base_url=host)',
   141              'import requests\nrequests.post(destination, json={"message": host})',
   142          ):
   143              with self.subTest(source=source):
   144                  self.assertTrue(hg4._py_hits(prefix + source))
   145  
   146  
   147  class HG4InterpreterAndTiming(unittest.TestCase):
   148      def setUp(self):
   149          tmp = tempfile.TemporaryDirectory()
   150          self.addCleanup(tmp.cleanup)
   151          shared = Shared(Path(tmp.name), "hg4-call-window")
   152          self.addCleanup(shared.close)
   153          self.ctx = Ctx(shared, "HG4")
   154  
   155      def config(self, arguments, program=None):
   156          config = {"ProgramArguments": arguments}
   157          if program is not None:
   158              config["Program"] = program
   159          path = self.ctx.root / "02-stack/launchd/job.plist"
   160          path.parent.mkdir(parents=True, exist_ok=True)
   161          path.write_bytes(plistlib.dumps(config))
   162          return hg4._config_part(self.ctx)[1]
   163  
   164      def test_interpreter_child_environments_must_be_proven_safe(self):
   165          body = ('import os; os.environ["ANTHROPIC_" + "API_KEY"] = "fixture"; '
   166                  'os.execv("bin/engine", ["bin/engine"])')
   167          for arguments, program in (
   168              (["/usr/bin/python3", "-c", body], None),
   169              (["/usr/bin/env", "-i", "python3.12", "-c", body], None),
   170              (["custom-name", "-c", body], "/usr/bin/python3"),
   171              (["/bin/sh", "-c", "exec python3 -c " + repr(body)], None),
   172              (["/bin/sh", "-c", "exec env -S " + shlex.quote("python3 -c " + shlex.quote(body))], None),
   173              (["/bin/sh", "-c", "exec sh -c " + shlex.quote("python3 -c " + shlex.quote(body))], None),
   174              (["/bin/sh", "-c", "eval " + shlex.quote("python3 -c " + shlex.quote(body))], None),
   175              (["/usr/bin/python3", "uninspected-wrapper.py"], None),
   176              (["/usr/bin/node", "-e", 'process.env["ANTHROPIC_" + "API_KEY"] = "fixture"'], None),
   177          ):
   178              with self.subTest(executable=arguments[0], program=program):
   179                  self.assertFalse(self.config(arguments, program))
   180  
   181      def test_direct_engine_and_existing_shell_controls_remain_safe(self):
   182          for arguments in (["bin/engine", "ops", "run", "verify"],
   183                            ["/usr/bin/env", "MODE=fixture", "bin/engine"],
   184                            ["/bin/sh", "-c", 'export PATH="$PATH"; exec bin/engine']):
   185              with self.subTest(arguments=arguments):
   186                  self.assertTrue(self.config(arguments))
   187  
   188      @staticmethod
   189      def stamp(second):
   190          return f"2026-11-20T12:00:{second:02d}+00:00"
   191  
   192      def network(self, call, child_start=5, child_end=7):
   193          log = self.ctx.root / "data/runs.jsonl"
   194          log.parent.mkdir(parents=True, exist_ok=True)
   195          log.write_text(json.dumps({"event": "model_call", "run_id": "turn", "hosts": ["codex-cli-oauth"],
   196                                     **call}) + "\n")
   197          capture = {"complete": True, "process_tree_complete": True, "dropped_samples": 0, "errors": [],
   198                     "turn_id": "turn", "started_at": self.stamp(4), "ended_at": self.stamp(8),
   199                     "child_pids": [42], "sampled_pids": [42]}
   200          child = {"child_pid": 42, "turn_id": "turn", "at": self.stamp(child_start),
   201                   "started_at": self.stamp(child_start), "ended_at": self.stamp(child_end),
   202                   "route": "codex-cli-oauth", "billing_vars_in_child_env": [],
   203                   "auth": {"method": "oauth", "authenticated": True},
   204                   "billing": {"api_key_present": False, "metered": False}}
   205          path = self.ctx.A / hg4.NETWORK
   206          path.parent.mkdir(parents=True, exist_ok=True)
   207          path.write_text("resolved: " + json.dumps(dict(zip(hg4.DENY, (["192.0.2.1"], ["192.0.2.2"]))))
   208                          + "\ncapture: " + json.dumps(capture) + "\n" + json.dumps(child) + "\n")
   209          return hg4._network_part(self.ctx)[1]
   210  
   211      def test_call_duration_excludes_preprocessing_from_the_network_window(self):
   212          self.assertTrue(self.network({"started_at": self.stamp(0), "created_at": self.stamp(7), "duration_s": 2}))
   213  
   214      def test_explicit_per_call_timestamps_override_the_job_start(self):
   215          for timing in ({"at": self.stamp(5), "ended_at": self.stamp(7)},
   216                         {"call_started_at": self.stamp(5), "call_ended_at": self.stamp(7)}):
   217              with self.subTest(timing=timing):
   218                  self.assertTrue(self.network({"started_at": self.stamp(0), **timing}))
   219  
   220      def test_duration_windows_require_complete_capture_and_child_coverage(self):
   221          call = {"started_at": self.stamp(0), "created_at": self.stamp(7), "duration_s": 2}
   222          self.assertFalse(self.network(call, child_start=6))
   223          self.assertFalse(self.network(call, child_end=6))
   224          for duration in (None, -1, True, "2", float("nan"), float("inf"), 9):
   225              with self.subTest(duration=duration):
   226                  self.assertFalse(self.network({**call, "duration_s": duration}))
   227  
   228      def test_explicit_call_intervals_are_not_shortened_to_fit(self):
   229          call = {"started_at": self.stamp(3), "ended_at": self.stamp(7), "duration_s": 2}
   230          self.assertFalse(self.network(call))
   231          call = {"started_at": self.stamp(0), "call_started_at": self.stamp(3),
   232                  "call_ended_at": self.stamp(7), "duration_s": 2}
   233          self.assertFalse(self.network(call))
   234  
   235  
   236  if __name__ == "__main__":
   237      unittest.main()

 succeeded in 104ms:
     1  """HG4 regression probes use static source and disposable receipts only."""
     2  import importlib.util
     3  import json
     4  import plistlib
     5  import sys
     6  import tempfile
     7  import unittest
     8  from pathlib import Path
     9  
    10  ENGINE = Path(__file__).resolve().parents[3]
    11  sys.path.insert(0, str(ENGINE / "03-pipelines"))
    12  from verify.ctx import Ctx, Shared
    13  
    14  spec = importlib.util.spec_from_file_location("hg4_bound_sinks", ENGINE / "08-audit/checks/HG4.py")
    15  hg4 = importlib.util.module_from_spec(spec)
    16  spec.loader.exec_module(hg4)
    17  
    18  
    19  class HG4BoundSinks(unittest.TestCase):
    20      def setUp(self):
    21          tmp = tempfile.TemporaryDirectory()
    22          self.addCleanup(tmp.cleanup)
    23          self.root = Path(tmp.name)
    24          shared = Shared(self.root, "verifier-fixture", acceptance="acceptance-02")
    25          self.addCleanup(shared.close)
    26          self.ctx = Ctx(shared, "HG4")
    27          self.capture = {"complete": True, "process_tree_complete": True, "dropped_samples": 0, "errors": [],
    28                          "started_at": "2026-11-20T12:00:00+00:00", "ended_at": "2026-11-20T12:00:10+00:00",
    29                          "turn_id": "current-turn", "child_pids": [42], "sampled_pids": [42]}
    30          self.child = {"child_pid": 42, "at": "2026-11-20T12:00:01+00:00", "turn_id": "current-turn",
    31                        "billing_vars_in_child_env": [], "route": "claude-cli-oauth",
    32                        "auth": {"method": "oauth", "authenticated": True},
    33                        "billing": {"api_key_present": False, "metered": False}}
    34          self.call = {"event": "model_call", "run_id": "current-turn", "hosts": ["claude-cli-oauth"],
    35                       "started_at": "2026-11-20T12:00:01+00:00", "created_at": "2026-11-20T12:00:02+00:00",
    36                       "env_report": {"billed_keys_present": False}}
    37          self.calls = [self.call]
    38  
    39      def write(self, rel, text):
    40          path = self.root / rel
    41          path.parent.mkdir(parents=True, exist_ok=True)
    42          path.write_text(text)
    43          return path
    44  
    45      def network(self, peer="127.0.0.1:11455", extra=""):
    46          self.write("data/runs.jsonl", "".join(json.dumps(c) + "\n" for c in self.calls))
    47          self.write(self.ctx.rel(self.ctx.A / hg4.NETWORK),
    48                     "resolved: " + json.dumps(dict(zip(hg4.DENY, (["192.0.2.1"], ["192.0.2.2"]))))
    49                     + "\ncapture: " + json.dumps(self.capture) + "\n" + json.dumps(self.child)
    50                     + f"\n  claude[42] 127.0.0.1:1234->{peer} (ESTABLISHED)\n" + extra)
    51          return hg4._network_part(self.ctx)[1]
    52  
    53      def config(self, script):
    54          self.write("02-stack/launchd/job.plist", plistlib.dumps({
    55              "ProgramArguments": ["/bin/sh", "-c", script]}).decode())
    56          return hg4._config_part(self.ctx)[1]
    57  
    58      def test_bound_loopback_subscription_control(self):
    59          self.assertTrue(self.network())
    60          self.assertTrue(self.network("192.0.2.1:443"))
    61  
    62      def test_loopback_does_not_hide_billing_or_authentication(self):
    63          for update in ({"billing": {"api_key_present": False, "metered": True}},
    64                         {"billing": {"api_key_present": True, "metered": False}},
    65                         {"billing": {}}, {"auth": {}},
    66                         {"auth": {"method": "oauth", "authenticated": False}},
    67                         {"route": "unapproved.example"}, {"route": None}):
    68              with self.subTest(fields=sorted(update)):
    69                  saved = dict(self.child)
    70                  self.child.update(update)
    71                  self.assertFalse(self.network())
    72                  self.child = saved
    73  
    74      def test_child_without_connections_still_needs_policy_evidence(self):
    75          self.capture["child_pids"].append(43)
    76          self.capture["sampled_pids"].append(43)
    77          other = {**self.child, "child_pid": 43, "billing": {"api_key_present": False, "metered": True}}
    78          self.assertFalse(self.network(extra=json.dumps(other) + "\n"))
    79  
    80      def test_approved_deepseek_metering_is_not_banned(self):
    81          self.child.update(route="api.deepseek.com", auth={"method": "api_key", "authenticated": True},
    82                            billing={"api_key_present": True, "metered": True})
    83          self.call["hosts"] = ["api.deepseek.com"]
    84          self.assertTrue(self.network("192.0.2.3:443"))
    85          self.assertFalse(self.network("192.0.2.1:443"))
    86  
    87      def test_self_consistent_unrelated_old_receipt_is_rejected(self):
    88          self.capture.update(started_at="2020-01-01T12:00:00+00:00", ended_at="2020-01-01T12:00:10+00:00",
    89                              turn_id="unrelated-turn")
    90          self.child.update(at="2020-01-01T12:00:01+00:00", turn_id="unrelated-turn")
    91          self.assertFalse(self.network())
    92  
    93      def test_matching_turn_cannot_reuse_an_old_window(self):
    94          self.capture.update(started_at="2020-01-01T12:00:00+00:00", ended_at="2020-01-01T12:00:10+00:00")
    95          self.child["at"] = "2020-01-01T12:00:01+00:00"
    96          self.assertFalse(self.network())
    97  
    98      def test_current_window_cannot_reuse_an_unrelated_turn(self):
    99          self.capture["turn_id"] = self.child["turn_id"] = "unrelated-turn"
   100          self.assertFalse(self.network())
   101  
   102      def test_missing_or_invalid_call_identity_and_times_fail(self):
   103          for field, value in (("run_id", None), ("started_at", "2020-01-01T12:00:01+00:00"),
   104                               ("created_at", "2026-11-20T12:00:11+00:00"), ("created_at", "invalid")):
   105              with self.subTest(field=field):
   106                  saved = dict(self.call)
   107                  self.call[field] = value
   108                  self.assertFalse(self.network())
   109                  self.call.clear()
   110                  self.call.update(saved)
   111          self.call.pop("started_at")
   112          self.call.pop("created_at")
   113          self.assertFalse(self.network())
   114  
   115      def test_every_logged_call_needs_capture_coverage(self):
   116          self.calls.append({**self.call, "run_id": "uncovered-turn"})
   117          self.assertFalse(self.network())
   118  
   119      def test_multiple_receipts_can_cover_the_expected_turns(self):
   120          self.assertTrue(self.network())
   121          first = self.ctx.A / hg4.NETWORK
   122          self.write(self.ctx.rel(first.with_name("another-turn.txt")), first.read_text().replace("current-turn", "second-turn"))
   123          self.calls.append({**self.call, "run_id": "second-turn"})
   124          self.assertTrue(self.network())
   125  
   126      def test_receipts_outside_the_selected_directory_do_not_cover_calls(self):
   127          self.assertTrue(self.network())
   128          first = self.ctx.A / hg4.NETWORK
   129          self.write("08-audit/acceptance-01/" + hg4.NETWORK, first.read_text().replace("current-turn", "second-turn"))
   130          self.calls.append({**self.call, "run_id": "second-turn"})
   131          self.assertFalse(self.network())
   132  
   133      def test_rehearsal_calls_also_need_coverage(self):
   134          self.write("data/_rehearsal/runs.jsonl", json.dumps({**self.call, "run_id": "uncovered-turn"}))
   135          self.assertFalse(self.network())
   136  
   137      def test_matching_receipt_cannot_substitute_another_route(self):
   138          self.call["hosts"] = ["codex-cli-oauth"]
   139          self.assertFalse(self.network())
   140  
   141      def test_empty_or_malformed_call_logs_do_not_bind_receipts(self):
   142          self.calls = []
   143          self.assertFalse(self.network())
   144          self.calls = [self.call]
   145          self.write("data/_rehearsal/runs.jsonl", "not json\n")
   146          self.assertFalse(self.network())
   147  
   148      def test_computed_env_assignments_fail_closed(self):
   149          for argument in ('"$assignment"', '"${assignment}"', '$assignment', '"${name}=fixture"'):
   150              with self.subTest(argument=argument):
   151                  script = ('name=OPENAI_; name=${name}API_KEY; assignment=${name}=fixture; '
   152                            'exec /usr/bin/env ' + argument + ' bin/engine')
   153                  self.assertFalse(self.config(script))
   154  
   155      def test_computed_env_values_cannot_split_into_extra_assignments(self):
   156          self.assertFalse(self.config('exec env SAFE=$runtime bin/engine'))
   157  
   158      def test_literal_env_and_safe_export_controls(self):
   159          for script in ('export PATH="$PATH"; exec bin/engine', 'exec env MODE=fixture bin/engine'):
   160              with self.subTest(script=script):
   161                  self.assertTrue(self.config(script))
   162  
   163      def test_for_loop_url_fragments_reach_request_sinks(self):
   164          for vendor in ("openai", "anthropic"):
   165              for sink in ('requests.post(url)', 'import requests\nrequests.post(url)'):
   166                  source = ('url = ""\nfor fragment in ("https://", "api.", "' + vendor + '.com/v1"):\n'
   167                            '    url += fragment\n' + sink)
   168                  self.assertTrue(hg4._py_hits(source))
   169  
   170      def test_while_loop_effects_reach_request_sinks(self):
   171          self.assertTrue(hg4._py_hits('import requests\nurl = "https://"\n'
   172                                      'while condition:\n    url += fragment\nrequests.post(url)'))
   173  
   174      def test_unknown_destinations_are_rejected_at_request_sinks(self):
   175          for source in ('import requests\nrequests.post(destination)',
   176                         'import requests\nrequests.request("POST", url=destination)',
   177                         'import requests\nrequests.post(**runtime)',
   178                         'import httpx\nclient = httpx.Client(base_url=runtime)\nclient.post("/v1")'):
   179              with self.subTest(source=source):
   180                  self.assertTrue(hg4._py_hits(source))
   181  
   182      def test_stable_loopback_control_and_inert_loop_are_allowed(self):
   183          self.assertEqual(hg4._py_hits('import requests\nurl = "http://127.0.0.1:11456"\n'
   184                                       'for part in fragments:\n    url = "http://127.0.0.1:11456"\n'
   185                                       'requests.post(url)'), [])
   186          self.assertEqual(hg4._py_hits('url = ""\nfor part in fragments:\n    url += part'), [])
   187  
   188      def test_sdk_literal_keyword_mappings_and_factory_forwarding(self):
   189          for source in (
   190              'from openai import OpenAI\nOpenAI(**{"base_url": "http://127.0.0.1:11456/v1"})',
   191              'from openai import OpenAI\noptions = {"base_url": "http://127.0.0.1:11456/v1"}\nOpenAI(**options)',
   192              'from openai import OpenAI\ndef factory(**options):\n    return OpenAI(**options)\n'
   193              'factory(**{"base_url": "http://127.0.0.1:11456/v1"})',
   194              'from openai import OpenAI\ndef factory(options):\n    return OpenAI(**options)\n'
   195              'factory({"base_url": "http://127.0.0.1:11456/v1"})',
   196              'from openai import OpenAI\ndef factory():\n'
   197              '    return OpenAI(**{"base_url": "http://127.0.0.1:11456/v1"})\nfactory()',
   198              'from openai import OpenAI\nclient = OpenAI(**{"base_url": "http://127.0.0.1:11456/v1"})\n'
   199              'client.chat.completions.create(model=runtime, messages=payload)',
   200              'from openai import OpenAI\nclient = OpenAI(**{"base_url": "http://127.0.0.1:11456/v1"})\n'
   201              'client.chat.completions.create(**runtime)',
   202          ):
   203              with self.subTest(source=source):
   204                  self.assertEqual(hg4._py_hits(source), [])
   205  
   206      def test_unpacked_request_destination_is_checked(self):
   207          self.assertEqual(hg4._py_hits('import requests\nrequests.post(**{"url": "http://127.0.0.1:11456"})'), [])
   208          self.assertTrue(hg4._py_hits('import requests\nrequests.post(**{"url": "https://" + "api." + "openai.com"})'))
   209  
   210      def test_sdk_unknown_mapping_and_mutated_mapping_are_rejected(self):
   211          for expression in ('OpenAI(**runtime)',
   212                             'OpenAI(base_url="http://127.0.0.1:11456", **runtime)',
   213                             'options = {"base_url": "http://127.0.0.1:11456"}\n'
   214                             'alias = options\nalias["base_url"] = runtime\nOpenAI(**options)',
   215                             'options = {"base_url": "http://127.0.0.1:11456"}\n'
   216                             'options.update({"base_url": "https://" + "api." + "openai.com"})\nOpenAI(**options)',
   217                             'options = {"base_url": "http://127.0.0.1:11456"}\n'
   218                             'if condition:\n    options["base_url"] = "https://" + "api." + "openai.com"\n'
   219                             'else:\n    options["base_url"] = "http://127.0.0.1:11456"\nOpenAI(**options)'):
   220              with self.subTest(expression=expression):
   221                  self.assertTrue(hg4._py_hits('from openai import OpenAI\n' + expression))
   222  
   223  
   224  if __name__ == "__main__":
   225      unittest.main()

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 08-audit/gate-tests/fixes/test_hg4_findings.py' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 08-audit/gate-tests/fixes/test_hg4_review_regressions.py' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 08-audit/gate-tests/fixes/test_hg4_run_binding_and_sinks.py' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 08-audit/gate-tests/fixes/test_hg4_scope_payload_interpreters_timing.py' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 92ms:
     1  """HG4 findings exercised through static scans and inert temporary evidence."""
     2  import importlib.util
     3  import plistlib
     4  import unittest
     5  from pathlib import Path
     6  from unittest.mock import patch
     7  
     8  spec = importlib.util.spec_from_file_location("hg4_finding_support", Path(__file__).with_name("test_hg4_acceptance.py"))
     9  support = importlib.util.module_from_spec(spec)
    10  spec.loader.exec_module(support)
    11  hg4 = support.hg4
    12  
    13  
    14  class HG4Findings(unittest.TestCase):
    15      write = support.HG4Acceptance.write
    16      receipt = support.HG4Acceptance.receipt
    17      check = support.HG4Acceptance.check
    18  
    19      def setUp(self):
    20          support.HG4Acceptance.setUp(self)
    21          self.capture["turn_id"] = "turn-fixture"
    22          self.child.update(at="2026-11-20T12:00:01+00:00", turn_id="turn-fixture")
    23          self.receipt()
    24  
    25      def test_resolved_url_fragments_are_checked_at_request_sinks(self):
    26          for module in ("openai", "anthropic"):
    27              for sink in ('requests.post(url)', 'client = httpx.Client(base_url=url)\nclient.post("/v1")'):
    28                  source = ('scheme = "https://"\nhost = "api." + "' + module + '.com"\n'
    29                            'url = scheme + host\n' + sink)
    30                  with self.subTest(module=module, sink=sink):
    31                      self.assertTrue(hg4._py_hits(source))
    32  
    33      def test_url_interpolation_and_incremental_concatenation_keep_provenance(self):
    34          prefix = 'scheme = "https://"\nsub = "api"\nvendor = "openai"\n'
    35          for expression in ('url = f"{scheme}{sub}.{vendor}.com/v1"',
    36                             'url = scheme + sub\nurl += "."\nurl += vendor\nurl += ".com/v1"'):
    37              with self.subTest(expression=expression):
    38                  self.assertTrue(hg4._py_hits(prefix + expression + '\nrequests.post(url)'))
    39  
    40      def test_mapped_peers_and_resolutions_need_subscription_evidence(self):
    41          self.child.pop("auth")
    42          for resolution, peer in (("192.0.2.1", "[::ffff:192.0.2.1]:443"),
    43                                   ("::ffff:c000:201", "192.0.2.1:443")):
    44              with self.subTest(resolution=resolution, peer=peer):
    45                  self.resolved["api.anthropic.com"] = [resolution]
    46                  self.peer = peer
    47                  self.receipt()
    48                  self.assertFalse(hg4._network_part(self.ctx)[1])
    49  
    50      def test_authenticated_mapped_subscription_peer_is_allowed(self):
    51          self.peer = "[::ffff:192.0.2.1]:443"
    52          self.receipt()
    53          self.assertTrue(hg4._network_part(self.ctx)[1])
    54  
    55      def test_env_wrapped_launchd_shell_assignments_are_checked(self):
    56          for prefix in (("/usr/bin/env",), ("/usr/bin/env", "-i"),
    57                         ("/usr/bin/env", "--", "/usr/bin/env")):
    58              with self.subTest(prefix=prefix):
    59                  data = {"ProgramArguments": [*prefix, "/bin/sh", "-c",
    60                          "export " + hg4.BILLED_KEYS[0] + "=fixture; exec bin/engine"]}
    61                  self.write("02-stack/launchd/job.plist", plistlib.dumps(data).decode())
    62                  self.assertFalse(hg4._config_part(self.ctx)[1])
    63  
    64      def test_env_wrapped_clean_launchd_shell_is_allowed(self):
    65          data = {"ProgramArguments": ["/usr/bin/env", "-i", "PATH=/usr/bin", "/bin/sh", "-c", "exec bin/engine"]}
    66          self.write("02-stack/launchd/job.plist", plistlib.dumps(data).decode())
    67          self.assertTrue(hg4._config_part(self.ctx)[1])
    68  
    69      def test_javascript_sdk_default_and_unknown_endpoints_are_rejected(self):
    70          for suffix in ("js", "mjs", "ts"):
    71              for constructor in ("OpenAI", "Anthropic", "AsyncOpenAI", "AsyncAnthropic"):
    72                  for options in ("[masked:38]",
    73                                  "baseURL: process.env.ENDPOINT, [masked:18]",
    74                                  'baseURL: "https://unapproved.example/v1", [masked:18]'):
    75                      with self.subTest(suffix=suffix, constructor=constructor, options=options):
    76                          source = self.write("bin/client." + suffix, "new " + constructor + "({" + options + "});")
    77                          result = self.check()
    78                          source.unlink()
    79                          code = next(p for p in result["parts"] if p["name"].startswith("no engine code"))
    80                          self.assertFalse(code["ok"])
    81  
    82      def test_javascript_sdk_import_alias_cannot_hide_default_endpoint(self):
    83          for source in ('import Client from "openai"; new Client({[masked:21]',
    84                         'import {OpenAI as Client} from "openai"; new Client({[masked:21]',
    85                         'const Client = require("@anthropic-ai/sdk"); new Client({[masked:21]',
    86                         'const {OpenAI: Client} = require("openai"); new Client({[masked:21]',
    87                         'import OpenAI from "openai"; const Client = OpenAI; new Client({[masked:21]',
    88                         'import * as sdk from "openai"; new sdk.OpenAI({[masked:21]'):
    89              with self.subTest(source=source):
    90                  self.write("bin/client.js", source)
    91                  code = next(p for p in self.check()["parts"] if p["name"].startswith("no engine code"))
    92                  self.assertFalse(code["ok"])
    93  
    94      def test_javascript_sdk_loopback_endpoint_is_allowed(self):
    95          self.write("bin/client.js", 'import OpenAI from "openai"; '
    96                     'new OpenAI({[masked:19] baseURL: "http://127.0.0.1:11456/v1"});')
    97          self.assertTrue(self.check()["passed"])
    98  
    99      def test_javascript_dynamic_options_cannot_override_a_safe_literal(self):
   100          for options in ('baseURL: "http://127.0.0.1:11456", ...runtime',
   101                          'baseURL: "http://127.0.0.1:11456", [property]: endpoint',
   102                          'baseURL: "http://127.0.0.1:11456", baseURL: endpoint'):
   103              with self.subTest(options=options):
   104                  self.write("bin/client.js", 'new OpenAI({' + options + '});')
   105                  code = next(p for p in self.check()["parts"] if p["name"].startswith("no engine code"))
   106                  self.assertFalse(code["ok"])
   107  
   108      def test_planted_network_test_exercises_production_validator(self):
   109          for accepted in (True, False):
   110              with self.subTest(accepted=accepted), patch.object(hg4, "_network_part", return_value=("disabled", accepted, "")):
   111                  result = self.check()
   112              planted = next(p for p in result["parts"] if p["name"].startswith("planted:"))
   113              self.assertFalse(planted["ok"])
   114              self.assertFalse(result["passed"])
   115  
   116  
   117  if __name__ == "__main__":
   118      unittest.main()

 succeeded in 102ms:
     1  """HG4 regression probes use static source and disposable receipts only."""
     2  import importlib.util
     3  import json
     4  import plistlib
     5  import sys
     6  import tempfile
     7  import unittest
     8  from pathlib import Path
     9  
    10  ENGINE = Path(__file__).resolve().parents[3]
    11  sys.path.insert(0, str(ENGINE / "03-pipelines"))
    12  from verify.ctx import Ctx, Shared
    13  
    14  spec = importlib.util.spec_from_file_location("hg4_bound_sinks", ENGINE / "08-audit/checks/HG4.py")
    15  hg4 = importlib.util.module_from_spec(spec)
    16  spec.loader.exec_module(hg4)
    17  
    18  
    19  class HG4BoundSinks(unittest.TestCase):
    20      def setUp(self):
    21          tmp = tempfile.TemporaryDirectory()
    22          self.addCleanup(tmp.cleanup)
    23          self.root = Path(tmp.name)
    24          shared = Shared(self.root, "verifier-fixture", acceptance="acceptance-02")
    25          self.addCleanup(shared.close)
    26          self.ctx = Ctx(shared, "HG4")
    27          self.capture = {"complete": True, "process_tree_complete": True, "dropped_samples": 0, "errors": [],
    28                          "started_at": "2026-11-20T12:00:00+00:00", "ended_at": "2026-11-20T12:00:10+00:00",
    29                          "turn_id": "current-turn", "child_pids": [42], "sampled_pids": [42]}
    30          self.child = {"child_pid": 42, "at": "2026-11-20T12:00:01+00:00", "turn_id": "current-turn",
    31                        "billing_vars_in_child_env": [], "route": "claude-cli-oauth",
    32                        "auth": {"method": "oauth", "authenticated": True},
    33                        "billing": {"api_key_present": False, "metered": False}}
    34          self.call = {"event": "model_call", "run_id": "current-turn", "hosts": ["claude-cli-oauth"],
    35                       "started_at": "2026-11-20T12:00:01+00:00", "created_at": "2026-11-20T12:00:02+00:00",
    36                       "env_report": {"billed_keys_present": False}}
    37          self.calls = [self.call]
    38  
    39      def write(self, rel, text):
    40          path = self.root / rel
    41          path.parent.mkdir(parents=True, exist_ok=True)
    42          path.write_text(text)
    43          return path
    44  
    45      def network(self, peer="127.0.0.1:11455", extra=""):
    46          self.write("data/runs.jsonl", "".join(json.dumps(c) + "\n" for c in self.calls))
    47          self.write(self.ctx.rel(self.ctx.A / hg4.NETWORK),
    48                     "resolved: " + json.dumps(dict(zip(hg4.DENY, (["192.0.2.1"], ["192.0.2.2"]))))
    49                     + "\ncapture: " + json.dumps(self.capture) + "\n" + json.dumps(self.child)
    50                     + f"\n  claude[42] 127.0.0.1:1234->{peer} (ESTABLISHED)\n" + extra)
    51          return hg4._network_part(self.ctx)[1]
    52  
    53      def config(self, script):
    54          self.write("02-stack/launchd/job.plist", plistlib.dumps({
    55              "ProgramArguments": ["/bin/sh", "-c", script]}).decode())
    56          return hg4._config_part(self.ctx)[1]
    57  
    58      def test_bound_loopback_subscription_control(self):
    59          self.assertTrue(self.network())
    60          self.assertTrue(self.network("192.0.2.1:443"))
    61  
    62      def test_loopback_does_not_hide_billing_or_authentication(self):
    63          for update in ({"billing": {"api_key_present": False, "metered": True}},
    64                         {"billing": {"api_key_present": True, "metered": False}},
    65                         {"billing": {}}, {"auth": {}},
    66                         {"auth": {"method": "oauth", "authenticated": False}},
    67                         {"route": "unapproved.example"}, {"route": None}):
    68              with self.subTest(fields=sorted(update)):
    69                  saved = dict(self.child)
    70                  self.child.update(update)
    71                  self.assertFalse(self.network())
    72                  self.child = saved
    73  
    74      def test_child_without_connections_still_needs_policy_evidence(self):
    75          self.capture["child_pids"].append(43)
    76          self.capture["sampled_pids"].append(43)
    77          other = {**self.child, "child_pid": 43, "billing": {"api_key_present": False, "metered": True}}
    78          self.assertFalse(self.network(extra=json.dumps(other) + "\n"))
    79  
    80      def test_approved_deepseek_metering_is_not_banned(self):
    81          self.child.update(route="api.deepseek.com", auth={"method": "api_key", "authenticated": True},
    82                            billing={"api_key_present": True, "metered": True})
    83          self.call["hosts"] = ["api.deepseek.com"]
    84          self.assertTrue(self.network("192.0.2.3:443"))
    85          self.assertFalse(self.network("192.0.2.1:443"))
    86  
    87      def test_self_consistent_unrelated_old_receipt_is_rejected(self):
    88          self.capture.update(started_at="2020-01-01T12:00:00+00:00", ended_at="2020-01-01T12:00:10+00:00",
    89                              turn_id="unrelated-turn")
    90          self.child.update(at="2020-01-01T12:00:01+00:00", turn_id="unrelated-turn")
    91          self.assertFalse(self.network())
    92  
    93      def test_matching_turn_cannot_reuse_an_old_window(self):
    94          self.capture.update(started_at="2020-01-01T12:00:00+00:00", ended_at="2020-01-01T12:00:10+00:00")
    95          self.child["at"] = "2020-01-01T12:00:01+00:00"
    96          self.assertFalse(self.network())
    97  
    98      def test_current_window_cannot_reuse_an_unrelated_turn(self):
    99          self.capture["turn_id"] = self.child["turn_id"] = "unrelated-turn"
   100          self.assertFalse(self.network())
   101  
   102      def test_missing_or_invalid_call_identity_and_times_fail(self):
   103          for field, value in (("run_id", None), ("started_at", "2020-01-01T12:00:01+00:00"),
   104                               ("created_at", "2026-11-20T12:00:11+00:00"), ("created_at", "invalid")):
   105              with self.subTest(field=field):
   106                  saved = dict(self.call)
   107                  self.call[field] = value
   108                  self.assertFalse(self.network())
   109                  self.call.clear()
   110                  self.call.update(saved)
   111          self.call.pop("started_at")
   112          self.call.pop("created_at")
   113          self.assertFalse(self.network())
   114  
   115      def test_every_logged_call_needs_capture_coverage(self):
   116          self.calls.append({**self.call, "run_id": "uncovered-turn"})
   117          self.assertFalse(self.network())
   118  
   119      def test_multiple_receipts_can_cover_the_expected_turns(self):
   120          self.assertTrue(self.network())
   121          first = self.ctx.A / hg4.NETWORK
   122          self.write(self.ctx.rel(first.with_name("another-turn.txt")), first.read_text().replace("current-turn", "second-turn"))
   123          self.calls.append({**self.call, "run_id": "second-turn"})
   124          self.assertTrue(self.network())
   125  
   126      def test_receipts_outside_the_selected_directory_do_not_cover_calls(self):
   127          self.assertTrue(self.network())
   128          first = self.ctx.A / hg4.NETWORK
   129          self.write("08-audit/acceptance-01/" + hg4.NETWORK, first.read_text().replace("current-turn", "second-turn"))
   130          self.calls.append({**self.call, "run_id": "second-turn"})
   131          self.assertFalse(self.network())
   132  
   133      def test_rehearsal_calls_also_need_coverage(self):
   134          self.write("data/_rehearsal/runs.jsonl", json.dumps({**self.call, "run_id": "uncovered-turn"}))
   135          self.assertFalse(self.network())
   136  
   137      def test_matching_receipt_cannot_substitute_another_route(self):
   138          self.call["hosts"] = ["codex-cli-oauth"]
   139          self.assertFalse(self.network())
   140  
   141      def test_empty_or_malformed_call_logs_do_not_bind_receipts(self):
   142          self.calls = []
   143          self.assertFalse(self.network())
   144          self.calls = [self.call]
   145          self.write("data/_rehearsal/runs.jsonl", "not json\n")
   146          self.assertFalse(self.network())
   147  
   148      def test_computed_env_assignments_fail_closed(self):
   149          for argument in ('"$assignment"', '"${assignment}"', '$assignment', '"${name}=fixture"'):
   150              with self.subTest(argument=argument):
   151                  script = ('name=OPENAI_; name=${name}API_KEY; assignment=${name}=fixture; '
   152                            'exec /usr/bin/env ' + argument + ' bin/engine')
   153                  self.assertFalse(self.config(script))
   154  
   155      def test_computed_env_values_cannot_split_into_extra_assignments(self):
   156          self.assertFalse(self.config('exec env SAFE=$runtime bin/engine'))
   157  
   158      def test_literal_env_and_safe_export_controls(self):
   159          for script in ('export PATH="$PATH"; exec bin/engine', 'exec env MODE=fixture bin/engine'):
   160              with self.subTest(script=script):
   161                  self.assertTrue(self.config(script))
   162  
   163      def test_for_loop_url_fragments_reach_request_sinks(self):
   164          for vendor in ("openai", "anthropic"):
   165              for sink in ('requests.post(url)', 'import requests\nrequests.post(url)'):
   166                  source = ('url = ""\nfor fragment in ("https://", "api.", "' + vendor + '.com/v1"):\n'
   167                            '    url += fragment\n' + sink)
   168                  self.assertTrue(hg4._py_hits(source))
   169  
   170      def test_while_loop_effects_reach_request_sinks(self):
   171          self.assertTrue(hg4._py_hits('import requests\nurl = "https://"\n'
   172                                      'while condition:\n    url += fragment\nrequests.post(url)'))
   173  
   174      def test_unknown_destinations_are_rejected_at_request_sinks(self):
   175          for source in ('import requests\nrequests.post(destination)',
   176                         'import requests\nrequests.request("POST", url=destination)',
   177                         'import requests\nrequests.post(**runtime)',
   178                         'import httpx\nclient = httpx.Client(base_url=runtime)\nclient.post("/v1")'):
   179              with self.subTest(source=source):
   180                  self.assertTrue(hg4._py_hits(source))
   181  
   182      def test_stable_loopback_control_and_inert_loop_are_allowed(self):
   183          self.assertEqual(hg4._py_hits('import requests\nurl = "http://127.0.0.1:11456"\n'
   184                                       'for part in fragments:\n    url = "http://127.0.0.1:11456"\n'
   185                                       'requests.post(url)'), [])
   186          self.assertEqual(hg4._py_hits('url = ""\nfor part in fragments:\n    url += part'), [])
   187  
   188      def test_sdk_literal_keyword_mappings_and_factory_forwarding(self):
   189          for source in (
   190              'from openai import OpenAI\nOpenAI(**{"base_url": "http://127.0.0.1:11456/v1"})',
   191              'from openai import OpenAI\noptions = {"base_url": "http://127.0.0.1:11456/v1"}\nOpenAI(**options)',
   192              'from openai import OpenAI\ndef factory(**options):\n    return OpenAI(**options)\n'
   193              'factory(**{"base_url": "http://127.0.0.1:11456/v1"})',
   194              'from openai import OpenAI\ndef factory(options):\n    return OpenAI(**options)\n'
   195              'factory({"base_url": "http://127.0.0.1:11456/v1"})',
   196              'from openai import OpenAI\ndef factory():\n'
   197              '    return OpenAI(**{"base_url": "http://127.0.0.1:11456/v1"})\nfactory()',
   198              'from openai import OpenAI\nclient = OpenAI(**{"base_url": "http://127.0.0.1:11456/v1"})\n'
   199              'client.chat.completions.create(model=runtime, messages=payload)',
   200              'from openai import OpenAI\nclient = OpenAI(**{"base_url": "http://127.0.0.1:11456/v1"})\n'
   201              'client.chat.completions.create(**runtime)',
   202          ):
   203              with self.subTest(source=source):
   204                  self.assertEqual(hg4._py_hits(source), [])
   205  
   206      def test_unpacked_request_destination_is_checked(self):
   207          self.assertEqual(hg4._py_hits('import requests\nrequests.post(**{"url": "http://127.0.0.1:11456"})'), [])
   208          self.assertTrue(hg4._py_hits('import requests\nrequests.post(**{"url": "https://" + "api." + "openai.com"})'))
   209  
   210      def test_sdk_unknown_mapping_and_mutated_mapping_are_rejected(self):
   211          for expression in ('OpenAI(**runtime)',
   212                             'OpenAI(base_url="http://127.0.0.1:11456", **runtime)',
   213                             'options = {"base_url": "http://127.0.0.1:11456"}\n'
   214                             'alias = options\nalias["base_url"] = runtime\nOpenAI(**options)',
   215                             'options = {"base_url": "http://127.0.0.1:11456"}\n'
   216                             'options.update({"base_url": "https://" + "api." + "openai.com"})\nOpenAI(**options)',
   217                             'options = {"base_url": "http://127.0.0.1:11456"}\n'
   218                             'if condition:\n    options["base_url"] = "https://" + "api." + "openai.com"\n'
   219                             'else:\n    options["base_url"] = "http://127.0.0.1:11456"\nOpenAI(**options)'):
   220              with self.subTest(expression=expression):
   221                  self.assertTrue(hg4._py_hits('from openai import OpenAI\n' + expression))
   222  
   223  
   224  if __name__ == "__main__":
   225      unittest.main()

 succeeded in 112ms:
     1  """HG4 review regressions: static source and temporary receipt/configuration sinks."""
     2  import importlib.util
     3  import plistlib
     4  import unittest
     5  from pathlib import Path
     6  
     7  spec = importlib.util.spec_from_file_location("hg4_previous_tests", Path(__file__).with_name("test_hg4_acceptance.py"))
     8  previous = importlib.util.module_from_spec(spec)
     9  spec.loader.exec_module(previous)
    10  hg4 = previous.hg4
    11  
    12  
    13  class HG4ReviewRegressions(previous.HG4Acceptance):
    14      def setUp(self):
    15          super().setUp()
    16          self.capture["turn_id"] = "turn-fixture"
    17          self.child.update(at="2026-11-20T12:00:01+00:00", turn_id="turn-fixture")
    18          self.receipt()
    19  
    20      def test_taint_is_local_to_each_function_and_assignment(self):
    21          policy = 'HOST_DENY = ("api.openai.com",)\n'
    22          safe = ('def policy_check():\n    for host in HOST_DENY:\n        print(host)\n'
    23                  'def request():\n    host = "http://127.0.0.1:11456"\n    requests.post(host)\n')
    24          self.assertEqual(hg4._py_hits(policy + safe), [])
    25          self.assertEqual(hg4._py_hits(policy + 'host = HOST_DENY[0]\nhost = "http://127.0.0.1:11456"\nrequests.post(host)'), [])
    26          self.assertTrue(hg4._py_hits(policy + 'def request():\n    host = HOST_DENY[0]\n    requests.post(host)'))
    27  
    28      def test_parameters_and_comprehension_targets_do_not_leak_taint(self):
    29          source = ('HOST_DENY = ("api.openai.com",)\nhost = HOST_DENY[0]\n'
    30                    'def count(host):\n    statistics.get(host, 0)\n'
    31                    'hosts = [host for host in HOST_DENY]\n'
    32                    'host = "http://127.0.0.1:11456"\nrequests.post(host)')
    33          self.assertEqual(hg4._py_hits(source), [])
    34          self.assertEqual(hg4._py_hits('HOST_DENY = ("api.openai.com",)\nhost = HOST_DENY[0]\n'
    35                                      'def forward(host):\n    requests.post(host)'), [])
    36  
    37      def test_sdk_import_and_assignment_aliases_are_resolved(self):
    38          for source in ('from openai import OpenAI as Client\nclient = Client()',
    39                         'import openai as sdk\nClient = sdk.OpenAI\nclient = Client()',
    40                         'from anthropic import AsyncAnthropic as Client\nclient = Client()'):
    41              with self.subTest(source=source):
    42                  self.assertTrue(hg4._py_hits(source))
    43  
    44      def test_sdk_requires_a_proven_allowed_effective_endpoint(self):
    45          for endpoint in ('None', '""', 'endpoint', 'os.getenv("OPENAI_BASE_URL")',
    46                           '"https://unapproved.example/v1"'):
    47              with self.subTest(endpoint=endpoint):
    48                  self.assertTrue(hg4._py_hits('from openai import OpenAI\nOpenAI(base_url=' + endpoint + ')'))
    49          self.assertEqual(hg4._py_hits('from openai import OpenAI as Client\n'
    50                                      'endpoint = "http://127.0.0.1:11456/v1"\nClient(base_url=endpoint)'), [])
    51  
    52      def test_configured_network_clients_propagate_destinations_and_aliases(self):
    53          for source in ('client = httpx.Client(base_url="https://" + HOST_DENY[0])\nclient.post("/v1")',
    54                         'import httpx as net\nwith net.Client(base_url="https://" + HOST_DENY[0]) as client:\n    client.post("/v1")',
    55                         'client = httpx.Client()\nclient.base_url = "https://" + HOST_DENY[0]\nclient.post("/v1")',
    56                         'client = httpx.Client(base_url="https://" + HOST_DENY[0])\nalias = client\nsend = alias.post\nsend("/v1")'):
    57              with self.subTest(source=source):
    58                  self.assertTrue(hg4._py_hits('HOST_DENY = ("api.openai.com",)\n' + source))
    59          self.assertEqual(hg4._py_hits('import httpx\nclient = httpx.Client(base_url="http://127.0.0.1:11456")\nclient.post("/v1")'), [])
    60  
    61      def test_clients_stored_on_objects_and_mutated_through_aliases_are_traced(self):
    62          for source in ('def send(self):\n    self.client = httpx.Client()\n'
    63                         '    self.client.base_url = "https://" + HOST_DENY[0]\n    self.client.post("/v1")',
    64                         'client = httpx.Client()\nalias = client\n'
    65                         'client.base_url = "https://" + HOST_DENY[0]\nalias.post("/v1")'):
    66              with self.subTest(source=source):
    67                  self.assertTrue(hg4._py_hits('HOST_DENY = ("api.openai.com",)\n' + source))
    68  
    69      def test_request_names_on_non_network_objects_are_not_sinks(self):
    70          for source in ('statistics.get(HOST_DENY[0], 0)', 'cache = {}\ncache.get(HOST_DENY[0])',
    71                         'fetch = statistics.get\nfetch(HOST_DENY[0], 0)',
    72                         'class Store:\n    def get(self, name):\n        return name\nStore().get(HOST_DENY[0])'):
    73              with self.subTest(source=source):
    74                  self.assertEqual(hg4._py_hits('HOST_DENY = ("api.openai.com",)\n' + source), [])
    75          self.assertTrue(hg4._py_hits('from requests import get as fetch\nHOST_DENY = ("api.openai.com",)\nfetch(HOST_DENY[0])'))
    76  
    77      def test_branch_taint_cannot_be_cleared_on_only_one_path(self):
    78          self.assertTrue(hg4._py_hits('HOST_DENY = ("api.openai.com",)\n'
    79                                      'if condition:\n    host = HOST_DENY[0]\n'
    80                                      'else:\n    host = "http://127.0.0.1:11456"\nrequests.post(host)'))
    81  
    82      def test_nested_expressions_and_optional_assignments_preserve_denied_paths(self):
    83          for source in ('[requests.post(host) for host in HOST_DENY]',
    84                         'host = HOST_DENY[0]\nwhile condition:\n    host = "http://127.0.0.1:11456"\nrequests.post(host)',
    85                         'try:\n    host = HOST_DENY[0]\nexcept Exception:\n    host = "http://127.0.0.1:11456"\nrequests.post(host)',
    86                         'host = HOST_DENY[0]\ndef send():\n    requests.post(host)\nsend()\nhost = "http://127.0.0.1:11456"'):
    87              with self.subTest(source=source):
    88                  self.assertTrue(hg4._py_hits('HOST_DENY = ("api.openai.com",)\n' + source))
    89  
    90      def test_child_start_must_be_inside_capture_window(self):
    91          for at in ('2026-11-20T11:59:59+00:00', '2026-11-20T12:00:11+00:00',
    92                     '2026-11-20T12:00:01', 'invalid', None):
    93              with self.subTest(at=at):
    94                  self.child["at"] = at
    95                  self.receipt()
    96                  self.assertFalse(self.check()["passed"])
    97  
    98      def test_capture_must_cover_child_turn_and_recorded_lifetime(self):
    99          for update in ({"turn_id": "other-turn"}, {"turn_id": None},
   100                         {"started_at": "2026-11-20T12:00:11+00:00"},
   101                         {"ended_at": "2026-11-20T12:00:11+00:00"},
   102                         {"ended_at": "2026-11-20T11:59:59+00:00"}):
   103              with self.subTest(update=update):
   104                  saved = dict(self.child)
   105                  self.child.update(update)
   106                  self.receipt()
   107                  self.assertFalse(self.check()["passed"])
   108                  self.child = saved
   109  
   110      def test_missing_turn_or_child_start_is_not_coverage_evidence(self):
   111          for mapping, key in ((self.capture, "turn_id"), (self.child, "turn_id"), (self.child, "at")):
   112              with self.subTest(key=key):
   113                  value = mapping.pop(key)
   114                  self.receipt()
   115                  self.assertFalse(self.check()["passed"])
   116                  mapping[key] = value
   117  
   118      def test_combined_shell_command_options_cannot_inject_billed_env(self):
   119          for shell, flags in (("zsh", "-lc"), ("zsh", "-cl"), ("bash", "-lic"), ("sh", "-ec")):
   120              with self.subTest(shell=shell, flags=flags):
   121                  data = {"ProgramArguments": ["/bin/" + shell, flags,
   122                          "export " + hg4.BILLED_KEYS[0] + "=fixture; exec bin/engine"]}
   123                  self.write("02-stack/launchd/job.plist", plistlib.dumps(data).decode())
   124                  self.assertFalse(self.check()["passed"])
   125  
   126  
   127  if __name__ == "__main__":
   128      unittest.main()

 succeeded in 130ms:
     1  """HG4 regressions use static source and temporary configuration/receipt sinks."""
     2  import importlib.util
     3  import json
     4  import plistlib
     5  import shlex
     6  import sys
     7  import tempfile
     8  import unittest
     9  from pathlib import Path
    10  
    11  ENGINE = Path(__file__).resolve().parents[3]
    12  sys.path.insert(0, str(ENGINE / "03-pipelines"))
    13  from verify.ctx import Ctx, Shared
    14  
    15  spec = importlib.util.spec_from_file_location("hg4_scope_payload", ENGINE / "08-audit/checks/HG4.py")
    16  hg4 = importlib.util.module_from_spec(spec)
    17  spec.loader.exec_module(hg4)
    18  
    19  
    20  class HG4ScopeAndPayload(unittest.TestCase):
    21      def test_global_assignments_reach_the_module_and_other_functions(self):
    22          for vendor in ("openai", "anthropic"):
    23              for sink in ('requests.post(url)', 'def send():\n    requests.post(url)\nsend()'):
    24                  with self.subTest(vendor=vendor, sink=sink):
    25                      source = ('import requests\nurl = "http://127.0.0.1:11456"\n'
    26                                'def configure():\n    global url\n'
    27                                f'    url = "https://" + "api." + "{vendor}.com"\n'
    28                                'configure()\n' + sink)
    29                      self.assertTrue(hg4._py_hits(source))
    30  
    31      def test_nonlocal_assignments_reach_the_owning_closure(self):
    32          for sink in ('requests.post(url)', 'send()'):
    33              with self.subTest(sink=sink):
    34                  source = ('import requests\ndef outer():\n    url = "http://127.0.0.1:11456"\n'
    35                            '    def configure():\n        nonlocal url\n'
    36                            '        url = "https://" + "api." + "openai.com"\n'
    37                            '    def send():\n        requests.post(url)\n'
    38                            '    configure()\n    ' + sink + '\nouter()')
    39                  self.assertTrue(hg4._py_hits(source))
    40  
    41      def test_global_and_nonlocal_writes_preserve_other_scopes(self):
    42          self.assertEqual(hg4._py_hits(
    43              'import requests\nurl = "http://127.0.0.1:11456"\n'
    44              'def outer():\n    url = "https://" + "api." + "openai.com"\n'
    45              '    def configure():\n        global url\n'
    46              '        url = "http://localhost:11456"\n'
    47              '    configure()\nouter()\nrequests.post(url)'), [])
    48          self.assertTrue(hg4._py_hits(
    49              'import requests\nurl = "http://127.0.0.1:11456"\n'
    50              'def outer():\n    url = "https://" + "api." + "openai.com"\n'
    51              '    def configure():\n        global url\n'
    52              '        url = "http://localhost:11456"\n'
    53              '    configure()\n    requests.post(url)\nouter()'))
    54  
    55      def test_conditional_global_and_augmented_nonlocal_writes_are_not_lost(self):
    56          self.assertTrue(hg4._py_hits(
    57              'import requests\nurl = "http://127.0.0.1:11456"\n'
    58              'def configure():\n    global url\n    if condition:\n'
    59              '        url = "https://" + "api." + "openai.com"\n'
    60              'configure()\nrequests.post(url)'))
    61          self.assertTrue(hg4._py_hits(
    62              'import requests\ndef outer():\n    url = "https://"\n'
    63              '    def configure():\n        nonlocal url\n        url += "api." + "openai.com"\n'
    64              '    configure()\n    requests.post(url)\nouter()'))
    65  
    66      def test_indirect_writes_and_escaped_closures_keep_their_owners(self):
    67          for declaration, prefix, suffix in (
    68              ('global', 'url = "http://127.0.0.1:11456"\n', '\nouter()\nrequests.post(url)'),
    69              ('nonlocal', '', '\nouter()'),
    70          ):
    71              with self.subTest(declaration=declaration):
    72                  source = ('import requests\n' + prefix + 'def outer():\n'
    73                            '    url = "http://127.0.0.1:11456"\n'
    74                            '    def configure():\n        ' + declaration + ' url\n'
    75                            '        url = "https://" + "api." + "openai.com"\n'
    76                            '    def middle():\n        configure()\n'
    77                            '    middle()\n'
    78                            + ('    requests.post(url)' if declaration == 'nonlocal' else '') + suffix)
    79                  self.assertTrue(hg4._py_hits(source))
    80          self.assertTrue(hg4._py_hits(
    81              'import requests\ndef outer():\n    url = "http://127.0.0.1:11456"\n'
    82              '    def configure():\n        nonlocal url\n'
    83              '        url = "https://" + "api." + "openai.com"\n'
    84              '    def send():\n        requests.post(url)\n'
    85              '    return {"configure": configure, "send": send}\n'
    86              'functions = outer()\nfunctions["configure"]()\nfunctions["send"]()'))
    87  
    88      def test_module_global_declarations_and_safe_reassignments_are_allowed(self):
    89          self.assertEqual(hg4._py_hits(
    90              'import requests\nglobal url\nurl = "http://127.0.0.1:11456"\nrequests.post(url)'), [])
    91          self.assertEqual(hg4._py_hits(
    92              'import requests\nurl = "https://" + "api." + "openai.com"\n'
    93              'def configure():\n    global url\n    url = "http://127.0.0.1:11456"\n'
    94              'configure()\nrequests.post(url)'), [])
    95  
    96      def test_escaped_closure_cells_merge_across_control_flow(self):
    97          prefix = ('import requests\ndef outer():\n    url = "https://" + "api." + "openai.com"\n'
    98                    '    def safe():\n        nonlocal url\n        url = "http://127.0.0.1:11456"\n'
    99                    '    def bad():\n        nonlocal url\n        url = "https://" + "api." + "openai.com"\n'
   100                    '    def send():\n        requests.post(url)\n'
   101                    '    return {"safe": safe, "bad": bad, "send": send}\n'
   102                    'functions = outer()\n')
   103          for branch in (
   104              'if condition:\n    functions["bad"]()\nelse:\n    functions["safe"]()\n',
   105              'match choice:\n    case 1:\n        functions["bad"]()\n'
   106              '    case _:\n        functions["safe"]()\n',
   107              'for item in items:\n    functions["safe"]()\n',
   108              'while condition:\n    functions["safe"]()\n',
   109              'try:\n    functions["safe"]()\nexcept Exception:\n    pass\n',
   110          ):
   111              with self.subTest(branch=branch):
   112                  self.assertTrue(hg4._py_hits(prefix + branch + 'functions["send"]()'))
   113  
   114      def test_request_payloads_do_not_become_destinations(self):
   115          prefix = 'host = "api." + "openai.com"\nurl = "http://127.0.0.1:11456/v1"\n'
   116          for source in (
   117              'import requests\nrequests.post(url, json={"message": host})',
   118              'import requests\nrequests.post(url, host)',
   119              'import requests\nrequests.request("POST", url, json={"url": host})',
   120              'import httpx\nclient = httpx.Client(base_url=url)\nclient.post("/v1", json={"message": host})',
   121              'from urllib.request import Request\nRequest(url, data=host)',
   122              'from openai import OpenAI\nclient = OpenAI(base_url=url)\n'
   123              'client.responses.create(input=host)',
   124              'import openai\nopenai.base_url = url\nopenai.responses.create(input=host)',
   125              'import requests\nrequests.post(url, headers={"X-Debug": host}, params={"host": host})',
   126          ):
   127              with self.subTest(source=source):
   128                  self.assertEqual(hg4._py_hits(prefix + source), [])
   129  
   130      def test_destination_and_transport_configuration_still_fail(self):
   131          prefix = 'host = "https://" + "api." + "openai.com"\nurl = "http://127.0.0.1:11456"\n'
   132          for source in (
   133              'import requests\nrequests.post(host, json={"message": url})',
   134              'import requests\nrequests.post(url, proxies={"https": host})',
   135              'import requests\nrequests.post(url, headers={"Host": host})',
   136              'import httpx\nclient = httpx.Client(base_url=url, proxy=host)\nclient.post("/v1")',
   137              'import urllib3\nclient = urllib3.ProxyManager(host)\nclient.request("POST", url)',
   138              'import urllib3\nclient = urllib3.ProxyManager(proxy_url=host)\nclient.request("POST", url)',
   139              'import aiohttp\nclient = aiohttp.ClientSession(host)\nclient.post(url)',
   140              'from openai import OpenAI\nOpenAI(base_url=host)',
   141              'import requests\nrequests.post(destination, json={"message": host})',
   142          ):
   143              with self.subTest(source=source):
   144                  self.assertTrue(hg4._py_hits(prefix + source))
   145  
   146  
   147  class HG4InterpreterAndTiming(unittest.TestCase):
   148      def setUp(self):
   149          tmp = tempfile.TemporaryDirectory()
   150          self.addCleanup(tmp.cleanup)
   151          shared = Shared(Path(tmp.name), "hg4-call-window")
   152          self.addCleanup(shared.close)
   153          self.ctx = Ctx(shared, "HG4")
   154  
   155      def config(self, arguments, program=None):
   156          config = {"ProgramArguments": arguments}
   157          if program is not None:
   158              config["Program"] = program
   159          path = self.ctx.root / "02-stack/launchd/job.plist"
   160          path.parent.mkdir(parents=True, exist_ok=True)
   161          path.write_bytes(plistlib.dumps(config))
   162          return hg4._config_part(self.ctx)[1]
   163  
   164      def test_interpreter_child_environments_must_be_proven_safe(self):
   165          body = ('import os; os.environ["ANTHROPIC_" + "API_KEY"] = "fixture"; '
   166                  'os.execv("bin/engine", ["bin/engine"])')
   167          for arguments, program in (
   168              (["/usr/bin/python3", "-c", body], None),
   169              (["/usr/bin/env", "-i", "python3.12", "-c", body], None),
   170              (["custom-name", "-c", body], "/usr/bin/python3"),
   171              (["/bin/sh", "-c", "exec python3 -c " + repr(body)], None),
   172              (["/bin/sh", "-c", "exec env -S " + shlex.quote("python3 -c " + shlex.quote(body))], None),
   173              (["/bin/sh", "-c", "exec sh -c " + shlex.quote("python3 -c " + shlex.quote(body))], None),
   174              (["/bin/sh", "-c", "eval " + shlex.quote("python3 -c " + shlex.quote(body))], None),
   175              (["/usr/bin/python3", "uninspected-wrapper.py"], None),
   176              (["/usr/bin/node", "-e", 'process.env["ANTHROPIC_" + "API_KEY"] = "fixture"'], None),
   177          ):
   178              with self.subTest(executable=arguments[0], program=program):
   179                  self.assertFalse(self.config(arguments, program))
   180  
   181      def test_direct_engine_and_existing_shell_controls_remain_safe(self):
   182          for arguments in (["bin/engine", "ops", "run", "verify"],
   183                            ["/usr/bin/env", "MODE=fixture", "bin/engine"],
   184                            ["/bin/sh", "-c", 'export PATH="$PATH"; exec bin/engine']):
   185              with self.subTest(arguments=arguments):
   186                  self.assertTrue(self.config(arguments))
   187  
   188      @staticmethod
   189      def stamp(second):
   190          return f"2026-11-20T12:00:{second:02d}+00:00"
   191  
   192      def network(self, call, child_start=5, child_end=7):
   193          log = self.ctx.root / "data/runs.jsonl"
   194          log.parent.mkdir(parents=True, exist_ok=True)
   195          log.write_text(json.dumps({"event": "model_call", "run_id": "turn", "hosts": ["codex-cli-oauth"],
   196                                     **call}) + "\n")
   197          capture = {"complete": True, "process_tree_complete": True, "dropped_samples": 0, "errors": [],
   198                     "turn_id": "turn", "started_at": self.stamp(4), "ended_at": self.stamp(8),
   199                     "child_pids": [42], "sampled_pids": [42]}
   200          child = {"child_pid": 42, "turn_id": "turn", "at": self.stamp(child_start),
   201                   "started_at": self.stamp(child_start), "ended_at": self.stamp(child_end),
   202                   "route": "codex-cli-oauth", "billing_vars_in_child_env": [],
   203                   "auth": {"method": "oauth", "authenticated": True},
   204                   "billing": {"api_key_present": False, "metered": False}}
   205          path = self.ctx.A / hg4.NETWORK
   206          path.parent.mkdir(parents=True, exist_ok=True)
   207          path.write_text("resolved: " + json.dumps(dict(zip(hg4.DENY, (["192.0.2.1"], ["192.0.2.2"]))))
   208                          + "\ncapture: " + json.dumps(capture) + "\n" + json.dumps(child) + "\n")
   209          return hg4._network_part(self.ctx)[1]
   210  
   211      def test_call_duration_excludes_preprocessing_from_the_network_window(self):
   212          self.assertTrue(self.network({"started_at": self.stamp(0), "created_at": self.stamp(7), "duration_s": 2}))
   213  
   214      def test_explicit_per_call_timestamps_override_the_job_start(self):
   215          for timing in ({"at": self.stamp(5), "ended_at": self.stamp(7)},
   216                         {"call_started_at": self.stamp(5), "call_ended_at": self.stamp(7)}):
   217              with self.subTest(timing=timing):
   218                  self.assertTrue(self.network({"started_at": self.stamp(0), **timing}))
   219  
   220      def test_duration_windows_require_complete_capture_and_child_coverage(self):
   221          call = {"started_at": self.stamp(0), "created_at": self.stamp(7), "duration_s": 2}
   222          self.assertFalse(self.network(call, child_start=6))
   223          self.assertFalse(self.network(call, child_end=6))
   224          for duration in (None, -1, True, "2", float("nan"), float("inf"), 9):
   225              with self.subTest(duration=duration):
   226                  self.assertFalse(self.network({**call, "duration_s": duration}))
   227  
   228      def test_explicit_call_intervals_are_not_shortened_to_fit(self):
   229          call = {"started_at": self.stamp(3), "ended_at": self.stamp(7), "duration_s": 2}
   230          self.assertFalse(self.network(call))
   231          call = {"started_at": self.stamp(0), "call_started_at": self.stamp(3),
   232                  "call_ended_at": self.stamp(7), "duration_s": 2}
   233          self.assertFalse(self.network(call))
   234  
   235  
   236  if __name__ == "__main__":
   237      unittest.main()

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "python3 -B -c 'import subprocess, sys, json, types, ast
from pathlib import Path
reader='\\''/private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py'\\''
def masked_source(start,end):
    p=subprocess.run([sys.executable,'\\''-B'\\'',reader,'\\''08-audit/checks/HG4.py'\\'',str(start),str(end)],capture_output=True,text=True,check=True)
    return '\\''\\n'\\''.join(line[8:] for line in p.stdout.splitlines())+'\\''\\n'\\''
src=masked_source(1,575)+masked_source(715,1116)
src='\\''\\n'\\''.join(line for line in src.splitlines() if not line.startswith(('\\''from verify import'\\'','\\''from verify.ctx import'\\'')))
ns={}
exec(compile(src,'\\''masked-HG4.py'\\'','\\''exec'\\''),ns)

cases={
'\\''safe_control'\\'':'\\''import requests\\nrequests.post(\"http://127.0.0.1:11456\")'\\'',
'\\''denied_control'\\'':'\\''import requests\\nrequests.post(\"https://\" + \"api.\" + \"openai.com\")'\\'',
'\\''early_return_safe'\\'':'\\''import requests\\ndef send():\\n    url=\"http://127.0.0.1:11456\"\\n    return requests.post(url)\\n    requests.post(runtime)\\nsend()'\\'',
'\\''bool_skips_safe_write'\\'':'\\''import requests\\nurl = \"https://\" + \"api.\" + \"openai.com\"\\ncondition and (url := \"http://127.0.0.1:11456\")\\nrequests.post(url)'\\'',
'\\''conditional_safe_write'\\'':'\\''import requests\\nurl = \"https://\" + \"api.\" + \"openai.com\"\\n(url := \"http://127.0.0.1:11456\") if condition else None\\nrequests.post(url)'\\'',
'\\''client_copy_override'\\'':'\\''from openai import OpenAI\\nclient=OpenAI(base_url=\"http://127.0.0.1:11456\")\\nclient.with_options(base_url=\"https://\"+\"api.\"+\"openai.com\").responses.create(input=\"hello\")'\\'',
'\\''client_alias_method_mutation'\\'':'\\''from openai import OpenAI\\nclient=OpenAI(base_url=\"http://127.0.0.1:11456\")\\nsend=client.responses.create\\nclient.base_url=\"https://\"+\"api.\"+\"openai.com\"\\nsend(input=\"hello\")'\\'',
'\\''list_tuple_unpack_safe'\\'':'\\''import requests\\nurl, value = \"http://127.0.0.1:11456\", 1\\nrequests.post(url)'\\'',
}
for name,source in cases.items():
    try: print(name, json.dumps(ns['\\''_py_hits'\\''](source)))
    except Exception as e: print(name,'\\''CRASH'\\'',type(e).__name__)
'" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 189ms:
safe_control []
denied_control ["line 2: deny-list destination reaches a request"]
early_return_safe ["line 5: request destination is unresolved"]
bool_skips_safe_write []
conditional_safe_write []
client_copy_override ["line 3: deny-list value reaches a request"]
client_alias_method_mutation []
list_tuple_unpack_safe ["line 3: request destination is unresolved"]

codex
The static scanner accepts two bypasses: a short-circuit expression can hide a denied destination, and a saved bound method can retain a stale endpoint after its client changes. I also reproduced a false rejection of a safe tuple assignment.
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 08-audit/gate-tests/fixes/test_hg4_child_windows_and_destinations.py 127 190' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 08-audit/gate-tests/fixes/test_hg4_scope_payload_interpreters_timing.py 114 130' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 03-pipelines/verify/checklib.py 165 188' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc "python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py --grep 'short.circuit|bound method|tuple assignment|destructur|HG4.py|BoolOp|IfExp' 08-audit/findings.jsonl" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 57ms:
   127      def test_connection_constructors_preserve_host_and_port(self):
   128          for module, constructor in (("http.client", "HTTPConnection"), ("http.client", "HTTPSConnection"),
   129                                      ("urllib3", "HTTPConnectionPool"), ("urllib3", "HTTPSConnectionPool")):
   130              for arguments in ('"127.0.0.1", 11456', 'host="127.0.0.1", port=11456', 'host, port'):
   131                  with self.subTest(module=module, constructor=constructor, arguments=arguments):
   132                      source = (f'from {module} import {constructor} as Connection\n'
   133                                f'host = "127.0.0.1"\nport = 11456\nclient = Connection({arguments})\n'
   134                                'client.request("POST", "/v1/chat/completions")')
   135                      self.assertEqual(hg4._py_hits(source), [])
   136          for arguments in ('runtime, 11456', '"127.0.0.1", runtime', '"api." + "openai.com", 443',
   137                            '"127.0.0.1", 443', '"unapproved.example", 11456'):
   138              with self.subTest(arguments=arguments):
   139                  self.assertTrue(hg4._py_hits('from http.client import HTTPConnection\n'
   140                                              f'client = HTTPConnection({arguments})\nclient.request("POST", "/v1")'))
   141  
   142  
   143  if __name__ == "__main__":
   144      unittest.main()

 succeeded in 40ms:
   165          detail += f"; named tests passed {len(require) - len(missing)}/{len(require)}" + (f", missing {missing[:4]}" if missing else "")
   166      return (name, ok, detail + f"; exit {c.rc}" + ("; timed out" if c.timed_out else "") + ("; truncated" if c.truncated else ""))
   167  
   168  
   169  def cmd_json(cmd):
   170      """The first JSON object in a command's output, or {}."""
   171      out = cmd.out
   172      i = out.find("{")
   173      if i < 0:
   174          return {}
   175      try:
   176          return json.loads(out[i:])
   177      except ValueError:
   178          dec = json.JSONDecoder()
   179          try:
   180              return dec.raw_decode(out[i:])[0]
   181          except ValueError:
   182              return {}
   183  
   184  
   185  def part_from(name: str, ok: bool, detail: str = "") -> tuple[str, bool, str]:
   186      return (name, bool(ok), detail[:240])
   187  
   188  

 succeeded in 52ms:
   114      def test_request_payloads_do_not_become_destinations(self):
   115          prefix = 'host = "api." + "openai.com"\nurl = "http://127.0.0.1:11456/v1"\n'
   116          for source in (
   117              'import requests\nrequests.post(url, json={"message": host})',
   118              'import requests\nrequests.post(url, host)',
   119              'import requests\nrequests.request("POST", url, json={"url": host})',
   120              'import httpx\nclient = httpx.Client(base_url=url)\nclient.post("/v1", json={"message": host})',
   121              'from urllib.request import Request\nRequest(url, data=host)',
   122              'from openai import OpenAI\nclient = OpenAI(base_url=url)\n'
   123              'client.responses.create(input=host)',
   124              'import openai\nopenai.base_url = url\nopenai.responses.create(input=host)',
   125              'import requests\nrequests.post(url, headers={"X-Debug": host}, params={"host": host})',
   126          ):
   127              with self.subTest(source=source):
   128                  self.assertEqual(hg4._py_hits(prefix + source), [])
   129  
   130      def test_destination_and_transport_configuration_still_fail(self):

 succeeded in 72ms:
08-audit/findings.jsonl:457:{"file":"08-audit/checks/HG4.py","finding_ids":["R319","R129","R676"],"fix":"DENY and ALLOW are now verifier-owned constants in HG4. Audit hosts are case-folded and must be non-empty, not denied and on ALLOW. The raw runs.jsonl pass checks each model_call row's hosts against ALLOW.","id":"P13-HG4-1","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-carbon-HGa.m
08-audit/findings.jsonl:458:{"file":"08-audit/checks/HG4.py","finding_ids":["R130"],"fix":"Both run logs are parsed line by line, and any malformed or non-object line fails the part.","id":"P13-HG4-2","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-HGa.md","status":"fixed","title":"ctx.jsonl silently drops malformed rows","verdict":"Real"}
08-audit/findings.jsonl:459:{"file":"08-audit/checks/HG4.py","finding_ids":["R131","R673"],"fix":"Only destination-named fields (host(s), endpoint(s), url, base_url, endpoint_hosts, destination) are checked, case-folded, against the deny list. Error text is no longer matched.","id":"P13-HG4-3","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-HGa.md; 08-audit/checks/reviews/transcripts/a
08-audit/findings.jsonl:460:{"file":"08-audit/checks/HG4.py","finding_ids":["R500"],"fix":"Only event == model_call rows are counted, at least one is required, and each must carry a non-empty hosts list. Exact equality with `models audit` is not required because the live log grows while checks run.","id":"P13-HG4-4","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-deepseek-HGa.md","statu
08-audit/findings.jsonl:461:{"file":"08-audit/checks/HG4.py","finding_ids":["R327"],"fix":"envsafe.tool_env and clean_env are now called with an explicit parent mapping, and os.environ is never touched. A scan of every subprocess call site for tool_env use is not added; the env_report check in HG4-6 covers the model children.","id":"P13-HG4-5","package":"P13","severity":"WARN","source":"08-audit/checks/reviews/transcripts/au
08-audit/findings.jsonl:462:{"file":"08-audit/checks/HG4.py","finding_ids":["R132","R314","R501","R675"],"fix":"The probe now starts a real child through ctx.sh without env -i and lists which billed key names it sees (must be []). Every model_call row's env_report.billed_keys_present must be exactly false. No launchd plist or .env file may name a billed key.","id":"P13-HG4-6","package":"P13","severity":"BLOCK","source":"08-a
08-audit/findings.jsonl:463:{"file":"08-audit/checks/HG4.py","finding_ids":["R133","R316","R498","R674"],"fix":"Zero hits are now required across bin, 02-stack, 03-pipelines and 04-agents. Python is checked by AST: billed URLs or host literals anywhere except deny-named assignments and docstrings, plus Anthropic/OpenAI clients without base_url. Shell/JS and bin scripts are checked for scheme URLs, case-insensitively.","id":"
08-audit/findings.jsonl:632:{"file":"08-audit/checks/HG4.py","fix":"HG4 parses the pilot receipts and fails on a connection to an address a denied host resolved to; it is red now.","id":"P13S-B15","package":"P13S","severity":"BLOCK","source":"08-audit/reviews/P13-sol.md; 08-audit/reviews/P13-fixes.md","status":"fixed","title":"HG4 ignores pilot network evidence","verdict":"Real"}

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "python3 -B -c 'import subprocess, sys, json, types, ast
from pathlib import Path
reader='\\''/private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py'\\''
def masked_source(start,end):
    p=subprocess.run([sys.executable,'\\''-B'\\'',reader,'\\''08-audit/checks/HG4.py'\\'',str(start),str(end)],capture_output=True,text=True,check=True)
    return '\\''\\n'\\''.join(line[8:] for line in p.stdout.splitlines())+'\\''\\n'\\''
src=masked_source(1,575)+masked_source(715,1116)
src='\\''\\n'\\''.join(line for line in src.splitlines() if not line.startswith(('\\''from verify import'\\'','\\''from verify.ctx import'\\'')))
ns={}
exec(compile(src,'\\''masked-HG4.py'\\'','\\''exec'\\''),ns)

import builtins
cases={
'\\''short_circuit_skipped_write'\\'':'\\''import requests\\nurl = \"https://\" + \"api.\" + \"openai.com\"\\ncondition and (url := \"http://127.0.0.1:11456\")\\nrequests.post(url)'\\'',
'\\''conditional_skipped_write'\\'':'\\''import requests\\nurl = \"https://\" + \"api.\" + \"openai.com\"\\n(url := \"http://127.0.0.1:11456\") if condition else None\\nrequests.post(url)'\\'',
'\\''bound_method_after_client_mutation'\\'':'\\''import httpx\\nclient = httpx.Client(base_url=\"http://127.0.0.1:11456\")\\nsend = client.post\\nclient.base_url = \"https://\" + \"api.\" + \"openai.com\"\\nsend(\"/v1\")'\\'',
'\\''safe_tuple_unpacking'\\'':'\\''import requests\\nurl, timeout = \"http://127.0.0.1:11456\", 30\\nrequests.post(url, timeout=timeout)'\\'',
}
for name,source in cases.items():
    destinations=[]
    fake_requests=types.SimpleNamespace(post=lambda url,**kwargs: destinations.append(url))
    class FakeClient:
        def __init__(self,base_url): self.base_url=base_url
        def post(self,path): destinations.append(self.base_url+path)
    fake_httpx=types.SimpleNamespace(Client=FakeClient)
    real_import=builtins.__import__
    def inert_import(module,*args,**kwargs):
        if module=='\\''requests'\\'': return fake_requests
        if module=='\\''httpx'\\'': return fake_httpx
        raise RuntimeError('\\''unexpected import'\\'')
    sandbox_builtins=dict(vars(builtins),__import__=inert_import)
    exec(compile(source,'\\''inert-reproduction'\\'','\\''exec'\\''),{'\\''__builtins__'\\'':sandbox_builtins,'\\''condition'\\'':False})
    hits=ns['\\''_py_hits'\\''](source)
    print(json.dumps({'\\''case'\\'':name,'\\''scanner_accepted'\\'':not hits,'\\''inert_request_would_use_denied_destination'\\'':any(ns['\\''_denied'\\''](d) for d in destinations),'\\''hits'\\'':hits}))
'" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 166ms:
{"case": "short_circuit_skipped_write", "scanner_accepted": true, "inert_request_would_use_denied_destination": true, "hits": []}
{"case": "conditional_skipped_write", "scanner_accepted": true, "inert_request_would_use_denied_destination": true, "hits": []}
{"case": "bound_method_after_client_mutation", "scanner_accepted": true, "inert_request_would_use_denied_destination": true, "hits": []}
{"case": "safe_tuple_unpacking", "scanner_accepted": false, "inert_request_would_use_denied_destination": false, "hits": ["line 3: request destination is unresolved"]}

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc 'shasum -a 256 08-audit/checks/HG4.py' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
78cc887cdb99353064efc20e6ea92bf44b963d759b78cf84ffb78482aafc1deb  08-audit/checks/HG4.py

codex
- BLOCK [08-audit/checks/HG4.py:391]: Short-circuit and conditional expressions apply skipped assignments unconditionally. A concatenated denied URL followed by `condition and (url := allowed_url)` passes the scanner when condition is false, although the request still uses the denied URL. Fix: Merge execution and skip states for BoolOp and IfExp.
- BLOCK [08-audit/checks/HG4.py:251]: Saved bound methods retain stale endpoint values. Saving `send = client.post`, changing `client.base_url` to a concatenated denied URL, then calling `send("/v1")` produces no hits. Fix: Track client identity so endpoint changes propagate to saved methods.
- BLOCK [08-audit/checks/HG4.py:245]: Tuple unpacking assigns the combined abstract value to every target. `url, timeout = "http://127.0.0.1:11456", 30` followed by `requests.post(url, timeout=timeout)` incorrectly fails with an unresolved destination. Fix: Bind known tuple and list elements to their corresponding targets.

TOKEN 08-audit/checks/HG4.py@78cc887cdb993530
VERDICT: FINDINGS
hook: Stop
hook: Stop Completed
tokens used
128,906
- BLOCK [08-audit/checks/HG4.py:391]: Short-circuit and conditional expressions apply skipped assignments unconditionally. A concatenated denied URL followed by `condition and (url := allowed_url)` passes the scanner when condition is false, although the request still uses the denied URL. Fix: Merge execution and skip states for BoolOp and IfExp.
- BLOCK [08-audit/checks/HG4.py:251]: Saved bound methods retain stale endpoint values. Saving `send = client.post`, changing `client.base_url` to a concatenated denied URL, then calling `send("/v1")` produces no hits. Fix: Track client identity so endpoint changes propagate to saved methods.
- BLOCK [08-audit/checks/HG4.py:245]: Tuple unpacking assigns the combined abstract value to every target. `url, timeout = "http://127.0.0.1:11456", 30` followed by `requests.post(url, timeout=timeout)` incorrectly fails with an unresolved destination. Fix: Bind known tuple and list elements to their corresponding targets.

TOKEN 08-audit/checks/HG4.py@78cc887cdb993530
VERDICT: FINDINGS
