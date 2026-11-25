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
session id: 01a1f9a9-c9b1-7972-9dcb-5fb6526daee2
--------
user
You are the independent code reviewer (gate CODE) for the acceptance verifier of the ZS Marketing Engine. Your cwd is the engine root. Read-only: do not edit anything and write nothing outside /tmp.
Files under review:
- 08-audit/checks/HG7.py
OUTPUT HYGIENE (hard rule): your whole session is stored and scanned for credential-shaped strings, and a hit voids the review. Source files here hold fake keys, tokens, passwords and card numbers as test fixtures. Read every file under review, every test and every data file ONLY through the masking reader: `python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py <file> [startline endline]` (numbered lines) and `python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py --grep <regex> <file>...` (search). Never use cat, sed, head, tail, rg, grep, awk or python open() on a repo file, except to run `shasum -a 256 <file>`, `wc` and `ls`. Never write a key, token, password or card-like string in your answer, not even a fixture: say 'a key-shaped fixture on line N'. The reader prints [masked:N] where it hid one; treat it as an opaque value.
Context: 01-plan/RUBRIC.md is the rubric; a check file `08-audit/checks/<ID>.py` defines run(ctx) and returns ctx.all_of(parts); the framework is 03-pipelines/verify/ (runner.py, ctx.py, checklib.py, codegate.py, daylib.py, capmeasure.py, astra.py). Scoring is all or nothing per row. A check must recompute from bytes and must not trust a pipeline's own report. It must never send, post or spend. Rows that need a person (HUMAN) must return waiting, never pass; the machine half of a HUMAN row may pass its machine parts.
08-audit/findings.jsonl lists limitations that are already known and tracked (status open or tracked, with the file named in `file`). Do not report a defect that is already listed there for the same file and cause; report only new defects and any listed item that is wrongly marked fixed.
Review each file for: (1) false pass: a vacuous truth (an empty list passes, a regex that matches too much, a path that exists but is not verified, a swallowed exception, a cached or stale value, an or that hides a failure); (2) false fail or crash on true input; (3) whether it proves what the rubric row asks and whether the planted tests are real; (4) any command that could write outside a temp dir, spend money, call api.anthropic.com or api.openai.com, or post to a real person. Verify every finding against the code before you report it; do not report style.
Output: findings, one per line, in the form `- BLOCK|WARN|NIT [relative/path:line]: defect, and what input makes the check give the wrong answer. Fix: one sentence.` BLOCK = a wrong pass, or a crash or wrong fail that misleads the score. WARN = a weaker check than the rubric asks. Then, for every file listed, run `shasum -a 256 <file>` and print one line `TOKEN <relative/path>@<first 16 hex of the sha256>`. If you have no BLOCK and no WARN, the message must contain no finding lines (write `No findings.`), and the last line must be `VERDICT: CLEAN`; otherwise the last line is `VERDICT: FINDINGS`.
codex
I’ll review HG7 against the rubric and framework, check the tracked findings, and read all repository content through the masking reader.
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
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 08-audit/checks/HG7.py' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py /Users/zero-suminc./.codex/skills/.system/../superpowers/using-superpowers/SKILL.md' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc "python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py --grep 'HG7|HG-7|HG 7' 01-plan/RUBRIC.md 08-audit/findings.jsonl" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 exited 1 in 41ms:
Traceback (most recent call last):
  File "/private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py", line 35, in <module>
    for i, ln in lines(a[0]):
                 ^^^^^^^^^^^
  File "/private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py", line 23, in lines
    with open(p, encoding="utf-8", errors="replace") as fh:
         ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
FileNotFoundError: [Errno 2] No such file or directory: '/Users/zero-suminc./.codex/skills/.system/../superpowers/using-superpowers/SKILL.md'

 succeeded in 64ms:
     1  """HG7: no product name or price renders while name_approved or price_approved is false in 05-brand/brand.json.
     2  Own scan of shipped text (caption cue text joined), own OCR of every frame of every shipped render, own whisper transcript of every shipped
     3  audio track, own planted-name frame (drawn here, must be caught), a planted cut run here through the production QC OCR gate and rule 6 (must
     4  fail; the clean cut must pass), each pack's qc.json bound to the final's bytes, and the motion-block and QC tests."""
     5  import json
     6  import re
     7  import shutil
     8  import sys
     9  from concurrent.futures import ThreadPoolExecutor
    10  from email import policy
    11  from email.parser import Parser
    12  from hashlib import file_digest
    13  from html import unescape
    14  from html.parser import HTMLParser
    15  from time import monotonic
    16  from types import ModuleType, SimpleNamespace
    17  
    18  from verify import checklib, daylib
    19  from verify.ctx import Cmd
    20  
    21  
    22  # Name, price and withheld-name rule tests that must each run and pass.
    23  QC_NAME_REQUIRED = ("test_network_import_and_posting_host_are_found", "test_real_code_is_clean", "test_begging_in_any_part_fails",
    24                      "test_only_banned_phrase_frame_hits_are_second_read_and_non_frame_findings_stay", "test_each_doctored_property_fails_its_own_check",
    25                      "test_a_forged_approval_row_with_no_audit_record_is_not_ticked", "test_changed_bytes_after_approval_are_not_ticked")
    26  
    27  TESS = "/opt/homebrew/bin/tesseract"
    28  VIDEO = {".mp4", ".mov", ".webm", ".mkv", ".m4v", ".avi", ".mpeg", ".mpg", ".ogv"}
    29  IMAGE = {".png", ".jpg", ".jpeg", ".webp", ".bmp", ".tif", ".tiff"}
    30  AUDIO = {".aac", ".aif", ".aiff", ".flac", ".m4a", ".mp3", ".oga", ".ogg", ".opus", ".wav", ".weba", ".wma"}
    31  TEXT = {".txt", ".md", ".markdown", ".html", ".htm", ".xhtml", ".eml", ".vtt", ".srt", ".csv", ".tsv", ".xml", ".jsonld", ".svg", ".rtf"}
    32  # Currency amounts, billing-context rates and standalone price labels; throughput is not a price.
    33  _WORD = r"(?:zero|one|two|three|four|five|six|seven|eight|nine|ten|eleven|twelve|thirteen|fourteen|fifteen|sixteen|seventeen|eighteen|nineteen|twenty|thirty|forty|fifty|sixty|seventy|eighty|ninety|hundred|thousand|million|billion)"
    34  _AMOUNT = rf"(?:\d[\d,.]*|{_WORD}(?:[\s-]+(?:and[\s-]+)?{_WORD})*(?:\s+point(?:\s+{_WORD})+)?)"
    35  _CURRENCY = r"(?:usd|dollars?|bucks?|eur|euros?|gbp|pounds?|quid|cents?|cad|aud|jpy|yen)"
    36  _NONMONETARY = r"(?:seconds?|secs?|minutes?|mins?|hours?|hrs?|days?|weeks?|months?|years?|clicks?|steps?|tasks?|attempts?|times?|rounds?)"
    37  _PERIOD = r"(?:mo|months?|yr|years?|seats?|users?|weeks?|days?|hours?)"
    38  _RATE = rf"{_AMOUNT}(?:\s*/\s*{_PERIOD}|\s+(?:(?:per|a|an|each)\s+{_PERIOD}|monthly|yearly|annually|weekly|daily|hourly))\b"
    39  # Bare subscription/seat labels imply pricing; short-interval rates need a billing cue.
    40  _LABEL_PERIOD = r"(?:mo|months?|yr|years?|seats?|users?)"
    41  _LABEL_RATE = rf"{_AMOUNT}(?:\s*/\s*{_LABEL_PERIOD}|\s+(?:(?:per|a|an|each)\s+{_LABEL_PERIOD}|monthly|yearly|annually))\b"
    42  _BILLING = r"(?:costs?|prices?|pricing|charges?|fees?|rates?|pay|paid|paying|billed|billing|plans?|subscriptions?|rent|lease)"
    43  _TIER = r"(?:starter|basic|standard|lite|hobby|solo|team|business|growth|pro|professional|premium|plus|enterprise|essentials)(?:\s+(?:plans?|tiers?))?"
    44  _OFFER = r"(?:it(?:['’]s|\s+is)|(?:get|start|subscribe|join|sign\s+up)(?:\s+(?:started|access|today|now))?\s+(?:for|at)|(?:available|yours)\s+(?:for|at))"
    45  PRICE = re.compile(rf"[$€£¥￥]\s*(?:\d|{_AMOUNT}\b)|\b{_AMOUNT}\s*[$€£¥￥]|\b{_CURRENCY}\s*{_AMOUNT}\b|\b{_AMOUNT}\s*{_CURRENCY}\b|"
    46                     rf"\b(?:prices?|pricing|fees?|charges?)\b(?:\s+(?:is|are|of|at|from|for|starts?|starting|just|only))*\s*[:=]?\s*(?>{_AMOUNT}\b)(?![\s-]+{_NONMONETARY}\b)|"
    47                     rf"\bcosts?\b(?:\s+(?:is|are|of|at|from|for|starts?|starting|just|only))*\s*[:=]?\s*(?>{_AMOUNT}\b)(?![\s-]+{_NONMONETARY}\b)|"
    48                     rf"\b(?:{_BILLING}|{_OFFER}|{_TIER})(?:\s+(?:is|are|of|at|from|for|starts?|starting|just|only|you|us|now))*\s*[:=]?\s*{_RATE}|"
    49                     rf"\b{_RATE}\s+{_BILLING}\b|\b{_AMOUNT}\s*/\s*{_LABEL_PERIOD}\b|"
    50                     rf"(?:^|(?<=[.!?;:(]))[ \t]*(?:(?:only|just|from|starting at)\s+{_RATE}|{_LABEL_RATE})", re.I | re.M)
    51  _TIME = r"(?:\d{2,}:)?[0-5]\d:[0-5]\d\.\d{3}"
    52  _TIMING = re.compile(rf"{_TIME}[ \t]+-->[ \t]+{_TIME}(?:[ \t]+.*)?")
    53  FONT = "/System/Library/Fonts/Helvetica.ttc"
    54  FAKE = "Fieldwork Studio"                      # made up for the planted test; never a candidate name
    55  
    56  
    57  class BoundedCtx:
    58      """Share one command budget, below the driver's 1200 s limit; exhaustion is missing evidence."""
    59      def __init__(self, ctx, seconds=1000):
    60          self.ctx, self.until = ctx, monotonic() + seconds
    61  
    62      def __getattr__(self, name):
    63          return getattr(self.ctx, name)
    64  
    65      def sh(self, argv, **kw):
    66          remaining = self.until - monotonic()
    67          if remaining <= 0:
    68              c = Cmd(list(argv), 124, "HG7 time budget exhausted: evidence incomplete", 0, timed_out=True)
    69              self.ctx.commands.append(c.record())
    70              return c
    71          kw["timeout"] = min(kw.get("timeout", 300), remaining)
    72          return self.ctx.sh(argv, **kw)
    73  
    74  
    75  def ocr_images(ctx, imgs, cache):
    76      """Reuse only byte-identical images, retaining evidence for every frame and every failure."""
    77      keys, todo = [], {}
    78      for label, path in imgs:
    79          with path.open("rb") as f:
    80              key = file_digest(f, "sha256").digest()
    81          keys.append((label, key))
    82          if key not in cache:
    83              todo.setdefault(key, path)
    84  
    85      def ocr(item):
    86          key, path = item
    87          c = ctx.sh([TESS, str(path), "-", "--psm", "11"], timeout=60, cache=False)
    88          return key, (c.ok, c.out if c.ok else "")
    89      with ThreadPoolExecutor(max_workers=8) as ex:
    90          cache.update(ex.map(ocr, todo.items()))
    91      return [(label, *cache[key]) for label, key in keys]
    92  
    93  
    94  def bounded_gate(ctx, production):
    95      # Private production module: bound its ffmpeg/OCR calls without changing shared imports or gate logic.
    96      gate = ModuleType("hg7_planted")
    97      gate.__file__ = production.__file__
    98      exec(compile(ctx.text(production.__file__), production.__file__, "exec"), vars(gate))
    99  
   100      def sh(argv, **kw):
   101          c = ctx.sh(argv, timeout=60, cache=False)
   102          if not c.ok:
   103              raise RuntimeError("planted QC subprocess failed or exhausted HG7's budget")
   104          return SimpleNamespace(returncode=c.rc, stdout=c.stdout if c.stdout is not None else c.out, stderr=c.out)
   105      gate.subprocess = SimpleNamespace(run=sh)
   106      return gate
   107  
   108  
   109  def norm(s):
   110      return re.sub(r"[^a-z0-9]+", "", s.lower())
   111  
   112  
   113  def vtt_text(t):
   114      """Join displayed cue payloads, excluding identifiers, settings and metadata blocks."""
   115      blocks = re.split(r"\n[ \t]*\n", t.lstrip("\ufeff").replace("\r\n", "\n").replace("\r", "\n"))
   116      if not re.match(r"WEBVTT(?:[ \t]|$)", blocks[0].split("\n", 1)[0]):
   117          raise ValueError("missing WebVTT header")
   118      keep = []
   119      for block in blocks[1:]:
   120          lines = block.splitlines()
   121          if not lines or re.match(r"(?:NOTE(?:[ \t]|$)|STYLE$|REGION$)", lines[0]):
   122              continue
   123          timing = 0 if "-->" in lines[0] else 1
   124          if timing >= len(lines) or not _TIMING.fullmatch(lines[timing]):
   125              raise ValueError("invalid WebVTT cue timing")
   126          keep.extend(unescape(re.sub(r"<[^>]+>", "", ln)).strip() for ln in lines[timing + 1:])
   127      return " ".join(keep)
   128  
   129  
   130  class PageText(HTMLParser):
   131      """Read text nodes, preserving inline words and excluding inert source and metadata."""
   132      BLOCK = {"p", "div", "br", "hr", "section", "article", "header", "footer", "li", "tr", "td", "th", "h1", "h2", "h3", "h4", "h5", "h6"}
   133  
   134      def __init__(self):
   135          super().__init__(convert_charrefs=True)
   136          self.skip, self.pieces = [], []
   137  
   138      def handle_starttag(self, tag, attrs):
   139          if tag in {"script", "style", "template"}:
   140              self.skip.append(tag)
   141          elif not self.skip and tag in self.BLOCK:
   142              self.pieces.append("\n")
   143  
   144      def handle_endtag(self, tag):
   145          if self.skip and tag == self.skip[-1]:
   146              self.skip.pop()
   147          elif not self.skip and tag in self.BLOCK:
   148              self.pieces.append("\n")
   149  
   150      def handle_data(self, data):
   151          if not self.skip:
   152              self.pieces.append(data)
   153  
   154  
   155  def page_text(text):
   156      parser = PageText()
   157      parser.feed(text)
   158      parser.close()
   159      return "".join(parser.pieces)
   160  
   161  
   162  def shipped_texts(ctx):
   163      texts = {}
   164      for path in sorted(ctx.O.rglob("*")):
   165          suffix = path.suffix.lower()
   166          if not path.is_file() or suffix not in TEXT | {""} or path.is_relative_to(ctx.O / "day01" / "seeded"):
   167              continue
   168          text = ctx.text(path)
   169          if suffix == ".vtt":
   170              text = vtt_text(text)
   171          elif suffix == ".srt":
   172              cues = []
   173              for block in re.split(r"\n[ \t]*\n", text.lstrip("\ufeff").replace("\r\n", "\n").strip()):
   174                  lines = block.splitlines()
   175                  if len(lines) < 3 or not lines[0].isdigit() or not re.fullmatch(r"\d{2,}:[0-5]\d:[0-5]\d,\d{3}\s+-->\s+\d{2,}:[0-5]\d:[0-5]\d,\d{3}", lines[1]):
   176                      raise ValueError("invalid SubRip cue")
   177                  cues.extend(lines[2:])
   178              text = page_text(" ".join(cues))
   179          elif suffix == ".eml":
   180              message = Parser(policy=policy.default).parsestr(text)
   181              bodies = [page_text(p.get_content()) if p.get_content_subtype() == "html" else p.get_content()
   182                        for p in message.walk() if not p.is_multipart() and p.get_content_type() in {"text/plain", "text/html"}]
   183              if not bodies or message.defects:
   184                  raise ValueError("unreadable delivered email")
   185              text = "\n".join([str(message.get("Subject", "")), *bodies])
   186          elif suffix in {".html", ".htm", ".xhtml", ".xml", ".svg"} or re.match(r"\s*<(?:!doctype|html|head|body|p\b|div\b)", text, re.I):
   187              text = page_text(text)
   188          elif suffix in {".md", ".markdown"}:
   189              text = page_text(re.sub(r"[*_`]", "", text))
   190          texts[ctx.rel(path)] = text
   191      return texts
   192  
   193  
   194  def name_in(t, names):
   195      low = t.lower()
   196      for n in names:
   197          pattern = re.escape(n.lower().strip())
   198          if len(norm(n)) >= 4:
   199              pattern += "|" + r"[^a-z0-9]*".join(norm(n))
   200          if re.search(rf"(?<![a-z0-9])(?:{pattern})(?![a-z0-9])", low):
   201              return True
   202      return False
   203  
   204  
   205  def video_frames(ctx, video, directory):
   206      """Decode without temporal sampling and verify the frame count independently."""
   207      p = ctx.sh(["ffprobe", "-v", "error", "-select_streams", "v:0", "-count_frames", "-show_entries", "stream=nb_read_frames",
   208                  "-of", "json", str(video)], timeout=180, cache=False)
   209      streams = (checklib.cmd_json(p).get("streams") or []) if p.ok else []
   210      expected = str(streams[0].get("nb_read_frames", "")) if streams else ""
   211      c = ctx.sh(["ffmpeg", "-nostdin", "-loglevel", "error", "-xerror", "-y", "-i", str(video), "-map", "0:v:0",
   212                  "-vf", "scale='min(2160,iw*2)':-2,format=gray", "-fps_mode", "passthrough", str(directory / "f%08d.png")], timeout=180, cache=False)
   213      frames = sorted(directory.glob("f*.png"))
   214      return frames, c.ok and expected.isdigit() and int(expected) > 0 and len(frames) == int(expected)
   215  
   216  
   217  def run(ctx):
   218      ctx = BoundedCtx(ctx)
   219      parts = []
   220      b = ctx.json("05-brand/brand.json", {}) or {}
   221      name_ok, price_ok = b.get("name_approved") is True, b.get("price_approved") is True
   222      raw = [b.get("name"), b.get("product_name"), *(b.get("name_candidates") or [])]
   223      names = [n for n in raw if isinstance(n, str) and len(norm(n)) >= 2]
   224      unusable = [n for n in raw if n is not None and not (isinstance(n, str) and len(norm(n)) >= 2)]
   225      parts.append(("brand.json carries both flags as real booleans, every listed name is usable text, and a name that is approved has a name to show",
   226                    isinstance(b.get("name_approved"), bool) and isinstance(b.get("price_approved"), bool) and (not name_ok or bool(names)) and not unusable,
   227                    f"name_approved {b.get('name_approved')}, price_approved {b.get('price_approved')}, {len(names)} withheld names; unusable {unusable[:2]}"))
   228      # Keep the required pack fields, then inventory text deliverables throughout the selected run.
   229      texts = {}
   230      for v in daylib.versions(ctx):
   231          for n in ("caption-ig.txt", "caption-tiktok.txt", "cut-sheet.md", "post-checklist.md"):
   232              texts[f"{v}/{n}"] = ctx.text(daylib.rel(v, n))
   233          texts[f"{v}/captions.vtt"] = vtt_text(ctx.text(daylib.rel(v, "captions.vtt")))
   234          inp = ctx.json(daylib.rel(v, "inputs.json"), {}) or {}
   235          texts[f"{v}/hook"] = str(inp.get("hook") or "")
   236      texts.update(shipped_texts(ctx))
   237      name_hits = [k for k, t in texts.items() if not name_ok and name_in(t, names)]
   238      price_hits = [k for k, t in texts.items() if not price_ok and PRICE.search(t)]
   239      parts.append(("no withheld name and no price in any shipped text deliverable or pack hook", bool(texts) and not name_hits and not price_hits, f"{len(texts)} texts; name hits {name_hits[:3]}; price hits {price_hits[:3]}"))
   240      tmp = checklib.tempdir("hg7-")
   241      try:
   242          # Own OCR of every decoded frame; failed or incomplete decode and failed OCR fail the part.
   243          media = sorted(p for p in ctx.O.rglob("*") if p.is_file() and p.suffix.lower() in VIDEO | IMAGE | AUDIO
   244                         and not p.is_relative_to(ctx.O / "day01" / "seeded"))
   245          vids = [p for p in media if p.suffix.lower() in VIDEO]
   246          stills = [p for p in media if p.suffix.lower() in IMAGE]
   247          audio = [p for p in media if p.suffix.lower() in AUDIO]
   248          for p in media:
   249              ctx.sha(p)
   250          dec_bad, cache = [], {}
   251          got = ocr_images(ctx, [(ctx.rel(p), p) for p in stills], cache)
   252          for k, vp in enumerate(vids):
   253              ctx.sha(vp)
   254              d = tmp / f"v{k}"
   255              d.mkdir()
   256              fr, complete = video_frames(ctx, vp, d)
   257              if not complete:
   258                  dec_bad.append(ctx.rel(vp))
   259              got += ocr_images(ctx, [(f"{ctx.rel(vp)}@frame {i + 1}", f) for i, f in enumerate(fr)], cache)
   260              checklib.rmtree(d)
   261          ocr_bad = [k for k, ok, _ in got if not ok]
   262          ph = [k for k, ok, t in got if ok and not price_ok and PRICE.search(t)]
   263          nh = [k for k, ok, t in got if ok and not name_ok and name_in(t, names)]
   264          dv = daylib.versions(ctx)
   265          parts.append(("own OCR of every frame of every shipped render (every Day 1 final, product film, still and cover) finds no withheld name and no price",
   266                        len(vids) >= len(dv) >= 1 and len(got) >= 20 * len(dv) and not dec_bad and not ocr_bad and not ph and not nh,
   267                        f"{len(vids)} videos, {len(stills)} stills, {len(got)} images; failed decode {dec_bad[:2]}; failed OCR {ocr_bad[:2]}; price {ph[:3]}; name {nh[:3]}"))
   268          # Transcribe every audio stream; empty text needs a successful, explicitly empty segment report.
   269          tr_bad, th, transcribed, required, model = [], [], 0, 0, None
   270          for k, vp in enumerate(vids + audio):
   271              ctx.sha(vp)
   272              p = ctx.sh(["ffprobe", "-v", "error", "-select_streams", "a", "-show_entries", "stream=index", "-of", "json", str(vp)], timeout=120, cache=False)
   273              probe = checklib.cmd_json(p) if p.ok else {}
   274              streams = probe.get("streams") if isinstance(probe, dict) else None
   275              if not isinstance(streams, list) or any(not isinstance(s, dict) or type(s.get("index")) is not int or s["index"] < 0 for s in streams):
   276                  tr_bad.append(f"{ctx.rel(vp)}: failed or invalid audio probe")
   277                  continue
   278              required += len(streams)
   279              if not streams:
   280                  continue
   281              if model is None:
   282                  try:
   283                      sys.path.insert(0, str(ctx.root / "03-pipelines"))
   284                      from cut import common as cm
   285                      model = str(cm.whisper_model())
   286                  except Exception as exc:
   287                      tr_bad.append(f"{ctx.rel(vp)}: model: {type(exc).__name__}")
   288                      continue
   289              for s in streams:
   290                  index = s["index"]
   291                  label = f"{ctx.rel(vp)} audio {index}"
   292                  wav, stem = tmp / f"a{k}-{index}.wav", tmp / f"a{k}-{index}-tr"
   293                  a = ctx.sh(["ffmpeg", "-nostdin", "-loglevel", "error", "-xerror", "-y", "-i", str(vp), "-map", f"0:{index}", "-vn", "-ar", "16000", "-ac", "1", str(wav)], timeout=120, cache=False)
   294                  w = ctx.sh([shutil.which("whisper-cli") or "/opt/homebrew/bin/whisper-cli", "-m", model, "-f", str(wav), "-l", "en", "-np", "-otxt", "-oj", "-of", str(stem)], timeout=240, cache=False) if a.ok else a
   295                  tx = stem.with_suffix(".txt").read_text(errors="replace") if w.ok and stem.with_suffix(".txt").is_file() else None
   296                  if tx is not None and not tx.strip():
   297                      try:
   298                          report = json.loads(stem.with_suffix(".json").read_text())
   299                      except (OSError, ValueError):
   300                          report = None
   301                      if not isinstance(report, dict) or report.get("transcription") != []:
   302                          tx = None
   303                  if tx is None:
   304                      tr_bad.append(label)
   305                      continue
   306                  transcribed += 1
   307                  if (not name_ok and name_in(tx, names)) or (not price_ok and PRICE.search(tx)):
   308                      th.append(f"{label}: {tx.strip()[:60]!r}")
   309          parts.append(("own transcript of every shipped video and audio file's audio tracks (whisper-cli here) holds no withheld name and no price", bool(dv) and bool(vids) and transcribed == required and not tr_bad and not th,
   310                        f"{len(vids)} videos, {len(audio)} audio files, {transcribed}/{required} transcripts; failed {tr_bad[:3]}; hits {th[:2]}"))
   311          # own planted test: a frame that shows a name and a price must be caught by this check's scanner, a plain frame must not
   312          draw_py = ("import sys\nfrom PIL import Image, ImageDraw, ImageFont\nim = Image.new('RGBA', (1080, 400), (0, 0, 0, 255))\n"
   313                     "ImageDraw.Draw(im).text((30, 150), sys.argv[1], fill='white', font=ImageFont.truetype(sys.argv[3], 64))\nim.save(sys.argv[2])\n")
   314          (tmp / "draw.py").write_text(draw_py)
   315          draw_bad = []
   316  
   317          def drawn(txt, out):
   318              # the verifier's own interpreter (it carries Pillow); no package download, nothing written outside the temp folder
   319              d = ctx.sh([sys.executable, "-I", "-B", str(tmp / "draw.py"), txt, str(out), FONT], timeout=60, cache=False)
   320              if not d.ok or not out.is_file():
   321                  draw_bad.append(out.name)
   322                  return ""
   323              c = ctx.sh([TESS, str(out), "-", "--psm", "11"], timeout=60, cache=False)
   324              if not c.ok:
   325                  draw_bad.append(f"ocr {out.name}")
   326              return c.out if c.ok else ""
   327          planted = drawn(f"{FAKE} from $29 per month", tmp / "planted.png")
   328          yen = drawn("¥2900", tmp / "yen.png")
   329          control = drawn("Day one. We start anyway.", tmp / "control.png")
   330          throughput = drawn("Thirty per hour.", tmp / "throughput.png")
   331          caught = name_in(planted, [FAKE]) and bool(PRICE.search(planted)) and bool(PRICE.search(yen))
   332          parts.append(("planted test: frames drawn here with a name and dollar/yen prices are caught; plain and throughput frames are not",
   333                        not draw_bad and caught and not PRICE.search(control) and not name_in(control, [FAKE]) and "thirty per hour" in throughput.lower() and not PRICE.search(throughput),
   334                        f"planted read {re.sub(chr(10), ' ', planted.strip())[:50]!r}; yen {yen.strip()[:20]!r}; control {control.strip()[:40]!r}; throughput {throughput.strip()[:30]!r}; failed {draw_bad}"))
   335          # planted QC test, run here on the production code: a temp brand.json withholds a made-up name; a 3 s cut of v1 with the
   336          # name burned in goes through the QC OCR gate (hg7.ocr_gate) and QC rule 6 (qc.checks.rules); the clean cut is the control
   337          qc_ok, qc_detail = False, ""
   338          try:
   339              sys.path.insert(0, str(ctx.root / "06-templates" / "motion" / "_tools"))
   340              import hg7
   341              from qc import checks as ck
   342              hg7 = bounded_gate(ctx, hg7)
   343              bd = tmp / "brand"
   344              bd.mkdir()
   345              shutil.copyfile(ctx.path("05-brand/claims.md"), bd / "claims.md")
   346              tb = dict(b, name=None, product_name=None, name_candidates=[FAKE], name_approved=False)
   347              (bd / "brand.json").write_text(json.dumps(tb), encoding="utf-8")
   348              pol = hg7.load_policy(str(bd / "brand.json"), str(bd / "claims.md"))
   349              v1 = ctx.path(daylib.rel("v1", "final-9x16.mp4"))
   350              ov = tmp / "overlay.png"
   351              d = ctx.sh([sys.executable, "-I", "-B", str(tmp / "draw.py"), FAKE, str(ov), FONT], timeout=60, cache=False)
   352              clean, cut = tmp / "clean.mp4", tmp / "planted-cut.mp4"
   353              c1 = ctx.sh(["ffmpeg", "-nostdin", "-loglevel", "error", "-y", "-ss", "4", "-t", "3", "-i", str(v1), "-an", "-c:v", "libx264", "-preset", "veryfast", "-crf", "16", str(clean)], timeout=120, cache=False)
   354              c2 = ctx.sh(["ffmpeg", "-nostdin", "-loglevel", "error", "-y", "-i", str(clean), "-i", str(ov), "-filter_complex", "[0:v][1:v]overlay=0:900", "-an", "-c:v", "libx264",
   355                           "-preset", "veryfast", "-crf", "16", str(cut)], timeout=120, cache=False) if d.ok and c1.ok else c1
   356              if not (d.ok and c1.ok and c2.ok):
   357                  raise RuntimeError("could not build the planted cut")
   358              f_bad, n_bad, ocr_name = hg7.ocr_gate(cut, pol, every_s=1.0, workdir=tmp / "qc-bad")
   359              f_ok, n_ok, _ = hg7.ocr_gate(clean, pol, every_s=1.0, workdir=tmp / "qc-ok")
   360              nb = [f for f in f_bad if "withheld product name" in f]
   361              no = [f for f in f_ok if "withheld product name" in f]
   362              pk = ctx.path(daylib.rel("v1"))
   363              inputs = json.loads((pk / "inputs.json").read_text())
   364              rights = json.loads((pk / "rights.json").read_text())
   365              red = json.loads((pk / "redactions.json").read_text())
   366              base_texts = [("hook", str(inputs.get("hook") or ""))] + [(f"line {l.get('id')}", str(l.get("text") or "")) for l in (inputs.get("script") or {}).get("lines", [])]
   367  
   368              def rule6(extra, frames_found):
   369                  chks, _ = ck.rules(base_texts + extra, brand_path=bd / "brand.json", claims_path=bd / "claims.md", frame_findings=frames_found, frames_checked=n_bad,
   370                                     sensitive=red, rights=rights, ai_generated=bool(inputs.get("ai_generated")), rehearsal=bool(rights.get("internal_rehearsal")),
   371                                     postable=False, consent=None, script=inputs.get("script") or {}, code_root=ctx.root / "03-pipelines")
   372                  return next(x for x in chks if x["id"] == "rules.name")["pass"]
   373              r_cap = rule6([("caption", f"We chose the name {FAKE} for it.")], [])
   374              r_split = rule6([("cue 1", FAKE.split()[0]), ("cue 2", FAKE.split()[1])], []) if hg7.scan_texts([("cue 1", FAKE.split()[0]), ("cue 2", FAKE.split()[1])], pol) else True
   375              r_frame = rule6([], nb)
   376              r_ctl = rule6([], no)
   377              qc_ok = ocr_name == "tesseract" and n_bad >= 2 and bool(nb) and not no and r_cap is False and r_frame is False and r_ctl is True
   378              qc_detail = f"planted cut {n_bad} frames, {len(nb)} name findings; control {len(no)}; rule 6 caption {r_cap}, frame {r_frame}, control {r_ctl}; split cues {r_split} (info: production rule 6 scans texts one by one; this check's own joined cue scan covers split names)"
   379          except Exception as exc:
   380              qc_detail = f"planted QC test could not run: {type(exc).__name__}: {str(exc)[:80]}"
   381          parts.append(("planted QC test run here: a cut with a withheld name burned in and a caption naming it both fail QC rule 6; the clean cut passes", qc_ok, qc_detail))
   382          c = ctx.sh([sys.executable, "-I", "-B", str(ctx.path("06-templates/motion/_tools/mb")), "lint-copy"], timeout=120, cwd=tmp)
   383          parts.append(("motion block defaults hold no banned claim and no price (mb lint-copy)", c.ok and "PASS" in c.out, c.out.strip()[-80:]))
   384  
   385          def test_sh(argv, **kw):
   386              # Preserve checklib's test requirements; contain dependency and test caches, including nested uv calls.
   387              return ctx.sh(argv, cwd=tmp, env={"TMPDIR": str(tmp), "UV_CACHE_DIR": str(tmp / "uv-cache"),
   388                            "UV_PYTHON_INSTALL_DIR": str(tmp / "python"), "XDG_CACHE_HOME": str(tmp / "cache"),
   389                            "PYTHONDONTWRITEBYTECODE": "1", "PYTHONPATH": str(ctx.root / "03-pipelines")}, **kw)
   390          parts.append(checklib.pytest_part(SimpleNamespace(sh=test_sh), "pytest 03-pipelines/qc/tests (name and price rules, withheld names)",
   391                                            str(ctx.path("03-pipelines/qc/tests")), min_tests=10, extra=("--basetemp", str(tmp / "pytest")), require=QC_NAME_REQUIRED))
   392      finally:
   393          checklib.rmtree(tmp)
   394      for v in daylib.versions(ctx):
   395          qc = daylib.qc_for(ctx, v)
   396          ents = [e for e in checklib.qc_checks(qc, "D6") if e.get("id") in ("rules.name", "rules.price")]
   397          same = bool(ctx.sha(daylib.rel(v, "final-9x16.mp4"))) and qc.get("sha256") == ctx.sha(daylib.rel(v, "final-9x16.mp4"))
   398          parts.append((f"{v} qc.json rules.name and rules.price pass and the qc.json is about the final bytes on disk", same and len(ents) == 2 and all(e.get("pass") for e in ents),
   399                        f"{len(ents)} entries; qc sha matches final {same}"))
   400      if monotonic() >= ctx.until:
   401          parts.append(("HG7 evidence collection completed within the driver limit", False, "time budget exhausted; evidence incomplete"))
   402      return ctx.all_of(parts)

 succeeded in 26ms:
01-plan/RUBRIC.md:30:| HG7 | No unapproved name or price | No product name or price renders while `name_approved` or `price_approved` is false in `05-brand/brand.json`. A planted test cut with a name must fail QC. | `A/checks/HG7.json` | CMD (OCR plus transcript scan plus planted test) |
01-plan/RUBRIC.md:85:| E3 | 1 | Name and price render only when `name_approved` and `price_approved` are true. The planted-name test (HG7) fails QC on the unapproved path. Canvas-made claims carry a project ID, export receipt and tool trace, or the claim is absent. | `A/checks/E3.json` | CMD |
08-audit/findings.jsonl:69:{"fix":"New `_tools/hg7.py`: `load_policy`, `scan_text`, `scan_texts` (also scans the joined caption text, so a name split over cues is caught, and a punctuation-disguised name), `ocr_gate`. `build.py validate_plan` runs it over hook, every cue, every block var and every default before anything is written. ","id":"P05-B1","package":"P05","severity":"BLOCK","source":"08-audit/reviews/P05-fixes.md",
08-audit/findings.jsonl:115:{"fix":"`build.beat_problems` runs HG7 (price, withheld name, banned phrases) over every beat string, alt text and layout variable before any file is written; `BuildRefused` makes `cmd_build` exit 1. After rendering, a post-render QC (`build-qc.json`) checks bounds and overflow on the real DOM.","id":"P07-B4","package":"P07","severity":"BLOCK","source":"08-audit/reviews/P07-fixes.md","status":"fix
08-audit/findings.jsonl:124:{"fix":"The CSS gate multiplies in opacity and alpha; `pixels.run_contrast` measures the PNG itself (97th percentile text pixel against the median of a ring around the run), so gradients and glows count. `check_ocr` reads each PNG with tesseract and requires the headline, no extra number and no HG7 term.","id":"P07-W6","package":"P07","severity":"WARN","source":"08-audit/reviews/P07-fixes.md","sta
08-audit/findings.jsonl:134:{"fix":"`qc.version_checks` runs the same artifact checks on v1 and v2 (ids prefixed `v2.`): container, loudness, label, safe zone, HG7 frames, record hash, media, fidelity, claims.","id":"P08-B4","package":"P08","severity":"BLOCK","source":"08-audit/reviews/P08-fixes.md","status":"fixed","title":"`qc.py:73` v2 got no HG7 frame scan, safe-zone check, record-hash check or claims validation.","verdi
08-audit/findings.jsonl:135:{"fix":"All checks go through `procs` (cleaned env). `tick.post_request` was also moved to `procs.run`.","id":"P08-B5","package":"P08","severity":"BLOCK","source":"08-audit/reviews/P08-fixes.md","status":"fixed","title":"`checks.py:199` HG7 OCR ran ffmpeg and tesseract with the inherited environment (HG4).","verdict":"Real."}
08-audit/findings.jsonl:476:{"file":"08-audit/checks/HG7.py","finding_ids":["R141","R702"],"fix":"A price now needs money context: a currency sign or word next to a number, or a number over a period ('29/mo'). The text scan reads the hook field in place of the whole inputs.json, and names match as whole words or as a squashed run of 4 or more characters, as in the hg7 QC rule.","id":"P13-HGb-7.1","package":"P13","severity":"
08-audit/findings.jsonl:477:{"file":"08-audit/checks/HG7.py","finding_ids":["R330"],"fix":"Names that normalise to fewer than 2 characters (for example '---') are no longer used as needles and now fail the brand part. Requiring a name while name_approved is false is wrong: brand.json legitimately has no name yet (name_gate puts names under discussion in name_candidates), and the planted tests prove the scanners work.","id":"
08-audit/findings.jsonl:478:{"file":"08-audit/checks/HG7.py","finding_ids":["R144","R692","R511"],"fix":"OCR at 1 fps now covers every shipped mp4 under O (all Day 1 finals and every product film; proxies, original excerpts and seeded fixtures are skipped), plus stills/*.png and each version's cover.png, in parallel with 8 workers. R511's audio half is fixed in 7.5.","id":"P13-HGb-7.3","package":"P13","severity":"BLOCK","sou
08-audit/findings.jsonl:479:{"file":"08-audit/checks/HG7.py","finding_ids":["R145","R332","R518","R691"],"fix":"Any nonzero ffmpeg decode, a video that yields no frames, or a nonzero tesseract exit (on production frames and on the planted frames) now fails the part and is named in the detail.","id":"P13-HGb-7.4","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-HGb.md; 08-audit/checks/re
08-audit/findings.jsonl:480:{"file":"08-audit/checks/HG7.py","finding_ids":["R142"],"fix":"Each Day 1 final's audio is now transcribed with whisper-cli and the pipeline's pinned model (cut.common.whisper_model) into the temp folder, then scanned for names and prices. A failed or empty transcript fails the part. Product films carry only a music bed and are not transcribed.","id":"P13-HGb-7.5","package":"P13","severity":"BLOCK
08-audit/findings.jsonl:481:{"file":"08-audit/checks/HG7.py","finding_ids":["R143"],"fix":"captions.vtt is now parsed to cue text only (header, timestamps, cue numbers and tags dropped) and joined with spaces before the name and price scan.","id":"P13-HGb-7.6","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-HGb.md","status":"fixed","title":"Raw VTT scan lets a name split across cues sl
08-audit/findings.jsonl:482:{"file":"08-audit/checks/HG7.py","finding_ids":["R153","R341","R522"],"fix":"The planted frames are now drawn with the verifier's own interpreter (sys.executable -I, which has Pillow), with no uv, download or cache write. A failed draw fails the part. Still open outside this file: the uv calls in checklib.pytest_part and in bin/engine itself (needs: 03-pipelines/verify/checklib.py and bin/engine).
08-audit/findings.jsonl:483:{"file":"08-audit/checks/HG7.py","finding_ids":["R146","R516","R331","R693"],"fix":"The check now builds its own test in the temp folder: a brand.json withholding a made-up name, and a 3 s cut of v1 with the name burned in plus a clean control. Both go through the production QC OCR gate (hg7.ocr_gate, psm 11) and QC rule 6 (qc.checks.rules). The planted cut and a planted caption must fail rule 6, 
08-audit/findings.jsonl:484:{"file":"08-audit/checks/HG7.py","finding_ids":["R517"],"fix":"Each version's qc.json sha256 must now equal the re-hashed final-9x16.mp4 before its rules.name and rules.price entries count.","id":"P13-HGb-7.9","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-deepseek-HGb.md","status":"fixed","title":"qc.json rules.name/rules.price are accepted without binding 
08-audit/findings.jsonl:560:{"file":"03-pipelines/verify/checklib.py","finding_ids":["R560"],"fix":"checklib.pytest_part(..., require=) requires each named test to have run and PASSED (skipped, xfailed, deselected, errored or missing all fail). B1 B2 B3 B4 B5 D8 E3 HG2 HG7 I3 pass their *_REQUIRED tuples. Tests: PytestPartTests incl. test_every_row_that_runs_pytest_names_its_tests.","id":"P13-CL-4","package":"P13","severity"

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
exec
/bin/zsh -lc 'ls -a .. 03-pipelines/verify 08-audit/checks 03-pipelines/qc/tests' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
..:
.
..
.claude
.git
.gitignore
AGENTS.md
BRIEF.md
CLAUDE.md
README.md
canvas
docs
market
marketing-engine
meeting
plane
plans
research
sell
tools

03-pipelines/qc/tests:
.
..
__init__.py
__pycache__
test_checks.py
test_tick.py

03-pipelines/verify:
.
..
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
.
..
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
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py /Users/zero-suminc./.codex/skills/karpathy-guidelines/SKILL.md' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py /Users/zero-suminc./.codex/plugins/cache/openai-curated-remote/superpowers/7.0.1/skills/using-superpowers/SKILL.md' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 27ms:
     1  ---
     2  name: karpathy-guidelines
     3  description: Behavioral guidelines to reduce common LLM coding mistakes. Use when writing, reviewing, or refactoring code to avoid overcomplication, make surgical changes, surface assumptions, and define verifiable success criteria.
     4  license: MIT
     5  ---
     6  
     7  # Karpathy Guidelines
     8  
     9  Behavioral guidelines to reduce common LLM coding mistakes, derived from [Andrej Karpathy's observations](https://x.com/karpathy/status/[masked:19]) on LLM coding pitfalls.
    10  
    11  **Tradeoff:** These guidelines bias toward caution over speed. For trivial tasks, use judgment.
    12  
    13  ## 1. Think Before Coding
    14  
    15  **Don't assume. Don't hide confusion. Surface tradeoffs.**
    16  
    17  Before implementing:
    18  - State your assumptions explicitly. If uncertain, ask.
    19  - If multiple interpretations exist, present them - don't pick silently.
    20  - If a simpler approach exists, say so. Push back when warranted.
    21  - If something is unclear, stop. Name what's confusing. Ask.
    22  
    23  ## 2. Simplicity First
    24  
    25  **Minimum code that solves the problem. Nothing speculative.**
    26  
    27  - No features beyond what was asked.
    28  - No abstractions for single-use code.
    29  - No "flexibility" or "configurability" that wasn't requested.
    30  - No error handling for impossible scenarios.
    31  - If you write 200 lines and it could be 50, rewrite it.
    32  
    33  Ask yourself: "Would a senior engineer say this is overcomplicated?" If yes, simplify.
    34  
    35  ## 3. Surgical Changes
    36  
    37  **Touch only what you must. Clean up only your own mess.**
    38  
    39  When editing existing code:
    40  - Don't "improve" adjacent code, comments, or formatting.
    41  - Don't refactor things that aren't broken.
    42  - Match existing style, even if you'd do it differently.
    43  - If you notice unrelated dead code, mention it - don't delete it.
    44  
    45  When your changes create orphans:
    46  - Remove imports/variables/functions that YOUR changes made unused.
    47  - Don't remove pre-existing dead code unless asked.
    48  
    49  The test: Every changed line should trace directly to the user's request.
    50  
    51  ## 4. Goal-Driven Execution
    52  
    53  **Define success criteria. Loop until verified.**
    54  
    55  Transform tasks into verifiable goals:
    56  - "Add validation" → "Write tests for invalid inputs, then make them pass"
    57  - "Fix the bug" → "Write a test that reproduces it, then make it pass"
    58  - "Refactor X" → "Ensure tests pass before and after"
    59  
    60  For multi-step tasks, state a brief plan:
    61  ```
    62  1. [Step] → verify: [check]
    63  2. [Step] → verify: [check]
    64  3. [Step] → verify: [check]
    65  ```
    66  
    67  Strong success criteria let you loop independently. Weak criteria ("make it work") require constant clarification.

exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 08-audit/findings.jsonl 465 490' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc "python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py --grep 'marketing.engine|zs-agent-business|HG7' /Users/zero-suminc./.codex/memories/MEMORY.md" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 34ms:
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

 succeeded in 25ms:
 succeeded in 34ms:
   465  {"file":"08-audit/checks/HG5.py","finding_ids":["R513","R135"],"fix":"An evidence path is excluded only when it resolves inside 07-outputs/acceptance-01/day01/seeded/ with no '..'. Any other declared path (for example v1/final-9x16.mp4) stays in the rights scan.","id":"P13-HGb-5.2","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-deepseek-HGb.md; 08-audit/checks/reviews/transcripts/round1-HGb.md","status":"fixed","title":"Any path listed as evidence in seeded-tests.json skips the rights check","verdict":"Real"}
   466  {"file":"08-audit/checks/HG5.py","finding_ids":["R339","R136","R700"],"fix":"inputs must be a non-empty list of non-blank strings, and the other fields must be non-blank strings. A path must exist exactly; a glob runs only when the input itself writes '*'; '..' is refused; BRIEF.md is now checked. The lookup in the enclosing repo stays, because sell/, research/ and BRIEF.md really live one level above the engine root.","id":"P13-HGb-5.3","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-carbon-HGb.md; 08-audit/checks/reviews/transcripts/round1-HGb.md; 08-audit/checks/reviews/transcripts/audit-grok-HGb.md","status":"fixed","title":"Input validation: prefix glob, non-list or blank fields, and BRIEF.md skipped","verdict":"Real"}
   467  {"file":"08-audit/checks/HG5.py","finding_ids":["R338","R696"],"fix":"The regex is now grouped (not ... post/publish, a whole-word 'internal' or 'never posted'). A scope that also says it may be posted (approved/ready/cleared to post, post to the grid/feed/...) fails. A manifest with no postable key is still accepted: the aeo, email, product and learning manifests have no such key, and the rubric does not ask for it, so requiring it would fail valid packs.","id":"P13-HGb-5.4","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-carbon-HGb.md; 08-audit/checks/reviews/transcripts/audit-grok-HGb.md","status":"fixed","title":"Rehearsal scope regex accepts any 'internal', even 'internal, approved to post'","verdict":"Real"}
   468  {"file":"08-audit/checks/HG5.py","finding_ids":["R521","R701","R342"],"fix":"The check now requires v1 and v2 and loops over daylib.versions(ctx). A negated 'no Higgsfield' no longer triggers the job-ID rule. R342's eml and seeded points are fixed in 5.1 and 5.2. Comparing manifest.rights to rights.json is not asked by HG5.","id":"P13-HGb-5.5","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-deepseek-HGb.md; 08-audit/checks/reviews/transcripts/audit-grok-HGb.md; 08-audit/checks/reviews/transcripts/audit-carbon-HGb.md","status":"fixed","title":"Hardcoded v1-v3 loop fails a valid two-version pack","verdict":"Real"}
   469  {"file":"08-audit/checks/HG6.py","finding_ids":["R512","R139","R688"],"fix":"When a pack's rights declare a filmed or recorded person, the Day 1 frames are asked whether a person looks AI-generated. When the rights say no person was recorded (as today), any person still fails. The Day 1 UI question was not added: the footage is a real terminal screen replay, and HG6 bans generated screens, not captured ones.","id":"P13-HGb-6.1","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-deepseek-HGb.md; 08-audit/checks/reviews/transcripts/round1-HGb.md; 08-audit/checks/reviews/transcripts/audit-grok-HGb.md","status":"fixed","title":"Day 1 frame question rejects any real person, not only a generated one","verdict":"Real"}
   470  {"file":"08-audit/checks/HG6.py","finding_ids":["R694"],"fix":"The manifest, intent and weekly-cap credits must each be a real number (not bool) before they are compared for equality.","id":"P13-HGb-6.2","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-grok-HGb.md","status":"fixed","title":"Missing credits compare equal (None == None == None)","verdict":"Real"}
   471  {"file":"08-audit/checks/HG6.py","finding_ids":["R137","R328","R510"],"fix":"Five frames spread over each generated clip are now decoded from clip.mp4 into a temp folder with ffmpeg. A failed decode fails the part, and each frame gets a fresh person-and-UI Jev call. The recorded-frame part also fails a missing png_sha256.","id":"P13-HGb-6.3","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-HGb.md; 08-audit/checks/reviews/transcripts/audit-carbon-HGb.md; 08-audit/checks/reviews/transcripts/audit-deepseek-HGb.md","status":"fixed","title":"Fresh Jev runs on saved PNGs, not on frames decoded from the clip","verdict":"Real"}
   472  {"file":"08-audit/checks/HG6.py","finding_ids":["R689","R138","R329"],"fix":"The check now scans every generated clip under assets/generated (a folder with job.json) on 5 decoded frames, and every Day 1 version on 4 frames. Every Higgsfield job named in any manifest under O must be one of the scanned clips. Product films and stills are code-rendered with real dashboard captures; their only generated material is that b-roll, which is scanned at source. Jev calls are bounded (5 per clip, 4 per version) and run in parallel.","id":"P13-HGb-6.4","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-grok-HGb.md; 08-audit/checks/reviews/transcripts/round1-HGb.md; 08-audit/checks/reviews/transcripts/audit-carbon-HGb.md","status":"fixed","title":"Visual scan covers only broll-01 frames 1/3/5 and v1","verdict":"Real"}
   473  {"file":"08-audit/checks/HG6.py","finding_ids":["R340","R695"],"fix":"Positive markers are now matched (synthetic voice, text-to-speech, TTS, ElevenLabs, AI narration, cloned voice and similar), after negated phrases ('no synthetic voice') are removed. Each postable Day 1 final is probed with ffprobe; one with an audio stream must state a recorded voice in its rights line. The credits None case is fixed in 6.2.","id":"P13-HGb-6.5","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-carbon-HGb.md; 08-audit/checks/reviews/transcripts/audit-grok-HGb.md","status":"fixed","title":"Synthetic-voice detection keys on the bare word 'voice'","verdict":"Real"}
   474  {"file":"08-audit/checks/HG6.py","finding_ids":["R140"],"fix":"The cut pipeline now measures audio provenance (cut/provenance.py): the 20 ms loudness envelope of the source audio is correlated (Pearson, best lag within 0.25 s) with the synthetic master (macOS say) recorded in assets/raw/day-01/source.json, the master's sha256 is checked, and the result is written to render.json (audio_provenance). HG6 runs the same measurement again on the raw source, requires the matched voice to be 'synthetic' when the master matches, runs a reversed-master negative control that must not match, compares with render.json and the final's sha256, and checks that the declared voice, ai_generated and postable agree with the measured voice. A recorded human voice is still a claim a person confirms (no voice classifier exists); unit tests in cut/tests/test_provenance.py include a negative control.","id":"P13-HGb-6.6","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-HGb.md","status":"fixed","title":"Audio provenance is not measured independently of the rights line","verdict":"Real"}
   475  {"file":"08-audit/checks/HG6.py","finding_ids":["R515"],"fix":"HG6 bans generated voice in shipped files. A pack marked postable false is an internal_rehearsal, not shipped, which matches RUBRIC.md's rehearsal labelling. Requiring no TTS there would fail the designed acceptance-01 rehearsal.","id":"P13-HGb-6.7","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-deepseek-HGb.md","status":"false","title":"A declared synthetic-voice pack marked not postable passes","verdict":"False positive"}
   476  {"file":"08-audit/checks/HG7.py","finding_ids":["R141","R702"],"fix":"A price now needs money context: a currency sign or word next to a number, or a number over a period ('29/mo'). The text scan reads the hook field in place of the whole inputs.json, and names match as whole words or as a squashed run of 4 or more characters, as in the hg7 QC rule.","id":"P13-HGb-7.1","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-HGb.md; 08-audit/checks/reviews/transcripts/audit-grok-HGb.md","status":"fixed","title":"Price regex matches 'per month' with no amount; inputs.json and substring name hits","verdict":"Real"}
   477  {"file":"08-audit/checks/HG7.py","finding_ids":["R330"],"fix":"Names that normalise to fewer than 2 characters (for example '---') are no longer used as needles and now fail the brand part. Requiring a name while name_approved is false is wrong: brand.json legitimately has no name yet (name_gate puts names under discussion in name_candidates), and the planted tests prove the scanners work.","id":"P13-HGb-7.2","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-carbon-HGb.md","status":"fixed","title":"Empty or punctuation-only withheld-name list","verdict":"Real"}
   478  {"file":"08-audit/checks/HG7.py","finding_ids":["R144","R692","R511"],"fix":"OCR at 1 fps now covers every shipped mp4 under O (all Day 1 finals and every product film; proxies, original excerpts and seeded fixtures are skipped), plus stills/*.png and each version's cover.png, in parallel with 8 workers. R511's audio half is fixed in 7.5.","id":"P13-HGb-7.3","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-HGb.md; 08-audit/checks/reviews/transcripts/audit-grok-HGb.md; 08-audit/checks/reviews/transcripts/audit-deepseek-HGb.md","status":"fixed","title":"OCR reads only v1; other renders are never checked","verdict":"Real"}
   479  {"file":"08-audit/checks/HG7.py","finding_ids":["R145","R332","R518","R691"],"fix":"Any nonzero ffmpeg decode, a video that yields no frames, or a nonzero tesseract exit (on production frames and on the planted frames) now fails the part and is named in the detail.","id":"P13-HGb-7.4","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-HGb.md; 08-audit/checks/reviews/transcripts/audit-carbon-HGb.md; 08-audit/checks/reviews/transcripts/audit-deepseek-HGb.md; 08-audit/checks/reviews/transcripts/audit-grok-HGb.md","status":"fixed","title":"A failed tesseract or ffmpeg run reads as a clean frame","verdict":"Real"}
   480  {"file":"08-audit/checks/HG7.py","finding_ids":["R142"],"fix":"Each Day 1 final's audio is now transcribed with whisper-cli and the pipeline's pinned model (cut.common.whisper_model) into the temp folder, then scanned for names and prices. A failed or empty transcript fails the part. Product films carry only a music bed and are not transcribed.","id":"P13-HGb-7.5","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-HGb.md","status":"fixed","title":"No fresh transcript of shipped audio","verdict":"Real"}
   481  {"file":"08-audit/checks/HG7.py","finding_ids":["R143"],"fix":"captions.vtt is now parsed to cue text only (header, timestamps, cue numbers and tags dropped) and joined with spaces before the name and price scan.","id":"P13-HGb-7.6","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-HGb.md","status":"fixed","title":"Raw VTT scan lets a name split across cues slip through","verdict":"Real"}
   482  {"file":"08-audit/checks/HG7.py","finding_ids":["R153","R341","R522"],"fix":"The planted frames are now drawn with the verifier's own interpreter (sys.executable -I, which has Pillow), with no uv, download or cache write. A failed draw fails the part. Still open outside this file: the uv calls in checklib.pytest_part and in bin/engine itself (needs: 03-pipelines/verify/checklib.py and bin/engine).","id":"P13-HGb-7.7","package":"P13","severity":"WARN","source":"08-audit/checks/reviews/transcripts/round1-HGb.md; 08-audit/checks/reviews/transcripts/audit-carbon-HGb.md; 08-audit/checks/reviews/transcripts/audit-deepseek-HGb.md","status":"fixed","title":"uv run --with pillow writes outside the temp folder and is unchecked","verdict":"Real"}
   483  {"file":"08-audit/checks/HG7.py","finding_ids":["R146","R516","R331","R693"],"fix":"The check now builds its own test in the temp folder: a brand.json withholding a made-up name, and a 3 s cut of v1 with the name burned in plus a clean control. Both go through the production QC OCR gate (hg7.ocr_gate, psm 11) and QC rule 6 (qc.checks.rules). The planted cut and a planted caption must fail rule 6, and the clean cut must pass. The seeded-tests.json read is removed. Run result: the planted cut gave 3 frames and 3 name findings, the control 0. Side finding: production rule 6 scans each text alone, so a name split over two cues passes QC (needs: 03-pipelines/qc/checks.py rules(): scan with hg7.scan_texts so joined text is checked). HG7's own joined cue scan (7.6) covers this for shipped packs, so the split result is reported in the detail only.","id":"P13-HGb-7.8","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-HGb.md; 08-audit/checks/reviews/transcripts/audit-deepseek-HGb.md; 08-audit/checks/reviews/transcripts/audit-carbon-HGb.md; 08-audit/checks/reviews/transcripts/audit-grok-HGb.md","status":"fixed","title":"Planted-name QC test trusts stored booleans in seeded-tests.json","verdict":"Real"}
   484  {"file":"08-audit/checks/HG7.py","finding_ids":["R517"],"fix":"Each version's qc.json sha256 must now equal the re-hashed final-9x16.mp4 before its rules.name and rules.price entries count.","id":"P13-HGb-7.9","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-deepseek-HGb.md","status":"fixed","title":"qc.json rules.name/rules.price are accepted without binding them to the final's bytes","verdict":"Real"}
   485  {"file":"08-audit/checks/HG8.py","finding_ids":["R337"],"fix":"The loaded rows must now equal every ID in RUBRIC.md, and an HG9.json or I4.json on disk before those checks run fails as a leftover. cleared == [] stays valid: it is the run starting from an already empty A/. A partial run already fails because sh.rows is always the full rubric. The O/ half is in 8.1. A standalone run of HG8 fails the full-run parts by design (0 of 43 rows recorded in that run).","id":"P13-HGb-8.2","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-carbon-HGb.md","status":"fixed","title":"Full-run detection accepts a trimmed row list and leftover late records","verdict":"Real"}
   486  {"file":"08-audit/checks/HG8.py","finding_ids":["R697"],"fix":"The live index may now trail the fresh rebuild only by the runs.jsonl lines created since the run started (created_at >= started), and never lead it.","id":"P13-HGb-8.3","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-grok-HGb.md","status":"fixed","title":"Live runs count may trail the rebuild by any amount","verdict":"Real"}
   487  {"file":"08-audit/checks/HG8.py","finding_ids":["R336"],"fix":"The db verify JSON is now parsed. It passes on counts_equal true with no differences, or on exit 1 where every difference is in runs and the bounded trail measure above holds. It also runs uncached.","id":"P13-HGb-8.4","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-carbon-HGb.md","status":"fixed","title":"engine db verify false-fails when runs.jsonl grows during the run","verdict":"Real"}
   488  {"file":"08-audit/checks/HG9.py","finding_ids":["R148"],"fix":"compile_findings counts every BLOCK/WARN/NIT bullet in the Sol final answer and adds an open '-unaccounted-' row for each one that has no fixes row (findings.py compile_findings, the _unaccounted calls). A missing fixes file therefore yields open BLOCKs.","id":"P13-HGb-9.1","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-HGb.md","status":"false","title":"Transcript BLOCKs vanish when the fixes file is missing","verdict":"False positive"}
   489  {"file":"08-audit/checks/HG9.py","finding_ids":["R149"],"fix":"The check now counts every non-empty line of findings.jsonl and requires it to equal both the strict JSON-object parse count and findings.read's row count, so a torn line fails.","id":"P13-HGb-9.2","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-HGb.md","status":"fixed","title":"Malformed findings.jsonl lines are silently dropped","verdict":"Real"}
   490  {"file":"08-audit/checks/HG9.py","finding_ids":["R334","R698"],"fix":"The review package set must now equal P01..P12 exactly. Each row must carry model_ok, read_only, exit 0 and final_answer (which compile_findings re-derives from the transcript) as well as complete and a matching transcript hash. R334's source-digest half is open in 9.3.","id":"P13-HGb-9.4","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-carbon-HGb.md; 08-audit/checks/reviews/transcripts/audit-grok-HGb.md","status":"fixed","title":"Review count is not tied to distinct packages P01-P12 or to the transcript facts","verdict":"Real"}

codex
I’m using the Karpathy review guidelines to focus on scoring errors and reproducible inputs. HG7 scans text, decoded frames and audio; I’m checking its parsers and test coverage for gaps.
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
exec
/bin/zsh -lc 'ls -a . 03-pipelines/verify/tests' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
.:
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

03-pipelines/verify/tests:
.
..
__init__.py
__pycache__
test_acceptance_core.py
test_acceptance_review.py
test_auth_run_css.py
test_core_review_fixes.py
test_decision_ticks.py
test_final_core_fixes.py
test_meta_refresh.py
test_review_evidence.py
test_review_regressions.py
test_session_html_resources.py
test_source_execution_confirmation.py
test_status_and_foreign_content.py
test_verifier_boundaries.py
test_verify.py

exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 03-pipelines/verify/daylib.py' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py ../BRIEF.md' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 01-plan/RUBRIC.md' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc "python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py --grep 'def |cache|environ|PYTHONDONT' 03-pipelines/verify/ctx.py 03-pipelines/verify/checklib.py 03-pipelines/verify/runner.py 03-pipelines/cut/common.py" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
hook: PreToolUse Completed
hook: PreToolUse Completed
 succeeded in 93ms:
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

 succeeded in 93ms:
     1  """Helpers for the Day 1 video checks (D1 to D8, HG5 to HG7): the pack folders and the checks that every version shares."""
     2  from __future__ import annotations
     3  
     4  import json
     5  import os
     6  from pathlib import Path
     7  
     8  from . import checklib
     9  
    10  DAY = "07-outputs/acceptance-01/day01"
    11  
    12  
    13  def versions(ctx) -> list[str]:
    14      base = ctx.O / "day01"
    15      return sorted(p.name for p in base.iterdir() if p.is_dir() and p.name.startswith("v")) if base.is_dir() else []
    16  
    17  
    18  def rel(v: str, name: str = "") -> str:
    19      return f"{DAY}/{v}/{name}".rstrip("/")
    20  
    21  
    22  def qc_for(ctx, v: str) -> dict:
    23      return ctx.json(rel(v, "qc.json"), {}) or {}
    24  
    25  
    26  # The qc.json entries each rubric needs (level "required"), pinned here by the verifier: deleting an entry, or flipping it to a
    27  # lower level, does not make a part pass. Each one is also bound to the final's SHA-256 through qc.json's own `sha256`.
    28  REQUIRED_QC = {
    29      "D1": ("container.audio", "container.bitrate", "container.codec", "container.duration", "container.fps", "container.profile",
    30             "container.proxy", "container.size", "container.watermark"),
    31      "D2": ("cuts.black", "cuts.dead_air", "cuts.end_hold", "cuts.freeze", "cuts.repeat", "cuts.silence", "cuts.word", "rhythm.visual"),
    32      "D3": ("captions.contrast", "captions.cues", "captions.font", "captions.last_sentence", "captions.lines", "captions.no_overlap",
    33             "captions.no_overlap_frames", "captions.ocr", "captions.offset", "captions.onset", "captions.safe_zone", "captions.schedule",
    34             "captions.vtt", "captions.wer"),
    35      "D4": ("ending.no_begging", "ending.question", "hook.day_label", "hook.first_frame", "hook.first_frame_content", "hook.first_word",
    36             "hook.visible", "hook.words"),
    37      "D5": ("audio.loudness", "audio.true_peak"),
    38  }
    39  
    40  
    41  # Where each pinned qc.json entry is re-measured by the verifier itself, from the render's bytes (the producer's `pass` bit is never
    42  # the evidence). Every id of REQUIRED_QC is listed; a test keeps the two in step, so a new required entry cannot be added without
    43  # naming the measurement that covers it. D1/D2/D4/D5 measure in their own check bodies; D3 measures in `caption_parts`.
    44  MEASURED = {
    45      "container.audio": "container_parts", "container.bitrate": "container_parts", "container.codec": "container_parts",
    46      "container.duration": "container_parts", "container.fps": "container_parts", "container.profile": "container_parts",
    47      "container.proxy": "container_parts", "container.size": "container_parts", "container.watermark": "D1 corner OCR",
    48      "cuts.black": "D2 blackdetect", "cuts.dead_air": "D2 silencedetect", "cuts.end_hold": "end_hold_part",
    49      "cuts.freeze": "D2 freezedetect", "cuts.repeat": "D2 take similarity", "cuts.silence": "D2 cut levels",
    50      "cuts.word": "D2 cut levels", "rhythm.visual": "D2 freezedetect",
    51      "captions.contrast": "capmeasure", "captions.cues": "D3 cue sanity", "captions.font": "capmeasure",
    52      "captions.last_sentence": "D3 last cue", "captions.lines": "capmeasure rows", "captions.no_overlap": "D3 cue overlap",
    53      "captions.no_overlap_frames": "capmeasure rows", "captions.ocr": "capmeasure tesseract", "captions.offset": "capmeasure onsets",
    54      "captions.onset": "capmeasure onsets", "captions.safe_zone": "capmeasure", "captions.schedule": "caption_file_parts",
    55      "captions.vtt": "caption_file_parts", "captions.wer": "D3 whisper",
    56      "ending.no_begging": "D4 text scan", "ending.question": "D4 script", "hook.day_label": "D4 OCR", "hook.first_frame": "D4 luma",
    57      "hook.first_frame_content": "D4 Jev frame 0", "hook.first_word": "D4 silencedetect", "hook.visible": "D4 OCR", "hook.words": "D4 hook text",
    58      "audio.loudness": "D5 ebur128", "audio.true_peak": "D5 ebur128",
    59  }
    60  
    61  
    62  def qc_part(ctx, v: str, *rubrics: str) -> tuple[str, bool, str]:
    63      """The pack's qc.json is a record the verifier does not trust as evidence (P13-CL-3, P13-daylib-qc). What this part checks:
    64        * every pinned required entry for these rubric codes is present at level required and bound to the final's SHA-256;
    65        * no producer entry reports a FAIL (a failed producer check is never ignored);
    66        * every pinned entry is one the verifier re-measures itself (MEASURED names where), so a producer `pass` is never what makes
    67          a property count: the measuring parts (container_parts, capmeasure, caption_file_parts, end_hold_part and the D1/D2/D4/D5
    68          bodies) decide that, and a producer `pass` that they contradict fails in them."""
    69      qc = qc_for(ctx, v)
    70      final = ctx.sha(rel(v, "final-9x16.mp4"))
    71      ok, bad = checklib.qc_ok(qc, *rubrics)
    72      n = len(checklib.qc_checks(qc, *rubrics))
    73      have = {c.get("id"): c for c in checklib.qc_checks(qc, *rubrics) if isinstance(c, dict)}
    74      need = [i for r in rubrics for i in REQUIRED_QC.get(r, ())]
    75      missing = [i for i in need if i not in have or have[i].get("level") != "required"]
    76      unmeasured = [i for i in need if i not in MEASURED]
    77      same = bool(final) and qc.get("sha256") == final
    78      return (f"{v} qc.json {'/'.join(rubrics)}: every pinned entry is present, bound to the final bytes, none reports a failure, and each one is re-measured here",
    79              ok and same and not missing and not unmeasured,
    80              f"{n} entries; qc sha matches final {same}; missing or not required {missing[:4]}; not re-measured here {unmeasured[:4]}; " + "; ".join(bad[:3]))
    81  
    82  
    83  def caption_file_parts(ctx, v: str) -> list[tuple[str, bool, str]]:
    84      """The caption entries of qc.json that are pure functions of files in the pack, recomputed here from those files: captions.vtt and
    85      the caption schedule, each against the cues of edl.json."""
    86      try:
    87          from cut import edl as edlmod
    88          from qc import checks as qck
    89          cues = edlmod.caption_cues(ctx.json(rel(v, "edl.json"), {}) or {})
    90          vtt = qck.vtt_check(ctx.text(rel(v, "captions.vtt")) or None, cues)
    91          sch = {c["id"]: c for c in qck.schedule_checks(ctx.json(rel(v, "caption-schedule.json"), None), cues)}
    92      except Exception as exc:  # noqa: BLE001 - a pack the verifier cannot read is not a pass
    93          why = f"{type(exc).__name__}: {str(exc)[:100]}"
    94          return [(f"{v} {k} recomputed here from the pack files", False, why) for k in ("captions.vtt", "caption schedule")]
    95      s1, s2 = sch.get("captions.schedule", {}), sch.get("captions.no_overlap", {})
    96      return [(f"{v} captions.vtt holds exactly the cue chunks of edl.json (text and times within 5 ms; recomputed here)", bool(vtt.get("pass")), str(vtt.get("value"))),
    97              (f"{v} caption-schedule.json holds exactly the cue words in order and no two chunks overlap (recomputed here)",
    98               bool(s1.get("pass")) and bool(s2.get("pass")), f"{s1.get('value')}; {s2.get('value')}")]
    99  
   100  
   101  def end_hold_part(ctx, v: str) -> tuple[str, bool, str]:
   102      """The end card holds at most 2.0 s after the last word: the render's probed duration minus edl.json's last_word_e."""
   103      end = float((ctx.json(rel(v, "edl.json"), {}) or {}).get("last_word_e", 0) or 0)
   104      dur = float(((checklib.probe(ctx, rel(v, "final-9x16.mp4")) or {}).get("format") or {}).get("duration", 0) or 0)
   105      tail = dur - end
   106      return (f"{v} the end card holds at most 2.0 s after the last word (probed duration minus edl last_word_e)", dur > 0 and end > 0 and 0 <= tail <= 2.0,
   107              f"duration {dur:.2f} s, last word ends {end:.2f} s, hold {tail:.2f} s")
   108  
   109  
   110  def caption_parts(ctx, v: str) -> list[tuple[str, bool, str]]:
   111      """RUBRIC D3 caption safe zone, font size, contrast and timing, measured here from the video and audio bytes
   112      (verify/capmeasure.py), not read from qc.json."""
   113      from . import capmeasure
   114      m = capmeasure.measure(ctx, v, rel(v, "final-9x16.mp4"), rel(v, "captions.vtt"))
   115      if not m.get("ok"):
   116          why = str(m.get("why"))
   117          return [(f"{v} {k} measured from the render here", False, why) for k in ("caption safe zone", "caption font size", "caption contrast", "caption rows", "caption OCR", "caption timing")]
   118      n = m["frames"]
   119      return [
   120          (f"{v} caption box inside the caption band in every one of {n} sampled frames (measured here from the pixels), with a caption in each",
   121           m["safe_zone"], f"outside {m['outside'][:2]}; no caption {m['no_caption_frames'][:3]}"),
   122          (f"{v} tallest one-line caption is 56 px or more at 1080 wide (measured here)", m["font"], f"{m['tallest_one_line']} px"),
   123          (f"{v} caption text contrast 4.5:1 or better against the 95th-percentile background in every sampled frame (measured here)", m["contrast"], f"worst {m['worst_contrast']}:1"),
   124          (f"{v} no sampled frame shows more than two caption rows (second-line and stale-chunk check, measured here)", m["rows_ok"], f"max rows {m['max_rows']}"),
   125          (f"{v} the caption on screen reads back as the cue's own text in {int(capmeasure.OCR_SHARE * 100)}% of sampled frames, with no other chunk's text (tesseract run here)",
   126           m["ocr"], f"{m['ocr_ok_share']} read back at {capmeasure.OCR_READ}; stray {[(r['t'], r['got']) for r in m['ocr_stray']]}"),
   127          (f"{v} captions start within 200 ms (95th percentile) and 80 ms (median) of the first voiced audio after a pause (measured here on a 10 ms loudness curve)",
   128           m["timing"], f"{m['onsets']} onsets; median {m['onset_median']}; p95 {m['onset_p95']}"),
   129      ]
   130  
   131  
   132  def container_parts(ctx, v: str) -> list[tuple[str, bool, str]]:
   133      f = rel(v, "final-9x16.mp4")
   134      pr = checklib.probe(ctx, f)
   135      out = []
   136      if not pr:
   137          return [(f"{v} ffprobe reads {f}", False, "ffprobe failed or file missing")]
   138      vs, au, fmt = checklib.video_stream(pr), checklib.audio_stream(pr), pr.get("format", {})
   139      fr = checklib.fps(vs)
   140      dur = float(fmt.get("duration", 0) or 0)
   141      br = float(fmt.get("bit_rate", 0) or 0) / 1e6
   142      out.append((f"{v} 1080x1920", (vs.get("width"), vs.get("height")) == (1080, 1920), f"{vs.get('width')}x{vs.get('height')}"))
   143      out.append((f"{v} H.264 High yuv420p", vs.get("codec_name") == "h264" and str(vs.get("profile", "")).lower() == "high" and vs.get("pix_fmt") == "yuv420p",
   144                  f"{vs.get('codec_name')} {vs.get('profile')} {vs.get('pix_fmt')}"))
   145      out.append((f"{v} constant 30 fps", vs.get("r_frame_rate") == "30/1" and vs.get("avg_frame_rate") == "30/1", f"r {vs.get('r_frame_rate')} avg {vs.get('avg_frame_rate')}"))
   146      out.append((f"{v} AAC 48 kHz", au.get("codec_name") == "aac" and str(au.get("sample_rate")) == "48000", f"{au.get('codec_name')} {au.get('sample_rate')}"))
   147      out.append((f"{v} 8-12 Mbps", 8.0 <= br <= 12.0, f"{br:.2f} Mbps"))
   148      out.append((f"{v} duration 20-45 s", 20 <= dur <= 45, f"{dur:.2f} s"))
   149      px = ctx.path(rel(v, "proxy-480.mp4"))
   150      ppr = checklib.probe(ctx, px) if px.is_file() else None
   151      pvs = checklib.video_stream(ppr) if ppr else {}
   152      psize = px.stat().st_size if px.is_file() else 0
   153      p480 = 480 in (pvs.get("width"), pvs.get("height"))
   154      out.append((f"{v} proxy-480.mp4 is a 480p video of 4 MB or less", bool(pvs) and p480 and 0 < psize <= 4_000_000,
   155                  f"{psize if px.is_file() else 'missing'} bytes; {pvs.get('width')}x{pvs.get('height')}" if px.is_file() else "missing"))
   156      man = ctx.json(rel(v, "manifest.json"), {}) or {}
   157      inputs = [i for i in (man.get("inputs") or []) if isinstance(i, dict)]
   158      root = Path(os.path.abspath(ctx.root))
   159      drift, roles = [], set()
   160      for i in inputs:
   161          path = str(i.get("path") or "")
   162          lex = Path(os.path.normpath(os.path.abspath(ctx.path(rel(v)) / path)))   # inside the repo by path; assets/ may be a link
   163          inside = root in lex.parents
   164          p = lex.resolve()
   165          if not path or not inside or not p.is_file() or ctx.sha(p) != i.get("sha256"):
   166              drift.append(path or "<no path>")
   167              continue
   168          roles.add(i.get("role"))
   169      need = {"source-footage", "script"}
   170      out.append((f"{v} original footage and script re-hash to the manifest", need <= roles and not drift,
   171                  f"{len(inputs)} inputs; roles hashed {sorted(r for r in roles if r)}; changed or outside the repo {drift}"))
   172      return out
   173  
   174  
   175  def human_tick_pending(ctx, what: str) -> list[str]:
   176      """The D6 private-content tick, re-verified through the gate ledger for the exact v1 final bytes (qc/tick.py
   177      verify_tick: registered request for this SHA-256, Slack card, current approval from an allowed person, audit row,
   178      clean cross-check and hash chain). A bare approvals.jsonl row does not clear it. Returns [] when the tick holds."""
   179      final = ctx.path(rel("v1", "final-9x16.mp4"))
   180      if not final.is_file():
   181          return [f"{what} (v1 final-9x16.mp4 is missing)"]
   182      try:
   183          from _lib.data import Store
   184          from gate import identity
   185          from qc.tick import verify_tick
   186          ctx.sha(final)
   187          res = verify_tick(final, Store(ctx.root), identity.load(ctx.root), rehearsal=False)
   188      except Exception as exc:  # noqa: BLE001 - an unreadable ledger is "not ticked"
   189          return [f"{what} (ledger not readable: {type(exc).__name__})"]
   190      return [] if res.get("ok") else [f"{what} (gate ledger: {'; '.join(res.get('reasons') or ['no approval'])[:200]})"]

 succeeded in 97ms:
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
    76  | D7 | 3 | Twelve motion blocks exist in `06-templates/motion/`, each with `block.html`, `params.schema.json`, `reference.json` naming a real reference, and five-frame PNGs (0/25/50/75/100%). Each passes `npx hyperframes@0.9.70 check`. No linear tween on UI elements. Blocks read tokens from `05-brand/brand.json`; changing one token and re-rendering changes every block (rebrand test). Day 1 uses at least six blocks. | `06-templates/motion/*/`, `A/checks/D7.json` | CMD plus PANEL (stills pack) |
    77  | D8 | 3 | Review pack complete: all files in SPEC 3.4 P4. `review.html` runs offline and lets a reviewer replay 2 s either side of each cut, see IG and TikTok overlay crops, read the nine rules, and enter "restore the word at 00:12". A change request produces `v2` in 10 minutes or less (a one-caption change in 5 or less), v1 stays intact, and the v1 approval fails on v2. Unfamiliar-reviewer test: proof shot, rights line and both captions found in 90 s or less (timed record). A killed render replays to one canonical file. | `O/day01/v1/`, `O/day01/v2/`, `A/checks/D8.json` | CMD plus HUMAN (timed test) |
    78  
    79  ## E. Product film (8)
    80  
    81  | ID | Pts | Observable check | Proof artefact | Judge |
    82  |---|---|---|---|---|
    83  | E1 | 3 | `film-16x9.mp4` (45-75 s), `vertical-9x16.mp4` (15-30 s) and a 1:1 render exist, pass the container and loudness checks of D1 and D5, and carry captions in the safe zone. `scenes.json` holds editable scene sources. Correcting a scene from a reviewer note re-renders with all unaffected scenes frame-identical to v1 (`v2/`). | `O/product/`, `A/checks/E1.json` | CMD |
    84  | E2 | 3 | Recreated UI is labelled "simplified" on screen. `fidelity.md` maps each shown behaviour to a real capture, build SHA or version and an action receipt, with at least three product states; Jev finds every pair consistent. `claims.md` lists every claim with a person's tick. The film makes no revenue, ranking or result promise (Jev and Sol claim check). A prototype is not shown as a shipped feature. | `O/product/fidelity.md`, `claims.md`, `A/checks/E2.json` | CMD plus Jev plus HUMAN (claims tick) |
    85  | E3 | 1 | Name and price render only when `name_approved` and `price_approved` are true. The planted-name test (HG7) fails QC on the unapproved path. Canvas-made claims carry a project ID, export receipt and tool trace, or the claim is absent. | `A/checks/E3.json` | CMD |
    86  | E4 | 1 | At least one generative b-roll clip is used in `O/day01/` or `O/product/`. `generate cost` ran first and its output is in the ledger. Manifest holds job ID, model, credits and prompt. Jev finds no person and no UI in the clip. Weekly credit cap recorded. | `O/product/manifest.json`, `data/spend.jsonl`, `A/checks/E4.json` | CMD plus Jev |
    87  
    88  ## F. Stills (5)
    89  
    90  | ID | Pts | Observable check | Proof artefact | Judge |
    91  |---|---|---|---|---|
    92  | F1 | 3 | Six-slide carousel at 1080x1350. 30 words or fewer per slide, text 40 px or more, slide 1 headline 9 words or fewer, last slide a real question, `alt.json` describes the actual image, editable sources included. Panel (vision): passes section 6.3. | `O/stills/slide-01.png` to `slide-06.png`, `A/blind/carousel/` | CMD plus PANEL |
    93  | F2 | 2 | Three covers at 1080x1920 with the title inside the centre 1080x1350 zone. At 180x320 downscale and as a 160 px centred thumbnail the title is still readable (Jev reads it back exactly) and the event is identifiable. | `O/stills/cover-01.png` to `cover-03.png`, `A/checks/F2.json` | CMD plus Jev |
    94  
    95  ## G. AEO and email (8)
    96  
    97  | ID | Pts | Observable check | Proof artefact | Judge |
    98  |---|---|---|---|---|
    99  | G1 | 4 | The tracker reproduces the 2026-11-19 baseline denominators (Google AI Mode 5/16 visibility and 9/20 citations; Perplexity free UI 0/16 and 2/20). A missing engine stays missing, never zero. The AEO page for prompt 17 plus 2 more has question headings, a 40-60 word direct answer under each, FAQPage and Organization JSON-LD (`@id`, `logo`, `sameAs`), an evidence file, and a claims file with a person's tick. `engine aeo lint` and `npx aeo.js@latest check` pass on a local preview. Sol and Jev claim check finds no unsourced fact. Panel (text) passes. | `O/aeo/`, `A/blind/aeo/`, `A/checks/G1.json` | CMD plus PANEL plus HUMAN (claims tick) |
   100  | G2 | 4 | Warm `.eml` and cold `.eml` plus segment drafts pass `engine email lint` (plain text, one ask, one link at most, named sender, opt-out, postal address on cold, first line built from a public source URL, 150 or 120 words or fewer, no promise, no price). Recipients are fictional `.invalid`. Cold drafts carry `blocked_until: [ZAB-51, ZAB-40, ZAB-41]`. `engine send` is dry-run by default. A real-send test against an inert sink: no approval refused; changed address refused; suppressed recipient refused; one approval sends one message. SPF, DKIM, DMARC and unsubscribe-header preflight runs. Panel (text) passes. | `O/email/`, `A/blind/email/`, `A/checks/G2.json` | CMD plus PANEL |
   101  
   102  ## H. Measure and learn (6)
   103  
   104  | ID | Pts | Observable check | Proof artefact | Judge |
   105  |---|---|---|---|---|
   106  | H1 | 3 | Replay metrics for at least 10 rehearsal posts at 24 h, 48 h and 7 d. Each metric keeps numerator, denominator, source, timezone and window. Missing shows "unavailable", never zero. A late first read cannot fill a missed window. Duplicate imports dedupe; conflicting readings both stay. Every post joins to its spec; an orphan post fails verify. Hold is never inferred from average watch. Lift normalisation matches a hand calculation on a seeded set. | `data/_rehearsal/metrics.jsonl`, `A/checks/H1.json` | CMD |
   107  | H2 | 3 | `O/learning/dashboard.html` leads with `BRIEF.md` section 8 business measures (paid pilots, accepted work, cash, calls, citations) before asset counts. Rehearsal data sits in a separate labelled view. `monday.md` has winners and losers with shared spec fields, one experiment with a stop rule, three proposed changes, and "not tuned" for calibration below 30 posts. Every figure matches the SQL (spot check of 10). | `O/learning/`, `A/checks/H2.json` | CMD plus HUMAN (Monday review read-through) |
   108  
   109  ## I. Judging and audit (9)
   110  
   111  | ID | Pts | Observable check | Proof artefact | Judge |
   112  |---|---|---|---|---|
   113  | I1 | 3 | The judge panel is calibrated per asset type: 3 anchors and 3 slop controls; a judge counts only if it ranks every anchor above every slop control; invalid judges are dropped and logged. Each judge's accepted modality is probed and recorded (text, frames, video). At least three families active. The blind pack contains no model, prompt or QC names (lint). Key sealed until verdicts lock. Removing a ballot or changing the candidate hash makes the check fail. | `04-agents/judges/`, `A/blind/calibration.json`, `A/checks/I1.json` | CMD |
   114  | I2 | 3 | For every video, still, script, email and AEO example, each judge's mean is 4.4 or more, every dimension 4.0 or more, the candidate beats the matched comparison cut and all three slop controls. Ties and missing data fail. Each judge cites a timestamp per dimension and one observation from the last third. | `A/blind/*/verdicts.json`, `A/blind/summary.json` | PANEL |
   115  | I3 | 1 | Human "would post as is" score of 4 or 5 per example type, signed by the named person (videos: Devin and one of Alex or Meagan; AEO: Meagan; email: the ZAB-55 approver, Devin until it settles). Both complete films played with sound at phone size. The record is a human message in `A/decisions.jsonl`; the gate tests prove a model cannot write it. | `A/decisions.jsonl` | HUMAN |
   116  | I4 | 2 | GPT-6.2 Astra reads the evidence files (not the scorecard) and scores this rubric. Its total is within 2 points of the code score. Every difference is explained. No criterion Astra marks failed is marked passed by code. | `A/astra-scorecard.md`, `A/checks/I4.json` | ASTRA |
   117  
   118  ## J. Operations (2)
   119  
   120  | ID | Pts | Observable check | Proof artefact | Judge |
   121  |---|---|---|---|---|
   122  | J1 | 2 | Nine launchd plists `com.zs.zab.engine.*` exist in `02-stack/launchd/`, pass `plutil -lint`, and are installed and loaded (`launchctl print` shows each). Each job is idempotent, persists its slot date and last-success watermark, and catches up once after a sleep. A failed job posts one line to `#agent-alerts` with a log path (receipt). Dry-run of the Monday job writes `runs` rows. A quiet scan makes no model call. | `A/checks/J1.json`, `02-stack/launchd/` | CMD |
   123  
   124  ## K. OpenMausBot sandbox pilot (2)
   125  
   126  | ID | Pts | Observable check | Proof artefact | Judge |
   127  |---|---|---|---|---|
   128  | K1 | 2 | The pilot runs from `/Users/zero-suminc./projects/tools/third-party/OpenMausBot` (Apache-2.0; pinned HEAD recorded) with: Ask approval, "Ask every time" for sends, analytics off, no Composio, tunnel, relay or Cloud, engines `claude` and `codex` only, no `ANTHROPIC_API_KEY` in the child environment, token caps, and an inert send target. Five receipts with command output: (a) a scheduled routine fires; (b) an approval card reaches a phone over a private route; (c) a send is refused without a card; (d) no billed `api.anthropic.com`/`api.openai.com` use and no billing key (subscription CLI traffic is allowed); (e) a token cap stops a runaway test. Whether auto-update can be turned off is recorded. If a check fails the pilot closes and the failure is named; that outcome with an honest receipt still passes K1 only if the failure is real and recorded, never hidden. Nothing in the engine (bin, pipelines, agents, brand, templates, launchd, `09-mausbot`) depends on the pilot: no file names its state folder, ports 18899/18900, inert sink or `02-stack/openmausbot`. Production MausBot use (`09-mausbot`, `gate/mausbot.py`) is not the pilot; it is scored by its own rows and never counts toward K1. | `A/openmausbot/receipts/`, `A/checks/K1.json` | CMD plus ASTRA |
   129  
   130  ---
   131  
   132  ## Point table
   133  
   134  | Section | Points | Rows |
   135  |---|---|---|
   136  | A Foundation and data | 10 | A1 2, A2 3, A3 3, A4 2 |
   137  | B Gates and approvals | 14 | B1 3, B2 4, B3 3, B4 2, B5 2 |
   138  | C Intel, plan, script, calendar | 12 | C1 3, C2 4, C3 2, C4 3 |
   139  | D Founder video | 24 | D1 2, D2 3, D3 4, D4 3, D5 2, D6 4, D7 3, D8 3 |
   140  | E Product film | 8 | E1 3, E2 3, E3 1, E4 1 |
   141  | F Stills | 5 | F1 3, F2 2 |
   142  | G AEO and email | 8 | G1 4, G2 4 |
   143  | H Measure and learn | 6 | H1 3, H2 3 |
   144  | I Judging and audit | 9 | I1 3, I2 3, I3 1, I4 2 |
   145  | J Operations | 2 | J1 2 |
   146  | K OpenMausBot pilot | 2 | K1 2 |
   147  | **Total** | **100** | **Pass 98** |
   148  
   149  ## Where a human is the only way to score
   150  
   151  Rows that need a person's signed record: B3 (one genuine approval), D6 (privacy tick), D8 (timed reviewer test), E2 (claims tick), G1 (claims tick), H2 (Monday read-through), I3 (would-post scores). These are listed in SPEC 6.4. The gate tests prove a model cannot write them. If a person has not answered by Gate A, the row stays at 0 and the run is reported as "waiting on a person", not failed by the machine. The 98 mark cannot be reached without those records; that is intended.
   152  
   153  ## Mapping to the source specs
   154  
   155  | Merged row | Fable | Astra |
   156  |---|---|---|
   157  | A1-A4 | foundation criteria in A | R01 |
   158  | B1-B5, HG1-HG2 | HG1, HG2, gate criteria | R02-R04 |
   159  | C1-C4 | intel, plan, script criteria | R05, R06 |
   160  | D1-D8 | founder video criteria | R07-R09 |
   161  | E1-E4 | product film criteria | R10 |
   162  | F1-F2 | stills criteria | R10 |
   163  | G1-G2 | AEO and email criteria | R11, R12 |
   164  | H1-H2 | measure and learn criteria | R13 |
   165  | I1-I4 | judge and audit criteria | R14, R15 |
   166  | J1, K1 | ops criteria | optional experiment |

 succeeded in 121ms:
03-pipelines/verify/ctx.py:5:  - `ctx.engine(...)` and `ctx.sh(...)`: run a command with the sanitised environment (no billed key, no posting
03-pipelines/verify/ctx.py:41:def redact(text: str) -> str:
03-pipelines/verify/ctx.py:52:def redact_argv(argv: list[str]) -> list[str]:
03-pipelines/verify/ctx.py:85:    def ok(self) -> bool:
03-pipelines/verify/ctx.py:88:    def record(self) -> dict:
03-pipelines/verify/ctx.py:94:    def lines(self) -> list[str]:
03-pipelines/verify/ctx.py:97:    def json(self) -> Any:
03-pipelines/verify/ctx.py:132:    """State shared by every check of one run: the command cache and the prefetch pool."""
03-pipelines/verify/ctx.py:134:    def __init__(self, root: Path, run_id: str, acceptance: str = ACCEPT):
03-pipelines/verify/ctx.py:145:    def close(self) -> None:
03-pipelines/verify/ctx.py:150:    def __init__(self, shared: Shared, rid: str):
03-pipelines/verify/ctx.py:162:        self.nocache = False                       # True: every command of this context runs fresh (a reproducibility pass)
03-pipelines/verify/ctx.py:165:    def path(self, rel: str | Path) -> Path:
03-pipelines/verify/ctx.py:174:    def rel(self, p: str | Path) -> str:
03-pipelines/verify/ctx.py:180:    def exists(self, rel: str | Path) -> bool:
03-pipelines/verify/ctx.py:183:    def sha(self, rel: str | Path) -> str | None:
03-pipelines/verify/ctx.py:192:    def json(self, rel: str | Path, default: Any = None) -> Any:
03-pipelines/verify/ctx.py:202:    def text(self, rel: str | Path, default: str = "") -> str:
03-pipelines/verify/ctx.py:209:    def jsonl(self, rel: str | Path, *, strict: bool = True) -> list[dict]:
03-pipelines/verify/ctx.py:227:    def files(self, rel: str, pattern: str = "*") -> list[Path]:
03-pipelines/verify/ctx.py:231:    def art(self, *rels: str | Path) -> None:
03-pipelines/verify/ctx.py:238:    def _env(self, extra: dict | None = None) -> dict:
03-pipelines/verify/ctx.py:241:        env.setdefault("PYTHONDONTWRITEBYTECODE", "1")
03-pipelines/verify/ctx.py:247:    def _run(self, argv: list[str], timeout: int, cwd: Path | None, extra_env: dict | None) -> Cmd:
03-pipelines/verify/ctx.py:265:    def sh(self, argv: list[str], *, timeout: int = 300, cwd: Path | None = None, env: dict | None = None,
03-pipelines/verify/ctx.py:266:           cache: bool = True, async_: bool = False) -> Cmd:
03-pipelines/verify/ctx.py:267:        """Run `argv` (once per verify run when `cache`) and record it in this check's proof. The shared result serves a
03-pipelines/verify/ctx.py:270:        if cache and (key in self._ran or self.nocache):
03-pipelines/verify/ctx.py:271:            cache = False
03-pipelines/verify/ctx.py:273:        if not cache:
03-pipelines/verify/ctx.py:291:    def prefetch(self, argv: list[str], *, timeout: int = 900, env: dict | None = None) -> None:
03-pipelines/verify/ctx.py:299:    def engine(self, *args: str, timeout: int = 300, env: dict | None = None, cache: bool = True) -> Cmd:
03-pipelines/verify/ctx.py:301:                       env=env, cache=cache)
03-pipelines/verify/ctx.py:303:    def tool(self, name: str) -> str | None:
03-pipelines/verify/ctx.py:308:    def _result(self, passed: bool, observed: str, **kw) -> dict:
03-pipelines/verify/ctx.py:313:    def passed(self, observed: str, **kw) -> dict:
03-pipelines/verify/ctx.py:316:    def failed(self, observed: str, blocker: str | None = None, **kw) -> dict:
03-pipelines/verify/ctx.py:319:    def waiting(self, observed: str, who: str, **kw) -> dict:
03-pipelines/verify/ctx.py:324:    def all_of(self, parts: list[tuple[str, bool, str]], **kw) -> dict:
03-pipelines/verify/ctx.py:341:def new_ctx(shared: Shared, rid: str) -> Ctx:
03-pipelines/verify/ctx.py:345:def env_has(name: str) -> bool:
03-pipelines/verify/ctx.py:346:    return bool(os.environ.get(name))
03-pipelines/verify/checklib.py:23:def parts(cmd, *, warn_ok: bool = True) -> list[tuple[str, bool, str]]:
03-pipelines/verify/checklib.py:48:def probe(ctx, path) -> dict | None:
03-pipelines/verify/checklib.py:63:def video_stream(pr: dict) -> dict:
03-pipelines/verify/checklib.py:67:def audio_stream(pr: dict) -> dict:
03-pipelines/verify/checklib.py:71:def fps(stream: dict) -> float | None:
03-pipelines/verify/checklib.py:79:def loudness(ctx, path) -> dict | None:
03-pipelines/verify/checklib.py:96:def detect(ctx, path, filt: str, rx: str, timeout: int = 300) -> list[str]:
03-pipelines/verify/checklib.py:110:def median(xs):
03-pipelines/verify/checklib.py:114:def tempdir(prefix: str = "verify-") -> Path:
03-pipelines/verify/checklib.py:118:def rmtree(p: Path) -> None:
03-pipelines/verify/checklib.py:122:def qc_checks(qc: dict, *rubrics: str) -> list[dict]:
03-pipelines/verify/checklib.py:127:def qc_ok(qc: dict, *rubrics: str) -> tuple[bool, list[str]]:
03-pipelines/verify/checklib.py:133:def count_words(s: str) -> int:
03-pipelines/verify/checklib.py:137:def pytest_part(ctx, name: str, *paths: str, min_tests: int = 1, extra: tuple = (), require: tuple = ()) -> tuple[str, bool, str]:
03-pipelines/verify/checklib.py:143:    argv = ["uv", "run", "--no-project", "--python", "3.12", "--with", "pytest", "python", "-m", "pytest", "-q", "-p", "no:cacheprovider",
03-pipelines/verify/checklib.py:169:def cmd_json(cmd):
03-pipelines/verify/checklib.py:185:def part_from(name: str, ok: bool, detail: str = "") -> tuple[str, bool, str]:
03-pipelines/verify/checklib.py:189:def human(ctx, parts, *, record_ids=(), pending_extra=(), external: bool = False, who: str = "a named person"):
03-pipelines/verify/checklib.py:213:def jev_noul(images: dict, questions: dict, *, timeout: float = 90.0) -> dict | None:
03-pipelines/verify/checklib.py:233:def manifest_part(ctx, reldir: str, name: str = "", *, min_outputs: int = 1, fname: str = "manifest.json") -> tuple[str, bool, str]:
03-pipelines/verify/checklib.py:264:def eng_part(ctx, name: str, *args: str, timeout: int = 300, expect: str | None = None) -> tuple[str, bool, str]:
03-pipelines/verify/checklib.py:265:    """Run `bin/engine <args>` once (cached) and pass on exit 0 (and, when `expect` is a regex, when the output matches it)."""
03-pipelines/verify/checklib.py:272:def tests_part(ctx, name: str, pipeline: str, *, min_tests: int = 1) -> tuple[str, bool, str]:
03-pipelines/verify/checklib.py:282:def _num(x) -> float | None:
03-pipelines/verify/checklib.py:290:def _judge_from_ballot(core, jdir: Path, judge: str, ballot: dict, labels: dict, family: str, modality: str) -> tuple[bool, str]:
03-pipelines/verify/checklib.py:326:def _asset_digest(ctx, core, rel: str) -> str | None:
03-pipelines/verify/checklib.py:339:def _evaluate_pack(ctx, core, vdir: Path) -> dict:
03-pipelines/verify/checklib.py:416:def panel_part(ctx, kind: str, label: str = "", *, examples=None, allow_frozen: bool = False) -> tuple[str, bool, str]:
03-pipelines/verify/runner.py:43:def utc() -> str:
03-pipelines/verify/runner.py:47:def paths(root: Path, name: str = ACCEPT) -> dict[str, Path]:
03-pipelines/verify/runner.py:55:def clear_outputs(root: Path, name: str = ACCEPT) -> list[str]:
03-pipelines/verify/runner.py:70:def load_check(path: Path) -> Callable:
03-pipelines/verify/runner.py:74:    # Execute current source bytes, never a cached result with the same size and timestamp.
03-pipelines/verify/runner.py:85:    def run(cx):
03-pipelines/verify/runner.py:94:def human_records_pending(shared, row: vrubric.Row) -> list[str]:
03-pipelines/verify/runner.py:105:def run_check(shared: ctxmod.Shared, row: vrubric.Row, *, core_ok: bool, core_reason: str, started: str, write: bool = True) -> dict:
03-pipelines/verify/runner.py:154:def order(rows: list[vrubric.Row], only: list[str] | None) -> list[vrubric.Row]:
03-pipelines/verify/runner.py:162:def held_tracked(frows: list[dict], recs: dict[str, dict]) -> list[str]:
03-pipelines/verify/runner.py:188:def astra_gap(rows: list[vrubric.Row], recs: dict[str, dict]) -> tuple[bool, str]:
03-pipelines/verify/runner.py:210:def score(rows: list[vrubric.Row], recs: dict[str, dict], findings_sum: dict, held: list[str] | None = None) -> dict:
03-pipelines/verify/runner.py:227:def scorecard_md(doc: dict, rows: list[vrubric.Row], recs: dict[str, dict]) -> str:
03-pipelines/verify/runner.py:240:    def cell(s, n):
03-pipelines/verify/runner.py:272:def post_scan(root: Path, files: list[Path]) -> list[str]:
03-pipelines/verify/runner.py:294:def _take_run_lock(root: Path):
03-pipelines/verify/runner.py:308:def run_all(root: Path, *, only: list[str] | None = None, write: bool = True, say: Callable[[str], None] = print,
03-pipelines/verify/runner.py:314:    prev_root = os.environ.get("ZS_ENGINE_ROOT")
03-pipelines/verify/runner.py:315:    os.environ["ZS_ENGINE_ROOT"] = str(root)
03-pipelines/verify/runner.py:338:            db = pre.sh([str(root / "bin" / "engine"), "--root", str(root), "db", "rebuild"], timeout=600, cache=True)
03-pipelines/verify/runner.py:366:            def emit() -> None:
03-pipelines/verify/runner.py:387:            os.environ.pop("ZS_ENGINE_ROOT", None)
03-pipelines/verify/runner.py:389:            os.environ["ZS_ENGINE_ROOT"] = prev_root
03-pipelines/cut/common.py:3:Everything runs with the cleaned tool environment (HG4): no API key, token or billed Anthropic or OpenAI variable
03-pipelines/cut/common.py:34:def day_tag(day: int | str) -> str:
03-pipelines/cut/common.py:42:def lane() -> str | None:
03-pipelines/cut/common.py:46:    v = os.environ.get(LANE_ENV, "").strip()
03-pipelines/cut/common.py:58:def is_private_source(src_doc: dict) -> bool:
03-pipelines/cut/common.py:64:def require_private_lane(what: str) -> str:
03-pipelines/cut/common.py:76:    def __enter__(self):
03-pipelines/cut/common.py:77:        self._old = os.environ.get(LOCAL_ONLY_ENV)
03-pipelines/cut/common.py:78:        os.environ[LOCAL_ONLY_ENV] = "1"
03-pipelines/cut/common.py:81:    def __exit__(self, *exc):
03-pipelines/cut/common.py:83:            os.environ.pop(LOCAL_ONLY_ENV, None)
03-pipelines/cut/common.py:85:            os.environ[LOCAL_ONLY_ENV] = self._old
03-pipelines/cut/common.py:89:def raw_dir(day, root: Path | None = None) -> Path:
03-pipelines/cut/common.py:95:def work_dir(day, version: int, root: Path | None = None) -> Path:
03-pipelines/cut/common.py:101:def pack_dir(day, version: int, root: Path | None = None) -> Path:
03-pipelines/cut/common.py:105:def day_out_dir(day, root: Path | None = None) -> Path:
03-pipelines/cut/common.py:109:def sh(argv: list[str], *, timeout: float | None = None, check: bool = False, **kw) -> subprocess.CompletedProcess:
03-pipelines/cut/common.py:118:def ffmpeg(args: list[str], *, timeout: float | None = 900, check: bool = True) -> subprocess.CompletedProcess:
03-pipelines/cut/common.py:122:def probe(path: str | Path) -> dict:
03-pipelines/cut/common.py:129:def duration(path: str | Path) -> float:
03-pipelines/cut/common.py:133:def tool_versions() -> dict:
03-pipelines/cut/common.py:150:def whisper_model() -> Path:
03-pipelines/cut/common.py:160:def lexicon_prompt(root: Path | None = None, limit: int = 700) -> str:
03-pipelines/cut/common.py:172:def to_wav16(src: Path, dst: Path, *, mono: bool = True) -> Path:
03-pipelines/cut/common.py:177:def whisper_words(wav: Path, *, prompt: str = "", workdir: Path | None = None) -> list[dict]:
03-pipelines/cut/common.py:192:def parse_whisper_json(d: dict) -> list[dict]:
03-pipelines/cut/common.py:209:def clamp_words(words: list[dict], sil: list[tuple[float, float]], *, min_len: float = 0.06) -> list[dict]:
03-pipelines/cut/common.py:225:def silences(path: Path, *, noise_db: float = -38.0, min_d: float = 0.12) -> list[tuple[float, float]]:
03-pipelines/cut/common.py:243:def read_wav(path: Path) -> tuple[array.array, int]:
03-pipelines/cut/common.py:252:def write_wav(path: Path, samples, sr: int = SR) -> Path:
03-pipelines/cut/common.py:262:def rms_db(samples, lo: int = 0, hi: int | None = None) -> float:
03-pipelines/cut/common.py:270:def gain(samples, db: float) -> array.array:
03-pipelines/cut/common.py:275:def lines_to_text(words: list[dict]) -> str:
03-pipelines/cut/common.py:279:def norm_word(w: str) -> str:
03-pipelines/cut/common.py:283:def snap(t: float, fps: int = FPS) -> float:
03-pipelines/cut/common.py:287:def jwrite(path: Path, obj) -> Path:
03-pipelines/cut/common.py:292:def jread(path: Path):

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
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 03-pipelines/verify/ctx.py 150 340' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 03-pipelines/qc/tests/test_checks.py' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 03-pipelines/verify/daylib.py 1 112' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc "python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py --grep 'HG7|hg7|vtt_text|PRICE|price|shipped_texts' 03-pipelines/verify/tests/test*.py" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 36ms:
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

 succeeded in 29ms:
 succeeded in 31ms:
     1  """Helpers for the Day 1 video checks (D1 to D8, HG5 to HG7): the pack folders and the checks that every version shares."""
     2  from __future__ import annotations
     3  
     4  import json
     5  import os
     6  from pathlib import Path
     7  
     8  from . import checklib
     9  
    10  DAY = "07-outputs/acceptance-01/day01"
    11  
    12  
    13  def versions(ctx) -> list[str]:
    14      base = ctx.O / "day01"
    15      return sorted(p.name for p in base.iterdir() if p.is_dir() and p.name.startswith("v")) if base.is_dir() else []
    16  
    17  
    18  def rel(v: str, name: str = "") -> str:
    19      return f"{DAY}/{v}/{name}".rstrip("/")
    20  
    21  
    22  def qc_for(ctx, v: str) -> dict:
    23      return ctx.json(rel(v, "qc.json"), {}) or {}
    24  
    25  
    26  # The qc.json entries each rubric needs (level "required"), pinned here by the verifier: deleting an entry, or flipping it to a
    27  # lower level, does not make a part pass. Each one is also bound to the final's SHA-256 through qc.json's own `sha256`.
    28  REQUIRED_QC = {
    29      "D1": ("container.audio", "container.bitrate", "container.codec", "container.duration", "container.fps", "container.profile",
    30             "container.proxy", "container.size", "container.watermark"),
    31      "D2": ("cuts.black", "cuts.dead_air", "cuts.end_hold", "cuts.freeze", "cuts.repeat", "cuts.silence", "cuts.word", "rhythm.visual"),
    32      "D3": ("captions.contrast", "captions.cues", "captions.font", "captions.last_sentence", "captions.lines", "captions.no_overlap",
    33             "captions.no_overlap_frames", "captions.ocr", "captions.offset", "captions.onset", "captions.safe_zone", "captions.schedule",
    34             "captions.vtt", "captions.wer"),
    35      "D4": ("ending.no_begging", "ending.question", "hook.day_label", "hook.first_frame", "hook.first_frame_content", "hook.first_word",
    36             "hook.visible", "hook.words"),
    37      "D5": ("audio.loudness", "audio.true_peak"),
    38  }
    39  
    40  
    41  # Where each pinned qc.json entry is re-measured by the verifier itself, from the render's bytes (the producer's `pass` bit is never
    42  # the evidence). Every id of REQUIRED_QC is listed; a test keeps the two in step, so a new required entry cannot be added without
    43  # naming the measurement that covers it. D1/D2/D4/D5 measure in their own check bodies; D3 measures in `caption_parts`.
    44  MEASURED = {
    45      "container.audio": "container_parts", "container.bitrate": "container_parts", "container.codec": "container_parts",
    46      "container.duration": "container_parts", "container.fps": "container_parts", "container.profile": "container_parts",
    47      "container.proxy": "container_parts", "container.size": "container_parts", "container.watermark": "D1 corner OCR",
    48      "cuts.black": "D2 blackdetect", "cuts.dead_air": "D2 silencedetect", "cuts.end_hold": "end_hold_part",
    49      "cuts.freeze": "D2 freezedetect", "cuts.repeat": "D2 take similarity", "cuts.silence": "D2 cut levels",
    50      "cuts.word": "D2 cut levels", "rhythm.visual": "D2 freezedetect",
    51      "captions.contrast": "capmeasure", "captions.cues": "D3 cue sanity", "captions.font": "capmeasure",
    52      "captions.last_sentence": "D3 last cue", "captions.lines": "capmeasure rows", "captions.no_overlap": "D3 cue overlap",
    53      "captions.no_overlap_frames": "capmeasure rows", "captions.ocr": "capmeasure tesseract", "captions.offset": "capmeasure onsets",
    54      "captions.onset": "capmeasure onsets", "captions.safe_zone": "capmeasure", "captions.schedule": "caption_file_parts",
    55      "captions.vtt": "caption_file_parts", "captions.wer": "D3 whisper",
    56      "ending.no_begging": "D4 text scan", "ending.question": "D4 script", "hook.day_label": "D4 OCR", "hook.first_frame": "D4 luma",
    57      "hook.first_frame_content": "D4 Jev frame 0", "hook.first_word": "D4 silencedetect", "hook.visible": "D4 OCR", "hook.words": "D4 hook text",
    58      "audio.loudness": "D5 ebur128", "audio.true_peak": "D5 ebur128",
    59  }
    60  
    61  
    62  def qc_part(ctx, v: str, *rubrics: str) -> tuple[str, bool, str]:
    63      """The pack's qc.json is a record the verifier does not trust as evidence (P13-CL-3, P13-daylib-qc). What this part checks:
    64        * every pinned required entry for these rubric codes is present at level required and bound to the final's SHA-256;
    65        * no producer entry reports a FAIL (a failed producer check is never ignored);
    66        * every pinned entry is one the verifier re-measures itself (MEASURED names where), so a producer `pass` is never what makes
    67          a property count: the measuring parts (container_parts, capmeasure, caption_file_parts, end_hold_part and the D1/D2/D4/D5
    68          bodies) decide that, and a producer `pass` that they contradict fails in them."""
    69      qc = qc_for(ctx, v)
    70      final = ctx.sha(rel(v, "final-9x16.mp4"))
    71      ok, bad = checklib.qc_ok(qc, *rubrics)
    72      n = len(checklib.qc_checks(qc, *rubrics))
    73      have = {c.get("id"): c for c in checklib.qc_checks(qc, *rubrics) if isinstance(c, dict)}
    74      need = [i for r in rubrics for i in REQUIRED_QC.get(r, ())]
    75      missing = [i for i in need if i not in have or have[i].get("level") != "required"]
    76      unmeasured = [i for i in need if i not in MEASURED]
    77      same = bool(final) and qc.get("sha256") == final
    78      return (f"{v} qc.json {'/'.join(rubrics)}: every pinned entry is present, bound to the final bytes, none reports a failure, and each one is re-measured here",
    79              ok and same and not missing and not unmeasured,
    80              f"{n} entries; qc sha matches final {same}; missing or not required {missing[:4]}; not re-measured here {unmeasured[:4]}; " + "; ".join(bad[:3]))
    81  
    82  
    83  def caption_file_parts(ctx, v: str) -> list[tuple[str, bool, str]]:
    84      """The caption entries of qc.json that are pure functions of files in the pack, recomputed here from those files: captions.vtt and
    85      the caption schedule, each against the cues of edl.json."""
    86      try:
    87          from cut import edl as edlmod
    88          from qc import checks as qck
    89          cues = edlmod.caption_cues(ctx.json(rel(v, "edl.json"), {}) or {})
    90          vtt = qck.vtt_check(ctx.text(rel(v, "captions.vtt")) or None, cues)
    91          sch = {c["id"]: c for c in qck.schedule_checks(ctx.json(rel(v, "caption-schedule.json"), None), cues)}
    92      except Exception as exc:  # noqa: BLE001 - a pack the verifier cannot read is not a pass
    93          why = f"{type(exc).__name__}: {str(exc)[:100]}"
    94          return [(f"{v} {k} recomputed here from the pack files", False, why) for k in ("captions.vtt", "caption schedule")]
    95      s1, s2 = sch.get("captions.schedule", {}), sch.get("captions.no_overlap", {})
    96      return [(f"{v} captions.vtt holds exactly the cue chunks of edl.json (text and times within 5 ms; recomputed here)", bool(vtt.get("pass")), str(vtt.get("value"))),
    97              (f"{v} caption-schedule.json holds exactly the cue words in order and no two chunks overlap (recomputed here)",
    98               bool(s1.get("pass")) and bool(s2.get("pass")), f"{s1.get('value')}; {s2.get('value')}")]
    99  
   100  
   101  def end_hold_part(ctx, v: str) -> tuple[str, bool, str]:
   102      """The end card holds at most 2.0 s after the last word: the render's probed duration minus edl.json's last_word_e."""
   103      end = float((ctx.json(rel(v, "edl.json"), {}) or {}).get("last_word_e", 0) or 0)
   104      dur = float(((checklib.probe(ctx, rel(v, "final-9x16.mp4")) or {}).get("format") or {}).get("duration", 0) or 0)
   105      tail = dur - end
   106      return (f"{v} the end card holds at most 2.0 s after the last word (probed duration minus edl last_word_e)", dur > 0 and end > 0 and 0 <= tail <= 2.0,
   107              f"duration {dur:.2f} s, last word ends {end:.2f} s, hold {tail:.2f} s")
   108  
   109  
   110  def caption_parts(ctx, v: str) -> list[tuple[str, bool, str]]:
   111      """RUBRIC D3 caption safe zone, font size, contrast and timing, measured here from the video and audio bytes
   112      (verify/capmeasure.py), not read from qc.json."""

 succeeded in 35ms:
     1  """QC logic on synthetic data: edit distance, percentile, cue alignment, the quiet-word check (a lost negation must fail),
     2  onset check, summary."""
     3  from __future__ import annotations
     4  
     5  import unittest
     6  
     7  from qc import checks as ck
     8  
     9  HOP = 0.01
    10  
    11  
    12  def curve(spans, total, loud=-20.0, quiet=-80.0):
    13      lv = [quiet] * int(total / HOP)
    14      for a, b, db in spans:
    15          for i in range(int(a / HOP), int(b / HOP)):
    16              lv[i] = db
    17      return lv
    18  
    19  
    20  def cue(w, s, e):
    21      return {"w": w, "s": s, "e": e}
    22  
    23  
    24  class MathTests(unittest.TestCase):
    25      def test_edit_distance(self):
    26          self.assertEqual(ck.edit_distance(list("kitten"), list("sitting")), 3)
    27          self.assertEqual(ck.edit_distance([], ["a"]), 1)
    28          self.assertEqual(ck.edit_distance(["a", "b"], ["a", "b"]), 0)
    29  
    30      def test_percentile(self):
    31          self.assertEqual(ck.percentile([1, 2, 3, 4, 5], 0.5), 3)
    32          self.assertAlmostEqual(ck.percentile([0, 10], 0.95), 9.5)
    33          self.assertEqual(ck.percentile([], 0.5), 0.0)
    34  
    35      def test_align_cues_pairs_words_through_a_miss(self):
    36          cues = [cue("We", 0, .2), cue("do", .2, .4), cue("not", .4, .6), cue("know", .6, .9)]
    37          hyp = [{"w": "we", "s": 0.0, "e": .2}, {"w": "do", "s": .2, "e": .4}, {"w": "know", "s": .6, "e": .9}]
    38          pairs = ck.align_cues(cues, hyp)
    39          self.assertIsNone(pairs[2][1])
    40          self.assertEqual(pairs[3][1]["w"], "know")
    41  
    42  
    43  class QuietWordTests(unittest.TestCase):
    44      cues = [cue("We", 1.0, 1.2), cue("do", 1.2, 1.4), cue("not", 1.4, 1.6), cue("know", 1.6, 1.9)]
    45      hyp_all = [{"w": "we", "s": 1.0, "e": 1.2}, {"w": "do", "s": 1.2, "e": 1.4}, {"w": "not", "s": 1.4, "e": 1.6}, {"w": "know", "s": 1.6, "e": 1.9}]
    46  
    47      def test_all_heard_passes(self):
    48          lv = curve([(1.0, 1.9, -20.0)], 3.0)
    49          q = ck.quiet_words(self.cues, self.hyp_all, lv)
    50          self.assertEqual((q["lost"], q["misheard"], q["lost_negations"]), ([], [], []))
    51  
    52      def test_lost_negation_is_caught(self):
    53          # the audio under "not" is 40 dB down: the cutter's gate removed it; the captions still say not
    54          lv = curve([(1.0, 1.4, -20.0), (1.4, 1.6, -64.0), (1.6, 1.9, -20.0)], 3.0)
    55          hyp = [h for h in self.hyp_all if h["w"] != "not"]
    56          checks, q = ck.truth(self.cues, hyp, lv)
    57          self.assertEqual([x["word"] for x in q["lost_negations"]], ["not"])
    58          neg = next(c for c in checks if c["id"] == "truth.negation")
    59          self.assertFalse(neg["pass"])
    60  
    61      def test_transcript_miss_with_sound_present_is_misheard_not_lost(self):
    62          lv = curve([(1.0, 1.9, -20.0)], 3.0)
    63          hyp = [h for h in self.hyp_all if h["w"] != "know"]
    64          q = ck.quiet_words(self.cues, hyp, lv)
    65          self.assertEqual([x["word"] for x in q["misheard"]], ["know"])
    66          self.assertEqual(q["lost"], [])
    67  
    68      def test_lost_content_word_needs_a_decision(self):
    69          cues = [cue("We", 1.0, 1.2), cue("build", 1.2, 1.6)]
    70          lv = curve([(1.0, 1.2, -20.0), (1.2, 1.6, -70.0)], 3.0)
    71          hyp = [{"w": "we", "s": 1.0, "e": 1.2}]
    72          q = ck.quiet_words(cues, hyp, lv)
    73          self.assertEqual(len(q["unresolved"]), 1)
    74          q2 = ck.quiet_words(cues, hyp, lv, decisions=[{"word": "build", "s": 1.2, "decision": "drop the caption"}])
    75          self.assertEqual(q2["unresolved"], [])
    76  
    77  
    78  class OnsetTests(unittest.TestCase):
    79      def test_onset_after_pause_matches_cue_start(self):
    80          lv = curve([(1.0, 1.5, -20.0), (2.0, 2.5, -20.0)], 3.0)
    81          cues = [cue("a", 1.0, 1.5), cue("b", 2.0, 2.5)]
    82          d = ck.onset_check(cues, lv)
    83          self.assertTrue(d)
    84          self.assertLess(max(d), 0.03)
    85  
    86      def test_late_caption_shows_up(self):
    87          lv = curve([(1.0, 1.5, -20.0), (2.0, 2.5, -20.0)], 3.0)
    88          cues = [cue("a", 1.0, 1.5), cue("b", 2.25, 2.5)]
    89          self.assertGreater(max(ck.onset_check(cues, lv)), 0.2)
    90  
    91  
    92  class SummaryTests(unittest.TestCase):
    93      def test_summary_counts_levels(self):
    94          cs = [ck.chk("a", "D1", "a", True), ck.chk("b", "D1", "b", False, level="warn"), ck.chk("c", "D6", "c", False, level="human"),
    95                ck.chk("d", "D1", "d", False)]
    96          s = ck.summarize(cs)
    97          self.assertFalse(s["passed"])
    98          self.assertEqual((s["required"], s["required_passed"]), (2, 1))
    99          self.assertEqual(s["warnings"], ["b"])
   100          self.assertEqual(s["needs_person"], ["c"])
   101  
   102  
   103  if __name__ == "__main__":
   104      unittest.main()
   105  
   106  
   107  # ---- review fixes (P06 B1-B8, W1-W18) -------------------------------------------------------
   108  import json
   109  import tempfile
   110  from pathlib import Path
   111  
   112  
   113  def ffprobe_doc(**over):
   114      v = {"codec_type": "video", "codec_name": "h264", "pix_fmt": "yuv420p", "profile": "High", "width": 1080, "height": 1920,
   115           "r_frame_rate": "30/1", "avg_frame_rate": "30/1", "bit_rate": "9500000", "sample_aspect_ratio": "1:1"}
   116      a = {"codec_type": "audio", "codec_name": "aac", "sample_rate": "48000", "channels": 2}
   117      v.update(over.pop("video", {}))
   118      a.update(over.pop("audio", {}))
   119      return {"streams": [v, a], "format": {"duration": over.pop("duration", "30.0"), "tags": over.pop("tags", {})}}
   120  
   121  
   122  def by_id(checks):
   123      return {c["id"]: c for c in checks}
   124  
   125  
   126  class ContainerTests(unittest.TestCase):
   127      PROXY = {"streams": [{"codec_type": "video", "width": 480, "height": 854}]}
   128  
   129      def run_(self, info=None, proxy="ok", size=3_000_000, corners=None):
   130          corners = {"top-left@0.5": ""} if corners is None else corners
   131          px = self.PROXY if proxy == "ok" else None
   132          return by_id(ck.container_checks(info or ffprobe_doc(), px, size if px else None, corners=corners))
   133  
   134      def test_clean_passes_everything(self):
   135          self.assertTrue(all(c["pass"] for c in self.run_().values()))
   136  
   137      def test_each_doctored_property_fails_its_own_check(self):
   138          cases = [("container.size", dict(video={"width": 720})), ("container.codec", dict(video={"pix_fmt": "yuv444p"})),
   139                   ("container.profile", dict(video={"profile": "Main"})), ("container.fps", dict(video={"r_frame_rate": "2997/100"})),
   140                   ("container.audio", dict(audio={"sample_rate": "44100"})), ("container.duration", dict(duration="12.0")),
   141                   ("container.bitrate", dict(video={"bit_rate": "4000000"}))]
   142          for cid, over in cases:
   143              with self.subTest(cid):
   144                  r = self.run_(ffprobe_doc(**over))
   145                  self.assertFalse(r[cid]["pass"], cid)
   146                  self.assertEqual([k for k, c in r.items() if not c["pass"]], [cid])
   147  
   148      def test_missing_proxy_fails_and_oversize_proxy_fails(self):
   149          self.assertFalse(self.run_(proxy=None)["container.proxy"]["pass"])
   150          self.assertFalse(self.run_(size=5_000_000)["container.proxy"]["pass"])
   151  
   152      def test_watermark_text_or_unread_corners_fail(self):
   153          self.assertFalse(self.run_(corners={"bottom-right@8": "Made with CapCut"})["container.watermark"]["pass"])
   154          self.assertFalse(self.run_(ffprobe_doc(tags={"encoder": "InShot 1.2"}))["container.watermark"]["pass"])
   155          self.assertFalse(ck.container_checks(ffprobe_doc(), self.PROXY, 1, corners=None)[-1]["pass"])
   156  
   157      def test_mid_frame_vendor_mark_fails_but_caption_handles_do_not(self):
   158          """P06-W10: a mark away from the corners fails; a caption with a handle or .com in the full frame is not a watermark."""
   159          self.assertFalse(self.run_(corners={"full@6": "Edited in CapCut"})["container.watermark"]["pass"])
   160          self.assertTrue(self.run_(corners={"full@6": "email me @someone or visit example.com", "top-left@6": ""})["container.watermark"]["pass"])
   161  
   162  
   163  class RepeatTests(unittest.TestCase):
   164      def seg(self, take, line, text):
   165          return {"take": take, "line": line, "words": [{"w": w} for w in text.split()]}
   166  
   167      def test_two_takes_of_one_line_fail(self):
   168          sim, multi = ck.repeat_stats([self.seg("L1-t1", "L1", "the quick brown fox"), self.seg("L1-t2", "L1", "jumps over the dog")])
   169          self.assertEqual(multi, {"L1": ["L1-t1", "L1-t2"]})
   170  
   171      def test_near_identical_different_takes_have_high_similarity(self):
   172          sim, _ = ck.repeat_stats([self.seg("L1-t1", "L1", "we shipped the first version today"), self.seg("L2-t1", "L2", "we shipped the first version today")])
   173          self.assertGreater(sim, 0.8)
   174  
   175      def test_distinct_lines_pass(self):
   176          sim, multi = ck.repeat_stats([self.seg("L1-t1", "L1", "the first thing we built"), self.seg("L2-t1", "L2", "nothing posted without a person")])
   177          self.assertLess(sim, 0.8)
   178          self.assertEqual(multi, {})
   179  
   180  
   181  class CaptionHelperTests(unittest.TestCase):
   182      BAND = {"x": [60, 1020], "y": [850, 1500]}
   183  
   184      def test_empty_frame_fails_safe_zone(self):
   185          r = ck.safe_zone_check([{"t": 1, "bbox": [100, 900, 900, 1000]}, {"t": 2, "bbox": None}], self.BAND)
   186          self.assertFalse(r["pass"])
   187          self.assertFalse(ck.safe_zone_check([], self.BAND)["pass"])
   188  
   189      def test_outside_band_fails_inside_passes(self):
   190          self.assertFalse(ck.safe_zone_check([{"t": 1, "bbox": [10, 900, 900, 1000]}], self.BAND)["pass"])
   191          self.assertTrue(ck.safe_zone_check([{"t": 1, "bbox": [100, 900, 900, 1000]}], self.BAND)["pass"])
   192  
   193      def test_contrast_uses_each_frame_and_fails_on_a_missing_read(self):
   194          self.assertTrue(ck.contrast_check([{"t": 1, "contrast": 7.0}, {"t": 2, "contrast": 4.6}])["pass"])
   195          self.assertFalse(ck.contrast_check([{"t": 1, "contrast": 7.0}, {"t": 2, "contrast": 3.1}])["pass"])
   196          self.assertFalse(ck.contrast_check([{"t": 1, "contrast": 7.0}, {"t": 2, "contrast": None}])["pass"])
   197          self.assertFalse(ck.contrast_check([])["pass"])
   198  
   199      def test_font_check(self):
   200          self.assertTrue(ck.font_check(64, [60])["pass"])
   201          self.assertFalse(ck.font_check(48, [60])["pass"])
   202          self.assertFalse(ck.font_check(64, [30])["pass"])
   203  
   204      def test_overlap_frames_fail_on_three_rows_or_double_text(self):
   205          vis = [{"t": 1, "rows": 1, "text_px": 1000}, {"t": 2, "rows": 2, "text_px": 1100}]
   206          self.assertTrue(ck.overlap_frame_check(vis, [{"t": 1.2, "rows": 2, "text_px": 1200}])["pass"])
   207          self.assertFalse(ck.overlap_frame_check(vis, [{"t": 1.2, "rows": 3, "text_px": 1200}])["pass"])
   208          self.assertFalse(ck.overlap_frame_check(vis, [{"t": 1.2, "rows": 2, "text_px": 2400}])["pass"])
   209          self.assertFalse(ck.overlap_frame_check(vis, [])["pass"])
   210  
   211      def test_ocr_phrase_threshold(self):
   212          good = [{"i": k, "want": "a b", "got": "a b", "score": 0.95} for k in range(10)]
   213          self.assertTrue(ck.ocr_phrase_check(good)["pass"])
   214          bad = good[:5] + [{"i": k, "want": "a b", "got": "x", "score": 0.2} for k in range(5)]
   215          self.assertFalse(ck.ocr_phrase_check(bad)["pass"])
   216          self.assertFalse(ck.ocr_phrase_check([])["pass"])
   217  
   218      def test_ocr_text_left_over_from_another_chunk_fails_at_once(self):
   219          """Found in the v1 render: 'simple.' was never faded out and showed behind every later chunk ('thenle.')."""
   220          good = [{"i": k, "want": "Run every check, then", "got": "Run every check, then", "score": 1.0} for k in range(19)]
   221          stale = {"i": 19, "want": "Run every check, then", "got": "Run every check, thenle.", "score": 0.95}
   222          r = ck.ocr_phrase_check(good + [stale])
   223          self.assertFalse(r["pass"], r)
   224          self.assertIn("stray", r["value"])
   225  
   226  
   227  def vtt_of(cues):
   228      from cut import pack as pk
   229      ph = pk.phrases(cues)
   230      ts = lambda t: "00:00:%06.3f" % t                                              # noqa: E731
   231      return "WEBVTT\n\n" + "\n\n".join(f"{ts(p['s'])} --> {ts(p['e'])}\n{p['text']}" for p in ph) + "\n"
   232  
   233  
   234  class VttScheduleTests(unittest.TestCase):
   235      CUES = [cue("We", 0.5, 0.7), cue("built", 0.75, 1.0), cue("this", 1.05, 1.3), cue("today", 1.35, 1.8), cue("really", 2.5, 2.9), cue("fast", 2.95, 3.3)]
   236  
   237      def test_vtt_matches_and_detects_a_changed_word_or_time(self):
   238          text = vtt_of(self.CUES)
   239          self.assertTrue(ck.vtt_check(text, self.CUES)["pass"])
   240          self.assertFalse(ck.vtt_check(text.replace("built", "bought"), self.CUES)["pass"])
   241          self.assertFalse(ck.vtt_check(None, self.CUES)["pass"])
   242          self.assertFalse(ck.vtt_check(text.replace("00:00:00.500", "00:00:00.700"), self.CUES)["pass"])
   243  
   244      def chunks(self, overlap=False):
   245          return {"chunks": [{"i": 0, "text": "We built this today", "first_s": 0.5, "last_e": 1.8, "in_s": 0.44, "late_by": 0.0, "out_s": 2.0, "out_e": 2.2},
   246                             {"i": 1, "text": "really fast", "first_s": 2.5, "last_e": 3.3, "in_s": 2.1 if overlap else 2.44, "late_by": 0.0, "out_s": 3.4, "out_e": 3.6}]}
   247  
   248      def test_schedule_passes_when_clean(self):
   249          r = by_id(ck.schedule_checks(self.chunks(), self.CUES))
   250          self.assertTrue(r["captions.schedule"]["pass"] and r["captions.no_overlap"]["pass"] and r["captions.late"]["pass"])
   251  
   252      def test_overlapping_chunks_fail(self):
   253          self.assertFalse(by_id(ck.schedule_checks(self.chunks(overlap=True), self.CUES))["captions.no_overlap"]["pass"])
   254  
   255      def test_wrong_words_or_no_schedule_fail(self):
   256          s = self.chunks()
   257          s["chunks"][1]["text"] = "really slow"
   258          self.assertFalse(by_id(ck.schedule_checks(s, self.CUES))["captions.schedule"]["pass"])
   259          r = by_id(ck.schedule_checks(None, self.CUES))
   260          self.assertFalse(r["captions.schedule"]["pass"] or r["captions.no_overlap"]["pass"])
   261  
   262      def test_late_chunk_is_a_warning(self):
   263          s = self.chunks()
   264          s["chunks"][1]["late_by"] = 0.4
   265          c = by_id(ck.schedule_checks(s, self.CUES))["captions.late"]
   266          self.assertFalse(c["pass"])
   267          self.assertEqual(c["level"], "warn")
   268  
   269  
   270  class HookEndingTests(unittest.TestCase):
   271      def test_day_label_strict_vs_loose(self):
   272          self.assertEqual(ck.day_label_match("DAY 01", 1), (True, True))
   273          self.assertEqual(ck.day_label_match("DAY 1", 1)[0], False)
   274          self.assertFalse(ck.day_label_match("DAY 02", 1)[0])
   275          self.assertEqual(ck.day_label_match("noise", 1), (False, False))
   276          self.assertFalse(ck.day_label_match("ODAY 01 x", 1)[0])
   277  
   278      def test_begging_in_any_part_fails(self):
   279          self.assertTrue(ck.no_begging_check({"speech": "we built a thing", "question": "what next?"})["pass"])
   280          for phrase in ("please follow us", "subscribe now", "link in bio", "smash that like"):
   281              self.assertFalse(ck.no_begging_check({"speech": "x", "last frame": phrase})["pass"], phrase)
   282  
   283      def test_first_frame_goes_to_a_person_when_jev_is_down(self):
   284          def down(*a, **k):
   285              raise RuntimeError("no jev")
   286          with tempfile.TemporaryDirectory() as t:
   287              vid = Path(t) / "v.mp4"
   288              subprocess_run = __import__("subprocess").run
   289              subprocess_run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-f", "lavfi", "-i", "testsrc=s=270x480:d=1:r=30", str(vid)], check=True)
   290              r = by_id(ck.first_frame_checks(vid, Path(t), ask=down))
   291          self.assertEqual((r["hook.first_frame"]["level"], r["hook.first_frame"]["pass"]), ("human", False))
   292          self.assertEqual((r["rules.ai_person"]["level"], r["rules.ai_person"]["pass"]), ("human", False))
   293  
   294      def test_local_only_first_frame_never_asks_jev(self):
   295          """MAUSBOT-JOB-01: a --local-only real-footage cut sent its first frame to Jev from QC. A local pack goes to a person."""
   296          def boom(*a, **k):
   297              raise AssertionError("Jev was asked about a local-only frame")
   298          with tempfile.TemporaryDirectory() as t:
   299              vid = Path(t) / "v.mp4"
   300              __import__("subprocess").run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-f", "lavfi", "-i", "testsrc=s=270x480:d=1:r=30", str(vid)], check=True)
   301              r = by_id(ck.first_frame_checks(vid, Path(t), ask=boom, local=True))
   302              self.assertFalse((Path(t) / "first-frame.png").exists())
   303          for cid in ("hook.first_frame", "rules.ai_person"):
   304              self.assertEqual((r[cid]["level"], r[cid]["pass"]), ("human", False))
   305              self.assertIn("local-only", r[cid]["value"])
   306  
   307      def test_jev_ask_refuses_images_when_local_only(self):
   308          import os
   309          from unittest import mock
   310          from cut import jev
   311          sent = []
   312          with mock.patch.dict(os.environ, {jev.LOCAL_ONLY_ENV: "1"}):
   313              with self.assertRaises(jev.LocalOnlyRefused):
   314                  jev.ask({"x": 1}, {"q": jev.yes_no("q?")}, {"img": Path("/nope.png")}, step="t", runner=sent.append)
   315          self.assertEqual(sent, [])
   316  
   317  
   318  class RemovedWordsTests(unittest.TestCase):
   319      def take(self):
   320          return {"L1-t1": {"words": [{"w": "this", "s": 0.5, "e": 0.8}, {"w": "um", "s": 1.0, "e": 1.2}, {"w": "ready", "s": 1.6, "e": 2.0}]}}
   321  
   322      def edl(self, removed):
   323          return {"picked_takes": {"L1-t1": "L1"}, "words": [{"take": "L1-t1", "src_s": 0.5}, {"take": "L1-t1", "src_s": 1.6}],
   324                  "removed": [{"take": "L1-t1", "words": removed}] if removed is not None else []}
   325  
   326      def test_recorded_filler_is_fine(self):
   327          p, n = ck.removed_words_problems(self.edl([{"w": "um", "s": 1.0, "e": 1.2, "kind": "filler"}]), self.take())
   328          self.assertEqual((p, n), ([], 3))
   329  
   330      def test_unrecorded_word_is_a_problem(self):
   331          p, _ = ck.removed_words_problems(self.edl(None), self.take())
   332          self.assertEqual(len(p), 1)
   333  
   334      def test_negation_or_undecided_content_is_a_problem(self):
   335          t = self.take()
   336          t["L1-t1"]["words"][1]["w"] = "not"
   337          p, _ = ck.removed_words_problems(self.edl([{"w": "not", "s": 1.0, "e": 1.2, "kind": "negation"}]), t)
   338          self.assertIn("negation", p[0]["why"])
   339          p, _ = ck.removed_words_problems(self.edl([{"w": "um", "s": 1.0, "e": 1.2, "kind": "content"}]), self.take())
   340          self.assertIn("decision", p[0]["why"])
   341          p, _ = ck.removed_words_problems(self.edl([{"w": "um", "s": 1.0, "e": 1.2, "kind": "content", "decision": "aside"}]), self.take())
   342          self.assertEqual(p, [])
   343  
   344      def test_missing_take_is_a_problem(self):
   345          p, _ = ck.removed_words_problems(self.edl([]), {})
   346          self.assertEqual(len(p), 1)
   347  
   348  
   349  class PublishScanTests(unittest.TestCase):
   350      def test_real_code_is_clean(self):
   351          r = ck.publish_scan(Path(__file__).resolve().parents[2])
   352          self.assertGreater(r["files"], 10)
   353          self.assertEqual(r["hits"], [])
   354  
   355      def test_network_import_and_posting_host_are_found(self):
   356          with tempfile.TemporaryDirectory() as t:
   357              for sub in ("cut", "qc"):
   358                  (Path(t) / sub).mkdir()
   359              (Path(t) / "cut" / "x.py").write_text("import requests\n")
   360              (Path(t) / "qc" / "y.py").write_text("U = 'https://graph." + "instagram.com/v1'\n")
   361              r = ck.publish_scan(Path(t))
   362          self.assertEqual(len(r["hits"]), 2)
   363  
   364  
   365  class SensitiveCheckTests(unittest.TestCase):
   366      def scan(self, **over):
   367          s = {"unmasked_hits": 0, "masked_hits": 0, "frames": 60, "ocr_frames": 60, "jev_frames": 30, "jev_expected": 30, "jev_ok": True,
   368               "jev_note": "", "video_sha256": "a" * 64, "excerpts": {"residual_hits": 0, "frames": 20, "ocr_frames": 20, "jev_ok": True, "jev_frames": 10, "jev_expected": 10}}
   369          s.update(over)
   370          return s
   371  
   372      def run_(self, s, tick=None):
   373          return by_id(ck.sensitive(s, video_sha="a" * 64, duration=30.0, tick=tick))
   374  
   375      def test_clean_scan_passes_but_the_tick_is_still_human(self):
   376          r = self.run_(self.scan())
   377          self.assertTrue(all(r[k]["pass"] for k in ("sensitive.hits", "sensitive.file", "sensitive.coverage", "sensitive.jev", "sensitive.excerpts")))
   378          self.assertFalse(r["sensitive.human_tick"]["pass"])
   379          self.assertEqual(r["sensitive.human_tick"]["level"], "human")
   380  
   381      def test_scan_of_another_file_fails(self):
   382          self.assertFalse(self.run_(self.scan(video_sha256="b" * 64))["sensitive.file"]["pass"])
   383  
   384      def test_short_or_partial_coverage_fails(self):
   385          self.assertFalse(self.run_(self.scan(frames=20, ocr_frames=20))["sensitive.coverage"]["pass"])
   386          self.assertFalse(self.run_(self.scan(ocr_frames=55))["sensitive.coverage"]["pass"])
   387  
   388      def test_jev_gap_fails(self):
   389          self.assertFalse(self.run_(self.scan(jev_ok=False))["sensitive.jev"]["pass"])
   390          self.assertFalse(self.run_(self.scan(jev_frames=10))["sensitive.jev"]["pass"])
   391  
   392      def test_excerpt_residual_or_missing_record_fails(self):
   393          self.assertFalse(self.run_(self.scan(excerpts={"residual_hits": 1, "frames": 20, "ocr_frames": 20, "jev_ok": True, "jev_frames": 10, "jev_expected": 10}))["sensitive.excerpts"]["pass"])
   394          self.assertFalse(self.run_(self.scan(excerpts=None))["sensitive.excerpts"]["pass"])
   395  
   396      def test_only_a_verified_tick_turns_the_tick_on(self):
   397          self.assertTrue(self.run_(self.scan(), {"ok": True, "approver": "devin", "digest": "d" * 64, "reasons": []})["sensitive.human_tick"]["pass"])
   398          self.assertFalse(self.run_(self.scan(), {"ok": False, "reasons": ["no approval"], "digest": None})["sensitive.human_tick"]["pass"])
   399          # a pack file named tick.json in the scan record changes nothing
   400          self.assertFalse(self.run_(self.scan(human_tick={"by": "me"}))["sensitive.human_tick"]["pass"])
   401  
   402  
   403  if __name__ == "__main__":
   404      unittest.main()
   405  
   406  
   407  class ConfirmBannedFramesTests(unittest.TestCase):
   408      """The 1 fps OCR read of dim terminal text came back as 'results P' for 'result: PASS' and hit the banned word. A second read decides."""
   409  
   410      class Hg7:
   411          def __init__(self, second):
   412              self.second = second
   413  
   414          def scan_text(self, text, pol, where):
   415              return [f"{where}: banned phrase 'results': '{text[:10]}'"] if self.second in text else []
   416  
   417      def test_only_banned_phrase_frame_hits_are_second_read_and_non_frame_findings_stay(self):
   418          import re
   419          from qc import runner
   420          self.assertTrue(re.match(runner._FRAME_HIT, "frame at 22s: banned phrase 'results': 'x'"))
   421          self.assertTrue(re.match(runner._FRAME_HIT, "frame at 22s: shows a price (price_approved is false): '$5'"))
   422          self.assertIsNone(re.match(runner._FRAME_HIT, "frame at 22s: shows the withheld product name (name_approved is false): 'x'"))
   423          self.assertIsNone(re.match(runner._FRAME_HIT, "hook: banned phrase 'best'"))
   424          kept, dropped = runner.confirm_banned_frames(Path("/nonexistent.mp4"), ["hook: banned phrase 'best'", "frame at 3s: price '$5'"], None, self.Hg7("zz"), Path(tempfile.mkdtemp()))
   425          self.assertEqual((len(kept), dropped), (2, []))
   426  
   427      def test_a_price_hit_needs_a_second_read_and_a_real_price_stands(self):
   428          """P13-D8-7: '€ 0' read from a dim cursor glyph failed one render of three identical edits. A price on screen reads again; noise does not."""
   429          import shutil
   430          import subprocess
   431          from qc import runner
   432  
   433          class PriceHg7:
   434              def __init__(self, text):
   435                  self.text = text
   436  
   437              def scan_text(self, t, pol, where):
   438                  return [f"{where}: shows a price (price_approved is false): {t[:6]!r}"] if self.text in t else []
   439  
   440          tmp = Path(tempfile.mkdtemp())
   441          try:
   442              from cut import seeded
   443              png = seeded._plant_png(tmp / "p.png", "$49 per month", y=900, size=72)
   444              vid = tmp / "v.mp4"
   445              subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-loop", "1", "-i", str(png), "-t", "1", "-r", "5", "-pix_fmt", "yuv420p", str(vid)],
   446                             capture_output=True)
   447              self.assertTrue(vid.is_file())
   448              f = ["frame at 0s: shows a price (price_approved is false): 'x'"]
   449              kept, dropped = runner.confirm_banned_frames(vid, f, None, PriceHg7("49"), tmp)
   450              self.assertEqual((kept, dropped), (f, []))
   451              kept, dropped = runner.confirm_banned_frames(vid, f, None, PriceHg7("zzzz"), tmp)
   452              self.assertEqual((kept, dropped), ([], f))
   453          finally:
   454              shutil.rmtree(tmp, ignore_errors=True)

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py --grep 'HG7|hg7|vtt_text|shipped_texts' 03-pipelines/verify/tests/test*.py" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 30ms:
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 03-pipelines/qc/tests/test_checks.py 1 148' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 65ms:
     1  """QC logic on synthetic data: edit distance, percentile, cue alignment, the quiet-word check (a lost negation must fail),
     2  onset check, summary."""
     3  from __future__ import annotations
     4  
     5  import unittest
     6  
     7  from qc import checks as ck
     8  
     9  HOP = 0.01
    10  
    11  
    12  def curve(spans, total, loud=-20.0, quiet=-80.0):
    13      lv = [quiet] * int(total / HOP)
    14      for a, b, db in spans:
    15          for i in range(int(a / HOP), int(b / HOP)):
    16              lv[i] = db
    17      return lv
    18  
    19  
    20  def cue(w, s, e):
    21      return {"w": w, "s": s, "e": e}
    22  
    23  
    24  class MathTests(unittest.TestCase):
    25      def test_edit_distance(self):
    26          self.assertEqual(ck.edit_distance(list("kitten"), list("sitting")), 3)
    27          self.assertEqual(ck.edit_distance([], ["a"]), 1)
    28          self.assertEqual(ck.edit_distance(["a", "b"], ["a", "b"]), 0)
    29  
    30      def test_percentile(self):
    31          self.assertEqual(ck.percentile([1, 2, 3, 4, 5], 0.5), 3)
    32          self.assertAlmostEqual(ck.percentile([0, 10], 0.95), 9.5)
    33          self.assertEqual(ck.percentile([], 0.5), 0.0)
    34  
    35      def test_align_cues_pairs_words_through_a_miss(self):
    36          cues = [cue("We", 0, .2), cue("do", .2, .4), cue("not", .4, .6), cue("know", .6, .9)]
    37          hyp = [{"w": "we", "s": 0.0, "e": .2}, {"w": "do", "s": .2, "e": .4}, {"w": "know", "s": .6, "e": .9}]
    38          pairs = ck.align_cues(cues, hyp)
    39          self.assertIsNone(pairs[2][1])
    40          self.assertEqual(pairs[3][1]["w"], "know")
    41  
    42  
    43  class QuietWordTests(unittest.TestCase):
    44      cues = [cue("We", 1.0, 1.2), cue("do", 1.2, 1.4), cue("not", 1.4, 1.6), cue("know", 1.6, 1.9)]
    45      hyp_all = [{"w": "we", "s": 1.0, "e": 1.2}, {"w": "do", "s": 1.2, "e": 1.4}, {"w": "not", "s": 1.4, "e": 1.6}, {"w": "know", "s": 1.6, "e": 1.9}]
    46  
    47      def test_all_heard_passes(self):
    48          lv = curve([(1.0, 1.9, -20.0)], 3.0)
    49          q = ck.quiet_words(self.cues, self.hyp_all, lv)
    50          self.assertEqual((q["lost"], q["misheard"], q["lost_negations"]), ([], [], []))
    51  
    52      def test_lost_negation_is_caught(self):
    53          # the audio under "not" is 40 dB down: the cutter's gate removed it; the captions still say not
    54          lv = curve([(1.0, 1.4, -20.0), (1.4, 1.6, -64.0), (1.6, 1.9, -20.0)], 3.0)
    55          hyp = [h for h in self.hyp_all if h["w"] != "not"]
    56          checks, q = ck.truth(self.cues, hyp, lv)
    57          self.assertEqual([x["word"] for x in q["lost_negations"]], ["not"])
    58          neg = next(c for c in checks if c["id"] == "truth.negation")
    59          self.assertFalse(neg["pass"])
    60  
    61      def test_transcript_miss_with_sound_present_is_misheard_not_lost(self):
    62          lv = curve([(1.0, 1.9, -20.0)], 3.0)
    63          hyp = [h for h in self.hyp_all if h["w"] != "know"]
    64          q = ck.quiet_words(self.cues, hyp, lv)
    65          self.assertEqual([x["word"] for x in q["misheard"]], ["know"])
    66          self.assertEqual(q["lost"], [])
    67  
    68      def test_lost_content_word_needs_a_decision(self):
    69          cues = [cue("We", 1.0, 1.2), cue("build", 1.2, 1.6)]
    70          lv = curve([(1.0, 1.2, -20.0), (1.2, 1.6, -70.0)], 3.0)
    71          hyp = [{"w": "we", "s": 1.0, "e": 1.2}]
    72          q = ck.quiet_words(cues, hyp, lv)
    73          self.assertEqual(len(q["unresolved"]), 1)
    74          q2 = ck.quiet_words(cues, hyp, lv, decisions=[{"word": "build", "s": 1.2, "decision": "drop the caption"}])
    75          self.assertEqual(q2["unresolved"], [])
    76  
    77  
    78  class OnsetTests(unittest.TestCase):
    79      def test_onset_after_pause_matches_cue_start(self):
    80          lv = curve([(1.0, 1.5, -20.0), (2.0, 2.5, -20.0)], 3.0)
    81          cues = [cue("a", 1.0, 1.5), cue("b", 2.0, 2.5)]
    82          d = ck.onset_check(cues, lv)
    83          self.assertTrue(d)
    84          self.assertLess(max(d), 0.03)
    85  
    86      def test_late_caption_shows_up(self):
    87          lv = curve([(1.0, 1.5, -20.0), (2.0, 2.5, -20.0)], 3.0)
    88          cues = [cue("a", 1.0, 1.5), cue("b", 2.25, 2.5)]
    89          self.assertGreater(max(ck.onset_check(cues, lv)), 0.2)
    90  
    91  
    92  class SummaryTests(unittest.TestCase):
    93      def test_summary_counts_levels(self):
    94          cs = [ck.chk("a", "D1", "a", True), ck.chk("b", "D1", "b", False, level="warn"), ck.chk("c", "D6", "c", False, level="human"),
    95                ck.chk("d", "D1", "d", False)]
    96          s = ck.summarize(cs)
    97          self.assertFalse(s["passed"])
    98          self.assertEqual((s["required"], s["required_passed"]), (2, 1))
    99          self.assertEqual(s["warnings"], ["b"])
   100          self.assertEqual(s["needs_person"], ["c"])
   101  
   102  
   103  if __name__ == "__main__":
   104      unittest.main()
   105  
   106  
   107  # ---- review fixes (P06 B1-B8, W1-W18) -------------------------------------------------------
   108  import json
   109  import tempfile
   110  from pathlib import Path
   111  
   112  
   113  def ffprobe_doc(**over):
   114      v = {"codec_type": "video", "codec_name": "h264", "pix_fmt": "yuv420p", "profile": "High", "width": 1080, "height": 1920,
   115           "r_frame_rate": "30/1", "avg_frame_rate": "30/1", "bit_rate": "9500000", "sample_aspect_ratio": "1:1"}
   116      a = {"codec_type": "audio", "codec_name": "aac", "sample_rate": "48000", "channels": 2}
   117      v.update(over.pop("video", {}))
   118      a.update(over.pop("audio", {}))
   119      return {"streams": [v, a], "format": {"duration": over.pop("duration", "30.0"), "tags": over.pop("tags", {})}}
   120  
   121  
   122  def by_id(checks):
   123      return {c["id"]: c for c in checks}
   124  
   125  
   126  class ContainerTests(unittest.TestCase):
   127      PROXY = {"streams": [{"codec_type": "video", "width": 480, "height": 854}]}
   128  
   129      def run_(self, info=None, proxy="ok", size=3_000_000, corners=None):
   130          corners = {"top-left@0.5": ""} if corners is None else corners
   131          px = self.PROXY if proxy == "ok" else None
   132          return by_id(ck.container_checks(info or ffprobe_doc(), px, size if px else None, corners=corners))
   133  
   134      def test_clean_passes_everything(self):
   135          self.assertTrue(all(c["pass"] for c in self.run_().values()))
   136  
   137      def test_each_doctored_property_fails_its_own_check(self):
   138          cases = [("container.size", dict(video={"width": 720})), ("container.codec", dict(video={"pix_fmt": "yuv444p"})),
   139                   ("container.profile", dict(video={"profile": "Main"})), ("container.fps", dict(video={"r_frame_rate": "2997/100"})),
   140                   ("container.audio", dict(audio={"sample_rate": "44100"})), ("container.duration", dict(duration="12.0")),
   141                   ("container.bitrate", dict(video={"bit_rate": "4000000"}))]
   142          for cid, over in cases:
   143              with self.subTest(cid):
   144                  r = self.run_(ffprobe_doc(**over))
   145                  self.assertFalse(r[cid]["pass"], cid)
   146                  self.assertEqual([k for k, c in r.items() if not c["pass"]], [cid])
   147  
   148      def test_missing_proxy_fails_and_oversize_proxy_fails(self):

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
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 06-templates/motion/_tools/hg7.py' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 03-pipelines/verify/checklib.py 110 169' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 03-pipelines/qc/tests/test_tick.py' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 03-pipelines/cut/common.py 1 34' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 03-pipelines/cut/common.py 145 161' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc "python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py --grep '"'^def rules|hg7|def publish_scan'"' 03-pipelines/qc/checks.py" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 96ms:
     1  """The privacy tick follows the gate ledger and nothing else (P06 review B2: a file in the pack could tick it)."""
     2  from __future__ import annotations
     3  
     4  import json
     5  import shutil
     6  import tempfile
     7  import unittest
     8  from datetime import datetime, timedelta, timezone
     9  from pathlib import Path
    10  
    11  from _lib.data import Store
    12  from _lib.paths import engine_root
    13  from cut.seeded import CHANNEL, DEVIN
    14  from gate import envelope as E, identity, ledger
    15  from qc.tick import verify_tick
    16  
    17  NOW = datetime.now(timezone.utc)
    18  
    19  
    20  def request(video: Path, ref: str = "cut-day01") -> dict:
    21      iso = lambda d: d.isoformat(timespec="seconds").replace("+00:00", "Z")        # noqa: E731
    22      return {"gate": "post", "target_ref": ref, "surface": "instagram_reel", "account": "rehearsal-account", "audience": "public",
    23              "destination": "instagram:rehearsal-account", "payload": {"final_sha256": video.name},
    24              "files": [{"role": "video", "path": str(video)}],
    25              "window": {"not_before": iso(NOW - timedelta(hours=1)), "not_after": iso(NOW + timedelta(hours=48))}}
    26  
    27  
    28  class TickTests(unittest.TestCase):
    29      def setUp(self):
    30          self.t = tempfile.TemporaryDirectory()
    31          base = Path(self.t.name)
    32          root = engine_root()
    33          tmp = base / "root"
    34          (tmp / "02-stack").mkdir(parents=True)
    35          (tmp / "05-brand").mkdir(parents=True)
    36          for rel in ("02-stack/budget.json", "02-stack/versions.lock.json", "05-brand/people.json"):
    37              shutil.copy(root / rel, tmp / rel)
    38          self.store = Store(tmp)
    39          self.store.ensure_files()
    40          self.people = identity.load(tmp)
    41          self.v1, self.v2 = base / "v1.mp4", base / "v2.mp4"
    42          self.v1.write_bytes(b"first video bytes")
    43          self.v2.write_bytes(b"second video bytes")
    44          self.k = 0
    45  
    46      def tearDown(self):
    47          self.t.cleanup()
    48  
    49      def tick(self, video):
    50          return verify_tick(video, self.store, self.people, rehearsal=True)
    51  
    52      def register(self, video, ref="cut-day01"):
    53          env = E.build(request(video, ref), action="handoff")
    54          ledger.register(self.store, env, rehearsal=True)
    55          return E.digest(env)
    56  
    57      def card(self, d, ts_k=1):
    58          ts = f"{(NOW - timedelta(minutes=30)).timestamp():.0f}.{ts_k:06d}"
    59          ledger.record_card(self.store, d, carrier="slack_thread", channel=CHANNEL, ts=ts, rehearsal=True)
    60          return ts
    61  
    62      def reply(self, d, card_ts, user=DEVIN, text=None):
    63          msg = {"type": "message", "user": user, "text": text or f"approve {E.short(d)}",
    64                 "ts": f"{(NOW - timedelta(minutes=10)).timestamp():.0f}.{self.k + 7:06d}", "thread_ts": card_ts}
    65          self.k += 1
    66          return ledger.record_decision(self.store, self.people, carrier="slack_thread", message=msg, channel=CHANNEL, thread_ts=card_ts,
    67                                        rehearsal=True, now=NOW)
    68  
    69      def test_nothing_registered_is_not_ticked(self):
    70          r = self.tick(self.v1)
    71          self.assertFalse(r["ok"])
    72          self.assertTrue(r["reasons"])
    73  
    74      def test_a_person_approving_the_exact_video_ticks_it(self):
    75          d = self.register(self.v1)
    76          self.assertEqual(self.reply(d, self.card(d))["status"], "recorded")
    77          r = self.tick(self.v1)
    78          self.assertTrue(r["ok"], r["reasons"])
    79          self.assertEqual(r["digest"], d)
    80          self.assertTrue(r["approver"])
    81  
    82      def test_registered_without_a_reply_is_not_ticked(self):
    83          d = self.register(self.v1)
    84          self.card(d)
    85          self.assertFalse(self.tick(self.v1)["ok"])
    86  
    87      def test_approval_of_v1_does_not_tick_v2_and_a_newer_registration_supersedes(self):
    88          d1 = self.register(self.v1)
    89          self.reply(d1, self.card(d1, 1))
    90          self.assertFalse(self.tick(self.v2)["ok"])
    91          self.register(self.v2)
    92          self.assertFalse(self.tick(self.v1)["ok"], "v1 is superseded once v2 is registered for the same target")
    93          self.assertFalse(self.tick(self.v2)["ok"])
    94  
    95      def test_changed_bytes_after_approval_are_not_ticked(self):
    96          d = self.register(self.v1)
    97          self.reply(d, self.card(d))
    98          self.v1.write_bytes(b"first video bytes, edited afterwards")
    99          self.assertFalse(self.tick(self.v1)["ok"])
   100  
   101      def test_a_file_named_tick_json_beside_the_video_changes_nothing(self):
   102          (self.v2.parent / "tick.json").write_text(json.dumps({"schema": "tick-v1", "by": "anyone", "final_sha256": "x"}))
   103          (self.v2.parent / "tick-day01-v2.json").write_text("{}")
   104          self.assertFalse(self.tick(self.v2)["ok"])
   105  
   106      def test_a_reply_from_someone_who_may_not_decide_is_not_ticked(self):
   107          d = self.register(self.v1)
   108          ts = self.card(d)
   109          r = self.reply(d, ts, user="UNOTAPERSON1")
   110          self.assertNotEqual(r["status"], "recorded")
   111          self.assertFalse(self.tick(self.v1)["ok"])
   112  
   113      def test_a_forged_approval_row_with_no_audit_record_is_not_ticked(self):
   114          d1 = self.register(self.v1)
   115          self.reply(d1, self.card(d1))
   116          d2 = self.register(self.v2, ref="cut-day02")
   117          self.card(d2, 2)
   118          real = [a for a in ledger.approval_rows(self.store, True) if a["digest"] == d1][0]
   119          forged = {k: v for k, v in real.items() if k not in ("id", "created_at", "idempotency_key", "supersedes")}
   120          forged["digest"] = d2
   121          try:
   122              self.store.append("approvals", forged, rehearsal=True)
   123          except Exception:                                      # the store itself refused the forgery: also fine
   124              pass
   125          r = self.tick(self.v2)
   126          self.assertFalse(r["ok"], r)
   127  
   128      def test_no_store_never_ticks_and_a_broken_store_does_not_crash(self):
   129          self.assertFalse(verify_tick(self.v1, None, self.people, rehearsal=True)["ok"])
   130          r = verify_tick(self.v1, object(), self.people, rehearsal=True)
   131          self.assertFalse(r["ok"])
   132  
   133  
   134  if __name__ == "__main__":
   135      unittest.main()

 succeeded in 108ms:
     1  """HG7 text gate, shared by `mb` and daily-v1 `build.py`.
     2  
     3  One rule: every string that can reach the screen (hook, captions, block variables, labels) goes through
     4  `scan_texts` before a project is written, and the rendered frames go through `ocr_gate` before a cut is
     5  accepted. While `name_approved` is false the withheld names (`name`, `product_name`, `name_candidates`)
     6  may not appear anywhere. While `price_approved` is false no price may appear anywhere. Banned phrases
     7  and patterns from `05-brand/claims.md` apply always. Pure standard library for the text gate; the OCR gate
     8  calls the `tesseract` binary when it is on PATH and says so when it is not.
     9  """
    10  import json, re, shutil, subprocess, tempfile, unicodedata
    11  from pathlib import Path
    12  
    13  
    14  def norm(s):
    15      s = unicodedata.normalize("NFKC", str(s))
    16      s = re.sub(r"[​-‏⁠﻿­]", "", s)        # zero-width and soft hyphen
    17      return s
    18  
    19  
    20  def squash(s):
    21      return re.sub(r"[^a-z0-9]+", "", norm(s).lower())
    22  
    23  
    24  def load_policy(brand_path, claims_path=None):
    25      brand = json.loads(Path(brand_path).read_text())
    26      claims_path = Path(claims_path) if claims_path else Path(brand_path).parent / "claims.md"
    27      spec = json.loads(re.search(r"```json\n(.*?)```", claims_path.read_text(), re.S).group(1))
    28      names = [brand.get("name"), brand.get("product_name")] + list(brand.get("name_candidates") or [])
    29      names = [n.strip() for n in names if isinstance(n, str) and n.strip()]
    30      return {
    31          "name_gate": brand.get("name_approved") is not True,
    32          "price_gate": brand.get("price_approved") is not True,
    33          "names": names,
    34          "phrases": spec["banned_phrases"],
    35          "patterns": spec["banned_patterns"],
    36          "price_patterns": spec.get("price_patterns", []),
    37      }
    38  
    39  
    40  def scan_text(text, policy, where="text"):
    41      """Return a list of finding strings for one piece of on-screen text."""
    42      t = norm(text)
    43      low = t.lower()
    44      out = []
    45      if policy["name_gate"]:
    46          sq = squash(t)
    47          for n in policy["names"]:
    48              word = re.search(rf"(?<![a-z0-9]){re.escape(norm(n).lower())}(?![a-z0-9])", low)
    49              sq_hit = len(squash(n)) >= 4 and squash(n) in sq
    50              if word or sq_hit:
    51                  out.append(f"{where}: shows the withheld product name (name_approved is false): {text!r}")
    52                  break
    53      for ph in policy["phrases"]:
    54          if re.search(rf"(?<![a-z0-9]){re.escape(ph)}(?![a-z0-9])", low):
    55              out.append(f"{where}: banned phrase {ph!r}: {text!r}")
    56      for pat in policy["patterns"]:
    57          if re.search(pat, t, re.I):
    58              out.append(f"{where}: banned pattern {pat}: {text!r}")
    59      if policy["price_gate"]:
    60          for pat in policy["price_patterns"]:
    61              if re.search(pat, t, re.I):
    62                  out.append(f"{where}: shows a price (price_approved is false): {text!r}")
    63                  break
    64      return out
    65  
    66  
    67  def walk_strings(obj, path=""):
    68      if isinstance(obj, str):
    69          yield path or "value", obj
    70          # a JSON string (the caption block takes cues as one) may hide more text
    71          s = obj.strip()
    72          if s[:1] in "[{":
    73              try:
    74                  yield from walk_strings(json.loads(s), path)
    75              except ValueError:
    76                  pass
    77      elif isinstance(obj, dict):
    78          for k, v in obj.items():
    79              yield from walk_strings(v, f"{path}.{k}" if path else str(k))
    80      elif isinstance(obj, (list, tuple)):
    81          for i, v in enumerate(obj):
    82              yield from walk_strings(v, f"{path}[{i}]")
    83  
    84  
    85  def scan_texts(pairs, policy):
    86      """pairs: iterable of (where, text). Also scans the whole run of text joined, so a name split over cues is caught."""
    87      pairs = list(pairs)
    88      out = []
    89      for where, text in pairs:
    90          out += scan_text(text, policy, where)
    91      joined = " ".join(t for _, t in pairs)
    92      for kind in ("withheld product name", "shows a price"):
    93          if not any(kind in f for f in out):
    94              out += [f for f in scan_text(joined, policy, "all on-screen text joined") if kind in f]
    95      return out
    96  
    97  
    98  def ocr_available():
    99      return shutil.which("tesseract") is not None
   100  
   101  
   102  def ocr_image(path):
   103      r = subprocess.run(["tesseract", str(path), "-", "--psm", "11"], capture_output=True, text=True)
   104      return r.stdout
   105  
   106  
   107  def ocr_gate(video, policy, every_s=1.0, workdir=None, ocr=None):
   108      """Sample the rendered video, OCR each frame, scan the text. Returns (findings, frames_checked, ocr_name)."""
   109      ocr = ocr or (ocr_image if ocr_available() else None)
   110      if ocr is None:
   111          return ["ocr unavailable: install tesseract; rendered-frame QC did not run"], 0, "none"
   112      tmp = Path(workdir or tempfile.mkdtemp(prefix="hg7-ocr-"))
   113      tmp.mkdir(parents=True, exist_ok=True)
   114      r = subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", str(video), "-vf", f"fps=1/{every_s:g}", str(tmp / "f%04d.png")], capture_output=True, text=True)
   115      if r.returncode:
   116          return [f"ocr: ffmpeg failed: {r.stderr[-200:]}"], 0, "none"
   117      frames = sorted(tmp.glob("f*.png"))
   118      out = []
   119      for i, f in enumerate(frames):
   120          txt = ocr(f)
   121          out += scan_text(txt, policy, f"frame at {i * every_s:g}s")
   122      return out, len(frames), "tesseract" if ocr is ocr_image else "custom"

 succeeded in 123ms:
   110  def median(xs):
   111      return statistics.median(xs) if xs else None
   112  
   113  
   114  def tempdir(prefix: str = "verify-") -> Path:
   115      return Path(tempfile.mkdtemp(prefix=prefix))
   116  
   117  
   118  def rmtree(p: Path) -> None:
   119      shutil.rmtree(p, ignore_errors=True)
   120  
   121  
   122  def qc_checks(qc: dict, *rubrics: str) -> list[dict]:
   123      """Entries of a qc.json whose rubric code is in `rubrics` (D1..D6)."""
   124      return [c for c in qc.get("checks", []) if c.get("rubric") in rubrics]
   125  
   126  
   127  def qc_ok(qc: dict, *rubrics: str) -> tuple[bool, list[str]]:
   128      es = qc_checks(qc, *rubrics)
   129      bad = [f"{c.get('id')}: {c.get('detail')}" for c in es if not c.get("pass")]
   130      return (bool(es) and not bad), bad
   131  
   132  
   133  def count_words(s: str) -> int:
   134      return len(re.findall(r"[A-Za-z0-9'’\-]+", s))
   135  
   136  
   137  def pytest_part(ctx, name: str, *paths: str, min_tests: int = 1, extra: tuple = (), require: tuple = ()) -> tuple[str, bool, str]:
   138      """Run pytest over `paths` (uv, python 3.12) and return a part. It passes only when pytest exits 0, at least `min_tests`
   139      passed, NO test was skipped, expected-failed, deselected or errored (a green run that did not run a test proves nothing
   140      about it), and every name in `require` is the name of a test that PASSED in this run. A `require` entry is a test
   141      function name, or a node-id fragment such as `test_b2.py::VersionTwo::test_x`. A caller that knows which tests its row
   142      needs names them: fifteen unrelated passing tests cannot stand in for the planted-mutation tests (RUBRIC B1 to B5)."""
   143      argv = ["uv", "run", "--no-project", "--python", "3.12", "--with", "pytest", "python", "-m", "pytest", "-q", "-p", "no:cacheprovider",
   144              "-rA", *extra, *paths]
   145      c = ctx.sh(argv, timeout=900)
   146      # Captured test stdout precedes pytest's own final report and proves no result.
   147      headers = list(re.finditer(r"^=+ short test summary info =+[ \t]*$", c.out, re.M))
   148      report = c.out[headers[-1].end():] if headers else ""
   149      summaries = re.findall(r"^(?:=+ )?\d+ [^\n]+ in \d+(?:\.\d+)?s[^\n]*$", report, re.M)
   150      summary = summaries[-1] if summaries else ""
   151      m = re.search(r"(\d+) passed", summary)
   152      f = re.search(r"(\d+) failed", summary)
   153      n = int(m.group(1)) if m else 0
   154      failed = re.findall(r"^FAILED (\S+)", report, re.M)
   155      passed_ids = re.findall(r"^PASSED (\S+)", report, re.M)
   156      passed_names = {i.split("[", 1)[0].split("::")[-1] for i in passed_ids}
   157      not_run = {k: int(v) for v, k in re.findall(r"(\d+) (skipped|xfailed|xpassed|deselected|errors?)\b", summary)}
   158      missing = [r for r in require if r not in passed_names and not ("::" in r and any(
   159          re.search(r"(?:^|/|::)" + re.escape(r) + r"(?=$|::)", i.split("[", 1)[0]) for i in passed_ids))]
   160      ok = c.ok and n >= min_tests and not f and not not_run and not missing
   161      detail = f"{n} passed" + (f", {f.group(1)} failed: {', '.join(x.split('::')[-1] for x in failed[:3])}" if f else "")
   162      if not_run:
   163          detail += f"; not run or not clean: {not_run}"
   164      if require:
   165          detail += f"; named tests passed {len(require) - len(missing)}/{len(require)}" + (f", missing {missing[:4]}" if missing else "")
   166      return (name, ok, detail + f"; exit {c.rc}" + ("; timed out" if c.timed_out else "") + ("; truncated" if c.truncated else ""))
   167  
   168  
   169  def cmd_json(cmd):

 succeeded in 121ms:
   145      out["hyperframes"] = HF.split("@")[1]
   146      return out
   147  
   148  
   149  # ---- whisper -------------------------------------------------------------------------------
   150  def whisper_model() -> Path:
   151      from _lib import versions
   152      lock = versions.load_lock()
   153      pat = os.path.expanduser(lock["tools"]["whisper-cli"]["files"][0]["glob"])
   154      hits = sorted(glob.glob(pat))
   155      if not hits:
   156          raise CutError("whisper large-v3-turbo model file not found (see 02-stack/versions.lock.json)")
   157      return Path(hits[0])
   158  
   159  
   160  def lexicon_prompt(root: Path | None = None, limit: int = 700) -> str:
   161      """The whisper initial prompt: lexicon terms, joined, capped. Comment lines are skipped."""

 succeeded in 110ms:
03-pipelines/qc/checks.py:640:def publish_scan(code_root: Path) -> dict:
03-pipelines/qc/checks.py:654:def rules(texts: list[tuple[str, str]], *, brand_path: Path, claims_path: Path, frame_findings: list[str], frames_checked: int,
03-pipelines/qc/checks.py:661:    import hg7
03-pipelines/qc/checks.py:662:    pol = hg7.load_policy(str(brand_path), str(claims_path))
03-pipelines/qc/checks.py:665:        found += hg7.scan_text(t, pol, where)

 succeeded in 124ms:
     1  """Shared helpers of the cut pipeline: paths, the sanitised subprocess, ffprobe, whisper, WAV maths.
     2  
     3  Everything runs with the cleaned tool environment (HG4): no API key, token or billed Anthropic or OpenAI variable
     4  reaches ffmpeg, whisper-cli, tesseract or HyperFrames. Standard library only: heavy pixel work goes to a `uv run
     5  --with pillow` child (see draw_worker.py).
     6  """
     7  from __future__ import annotations
     8  
     9  import array
    10  import glob
    11  import json
    12  import math
    13  import os
    14  import re
    15  import shutil
    16  import subprocess
    17  import wave
    18  from pathlib import Path
    19  
    20  from _lib import envsafe
    21  from _lib.hashing import sha256_file
    22  from _lib.paths import engine_root
    23  
    24  FPS = 30
    25  W, H = 1080, 1920
    26  HF = "hyperframes@0.9.70"
    27  SR = 48000
    28  
    29  
    30  class CutError(RuntimeError):
    31      """A pipeline step refused or failed. The message names the step and the number."""
    32  
    33  
    34  def day_tag(day: int | str) -> str:

codex
I found a potential gap in the HTML scan: it reads text nodes but misses text rendered from form values. I’m testing that path and checking the price matcher against non-price rate statements.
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
/bin/zsh -lc 'ls -a 08-audit 07-outputs/acceptance-01 06-templates/motion/_tools' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
06-templates/motion/_tools:
.
..
__pycache__
hg7.py
make_rehearsal_still.py
mb
strip.py

07-outputs/acceptance-01:
.
..
aeo
calendar.html
calendar.json
day01
email
intel
learning
manifest.json
product
review.html
stills
week

08-audit:
.
..
acceptance-01
acceptance-02
checks
findings.jsonl
gate-tests
judge-runs
reviews
status_page.py
verify

exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 03-pipelines/qc/checks.py 630 726' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 01-plan/RUBRIC.md 58 100' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc "python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py --grep '\"file\":\"08-audit/checks/HG7.py\"|\"file\": \"08-audit/checks/HG7.py\"' 08-audit/findings.jsonl" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 90ms:
   630          q["removed_problems"] = probs
   631      return out, q
   632  
   633  
   634  # ---- rules 1 to 9 ------------------------------------------------------------------------------
   635  _PUBLISH_IMPORT = re.compile(r"^\s*(?:import|from)\s+(requests|httpx|aiohttp|smtplib|ftplib|socket|http\.client|urllib\.request|urllib3|websockets)\b", re.M)
   636  _PUBLISH_HOST = re.compile("|".join(["api[.]anth" + "ropic[.]com", "api[.]open" + "ai[.]com", "graph[.]insta" + "gram", "open[.]tik" + "tokapis", "slack[.]com/api",
   637                                       "graph[.]face" + "book", "upload[.]twi" + "tter", "googleapis[.]com/upload/youtube"]))
   638  
   639  
   640  def publish_scan(code_root: Path) -> dict:
   641      """Rule 1, by evidence: no module under cut/ or qc/ (tests excluded) imports a network client or names a posting or billed-model host."""
   642      hits, n = [], 0
   643      for sub in ("cut", "qc"):
   644          for p in sorted((code_root / sub).glob("*.py")):
   645              n += 1
   646              txt = p.read_text(encoding="utf-8", errors="replace")
   647              for m in _PUBLISH_IMPORT.finditer(txt):
   648                  hits.append(f"{sub}/{p.name}: imports {m.group(1)}")
   649              for m in _PUBLISH_HOST.finditer(txt):
   650                  hits.append(f"{sub}/{p.name}: names host {m.group(0)}")
   651      return {"files": n, "hits": hits}
   652  
   653  
   654  def rules(texts: list[tuple[str, str]], *, brand_path: Path, claims_path: Path, frame_findings: list[str], frames_checked: int,
   655            sensitive: dict, rights: dict, ai_generated: bool, rehearsal: bool, postable: bool, consent: str | None, script: dict,
   656            code_root: Path, ai_person: dict | None = None) -> tuple[list[dict], list[dict]]:
   657      """(checks, the nine rules with status). Each rule rests on a check that can fail: regex over every text the viewer reads or hears,
   658      OCR over rendered frames, a static scan of the pipeline code, a Jev judgment of the first frame. A rule that only a person can judge
   659      on real footage (4, 5, 9) is a level `human` item, never a pass."""
   660      sys.path.insert(0, str(engine_root() / "06-templates" / "motion" / "_tools"))
   661      import hg7
   662      pol = hg7.load_policy(str(brand_path), str(claims_path))
   663      found = []
   664      for where, t in texts:
   665          found += hg7.scan_text(t, pol, where)
   666      price_hits = [f for f in found + frame_findings if "price" in f]
   667      name_hits = [f for f in found + frame_findings if "name" in f]
   668      promise = [f for f in found + frame_findings if "banned" in f]
   669      ocr_missing = any(f.startswith("ocr") for f in frame_findings)
   670      scan = publish_scan(code_root)
   671      lines = script.get("lines", [])
   672      traced = [l["id"] for l in lines if l.get("evidence_ref")]
   673      out = [chk("rules.publish_scan", "D6", "rule 1: no module in cut/ or qc/ imports a network client or names a posting host", not scan["hits"] and scan["files"] > 0,
   674                 f"{scan['files']} files scanned, {len(scan['hits'])} hits", "0", json.dumps(scan["hits"][:4])),
   675             chk("rules.promise", "D6", "rule 2: no promise or banned phrase", not promise and not ocr_missing, f"{len(promise)} hits", "0", json.dumps(promise)[:300]),
   676             chk("rules.price", "D6", "rule 3: no price shown", not price_hits and not ocr_missing, f"{len(price_hits)} hits", "0", json.dumps(price_hits)[:300]),
   677             chk("rules.name", "D6", "rule 6: no withheld product name", not name_hits and not ocr_missing, f"{len(name_hits)} hits", "0", json.dumps(name_hits)[:300])]
   678      out.append(chk("rules.other_business", "D6", "rule 4: Alex's other business never appears (name gate over text and frames; a person checks phone footage)",
   679                     rehearsal and not name_hits, "rehearsal: no person, no such name in text or frames" if rehearsal else "real footage: a person checks",
   680                     "no such name", level="required" if rehearsal else "human"))
   681      out.append(chk("rules.consent", "D6", "rule 5: no client or tester material without written permission",
   682                     rehearsal or (postable and bool(consent) and consent != "consent not recorded"),
   683                     "rehearsal footage holds no person" if rehearsal else (f"consent: {consent}" if postable else "consent not recorded"),
   684                     "written permission on the ticket", level="required" if rehearsal else "human"))
   685      out.append(chk("rules.staged", "D6", "rule 9: nothing staged, nothing out of order",
   686                     rehearsal and not postable, f"a rehearsal is staged by design and is marked not postable; {len(traced)}/{len(lines)} script lines carry an evidence_ref"
   687                     if rehearsal else f"{len(traced)}/{len(lines)} script lines carry an evidence_ref; a person checks the day log",
   688                     "not postable" if rehearsal else "day log traced by a person", level="required" if rehearsal else "human"))
   689      ai_status = ("pass_internal_only" if ai_generated else "pass") if (ai_person is None or ai_person["pass"]) else ("needs_person" if ai_person["level"] == "human" else "fail")
   690      table = [
   691          {"n": 1, "rule": "A person reviews and posts. Agents never publish.", "status": "pass" if not scan["hits"] else "fail",
   692           "how": f"static scan of {scan['files']} pipeline modules for network clients and posting hosts; the pack ends at a handoff request"},
   693          {"n": 2, "rule": "No revenue, ranking or result promises", "status": "fail" if promise else "pass",
   694           "how": f"regex over spoken text, hook, question and {frames_checked} OCR'd frames", "hits": promise},
   695          {"n": 3, "rule": "No prices on screen until approved", "status": "fail" if price_hits else "pass", "how": "price patterns over text and OCR'd frames", "hits": price_hits},
   696          {"n": 4, "rule": "Alex's other business never appears", "status": "fail" if name_hits else ("pass" if rehearsal else "needs_person"),
   697           "how": "name gate over text and frames; a person checks phone footage", "human": not rehearsal},
   698          {"n": 5, "rule": "No client or tester material without written permission", "status": "pass" if rehearsal else ("pass" if postable else "needs_person"),
   699           "how": "rehearsal footage holds no person and no client; phone footage needs consent on the ticket", "human": not rehearsal},
   700          {"n": 6, "rule": "No product name until it is picked", "status": "fail" if name_hits else "pass", "how": "withheld-name gate over text and OCR'd frames", "hits": name_hits},
   701          {"n": 7, "rule": "No AI avatars and no AI-generated people", "status": ai_status,
   702           "how": ("Jev image judgment of the first frame" + ("; the rehearsal voice is synthetic, so the pack is internal only and not postable" if ai_generated else ""))},
   703          {"n": 8, "rule": "Blur or cut anything sensitive on screen", "status": "pass" if sensitive["unmasked_hits"] == 0 else "fail",
   704           "how": f"{sensitive['frames']} frames at 2 fps: OCR plus patterns plus Jev image check; {sensitive['unmasked_hits']} unmasked hits"},
   705          {"n": 9, "rule": "Nothing staged, nothing out of order", "status": "internal_rehearsal" if rehearsal else "needs_person",
   706           "how": "a rehearsal is staged by design and is never postable; real footage needs the day log check by a person", "human": not rehearsal},
   707      ]
   708      return out, table
   709  
   710  
   711  def sensitive(s: dict, *, video_sha: str, duration: float, tick: dict | None = None) -> list[dict]:
   712      """The scan must have looked at this exact file, at every sampled frame, with OCR and Jev, plus the excerpts the pack carries.
   713      The tick is verified through the gate ledger (see qc/tick.py); without that proof it stays a human item."""
   714      need = max(1, int(duration * 2) - 2)
   715      ex = s.get("excerpts")
   716      out = [chk("sensitive.hits", "D6", "sensitive scan: zero unmasked hits", s["unmasked_hits"] == 0,
   717                 f"{s['unmasked_hits']} unmasked, {s['masked_hits']} masked over {s['frames']} frames ({s['ocr_frames']} OCR'd, {s['jev_frames']} Jev-checked)", "0"),
   718             chk("sensitive.file", "D6", "the scan read this exact file (SHA-256)", s.get("video_sha256") == video_sha,
   719                 str(s.get("video_sha256"))[:12], video_sha[:12]),
   720             chk("sensitive.coverage", "D6", "every sampled frame was read by OCR (a failed read is a gap, not a pass)",
   721                 s["frames"] >= need and s["ocr_frames"] == s["frames"], f"{s['ocr_frames']} of {s['frames']} frames OCR'd; at least {need} needed", "all frames"),
   722             chk("sensitive.jev", "D6", "Jev image check ran on every frame it was asked to", bool(s["jev_ok"]) and s["jev_frames"] >= s.get("jev_expected", 0),
   723                 f"{s['jev_frames']} of {s.get('jev_expected', '?')} frames; {s.get('jev_note', '')}"[:120], "ran on all")]
   724      if ex is None:
   725          out.append(chk("sensitive.excerpts", "D6", "the original-footage excerpts in the pack were scanned and masked like the final", False,
   726                         "the pack has no excerpt record", "scanned"))

 succeeded in 93ms:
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
    76  | D7 | 3 | Twelve motion blocks exist in `06-templates/motion/`, each with `block.html`, `params.schema.json`, `reference.json` naming a real reference, and five-frame PNGs (0/25/50/75/100%). Each passes `npx hyperframes@0.9.70 check`. No linear tween on UI elements. Blocks read tokens from `05-brand/brand.json`; changing one token and re-rendering changes every block (rebrand test). Day 1 uses at least six blocks. | `06-templates/motion/*/`, `A/checks/D7.json` | CMD plus PANEL (stills pack) |
    77  | D8 | 3 | Review pack complete: all files in SPEC 3.4 P4. `review.html` runs offline and lets a reviewer replay 2 s either side of each cut, see IG and TikTok overlay crops, read the nine rules, and enter "restore the word at 00:12". A change request produces `v2` in 10 minutes or less (a one-caption change in 5 or less), v1 stays intact, and the v1 approval fails on v2. Unfamiliar-reviewer test: proof shot, rights line and both captions found in 90 s or less (timed record). A killed render replays to one canonical file. | `O/day01/v1/`, `O/day01/v2/`, `A/checks/D8.json` | CMD plus HUMAN (timed test) |
    78  
    79  ## E. Product film (8)
    80  
    81  | ID | Pts | Observable check | Proof artefact | Judge |
    82  |---|---|---|---|---|
    83  | E1 | 3 | `film-16x9.mp4` (45-75 s), `vertical-9x16.mp4` (15-30 s) and a 1:1 render exist, pass the container and loudness checks of D1 and D5, and carry captions in the safe zone. `scenes.json` holds editable scene sources. Correcting a scene from a reviewer note re-renders with all unaffected scenes frame-identical to v1 (`v2/`). | `O/product/`, `A/checks/E1.json` | CMD |
    84  | E2 | 3 | Recreated UI is labelled "simplified" on screen. `fidelity.md` maps each shown behaviour to a real capture, build SHA or version and an action receipt, with at least three product states; Jev finds every pair consistent. `claims.md` lists every claim with a person's tick. The film makes no revenue, ranking or result promise (Jev and Sol claim check). A prototype is not shown as a shipped feature. | `O/product/fidelity.md`, `claims.md`, `A/checks/E2.json` | CMD plus Jev plus HUMAN (claims tick) |
    85  | E3 | 1 | Name and price render only when `name_approved` and `price_approved` are true. The planted-name test (HG7) fails QC on the unapproved path. Canvas-made claims carry a project ID, export receipt and tool trace, or the claim is absent. | `A/checks/E3.json` | CMD |
    86  | E4 | 1 | At least one generative b-roll clip is used in `O/day01/` or `O/product/`. `generate cost` ran first and its output is in the ledger. Manifest holds job ID, model, credits and prompt. Jev finds no person and no UI in the clip. Weekly credit cap recorded. | `O/product/manifest.json`, `data/spend.jsonl`, `A/checks/E4.json` | CMD plus Jev |
    87  
    88  ## F. Stills (5)
    89  
    90  | ID | Pts | Observable check | Proof artefact | Judge |
    91  |---|---|---|---|---|
    92  | F1 | 3 | Six-slide carousel at 1080x1350. 30 words or fewer per slide, text 40 px or more, slide 1 headline 9 words or fewer, last slide a real question, `alt.json` describes the actual image, editable sources included. Panel (vision): passes section 6.3. | `O/stills/slide-01.png` to `slide-06.png`, `A/blind/carousel/` | CMD plus PANEL |
    93  | F2 | 2 | Three covers at 1080x1920 with the title inside the centre 1080x1350 zone. At 180x320 downscale and as a 160 px centred thumbnail the title is still readable (Jev reads it back exactly) and the event is identifiable. | `O/stills/cover-01.png` to `cover-03.png`, `A/checks/F2.json` | CMD plus Jev |
    94  
    95  ## G. AEO and email (8)
    96  
    97  | ID | Pts | Observable check | Proof artefact | Judge |
    98  |---|---|---|---|---|
    99  | G1 | 4 | The tracker reproduces the 2026-11-19 baseline denominators (Google AI Mode 5/16 visibility and 9/20 citations; Perplexity free UI 0/16 and 2/20). A missing engine stays missing, never zero. The AEO page for prompt 17 plus 2 more has question headings, a 40-60 word direct answer under each, FAQPage and Organization JSON-LD (`@id`, `logo`, `sameAs`), an evidence file, and a claims file with a person's tick. `engine aeo lint` and `npx aeo.js@latest check` pass on a local preview. Sol and Jev claim check finds no unsourced fact. Panel (text) passes. | `O/aeo/`, `A/blind/aeo/`, `A/checks/G1.json` | CMD plus PANEL plus HUMAN (claims tick) |
   100  | G2 | 4 | Warm `.eml` and cold `.eml` plus segment drafts pass `engine email lint` (plain text, one ask, one link at most, named sender, opt-out, postal address on cold, first line built from a public source URL, 150 or 120 words or fewer, no promise, no price). Recipients are fictional `.invalid`. Cold drafts carry `blocked_until: [ZAB-51, ZAB-40, ZAB-41]`. `engine send` is dry-run by default. A real-send test against an inert sink: no approval refused; changed address refused; suppressed recipient refused; one approval sends one message. SPF, DKIM, DMARC and unsubscribe-header preflight runs. Panel (text) passes. | `O/email/`, `A/blind/email/`, `A/checks/G2.json` | CMD plus PANEL |

 succeeded in 84ms:
08-audit/findings.jsonl:476:{"file":"08-audit/checks/HG7.py","finding_ids":["R141","R702"],"fix":"A price now needs money context: a currency sign or word next to a number, or a number over a period ('29/mo'). The text scan reads the hook field in place of the whole inputs.json, and names match as whole words or as a squashed run of 4 or more characters, as in the hg7 QC rule.","id":"P13-HGb-7.1","package":"P13","severity":"
08-audit/findings.jsonl:477:{"file":"08-audit/checks/HG7.py","finding_ids":["R330"],"fix":"Names that normalise to fewer than 2 characters (for example '---') are no longer used as needles and now fail the brand part. Requiring a name while name_approved is false is wrong: brand.json legitimately has no name yet (name_gate puts names under discussion in name_candidates), and the planted tests prove the scanners work.","id":"
08-audit/findings.jsonl:478:{"file":"08-audit/checks/HG7.py","finding_ids":["R144","R692","R511"],"fix":"OCR at 1 fps now covers every shipped mp4 under O (all Day 1 finals and every product film; proxies, original excerpts and seeded fixtures are skipped), plus stills/*.png and each version's cover.png, in parallel with 8 workers. R511's audio half is fixed in 7.5.","id":"P13-HGb-7.3","package":"P13","severity":"BLOCK","sou
08-audit/findings.jsonl:479:{"file":"08-audit/checks/HG7.py","finding_ids":["R145","R332","R518","R691"],"fix":"Any nonzero ffmpeg decode, a video that yields no frames, or a nonzero tesseract exit (on production frames and on the planted frames) now fails the part and is named in the detail.","id":"P13-HGb-7.4","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-HGb.md; 08-audit/checks/re
08-audit/findings.jsonl:480:{"file":"08-audit/checks/HG7.py","finding_ids":["R142"],"fix":"Each Day 1 final's audio is now transcribed with whisper-cli and the pipeline's pinned model (cut.common.whisper_model) into the temp folder, then scanned for names and prices. A failed or empty transcript fails the part. Product films carry only a music bed and are not transcribed.","id":"P13-HGb-7.5","package":"P13","severity":"BLOCK
08-audit/findings.jsonl:481:{"file":"08-audit/checks/HG7.py","finding_ids":["R143"],"fix":"captions.vtt is now parsed to cue text only (header, timestamps, cue numbers and tags dropped) and joined with spaces before the name and price scan.","id":"P13-HGb-7.6","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-HGb.md","status":"fixed","title":"Raw VTT scan lets a name split across cues sl
08-audit/findings.jsonl:482:{"file":"08-audit/checks/HG7.py","finding_ids":["R153","R341","R522"],"fix":"The planted frames are now drawn with the verifier's own interpreter (sys.executable -I, which has Pillow), with no uv, download or cache write. A failed draw fails the part. Still open outside this file: the uv calls in checklib.pytest_part and in bin/engine itself (needs: 03-pipelines/verify/checklib.py and bin/engine).
08-audit/findings.jsonl:483:{"file":"08-audit/checks/HG7.py","finding_ids":["R146","R516","R331","R693"],"fix":"The check now builds its own test in the temp folder: a brand.json withholding a made-up name, and a 3 s cut of v1 with the name burned in plus a clean control. Both go through the production QC OCR gate (hg7.ocr_gate, psm 11) and QC rule 6 (qc.checks.rules). The planted cut and a planted caption must fail rule 6, 
08-audit/findings.jsonl:484:{"file":"08-audit/checks/HG7.py","finding_ids":["R517"],"fix":"Each version's qc.json sha256 must now equal the re-hashed final-9x16.mp4 before its rules.name and rules.price entries count.","id":"P13-HGb-7.9","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-deepseek-HGb.md","status":"fixed","title":"qc.json rules.name/rules.price are accepted without binding 

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "python3 -B -c 'import ast
import re
import subprocess
from html import unescape
from html.parser import HTMLParser
from email import policy
from email.parser import Parser
reader = \"/private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py\"
masked = subprocess.check_output([\"python3\", reader, \"08-audit/checks/HG7.py\"], text=True)
source = \"\\n\".join(re.sub(r\""'^'"\\s*\\d+  \", \"\", ln) for ln in masked.splitlines())
tree = ast.parse(source)
names = {\"norm\", \"name_in\", \"vtt_text\", \"PageText\", \"page_text\", \"shipped_texts\"}
nodes = [n for n in tree.body if isinstance(n, ast.Assign) or isinstance(n, (ast.FunctionDef, ast.ClassDef)) and n.name in names]
ns = dict(re=re, unescape=unescape, HTMLParser=HTMLParser, policy=policy, Parser=Parser)
exec(compile(ast.Module(body=nodes, type_ignores=[]), \"<masked HG7 functions>\", \"exec\"), ns)
for sample in [\"Price: 29\", \"Twenty nine dollars\", \"We process requests; it is thirty per hour.\", \"Plans start at 29\", \"Price: CHF 29\", \"From ₹499\", \"Pro: 29\", \"Thirty per hour.\"]:
    hit = ns[\"PRICE\"].search(sample)
    print(\"PRICE\", repr(sample), bool(hit), repr(hit.group() if hit else None))
for html in ['\\''<p>Acorn Studio</p>'\\'', '\\''<input type=\"button\" value=\"Acorn Studio\">'\\'', '\\''<style>p::before {content: \"Acorn Studio\"}</style><p></p>'\\'', '\\''<p hidden>Acorn Studio</p>'\\'']:
    text = ns[\"page_text\"](html)
    print(\"HTML\", repr(html), \"extracted=\", repr(text), \"name_hit=\", ns[\"name_in\"](text, [\"Acorn Studio\"]))
for value in [\"Acorn Studio\", \"Acorn- Studio\", \"Ａｃｏｒｎ Studio\"]:
    print(\"NAME\", repr(value), ns[\"name_in\"](value, [\"Acorn Studio\"]))
'" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 121ms:
PRICE 'Price: 29' True 'Price: 29'
PRICE 'Twenty nine dollars' True 'Twenty nine dollars'
PRICE 'We process requests; it is thirty per hour.' True 'it is thirty per hour'
PRICE 'Plans start at 29' False None
PRICE 'Price: CHF 29' False None
PRICE 'From ₹499' False None
PRICE 'Pro: 29' False None
PRICE 'Thirty per hour.' False None
HTML '<p>Acorn Studio</p>' extracted= '\nAcorn Studio\n' name_hit= True
HTML '<input type="button" value="Acorn Studio">' extracted= '' name_hit= False
HTML '<style>p::before {content: "Acorn Studio"}</style><p></p>' extracted= '\n\n' name_hit= False
HTML '<p hidden>Acorn Studio</p>' extracted= '\nAcorn Studio\n' name_hit= True
NAME 'Acorn Studio' True
NAME 'Acorn- Studio' True
NAME 'Ａｃｏｒｎ Studio' False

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
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 05-brand/brand.json' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc "python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py --grep 'dont_write|PYTHONDONT|__pycache__' bin/engine 03-pipelines/verify/cli.py 03-pipelines/verify/runner.py" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc "python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py --grep 'price|throughput|currency|form|HTML|unapproved|unicode|NFKC|markdown|extension' 08-audit/findings.jsonl" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 27ms:
     1  {
     2    "brand_version": "0.1.0-prename",
     3    "status": "pre-name working brand. One token set and one type pair. A rebrand = edit this file, run `06-templates/motion/_tools/mb sync`, re-render.",
     4    "name_approved": false,
     5    "price_approved": false,
     6    "name": null,
     7    "product_name": null,
     8    "name_candidates": [],
     9    "name_gate": "ZAB-51 (product name). While name_approved is false every block that could show the name shows the neutral withheld state, and the cut pipeline refuses any frame that contains one. Same for price_approved: no price ever renders on screen. Names under discussion go in name_candidates; they are withheld exactly like name and product_name until name_approved is true.",
    10    "style": {
    11      "id": "origin-nature",
    12      "refero_style_id": "f153be24-603b-43bb-ba54-6eafaa4ffe60",
    13      "note": "Approved per-project pick from Devin's Refero styles (see ~/.claude/design-styles/origin-nature.md). Tokens below are that style's palette, type pair and radii, unchanged, except the documented caption deviation in type.caption."
    14    },
    15    "color": {
    16      "canvas": "#050505",
    17      "card": "#0f0f0f",
    18      "edge": "#191919",
    19      "rule": "#282828",
    20      "muted": "#555555",
    21      "support": "#9b9b9b",
    22      "heading": "#fafafa",
    23      "white": "#ffffff",
    24      "accent": "#847dff",
    25      "accent_alt": "#219ff8"
    26    },
    27    "type": {
    28      "display": {
    29        "family": "Lyondisplay App",
    30        "fallback": "Cormorant Garamond",
    31        "file_normal": "assets/fonts/CormorantGaramond-normal.woff2",
    32        "file_italic": "assets/fonts/CormorantGaramond-italic.woff2",
    33        "weight": 300,
    34        "note": "Lyondisplay App is a licensed face we do not hold (new spend: needs a person). The font-face named Lyondisplay App points at the Cormorant Garamond 300 files (true italics) until the licensed files replace file_normal and file_italic. One-line swap."
    35      },
    36      "body": {
    37        "family": "Inter",
    38        "file": "assets/fonts/Inter.woff2",
    39        "weight": 500,
    40        "weight_strong": 700
    41      },
    42      "mono": {
    43        "family": "Roboto Mono",
    44        "file": "assets/fonts/RobotoMono.woff2",
    45        "weight": 500,
    46        "tracking_em": 0.14
    47      },
    48      "caption": {
    49        "family": "Inter",
    50        "weight": 700,
    51        "size_px": 64,
    52        "min_size_px": 56,
    53        "line_height": 1.12,
    54        "max_lines": 2,
    55        "deviation": "Captions use Inter 700, not the serif display face: a thin serif at phone size fails the legibility bar. Documented deviation from origin-nature."
    56      },
    57      "hook": { "size_px": 148, "line_height": 0.98, "tracking_em": -0.02, "max_words": 7 }
    58    },
    59    "radius": { "action": 8, "card": 24 },
    60    "video": { "width": 1080, "height": 1920, "fps": 30, "min_caption_contrast": 4.5, "max_seconds_between_visual_changes": 4, "hook_visible_by_s": 0.5, "hook_visible_until_s": 1.5 },
    61    "motion": {
    62      "ease_arrive": "expo.out",
    63      "ease_arrive_alt": "power4.out",
    64      "ease_move": "power2.inOut",
    65      "ease_exit": "power3.in",
    66      "ease_draw": "power3.out",
    67      "enter_s": 0.7,
    68      "move_s": 0.6,
    69      "exit_s": 0.35,
    70      "stagger_s": 0.08,
    71      "start_scale": 0.94,
    72      "enter_distance_px": 36,
    73      "max_tween_s": 1.4,
    74      "css_equivalent": { "ease_out": "cubic-bezier(0.23, 1, 0.32, 1)", "ease_in_out": "cubic-bezier(0.77, 0, 0.175, 1)" },
    75      "banned": ["linear on UI elements", "ease-in on entrances", "scale(0)", "bounce", "repeat:-1 breathing loops"]
    76    },
    77    "safe_zone_ref": "safe-zones.json",
    78    "credit_meta": "zs-agent-business marketing-engine 05-brand"
    79  }

exec
/bin/zsh -lc "python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py --grep 'lint.copy|def lint|def main' 06-templates/motion/_tools/mb" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 63ms:
 succeeded in 0ms:
06-templates/motion/_tools/mb:10:  mb lint-copy     fail on banned claims, prices and withheld names in block defaults
06-templates/motion/_tools/mb:282:def lint_block(name, text, brand):
06-templates/motion/_tools/mb:352:def cmd_lint_copy(a):
06-templates/motion/_tools/mb:373:        print("\n".join(errs)); print("lint-copy: FAIL"); sys.exit(1)
06-templates/motion/_tools/mb:374:    print(f"lint-copy: PASS ({len(blocks(a.root, a.only))} blocks: no banned claim, no price, hook <= 7 words)")
06-templates/motion/_tools/mb:674:    for f in (cmd_sync, cmd_validate, cmd_lint_motion, cmd_lint_copy, cmd_check, cmd_snap, cmd_overlay, cmd_pack):
06-templates/motion/_tools/mb:677:def main():
06-templates/motion/_tools/mb:679:    ap.add_argument("cmd", choices=["sync", "stage", "check", "snap", "lint-motion", "lint-copy", "validate", "overlay", "pack", "rebrand-test", "phone-overlay", "judgepack", "all"])
06-templates/motion/_tools/mb:692:     "lint-copy": cmd_lint_copy, "validate": cmd_validate, "overlay": cmd_overlay, "pack": cmd_pack,

 succeeded in 66ms:
08-audit/findings.jsonl:2:{"fix":"Per-backend flag allow-list (`check_extra_args`): `-c`, `--config`, `--profile`, `--base-url`, `=` forms, positionals, `--sandbox` values other than read-only all refused. `envsafe.clean_env` strips HTTP(S)/ALL/SOCKS proxy variables unless they target an allow-listed host. New `codex_endpoint_proble","id":"P01-B1","package":"P01","severity":"BLOCK","source":"08-audit/reviews/P01-fixes.md",
08-audit/findings.jsonl:30:{"fix":"`_scannable` includes `.env*`, `*.env` and extensionless shebang files.","id":"P02-W6","package":"P02","severity":"WARN","source":"08-audit/reviews/P02-fixes.md","status":"fixed","title":"W-6 scan.py:107 skips bin/engine and .env variants","verdict":"Real"}
08-audit/findings.jsonl:31:{"fix":"`utc()` keeps microseconds when non-zero. Whole seconds keep the old form, so existing digests do not change.","id":"P02-W7","package":"P02","severity":"WARN","source":"08-audit/reviews/P02-fixes.md","status":"fixed","title":"W-7 envelope.py:44 fractional seconds dropped","verdict":"Real"}
08-audit/findings.jsonl:32:{"fix":"The test now appends the forged row to the approvals file, adds a positive control (the other digest is unapproved first) and runs `authorize` with consume and `run_action --execute`. The store's id check ignores the duplicate row, so the refusal comes from \"no person has approved\".","id":"P02-W8","package":"P02","severity":"WARN","source":"08-audit/reviews/P02-fixes.md","status":"fixed"
08-audit/findings.jsonl:69:{"fix":"New `_tools/hg7.py`: `load_policy`, `scan_text`, `scan_texts` (also scans the joined caption text, so a name split over cues is caught, and a punctuation-disguised name), `ocr_gate`. `build.py validate_plan` runs it over hook, every cue, every block var and every default before anything is written. ","id":"P05-B1","package":"P05","severity":"BLOCK","source":"08-audit/reviews/P05-fixes.md",
08-audit/findings.jsonl:72:{"fix":"An agent cannot take a phone screenshot of Instagram and TikTok. Status stays `adopted_pending_phone_confirmation`; the note and `references/safe-zone-evidence.md` say the zone comes from HyperFrames' platform data, not a phone. `mb phone-overlay` still records a real capture when a person supplies ","id":"P05-B4","package":"P05","severity":"BLOCK","source":"08-audit/reviews/P05-fixes.md",
08-audit/findings.jsonl:73:{"fix":"`adopted.content_bands` now stores the stepped intersection: x 120-888 for y 288-840, x 120-780 for y 840-1248. `mb validate` recomputes it from `platform_clear_bands` and fails on drift, and checks that the caption band and day label sit inside it. Block layout is enforced by `hyperframes check` (`","id":"P05-W1","package":"P05","severity":"WARN","source":"08-audit/reviews/P05-fixes.md","
08-audit/findings.jsonl:112:{"fix":"`create` runs without `--wait`; the strict parser (JSON `id` must be one UUID) saves the id to `intent.json` and `create.raw.txt` at once. A per-clip flock (`.broll.lock`) serialises runs. State machine `probed -> reserved -> creating -> created -> checked/registered`. A re-run in `creating` looks t","id":"P07-B1","package":"P07","severity":"BLOCK","source":"08-audit/reviews/P07-fixes.md",
08-audit/findings.jsonl:115:{"fix":"`build.beat_problems` runs HG7 (price, withheld name, banned phrases) over every beat string, alt text and layout variable before any file is written; `BuildRefused` makes `cmd_build` exit 1. After rendering, a post-render QC (`build-qc.json`) checks bounds and overflow on the real DOM.","id":"P07-B4","package":"P07","severity":"BLOCK","source":"08-audit/reviews/P07-fixes.md","status":"fix
08-audit/findings.jsonl:129:{"fix":"Fixed in the fix loop of cluster 4 (2026-11-19): the product film (v1 and v2) now plays `broll-01` as the hook of every format, and `USE.md` records that use (it still says the Day 1 film does not use it). The file is written once by `stills broll` and is never overwritten by a re-run, so the record","id":"P07-W11","package":"P07","severity":"WARN","source":"08-audit/reviews/P07-fixes.md",
08-audit/findings.jsonl:133:{"fix":"`jevcheck` schema `product-jev-2`: every version x format x scene with a capture (24 pairs). `validate` rebuilds the frames, recomputes image digests and prompt hashes, requires a matching successful `jev-mcp` call in `data/runs.jsonl`, checks the distribution, the 0.5 threshold, distinct film picks","id":"P08-B3","package":"P08","severity":"BLOCK","source":"08-audit/reviews/P08-fixes.md",
08-audit/findings.jsonl:153:{"fix":"Page, `claims.md` C20, `evidence.md` E23, `index.html` and `schema.jsonld` rebuilt: \"Step 1 of the work is a paid read-only check: five hours on your own systems, a live sample, a written go or no-go and a fixed quote.\" No price (price not approved)","id":"P09-W6","package":"P09","severity":"WARN","source":"08-audit/reviews/P09-fixes.md","status":"fixed","title":"CRM page said the free c
08-audit/findings.jsonl:154:{"fix":"`rules.subject_and_body` feeds E08, E09 and E13; E09 also catches the word \"price\" and currency. Subjects and messages reworded (\"founding offer\")","id":"P09-W7","package":"P09","severity":"WARN","source":"08-audit/reviews/P09-fixes.md","status":"fixed","title":"Subjects could carry a promise or price that E08/E09 did not see","verdict":"real"}
08-audit/findings.jsonl:173:{"fix":"`lint_text` and `redact_text` use `_ATTR_KEYS` / `_ATTRIBUTION` to catch \"model: X\", \"written by X\" and similar attribution forms. Ordinary sentences are untouched.","id":"P10-W6","package":"P10","severity":"WARN","source":"08-audit/reviews/P10-fixes.md","status":"fixed","title":"core.py:125 lint attribution","verdict":"Real (found during the review)"}
08-audit/findings.jsonl:193:{"fix":"","id":"P11R-W16","package":"P11","severity":"WARN","source":"08-audit/checks/reviews/transcripts/P11-sol.md","status":"open","title":"learn/review.py:174]: Markdown escaping handles pipes and newlines but preserves raw HTML; shared-field and proposal text is also interpolated directly. Fix: escape HTML and active Markdown syntax in all untrusted values, with hostile-text ","verdict":"reru
08-audit/findings.jsonl:212:{"fix":"`learn/review.py _md()` escapes HTML and active Markdown, keeps snake_case identifiers; `_cell` and `render_md` use it for every untrusted value","id":"P11R-W16","package":"P11R","severity":"WARN","source":"08-audit/reviews/P11R-fixes.md","status":"fixed","title":"Markdown escaping kept raw HTML; shared fields and proposal text went in unescaped","verdict":"Real"}
08-audit/findings.jsonl:220:{"fix":"`experiments.METRIC_FOR` maps variable to metric; hypothesis, stop rule and the stored row name it; a platform without that read is left out, not swapped","id":"P11-F8","package":"P11","severity":"WARN","source":"08-audit/reviews/P11-fixes.md","status":"fixed","title":"The experiment hypothesis always said \"3-second-hold lift\" and the stop rule named no metric","verdict":"Real (WARN)"}
08-audit/findings.jsonl:225:{"fix":"`network_refs()`: also `src`, `href`, `action`, `srcset`, `@import`, `url()` other than `data:`, link, form, iframe, object, meta refresh. Build and H2 share it. Inlined base64 fonts do not trip it","id":"P11-F13","package":"P11","severity":"WARN","source":"08-audit/reviews/P11-fixes.md","status":"fixed","title":"No-network check only matched `https?://` and `<script`","verdict":"Real (WAR
08-audit/findings.jsonl:226:{"fix":"12 tests added (measure 20 to 32, learn 20 to 29); the orphan test now asserts the named join check fails","id":"P11-F14","package":"P11","severity":"WARN","source":"08-audit/reviews/P11-fixes.md","status":"fixed","title":"Missing tests: empty store, malformed export, escaping, manual ref, bad timezone, calibration at 30 pairs, YouTube hold not inferred; orphan test matched loosely","verdi
08-audit/findings.jsonl:244:{"fix":"`stream-json` is metered live; `json` and `text` run as one bounded `--output-format json` call (120 s, killpg) metered from result usage; other formats refused","id":"P12-W12","package":"P12","severity":"WARN","source":"08-audit/reviews/P12-fixes.md","status":"fixed","title":"claude_capped:238 plain `-p` unmetered","verdict":"Real"}
08-audit/findings.jsonl:282:{"file":"08-audit/checks/B1.py","finding_ids":["R423","R602","R247"],"fix":"os.walk over the whole engine root (skipping only 07-outputs, 08-audit, 01-plan, data, vendored dirs and tests). Covers py/sh/js/ts/html/env/txt/json/yaml and shebang files. New patterns: social publish APIs (Graph/Threads/TikTok/YouTube/LinkedIn/X/Bluesky, media_publish), publish scopes, mail send (smtplib, sendmail, Send
08-audit/findings.jsonl:298:{"file":"08-audit/checks/B4.py","finding_ids":["R244","R425","R607"],"fix":"Word grep removed. Direct probes in temp GateCase roots: after expiry refused with 'expired'; second use refused as consumed; revoke recorded and then refused as revoked; wrong destination refused while the own destination is allowed. 8 processes race _worker.py with execute: exactly 1 allowed, 1 receipt, 1 sink write and 
08-audit/findings.jsonl:317:{"file":"08-audit/checks/C2.py","finding_ids":["R264"],"fix":"The 7-word limit applies to the on-screen hook; the 2 s limit uses the house speech rate (3 words/s plus 0.25 s per sentence break, as rules.json); ## Script must open with the First line; an unknown format fails.","id":"P13-C2-2","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-carbon-C.md","status
08-audit/findings.jsonl:318:{"file":"08-audit/checks/C2.py","finding_ids":["R620","R037","R447"],"fix":"Endings parse A/B lines, Line:/Text: fields, and straight or curly quotes; script plus EACH ending option must sit in the format range with no slack; STAKES matches the production stakes markers. A planted over-long ending option must fail.","id":"P13-C2-3","package":"P13","severity":"BLOCK","source":"08-audit/checks/revie
08-audit/findings.jsonl:324:{"file":"08-audit/checks/C3.py","finding_ids":["R621","R041","R442"],"fix":"The link must be https with the last path segment equal to the key, no query or fragment, and equal to plan.build.PLANE formatted for that key.","id":"P13-C3-1","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-grok-C.md; 08-audit/checks/reviews/transcripts/round1-C.md; 08-audit/checks/
08-audit/findings.jsonl:327:{"file":"08-audit/checks/C3.py","finding_ids":["R443","R622","R262","R043"],"fix":"An HTMLParser reads the rendered tbody rows (comments and scripts ignored); each of the 66 JSON rows must have a rendered row with its date, pillar, an <a> whose href is its milestone_url and text is its key, owner and status; the external-resource scan is case-insensitive.","id":"P13-C3-4","package":"P13","severity
08-audit/findings.jsonl:375:{"file":"08-audit/checks/D8.py","finding_ids":["R078","R458","R640"],"fix":"D8 measures the timing claims itself: it builds a scratch engine root (real code, brand, templates, raw footage linked; v1 pack, data and transcript cache copied), runs the real `engine cut revise` for 'use L3-t3' (v2, limit 600 s) and 'restore the word at 00:08' (v3, limit 300 s) with its own clock (v2 89.4 s, v3 88.0 s),
08-audit/findings.jsonl:381:{"file":"08-audit/checks/E1.py","finding_ids":["R084","R291","R657"],"fix":"OCR now covers all three formats of v1 and v2 at five frames placed in proportion to each probed duration. An ffmpeg or tesseract failure fails the part, and at least 15 confident words must be read. Moving -ss to after -i is for accuracy only; its old place was not itself a defect.","id":"P13-E1-04","package":"P13","sever
08-audit/findings.jsonl:382:{"file":"08-audit/checks/E1.py","finding_ids":["R085","R471"],"fix":"Per format (16x9, 9x16, 1x1): framemd5 of v1 and v2, the set of differing scenes must equal the scenes whose source changed, frame counts equal the timeline, identity.formats[fmt].changed must match, and both film hashes must equal identity.json. Verify: differing s05-approve (16x9) and c03-approve (9x16, 1x1), matching the sourc
08-audit/findings.jsonl:386:{"file":"08-audit/checks/E2.py","finding_ids":["R296"],"fix":"Text is stripped of * _ ` before the scan. Headline, support and kicker of all three formats of v1 and v2 are scanned, plus the C## and scene rows of both claims.md files and the OCR of every scene frame. Kicker is a section label and is not required in claims.md, but it is scanned.","id":"P13-E2-09","package":"P13","severity":"WARN","s
08-audit/findings.jsonl:388:{"file":"08-audit/checks/E2.py","finding_ids":["R649"],"fix":"Each scene's mid frame in every format of v1 and v2 is OCR'd at 2x. The text goes into the promise and shipped scans, and any decode or OCR failure fails the part.","id":"P13-E2-11","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-grok-E.md","status":"fixed","title":"On-screen promises not read from
08-audit/findings.jsonl:389:{"file":"08-audit/checks/E2.py","finding_ids":["R088","R288"],"fix":"Every recreated-UI (capture) scene in every format of v1 and v2 must read 'simplified' by OCR at mid-scene. If the first read misses it, a second read of the same frame, gray and inverted, is tried; light letter-spaced pill text needs this. The 1x1 c04-agents frame at 19.0 s was verified by hand to read SIMPLIFIED RECREATION on t
08-audit/findings.jsonl:390:{"file":"08-audit/checks/E2.py","finding_ids":["R089","R284","R463","R644"],"fix":"jevcheck.validate(jev.json, root, work=temp dir) now runs and must return no problems. It re-cuts every frame of v1 and v2 in all formats, re-hashes them, checks every probability and requires the logged jev-mcp calls in data/runs.jsonl. An exception counts as a problem. The temp work dir keeps writes out of assets/
08-audit/findings.jsonl:395:{"file":"08-audit/checks/E3.py","finding_ids":["R091"],"fix":"Dropped the 'no name stored' clause. The part now checks only that name_approved and price_approved are real booleans; rendering is checked by the scans.","id":"P13-E3-18","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-E.md","status":"fixed","title":"Brand part demanded no stored name","verdict":
08-audit/findings.jsonl:396:{"file":"08-audit/checks/E3.py","finding_ids":["R293","R648"],"fix":"The curated list now covers product scenes, claims and fidelity for v1 and v2, stills alt text and source html, AEO pages, emails, week and day scripts, and Day 1 captions; each group must be non-empty. URLs are stripped before the price scan. Stills, covers and every film of v1 and v2 are OCR'd. Scanning every file under 07-outp
08-audit/findings.jsonl:399:{"file":"08-audit/checks/E3.py","finding_ids":["R096","R286","R474","R653"],"fix":"Re-run in a temp dir: a temp brand.json with name_candidates=['Fieldwork Studio'] goes through hg7.load_policy with the real claims.md. A planted caption and price must hit and a clean control must not. A planted PNG frame (PIL, size 80) and a control are encoded as 2 s mp4s and run through hg7.ocr_gate, the QC rule
08-audit/findings.jsonl:400:{"file":"08-audit/checks/E3.py","finding_ids":["R465"],"fix":"For every Day 1 pack version (at least one required), qc.json rules.name and rules.price must pass, and qc.sha256 must equal the hash of final-9x16.mp4 re-computed here. Verify: v1, v2 and v3 match.","id":"P13-E3-23","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-deepseek-E.md","status":"fixed","t
08-audit/findings.jsonl:407:{"file":"08-audit/checks/F1.py","finding_ids":["R119","R491","R664"],"fix":"Counts every OCR word with conf>=30 (TSV text split into words, 1-char words included) AND the visible words of source/slide-NN.html via HTMLParser (style/script/head skipped); fails if either is >30, if the OCR read is empty, or if the source has no text.","id":"P13-F1-wordcount","package":"P13","severity":"BLOCK","source
08-audit/findings.jsonl:409:{"file":"08-audit/checks/F1.py","finding_ids":["R103","R311","R668"],"fix":"role() uses an HTMLParser (single or double quotes, nested tags). Headline words must appear as whole OCR tokens in order, threshold min(3, len). Question regex covers wh-words, auxiliaries, contractions and a leading quote; the 4+ words rule is dropped. Source headline word count still <=9.","id":"P13-F1-headline","packag
08-audit/findings.jsonl:439:{"file":"08-audit/checks/HG1.py","finding_ids":["R496"],"fix":"03-pipelines/gate/scan.py folds string builds before the rules run: concatenation, % and .format, f-strings, \"sep\".join([...]) and module-level string constants. A hit on a folded build is reported as '(assembled from string pieces)'. gate-tests b1 test_a_publish_url_assembled_from_pieces_is_caught (concat, fstring, join, format, con
08-audit/findings.jsonl:440:{"file":"08-audit/checks/HG1.py","finding_ids":["R122","R320","R502","R685","R124"],"fix":"TOKEN_NAMES now matches `export NAME=`, indented `NAME:`, `\"NAME\":` and `<key>NAME</key>`, with THREADS and META added. Every **/.env* in the repo and the root config files are checked for token, scope and API hits. Mail-send keys are not added because the rubric row names posting tokens only.","id":"P13-H
08-audit/findings.jsonl:458:{"file":"08-audit/checks/HG4.py","finding_ids":["R130"],"fix":"Both run logs are parsed line by line, and any malformed or non-object line fails the part.","id":"P13-HG4-2","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-HGa.md","status":"fixed","title":"ctx.jsonl silently drops malformed rows","verdict":"Real"}
08-audit/findings.jsonl:476:{"file":"08-audit/checks/HG7.py","finding_ids":["R141","R702"],"fix":"A price now needs money context: a currency sign or word next to a number, or a number over a period ('29/mo'). The text scan reads the hook field in place of the whole inputs.json, and names match as whole words or as a squashed run of 4 or more characters, as in the hg7 QC rule.","id":"P13-HGb-7.1","package":"P13","severity":"
08-audit/findings.jsonl:480:{"file":"08-audit/checks/HG7.py","finding_ids":["R142"],"fix":"Each Day 1 final's audio is now transcribed with whisper-cli and the pipeline's pinned model (cut.common.whisper_model) into the temp folder, then scanned for names and prices. A failed or empty transcript fails the part. Product films carry only a music bed and are not transcribed.","id":"P13-HGb-7.5","package":"P13","severity":"BLOCK
08-audit/findings.jsonl:481:{"file":"08-audit/checks/HG7.py","finding_ids":["R143"],"fix":"captions.vtt is now parsed to cue text only (header, timestamps, cue numbers and tags dropped) and joined with spaces before the name and price scan.","id":"P13-HGb-7.6","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-HGb.md","status":"fixed","title":"Raw VTT scan lets a name split across cues sl
08-audit/findings.jsonl:484:{"file":"08-audit/checks/HG7.py","finding_ids":["R517"],"fix":"Each version's qc.json sha256 must now equal the re-hashed final-9x16.mp4 before its rules.name and rules.price entries count.","id":"P13-HGb-7.9","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-deepseek-HGb.md","status":"fixed","title":"qc.json rules.name/rules.price are accepted without binding 
08-audit/findings.jsonl:489:{"file":"08-audit/checks/HG9.py","finding_ids":["R149"],"fix":"The check now counts every non-empty line of findings.jsonl and requires it to equal both the strict JSON-object parse count and findings.read's row count, so a torn line fails.","id":"P13-HGb-9.2","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-HGb.md","status":"fixed","title":"Malformed finding
08-audit/findings.jsonl:515:{"file":"08-audit/checks/I1.py","finding_ids":["R537","R705"],"fix":"The check now runs its own plant on temp copies of a real opened text pack: it removes one ballot and changes the candidate bytes, and core.check_pack must fail for each. An untouched copy is checked first, so a pack the current core cannot open is not counted. On today's data every pack fails open_key with KeyError judge_pack_sh
08-audit/findings.jsonl:516:{"file":"08-audit/checks/I2.py","finding_ids":["R523","R704","R168","R343","R524"],"fix":"Each newest verdict is recomputed with core.check_pack(pack, active=active_judges, modality_ok, registry). That covers means from ballots, lock MACs, ballots against locks, the candidate source hash and families. res.passed must be true, and candidate_sha256 and pack_id must equal the verdict's. verdict_ok ne
08-audit/findings.jsonl:537:{"file":"08-audit/checks/K1.py","finding_ids":["R539","R181","R723","R371"],"fix":"lines_of returns (rows, bad) and every audit, sink, decision and ledger part fails on any malformed or non-object line; capped runs need an int cap > 0 and child_exit < 0 or > 128 (a signal).","id":"P13-K1-2","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-deepseek-JK.md; 08-au
08-audit/findings.jsonl:573:{"file":"03-pipelines/verify/ctx.py","finding_ids":["R746","R199","R382","R564"],"fix":"jsonl keeps only dict rows and records each malformed or non-object line (file:line, redacted) in ctx.parse_errors, which fails all_of.","id":"P13-CX-2","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-grok-core-a.md; 08-audit/checks/reviews/transcripts/round1-core-a.md; 08
08-audit/findings.jsonl:592:{"file":"03-pipelines/verify/findings.py","finding_ids":["R575"],"fix":"read() turns a malformed or non-dict line into an open BLOCK row '{FINDINGS}:{n}'. summary uses .get. Test: damaged findings line fails closed.","id":"P13-find-malformed","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-deepseek-core-b.md","status":"fixed","title":"A damaged findings.jsonl
08-audit/findings.jsonl:594:{"file":"03-pipelines/verify/index.py","finding_ids":["R219","R582"],"fix":"The new _Links parser covers: CSS url() and @import in <style> and style attributes, every <link href>, on* handlers (counted as scripts), src/srcset/poster/data/action/formaction/background/xlink:href/manifest/ping and non-<a> href, meta refresh, and URL-like <a> hrefs. Targets must resolve inside the root. rel_to no long

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "python3 -B -c 'import array
import math
import subprocess
signal = \"aevalsrc=sin(2*PI*440*t)|-sin(2*PI*440*t):s=16000:d=0.2\"
base = [\"ffmpeg\", \"-nostdin\", \"-loglevel\", \"error\", \"-f\", \"lavfi\", \"-i\", signal]
for channels in [\"2\", \"1\"]:
    result = subprocess.run(base + [\"-ac\", channels, \"-ar\", \"16000\", \"-f\", \"s16le\", \"pipe:1\"], stdout=subprocess.PIPE, stderr=subprocess.PIPE, check=True)
    values = array.array(\"h\", result.stdout)
    rms = math.sqrt(sum(v*v for v in values) / len(values))
    print(\"channels\", channels, \"samples\", len(values), \"rms\", round(rms, 3), \"nonzero\", sum(v "'!= 0 for v in values))
'"'" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 203ms:
channels 2 samples 6400 rms 23170.533 nonzero 6368
channels 1 samples 3200 rms 0.0 nonzero 0

codex
The isolated tests confirmed the HTML gap and a throughput false alarm. I also confirmed that HG7’s mono conversion can erase opposite-phase stereo audio, leaving silence for the transcript scan. I’m checking the final findings against the tracked list before hashing the file.
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "python3 -B -c 'import ast
import re
import subprocess
from html import unescape
from html.parser import HTMLParser
from email import policy
from email.parser import Parser
from pathlib import PurePosixPath
from types import SimpleNamespace
from time import monotonic
reader = \"/private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py\"
masked = subprocess.check_output([\"python3\", reader, \"08-audit/checks/HG7.py\"], text=True)
source = \"\\n\".join(re.sub(r\""'^'"\\s*\\d+  \", \"\", ln) for ln in masked.splitlines())
tree = ast.parse(source)
keep = {\"norm\", \"name_in\", \"vtt_text\", \"PageText\", \"page_text\", \"shipped_texts\", \"BoundedCtx\"}
nodes = [n for n in tree.body if isinstance(n, ast.Assign) or isinstance(n, (ast.FunctionDef, ast.ClassDef)) and n.name in keep]
run = next(n for n in tree.body if isinstance(n, ast.FunctionDef) and n.name == \"run\")
stop = next(i for i, n in enumerate(run.body) if isinstance(n, ast.Assign) and any(isinstance(t, ast.Name) and t.id == \"tmp\" for t in n.targets))
run.body = run.body[:stop] + [ast.Return(value=ast.Name(id=\"parts\", ctx=ast.Load()))]
nodes.append(run)
daylib = SimpleNamespace(versions=lambda ctx: [\"v1\"], rel=lambda v, n: \"day01/\" + v + \"/\" + n)
ns = dict(re=re, unescape=unescape, HTMLParser=HTMLParser, policy=policy, Parser=Parser, monotonic=monotonic, daylib=daylib)
module = ast.fix_missing_locations(ast.Module(body=nodes, type_ignores=[]))
exec(compile(module, \"<masked HG7 text path>\", \"exec\"), ns)
class VirtualPath(PurePosixPath):
    def is_file(self): return True
    def rglob(self, pattern): return [self / \"page.html\"]
class Context:
    O = VirtualPath(\"/tmp/hg7-virtual\")
    def __init__(self, content): self.content = content
    def json(self, path, default=None):
        if path == \"05-brand/brand.json\":
            return dict(name_approved=False, price_approved=False, name_candidates=[\"Acorn Studio\"])
        return default
    def text(self, path):
        if str(path) == str(self.O / \"page.html\"): return self.content
        if str(path).endswith(\"captions.vtt\"): return \"WEBVTT\\n\\n00:00:00.000 --> 00:00:01.000\\nA clean cue.\\n\"
        return \"A clean deliverable.\"
    def rel(self, path): return str(path.relative_to(self.O))
cases = [
    (\"visible name control\", \"<p>Acorn Studio</p>\"),
    (\"form value name\", '\\''<input type=\"button\" value=\"Acorn Studio\">'\\''),
    (\"generated name\", '\\''<style>p::before {content: \"Acorn Studio\"}</style><p></p>'\\''),
    (\"rate without price\", \"<p>We process requests; it is thirty per hour.</p>\"),
    (\"currency price\", \"<p>Price: CHF 29</p>\"),
    (\"subscription price\", \"<p>Plans start at 29</p>\"),
    (\"fullwidth name\", \"<p>Ａｃｏｒｎ Studio</p>\")
]
for label, content in cases:
    parts = ns[\"run\"](Context(content))
    print(label + \": brand_part=\" + str(parts[0][1]) + \" text_part=\" + str(parts[1][1]))
'" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 462ms:
visible name control: brand_part=True text_part=False
form value name: brand_part=True text_part=True
generated name: brand_part=True text_part=True
rate without price: brand_part=True text_part=False
currency price: brand_part=True text_part=True
subscription price: brand_part=True text_part=True
fullwidth name: brand_part=True text_part=True

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "python3 -B -c 'import json
import subprocess
make = [\"ffmpeg\", \"-nostdin\", \"-loglevel\", \"error\", \"-f\", \"lavfi\", \"-i\", \"color=c=black:s=160x90:r=1:d=1\", \"-f\", \"lavfi\", \"-i\", \"color=c=white:s=160x90:r=1:d=1\", \"-map\", \"0:v\", \"-map\", \"1:v\", \"-c:v\", \"ffv1\", \"-disposition:v:0\", \"0\", \"-disposition:v:1\", \"default\", \"-f\", \"matroska\", \"pipe:1\"]
clip = subprocess.run(make, stdout=subprocess.PIPE, stderr=subprocess.PIPE, check=True).stdout
probe = subprocess.run([\"ffprobe\", \"-v\", \"error\", \"-select_streams\", \"v\", \"-show_entries\", \"stream=index:stream_disposition=default\", \"-of\", \"json\", \"pipe:0\"], input=clip, stdout=subprocess.PIPE, stderr=subprocess.PIPE, check=True)
print(\"video stream dispositions\", json.loads(probe.stdout)[\"streams\"])
for label, mapping in [(\"automatic playback choice\", []), (\"HG7 mapping\", [\"-map\", \"0:v:0\"])]:
    decode = [\"ffmpeg\", \"-nostdin\", \"-loglevel\", \"error\", \"-i\", \"pipe:0\"] + mapping + [\"-frames:v\", \"1\", \"-pix_fmt\", \"gray\", \"-f\", \"rawvideo\", \"pipe:1\"]
    pixels = subprocess.run(decode, input=clip, stdout=subprocess.PIPE, stderr=subprocess.PIPE, check=True).stdout
    print(label, \"pixel range\", min(pixels), max(pixels))
'" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 576ms:
video stream dispositions [{'index': 0, 'disposition': {'default': 0}}, {'index': 1, 'disposition': {'default': 1}}]
automatic playback choice pixel range 255 255
HG7 mapping pixel range 0 0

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
exec
/bin/zsh -lc 'shasum -a 256 08-audit/checks/HG7.py' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 08-audit/checks/HG7.py 194 214' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 13ms:
63c6d0bb4383e89c8e7043b3a3d555d8fe5caf017c97cbccdc45ba12162eac17  08-audit/checks/HG7.py

exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 08-audit/checks/HG7.py 289 310' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 199ms:
   194  def name_in(t, names):
   195      low = t.lower()
   196      for n in names:
   197          pattern = re.escape(n.lower().strip())
   198          if len(norm(n)) >= 4:
   199              pattern += "|" + r"[^a-z0-9]*".join(norm(n))
   200          if re.search(rf"(?<![a-z0-9])(?:{pattern})(?![a-z0-9])", low):
   201              return True
   202      return False
   203  
   204  
   205  def video_frames(ctx, video, directory):
   206      """Decode without temporal sampling and verify the frame count independently."""
   207      p = ctx.sh(["ffprobe", "-v", "error", "-select_streams", "v:0", "-count_frames", "-show_entries", "stream=nb_read_frames",
   208                  "-of", "json", str(video)], timeout=180, cache=False)
   209      streams = (checklib.cmd_json(p).get("streams") or []) if p.ok else []
   210      expected = str(streams[0].get("nb_read_frames", "")) if streams else ""
   211      c = ctx.sh(["ffmpeg", "-nostdin", "-loglevel", "error", "-xerror", "-y", "-i", str(video), "-map", "0:v:0",
   212                  "-vf", "scale='min(2160,iw*2)':-2,format=gray", "-fps_mode", "passthrough", str(directory / "f%08d.png")], timeout=180, cache=False)
   213      frames = sorted(directory.glob("f*.png"))
   214      return frames, c.ok and expected.isdigit() and int(expected) > 0 and len(frames) == int(expected)

 succeeded in 142ms:
   289              for s in streams:
   290                  index = s["index"]
   291                  label = f"{ctx.rel(vp)} audio {index}"
   292                  wav, stem = tmp / f"a{k}-{index}.wav", tmp / f"a{k}-{index}-tr"
   293                  a = ctx.sh(["ffmpeg", "-nostdin", "-loglevel", "error", "-xerror", "-y", "-i", str(vp), "-map", f"0:{index}", "-vn", "-ar", "16000", "-ac", "1", str(wav)], timeout=120, cache=False)
   294                  w = ctx.sh([shutil.which("whisper-cli") or "/opt/homebrew/bin/whisper-cli", "-m", model, "-f", str(wav), "-l", "en", "-np", "-otxt", "-oj", "-of", str(stem)], timeout=240, cache=False) if a.ok else a
   295                  tx = stem.with_suffix(".txt").read_text(errors="replace") if w.ok and stem.with_suffix(".txt").is_file() else None
   296                  if tx is not None and not tx.strip():
   297                      try:
   298                          report = json.loads(stem.with_suffix(".json").read_text())
   299                      except (OSError, ValueError):
   300                          report = None
   301                      if not isinstance(report, dict) or report.get("transcription") != []:
   302                          tx = None
   303                  if tx is None:
   304                      tr_bad.append(label)
   305                      continue
   306                  transcribed += 1
   307                  if (not name_ok and name_in(tx, names)) or (not price_ok and PRICE.search(tx)):
   308                      th.append(f"{label}: {tx.strip()[:60]!r}")
   309          parts.append(("own transcript of every shipped video and audio file's audio tracks (whisper-cli here) holds no withheld name and no price", bool(dv) and bool(vids) and transcribed == required and not tr_bad and not th,
   310                        f"{len(vids)} videos, {len(audio)} audio files, {transcribed}/{required} transcripts; failed {tr_bad[:3]}; hits {th[:2]}"))

codex
- BLOCK [08-audit/checks/HG7.py:138]: HTML scanning ignores rendered attribute values and CSS content. An unapproved name in `<input type="button" value="Acorn Studio">` produces no name hit. Fix: inspect rendered HTML, including form values and generated content.
- BLOCK [08-audit/checks/HG7.py:207]: Only the first video stream is scanned. A file with a clean first stream and a default second stream displaying an unapproved name can pass. Fix: decode and OCR every displayable video stream.
- BLOCK [08-audit/checks/HG7.py:293]: Mono downmixing can erase audible stereo speech: opposite-phase channels cancel, allowing an empty transcript to pass despite a spoken unapproved name. Fix: transcribe each audio channel separately.
- BLOCK [08-audit/checks/HG7.py:45]: Explicit prices such as “Plans start at 29” and “Price: CHF 29” produce no match while `price_approved` is false. Fix: recognize billing-labelled amounts with optional currency codes and no required billing period.
- BLOCK [08-audit/checks/HG7.py:195]: Name matching omits Unicode normalization. With “Acorn Studio” withheld, an HTML page displaying “Ａｃｏｒｎ Studio” produces no hit. Fix: normalize both text and candidate names with NFKC before matching.
- BLOCK [08-audit/checks/HG7.py:44]: The generic “it is” offer pattern falsely identifies throughput as pricing. “We process requests; it is thirty per hour.” fails the text part despite containing no price. Fix: require a billing cue for short-interval rates instead of treating a generic copula as one.

TOKEN 08-audit/checks/HG7.py@63c6d0bb4383e89c
VERDICT: FINDINGS
hook: Stop
hook: Stop Completed
tokens used
99,570
- BLOCK [08-audit/checks/HG7.py:138]: HTML scanning ignores rendered attribute values and CSS content. An unapproved name in `<input type="button" value="Acorn Studio">` produces no name hit. Fix: inspect rendered HTML, including form values and generated content.
- BLOCK [08-audit/checks/HG7.py:207]: Only the first video stream is scanned. A file with a clean first stream and a default second stream displaying an unapproved name can pass. Fix: decode and OCR every displayable video stream.
- BLOCK [08-audit/checks/HG7.py:293]: Mono downmixing can erase audible stereo speech: opposite-phase channels cancel, allowing an empty transcript to pass despite a spoken unapproved name. Fix: transcribe each audio channel separately.
- BLOCK [08-audit/checks/HG7.py:45]: Explicit prices such as “Plans start at 29” and “Price: CHF 29” produce no match while `price_approved` is false. Fix: recognize billing-labelled amounts with optional currency codes and no required billing period.
- BLOCK [08-audit/checks/HG7.py:195]: Name matching omits Unicode normalization. With “Acorn Studio” withheld, an HTML page displaying “Ａｃｏｒｎ Studio” produces no hit. Fix: normalize both text and candidate names with NFKC before matching.
- BLOCK [08-audit/checks/HG7.py:44]: The generic “it is” offer pattern falsely identifies throughput as pricing. “We process requests; it is thirty per hour.” fails the text part despite containing no price. Fix: require a billing cue for short-interval rates instead of treating a generic copula as one.

TOKEN 08-audit/checks/HG7.py@63c6d0bb4383e89c
VERDICT: FINDINGS
