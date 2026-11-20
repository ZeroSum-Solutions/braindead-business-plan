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
session id: 01a1f9bf-3737-7fd1-891a-0ce6df59f01d
--------
user
You are the independent code reviewer (gate CODE) for the acceptance verifier of the ZS Marketing Engine. Your cwd is the engine root. Read-only: do not edit anything and write nothing outside /tmp.
Files under review:
- 08-audit/checks/HG6.py
OUTPUT HYGIENE (hard rule): your whole session is stored and scanned for credential-shaped strings, and a hit voids the review. Source files here hold fake keys, tokens, passwords and card numbers as test fixtures. Read every file under review, every test and every data file ONLY through the masking reader: `python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py <file> [startline endline]` (numbered lines) and `python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py --grep <regex> <file>...` (search). Never use cat, sed, head, tail, rg, grep, awk or python open() on a repo file, except to run `shasum -a 256 <file>`, `wc` and `ls`. Never write a key, token, password or card-like string in your answer, not even a fixture: say 'a key-shaped fixture on line N'. The reader prints [masked:N] where it hid one; treat it as an opaque value.
Context: 01-plan/RUBRIC.md is the rubric; a check file `08-audit/checks/<ID>.py` defines run(ctx) and returns ctx.all_of(parts); the framework is 03-pipelines/verify/ (runner.py, ctx.py, checklib.py, codegate.py, daylib.py, capmeasure.py, astra.py). Scoring is all or nothing per row. A check must recompute from bytes and must not trust a pipeline's own report. It must never send, post or spend. Rows that need a person (HUMAN) must return waiting, never pass; the machine half of a HUMAN row may pass its machine parts.
08-audit/findings.jsonl lists limitations that are already known and tracked (status open or tracked, with the file named in `file`). Do not report a defect that is already listed there for the same file and cause; report only new defects and any listed item that is wrongly marked fixed.
Review each file for: (1) false pass: a vacuous truth (an empty list passes, a regex that matches too much, a path that exists but is not verified, a swallowed exception, a cached or stale value, an or that hides a failure); (2) false fail or crash on true input; (3) whether it proves what the rubric row asks and whether the planted tests are real; (4) any command that could write outside a temp dir, spend money, call api.anthropic.com or api.openai.com, or post to a real person. Verify every finding against the code before you report it; do not report style.
Output: findings, one per line, in the form `- BLOCK|WARN|NIT [relative/path:line]: defect, and what input makes the check give the wrong answer. Fix: one sentence.` BLOCK = a wrong pass, or a crash or wrong fail that misleads the score. WARN = a weaker check than the rubric asks. Then, for every file listed, run `shasum -a 256 <file>` and print one line `TOKEN <relative/path>@<first 16 hex of the sha256>`. If you have no BLOCK and no WARN, the message must contain no finding lines (write `No findings.`), and the last line must be `VERDICT: CLEAN`; otherwise the last line is `VERDICT: FINDINGS`.
codex
I’ll compare HG6 with the rubric and framework, check the tracked findings, and verify any suspected scoring defects using masked reads only.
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
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py /Users/zero-suminc./.codex/skills/karpathy-guidelines/SKILL.md' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 08-audit/checks/HG6.py' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc "python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py --grep 'HG6|HG-6|HG 6' 01-plan/RUBRIC.md 08-audit/findings.jsonl" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 61ms:
01-plan/RUBRIC.md:29:| HG6 | No generated person or product UI | Jev frame check finds no generated face, voice or product screen in any shipped file. Any generated clip names its job ID, cost and prompt. | `A/checks/HG6.json` | CMD plus Jev on frames |
08-audit/findings.jsonl:118:{"fix":"`judge_frames(..., has_audio, meta_problems)` fails the verdict on an audio stream, a wrong size or a wrong duration; `jev-frames.json` and the manifest `hg6` block record `has_audio` and the limits.","id":"P07-B7","package":"P07","severity":"BLOCK","source":"08-audit/reviews/P07-fixes.md","status":"fixed","title":"broll.py:279 audio blocks registration only, not the HG6 verdict","verdict"
08-audit/findings.jsonl:469:{"file":"08-audit/checks/HG6.py","finding_ids":["R512","R139","R688"],"fix":"When a pack's rights declare a filmed or recorded person, the Day 1 frames are asked whether a person looks AI-generated. When the rights say no person was recorded (as today), any person still fails. The Day 1 UI question was not added: the footage is a real terminal screen replay, and HG6 bans generated screens, not cap
08-audit/findings.jsonl:470:{"file":"08-audit/checks/HG6.py","finding_ids":["R694"],"fix":"The manifest, intent and weekly-cap credits must each be a real number (not bool) before they are compared for equality.","id":"P13-HGb-6.2","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-grok-HGb.md","status":"fixed","title":"Missing credits compare equal (None == None == None)","verdict":"Real"
08-audit/findings.jsonl:471:{"file":"08-audit/checks/HG6.py","finding_ids":["R137","R328","R510"],"fix":"Five frames spread over each generated clip are now decoded from clip.mp4 into a temp folder with ffmpeg. A failed decode fails the part, and each frame gets a fresh person-and-UI Jev call. The recorded-frame part also fails a missing png_sha256.","id":"P13-HGb-6.3","package":"P13","severity":"BLOCK","source":"08-audit/ch
08-audit/findings.jsonl:472:{"file":"08-audit/checks/HG6.py","finding_ids":["R689","R138","R329"],"fix":"The check now scans every generated clip under assets/generated (a folder with job.json) on 5 decoded frames, and every Day 1 version on 4 frames. Every Higgsfield job named in any manifest under O must be one of the scanned clips. Product films and stills are code-rendered with real dashboard captures; their only generat
08-audit/findings.jsonl:473:{"file":"08-audit/checks/HG6.py","finding_ids":["R340","R695"],"fix":"Positive markers are now matched (synthetic voice, text-to-speech, TTS, ElevenLabs, AI narration, cloned voice and similar), after negated phrases ('no synthetic voice') are removed. Each postable Day 1 final is probed with ffprobe; one with an audio stream must state a recorded voice in its rights line. The credits None case is
08-audit/findings.jsonl:474:{"file":"08-audit/checks/HG6.py","finding_ids":["R140"],"fix":"The cut pipeline now measures audio provenance (cut/provenance.py): the 20 ms loudness envelope of the source audio is correlated (Pearson, best lag within 0.25 s) with the synthetic master (macOS say) recorded in assets/raw/day-01/source.json, the master's sha256 is checked, and the result is written to render.json (audio_provenance).
08-audit/findings.jsonl:475:{"file":"08-audit/checks/HG6.py","finding_ids":["R515"],"fix":"HG6 bans generated voice in shipped files. A pack marked postable false is an internal_rehearsal, not shipped, which matches RUBRIC.md's rehearsal labelling. Requiring no TTS there would fail the designed acceptance-01 rehearsal.","id":"P13-HGb-6.7","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-

exec
/bin/zsh -lc 'git config --get remote.origin.url' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 130ms:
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

 succeeded in 0ms:
git@github.com:ZeroSum-Solutions/zs-agent-business.git

 succeeded in 164ms:
     1  """HG6: scan current shipped media, bind delivered audio to its source and edit, and verify generated-job records."""
     2  import hashlib
     3  import json
     4  import math
     5  import os
     6  import re
     7  import shutil
     8  import sys
     9  from concurrent.futures import ThreadPoolExecutor
    10  from pathlib import Path
    11  
    12  from verify import checklib, daylib
    13  
    14  B = "assets/generated/broll-01"
    15  O = "07-outputs/acceptance-01"
    16  Q = {
    17      "person": {"type": "noul", "instructions": "The image is in state key frame. Does it show any person, human face, hand, finger or other part of a human body, or a human-like figure?"},
    18      "ui": {"type": "noul", "instructions": "The image is in state key frame. Does it show a screen, a user interface, an app window, a button, or any readable text or letters?"},
    19      "genperson": {"type": "noul", "instructions": "The image is in state key frame. Does it show a person, face, hand or body that looks AI-generated, synthetic or computer-rendered rather than filmed by a camera?"},
    20      "genui": {"type": "noul", "instructions": "The image is in state key frame. Does it show an AI-generated, fabricated, mock or computer-invented product screen or interface, rather than a recording or screenshot of a real working interface? Ordinary captions, titles, diagrams and motion graphics are not product interfaces. A genuine recorded interface is allowed."},
    21  }
    22  VIDEO = {".mp4", ".mov", ".webm", ".mkv", ".m4v", ".avi", ".mpeg", ".mpg", ".ogv", ".3gp", ".3g2"}
    23  AUDIO = {".aac", ".aif", ".aiff", ".flac", ".m4a", ".mp3", ".oga", ".ogg", ".opus", ".wav", ".weba", ".wma"}
    24  IMAGE = {".png", ".jpg", ".jpeg", ".gif", ".webp", ".svg", ".avif", ".heic", ".heif", ".bmp", ".tif", ".tiff"}
    25  TTS = re.compile(r"synthetic voice|text-to-speech|\btts\b|voice clon|cloned voice|elevenlabs|ai voice|ai narration|generated voice|voice[- ]?over by (an )?ai|speech synthes", re.I)
    26  NEG = re.compile(r"\bno\s+(synthetic|generated|ai|cloned)\s+(voice|narration|speech)|\bno\s+(tts|text-to-speech)\b", re.I)
    27  REAL_VOICE = re.compile(r"\b(recorded|filmed|founder|real|human|own)\b[^.;]{0,40}\bvoice\b|\bvoice\b[^.;]{0,40}\b(recorded|filmed|live)\b|\bno (synthetic )?voice\b", re.I)
    28  
    29  
    30  def _num(x):
    31      return isinstance(x, (int, float)) and not isinstance(x, bool) and math.isfinite(x)
    32  
    33  
    34  def contained(ctx, path):
    35      return any(base.resolve() in Path(path).resolve().parents for base in (ctx.root, ctx.path("assets")))
    36  
    37  
    38  class LocalProbe:
    39      def __init__(self, ctx):
    40          self.ctx = ctx
    41  
    42      def __getattr__(self, name):
    43          return getattr(self.ctx, name)
    44  
    45      def sh(self, argv, **kw):
    46          return self.ctx.sh([*argv[:-1], "-protocol_whitelist", "file,pipe", argv[-1]], **kw)
    47  
    48  
    49  def media_inventory(ctx, base=None):
    50      """Probe every file's bytes; retain broken media too so a decode failure cannot clear it."""
    51      media, local = [], LocalProbe(ctx)
    52      for path in sorted((ctx.O if base is None else base).rglob("*")):
    53          if path.is_file():
    54              pr = checklib.probe(local, path)
    55              if path.suffix.lower() in VIDEO | AUDIO | IMAGE or any(
    56                      s.get("codec_type") in ("video", "audio") for s in (pr or {}).get("streams", [])):
    57                  media.append((path, pr))
    58      return media
    59  
    60  
    61  def moving_image(path, pr):
    62      if path.suffix.lower() in VIDEO:
    63          return True
    64      fmt = (pr or {}).get("format", {})
    65      names = set(fmt.get("format_name", "").split(",")) - {""}
    66      if names:
    67          still = bool(names & {"image2", "avif"}) or any(n.endswith("_pipe") for n in names) \
    68              or fmt.get("tags", {}).get("major_brand", "").strip() in ("avif", "avis", "heic", "heix", "mif1")
    69          return bool(checklib.video_stream(pr)) and not still
    70      return path.suffix.lower() not in IMAGE and bool(checklib.video_stream(pr or {}))
    71  
    72  
    73  def _grab(ctx, src, t, png):
    74      c = ctx.sh(["ffmpeg", "-nostdin", "-loglevel", "error", "-y", "-ss", f"{t:.2f}", "-protocol_whitelist", "file,pipe", "-i", str(src), "-map", "0:v:0", "-frames:v", "1", "-vf", "scale=640:-1", str(png)], timeout=60, cache=False)
    75      return c.ok and png.is_file() and png.stat().st_size > 0
    76  
    77  
    78  def _source(ctx, pack, man):
    79      inputs = [i for i in man.get("inputs", []) if isinstance(i, dict) and i.get("role") == "source-footage"]
    80      if len(inputs) != 1 or not inputs[0].get("path"):
    81          raise ValueError("one hashed source-footage input is required")
    82      sp = inputs[0]
    83      path = Path(os.path.abspath(pack / sp["path"]))
    84      src = path.resolve()
    85      sha = ctx.sha(src)
    86      if not contained(ctx, src) or not sha or sha != sp.get("sha256"):
    87          raise ValueError("source footage is missing, outside the engine/assets root or changed")
    88      doc = ctx.json(src.parent / "source.json", {}) or {}
    89      if not doc.get("file") or (src.parent / doc["file"]).resolve() != src or doc.get("sha256") != sha:
    90          raise ValueError("source.json path and hash must identify the verified source-footage input")
    91      master = doc.get("audio_master")
    92      if master is not None:
    93          if not isinstance(master, dict) or not master.get("file"):
    94              raise ValueError("invalid synthetic master record")
    95          mpath = src.parent / master["file"]
    96          msha = ctx.sha(mpath)
    97          if not contained(ctx, mpath) or not msha or msha != master.get("sha256"):
    98              raise ValueError("synthetic master missing or changed")
    99      return src, doc
   100  
   101  
   102  def _ff(ctx, args):
   103      argv = []
   104      for arg in map(str, args):
   105          if arg == "-i":
   106              argv += ["-protocol_whitelist", "file,pipe"]
   107          argv.append(arg)
   108      c = ctx.sh(["ffmpeg", "-nostdin", "-hide_banner", "-y", *argv], timeout=600, cache=False)
   109      if not c.ok:
   110          raise ValueError("media replay or decode failed")
   111      return c.out
   112  
   113  
   114  def same_audio(ctx, expected, final):
   115      hashes, formats = [], []
   116      for path in (expected, final):
   117          streams = [s for s in (checklib.probe(ctx, path) or {}).get("streams", []) if s.get("codec_type") == "audio"]
   118          if len(streams) != 1:
   119              raise ValueError("exactly one verified audio stream is required")
   120          formats.append((streams[0].get("sample_rate"), streams[0].get("channels")))
   121          out = _ff(ctx, ["-v", "error", "-i", path, "-map", "0:a:0", "-c:a", "pcm_f32le", "-f", "hash", "-hash", "sha256", "-"])
   122          h = re.search(r"^SHA256=([0-9a-f]{64})$", out, re.M)
   123          if h is None:
   124              raise ValueError("no decoded audio hash")
   125          hashes.append(h.group(1))
   126      if hashes[0] != hashes[1] or formats[0] != formats[1]:
   127          raise ValueError("delivered audio differs from the independently replayed source and edit")
   128  
   129  
   130  def video_digest(ctx, path):
   131      streams = [s for s in (checklib.probe(ctx, path) or {}).get("streams", []) if s.get("codec_type") == "video"]
   132      if len(streams) != 1 or not streams[0].get("width") or not streams[0].get("height"):
   133          raise ValueError("exactly one decodable video stream is required for lineage")
   134      out = _ff(ctx, ["-v", "error", "-i", path, "-map", "0:v:0", "-pix_fmt", "rgb24", "-fps_mode", "passthrough",
   135                      "-f", "hash", "-hash", "sha256", "-"])
   136      match = re.search(r"^SHA256=([0-9a-f]{64})$", out, re.M)
   137      if match is None:
   138          raise ValueError("no decoded video hash")
   139      return streams[0]["width"], streams[0]["height"], match.group(1)
   140  
   141  
   142  REPLAY = '''import json, os, sys
   143  from pathlib import Path
   144  sys.path.insert(0, sys.argv[1])
   145  from cut import ingest, render, recipes, run, sensitive
   146  from product import render as product, music
   147  def offline(fn):
   148      def call(argv, *args, **kw):
   149          if argv[:2] == ['uv', 'run']:
   150              argv = [sys.executable, *argv[argv.index('python') + 1:]]
   151          elif argv[:3] == ['npx', '--yes', render.cm.HF]:
   152              argv = ['node', os.environ['HG6_HF_BIN'], *argv[3:]]
   153          return fn(argv, *args, **kw)
   154      return call
   155  render.cm.sh = offline(render.cm.sh)
   156  product.procs.run = offline(product.procs.run)
   157  root = Path.cwd()
   158  spec = json.loads((root / 'replay.json').read_text())
   159  out = root / 'out'
   160  out.mkdir()
   161  if spec['pipeline'] == 'cut':
   162      i = ingest.ingest(1, root / 'ingest', root)
   163      edl, inp, red = (spec[k] for k in ('edl', 'inputs', 'redactions'))
   164      plan = render.make_plan(inp['day'], inp['total'], edl, inp['hook'], run.display_question(inp['question']),
   165                              recipe=recipes.selectable_format((inp.get('recipe') or {}).get('id')),
   166                              boxes=bool(inp['script'].get('boxes', spec['lane'] == 'acceptance-01')))
   167      def masker(clip):
   168          return sensitive.apply_masks(clip, root / 'masked.mp4', red['masks']) if red['masks'] else clip
   169      render.render_final(edl, plan, Path(i['video']), Path(i['audio48']), root / 'work', out / 'final-9x16.mp4', masker=masker)
   170      if spec.get('excerpts') is not None:
   171          ivs, _ = run.excerpt_intervals(edl, i['duration_s'])
   172          v = [f"[0:v]trim=start={iv['src_s']:.4f}:end={iv['src_e']:.4f},setpts=PTS-STARTPTS[v{k}]" for k, iv in enumerate(ivs)]
   173          a = [f"[0:a]atrim=start={iv['src_s']:.4f}:end={iv['src_e']:.4f},asetpts=PTS-STARTPTS[a{k}]" for k, iv in enumerate(ivs)]
   174          cat = ''.join(f'[v{k}][a{k}]' for k in range(len(ivs))) + f'concat=n={len(ivs)}:v=1:a=1[v][a]'
   175          full = root / 'excerpts.mp4'
   176          render.cm.ffmpeg(['-i', i['video'], '-filter_complex', ';'.join(v + a + [cat]), '-map', '[v]', '-map', '[a]',
   177                            '-c:v', 'libx264', '-preset', 'fast', '-crf', '16', '-pix_fmt', 'yuv420p', '-r', '30',
   178                            '-c:a', 'aac', '-b:a', '96k', str(full)])
   179          masks = spec['excerpts']['scan']['masks']
   180          masked = sensitive.apply_masks(full, root / 'excerpts-masked.mp4', masks, keep_audio=True) if masks else full
   181          run.make_original_proxy(masked, out / 'original-excerpts-360.mp4')
   182  else:
   183      for aspect, fmt in spec['scenes']['formats'].items():
   184          bed = root / (aspect + '.m4a')
   185          music.build_bed(bed, sum(float(s['dur']) for s in fmt['scenes']), root / 'music')
   186          film = out / fmt['render']['output']
   187          product.render_format(aspect, fmt, film, bed, force=True)
   188  '''
   189  
   190  
   191  def bound_doc(ctx, pack, man, name):
   192      path = pack / name
   193      rows = [e for e in man.get("outputs", []) if isinstance(e, dict) and e.get("path") == name]
   194      if len(rows) != 1 or not ctx.sha(path) or rows[0].get("sha256") != ctx.sha(path):
   195          raise ValueError(f"{name} is missing or changed since the manifest")
   196      doc = ctx.json(path)
   197      if not isinstance(doc, dict):
   198          raise ValueError(f"{name} is not a document")
   199      return doc
   200  
   201  
   202  def native_replay(ctx, pack, man, sources, tmp):
   203      """Replay trusted pipeline code offline; even nested tools can only write scratch."""
   204      if not shutil.which("sandbox-exec"):
   205          raise ValueError("offline render replay requires sandbox-exec")
   206      tmp.mkdir(parents=True)
   207      spec = {"pipeline": man.get("pipeline"), "lane": ctx.O.name}
   208      if spec["pipeline"] == "cut":
   209          src, doc = _source(ctx, pack, man)
   210          if src not in sources:
   211              raise ValueError("cut replay source is not a verified input")
   212          spec.update({k: bound_doc(ctx, pack, man, n) for k, n in
   213                       (("edl", "edl.json"), ("inputs", "inputs.json"), ("redactions", "redactions.json"))})
   214          edl, inp = spec["edl"], spec["inputs"]
   215          if inp.get("source", {}).get("sha256") != ctx.sha(src):
   216              raise ValueError("render inputs do not identify the source")
   217          for sg in edl["segments"]:
   218              if not all(_num(sg.get(k)) for k in ("src_in", "src_out", "out_in", "out_out", "zoom")) \
   219                      or not 0 <= sg["src_in"] < sg["src_out"] or sg["zoom"] <= 0:
   220                  raise ValueError("invalid declared video transformation")
   221          raw = tmp / "assets/raw/day-01"
   222          raw.mkdir(parents=True)
   223          target = raw / ("source" + src.suffix)
   224          shutil.copyfile(src, target)
   225          (raw / "source.json").write_text(json.dumps(dict(doc, file=target.name)))
   226          ex = pack / "original-excerpts-360.mp4"
   227          spec["excerpts"] = bound_doc(ctx, pack, man, "excerpts.json") if ex.is_file() else None
   228          groups = [spec["redactions"]["masks"]] + ([spec["excerpts"]["scan"]["masks"]] if spec["excerpts"] else [])
   229          for masks in groups:
   230              if not isinstance(masks, list):
   231                  raise ValueError("invalid declared masks")
   232              for m in masks:
   233                  box = m.get("box") if isinstance(m, dict) else None
   234                  if not isinstance(box, list) or len(box) != 4 or not all(_num(x) for x in box) \
   235                          or not 0 <= box[0] < box[2] <= 1080 or not 0 <= box[1] < box[3] <= 1920 \
   236                          or not _num(m.get("t0")) or not _num(m.get("t1")) or not 0 <= m["t0"] < m["t1"]:
   237                      raise ValueError("invalid declared mask geometry or time")
   238      elif spec["pipeline"] == "product":
   239          spec["scenes"] = bound_doc(ctx, pack, man, "scenes.json")
   240          for aspect, fmt in spec["scenes"]["formats"].items():
   241              if aspect not in ("16x9", "9x16", "1x1"):
   242                  raise ValueError("unknown product aspect")
   243              name = fmt["render"]["output"]
   244              if not isinstance(name, str) or Path(name).name != name or Path(name).suffix.lower() not in VIDEO:
   245                  raise ValueError("product film must be local to its pack")
   246              for k, sg in enumerate(fmt["scenes"]):
   247                  if sg["kind"] == "hook":
   248                      f = sg.get("footage")
   249                      src = ctx.path(f["files"][aspect] if f else f"{B}/clip.mp4").resolve()
   250                      if src not in sources or not contained(ctx, src) or (f and f.get("sha256") != ctx.sha(src)):
   251                          raise ValueError("product render hook is not a verified input")
   252                      rel = f"assets/hook-{aspect}-{k}.mp4"
   253                      target = tmp / rel
   254                      target.parent.mkdir(exist_ok=True)
   255                      shutil.copyfile(src, target)
   256                      sg["footage"] = {"files": {aspect: rel}, "sha256": ctx.sha(src)}
   257      else:
   258          raise ValueError("no independent video replay for this pipeline")
   259      for name in ("05-brand", "06-templates"):
   260          shutil.copytree(ctx.path(name), tmp / name)
   261      env = {k: str(tmp) for k in ("HOME", "TMPDIR", "XDG_CACHE_HOME", "XDG_CONFIG_HOME")}
   262      cache = next((p for p in (Path(os.environ.get("UV_CACHE_DIR", Path.home()/".cache/uv")),
   263                                Path.home()/"Library/Caches/uv") if p.is_dir()), None)
   264      python = None
   265      for p in ([Path(sys.executable)] + sorted((cache / "environments-v2").glob("*/*/bin/python")) if cache else [Path(sys.executable)]):
   266          if any(all((lib / n).exists() for n in ("PIL", "numpy", "fontTools", "brotli.py"))
   267                 for lib in (p.parent.parent / "lib").glob("python*/site-packages")):
   268              python = p
   269              break
   270      for pkg in sorted((Path.home()/".npm/_npx").glob("*/node_modules/hyperframes/package.json")):
   271          doc = ctx.json(pkg, {}) or {}
   272          if doc.get("version") == "0.9.70":
   273              cli = (pkg.parent / doc["bin"]["hyperframes"]).resolve()
   274              if cli.is_relative_to(pkg.parent.resolve()) and cli.is_file():
   275                  ctx.sha(cli)
   276                  env["HG6_HF_BIN"] = str(cli)
   277                  break
   278      if python is None or "HG6_HF_BIN" not in env:
   279          raise ValueError("installed offline render dependencies are missing")
   280      env.update(ZS_ENGINE_ROOT=str(tmp), ZS_CUT_LANE="acceptance-01", PYTHONDONTWRITEBYTECODE="1",
   281                 UV_OFFLINE="1", UV_PYTHON_DOWNLOADS="never", npm_config_offline="true",
   282                 UV_PYTHON_INSTALL_DIR=str(Path.home()/".local/share/uv/python"),
   283                 PLAYWRIGHT_BROWSERS_PATH=str(Path.home()/"Library/Caches/ms-playwright"))
   284      deny = ''.join(f'(require-not (remote ip "localhost:{port}"))' for port in (8000, 8765, 11434, 11455, 11456, 11458))
   285      profile = tmp / "replay.sb"
   286      profile.write_text('(version 1)(allow default)(deny network*)(deny file-write*)'
   287                         '(allow network-bind network-inbound (local ip "localhost:*"))'
   288                         f'(allow network-outbound (require-all (remote ip "localhost:*"){deny}))'
   289                         f'(allow file-write* (subpath {json.dumps(str(tmp.resolve()))}) (literal "/dev/null"))')
   290      (tmp / "replay.json").write_text(json.dumps(spec))
   291      child = tmp / "replay.py"
   292      child.write_text(REPLAY)
   293      c = ctx.sh(["sandbox-exec", "-f", str(profile), str(python), str(child), str(ctx.path("03-pipelines"))],
   294                 cwd=tmp, env=env, timeout=1200, cache=False)
   295      if not c.ok:
   296          raise ValueError("independent offline video render failed")
   297      return tmp / "out"
   298  
   299  
   300  def recorded_phone(ctx, pack, man, rights):
   301      try:
   302          _, doc = _source(ctx, pack, man)
   303      except (ValueError, OSError, TypeError):
   304          return False
   305      consent = doc.get("consent_source")
   306      return (doc.get("kind") == "phone_footage" and doc.get("postable") is True
   307              and isinstance(consent, str) and bool(consent.strip()) and consent.strip().lower() != "consent not recorded"
   308              and rights.get("source") == "team member phone footage"
   309              and rights.get("licence") == f"owned by ZeroSum Solutions; speaker consent recorded at {consent.strip()}")
   310  
   311  
   312  def delivered_audio(ctx, src, pack, man, report, tmp):
   313      from cut import ingest, render
   314      tmp.mkdir(parents=True, exist_ok=True)
   315      edlpath = pack / "edl.json"
   316      cuts = [e for e in man.get("outputs", []) if isinstance(e, dict) and e.get("path") == "edl.json"]
   317      if len(cuts) != 1 or not ctx.sha(edlpath) or ctx.sha(edlpath) != cuts[0].get("sha256"):
   318          raise ValueError("EDL missing or changed since the manifest")
   319      edl = ctx.json(edlpath, {}) or {}
   320      segments, at = edl.get("segments"), 0.
   321      if not isinstance(segments, list) or not segments:
   322          raise ValueError("no source cuts")
   323      for sg in segments:
   324          start, stop, out_in, out_out = (sg.get(k) for k in ("src_in", "src_out", "out_in", "out_out"))
   325          end = sg.get("audio_until", stop)
   326          if not all(_num(x) for x in (start, stop, out_in, out_out, end)) or not 0 <= start < end <= stop \
   327                  or out_out <= out_in or abs(out_in - at) > 1e-6 or abs((stop - start) - (out_out - out_in)) > 2e-6:
   328              raise ValueError("invalid source cut times")
   329          at = out_out
   330      ln = report.get("loudnorm") or {}
   331      tp = ln.get("target_tp")
   332      if ln.get("target_i") != -14 or not _num(tp) or tp > -1:
   333          raise ValueError("invalid loudnorm targets")
   334      pr = checklib.probe(ctx, src)
   335      if not pr or not checklib.audio_stream(pr):
   336          raise ValueError("source has no decodable audio")
   337      audio = src
   338      if not ingest._video_ok(pr):
   339          audio = tmp / "ingest.m4a"
   340          _ff(ctx, ["-i", src, "-vn", "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-ac", "1", audio])
   341      pcm, norm = tmp / "source.wav", tmp / "norm.wav"
   342      _ff(ctx, ["-i", audio, "-vn", "-ac", "1", "-ar", "48000", "-c:a", "pcm_s16le", pcm])
   343      cut = render.assemble_audio(edl, pcm, tmp / "cut.wav")
   344      render.loudnorm(cut, norm, tp=tp)
   345      final, expected = pack / "final-9x16.mp4", tmp / "expected.m4a"
   346      _ff(ctx, ["-i", norm, "-map", "0:a:0", "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-ac", "1", expected])
   347      same_audio(ctx, expected, final)
   348      return audio
   349  
   350  
   351  def owner(ctx, path):
   352      base = ctx.O
   353      if base not in path.parents:
   354          return None
   355      for pack in path.parents:
   356          if (pack / "manifest.json").is_file():
   357              return pack
   358          if pack == base:
   359              break
   360      return None
   361  
   362  
   363  def shipped_audio_parts(ctx, media, packs, replayed, tmp):
   364      from cut import run as cutrun
   365      from product import music
   366      parts, beds = [], {}
   367      for i, (path, pr) in enumerate(media):
   368          try:
   369              if not pr:
   370                  raise ValueError("media cannot be probed; absence of audio is unverified")
   371              streams = [s for s in pr.get("streams", []) if s.get("codec_type") == "audio"]
   372              if not streams:
   373                  continue
   374              if len(streams) != 1:
   375                  raise ValueError("additional audio streams have no verified provenance")
   376              pack = owner(ctx, path)
   377              if pack is None:
   378                  raise ValueError("audio has no owning manifest")
   379              man = ctx.json(pack / "manifest.json", {}) or {}
   380              work = tmp / f"shipped-{i}"
   381              work.mkdir()
   382              if pack in packs.values():
   383                  if pack not in replayed:
   384                      raise ValueError("source/final audio replay failed")
   385                  if path == pack / "final-9x16.mp4":
   386                      continue  # already checked by the source/EDL replay
   387                  if path.name == "proxy-480.mp4":
   388                      expected = work / "proxy.m4a"
   389                      _ff(ctx, ["-v", "error", "-i", pack / "final-9x16.mp4", "-vn", "-c:a", "aac", "-b:a", "48k", "-ac", "1", expected])
   390                  elif path.name == "original-excerpts-360.mp4":
   391                      src = replayed[pack]
   392                      duration = float((checklib.probe(ctx, src) or {})["format"]["duration"])
   393                      intervals, _ = cutrun.excerpt_intervals(ctx.json(pack / "edl.json"), duration)
   394                      graph = [f"[0:a]atrim=start={v['src_s']:.4f}:end={v['src_e']:.4f},asetpts=PTS-STARTPTS[a{k}]" for k, v in enumerate(intervals)]
   395                      graph.append("".join(f"[a{k}]" for k in range(len(intervals))) + f"concat=n={len(intervals)}:v=0:a=1[a]")
   396                      first, expected = work / "excerpt.m4a", work / "expected.m4a"
   397                      _ff(ctx, ["-v", "error", "-i", src, "-filter_complex", ";".join(graph), "-map", "[a]", "-c:a", "aac", "-b:a", "96k", first])
   398                      _ff(ctx, ["-v", "error", "-i", first, "-vn", "-c:a", "aac", "-b:a", "28k", "-ac", "1", expected])
   399                  else:
   400                      raise ValueError("no independent audio replay for this cut output")
   401              elif man.get("pipeline") == "product":
   402                  scenes = pack / "scenes.json"
   403                  if not any(e.get("path") == "scenes.json" and e.get("sha256") == ctx.sha(scenes) and ctx.sha(scenes)
   404                             for e in man.get("outputs", []) if isinstance(e, dict)):
   405                      raise ValueError("product scenes are missing or changed")
   406                  fmts = (ctx.json(scenes, {}) or {}).get("formats", {})
   407                  matches = [f for f in fmts.values() if path.name in (f.get("render", {}).get("output"), f.get("render", {}).get("proxy", {}).get("file"))]
   408                  if len(matches) != 1:
   409                      raise ValueError("audio is not identified by one product render")
   410                  fmt = matches[0]
   411                  duration = sum(float(s["dur"]) for s in fmt["scenes"])
   412                  if not _num(duration) or duration <= 0:
   413                      raise ValueError("invalid music duration")
   414                  if duration not in beds:
   415                      ctx.sha(music.__file__)
   416                      bed = tmp / f"bed-{len(beds)}.m4a"
   417                      music.build_bed(bed, duration, tmp / "music")
   418                      beds[duration] = bed
   419                  film = pack / fmt["render"]["output"]
   420                  if film.parent != pack:
   421                      raise ValueError("product film path is outside its pack")
   422                  expected = work / "film.mp4"
   423                  _ff(ctx, ["-v", "error", "-i", film, "-i", beds[duration], "-map", "0:v:0", "-map", "1:a:0", "-c", "copy", "-shortest", expected])
   424                  if path != film:
   425                      encoded = work / "proxy.m4a"
   426                      _ff(ctx, ["-v", "error", "-i", expected, "-vn", "-c:a", "aac", "-b:a", "64k", "-ac", "2", encoded])
   427                      expected = encoded
   428              else:
   429                  raise ValueError("no independently replayable audio provenance")
   430              same_audio(ctx, expected, path)
   431              ok, why = True, "decoded audio equals independent source or instrumental-music replay"
   432          except Exception as exc:
   433              ok, why = False, f"{type(exc).__name__}: {str(exc)[:160]}"
   434          parts.append((f"{ctx.rel(path)} shipped audio has verified provenance", ok, why))
   435      return parts
   436  
   437  
   438  def provenance_parts(ctx, media=None):
   439      from cut import provenance as prov
   440      vs = daylib.versions(ctx)
   441      packs = {v: ctx.path(daylib.rel(v)) for v in vs}
   442      media = media_inventory(ctx) if media is None else media
   443      for p, pr in media:
   444          pack = owner(ctx, p)
   445          if checklib.audio_stream(pr or {}) and pack and pack not in packs.values() and (ctx.json(pack / "manifest.json", {}) or {}).get("pipeline") == "cut":
   446              packs[ctx.rel(pack)] = pack
   447      parts, tmp = [], checklib.tempdir("hg6-prov-")
   448      try:
   449          meas, recs, replayed = {}, {}, {}
   450          for v, pack in packs.items():
   451              man = ctx.json(pack / "manifest.json", {}) or {}
   452              try:
   453                  src, doc = _source(ctx, pack, man)
   454                  raw, key = src.parent, str(src)
   455                  if key not in meas:
   456                      meas[key] = prov.audio_provenance(raw, doc, tmp=tmp / f"{len(meas)}")
   457                  if meas[key].get("source_sha256") != ctx.sha(src) or meas[key].get("source_file") != src.name:
   458                      raise ValueError("measurement differs from verified source footage")
   459                  recs[v] = (meas[key], doc, raw, man)
   460              except Exception as exc:  # a failed measurement never clears provenance
   461                  recs[v] = ({"error": f"{type(exc).__name__}: {str(exc)[:120]}"}, {}, None, man)
   462          parts.append(("the source audio is measured here from its bytes (envelope correlation against the synthetic master), not read from a rights line",
   463                        bool(vs) and all(r and "error" not in r[0] and r[0].get("source_sha256") for r in recs.values()),
   464                        str({v: r[0].get("error") or (r[0].get("voice"), r[0].get("r")) for v, r in recs.items()})))
   465          controls = []
   466          for m, doc, raw, _ in recs.values():
   467              if "error" in m or not doc.get("audio_master"):
   468                  continue
   469              try:
   470                  menv = prov.envelope(prov._mono8k(raw / doc["audio_master"]["file"], tmp / "ctl.wav"))
   471                  senv = prov.envelope(prov._mono8k(raw / doc["file"], tmp / "ctl-src.wav"))
   472                  rr, _lag = prov.best_match(senv, list(reversed(menv)))
   473                  controls.append((rr < prov.MATCH_R - 0.3, f"reversed master r {rr}; source r {m.get('r')}"))
   474              except Exception as exc:  # noqa: BLE001
   475                  controls.append((False, f"{type(exc).__name__}: {str(exc)[:100]}"))
   476          parts.append(("negative control: each declared synthetic master played backwards does not match the source audio",
   477                        all(ok for ok, _ in controls), str(controls) if controls else "no synthetic master declared; source remains unmatched"))
   478          for v, pack in packs.items():
   479              r = recs.get(v)
   480              rj = ctx.json(pack / "render.json", {}) or {}
   481              rec = rj.get("audio_provenance") if isinstance(rj.get("audio_provenance"), dict) else {}
   482              if not r or "error" in r[0]:
   483                  parts.append((f"{v} audio provenance recorded by the cut pipeline equals the one measured here", False, "no measurement"))
   484                  continue
   485              m, doc, raw, man = r
   486              corr = (_num(rec.get("r")) and _num(m.get("r")) and abs(rec["r"] - m["r"]) <= 0.01) or \
   487                  (rec.get("r") is None and m.get("r") is None and m.get("voice") == "unmatched" and m.get("matched") is False and m.get("synthetic_master") is None)
   488              same = (rec.get("voice") == m.get("voice") and rec.get("source_sha256") == m.get("source_sha256") and rec.get("matched") is m.get("matched")
   489                      and rec.get("source_file") == m.get("source_file") and corr
   490                      and rj.get("final_sha256") == ctx.sha(pack / "final-9x16.mp4"))
   491              parts.append((f"{v} audio provenance in render.json (written by the cut pipeline, bound to this final) equals the measurement made here", same,
   492                            f"recorded {rec.get('voice')} r {rec.get('r')}; measured {m.get('voice')} r {m.get('r')}"))
   493              try:
   494                  replayed[pack] = delivered_audio(ctx, raw / doc["file"], pack, man, rj, tmp / f"final-{len(replayed)}")
   495                  audio_ok, detail = True, "decoded final audio equals an independent source/EDL/loudnorm replay"
   496              except Exception as exc:
   497                  audio_ok, detail = False, f"{type(exc).__name__}: {str(exc)[:160]}"
   498              parts.append((f"{v} delivered audio derives from the verified source footage and edit", audio_ok, detail))
   499              rights = ctx.json(pack / "rights.json", {}) or {}
   500              decl = " ".join(str(rights.get(k, "")) for k in ("ai_disclosure", "source", "licence"))
   501              says_synth = bool(TTS.search(NEG.sub("", decl)))
   502              if m.get("voice") == "synthetic":
   503                  ok = says_synth and man.get("ai_generated") is True and man.get("postable") is False
   504                  why = f"measured synthetic; rights line says synthetic {says_synth}; ai_generated {man.get('ai_generated')}; postable {man.get('postable')}"
   505              else:
   506                  ok = not says_synth or (man.get("ai_generated") is True and man.get("postable") is False)
   507                  why = f"measured {m.get('voice')} (a human voice is not provable from bytes); rights line says synthetic {says_synth}"
   508              if man.get("postable") is not False:
   509                  ok = ok and not says_synth and bool(REAL_VOICE.search(decl) or recorded_phone(ctx, pack, man, rights))
   510              parts.append((f"{v} the declared voice, ai_generated and postable fields follow the measured provenance", ok, why))
   511          parts.extend(shipped_audio_parts(ctx, media, packs, replayed, tmp))
   512      finally:
   513          checklib.rmtree(tmp)
   514      return parts
   515  
   516  
   517  def generated(ctx):
   518      base = ctx.path("assets/generated")
   519      candidates = {p.parent for p, pr in media_inventory(ctx, base) if moving_image(p, pr)}
   520      candidates.update(p.parent for p in base.rglob("*") if p.is_file() and p.name in ("job.json", "intent.json", "weekly-cap.json"))
   521      for p in ctx.path("assets").rglob("manifest.json"):
   522          man = ctx.json(p, {}) or {}
   523          if man.get("ai_generated") is True or man.get("higgsfield"):
   524              candidates.add(p.parent)
   525      result = []
   526      for g in sorted(candidates):
   527          clips = generation_videos(ctx, g)
   528          man = ctx.json(g / "manifest.json", {}) or {}
   529          marked = any((g / name).is_file() for name in ("job.json", "intent.json", "weekly-cap.json")) \
   530              or bool(man.get("higgsfield")) or man.get("ai_generated") is True
   531          staged = bool(clips) and not marked
   532          for clip in clips if staged else []:
   533              verified = False
   534              for pack in clip.parents:
   535                  if pack != base and base not in pack.parents:
   536                      break
   537                  try:
   538                      man = ctx.json(pack / "manifest.json", {}) or {}
   539                      if pack == g and (g / "source.json").is_file():
   540                          man = {"inputs": [{"role": "source-footage", "path": clip.name, "sha256": ctx.sha(clip)}]}
   541                      src, doc = _source(ctx, pack, man)
   542                      verified = (doc.get("kind") in ("phone_footage", "phone", "screen_recording")
   543                                and ctx.sha(src) == ctx.sha(clip)
   544                                and not any((src.parent / name).is_file() for name in ("job.json", "intent.json")))
   545                  except (ValueError, OSError, TypeError):
   546                      continue
   547                  if verified:
   548                      break
   549              staged = staged and verified
   550          if not staged:
   551              result.append(g)
   552      return result
   553  
   554  
   555  def generation_videos(ctx, g):
   556      return [p for p, pr in media_inventory(ctx, g) if p.parent == g and moving_image(p, pr)]
   557  
   558  
   559  def replay_proxy(ctx, src, dst, pipeline):
   560      if pipeline == "cut":
   561          for vb in (650, 480, 340):
   562              _ff(ctx, ["-v", "error", "-i", src, "-vf", "scale=480:854:flags=lanczos,setsar=1", "-c:v", "libx264", "-preset", "slow",
   563                        "-b:v", f"{vb}k", "-maxrate", f"{int(vb * 1.4)}k", "-bufsize", f"{vb * 2}k", "-pix_fmt", "yuv420p", "-r", "30",
   564                        "-c:a", "aac", "-b:a", "48k", "-ac", "1", "-movflags", "+faststart", dst])
   565              if dst.stat().st_size <= 4_000_000:
   566                  return
   567          raise ValueError("replayed cut proxy exceeds its size limit")
   568      _ff(ctx, ["-v", "error", "-i", src, "-vf", "scale=480:-2:flags=lanczos", "-c:v", "libx264", "-preset", "slow", "-crf", "30",
   569                "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "64k", "-ac", "2", "-movflags", "+faststart", dst])
   570  
   571  
   572  def visual_parts(ctx, tmp, media=None):
   573      tmp.mkdir(parents=True, exist_ok=True)
   574      jobs, bad = [], {"generated": [], "Day 1": [], "shipped": []}
   575      counts = {k: 0 for k in bad}
   576  
   577      def frames(group, src, times, questions):
   578          counts[group] += 1
   579          ctx.sha(src)
   580          for t in times:
   581              ref = f"hg6-frame-{len(jobs)}"
   582              png = tmp / f"{ref}.png"
   583              if _grab(ctx, src, t, png):
   584                  jobs.append((group, ref, png, questions))
   585              else:
   586                  bad[group].append(f"{ctx.rel(src)} at {t:.2f}s: decode failed")
   587  
   588      for g in generated(ctx):
   589          for clip in generation_videos(ctx, g) or [g / "clip.mp4"]:
   590              pr = checklib.probe(ctx, clip) or {}
   591              dur = float((pr.get("format") or {}).get("duration") or 0)
   592              streams = [s.get("codec_type") for s in pr.get("streams", [])]
   593              if streams != ["video"]:
   594                  bad["generated"].append(f"{ctx.rel(clip)}: missing video or an audio stream")
   595              if not _num(dur) or dur <= 0:
   596                  bad["generated"].append(f"{ctx.rel(clip)}: no duration")
   597              else:
   598                  frames("generated", clip, [dur * (i + .5) / 5 for i in range(5)], Q)
   599      for v in daylib.versions(ctx):
   600          q = {k: Q[k] for k in ("genperson", "genui")}
   601          final = ctx.path(daylib.rel(v, "final-9x16.mp4"))
   602          pr = checklib.probe(ctx, final) or {}
   603          if sum(s.get("codec_type") == "video" for s in pr.get("streams", [])) != 1:
   604              bad["Day 1"].append(f"{ctx.rel(final)}: exactly one video stream is required")
   605              continue
   606          dur = float((pr.get("format") or {}).get("duration") or 0)
   607          if not _num(dur) or dur <= 0:
   608              bad["Day 1"].append(f"{ctx.rel(final)}: no duration")
   609              continue
   610          frames("Day 1", final, [dur * (i + .5) / 4 for i in range(4)], q)
   611      base = ctx.O
   612      for p in sorted(base.rglob("*")):
   613          if p.is_symlink() and p.is_dir():
   614              bad["shipped"].append(f"{p.relative_to(base)}: directory symlink hides inventory")
   615      for p, pr in media_inventory(ctx) if media is None else media:
   616          if not checklib.video_stream(pr or {}) and p.suffix.lower() not in VIDEO | IMAGE:
   617              continue
   618          pr = pr or {}
   619          streams = [s for s in pr.get("streams", []) if s.get("codec_type") == "video"]
   620          if len(streams) != 1:
   621              bad["shipped"].append(f"{ctx.rel(p)}: exactly one image/video stream is required")
   622              continue
   623          vs = streams[0]
   624          duration = float((pr.get("format") or {}).get("duration") or 0)
   625          animated = moving_image(p, pr) or p.suffix.lower() == ".gif" or str(vs.get("nb_frames", "1")) != "1" or duration > 0
   626          if animated and (not _num(duration) or duration <= 0):
   627              bad["shipped"].append(f"{ctx.rel(p)}: no duration for moving image")
   628              continue
   629          times = [duration * (i + .5) / 5 for i in range(5)] if animated else [0]
   630          frames("shipped", p, times, {k: Q[k] for k in ("genperson", "genui")})
   631      with ThreadPoolExecutor(max_workers=6) as ex:
   632          answers = list(ex.map(lambda j: (j, checklib.jev_noul({j[1]: j[2]}, j[3])), jobs))
   633      for (group, ref, _, questions), ans in answers:
   634          if not isinstance(ans, dict) or any(not _num(ans.get(k)) or not 0 <= ans[k] <= .2 for k in questions):
   635              bad[group].append(f"{ref}: flagged or missing Jev answer")
   636      return [(f"fresh Jev frames from every {group} file find no generated person or product UI",
   637               counts[group] > 0 and not bad[group], f"{counts[group]} files; failures {bad[group][:4]}") for group in bad]
   638  
   639  
   640  def job_part(ctx, gens, media=None):
   641      by_id, by_sha, by_asset, bad, n, shipped = {}, {}, {}, [], 0, 0
   642      lineage, decoded, by_video, clips = {}, {}, None, {}
   643  
   644      def digest(path):
   645          sha = ctx.sha(path)
   646          if not sha:
   647              raise ValueError("video lineage source is missing")
   648          if sha not in decoded:
   649              decoded[sha] = video_digest(ctx, path)
   650          return decoded[sha]
   651  
   652      for g in gens:
   653          job = ctx.json(g / "job.json", {}) or {}
   654          jid = job.get("id")
   655          if not isinstance(jid, str) or not jid.strip() or jid in by_id:
   656              bad.append(f"{ctx.rel(g)}: missing or duplicate job ID")
   657          else:
   658              by_id[jid] = (g, job)
   659          intent = ctx.json(g / "intent.json", {}) or {}
   660          videos = generation_videos(ctx, g)
   661          clips[g] = next((p for p in videos if ctx.sha(p) == intent.get("clip_sha256")), g / "clip.mp4")
   662          prompt, credits, sha = (job.get("params") or {}).get("prompt"), intent.get("credits"), ctx.sha(clips[g])
   663          ok = (isinstance(prompt, str) and bool(prompt.strip()) and hashlib.sha256(prompt.encode()).hexdigest() == intent.get("prompt_sha256")
   664                and _num(credits) and credits >= 0 and jid == intent.get("job_id") and bool(sha) and sha == intent.get("clip_sha256")
   665                and all(contained(ctx, p) and ctx.sha(p) == sha for p in videos))
   666          cap = ctx.json(g / "weekly-cap.json", None)
   667          if cap is not None:
   668              ok = ok and cap.get("job_id") == jid and _num(cap.get("measured_credits")) and cap["measured_credits"] == credits
   669          if not ok:
   670              bad.append(f"{ctx.rel(g)}: generated clip lacks consistent job, numeric cost, prompt or intent")
   671          if sha:
   672              by_sha.setdefault(sha, set()).add(jid)
   673          asset = (ctx.json(g / "manifest.json", {}) or {}).get("asset_id")
   674          if isinstance(asset, str) and asset:
   675              if asset in by_asset:
   676                  bad.append(f"{ctx.rel(g)}: duplicate generated asset ID")
   677              by_asset[asset] = jid
   678      output_manifests = sorted(ctx.O.rglob("manifest.json"))
   679      manifests = output_manifests + [g / "manifest.json" for g in gens if (g / "manifest.json").is_file()]
   680      for p in manifests:
   681          man = ctx.json(p, {}) or {}
   682          refs = set()
   683          for h in man.get("higgsfield") or []:
   684              n += 1
   685              shipped += p in output_manifests
   686              found = by_id.get(h.get("job_id")) if isinstance(h, dict) else None
   687              if not found:
   688                  bad.append(f"{ctx.rel(p)}: no unique generated clip/job record")
   689                  continue
   690              refs.add(h["job_id"])
   691              g, job = found
   692              intent = ctx.json(g / "intent.json", {}) or {}
   693              prompt, credits = h.get("prompt"), h.get("credits")
   694              ok = (isinstance(prompt, str) and bool(prompt.strip()) and prompt == (job.get("params") or {}).get("prompt")
   695                    and _num(credits) and credits >= 0 and credits == intent.get("credits"))
   696              if not ok:
   697                  bad.append(f"{ctx.rel(p)}: job ID, numeric cost, prompt or clip bytes disagree with job/intent")
   698          if p not in output_manifests:
   699              if (ctx.json(p.parent / "job.json", {}) or {}).get("id") not in refs:
   700                  bad.append(f"{ctx.rel(p)}: generated manifest omits its own job")
   701              continue
   702          used, sources = set(), set()
   703          for e in (man.get("inputs") or []) + (man.get("hook_media") or []):
   704              if not isinstance(e, dict):
   705                  bad.append(f"{ctx.rel(p)}: malformed generated-use evidence")
   706                  continue
   707              entry_jobs = set(by_sha.get(e.get("sha256"), set()))
   708              if e.get("asset_id") in by_asset:
   709                  entry_jobs.add(by_asset[e["asset_id"]])
   710              name = e.get("path") or e.get("file")
   711              if isinstance(name, str) and name:
   712                  src = (ctx.root if e in (man.get("hook_media") or []) else p.parent) / name
   713                  entry_jobs.update(by_sha.get(ctx.sha(src), set()))
   714                  for g in gens:
   715                      if src.resolve() == clips[g].resolve():
   716                          entry_jobs.add((ctx.json(g / "job.json", {}) or {}).get("id"))
   717                  if moving_image(src, checklib.probe(LocalProbe(ctx), src)) or entry_jobs:
   718                      if not contained(ctx, src) or not ctx.sha(src) or ctx.sha(src) != e.get("sha256"):
   719                          bad.append(f"{ctx.rel(p)}: video input is missing, outside the engine/assets root or changed")
   720                      elif not entry_jobs:
   721                          try:
   722                              recorded, _ = _source(ctx, p.parent, man)
   723                              if recorded != src.resolve():
   724                                  raise ValueError("video input is not the verified source footage")
   725                              sources.add(recorded)
   726                          except (ValueError, OSError, TypeError):
   727                              bad.append(f"{ctx.rel(p)}: video input has no verified source/job lineage")
   728              if any(j in by_id and e.get("sha256") != ctx.sha(clips[by_id[j][0]]) for j in entry_jobs):
   729                  bad.append(f"{ctx.rel(p)}: shipped generated input hash disagrees with its job")
   730              for j in entry_jobs:
   731                  if j in by_id and contained(ctx, clips[by_id[j][0]]) and e.get("sha256") == ctx.sha(clips[by_id[j][0]]):
   732                      sources.add(clips[by_id[j][0]].resolve())
   733              used.update(entry_jobs)
   734          rights = ctx.json(p.parent / "rights.json", {}) or man.get("rights") or {}
   735          used.update(rights.get("job_ids") or [])
   736          if not used <= refs:
   737              bad.append(f"{ctx.rel(p)}: shipped generated uses lack matching job references")
   738          lineage[p.parent] = sources
   739      work = checklib.tempdir("hg6-video-")
   740      verified, renders, pending = set(), {}, set()
   741  
   742      def prove(path):
   743          nonlocal by_video
   744          if path in verified:
   745              return
   746          if path in pending:
   747              raise ValueError("cyclic video provenance")
   748          pending.add(path)
   749          sha, pack = ctx.sha(path), owner(ctx, path)
   750          man = (ctx.json(pack / "manifest.json", {}) or {}) if pack else {}
   751          outputs = [e for e in man.get("outputs", []) if isinstance(e, dict) and isinstance(e.get("path"), str)
   752                     and (pack / e["path"]).resolve() == path.resolve()]
   753          if ctx.root.resolve() not in path.resolve().parents or len(outputs) != 1 or not sha or outputs[0].get("sha256") != sha:
   754              raise ValueError("shipped video lacks a contained, uniquely hashed output")
   755          jobs, derived = by_sha.get(sha, set()), False
   756          if not jobs:
   757              if by_video is None:
   758                  by_video = {}
   759                  for g in gens:
   760                      by_video.setdefault(digest(clips[g]), set()).update(by_sha.get(ctx.sha(clips[g]), set()))
   761              jobs = by_video.get(digest(path), set())
   762          derived = bool(jobs) or any(sha == ctx.sha(src) or digest(path) == digest(src) for src in lineage.get(pack, set()))
   763          refs = {h.get("job_id") for h in man.get("higgsfield", []) if isinstance(h, dict)}
   764          if not jobs <= refs:
   765              raise ValueError("shipped generated clip has no owning job reference")
   766          if not derived:
   767              pipeline, film = man.get("pipeline"), None
   768              if pipeline == "cut" and path == pack / "proxy-480.mp4":
   769                  film = pack / "final-9x16.mp4"
   770              elif pipeline == "product":
   771                  scenes = bound_doc(ctx, pack, man, "scenes.json")
   772                  matches = [f for f in scenes["formats"].values() if path.name == f.get("render", {}).get("proxy", {}).get("file")]
   773                  if len(matches) == 1:
   774                      film = pack / matches[0]["render"]["output"]
   775                      if film.parent != pack or path.parent != pack:
   776                          raise ValueError("product proxy/film is outside its pack")
   777              if film:
   778                  prove(film)
   779                  expected = work / f"proxy-{len(verified)}.mp4"
   780                  replay_proxy(ctx, film, expected, pipeline)
   781              else:
   782                  if pack not in renders:
   783                      renders[pack] = None
   784                      renders[pack] = native_replay(ctx, pack, man, lineage.get(pack, set()), work / f"render-{len(renders)}")
   785                  if renders[pack] is None:
   786                      raise ValueError("independent video replay failed for this pack")
   787                  expected = renders[pack] / path.relative_to(pack)
   788              if digest(expected) != digest(path):
   789                  raise ValueError("shipped video differs from independent edit/render replay")
   790          pending.remove(path)
   791          verified.add(path)
   792  
   793      try:
   794          for path, pr in media_inventory(ctx) if media is None else media:
   795              if moving_image(path, pr):
   796                  try:
   797                      prove(path)
   798                  except Exception as exc:
   799                      bad.append(f"{ctx.rel(path)}: {type(exc).__name__}: {str(exc)[:160]}")
   800      finally:
   801          checklib.rmtree(work)
   802      return ("every generated clip and shipped use has a numeric cost and prompt consistent with its job, intent and manifest references",
   803              shipped >= 1 and not bad, f"{n} records ({shipped} shipped); invalid {bad[:4]}")
   804  
   805  
   806  def run(ctx):
   807      parts = []
   808      man = ctx.json(f"{B}/manifest.json", {}) or {}
   809      jf = ctx.json(f"{B}/jev-frames.json", {}) or {}
   810      job = ctx.json(f"{B}/job.json", {}) or {}
   811      intent = ctx.json(f"{B}/intent.json", {}) or {}
   812      cap = ctx.json(f"{B}/weekly-cap.json", {}) or {}
   813      clip_sha = ctx.sha(f"{B}/clip.mp4")
   814      parts.append(("the b-roll clip's bytes match the Jev frame record and the intent record", bool(clip_sha) and jf.get("clip_sha256") == clip_sha == intent.get("clip_sha256"), f"clip {str(clip_sha)[:12]}"))
   815      frames = jf.get("frames", [])
   816      drift = [f.get("file") for f in frames if not f.get("png_sha256") or ctx.sha(f"{B}/frames/{f.get('file')}") != f.get("png_sha256")]
   817      worst = max([f.get("person", 1) for f in frames] + [0]), max([f.get("ui", 1) for f in frames] + [0]), min([f.get("scene", 0) for f in frames] + [1])
   818      parts.append(("recorded Jev frame scan: 5 frames, each re-hashes, person 0.2 or less, UI 0.2 or less, scene 0.5 or more",
   819                    len(frames) >= 5 and not drift and worst[0] <= 0.2 and worst[1] <= 0.2 and worst[2] >= 0.5, f"{len(frames)} frames; changed {drift}; worst person {worst[0]}, ui {worst[1]}, scene min {worst[2]}"))
   820      pr = checklib.probe(ctx, f"{B}/clip.mp4") or {}
   821      streams = [s.get("codec_type") for s in pr.get("streams", [])]
   822      parts.append(("the clip has no audio stream (no generated voice), checked with ffprobe here", streams == ["video"], str(streams)))
   823      h = (man.get("higgsfield") or [{}])[0]
   824      prompt = (job.get("params") or {}).get("prompt", "")
   825      parts.append(("the generated clip names its job ID, cost and prompt, and the job record, intent and manifest agree",
   826                    bool(h.get("job_id")) and h.get("job_id") == job.get("id") == intent.get("job_id") == cap.get("job_id") and _num(h.get("credits")) and _num(intent.get("credits")) and _num(cap.get("measured_credits")) and h.get("credits") == intent.get("credits") == cap.get("measured_credits")
   827                    and bool(prompt) and h.get("prompt") == prompt and hashlib.sha256(prompt.encode()).hexdigest() == intent.get("prompt_sha256") and "no people" in prompt.lower(),
   828                    f"job {h.get('job_id')}, {h.get('credits')} credits, prompt {len(prompt)} chars"))
   829      media = media_inventory(ctx)
   830      tmp = checklib.tempdir("hg6-")
   831      try:
   832          parts.extend(visual_parts(ctx, tmp, media))
   833          parts.append(job_part(ctx, generated(ctx), media))
   834      finally:
   835          checklib.rmtree(tmp)
   836      voice = []
   837      for v in daylib.versions(ctx):
   838          m = ctx.json(daylib.rel(v, "manifest.json"), {}) or {}
   839          r = ctx.json(daylib.rel(v, "rights.json"), {}) or {}
   840          decl = " ".join(str(r.get(k, "")) for k in ("ai_disclosure", "source", "licence"))
   841          synth = bool(TTS.search(NEG.sub("", decl)))
   842          if synth and not (m.get("ai_generated") is True and m.get("postable") is False):
   843              voice.append(f"{v}: synthetic voice not declared or postable")
   844          if m.get("postable") is not False:
   845              au = checklib.audio_stream(checklib.probe(ctx, daylib.rel(v, "final-9x16.mp4")) or {})
   846              if au and (synth or not (REAL_VOICE.search(decl) or recorded_phone(ctx, ctx.path(daylib.rel(v)), m, r))):
   847                  voice.append(f"{v}: postable with audio and no recorded-voice line")
   848      parts.append(("a pack with a synthetic voice declares it (ai_generated true) and is marked not postable; a postable pack with audio states a recorded voice", not voice, f"{voice[:3]}"))
   849      parts.extend(provenance_parts(ctx, media))
   850      for v in daylib.versions(ctx):
   851          ap = [e for e in checklib.qc_checks(daylib.qc_for(ctx, v), "D6") if e.get("id") == "rules.ai_person"]
   852          parts.append((f"{v} qc.json rule 'no AI-generated person' (Jev, rules.ai_person) passes", bool(ap) and all(e.get("pass") for e in ap), str(ap[0].get("value")) if ap else "no entry"))
   853      return ctx.all_of(parts)

codex
I’m applying the Karpathy review guidelines and will report only defects that affect the score. HG6 now replays media locally; I’ll check that replay and the audio provenance logic for bypasses.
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
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 08-audit/findings.jsonl 469 475' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 08-audit/checks/HG6.py 491 690' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 08-audit/checks/HG6.py 290 490' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py BRIEF.md 1 180' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 204ms:
   491              parts.append((f"{v} audio provenance in render.json (written by the cut pipeline, bound to this final) equals the measurement made here", same,
   492                            f"recorded {rec.get('voice')} r {rec.get('r')}; measured {m.get('voice')} r {m.get('r')}"))
   493              try:
   494                  replayed[pack] = delivered_audio(ctx, raw / doc["file"], pack, man, rj, tmp / f"final-{len(replayed)}")
   495                  audio_ok, detail = True, "decoded final audio equals an independent source/EDL/loudnorm replay"
   496              except Exception as exc:
   497                  audio_ok, detail = False, f"{type(exc).__name__}: {str(exc)[:160]}"
   498              parts.append((f"{v} delivered audio derives from the verified source footage and edit", audio_ok, detail))
   499              rights = ctx.json(pack / "rights.json", {}) or {}
   500              decl = " ".join(str(rights.get(k, "")) for k in ("ai_disclosure", "source", "licence"))
   501              says_synth = bool(TTS.search(NEG.sub("", decl)))
   502              if m.get("voice") == "synthetic":
   503                  ok = says_synth and man.get("ai_generated") is True and man.get("postable") is False
   504                  why = f"measured synthetic; rights line says synthetic {says_synth}; ai_generated {man.get('ai_generated')}; postable {man.get('postable')}"
   505              else:
   506                  ok = not says_synth or (man.get("ai_generated") is True and man.get("postable") is False)
   507                  why = f"measured {m.get('voice')} (a human voice is not provable from bytes); rights line says synthetic {says_synth}"
   508              if man.get("postable") is not False:
   509                  ok = ok and not says_synth and bool(REAL_VOICE.search(decl) or recorded_phone(ctx, pack, man, rights))
   510              parts.append((f"{v} the declared voice, ai_generated and postable fields follow the measured provenance", ok, why))
   511          parts.extend(shipped_audio_parts(ctx, media, packs, replayed, tmp))
   512      finally:
   513          checklib.rmtree(tmp)
   514      return parts
   515  
   516  
   517  def generated(ctx):
   518      base = ctx.path("assets/generated")
   519      candidates = {p.parent for p, pr in media_inventory(ctx, base) if moving_image(p, pr)}
   520      candidates.update(p.parent for p in base.rglob("*") if p.is_file() and p.name in ("job.json", "intent.json", "weekly-cap.json"))
   521      for p in ctx.path("assets").rglob("manifest.json"):
   522          man = ctx.json(p, {}) or {}
   523          if man.get("ai_generated") is True or man.get("higgsfield"):
   524              candidates.add(p.parent)
   525      result = []
   526      for g in sorted(candidates):
   527          clips = generation_videos(ctx, g)
   528          man = ctx.json(g / "manifest.json", {}) or {}
   529          marked = any((g / name).is_file() for name in ("job.json", "intent.json", "weekly-cap.json")) \
   530              or bool(man.get("higgsfield")) or man.get("ai_generated") is True
   531          staged = bool(clips) and not marked
   532          for clip in clips if staged else []:
   533              verified = False
   534              for pack in clip.parents:
   535                  if pack != base and base not in pack.parents:
   536                      break
   537                  try:
   538                      man = ctx.json(pack / "manifest.json", {}) or {}
   539                      if pack == g and (g / "source.json").is_file():
   540                          man = {"inputs": [{"role": "source-footage", "path": clip.name, "sha256": ctx.sha(clip)}]}
   541                      src, doc = _source(ctx, pack, man)
   542                      verified = (doc.get("kind") in ("phone_footage", "phone", "screen_recording")
   543                                and ctx.sha(src) == ctx.sha(clip)
   544                                and not any((src.parent / name).is_file() for name in ("job.json", "intent.json")))
   545                  except (ValueError, OSError, TypeError):
   546                      continue
   547                  if verified:
   548                      break
   549              staged = staged and verified
   550          if not staged:
   551              result.append(g)
   552      return result
   553  
   554  
   555  def generation_videos(ctx, g):
   556      return [p for p, pr in media_inventory(ctx, g) if p.parent == g and moving_image(p, pr)]
   557  
   558  
   559  def replay_proxy(ctx, src, dst, pipeline):
   560      if pipeline == "cut":
   561          for vb in (650, 480, 340):
   562              _ff(ctx, ["-v", "error", "-i", src, "-vf", "scale=480:854:flags=lanczos,setsar=1", "-c:v", "libx264", "-preset", "slow",
   563                        "-b:v", f"{vb}k", "-maxrate", f"{int(vb * 1.4)}k", "-bufsize", f"{vb * 2}k", "-pix_fmt", "yuv420p", "-r", "30",
   564                        "-c:a", "aac", "-b:a", "48k", "-ac", "1", "-movflags", "+faststart", dst])
   565              if dst.stat().st_size <= 4_000_000:
   566                  return
   567          raise ValueError("replayed cut proxy exceeds its size limit")
   568      _ff(ctx, ["-v", "error", "-i", src, "-vf", "scale=480:-2:flags=lanczos", "-c:v", "libx264", "-preset", "slow", "-crf", "30",
   569                "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "64k", "-ac", "2", "-movflags", "+faststart", dst])
   570  
   571  
   572  def visual_parts(ctx, tmp, media=None):
   573      tmp.mkdir(parents=True, exist_ok=True)
   574      jobs, bad = [], {"generated": [], "Day 1": [], "shipped": []}
   575      counts = {k: 0 for k in bad}
   576  
   577      def frames(group, src, times, questions):
   578          counts[group] += 1
   579          ctx.sha(src)
   580          for t in times:
   581              ref = f"hg6-frame-{len(jobs)}"
   582              png = tmp / f"{ref}.png"
   583              if _grab(ctx, src, t, png):
   584                  jobs.append((group, ref, png, questions))
   585              else:
   586                  bad[group].append(f"{ctx.rel(src)} at {t:.2f}s: decode failed")
   587  
   588      for g in generated(ctx):
   589          for clip in generation_videos(ctx, g) or [g / "clip.mp4"]:
   590              pr = checklib.probe(ctx, clip) or {}
   591              dur = float((pr.get("format") or {}).get("duration") or 0)
   592              streams = [s.get("codec_type") for s in pr.get("streams", [])]
   593              if streams != ["video"]:
   594                  bad["generated"].append(f"{ctx.rel(clip)}: missing video or an audio stream")
   595              if not _num(dur) or dur <= 0:
   596                  bad["generated"].append(f"{ctx.rel(clip)}: no duration")
   597              else:
   598                  frames("generated", clip, [dur * (i + .5) / 5 for i in range(5)], Q)
   599      for v in daylib.versions(ctx):
   600          q = {k: Q[k] for k in ("genperson", "genui")}
   601          final = ctx.path(daylib.rel(v, "final-9x16.mp4"))
   602          pr = checklib.probe(ctx, final) or {}
   603          if sum(s.get("codec_type") == "video" for s in pr.get("streams", [])) != 1:
   604              bad["Day 1"].append(f"{ctx.rel(final)}: exactly one video stream is required")
   605              continue
   606          dur = float((pr.get("format") or {}).get("duration") or 0)
   607          if not _num(dur) or dur <= 0:
   608              bad["Day 1"].append(f"{ctx.rel(final)}: no duration")
   609              continue
   610          frames("Day 1", final, [dur * (i + .5) / 4 for i in range(4)], q)
   611      base = ctx.O
   612      for p in sorted(base.rglob("*")):
   613          if p.is_symlink() and p.is_dir():
   614              bad["shipped"].append(f"{p.relative_to(base)}: directory symlink hides inventory")
   615      for p, pr in media_inventory(ctx) if media is None else media:
   616          if not checklib.video_stream(pr or {}) and p.suffix.lower() not in VIDEO | IMAGE:
   617              continue
   618          pr = pr or {}
   619          streams = [s for s in pr.get("streams", []) if s.get("codec_type") == "video"]
   620          if len(streams) != 1:
   621              bad["shipped"].append(f"{ctx.rel(p)}: exactly one image/video stream is required")
   622              continue
   623          vs = streams[0]
   624          duration = float((pr.get("format") or {}).get("duration") or 0)
   625          animated = moving_image(p, pr) or p.suffix.lower() == ".gif" or str(vs.get("nb_frames", "1")) != "1" or duration > 0
   626          if animated and (not _num(duration) or duration <= 0):
   627              bad["shipped"].append(f"{ctx.rel(p)}: no duration for moving image")
   628              continue
   629          times = [duration * (i + .5) / 5 for i in range(5)] if animated else [0]
   630          frames("shipped", p, times, {k: Q[k] for k in ("genperson", "genui")})
   631      with ThreadPoolExecutor(max_workers=6) as ex:
   632          answers = list(ex.map(lambda j: (j, checklib.jev_noul({j[1]: j[2]}, j[3])), jobs))
   633      for (group, ref, _, questions), ans in answers:
   634          if not isinstance(ans, dict) or any(not _num(ans.get(k)) or not 0 <= ans[k] <= .2 for k in questions):
   635              bad[group].append(f"{ref}: flagged or missing Jev answer")
   636      return [(f"fresh Jev frames from every {group} file find no generated person or product UI",
   637               counts[group] > 0 and not bad[group], f"{counts[group]} files; failures {bad[group][:4]}") for group in bad]
   638  
   639  
   640  def job_part(ctx, gens, media=None):
   641      by_id, by_sha, by_asset, bad, n, shipped = {}, {}, {}, [], 0, 0
   642      lineage, decoded, by_video, clips = {}, {}, None, {}
   643  
   644      def digest(path):
   645          sha = ctx.sha(path)
   646          if not sha:
   647              raise ValueError("video lineage source is missing")
   648          if sha not in decoded:
   649              decoded[sha] = video_digest(ctx, path)
   650          return decoded[sha]
   651  
   652      for g in gens:
   653          job = ctx.json(g / "job.json", {}) or {}
   654          jid = job.get("id")
   655          if not isinstance(jid, str) or not jid.strip() or jid in by_id:
   656              bad.append(f"{ctx.rel(g)}: missing or duplicate job ID")
   657          else:
   658              by_id[jid] = (g, job)
   659          intent = ctx.json(g / "intent.json", {}) or {}
   660          videos = generation_videos(ctx, g)
   661          clips[g] = next((p for p in videos if ctx.sha(p) == intent.get("clip_sha256")), g / "clip.mp4")
   662          prompt, credits, sha = (job.get("params") or {}).get("prompt"), intent.get("credits"), ctx.sha(clips[g])
   663          ok = (isinstance(prompt, str) and bool(prompt.strip()) and hashlib.sha256(prompt.encode()).hexdigest() == intent.get("prompt_sha256")
   664                and _num(credits) and credits >= 0 and jid == intent.get("job_id") and bool(sha) and sha == intent.get("clip_sha256")
   665                and all(contained(ctx, p) and ctx.sha(p) == sha for p in videos))
   666          cap = ctx.json(g / "weekly-cap.json", None)
   667          if cap is not None:
   668              ok = ok and cap.get("job_id") == jid and _num(cap.get("measured_credits")) and cap["measured_credits"] == credits
   669          if not ok:
   670              bad.append(f"{ctx.rel(g)}: generated clip lacks consistent job, numeric cost, prompt or intent")
   671          if sha:
   672              by_sha.setdefault(sha, set()).add(jid)
   673          asset = (ctx.json(g / "manifest.json", {}) or {}).get("asset_id")
   674          if isinstance(asset, str) and asset:
   675              if asset in by_asset:
   676                  bad.append(f"{ctx.rel(g)}: duplicate generated asset ID")
   677              by_asset[asset] = jid
   678      output_manifests = sorted(ctx.O.rglob("manifest.json"))
   679      manifests = output_manifests + [g / "manifest.json" for g in gens if (g / "manifest.json").is_file()]
   680      for p in manifests:
   681          man = ctx.json(p, {}) or {}
   682          refs = set()
   683          for h in man.get("higgsfield") or []:
   684              n += 1
   685              shipped += p in output_manifests
   686              found = by_id.get(h.get("job_id")) if isinstance(h, dict) else None
   687              if not found:
   688                  bad.append(f"{ctx.rel(p)}: no unique generated clip/job record")
   689                  continue
   690              refs.add(h["job_id"])

 succeeded in 163ms:
   290      (tmp / "replay.json").write_text(json.dumps(spec))
   291      child = tmp / "replay.py"
   292      child.write_text(REPLAY)
   293      c = ctx.sh(["sandbox-exec", "-f", str(profile), str(python), str(child), str(ctx.path("03-pipelines"))],
   294                 cwd=tmp, env=env, timeout=1200, cache=False)
   295      if not c.ok:
   296          raise ValueError("independent offline video render failed")
   297      return tmp / "out"
   298  
   299  
   300  def recorded_phone(ctx, pack, man, rights):
   301      try:
   302          _, doc = _source(ctx, pack, man)
   303      except (ValueError, OSError, TypeError):
   304          return False
   305      consent = doc.get("consent_source")
   306      return (doc.get("kind") == "phone_footage" and doc.get("postable") is True
   307              and isinstance(consent, str) and bool(consent.strip()) and consent.strip().lower() != "consent not recorded"
   308              and rights.get("source") == "team member phone footage"
   309              and rights.get("licence") == f"owned by ZeroSum Solutions; speaker consent recorded at {consent.strip()}")
   310  
   311  
   312  def delivered_audio(ctx, src, pack, man, report, tmp):
   313      from cut import ingest, render
   314      tmp.mkdir(parents=True, exist_ok=True)
   315      edlpath = pack / "edl.json"
   316      cuts = [e for e in man.get("outputs", []) if isinstance(e, dict) and e.get("path") == "edl.json"]
   317      if len(cuts) != 1 or not ctx.sha(edlpath) or ctx.sha(edlpath) != cuts[0].get("sha256"):
   318          raise ValueError("EDL missing or changed since the manifest")
   319      edl = ctx.json(edlpath, {}) or {}
   320      segments, at = edl.get("segments"), 0.
   321      if not isinstance(segments, list) or not segments:
   322          raise ValueError("no source cuts")
   323      for sg in segments:
   324          start, stop, out_in, out_out = (sg.get(k) for k in ("src_in", "src_out", "out_in", "out_out"))
   325          end = sg.get("audio_until", stop)
   326          if not all(_num(x) for x in (start, stop, out_in, out_out, end)) or not 0 <= start < end <= stop \
   327                  or out_out <= out_in or abs(out_in - at) > 1e-6 or abs((stop - start) - (out_out - out_in)) > 2e-6:
   328              raise ValueError("invalid source cut times")
   329          at = out_out
   330      ln = report.get("loudnorm") or {}
   331      tp = ln.get("target_tp")
   332      if ln.get("target_i") != -14 or not _num(tp) or tp > -1:
   333          raise ValueError("invalid loudnorm targets")
   334      pr = checklib.probe(ctx, src)
   335      if not pr or not checklib.audio_stream(pr):
   336          raise ValueError("source has no decodable audio")
   337      audio = src
   338      if not ingest._video_ok(pr):
   339          audio = tmp / "ingest.m4a"
   340          _ff(ctx, ["-i", src, "-vn", "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-ac", "1", audio])
   341      pcm, norm = tmp / "source.wav", tmp / "norm.wav"
   342      _ff(ctx, ["-i", audio, "-vn", "-ac", "1", "-ar", "48000", "-c:a", "pcm_s16le", pcm])
   343      cut = render.assemble_audio(edl, pcm, tmp / "cut.wav")
   344      render.loudnorm(cut, norm, tp=tp)
   345      final, expected = pack / "final-9x16.mp4", tmp / "expected.m4a"
   346      _ff(ctx, ["-i", norm, "-map", "0:a:0", "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-ac", "1", expected])
   347      same_audio(ctx, expected, final)
   348      return audio
   349  
   350  
   351  def owner(ctx, path):
   352      base = ctx.O
   353      if base not in path.parents:
   354          return None
   355      for pack in path.parents:
   356          if (pack / "manifest.json").is_file():
   357              return pack
   358          if pack == base:
   359              break
   360      return None
   361  
   362  
   363  def shipped_audio_parts(ctx, media, packs, replayed, tmp):
   364      from cut import run as cutrun
   365      from product import music
   366      parts, beds = [], {}
   367      for i, (path, pr) in enumerate(media):
   368          try:
   369              if not pr:
   370                  raise ValueError("media cannot be probed; absence of audio is unverified")
   371              streams = [s for s in pr.get("streams", []) if s.get("codec_type") == "audio"]
   372              if not streams:
   373                  continue
   374              if len(streams) != 1:
   375                  raise ValueError("additional audio streams have no verified provenance")
   376              pack = owner(ctx, path)
   377              if pack is None:
   378                  raise ValueError("audio has no owning manifest")
   379              man = ctx.json(pack / "manifest.json", {}) or {}
   380              work = tmp / f"shipped-{i}"
   381              work.mkdir()
   382              if pack in packs.values():
   383                  if pack not in replayed:
   384                      raise ValueError("source/final audio replay failed")
   385                  if path == pack / "final-9x16.mp4":
   386                      continue  # already checked by the source/EDL replay
   387                  if path.name == "proxy-480.mp4":
   388                      expected = work / "proxy.m4a"
   389                      _ff(ctx, ["-v", "error", "-i", pack / "final-9x16.mp4", "-vn", "-c:a", "aac", "-b:a", "48k", "-ac", "1", expected])
   390                  elif path.name == "original-excerpts-360.mp4":
   391                      src = replayed[pack]
   392                      duration = float((checklib.probe(ctx, src) or {})["format"]["duration"])
   393                      intervals, _ = cutrun.excerpt_intervals(ctx.json(pack / "edl.json"), duration)
   394                      graph = [f"[0:a]atrim=start={v['src_s']:.4f}:end={v['src_e']:.4f},asetpts=PTS-STARTPTS[a{k}]" for k, v in enumerate(intervals)]
   395                      graph.append("".join(f"[a{k}]" for k in range(len(intervals))) + f"concat=n={len(intervals)}:v=0:a=1[a]")
   396                      first, expected = work / "excerpt.m4a", work / "expected.m4a"
   397                      _ff(ctx, ["-v", "error", "-i", src, "-filter_complex", ";".join(graph), "-map", "[a]", "-c:a", "aac", "-b:a", "96k", first])
   398                      _ff(ctx, ["-v", "error", "-i", first, "-vn", "-c:a", "aac", "-b:a", "28k", "-ac", "1", expected])
   399                  else:
   400                      raise ValueError("no independent audio replay for this cut output")
   401              elif man.get("pipeline") == "product":
   402                  scenes = pack / "scenes.json"
   403                  if not any(e.get("path") == "scenes.json" and e.get("sha256") == ctx.sha(scenes) and ctx.sha(scenes)
   404                             for e in man.get("outputs", []) if isinstance(e, dict)):
   405                      raise ValueError("product scenes are missing or changed")
   406                  fmts = (ctx.json(scenes, {}) or {}).get("formats", {})
   407                  matches = [f for f in fmts.values() if path.name in (f.get("render", {}).get("output"), f.get("render", {}).get("proxy", {}).get("file"))]
   408                  if len(matches) != 1:
   409                      raise ValueError("audio is not identified by one product render")
   410                  fmt = matches[0]
   411                  duration = sum(float(s["dur"]) for s in fmt["scenes"])
   412                  if not _num(duration) or duration <= 0:
   413                      raise ValueError("invalid music duration")
   414                  if duration not in beds:
   415                      ctx.sha(music.__file__)
   416                      bed = tmp / f"bed-{len(beds)}.m4a"
   417                      music.build_bed(bed, duration, tmp / "music")
   418                      beds[duration] = bed
   419                  film = pack / fmt["render"]["output"]
   420                  if film.parent != pack:
   421                      raise ValueError("product film path is outside its pack")
   422                  expected = work / "film.mp4"
   423                  _ff(ctx, ["-v", "error", "-i", film, "-i", beds[duration], "-map", "0:v:0", "-map", "1:a:0", "-c", "copy", "-shortest", expected])
   424                  if path != film:
   425                      encoded = work / "proxy.m4a"
   426                      _ff(ctx, ["-v", "error", "-i", expected, "-vn", "-c:a", "aac", "-b:a", "64k", "-ac", "2", encoded])
   427                      expected = encoded
   428              else:
   429                  raise ValueError("no independently replayable audio provenance")
   430              same_audio(ctx, expected, path)
   431              ok, why = True, "decoded audio equals independent source or instrumental-music replay"
   432          except Exception as exc:
   433              ok, why = False, f"{type(exc).__name__}: {str(exc)[:160]}"
   434          parts.append((f"{ctx.rel(path)} shipped audio has verified provenance", ok, why))
   435      return parts
   436  
   437  
   438  def provenance_parts(ctx, media=None):
   439      from cut import provenance as prov
   440      vs = daylib.versions(ctx)
   441      packs = {v: ctx.path(daylib.rel(v)) for v in vs}
   442      media = media_inventory(ctx) if media is None else media
   443      for p, pr in media:
   444          pack = owner(ctx, p)
   445          if checklib.audio_stream(pr or {}) and pack and pack not in packs.values() and (ctx.json(pack / "manifest.json", {}) or {}).get("pipeline") == "cut":
   446              packs[ctx.rel(pack)] = pack
   447      parts, tmp = [], checklib.tempdir("hg6-prov-")
   448      try:
   449          meas, recs, replayed = {}, {}, {}
   450          for v, pack in packs.items():
   451              man = ctx.json(pack / "manifest.json", {}) or {}
   452              try:
   453                  src, doc = _source(ctx, pack, man)
   454                  raw, key = src.parent, str(src)
   455                  if key not in meas:
   456                      meas[key] = prov.audio_provenance(raw, doc, tmp=tmp / f"{len(meas)}")
   457                  if meas[key].get("source_sha256") != ctx.sha(src) or meas[key].get("source_file") != src.name:
   458                      raise ValueError("measurement differs from verified source footage")
   459                  recs[v] = (meas[key], doc, raw, man)
   460              except Exception as exc:  # a failed measurement never clears provenance
   461                  recs[v] = ({"error": f"{type(exc).__name__}: {str(exc)[:120]}"}, {}, None, man)
   462          parts.append(("the source audio is measured here from its bytes (envelope correlation against the synthetic master), not read from a rights line",
   463                        bool(vs) and all(r and "error" not in r[0] and r[0].get("source_sha256") for r in recs.values()),
   464                        str({v: r[0].get("error") or (r[0].get("voice"), r[0].get("r")) for v, r in recs.items()})))
   465          controls = []
   466          for m, doc, raw, _ in recs.values():
   467              if "error" in m or not doc.get("audio_master"):
   468                  continue
   469              try:
   470                  menv = prov.envelope(prov._mono8k(raw / doc["audio_master"]["file"], tmp / "ctl.wav"))
   471                  senv = prov.envelope(prov._mono8k(raw / doc["file"], tmp / "ctl-src.wav"))
   472                  rr, _lag = prov.best_match(senv, list(reversed(menv)))
   473                  controls.append((rr < prov.MATCH_R - 0.3, f"reversed master r {rr}; source r {m.get('r')}"))
   474              except Exception as exc:  # noqa: BLE001
   475                  controls.append((False, f"{type(exc).__name__}: {str(exc)[:100]}"))
   476          parts.append(("negative control: each declared synthetic master played backwards does not match the source audio",
   477                        all(ok for ok, _ in controls), str(controls) if controls else "no synthetic master declared; source remains unmatched"))
   478          for v, pack in packs.items():
   479              r = recs.get(v)
   480              rj = ctx.json(pack / "render.json", {}) or {}
   481              rec = rj.get("audio_provenance") if isinstance(rj.get("audio_provenance"), dict) else {}
   482              if not r or "error" in r[0]:
   483                  parts.append((f"{v} audio provenance recorded by the cut pipeline equals the one measured here", False, "no measurement"))
   484                  continue
   485              m, doc, raw, man = r
   486              corr = (_num(rec.get("r")) and _num(m.get("r")) and abs(rec["r"] - m["r"]) <= 0.01) or \
   487                  (rec.get("r") is None and m.get("r") is None and m.get("voice") == "unmatched" and m.get("matched") is False and m.get("synthetic_master") is None)
   488              same = (rec.get("voice") == m.get("voice") and rec.get("source_sha256") == m.get("source_sha256") and rec.get("matched") is m.get("matched")
   489                      and rec.get("source_file") == m.get("source_file") and corr
   490                      and rj.get("final_sha256") == ctx.sha(pack / "final-9x16.mp4"))

 succeeded in 229ms:
   469  {"file":"08-audit/checks/HG6.py","finding_ids":["R512","R139","R688"],"fix":"When a pack's rights declare a filmed or recorded person, the Day 1 frames are asked whether a person looks AI-generated. When the rights say no person was recorded (as today), any person still fails. The Day 1 UI question was not added: the footage is a real terminal screen replay, and HG6 bans generated screens, not captured ones.","id":"P13-HGb-6.1","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-deepseek-HGb.md; 08-audit/checks/reviews/transcripts/round1-HGb.md; 08-audit/checks/reviews/transcripts/audit-grok-HGb.md","status":"fixed","title":"Day 1 frame question rejects any real person, not only a generated one","verdict":"Real"}
   470  {"file":"08-audit/checks/HG6.py","finding_ids":["R694"],"fix":"The manifest, intent and weekly-cap credits must each be a real number (not bool) before they are compared for equality.","id":"P13-HGb-6.2","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-grok-HGb.md","status":"fixed","title":"Missing credits compare equal (None == None == None)","verdict":"Real"}
   471  {"file":"08-audit/checks/HG6.py","finding_ids":["R137","R328","R510"],"fix":"Five frames spread over each generated clip are now decoded from clip.mp4 into a temp folder with ffmpeg. A failed decode fails the part, and each frame gets a fresh person-and-UI Jev call. The recorded-frame part also fails a missing png_sha256.","id":"P13-HGb-6.3","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-HGb.md; 08-audit/checks/reviews/transcripts/audit-carbon-HGb.md; 08-audit/checks/reviews/transcripts/audit-deepseek-HGb.md","status":"fixed","title":"Fresh Jev runs on saved PNGs, not on frames decoded from the clip","verdict":"Real"}
   472  {"file":"08-audit/checks/HG6.py","finding_ids":["R689","R138","R329"],"fix":"The check now scans every generated clip under assets/generated (a folder with job.json) on 5 decoded frames, and every Day 1 version on 4 frames. Every Higgsfield job named in any manifest under O must be one of the scanned clips. Product films and stills are code-rendered with real dashboard captures; their only generated material is that b-roll, which is scanned at source. Jev calls are bounded (5 per clip, 4 per version) and run in parallel.","id":"P13-HGb-6.4","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-grok-HGb.md; 08-audit/checks/reviews/transcripts/round1-HGb.md; 08-audit/checks/reviews/transcripts/audit-carbon-HGb.md","status":"fixed","title":"Visual scan covers only broll-01 frames 1/3/5 and v1","verdict":"Real"}
   473  {"file":"08-audit/checks/HG6.py","finding_ids":["R340","R695"],"fix":"Positive markers are now matched (synthetic voice, text-to-speech, TTS, ElevenLabs, AI narration, cloned voice and similar), after negated phrases ('no synthetic voice') are removed. Each postable Day 1 final is probed with ffprobe; one with an audio stream must state a recorded voice in its rights line. The credits None case is fixed in 6.2.","id":"P13-HGb-6.5","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-carbon-HGb.md; 08-audit/checks/reviews/transcripts/audit-grok-HGb.md","status":"fixed","title":"Synthetic-voice detection keys on the bare word 'voice'","verdict":"Real"}
   474  {"file":"08-audit/checks/HG6.py","finding_ids":["R140"],"fix":"The cut pipeline now measures audio provenance (cut/provenance.py): the 20 ms loudness envelope of the source audio is correlated (Pearson, best lag within 0.25 s) with the synthetic master (macOS say) recorded in assets/raw/day-01/source.json, the master's sha256 is checked, and the result is written to render.json (audio_provenance). HG6 runs the same measurement again on the raw source, requires the matched voice to be 'synthetic' when the master matches, runs a reversed-master negative control that must not match, compares with render.json and the final's sha256, and checks that the declared voice, ai_generated and postable agree with the measured voice. A recorded human voice is still a claim a person confirms (no voice classifier exists); unit tests in cut/tests/test_provenance.py include a negative control.","id":"P13-HGb-6.6","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-HGb.md","status":"fixed","title":"Audio provenance is not measured independently of the rights line","verdict":"Real"}
   475  {"file":"08-audit/checks/HG6.py","finding_ids":["R515"],"fix":"HG6 bans generated voice in shipped files. A pack marked postable false is an internal_rehearsal, not shipped, which matches RUBRIC.md's rehearsal labelling. Requiring no TTS there would fail the designed acceptance-01 rehearsal.","id":"P13-HGb-6.7","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-deepseek-HGb.md","status":"false","title":"A declared synthetic-voice pack marked not postable passes","verdict":"False positive"}

 exited 1 in 260ms:
Traceback (most recent call last):
  File "/private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py", line 35, in <module>
    for i, ln in lines(a[0]):
                 ^^^^^^^^^^^
  File "/private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py", line 23, in lines
    with open(p, encoding="utf-8", errors="replace") as fh:
         ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
FileNotFoundError: [Errno 2] No such file or directory: 'BRIEF.md'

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
/bin/zsh -lc 'ls -a ..' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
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

exec
/bin/zsh -lc 'ls 03-pipelines/verify 03-pipelines/verify/tests 08-audit/checks 08-audit/checks/tests' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 exited 1 in 0ms:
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

03-pipelines/verify/tests:
__init__.py
__pycache__
test_acceptance_core.py
test_acceptance_review.py
test_acceptance_verifier_fixes.py
test_auth_run_css.py
test_core_review_fixes.py
test_decision_ticks.py
test_final_core_fixes.py
test_meta_refresh.py
test_output_path_safety.py
test_review_evidence.py
test_review_regressions.py
test_session_html_resources.py
test_source_execution_confirmation.py
test_status_and_foreign_content.py
test_verifier_boundaries.py
test_verify.py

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
ls: 08-audit/checks/tests: No such file or directory

exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 01-plan/RUBRIC.md 1 130' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 03-pipelines/verify/checklib.py 1 270' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 03-pipelines/verify/ctx.py 1 280' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 24ms:
     1  """Shared helpers for the check files in 08-audit/checks/. Everything here reads; nothing writes engine data.
     2  
     3  The helpers re-measure from the bytes (ffprobe, ffmpeg ebur128, hashes) so a check does not rest only on a pipeline's own
     4  report of itself.
     5  """
     6  from __future__ import annotations
     7  
     8  import json
     9  import re
    10  import shutil
    11  import statistics
    12  import sys
    13  import tempfile
    14  from pathlib import Path
    15  
    16  PART = re.compile(r"^\s*\[?(PASS|FAIL|FAILED|WARN|OK|ok|pass|fail)\]?(?:\s*[:\-]?\s+(.*))?\s*$")
    17  
    18  
    19  class MeasureError(RuntimeError):
    20      """A measurement command failed (missing file, non-zero exit, timeout). Raised so the check scores 0 instead of reading
    21      an empty result as a clean one."""
    22  
    23  
    24  def parts(cmd, *, warn_ok: bool = True) -> list[tuple[str, bool, str]]:
    25      """`PASS name` / `FAIL name` lines of a command's output as (name, ok, detail); an indented line after is its detail.
    26      A command that failed (non-zero exit, timeout) or printed no part line adds a failing part."""
    27      out: list[tuple[str, bool, str]] = []
    28      lines = cmd.lines()
    29      for i, ln in enumerate(lines):
    30          m = PART.match(ln)
    31          if not m:
    32              continue
    33          tag, name = m.group(1).upper(), (m.group(2) or "").strip() or "(unnamed)"
    34          if tag == "WARN" and not warn_ok:
    35              ok = False
    36          else:
    37              ok = tag in ("PASS", "OK", "WARN")
    38          detail = ""
    39          if i + 1 < len(lines) and lines[i + 1].startswith((" ", "\t")) and not PART.match(lines[i + 1]):
    40              detail = lines[i + 1].strip()
    41          out.append((name[:140], ok, detail[:240]))
    42      if not out:
    43          out.append(("the command printed PASS/FAIL lines", False, f"no part line; exit {cmd.rc}"))
    44      if not cmd.ok:
    45          out.append(("the command finished with exit 0", False, f"exit {cmd.rc}{' (timed out)' if cmd.timed_out else ''}"))
    46      return out
    47  
    48  
    49  def probe(ctx, path) -> dict | None:
    50      """ffprobe the file ourselves (not the pipeline's report)."""
    51      p = ctx.path(path)
    52      if not p.is_file():
    53          return None
    54      ctx.sha(p)
    55      c = ctx.sh(["ffprobe", "-v", "error", "-print_format", "json", "-show_format", "-show_streams", str(p)], timeout=120)
    56      if not c.ok:
    57          return None
    58      try:
    59          return json.loads(c.out[c.out.find("{"):])
    60      except ValueError:
    61          return None
    62  
    63  
    64  def video_stream(pr: dict) -> dict:
    65      return next((s for s in pr.get("streams", []) if s.get("codec_type") == "video"), {})
    66  
    67  
    68  def audio_stream(pr: dict) -> dict:
    69      return next((s for s in pr.get("streams", []) if s.get("codec_type") == "audio"), {})
    70  
    71  
    72  def fps(stream: dict) -> float | None:
    73      try:
    74          a, b = str(stream.get("avg_frame_rate", "0/1")).split("/")
    75          return int(a) / int(b) if int(b) else None
    76      except (ValueError, ZeroDivisionError):
    77          return None
    78  
    79  
    80  def loudness(ctx, path) -> dict | None:
    81      """Integrated loudness (LUFS) and true peak (dBTP) measured from the file with ffmpeg ebur128."""
    82      p = ctx.path(path)
    83      if not p.is_file():
    84          return None
    85      ctx.sha(p)
    86      c = ctx.sh(["ffmpeg", "-nostats", "-hide_banner", "-i", str(p), "-vn", "-af", "ebur128=peak=true", "-f", "null", "-"], timeout=300)
    87      if not c.ok:
    88          return None
    89      tail = c.out[c.out.rfind("Summary:"):] if "Summary:" in c.out else ""
    90      i = re.search(r"I:\s+(-?[\d.]+)\s+LUFS", tail)
    91      tp = re.search(r"Peak:\s+(-?[\d.]+)\s+dBFS", tail[tail.find("True peak"):] if "True peak" in tail else "")
    92      if not i:
    93          return None
    94      return {"lufs": float(i.group(1)), "true_peak": float(tp.group(1)) if tp else None}
    95  
    96  
    97  def detect(ctx, path, filt: str, rx: str, timeout: int = 300) -> list[str]:
    98      """Run an ffmpeg detection filter (blackdetect, freezedetect, silencedetect) and return the matching lines. An empty
    99      list means the filter ran over the whole file and found nothing; a missing file or a failed run raises MeasureError."""
   100      p = ctx.path(path)
   101      if not p.is_file():
   102          raise MeasureError(f"{filt.split('=')[0]}: {ctx.rel(p)} does not exist")
   103      ctx.sha(p)
   104      flag = "-vf" if filt.split("=")[0] in ("blackdetect", "freezedetect") else "-af"
   105      c = ctx.sh(["ffmpeg", "-nostats", "-hide_banner", "-i", str(p), flag, filt, "-f", "null", "-"], timeout=timeout)
   106      if not c.ok:
   107          raise MeasureError(f"{filt.split('=')[0]} on {ctx.rel(p)} failed: exit {c.rc}; {c.out.strip()[-200:]}")
   108      return [ln for ln in c.lines() if re.search(rx, ln)]
   109  
   110  
   111  def median(xs):
   112      return statistics.median(xs) if xs else None
   113  
   114  
   115  def tempdir(prefix: str = "verify-") -> Path:
   116      return Path(tempfile.mkdtemp(prefix=prefix))
   117  
   118  
   119  def rmtree(p: Path) -> None:
   120      shutil.rmtree(p, ignore_errors=True)
   121  
   122  
   123  def qc_checks(qc: dict, *rubrics: str) -> list[dict]:
   124      """Entries of a qc.json whose rubric code is in `rubrics` (D1..D6)."""
   125      return [c for c in qc.get("checks", []) if c.get("rubric") in rubrics]
   126  
   127  
   128  def qc_ok(qc: dict, *rubrics: str) -> tuple[bool, list[str]]:
   129      es = qc_checks(qc, *rubrics)
   130      bad = [f"{c.get('id')}: {c.get('detail')}" for c in es if not c.get("pass")]
   131      return (bool(es) and not bad), bad
   132  
   133  
   134  def count_words(s: str) -> int:
   135      return len(re.findall(r"[A-Za-z0-9'’\-]+", s))
   136  
   137  
   138  def pytest_part(ctx, name: str, *paths: str, min_tests: int = 1, extra: tuple = (), require: tuple = ()) -> tuple[str, bool, str]:
   139      """Run installed pytest over `paths`, offline with temporary caches, and return a part. It passes only when pytest exits 0, at least `min_tests`
   140      passed, NO test was skipped, expected-failed, deselected or errored (a green run that did not run a test proves nothing
   141      about it), and every name in `require` is the name of a test that PASSED in this run. A `require` entry is a test
   142      function name, or a node-id fragment such as `test_b2.py::VersionTwo::test_x`. A caller that knows which tests its row
   143      needs names them: fifteen unrelated passing tests cannot stand in for the planted-mutation tests (RUBRIC B1 to B5)."""
   144      # Create scratch in the child so wrappers that set TMPDIR or sandbox writes keep it inside their own boundary.
   145      launch = '''import os, runpy, tempfile
   146  with tempfile.TemporaryDirectory(prefix="verify-pytest-") as scratch:
   147      for name, subdir in {"TMPDIR": "", "UV_CACHE_DIR": "uv-cache", "UV_PYTHON_INSTALL_DIR": "python",
   148                           "XDG_CACHE_HOME": "cache", "PIP_CACHE_DIR": "pip-cache", "PYTHONUSERBASE": "user"}.items():
   149          os.environ[name] = os.path.join(scratch, subdir)
   150      os.environ.update(UV_OFFLINE="1", UV_PYTHON_DOWNLOADS="never", PIP_NO_INDEX="1", PYTHONDONTWRITEBYTECODE="1")
   151      tempfile.tempdir = scratch
   152      runpy.run_module("pytest", run_name="__main__")
   153  '''
   154      argv = [sys.executable, "-B", "-c", launch, "-q", "-p", "no:cacheprovider",
   155              "-rA", *extra, *paths]
   156      c = ctx.sh(argv, timeout=900)
   157      # Captured test stdout precedes pytest's own final report and proves no result.
   158      headers = list(re.finditer(r"^=+ short test summary info =+[ \t]*$", c.out, re.M))
   159      report = c.out[headers[-1].end():] if headers else ""
   160      summaries = re.findall(r"^(?:=+ )?\d+ [^\n]+ in \d+(?:\.\d+)?s[^\n]*$", report, re.M)
   161      summary = summaries[-1] if summaries else ""
   162      m = re.search(r"(\d+) passed", summary)
   163      f = re.search(r"(\d+) failed", summary)
   164      n = int(m.group(1)) if m else 0
   165      failed = re.findall(r"^FAILED (\S+)", report, re.M)
   166      passed_ids = re.findall(r"^PASSED (\S+)", report, re.M)
   167      passed_names = {i.split("[", 1)[0].split("::")[-1] for i in passed_ids}
   168      not_run = {k: int(v) for v, k in re.findall(r"(\d+) (skipped|xfailed|xpassed|deselected|errors?)\b", summary)}
   169      missing = [r for r in require if r not in passed_names and not ("::" in r and any(
   170          re.search(r"(?:^|/|::)" + re.escape(r) + r"(?=$|::)", i.split("[", 1)[0]) for i in passed_ids))]
   171      ok = c.ok and n >= min_tests and not f and not not_run and not missing
   172      detail = f"{n} passed" + (f", {f.group(1)} failed: {', '.join(x.split('::')[-1] for x in failed[:3])}" if f else "")
   173      if not_run:
   174          detail += f"; not run or not clean: {not_run}"
   175      if require:
   176          detail += f"; named tests passed {len(require) - len(missing)}/{len(require)}" + (f", missing {missing[:4]}" if missing else "")
   177      return (name, ok, detail + f"; exit {c.rc}" + ("; timed out" if c.timed_out else "") + ("; truncated" if c.truncated else ""))
   178  
   179  
   180  def cmd_json(cmd):
   181      """The first JSON object in a command's output, or {}."""
   182      out = cmd.out
   183      i = out.find("{")
   184      if i < 0:
   185          return {}
   186      try:
   187          return json.loads(out[i:])
   188      except ValueError:
   189          dec = json.JSONDecoder()
   190          try:
   191              return dec.raw_decode(out[i:])[0]
   192          except ValueError:
   193              return {}
   194  
   195  
   196  def part_from(name: str, ok: bool, detail: str = "") -> tuple[str, bool, str]:
   197      return (name, bool(ok), detail[:240])
   198  
   199  
   200  def human(ctx, parts, *, record_ids=(), pending_extra=(), external: bool = False, who: str = "a named person"):
   201      """A row with a HUMAN half. Machine parts fail the row when they fail; when they all hold and a person's signed
   202      record is missing the row is `waiting on a person` (earns 0, says exactly what is missing).
   203  
   204      Only a record that `decisions.status` re-verified on Slack (state `recorded` in `ctx.shared.dec`, see
   205      decisions.verify_row) clears the wait. A call that names no record id cannot pass: a bare ledger row such as
   206      {"decision": "approve", "carrier": "slack_thread"} is not a signed record.
   207  
   208      A record whose carrier is another pipeline (the gate ledger for B3 and D6, the product tick for E2, the watchlist
   209      approval for C1) is passed as `external=True` only when the check itself just re-verified that carrier from the
   210      live thread and bytes; a check that has no pending item and did not verify its carrier cannot pass by saying so."""
   211      r = ctx.all_of(parts)
   212      if not r["passed"]:
   213          return r
   214      dec = getattr(ctx.shared, "dec", {}) or {}
   215      pending = [i for i in record_ids if dec.get(i, {}).get("state") != "recorded"] + list(pending_extra)
   216      if not record_ids and not external and not pending:
   217          pending = ["no re-verified signed record is named for this row (a ledger row alone does not count; the check must "
   218                     "name a decisions record id)"]
   219      if pending:
   220          return ctx.waiting(r["observed"], f"{who}: {'; '.join(pending)} (see 08-audit/acceptance-01/decisions.jsonl)", parts=r.get("parts"))
   221      return r
   222  
   223  
   224  def jev_noul(images: dict, questions: dict, *, timeout: float = 90.0) -> dict | None:
   225      """One TypeSafe Jev call through the `jev-decide` CLI (it holds the key). `images` maps a reference (6-32 chars of
   226      [A-Za-z0-9._:-]) to a PNG path; each question says 'in state key frame'. Returns {question: probability} or None on any failure."""
   227      import subprocess
   228      from _lib import envsafe
   229      if len(images) != 1 or not questions:          # the questions name one state key `frame`: one image per call
   230          return None
   231      payload = json.dumps({"state": {"frame": next(iter(images))}, "questions": questions, "timeout": timeout,
   232                            "images": {k: str(v) for k, v in images.items()}})
   233      env, _ = envsafe.clean_env(keep=("TYPESAFE_API_KEY",))        # no billed key or posting token reaches the child
   234      try:
   235          r = subprocess.run(["jev-decide"], input=payload, capture_output=True, text=True, timeout=timeout + 40, env=env)
   236          ans = json.loads(r.stdout).get("answers", {}) if r.returncode == 0 else {}
   237          if not isinstance(ans, dict) or not set(questions) <= set(ans):
   238              return None
   239          return {q: float(ans[q]["noul"]) for q in questions}
   240      except (OSError, ValueError, KeyError, TypeError, subprocess.TimeoutExpired):
   241          return None
   242  
   243  
   244  def manifest_part(ctx, reldir: str, name: str = "", *, min_outputs: int = 1, fname: str = "manifest.json") -> tuple[str, bool, str]:
   245      """Re-hash every output and every hashed input listed in `<reldir>/manifest.json` from the bytes. Paths resolve
   246      against the manifest's own folder only; a listed output, or a listed input that carries a sha256, that is missing
   247      fails. An input without a path (an asset id) is not a file to re-hash."""
   248      man = ctx.json(f"{reldir}/{fname}", {}) or {}
   249      if not isinstance(man, dict):
   250          man = {}
   251      base = ctx.path(reldir)
   252      bad, n = [], 0
   253      for side in ("outputs", "inputs"):
   254          for e in man.get(side, []) or []:
   255              if not isinstance(e, dict):
   256                  bad.append(f"{side} entry {str(e)[:40]} is not an object")
   257                  continue
   258              p = e.get("path") or ""
   259              if not p:
   260                  if side == "outputs":
   261                      bad.append("an output has no path")
   262                  continue
   263              f = base / p
   264              if not f.is_file():
   265                  if side == "outputs" or e.get("sha256"):
   266                      bad.append(f"{p} missing")
   267                  continue
   268              n += 1
   269              if ctx.sha(f) != e.get("sha256"):
   270                  bad.append(f"{p} changed since the manifest")

 succeeded in 25ms:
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
    98          """The last complete JSON document, preferring stdout over combined output.
    99          Log lines may surround documents; nested values are part of their enclosing document."""
   100          decoder = json.JSONDecoder()
   101          for output in (self.stdout, self.out):
   102              if output is None:
   103                  continue
   104              text = output.strip()
   105              try:
   106                  return json.loads(text)
   107              except ValueError:
   108                  pass
   109              found, end, last = False, 0, None
   110              # Objects/arrays can follow a log prefix; scalar documents must occupy a whole line.
   111              for match in re.finditer(r"(?m)^[ \t]*\S|[\[{]", text):
   112                  start = match.end() - 1
   113                  if start < end:
   114                      continue
   115                  try:
   116                      value, stop = decoder.raw_decode(text, start)
   117                  except ValueError:
   118                      continue
   119                  if not isinstance(value, (dict, list)) and text[stop:].split("\n", 1)[0].strip():
   120                      continue
   121                  found, end, last = True, stop, value
   122              if found:
   123                  return last
   124          raise ValueError("no JSON in the command output")
   125  
   126  
   127  class Shared:
   128      """State shared by every check of one run: the command cache and the prefetch pool."""
   129  
   130      def __init__(self, root: Path, run_id: str, acceptance: str = ACCEPT):
   131          if not re.fullmatch(r"[a-z0-9][a-z0-9-]{0,63}", str(acceptance)):
   132              raise ValueError(f"bad run name {acceptance!r}: lower-case letters, digits and dashes only")
   133          self.root = root
   134          self.run_id = run_id
   135          self.acceptance = acceptance              # the --run name: A and O are derived from it, not fixed to acceptance-01
   136          self._cmds: dict[tuple, Future] = {}
   137          self._lock = threading.Lock()
   138          self.pool = ThreadPoolExecutor(max_workers=3, thread_name_prefix="verify-prefetch")
   139          self.results: dict[str, dict] = {}        # check id -> record, filled by the runner as checks finish
   140  
   141      def close(self) -> None:
   142          self.pool.shutdown(wait=False, cancel_futures=True)
   143  
   144  
   145  class Ctx:
   146      def __init__(self, shared: Shared, rid: str):
   147          self.shared = shared
   148          self.rid = rid
   149          self.root = shared.root
   150          self.O = self.root / "07-outputs" / shared.acceptance
   151          self.A = self.root / "08-audit" / shared.acceptance
   152          self.commands: list[dict] = []
   153          self.inputs: dict[str, str] = {}
   154          self.artefacts: list[str] = []
   155          self.notes: list[str] = []
   156          self.parse_errors: list[str] = []          # malformed evidence lines met by `jsonl`; `all_of` fails on any
   157          self._ran: set[tuple] = set()              # command keys this check already ran: a repeat runs again
   158          self.nocache = False                       # True: every command of this context runs fresh (a reproducibility pass)
   159  
   160      # ---- files -------------------------------------------------------------------------------------------
   161      def path(self, rel: str | Path) -> Path:
   162          p = Path(rel)
   163          # Legacy checks name acceptance-01 directly. Resolve those paths against the selected run.
   164          for legacy, selected in ((Path("07-outputs/acceptance-01"), self.O),
   165                                   (Path("08-audit/acceptance-01"), self.A)):
   166              if not p.is_absolute() and p.is_relative_to(legacy):
   167                  return selected / p.relative_to(legacy)
   168          return p if p.is_absolute() else self.root / p
   169  
   170      def rel(self, p: str | Path) -> str:
   171          try:
   172              return Path(p).resolve().relative_to(self.root.resolve()).as_posix()
   173          except ValueError:
   174              return str(p)
   175  
   176      def exists(self, rel: str | Path) -> bool:
   177          return self.path(rel).exists()
   178  
   179      def sha(self, rel: str | Path) -> str | None:
   180          p = self.path(rel)
   181          if not p.is_file():
   182              return None
   183          # Metadata can be restored after a same-size edit. Only the current bytes prove a manifest.
   184          h = sha256_file(p)
   185          self.inputs[self.rel(p)] = h
   186          return h
   187  
   188      def json(self, rel: str | Path, default: Any = None) -> Any:
   189          p = self.path(rel)
   190          if not p.is_file():
   191              return default
   192          self.sha(p)
   193          try:
   194              return json.loads(p.read_text(encoding="utf-8"))
   195          except (OSError, ValueError):
   196              return default
   197  
   198      def text(self, rel: str | Path, default: str = "") -> str:
   199          p = self.path(rel)
   200          if not p.is_file():
   201              return default
   202          self.sha(p)
   203          return p.read_text(encoding="utf-8", errors="replace")
   204  
   205      def jsonl(self, rel: str | Path, *, strict: bool = True) -> list[dict]:
   206          """The JSON object rows of a JSONL file. A non-empty line that does not parse to an object is left out and, when
   207          `strict`, recorded in `parse_errors`, which fails the check in `all_of` (a torn or planted row cannot hide)."""
   208          out = []
   209          for n, ln in enumerate(self.text(rel).splitlines(), 1):
   210              ln = ln.strip()
   211              if not ln:
   212                  continue
   213              try:
   214                  row = json.loads(ln)
   215              except ValueError:
   216                  row = None
   217              if isinstance(row, dict):
   218                  out.append(row)
   219              elif strict:
   220                  self.parse_errors.append(f"{self.rel(self.path(rel))}:{n}: not a JSON object: {redact(ln[:60])}")
   221          return out
   222  
   223      def files(self, rel: str, pattern: str = "*") -> list[Path]:
   224          base = self.path(rel)
   225          return sorted(p for p in base.glob(pattern) if p.is_file()) if base.is_dir() else []
   226  
   227      def art(self, *rels: str | Path) -> None:
   228          for r in rels:
   229              s = self.rel(r)
   230              if s not in self.artefacts:
   231                  self.artefacts.append(s)
   232  
   233      # ---- commands ----------------------------------------------------------------------------------------
   234      def _env(self, extra: dict | None = None) -> dict:
   235          env = envsafe.tool_env()
   236          env["ZS_ENGINE_ROOT"] = str(self.root)
   237          env.setdefault("PYTHONDONTWRITEBYTECODE", "1")
   238          env.update(extra or {})
   239          if extra:                                  # sanitise again: an override cannot bring back a billed key or token
   240              env = envsafe.tool_env(env)
   241          return env
   242  
   243      def _run(self, argv: list[str], timeout: int, cwd: Path | None, extra_env: dict | None) -> Cmd:
   244          t0 = time.time()
   245          hit = next((h for h in _BILLED_HOSTS for a in argv if h in str(a)), None)
   246          if hit:
   247              return Cmd(list(argv), 126, f"refused: the verifier does not call the billed host {hit}", 0.0)
   248          try:
   249              p = subprocess.run(argv, capture_output=True, text=True, timeout=timeout, cwd=str(cwd or self.root),
   250                                 env=self._env(extra_env), stdin=subprocess.DEVNULL, errors="replace")
   251              out = (p.stdout or "") + (("\n" + p.stderr) if p.stderr else "")
   252              big = len(out) > MAX_KEEP                # fail closed: a check must not scan only part of the output
   253              return Cmd(list(argv), p.returncode, out[-MAX_KEEP:], time.time() - t0, stdout=(p.stdout or "")[-MAX_KEEP:],
   254                         truncated=big)
   255          except subprocess.TimeoutExpired as exc:
   256              out = ((exc.stdout or b"").decode("utf-8", "replace") if isinstance(exc.stdout, bytes) else (exc.stdout or ""))
   257              return Cmd(list(argv), 124, out[-MAX_KEEP:], time.time() - t0, timed_out=True)
   258          except OSError as exc:
   259              return Cmd(list(argv), 127, f"cannot run {argv[0]}: {exc}", time.time() - t0)
   260  
   261      def sh(self, argv: list[str], *, timeout: int = 300, cwd: Path | None = None, env: dict | None = None,
   262             cache: bool = True, async_: bool = False) -> Cmd:
   263          """Run `argv` (once per verify run when `cache`) and record it in this check's proof. The shared result serves a
   264          check's first call only: when the same check runs the same command again (after a planted change), it runs again."""
   265          key = (tuple(argv), str(cwd or ""), tuple(sorted((env or {}).items())))
   266          if cache and (key in self._ran or self.nocache):
   267              cache = False
   268          self._ran.add(key)
   269          if not cache:
   270              cmd = self._run(argv, timeout, cwd, env)
   271          else:
   272              with self.shared._lock:
   273                  fut = self.shared._cmds.get(key)
   274                  mine = fut is None
   275                  if mine:
   276                      fut = Future()
   277                      self.shared._cmds[key] = fut
   278              if mine:
   279                  try:
   280                      fut.set_result(self._run(argv, timeout, cwd, env))

 succeeded in 49ms:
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
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 08-audit/checks/HG6.py 1 289' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py ../BRIEF.md 1 150' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc "python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py --grep '"'^def (probe|video_stream|audio_stream|tempdir|rmtree)|HG6|08-audit/checks/HG6.py'"' 03-pipelines/verify/checklib.py 08-audit/findings.jsonl" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc "python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py --grep 'HG6|hg6' 03-pipelines/verify/tests/*.py" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 24ms:
     1  """HG6: scan current shipped media, bind delivered audio to its source and edit, and verify generated-job records."""
     2  import hashlib
     3  import json
     4  import math
     5  import os
     6  import re
     7  import shutil
     8  import sys
     9  from concurrent.futures import ThreadPoolExecutor
    10  from pathlib import Path
    11  
    12  from verify import checklib, daylib
    13  
    14  B = "assets/generated/broll-01"
    15  O = "07-outputs/acceptance-01"
    16  Q = {
    17      "person": {"type": "noul", "instructions": "The image is in state key frame. Does it show any person, human face, hand, finger or other part of a human body, or a human-like figure?"},
    18      "ui": {"type": "noul", "instructions": "The image is in state key frame. Does it show a screen, a user interface, an app window, a button, or any readable text or letters?"},
    19      "genperson": {"type": "noul", "instructions": "The image is in state key frame. Does it show a person, face, hand or body that looks AI-generated, synthetic or computer-rendered rather than filmed by a camera?"},
    20      "genui": {"type": "noul", "instructions": "The image is in state key frame. Does it show an AI-generated, fabricated, mock or computer-invented product screen or interface, rather than a recording or screenshot of a real working interface? Ordinary captions, titles, diagrams and motion graphics are not product interfaces. A genuine recorded interface is allowed."},
    21  }
    22  VIDEO = {".mp4", ".mov", ".webm", ".mkv", ".m4v", ".avi", ".mpeg", ".mpg", ".ogv", ".3gp", ".3g2"}
    23  AUDIO = {".aac", ".aif", ".aiff", ".flac", ".m4a", ".mp3", ".oga", ".ogg", ".opus", ".wav", ".weba", ".wma"}
    24  IMAGE = {".png", ".jpg", ".jpeg", ".gif", ".webp", ".svg", ".avif", ".heic", ".heif", ".bmp", ".tif", ".tiff"}
    25  TTS = re.compile(r"synthetic voice|text-to-speech|\btts\b|voice clon|cloned voice|elevenlabs|ai voice|ai narration|generated voice|voice[- ]?over by (an )?ai|speech synthes", re.I)
    26  NEG = re.compile(r"\bno\s+(synthetic|generated|ai|cloned)\s+(voice|narration|speech)|\bno\s+(tts|text-to-speech)\b", re.I)
    27  REAL_VOICE = re.compile(r"\b(recorded|filmed|founder|real|human|own)\b[^.;]{0,40}\bvoice\b|\bvoice\b[^.;]{0,40}\b(recorded|filmed|live)\b|\bno (synthetic )?voice\b", re.I)
    28  
    29  
    30  def _num(x):
    31      return isinstance(x, (int, float)) and not isinstance(x, bool) and math.isfinite(x)
    32  
    33  
    34  def contained(ctx, path):
    35      return any(base.resolve() in Path(path).resolve().parents for base in (ctx.root, ctx.path("assets")))
    36  
    37  
    38  class LocalProbe:
    39      def __init__(self, ctx):
    40          self.ctx = ctx
    41  
    42      def __getattr__(self, name):
    43          return getattr(self.ctx, name)
    44  
    45      def sh(self, argv, **kw):
    46          return self.ctx.sh([*argv[:-1], "-protocol_whitelist", "file,pipe", argv[-1]], **kw)
    47  
    48  
    49  def media_inventory(ctx, base=None):
    50      """Probe every file's bytes; retain broken media too so a decode failure cannot clear it."""
    51      media, local = [], LocalProbe(ctx)
    52      for path in sorted((ctx.O if base is None else base).rglob("*")):
    53          if path.is_file():
    54              pr = checklib.probe(local, path)
    55              if path.suffix.lower() in VIDEO | AUDIO | IMAGE or any(
    56                      s.get("codec_type") in ("video", "audio") for s in (pr or {}).get("streams", [])):
    57                  media.append((path, pr))
    58      return media
    59  
    60  
    61  def moving_image(path, pr):
    62      if path.suffix.lower() in VIDEO:
    63          return True
    64      fmt = (pr or {}).get("format", {})
    65      names = set(fmt.get("format_name", "").split(",")) - {""}
    66      if names:
    67          still = bool(names & {"image2", "avif"}) or any(n.endswith("_pipe") for n in names) \
    68              or fmt.get("tags", {}).get("major_brand", "").strip() in ("avif", "avis", "heic", "heix", "mif1")
    69          return bool(checklib.video_stream(pr)) and not still
    70      return path.suffix.lower() not in IMAGE and bool(checklib.video_stream(pr or {}))
    71  
    72  
    73  def _grab(ctx, src, t, png):
    74      c = ctx.sh(["ffmpeg", "-nostdin", "-loglevel", "error", "-y", "-ss", f"{t:.2f}", "-protocol_whitelist", "file,pipe", "-i", str(src), "-map", "0:v:0", "-frames:v", "1", "-vf", "scale=640:-1", str(png)], timeout=60, cache=False)
    75      return c.ok and png.is_file() and png.stat().st_size > 0
    76  
    77  
    78  def _source(ctx, pack, man):
    79      inputs = [i for i in man.get("inputs", []) if isinstance(i, dict) and i.get("role") == "source-footage"]
    80      if len(inputs) != 1 or not inputs[0].get("path"):
    81          raise ValueError("one hashed source-footage input is required")
    82      sp = inputs[0]
    83      path = Path(os.path.abspath(pack / sp["path"]))
    84      src = path.resolve()
    85      sha = ctx.sha(src)
    86      if not contained(ctx, src) or not sha or sha != sp.get("sha256"):
    87          raise ValueError("source footage is missing, outside the engine/assets root or changed")
    88      doc = ctx.json(src.parent / "source.json", {}) or {}
    89      if not doc.get("file") or (src.parent / doc["file"]).resolve() != src or doc.get("sha256") != sha:
    90          raise ValueError("source.json path and hash must identify the verified source-footage input")
    91      master = doc.get("audio_master")
    92      if master is not None:
    93          if not isinstance(master, dict) or not master.get("file"):
    94              raise ValueError("invalid synthetic master record")
    95          mpath = src.parent / master["file"]
    96          msha = ctx.sha(mpath)
    97          if not contained(ctx, mpath) or not msha or msha != master.get("sha256"):
    98              raise ValueError("synthetic master missing or changed")
    99      return src, doc
   100  
   101  
   102  def _ff(ctx, args):
   103      argv = []
   104      for arg in map(str, args):
   105          if arg == "-i":
   106              argv += ["-protocol_whitelist", "file,pipe"]
   107          argv.append(arg)
   108      c = ctx.sh(["ffmpeg", "-nostdin", "-hide_banner", "-y", *argv], timeout=600, cache=False)
   109      if not c.ok:
   110          raise ValueError("media replay or decode failed")
   111      return c.out
   112  
   113  
   114  def same_audio(ctx, expected, final):
   115      hashes, formats = [], []
   116      for path in (expected, final):
   117          streams = [s for s in (checklib.probe(ctx, path) or {}).get("streams", []) if s.get("codec_type") == "audio"]
   118          if len(streams) != 1:
   119              raise ValueError("exactly one verified audio stream is required")
   120          formats.append((streams[0].get("sample_rate"), streams[0].get("channels")))
   121          out = _ff(ctx, ["-v", "error", "-i", path, "-map", "0:a:0", "-c:a", "pcm_f32le", "-f", "hash", "-hash", "sha256", "-"])
   122          h = re.search(r"^SHA256=([0-9a-f]{64})$", out, re.M)
   123          if h is None:
   124              raise ValueError("no decoded audio hash")
   125          hashes.append(h.group(1))
   126      if hashes[0] != hashes[1] or formats[0] != formats[1]:
   127          raise ValueError("delivered audio differs from the independently replayed source and edit")
   128  
   129  
   130  def video_digest(ctx, path):
   131      streams = [s for s in (checklib.probe(ctx, path) or {}).get("streams", []) if s.get("codec_type") == "video"]
   132      if len(streams) != 1 or not streams[0].get("width") or not streams[0].get("height"):
   133          raise ValueError("exactly one decodable video stream is required for lineage")
   134      out = _ff(ctx, ["-v", "error", "-i", path, "-map", "0:v:0", "-pix_fmt", "rgb24", "-fps_mode", "passthrough",
   135                      "-f", "hash", "-hash", "sha256", "-"])
   136      match = re.search(r"^SHA256=([0-9a-f]{64})$", out, re.M)
   137      if match is None:
   138          raise ValueError("no decoded video hash")
   139      return streams[0]["width"], streams[0]["height"], match.group(1)
   140  
   141  
   142  REPLAY = '''import json, os, sys
   143  from pathlib import Path
   144  sys.path.insert(0, sys.argv[1])
   145  from cut import ingest, render, recipes, run, sensitive
   146  from product import render as product, music
   147  def offline(fn):
   148      def call(argv, *args, **kw):
   149          if argv[:2] == ['uv', 'run']:
   150              argv = [sys.executable, *argv[argv.index('python') + 1:]]
   151          elif argv[:3] == ['npx', '--yes', render.cm.HF]:
   152              argv = ['node', os.environ['HG6_HF_BIN'], *argv[3:]]
   153          return fn(argv, *args, **kw)
   154      return call
   155  render.cm.sh = offline(render.cm.sh)
   156  product.procs.run = offline(product.procs.run)
   157  root = Path.cwd()
   158  spec = json.loads((root / 'replay.json').read_text())
   159  out = root / 'out'
   160  out.mkdir()
   161  if spec['pipeline'] == 'cut':
   162      i = ingest.ingest(1, root / 'ingest', root)
   163      edl, inp, red = (spec[k] for k in ('edl', 'inputs', 'redactions'))
   164      plan = render.make_plan(inp['day'], inp['total'], edl, inp['hook'], run.display_question(inp['question']),
   165                              recipe=recipes.selectable_format((inp.get('recipe') or {}).get('id')),
   166                              boxes=bool(inp['script'].get('boxes', spec['lane'] == 'acceptance-01')))
   167      def masker(clip):
   168          return sensitive.apply_masks(clip, root / 'masked.mp4', red['masks']) if red['masks'] else clip
   169      render.render_final(edl, plan, Path(i['video']), Path(i['audio48']), root / 'work', out / 'final-9x16.mp4', masker=masker)
   170      if spec.get('excerpts') is not None:
   171          ivs, _ = run.excerpt_intervals(edl, i['duration_s'])
   172          v = [f"[0:v]trim=start={iv['src_s']:.4f}:end={iv['src_e']:.4f},setpts=PTS-STARTPTS[v{k}]" for k, iv in enumerate(ivs)]
   173          a = [f"[0:a]atrim=start={iv['src_s']:.4f}:end={iv['src_e']:.4f},asetpts=PTS-STARTPTS[a{k}]" for k, iv in enumerate(ivs)]
   174          cat = ''.join(f'[v{k}][a{k}]' for k in range(len(ivs))) + f'concat=n={len(ivs)}:v=1:a=1[v][a]'
   175          full = root / 'excerpts.mp4'
   176          render.cm.ffmpeg(['-i', i['video'], '-filter_complex', ';'.join(v + a + [cat]), '-map', '[v]', '-map', '[a]',
   177                            '-c:v', 'libx264', '-preset', 'fast', '-crf', '16', '-pix_fmt', 'yuv420p', '-r', '30',
   178                            '-c:a', 'aac', '-b:a', '96k', str(full)])
   179          masks = spec['excerpts']['scan']['masks']
   180          masked = sensitive.apply_masks(full, root / 'excerpts-masked.mp4', masks, keep_audio=True) if masks else full
   181          run.make_original_proxy(masked, out / 'original-excerpts-360.mp4')
   182  else:
   183      for aspect, fmt in spec['scenes']['formats'].items():
   184          bed = root / (aspect + '.m4a')
   185          music.build_bed(bed, sum(float(s['dur']) for s in fmt['scenes']), root / 'music')
   186          film = out / fmt['render']['output']
   187          product.render_format(aspect, fmt, film, bed, force=True)
   188  '''
   189  
   190  
   191  def bound_doc(ctx, pack, man, name):
   192      path = pack / name
   193      rows = [e for e in man.get("outputs", []) if isinstance(e, dict) and e.get("path") == name]
   194      if len(rows) != 1 or not ctx.sha(path) or rows[0].get("sha256") != ctx.sha(path):
   195          raise ValueError(f"{name} is missing or changed since the manifest")
   196      doc = ctx.json(path)
   197      if not isinstance(doc, dict):
   198          raise ValueError(f"{name} is not a document")
   199      return doc
   200  
   201  
   202  def native_replay(ctx, pack, man, sources, tmp):
   203      """Replay trusted pipeline code offline; even nested tools can only write scratch."""
   204      if not shutil.which("sandbox-exec"):
   205          raise ValueError("offline render replay requires sandbox-exec")
   206      tmp.mkdir(parents=True)
   207      spec = {"pipeline": man.get("pipeline"), "lane": ctx.O.name}
   208      if spec["pipeline"] == "cut":
   209          src, doc = _source(ctx, pack, man)
   210          if src not in sources:
   211              raise ValueError("cut replay source is not a verified input")
   212          spec.update({k: bound_doc(ctx, pack, man, n) for k, n in
   213                       (("edl", "edl.json"), ("inputs", "inputs.json"), ("redactions", "redactions.json"))})
   214          edl, inp = spec["edl"], spec["inputs"]
   215          if inp.get("source", {}).get("sha256") != ctx.sha(src):
   216              raise ValueError("render inputs do not identify the source")
   217          for sg in edl["segments"]:
   218              if not all(_num(sg.get(k)) for k in ("src_in", "src_out", "out_in", "out_out", "zoom")) \
   219                      or not 0 <= sg["src_in"] < sg["src_out"] or sg["zoom"] <= 0:
   220                  raise ValueError("invalid declared video transformation")
   221          raw = tmp / "assets/raw/day-01"
   222          raw.mkdir(parents=True)
   223          target = raw / ("source" + src.suffix)
   224          shutil.copyfile(src, target)
   225          (raw / "source.json").write_text(json.dumps(dict(doc, file=target.name)))
   226          ex = pack / "original-excerpts-360.mp4"
   227          spec["excerpts"] = bound_doc(ctx, pack, man, "excerpts.json") if ex.is_file() else None
   228          groups = [spec["redactions"]["masks"]] + ([spec["excerpts"]["scan"]["masks"]] if spec["excerpts"] else [])
   229          for masks in groups:
   230              if not isinstance(masks, list):
   231                  raise ValueError("invalid declared masks")
   232              for m in masks:
   233                  box = m.get("box") if isinstance(m, dict) else None
   234                  if not isinstance(box, list) or len(box) != 4 or not all(_num(x) for x in box) \
   235                          or not 0 <= box[0] < box[2] <= 1080 or not 0 <= box[1] < box[3] <= 1920 \
   236                          or not _num(m.get("t0")) or not _num(m.get("t1")) or not 0 <= m["t0"] < m["t1"]:
   237                      raise ValueError("invalid declared mask geometry or time")
   238      elif spec["pipeline"] == "product":
   239          spec["scenes"] = bound_doc(ctx, pack, man, "scenes.json")
   240          for aspect, fmt in spec["scenes"]["formats"].items():
   241              if aspect not in ("16x9", "9x16", "1x1"):
   242                  raise ValueError("unknown product aspect")
   243              name = fmt["render"]["output"]
   244              if not isinstance(name, str) or Path(name).name != name or Path(name).suffix.lower() not in VIDEO:
   245                  raise ValueError("product film must be local to its pack")
   246              for k, sg in enumerate(fmt["scenes"]):
   247                  if sg["kind"] == "hook":
   248                      f = sg.get("footage")
   249                      src = ctx.path(f["files"][aspect] if f else f"{B}/clip.mp4").resolve()
   250                      if src not in sources or not contained(ctx, src) or (f and f.get("sha256") != ctx.sha(src)):
   251                          raise ValueError("product render hook is not a verified input")
   252                      rel = f"assets/hook-{aspect}-{k}.mp4"
   253                      target = tmp / rel
   254                      target.parent.mkdir(exist_ok=True)
   255                      shutil.copyfile(src, target)
   256                      sg["footage"] = {"files": {aspect: rel}, "sha256": ctx.sha(src)}
   257      else:
   258          raise ValueError("no independent video replay for this pipeline")
   259      for name in ("05-brand", "06-templates"):
   260          shutil.copytree(ctx.path(name), tmp / name)
   261      env = {k: str(tmp) for k in ("HOME", "TMPDIR", "XDG_CACHE_HOME", "XDG_CONFIG_HOME")}
   262      cache = next((p for p in (Path(os.environ.get("UV_CACHE_DIR", Path.home()/".cache/uv")),
   263                                Path.home()/"Library/Caches/uv") if p.is_dir()), None)
   264      python = None
   265      for p in ([Path(sys.executable)] + sorted((cache / "environments-v2").glob("*/*/bin/python")) if cache else [Path(sys.executable)]):
   266          if any(all((lib / n).exists() for n in ("PIL", "numpy", "fontTools", "brotli.py"))
   267                 for lib in (p.parent.parent / "lib").glob("python*/site-packages")):
   268              python = p
   269              break
   270      for pkg in sorted((Path.home()/".npm/_npx").glob("*/node_modules/hyperframes/package.json")):
   271          doc = ctx.json(pkg, {}) or {}
   272          if doc.get("version") == "0.9.70":
   273              cli = (pkg.parent / doc["bin"]["hyperframes"]).resolve()
   274              if cli.is_relative_to(pkg.parent.resolve()) and cli.is_file():
   275                  ctx.sha(cli)
   276                  env["HG6_HF_BIN"] = str(cli)
   277                  break
   278      if python is None or "HG6_HF_BIN" not in env:
   279          raise ValueError("installed offline render dependencies are missing")
   280      env.update(ZS_ENGINE_ROOT=str(tmp), ZS_CUT_LANE="acceptance-01", PYTHONDONTWRITEBYTECODE="1",
   281                 UV_OFFLINE="1", UV_PYTHON_DOWNLOADS="never", npm_config_offline="true",
   282                 UV_PYTHON_INSTALL_DIR=str(Path.home()/".local/share/uv/python"),
   283                 PLAYWRIGHT_BROWSERS_PATH=str(Path.home()/"Library/Caches/ms-playwright"))
   284      deny = ''.join(f'(require-not (remote ip "localhost:{port}"))' for port in (8000, 8765, 11434, 11455, 11456, 11458))
   285      profile = tmp / "replay.sb"
   286      profile.write_text('(version 1)(allow default)(deny network*)(deny file-write*)'
   287                         '(allow network-bind network-inbound (local ip "localhost:*"))'
   288                         f'(allow network-outbound (require-all (remote ip "localhost:*"){deny}))'
   289                         f'(allow file-write* (subpath {json.dumps(str(tmp.resolve()))}) (literal "/dev/null"))')

 succeeded in 40ms:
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

 succeeded in 41ms:
03-pipelines/verify/checklib.py:49:def probe(ctx, path) -> dict | None:
03-pipelines/verify/checklib.py:64:def video_stream(pr: dict) -> dict:
03-pipelines/verify/checklib.py:68:def audio_stream(pr: dict) -> dict:
03-pipelines/verify/checklib.py:115:def tempdir(prefix: str = "verify-") -> Path:
03-pipelines/verify/checklib.py:119:def rmtree(p: Path) -> None:
08-audit/findings.jsonl:118:{"fix":"`judge_frames(..., has_audio, meta_problems)` fails the verdict on an audio stream, a wrong size or a wrong duration; `jev-frames.json` and the manifest `hg6` block record `has_audio` and the limits.","id":"P07-B7","package":"P07","severity":"BLOCK","source":"08-audit/reviews/P07-fixes.md","status":"fixed","title":"broll.py:279 audio blocks registration only, not the HG6 verdict","verdict"
08-audit/findings.jsonl:469:{"file":"08-audit/checks/HG6.py","finding_ids":["R512","R139","R688"],"fix":"When a pack's rights declare a filmed or recorded person, the Day 1 frames are asked whether a person looks AI-generated. When the rights say no person was recorded (as today), any person still fails. The Day 1 UI question was not added: the footage is a real terminal screen replay, and HG6 bans generated screens, not cap
08-audit/findings.jsonl:470:{"file":"08-audit/checks/HG6.py","finding_ids":["R694"],"fix":"The manifest, intent and weekly-cap credits must each be a real number (not bool) before they are compared for equality.","id":"P13-HGb-6.2","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-grok-HGb.md","status":"fixed","title":"Missing credits compare equal (None == None == None)","verdict":"Real"
08-audit/findings.jsonl:471:{"file":"08-audit/checks/HG6.py","finding_ids":["R137","R328","R510"],"fix":"Five frames spread over each generated clip are now decoded from clip.mp4 into a temp folder with ffmpeg. A failed decode fails the part, and each frame gets a fresh person-and-UI Jev call. The recorded-frame part also fails a missing png_sha256.","id":"P13-HGb-6.3","package":"P13","severity":"BLOCK","source":"08-audit/ch
08-audit/findings.jsonl:472:{"file":"08-audit/checks/HG6.py","finding_ids":["R689","R138","R329"],"fix":"The check now scans every generated clip under assets/generated (a folder with job.json) on 5 decoded frames, and every Day 1 version on 4 frames. Every Higgsfield job named in any manifest under O must be one of the scanned clips. Product films and stills are code-rendered with real dashboard captures; their only generat
08-audit/findings.jsonl:473:{"file":"08-audit/checks/HG6.py","finding_ids":["R340","R695"],"fix":"Positive markers are now matched (synthetic voice, text-to-speech, TTS, ElevenLabs, AI narration, cloned voice and similar), after negated phrases ('no synthetic voice') are removed. Each postable Day 1 final is probed with ffprobe; one with an audio stream must state a recorded voice in its rights line. The credits None case is
08-audit/findings.jsonl:474:{"file":"08-audit/checks/HG6.py","finding_ids":["R140"],"fix":"The cut pipeline now measures audio provenance (cut/provenance.py): the 20 ms loudness envelope of the source audio is correlated (Pearson, best lag within 0.25 s) with the synthetic master (macOS say) recorded in assets/raw/day-01/source.json, the master's sha256 is checked, and the result is written to render.json (audio_provenance).
08-audit/findings.jsonl:475:{"file":"08-audit/checks/HG6.py","finding_ids":["R515"],"fix":"HG6 bans generated voice in shipped files. A pack marked postable false is an internal_rehearsal, not shipped, which matches RUBRIC.md's rehearsal labelling. Requiring no TTS there would fail the designed acceptance-01 rehearsal.","id":"P13-HGb-6.7","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-

 succeeded in 54ms:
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
/bin/zsh -lc 'ls 08-audit/gate-tests 08-audit/checks/reviews 03-pipelines/cut/tests 03-pipelines/product/tests' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
03-pipelines/cut/tests:
__init__.py
__pycache__
test_assemble.py
test_core.py
test_provenance.py
test_recipes.py
test_review_fixes.py
test_zab68_end_question.py
test_zab68_privacy.py

03-pipelines/product/tests:
__init__.py
__pycache__
test_claimcheck.py
test_gates.py
test_product.py

08-audit/checks/reviews:
A1.json
A2.json
A3.json
A4.json
B1.json
B2.json
B3.json
B4.json
B5.json
C1.json
C2.json
C3.json
C4.json
D1.json
D2.json
D3.json
D4.json
D5.json
D6.json
D7.json
D8.json
E1.json
E2.json
E3.json
E4.json
F1.json
F2.json
G1.json
G2.json
H1.json
H2.json
HG1.json
HG2.json
HG3.json
HG4.json
HG5.json
HG6.json
HG7.json
HG8.json
HG9.json
I1.json
I2.json
I3.json
I4.json
J1.json
K1.json
_core.json
transcripts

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
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 08-audit/checks/HG6.py 691 853' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 03-pipelines/verify/daylib.py 1 130' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 03-pipelines/verify/checklib.py 1 130' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc "python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py --grep 'HG6|hg6|generated|sandbox-exec|REPLAY' 03-pipelines/cut/tests/*.py 03-pipelines/product/tests/*.py" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 33ms:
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

 succeeded in 76ms:
     1  """Shared helpers for the check files in 08-audit/checks/. Everything here reads; nothing writes engine data.
     2  
     3  The helpers re-measure from the bytes (ffprobe, ffmpeg ebur128, hashes) so a check does not rest only on a pipeline's own
     4  report of itself.
     5  """
     6  from __future__ import annotations
     7  
     8  import json
     9  import re
    10  import shutil
    11  import statistics
    12  import sys
    13  import tempfile
    14  from pathlib import Path
    15  
    16  PART = re.compile(r"^\s*\[?(PASS|FAIL|FAILED|WARN|OK|ok|pass|fail)\]?(?:\s*[:\-]?\s+(.*))?\s*$")
    17  
    18  
    19  class MeasureError(RuntimeError):
    20      """A measurement command failed (missing file, non-zero exit, timeout). Raised so the check scores 0 instead of reading
    21      an empty result as a clean one."""
    22  
    23  
    24  def parts(cmd, *, warn_ok: bool = True) -> list[tuple[str, bool, str]]:
    25      """`PASS name` / `FAIL name` lines of a command's output as (name, ok, detail); an indented line after is its detail.
    26      A command that failed (non-zero exit, timeout) or printed no part line adds a failing part."""
    27      out: list[tuple[str, bool, str]] = []
    28      lines = cmd.lines()
    29      for i, ln in enumerate(lines):
    30          m = PART.match(ln)
    31          if not m:
    32              continue
    33          tag, name = m.group(1).upper(), (m.group(2) or "").strip() or "(unnamed)"
    34          if tag == "WARN" and not warn_ok:
    35              ok = False
    36          else:
    37              ok = tag in ("PASS", "OK", "WARN")
    38          detail = ""
    39          if i + 1 < len(lines) and lines[i + 1].startswith((" ", "\t")) and not PART.match(lines[i + 1]):
    40              detail = lines[i + 1].strip()
    41          out.append((name[:140], ok, detail[:240]))
    42      if not out:
    43          out.append(("the command printed PASS/FAIL lines", False, f"no part line; exit {cmd.rc}"))
    44      if not cmd.ok:
    45          out.append(("the command finished with exit 0", False, f"exit {cmd.rc}{' (timed out)' if cmd.timed_out else ''}"))
    46      return out
    47  
    48  
    49  def probe(ctx, path) -> dict | None:
    50      """ffprobe the file ourselves (not the pipeline's report)."""
    51      p = ctx.path(path)
    52      if not p.is_file():
    53          return None
    54      ctx.sha(p)
    55      c = ctx.sh(["ffprobe", "-v", "error", "-print_format", "json", "-show_format", "-show_streams", str(p)], timeout=120)
    56      if not c.ok:
    57          return None
    58      try:
    59          return json.loads(c.out[c.out.find("{"):])
    60      except ValueError:
    61          return None
    62  
    63  
    64  def video_stream(pr: dict) -> dict:
    65      return next((s for s in pr.get("streams", []) if s.get("codec_type") == "video"), {})
    66  
    67  
    68  def audio_stream(pr: dict) -> dict:
    69      return next((s for s in pr.get("streams", []) if s.get("codec_type") == "audio"), {})
    70  
    71  
    72  def fps(stream: dict) -> float | None:
    73      try:
    74          a, b = str(stream.get("avg_frame_rate", "0/1")).split("/")
    75          return int(a) / int(b) if int(b) else None
    76      except (ValueError, ZeroDivisionError):
    77          return None
    78  
    79  
    80  def loudness(ctx, path) -> dict | None:
    81      """Integrated loudness (LUFS) and true peak (dBTP) measured from the file with ffmpeg ebur128."""
    82      p = ctx.path(path)
    83      if not p.is_file():
    84          return None
    85      ctx.sha(p)
    86      c = ctx.sh(["ffmpeg", "-nostats", "-hide_banner", "-i", str(p), "-vn", "-af", "ebur128=peak=true", "-f", "null", "-"], timeout=300)
    87      if not c.ok:
    88          return None
    89      tail = c.out[c.out.rfind("Summary:"):] if "Summary:" in c.out else ""
    90      i = re.search(r"I:\s+(-?[\d.]+)\s+LUFS", tail)
    91      tp = re.search(r"Peak:\s+(-?[\d.]+)\s+dBFS", tail[tail.find("True peak"):] if "True peak" in tail else "")
    92      if not i:
    93          return None
    94      return {"lufs": float(i.group(1)), "true_peak": float(tp.group(1)) if tp else None}
    95  
    96  
    97  def detect(ctx, path, filt: str, rx: str, timeout: int = 300) -> list[str]:
    98      """Run an ffmpeg detection filter (blackdetect, freezedetect, silencedetect) and return the matching lines. An empty
    99      list means the filter ran over the whole file and found nothing; a missing file or a failed run raises MeasureError."""
   100      p = ctx.path(path)
   101      if not p.is_file():
   102          raise MeasureError(f"{filt.split('=')[0]}: {ctx.rel(p)} does not exist")
   103      ctx.sha(p)
   104      flag = "-vf" if filt.split("=")[0] in ("blackdetect", "freezedetect") else "-af"
   105      c = ctx.sh(["ffmpeg", "-nostats", "-hide_banner", "-i", str(p), flag, filt, "-f", "null", "-"], timeout=timeout)
   106      if not c.ok:
   107          raise MeasureError(f"{filt.split('=')[0]} on {ctx.rel(p)} failed: exit {c.rc}; {c.out.strip()[-200:]}")
   108      return [ln for ln in c.lines() if re.search(rx, ln)]
   109  
   110  
   111  def median(xs):
   112      return statistics.median(xs) if xs else None
   113  
   114  
   115  def tempdir(prefix: str = "verify-") -> Path:
   116      return Path(tempfile.mkdtemp(prefix=prefix))
   117  
   118  
   119  def rmtree(p: Path) -> None:
   120      shutil.rmtree(p, ignore_errors=True)
   121  
   122  
   123  def qc_checks(qc: dict, *rubrics: str) -> list[dict]:
   124      """Entries of a qc.json whose rubric code is in `rubrics` (D1..D6)."""
   125      return [c for c in qc.get("checks", []) if c.get("rubric") in rubrics]
   126  
   127  
   128  def qc_ok(qc: dict, *rubrics: str) -> tuple[bool, list[str]]:
   129      es = qc_checks(qc, *rubrics)
   130      bad = [f"{c.get('id')}: {c.get('detail')}" for c in es if not c.get("pass")]

 succeeded in 75ms:
03-pipelines/cut/tests/test_provenance.py:1:"""Audio provenance (HG6, P13-HGb-6.6): the measured match must say synthetic for the master's own audio and unmatched for any other audio."""

 succeeded in 110ms:
   691              g, job = found
   692              intent = ctx.json(g / "intent.json", {}) or {}
   693              prompt, credits = h.get("prompt"), h.get("credits")
   694              ok = (isinstance(prompt, str) and bool(prompt.strip()) and prompt == (job.get("params") or {}).get("prompt")
   695                    and _num(credits) and credits >= 0 and credits == intent.get("credits"))
   696              if not ok:
   697                  bad.append(f"{ctx.rel(p)}: job ID, numeric cost, prompt or clip bytes disagree with job/intent")
   698          if p not in output_manifests:
   699              if (ctx.json(p.parent / "job.json", {}) or {}).get("id") not in refs:
   700                  bad.append(f"{ctx.rel(p)}: generated manifest omits its own job")
   701              continue
   702          used, sources = set(), set()
   703          for e in (man.get("inputs") or []) + (man.get("hook_media") or []):
   704              if not isinstance(e, dict):
   705                  bad.append(f"{ctx.rel(p)}: malformed generated-use evidence")
   706                  continue
   707              entry_jobs = set(by_sha.get(e.get("sha256"), set()))
   708              if e.get("asset_id") in by_asset:
   709                  entry_jobs.add(by_asset[e["asset_id"]])
   710              name = e.get("path") or e.get("file")
   711              if isinstance(name, str) and name:
   712                  src = (ctx.root if e in (man.get("hook_media") or []) else p.parent) / name
   713                  entry_jobs.update(by_sha.get(ctx.sha(src), set()))
   714                  for g in gens:
   715                      if src.resolve() == clips[g].resolve():
   716                          entry_jobs.add((ctx.json(g / "job.json", {}) or {}).get("id"))
   717                  if moving_image(src, checklib.probe(LocalProbe(ctx), src)) or entry_jobs:
   718                      if not contained(ctx, src) or not ctx.sha(src) or ctx.sha(src) != e.get("sha256"):
   719                          bad.append(f"{ctx.rel(p)}: video input is missing, outside the engine/assets root or changed")
   720                      elif not entry_jobs:
   721                          try:
   722                              recorded, _ = _source(ctx, p.parent, man)
   723                              if recorded != src.resolve():
   724                                  raise ValueError("video input is not the verified source footage")
   725                              sources.add(recorded)
   726                          except (ValueError, OSError, TypeError):
   727                              bad.append(f"{ctx.rel(p)}: video input has no verified source/job lineage")
   728              if any(j in by_id and e.get("sha256") != ctx.sha(clips[by_id[j][0]]) for j in entry_jobs):
   729                  bad.append(f"{ctx.rel(p)}: shipped generated input hash disagrees with its job")
   730              for j in entry_jobs:
   731                  if j in by_id and contained(ctx, clips[by_id[j][0]]) and e.get("sha256") == ctx.sha(clips[by_id[j][0]]):
   732                      sources.add(clips[by_id[j][0]].resolve())
   733              used.update(entry_jobs)
   734          rights = ctx.json(p.parent / "rights.json", {}) or man.get("rights") or {}
   735          used.update(rights.get("job_ids") or [])
   736          if not used <= refs:
   737              bad.append(f"{ctx.rel(p)}: shipped generated uses lack matching job references")
   738          lineage[p.parent] = sources
   739      work = checklib.tempdir("hg6-video-")
   740      verified, renders, pending = set(), {}, set()
   741  
   742      def prove(path):
   743          nonlocal by_video
   744          if path in verified:
   745              return
   746          if path in pending:
   747              raise ValueError("cyclic video provenance")
   748          pending.add(path)
   749          sha, pack = ctx.sha(path), owner(ctx, path)
   750          man = (ctx.json(pack / "manifest.json", {}) or {}) if pack else {}
   751          outputs = [e for e in man.get("outputs", []) if isinstance(e, dict) and isinstance(e.get("path"), str)
   752                     and (pack / e["path"]).resolve() == path.resolve()]
   753          if ctx.root.resolve() not in path.resolve().parents or len(outputs) != 1 or not sha or outputs[0].get("sha256") != sha:
   754              raise ValueError("shipped video lacks a contained, uniquely hashed output")
   755          jobs, derived = by_sha.get(sha, set()), False
   756          if not jobs:
   757              if by_video is None:
   758                  by_video = {}
   759                  for g in gens:
   760                      by_video.setdefault(digest(clips[g]), set()).update(by_sha.get(ctx.sha(clips[g]), set()))
   761              jobs = by_video.get(digest(path), set())
   762          derived = bool(jobs) or any(sha == ctx.sha(src) or digest(path) == digest(src) for src in lineage.get(pack, set()))
   763          refs = {h.get("job_id") for h in man.get("higgsfield", []) if isinstance(h, dict)}
   764          if not jobs <= refs:
   765              raise ValueError("shipped generated clip has no owning job reference")
   766          if not derived:
   767              pipeline, film = man.get("pipeline"), None
   768              if pipeline == "cut" and path == pack / "proxy-480.mp4":
   769                  film = pack / "final-9x16.mp4"
   770              elif pipeline == "product":
   771                  scenes = bound_doc(ctx, pack, man, "scenes.json")
   772                  matches = [f for f in scenes["formats"].values() if path.name == f.get("render", {}).get("proxy", {}).get("file")]
   773                  if len(matches) == 1:
   774                      film = pack / matches[0]["render"]["output"]
   775                      if film.parent != pack or path.parent != pack:
   776                          raise ValueError("product proxy/film is outside its pack")
   777              if film:
   778                  prove(film)
   779                  expected = work / f"proxy-{len(verified)}.mp4"
   780                  replay_proxy(ctx, film, expected, pipeline)
   781              else:
   782                  if pack not in renders:
   783                      renders[pack] = None
   784                      renders[pack] = native_replay(ctx, pack, man, lineage.get(pack, set()), work / f"render-{len(renders)}")
   785                  if renders[pack] is None:
   786                      raise ValueError("independent video replay failed for this pack")
   787                  expected = renders[pack] / path.relative_to(pack)
   788              if digest(expected) != digest(path):
   789                  raise ValueError("shipped video differs from independent edit/render replay")
   790          pending.remove(path)
   791          verified.add(path)
   792  
   793      try:
   794          for path, pr in media_inventory(ctx) if media is None else media:
   795              if moving_image(path, pr):
   796                  try:
   797                      prove(path)
   798                  except Exception as exc:
   799                      bad.append(f"{ctx.rel(path)}: {type(exc).__name__}: {str(exc)[:160]}")
   800      finally:
   801          checklib.rmtree(work)
   802      return ("every generated clip and shipped use has a numeric cost and prompt consistent with its job, intent and manifest references",
   803              shipped >= 1 and not bad, f"{n} records ({shipped} shipped); invalid {bad[:4]}")
   804  
   805  
   806  def run(ctx):
   807      parts = []
   808      man = ctx.json(f"{B}/manifest.json", {}) or {}
   809      jf = ctx.json(f"{B}/jev-frames.json", {}) or {}
   810      job = ctx.json(f"{B}/job.json", {}) or {}
   811      intent = ctx.json(f"{B}/intent.json", {}) or {}
   812      cap = ctx.json(f"{B}/weekly-cap.json", {}) or {}
   813      clip_sha = ctx.sha(f"{B}/clip.mp4")
   814      parts.append(("the b-roll clip's bytes match the Jev frame record and the intent record", bool(clip_sha) and jf.get("clip_sha256") == clip_sha == intent.get("clip_sha256"), f"clip {str(clip_sha)[:12]}"))
   815      frames = jf.get("frames", [])
   816      drift = [f.get("file") for f in frames if not f.get("png_sha256") or ctx.sha(f"{B}/frames/{f.get('file')}") != f.get("png_sha256")]
   817      worst = max([f.get("person", 1) for f in frames] + [0]), max([f.get("ui", 1) for f in frames] + [0]), min([f.get("scene", 0) for f in frames] + [1])
   818      parts.append(("recorded Jev frame scan: 5 frames, each re-hashes, person 0.2 or less, UI 0.2 or less, scene 0.5 or more",
   819                    len(frames) >= 5 and not drift and worst[0] <= 0.2 and worst[1] <= 0.2 and worst[2] >= 0.5, f"{len(frames)} frames; changed {drift}; worst person {worst[0]}, ui {worst[1]}, scene min {worst[2]}"))
   820      pr = checklib.probe(ctx, f"{B}/clip.mp4") or {}
   821      streams = [s.get("codec_type") for s in pr.get("streams", [])]
   822      parts.append(("the clip has no audio stream (no generated voice), checked with ffprobe here", streams == ["video"], str(streams)))
   823      h = (man.get("higgsfield") or [{}])[0]
   824      prompt = (job.get("params") or {}).get("prompt", "")
   825      parts.append(("the generated clip names its job ID, cost and prompt, and the job record, intent and manifest agree",
   826                    bool(h.get("job_id")) and h.get("job_id") == job.get("id") == intent.get("job_id") == cap.get("job_id") and _num(h.get("credits")) and _num(intent.get("credits")) and _num(cap.get("measured_credits")) and h.get("credits") == intent.get("credits") == cap.get("measured_credits")
   827                    and bool(prompt) and h.get("prompt") == prompt and hashlib.sha256(prompt.encode()).hexdigest() == intent.get("prompt_sha256") and "no people" in prompt.lower(),
   828                    f"job {h.get('job_id')}, {h.get('credits')} credits, prompt {len(prompt)} chars"))
   829      media = media_inventory(ctx)
   830      tmp = checklib.tempdir("hg6-")
   831      try:
   832          parts.extend(visual_parts(ctx, tmp, media))
   833          parts.append(job_part(ctx, generated(ctx), media))
   834      finally:
   835          checklib.rmtree(tmp)
   836      voice = []
   837      for v in daylib.versions(ctx):
   838          m = ctx.json(daylib.rel(v, "manifest.json"), {}) or {}
   839          r = ctx.json(daylib.rel(v, "rights.json"), {}) or {}
   840          decl = " ".join(str(r.get(k, "")) for k in ("ai_disclosure", "source", "licence"))
   841          synth = bool(TTS.search(NEG.sub("", decl)))
   842          if synth and not (m.get("ai_generated") is True and m.get("postable") is False):
   843              voice.append(f"{v}: synthetic voice not declared or postable")
   844          if m.get("postable") is not False:
   845              au = checklib.audio_stream(checklib.probe(ctx, daylib.rel(v, "final-9x16.mp4")) or {})
   846              if au and (synth or not (REAL_VOICE.search(decl) or recorded_phone(ctx, ctx.path(daylib.rel(v)), m, r))):
   847                  voice.append(f"{v}: postable with audio and no recorded-voice line")
   848      parts.append(("a pack with a synthetic voice declares it (ai_generated true) and is marked not postable; a postable pack with audio states a recorded voice", not voice, f"{voice[:3]}"))
   849      parts.extend(provenance_parts(ctx, media))
   850      for v in daylib.versions(ctx):
   851          ap = [e for e in checklib.qc_checks(daylib.qc_for(ctx, v), "D6") if e.get("id") == "rules.ai_person"]
   852          parts.append((f"{v} qc.json rule 'no AI-generated person' (Jev, rules.ai_person) passes", bool(ap) and all(e.get("pass") for e in ap), str(ap[0].get("value")) if ap else "no entry"))
   853      return ctx.all_of(parts)

codex
The tracked HG6 findings are marked fixed. I’m checking the new replay paths against the render code to see whether valid footage passes and unverified media can still get through.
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
/bin/zsh -lc 'ls 07-outputs/acceptance-01/product 07-outputs/acceptance-01/day01 08-audit/gate-tests/fixes' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
07-outputs/acceptance-01/day01:
approval-demo.json
change-request-v2.json
change-request-v3.json
human-open.json
recovery-test.json
seeded
seeded-tests.json
v1
v2
v3

07-outputs/acceptance-01/product:
HUMAN-needed.json
capture
claimcheck.json
claims.md
fidelity.md
film-16x9.mp4
film-16x9.vtt
film-1x1.mp4
jev-frames
jev.json
manifest.json
proxy-16x9.mp4
proxy-1x1.mp4
proxy-9x16.mp4
rights.json
scenes.json
v2
vertical-9x16.mp4

08-audit/gate-tests/fixes:
__pycache__
test_a3_artifact_manifests.py
test_a3_directory_symlinks.py
test_a3_discovery.py
test_a3_versions_and_rights.py
test_a4_acceptance.py
test_a4_fallback_and_hex.py
test_a4_hidden_html_and_id_boundaries.py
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
test_c1_iterative_passage_count.py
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
test_c3_isolated_measurement_and_camera_types.py
test_c3_masked_text_and_empty_overlays.py
test_c3_obscuration_columns_weekdays.py
test_c3_paint_consent_hours.py
test_c3_sol_findings.py
test_c3_values_and_inline_layout.py
test_c4_followup_regressions.py
test_c4_idna_and_destinations.py
test_c4_markers_and_inline_text.py
test_c4_painted_ranks.py
test_c4_params_contents_card.py
test_c4_sol_findings.py
test_d1_captured_scene_text.py
test_d1_logos_and_vtt.py
test_d1_scan_budget.py
test_d1_sol_findings.py
test_d1_video_stream_coverage.py
test_d1_watermark_context.py
test_d2_audio_coverage.py
test_d2_colour_and_silence.py
test_d2_sample_timing_and_quiet_splices.py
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
test_d7_ease_sinks.py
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
test_e4_probe_policy_probabilities.py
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
test_f1_scoring_calls_and_semantic_alt.py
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
test_hg1_axios_defaults_and_jsx.py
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
test_hg4_expression_state_and_unpacking.py
test_hg4_findings.py
test_hg4_inheritance_mutations_shell_policy.py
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
test_hg6_byte_inventory_and_replay_defaults.py
test_hg6_inventory_replay_assets.py
test_hg6_scope_and_derivation.py
test_hg6_sol_findings.py
test_hg6_video_lineage.py
test_hg7_acceptance.py
test_hg7_embedded_prices_and_text_deliverables.py
test_hg7_inventory_and_silent_video.py
test_hg7_labels_and_speech.py
test_hg7_render_stream_channel_findings.py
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
test_i1_sealing_discovery_and_chunks.py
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
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 03-pipelines/cut/ingest.py 1 260' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 03-pipelines/product/render.py 1 280' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc "python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py --grep 'def (make_proxy|make_original_proxy|render_final|assemble_audio|loudnorm)|audio_until|recipe|music|footage' 03-pipelines/cut/render.py 03-pipelines/cut/run.py" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 03-pipelines/cut/tests/test_provenance.py' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 9ms:
03-pipelines/cut/render.py:1:"""From an EDL to pixels and sound: assemble the cut footage, cut and normalise the audio, build the daily-v1
03-pipelines/cut/render.py:4:The daily-v1 build only takes footage that lives inside its own folder and strips its audio, so the build runs
03-pipelines/cut/render.py:5:without footage and this module adds the footage layer and a lighter scrim to the built project (the template
03-pipelines/cut/render.py:30:# 0.0207 or less for 4.5:1, which a .93 scrim over bright footage did not give (one sampled frame measured 4.06:1).
03-pipelines/cut/render.py:33:# ---- footage + audio -------------------------------------------------------------------------
03-pipelines/cut/render.py:54:def assemble_audio(edl: dict, src: Path, dst: Path) -> Path:
03-pipelines/cut/render.py:59:        end = sg.get("audio_until", sg["src_out"])
03-pipelines/cut/render.py:76:def loudnorm(src: Path, dst: Path, *, tp: float = LOUD_TP, i: float = LOUD_I) -> dict:
03-pipelines/cut/render.py:122:def make_plan(day: int, total: int, edl: dict, hook: str, question: str, recipe: dict | None = None,
03-pipelines/cut/render.py:135:    if recipe and recipe["id"] != "daily":
03-pipelines/cut/render.py:136:        from . import recipes as rcp
03-pipelines/cut/render.py:138:                "recipe": recipe["id"], "blocks": rcp.plan_blocks(recipe, dur=dur, last_cue_e=last_cue, q_start=q_start, question=question)}
03-pipelines/cut/render.py:194:def build_project(plan: dict, footage: Path, workdir: Path) -> Path:
03-pipelines/cut/render.py:195:    """daily-v1 build.py (a uv child with Pillow) writes the project; then the footage layer goes in."""
03-pipelines/cut/render.py:206:    (out / "footage").mkdir(exist_ok=True)
03-pipelines/cut/render.py:207:    shutil.copyfile(footage, out / "footage" / "clip.mp4")
03-pipelines/cut/render.py:214:    video = (f'  <video id="footage" class="clip" src="footage/clip.mp4" data-start="0" data-duration="{plan["duration"]:g}" '
03-pipelines/cut/render.py:220:    if 'id="footage"' in html:
03-pipelines/cut/render.py:221:        raise cm.CutError("daily-v1 index.html already holds a footage layer")
03-pipelines/cut/render.py:338:def render_final(edl: dict, plan: dict, src_video: Path, src_audio: Path, workdir: Path, final: Path, *, masker=None) -> dict:
03-pipelines/cut/render.py:346:    clip = assemble_video(edl, src_video, workdir / "footage-cut.mp4")
03-pipelines/cut/render.py:348:        clip = masker(clip)           # sensitive-scan masks go over the footage before the overlays are composed
03-pipelines/cut/render.py:375:def make_proxy(final: Path, dst: Path, *, max_bytes: int = 4_000_000) -> Path:
03-pipelines/cut/run.py:1:"""The cut pipeline end to end: footage in, a review pack out (SPEC 3.4).
03-pipelines/cut/run.py:12:  * `inputs.json` holds only the picked takes, never the whole transcript or the unmasked original footage: the pack goes to
03-pipelines/cut/run.py:36:from . import recipes as rcp
03-pipelines/cut/run.py:95:    say("transcribing the footage (whisper large-v3-turbo, one run per utterance)")
03-pipelines/cut/run.py:175:    Refused otherwise, with the measured value: a tighter opening than the footage allows needs a new take, not a looser check."""
03-pipelines/cut/run.py:263:def make_original_proxy(src: Path, dst: Path, *, keep_audio: bool = True) -> Path:
03-pipelines/cut/run.py:264:    """360x640 at 110 kbps, so the review page loads fast. Used on the already-masked excerpts, never on raw footage."""
03-pipelines/cut/run.py:302:    """The only original footage the pack carries: a few seconds each side of every cut, scanned and masked at full size like
03-pipelines/cut/run.py:330:    """A cut may be posted only when it is not a rehearsal and the footage record holds the speaker's consent."""
03-pipelines/cut/run.py:339:            raise cm.CutError(f"no take {tid}: the footage has {sorted(x['id'] for x in tks if x['line'] == ln)} for {ln}")
03-pipelines/cut/run.py:366:                cm.require_private_lane("cut of real footage")
03-pipelines/cut/run.py:400:            # new footage: the old take picks and restore points describe other audio, so choose again and drop them
03-pipelines/cut/run.py:402:            say("the footage changed since the base version: new transcript and take choice, restore requests dropped")
03-pipelines/cut/run.py:423:        # the edit recipe (cut/recipes.py, PLAYBOOK.md section 2): daily unless the run or a revision named another format
03-pipelines/cut/run.py:424:        rov = ov.get("recipe") or {}
03-pipelines/cut/run.py:429:                                                   ladder_line=rov.get("ladder_line") or (script.get("recipe") or {}).get("ladder_line"),
03-pipelines/cut/run.py:431:            say(f"recipe {rec['id']}: ladder line {ladder_line}, rungs {[t for t in seq if by_id[t]['line'] == ladder_line]}")
03-pipelines/cut/run.py:441:        plan = rnd.make_plan(int(day), int(script.get("total", 66)), edl, hook, display_question(q_line["text"]), recipe=rec,
03-pipelines/cut/run.py:450:                  "recipe": rcp.record(rec, ladder_line=ladder_line, sequence=seq),
03-pipelines/cut/run.py:465:            say("sensitive scan of the cut footage (OCR, patterns, Jev)")
03-pipelines/cut/run.py:466:            out, s1, masks, _last = sens.mask_loop(clip, work, work / "footage-masked.mp4", handle=h)
03-pipelines/cut/run.py:534:    for f, role in ((raw / i["file"], "source-footage"), (raw / "script.json", "script")):
03-pipelines/cut/run.py:551:                "postable_why": ("footage is not a rehearsal and consent is recorded in source.json" if postable else
03-pipelines/cut/run.py:562:def run_day(day, *, root: Path | None = None, ask: bool = True, recipe: str | None = None, ladder_line: str | None = None,
03-pipelines/cut/run.py:564:    rec = rcp.selectable_format(recipe)                      # an unknown or unbuilt recipe stops before any work
03-pipelines/cut/run.py:565:    ov = {"recipe": {"id": rec["id"], **({"ladder_line": ladder_line.upper()} if ladder_line else {})}} if rec["id"] != rcp.DEFAULT else None
03-pipelines/cut/run.py:577:           decide: list[str] | None = None, recipe: str | None = None, ladder_line: str | None = None) -> dict:
03-pipelines/cut/run.py:603:        base_rec = base.get("overrides", {}).get("recipe")
03-pipelines/cut/run.py:604:        if recipe or ladder_line:
03-pipelines/cut/run.py:605:            rid = rcp.selectable_format(recipe or (base_rec or {}).get("id"))["id"]
03-pipelines/cut/run.py:607:            ov["recipe"] = {"id": rid, **({"ladder_line": ll} if ll else {})}
03-pipelines/cut/run.py:609:            ov["recipe"] = base_rec                          # a revision keeps the base version's format
03-pipelines/cut/run.py:610:        recipe_changed = (ov.get("recipe") or {"id": "daily"}) != (base_rec or {"id": "daily"})
03-pipelines/cut/run.py:612:                   or ov["decisions"] != base.get("overrides", {}).get("decisions", []) or recipe_changed or new_tight
03-pipelines/cut/run.py:689:    rdoc = inp.get("recipe") or {}

 succeeded in 24ms:
     1  """Step 1: take the raw footage in, prove it is the file the source record names, and make the audio the later steps read.
     2  
     3  The source is never written. Its sha256 is checked against `source.json` and stored in `inputs.json`, so a changed
     4  byte is caught. Footage that is already 1080x1920 H.264 30 fps with 48 kHz mono AAC is used as it is; anything else is
     5  normalised once into the work folder (the original stays).
     6  """
     7  from __future__ import annotations
     8  
     9  import json
    10  import shutil
    11  from pathlib import Path
    12  
    13  from _lib import atomic
    14  from _lib.hashing import sha256_file
    15  
    16  from . import common as cm
    17  
    18  WANT = {"codec_name": "h264", "width": 1080, "height": 1920, "pix_fmt": "yuv420p"}
    19  
    20  
    21  def _video_ok(info: dict) -> bool:
    22      v = next((s for s in info["streams"] if s["codec_type"] == "video"), None)
    23      a = next((s for s in info["streams"] if s["codec_type"] == "audio"), None)
    24      if not v or not a:
    25          return False
    26      fps = v.get("r_frame_rate", "0/1").split("/")
    27      ok_fps = len(fps) == 2 and float(fps[1] or 1) and abs(float(fps[0]) / float(fps[1]) - cm.FPS) < 0.01
    28      return (all(v.get(k) == x for k, x in WANT.items()) and ok_fps and a.get("codec_name") == "aac"
    29              and str(a.get("sample_rate")) == str(cm.SR) and int(a.get("channels", 0)) == 1)
    30  
    31  
    32  HDR_TRANSFERS = {"smpte2084", "arib-std-b67"}
    33  
    34  
    35  def hdr_reason(info: dict) -> str | None:
    36      """Why footage is HDR (or wide-gamut 10-bit), or None. Scaling HDR to SDR with a plain filter gives grey, washed-out
    37      pictures, so the engine refuses it and says how to film it again."""
    38      v = next((s for s in info["streams"] if s["codec_type"] == "video"), None)
    39      if not v:
    40          return None
    41      if v.get("color_transfer") in HDR_TRANSFERS:
    42          return f"transfer {v['color_transfer']}"
    43      if v.get("color_primaries") == "bt2020" and "10" in str(v.get("pix_fmt", "")):
    44          return "bt2020 10-bit"
    45      return None
    46  
    47  
    48  HDR_HELP = ("The footage is HDR ({why}). Film again with HDR off: iPhone Settings > Camera > Record Video > turn off HDR Video "
    49              "(or choose 1080p at 30 fps, 'Most Compatible'). The engine will not guess a colour conversion.")
    50  
    51  
    52  def ingest(day, work: Path, root: Path | None = None) -> dict:
    53      raw = cm.raw_dir(day, root)
    54      src_doc = json.loads((raw / "source.json").read_text())
    55      src = raw / src_doc["file"]
    56      if not src.exists():
    57          raise cm.CutError(f"source footage {src} is missing")
    58      sha = sha256_file(src)
    59      if src_doc.get("sha256") and sha != src_doc["sha256"]:
    60          raise cm.CutError(f"{src.name} changed since it was recorded in source.json (sha256 {sha[:12]} != {src_doc['sha256'][:12]}). "
    61                            "Raw footage is never edited; run `engine cut swap-footage` for new footage.")
    62      work.mkdir(parents=True, exist_ok=True)
    63      info = cm.probe(src)
    64      why = hdr_reason(info)
    65      if why:
    66          raise cm.CutError(HDR_HELP.format(why=why))
    67      video, normalised = src, False
    68      if not _video_ok(info):
    69          video = work / "normalised.mp4"
    70          cm.ffmpeg(["-i", str(src), "-vf", "scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,fps=30,setsar=1",
    71                     "-c:v", "libx264", "-preset", "medium", "-crf", "14", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k",
    72                     "-ar", str(cm.SR), "-ac", "1", str(video)], timeout=1800)
    73          normalised = True
    74      a48 = work / "src-audio.wav"
    75      if not a48.exists():
    76          cm.ffmpeg(["-i", str(video), "-vn", "-ac", "1", "-ar", str(cm.SR), "-c:a", "pcm_s16le", str(a48)])
    77      a16 = cm.to_wav16(video, work / "src-16k.wav")
    78      doc = {"video": str(video), "audio48": str(a48), "wav16": str(a16), "sha256": sha, "file": src_doc["file"],
    79             "kind": src_doc["kind"], "duration_s": round(cm.duration(src), 3), "normalised": normalised, "source": src_doc}
    80      atomic.atomic_write_json(work / "ingest.json", {k: v for k, v in doc.items() if k != "source"})
    81      return doc
    82  
    83  
    84  def swap_footage(clip: Path, day, script: Path | None, root: Path | None = None, consent: str | None = None,
    85                   consent_verified: bool = False) -> dict:
    86      """`engine cut swap-footage`: put phone footage in as the day's source. The old rehearsal files stay beside it.
    87      `consent` is a reference only: free text on the command line never makes footage postable. Only a caller that checked
    88      each person's recorded consent (assemble, against rights.json) passes consent_verified=True."""
    89      raw = cm.raw_dir(day, root)
    90      if not clip.exists():
    91          raise cm.CutError(f"{clip} does not exist")
    92      info = cm.probe(clip)
    93      if not any(s["codec_type"] == "video" for s in info["streams"]):
    94          raise cm.CutError(f"{clip} has no video stream")
    95      why = hdr_reason(info)
    96      if why:
    97          raise cm.CutError(HDR_HELP.format(why=why))
    98      cm.require_private_lane("swap-footage")
    99      raw.mkdir(parents=True, exist_ok=True)
   100      dst = raw / f"phone-{clip.stem}{clip.suffix}"
   101      if dst.resolve() != clip.resolve():
   102          shutil.copyfile(clip, dst)
   103      if (raw / "source.json").exists() and json.loads((raw / "source.json").read_text()).get("kind") == "internal_rehearsal":
   104          shutil.copyfile(raw / "source.json", raw / "source.rehearsal.json")
   105      doc = {"schema": "raw-source-v1", "day": int(day), "kind": "phone_footage", "file": dst.name, "sha256": sha256_file(dst),
   106             "duration_s": round(cm.duration(dst), 3), "consent": consent or "MISSING: write the speaker's consent on the ticket and pass --consent '<ticket ref>'",
   107             "capture_clock": None, "postable": bool(consent and consent_verified),
   108             "consent_source": (consent if consent and consent_verified else "consent not recorded"),
   109             "needs_a_person": [] if consent and consent_verified else
   110             ["Record each speaker's written consent in 07-outputs/phone-edits/rights.json and build the day with "
   111              "`engine cut assemble`; a --consent reference alone is not checked and never makes footage postable."]}
   112      atomic.atomic_write_json(raw / "source.json", doc)
   113      if script:
   114          shutil.copyfile(script, raw / "script.json")
   115      return doc

 succeeded in 16ms:
     1  """Render the scenes of one format, cache them by content hash, join them without re-encoding.
     2  
     3  Every scene is rendered by HyperFrames, then encoded once with one recipe (constant ~9 Mbps, 30 fps, a keyframe every
     4  second, closed GOPs) into a segment named by its hash. A film is the stream-copy join of its segments plus one audio
     5  track. A scene whose hash is unchanged is the very same file, so a revision of one scene leaves every other scene
     6  frame-identical by construction, and `check.py` proves it again from the shipped files with framemd5.
     7  """
     8  from __future__ import annotations
     9  
    10  import json
    11  import os
    12  import shutil
    13  import time
    14  from pathlib import Path
    15  
    16  from _lib.atomic import atomic_write_json
    17  from _lib.hashing import sha256_file
    18  from _lib.paths import engine_root
    19  
    20  from . import plan, procs
    21  
    22  HF = plan.HF
    23  WORK_REL = "assets/product-work"
    24  FPS = 30
    25  VIDEO_BITRATE = "9000k"
    26  ENCODE_ARGS = ["-c:v", "libx264", "-preset", "slow", "-profile:v", "high", "-pix_fmt", "yuv420p", "-r", str(FPS),
    27                 "-b:v", VIDEO_BITRATE, "-minrate", VIDEO_BITRATE, "-maxrate", VIDEO_BITRATE, "-bufsize", "18000k",
    28                 "-g", "30", "-keyint_min", "30", "-sc_threshold", "0", "-bf", "2",
    29                 "-x264-params", "nal-hrd=cbr:force-cfr=1:open-gop=0", "-an", "-movflags", "+faststart"]
    30  
    31  
    32  class RenderError(RuntimeError):
    33      pass
    34  
    35  
    36  def work_dir() -> Path:
    37      return engine_root() / WORK_REL
    38  
    39  
    40  def write_project(spec: dict, aspect: str, h12: str, brand: dict | None = None) -> Path:
    41      root = engine_root()
    42      proj = work_dir() / "proj" / aspect / f"{spec['id']}-{h12}"
    43      if proj.exists():
    44          shutil.rmtree(proj)
    45      (proj / "assets").mkdir(parents=True)
    46      (proj / "assets" / "fonts").symlink_to(root / "05-brand" / "fonts")
    47      if spec["kind"] == "hook":
    48          shutil.copyfile(plan.hook_media(spec, aspect), proj / "assets" / "broll.mp4")
    49      (proj / "index.html").write_text(plan.scene_html(spec, aspect, brand))
    50      (proj / "hyperframes.json").write_text(json.dumps({"$schema": "https://hyperframes.heygen.com/schema/hyperframes.json",
    51          "registry": "https://raw.githubusercontent.com/heygen-com/hyperframes/main/registry",
    52          "paths": {"blocks": "compositions", "components": "compositions/components", "assets": "assets"}}, indent=2))
    53      (proj / "meta.json").write_text(json.dumps({"id": spec["id"], "name": f"product-v1 {aspect} {spec['id']}"}))
    54      return proj
    55  
    56  
    57  def frame_count(path: Path) -> int:
    58      p = procs.run(["ffprobe", "-v", "error", "-count_packets", "-select_streams", "v:0", "-show_entries", "stream=nb_read_packets",
    59                     "-of", "csv=p=0", str(path)], timeout=120)
    60      try:
    61          return int(p.stdout.strip().split(",")[0])
    62      except ValueError:
    63          return -1
    64  
    65  
    66  def render_scene(spec: dict, aspect: str, *, brand: dict | None = None, force: bool = False) -> dict:
    67      """Return {path, hash, cached, seconds}. The segment is exactly dur*30 frames or the call fails."""
    68      h = plan.scene_hash(spec, aspect, brand)
    69      seg = work_dir() / "seg" / aspect / f"{spec['id']}-{h[:12]}.mp4"
    70      want = int(round(float(spec["dur"]) * FPS))
    71      if seg.is_file() and not force and frame_count(seg) == want:
    72          return {"id": spec["id"], "path": seg, "hash": h, "cached": True, "seconds": 0.0}
    73      t0 = time.time()
    74      seg.parent.mkdir(parents=True, exist_ok=True)
    75      proj = write_project(spec, aspect, h[:12], brand)
    76      raw = proj / "raw.mp4"
    77      p = procs.run(["npx", "--yes", HF, "render", str(proj), "-o", str(raw), "--crf", "10", "--fps", str(FPS), "--quiet"], timeout=1200)
    78      if p.returncode or not raw.is_file():
    79          raise RenderError(f"hyperframes render failed for {aspect}/{spec['id']}: {(p.stdout + p.stderr)[-500:]}")
    80      tmp = seg.with_suffix(".tmp.mp4")
    81      e = procs.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-i", str(raw), *ENCODE_ARGS, str(tmp)], timeout=1200)
    82      if e.returncode or not tmp.is_file():
    83          raise RenderError(f"encode failed for {aspect}/{spec['id']}: {e.stderr[-400:]}")
    84      n = frame_count(tmp)
    85      if n != want:
    86          raise RenderError(f"{aspect}/{spec['id']}: {n} frames rendered, {want} expected (duration {spec['dur']} s at {FPS} fps)")
    87      os.replace(tmp, seg)
    88      shutil.rmtree(proj, ignore_errors=True)
    89      return {"id": spec["id"], "path": seg, "hash": h, "cached": False, "seconds": round(time.time() - t0, 1)}
    90  
    91  
    92  def join(segs: list[Path], audio: Path | None, dest: Path) -> Path:
    93      """Stream-copy join (no re-encode), then mux the one audio track (copied, not re-encoded)."""
    94      dest.parent.mkdir(parents=True, exist_ok=True)
    95      lst = dest.with_suffix(".list.txt")
    96      lst.write_text("".join(f"file '{s}'\n" for s in segs))
    97      vid = dest.with_suffix(".video.mp4")
    98      c = procs.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", str(lst), "-c", "copy", str(vid)], timeout=600)
    99      if c.returncode:
   100          raise RenderError("concat failed: " + c.stderr[-300:])
   101      tmp = dest.with_suffix(".tmp.mp4")
   102      args = ["ffmpeg", "-nostdin", "-v", "error", "-y", "-i", str(vid)]
   103      if audio is not None:
   104          args += ["-i", str(audio), "-map", "0:v:0", "-map", "1:a:0", "-c:v", "copy", "-c:a", "copy", "-shortest"]
   105      else:
   106          args += ["-c", "copy"]
   107      args += ["-movflags", "+faststart", "-metadata", "comment=zs-agent-business product-v1; simplified recreation; internal_rehearsal", str(tmp)]
   108      m = procs.run(args, timeout=600)
   109      if m.returncode:
   110          raise RenderError("mux failed: " + m.stderr[-300:])
   111      os.replace(tmp, dest)
   112      lst.unlink(missing_ok=True)
   113      vid.unlink(missing_ok=True)
   114      return dest
   115  
   116  
   117  def render_format(aspect: str, fmt: dict, dest: Path, audio: Path | None, *, brand: dict | None = None, force: bool = False,
   118                    force_ids: set[str] | None = None) -> dict:
   119      """`force_ids` limits a forced render to those scene ids (a revision re-renders only what it changed, so the other segments stay v1's own files)."""
   120      t0 = time.time()
   121      results = [render_scene(s, aspect, brand=brand, force=force and (force_ids is None or s["id"] in force_ids)) for s in fmt["scenes"]]
   122      join([r["path"] for r in results], audio, dest)
   123      t = 0.0
   124      scenes = []
   125      for s, r in zip(fmt["scenes"], results):
   126          scenes.append({"id": s["id"], "kind": s["kind"], "start": round(t, 3), "dur": float(s["dur"]), "hash": r["hash"],
   127                         "segment": r["path"].name, "segment_sha256": sha256_file(r["path"]), "cached": r["cached"]})
   128          t += float(s["dur"])
   129      return {"aspect": aspect, "output": dest.name, "output_sha256": sha256_file(dest), "duration_s": round(t, 3),
   130              "scenes": scenes, "seconds": round(time.time() - t0, 1)}

 succeeded in 36ms:
     1  """Audio provenance (HG6, P13-HGb-6.6): the measured match must say synthetic for the master's own audio and unmatched for any other audio."""
     2  from __future__ import annotations
     3  
     4  import array
     5  import json
     6  import math
     7  import random
     8  import tempfile
     9  import unittest
    10  from pathlib import Path
    11  
    12  from _lib.hashing import sha256_file
    13  from cut import common as cm
    14  from cut import provenance as prov
    15  
    16  
    17  def voice_like(seconds: float, seed: int, sr: int = prov.ENV_SR) -> array.array:
    18      """Noise bursts with a seeded, uneven loudness pattern: a stand-in for speech (the envelope is what is compared)."""
    19      rnd = random.Random(seed)
    20      out = array.array("h")
    21      n = int(seconds * sr)
    22      level, hold = 0.0, 0
    23      for i in range(n):
    24          if hold <= 0:
    25              level = rnd.choice([0.0, 0.05, 0.3, 0.6, 0.9]) * 12000
    26              hold = rnd.randint(int(0.08 * sr), int(0.4 * sr))
    27          hold -= 1
    28          out.append(int(level * math.sin(i * 0.37) * (0.5 + 0.5 * rnd.random())))
    29      return out
    30  
    31  
    32  class AudioProvenance(unittest.TestCase):
    33      def setUp(self):
    34          self.tmp = Path(tempfile.mkdtemp(prefix="prov-test-"))
    35          self.raw = self.tmp / "raw"
    36          self.raw.mkdir()
    37          self.master = cm.write_wav(self.raw / "master.wav", voice_like(12.0, 1), prov.ENV_SR)
    38  
    39      def doc(self, source: Path, with_master: bool = True) -> dict:
    40          d = {"file": source.name, "kind": "internal_rehearsal"}
    41          if with_master:
    42              d["audio_master"] = {"file": self.master.name, "sha256": sha256_file(self.master), "generator": "test", "voices": ["x"]}
    43          return d
    44  
    45      def test_the_masters_own_audio_matches(self):
    46          src = cm.write_wav(self.raw / "source.wav", voice_like(12.0, 1), prov.ENV_SR)
    47          rec = prov.audio_provenance(self.raw, self.doc(src), tmp=self.tmp / "w1")
    48          self.assertTrue(rec["matched"], rec)
    49          self.assertEqual(rec["voice"], "synthetic")
    50          self.assertGreaterEqual(rec["r"], prov.MATCH_R)
    51  
    52      def test_different_audio_does_not_match_negative_control(self):
    53          other = cm.write_wav(self.raw / "other.wav", voice_like(12.0, 99), prov.ENV_SR)
    54          rec = prov.audio_provenance(self.raw, self.doc(other), tmp=self.tmp / "w2")
    55          self.assertFalse(rec["matched"], rec)
    56          self.assertEqual(rec["voice"], "unmatched")
    57          self.assertLess(rec["r"], prov.MATCH_R)
    58  
    59      def test_a_master_whose_bytes_changed_is_not_trusted(self):
    60          src = cm.write_wav(self.raw / "source.wav", voice_like(12.0, 1), prov.ENV_SR)
    61          d = self.doc(src)
    62          d["audio_master"]["sha256"] = "0" * 64
    63          rec = prov.audio_provenance(self.raw, d, tmp=self.tmp / "w3")
    64          self.assertFalse(rec["matched"], rec)
    65  
    66      def test_no_master_on_record_is_unmatched_not_human(self):
    67          src = cm.write_wav(self.raw / "source.wav", voice_like(12.0, 1), prov.ENV_SR)
    68          rec = prov.audio_provenance(self.raw, self.doc(src, with_master=False), tmp=self.tmp / "w4")
    69          self.assertEqual(rec["voice"], "unmatched")
    70          self.assertIsNone(rec["r"])
    71          self.assertIn("claim", rec["note"])
    72  
    73      def test_pearson_of_a_series_with_itself_is_one_and_flat_is_zero(self):
    74          a = [1.0, 3.0, 2.0, 5.0]
    75          self.assertAlmostEqual(prov.pearson(a, a), 1.0)
    76          self.assertEqual(prov.pearson([2.0] * 4, a), 0.0)
    77  
    78  
    79  if __name__ == "__main__":
    80      unittest.main()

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
/bin/zsh -lc 'wc -l 08-audit/gate-tests/fixes/test_hg6*.py' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
     388 08-audit/gate-tests/fixes/test_hg6_acceptance.py
     148 08-audit/gate-tests/fixes/test_hg6_byte_inventory_and_replay_defaults.py
     145 08-audit/gate-tests/fixes/test_hg6_inventory_replay_assets.py
     172 08-audit/gate-tests/fixes/test_hg6_scope_and_derivation.py
      68 08-audit/gate-tests/fixes/test_hg6_sol_findings.py
     156 08-audit/gate-tests/fixes/test_hg6_video_lineage.py
    1077 total

exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 08-audit/gate-tests/fixes/test_hg6_sol_findings.py' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
     1  """HG6 replay identity, EOF sampling and additional-video sink regressions."""
     2  import importlib.util
     3  import shutil
     4  import unittest
     5  from pathlib import Path
     6  from unittest.mock import patch
     7  
     8  spec = importlib.util.spec_from_file_location(
     9      "hg6_base_tests", Path(__file__).with_name("test_hg6_acceptance.py"))
    10  base = importlib.util.module_from_spec(spec)
    11  spec.loader.exec_module(base)
    12  hg6 = base.hg6
    13  
    14  
    15  @unittest.skipUnless(shutil.which("ffmpeg") and shutil.which("ffprobe"), "local ffmpeg required")
    16  class ReviewRegressions(base.Fixture):
    17      ff = base.Audio.ff
    18  
    19      def visual(self):
    20          with patch.object(hg6.checklib, "jev_noul", side_effect=lambda images, questions: {
    21                  key: .01 for key in questions}):
    22              return hg6.visual_parts(self.ctx, self.root / "frames")
    23  
    24      def test_nested_final_basename_cannot_inherit_replayed_audio(self):
    25          base.Audio.fixture(self)
    26          extra = self.pack / "extra/final-9x16.mp4"
    27          extra.parent.mkdir()
    28          self.ff("-i", self.final, "-f", "lavfi", "-i", "sine=frequency=900:duration=5",
    29                  "-map", "0:v:0", "-map", "1:a:0", "-c:v", "copy", "-c:a", "aac", "-shortest", extra)
    30          parts = hg6.provenance_parts(self.ctx)
    31          self.assertTrue(any(self.ctx.rel(extra) in name and not ok for name, ok, _ in parts), parts)
    32  
    33      def test_twenty_second_day_clip_decodes_every_sample_before_eof(self):
    34          final = self.ctx.path(hg6.daylib.rel("v1", "final-9x16.mp4"))
    35          final.parent.mkdir(parents=True)
    36          self.ff("-f", "lavfi", "-i", "color=s=64x64:r=30:d=20", "-c:v", "libx264", final)
    37          parts = self.visual()
    38          selected = [(name, ok, detail) for name, ok, detail in parts if "Day 1" in name or "shipped" in name]
    39          self.assertEqual(len(selected), 2)
    40          self.assertTrue(all(ok for _, ok, _ in selected), selected)
    41  
    42      def multitrack(self, relative, group):
    43          final = self.ctx.path(relative)
    44          final.parent.mkdir(parents=True)
    45          self.ff("-f", "lavfi", "-i", "color=black:s=64x64:r=30:d=24",
    46                  "-f", "lavfi", "-i", "color=red:s=64x64:r=30:d=24",
    47                  "-map", "0:v:0", "-map", "1:v:0", "-c:v", "libx264",
    48                  "-disposition:v:0", "default", "-disposition:v:1", "0", final)
    49          streams = hg6.checklib.probe(self.ctx, final)["streams"]
    50          self.assertEqual(sum(s["codec_type"] == "video" for s in streams), 2)
    51          parts = self.visual()
    52          selected = [(name, ok, detail) for name, ok, detail in parts
    53                      if name.startswith(f"fresh Jev frames from every {group} file")]
    54          self.assertEqual(len(selected), 1)
    55          self.assertFalse(selected[0][1], selected)
    56  
    57      def test_shipped_extra_video_track_cannot_bypass_scan(self):
    58          self.multitrack(f"{hg6.O}/product/film-16x9.mp4", "shipped")
    59  
    60      def test_day_extra_video_track_cannot_bypass_scan(self):
    61          self.multitrack(hg6.daylib.rel("v1", "final-9x16.mp4"), "Day 1")
    62  
    63      def test_generated_extra_video_track_remains_rejected(self):
    64          self.multitrack("assets/generated/extra/clip.mp4", "generated")
    65  
    66  
    67  if __name__ == "__main__":
    68      unittest.main()

exec
/bin/zsh -lc "python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py --grep 'def |monkeypatch|patch|HG6|hg6' 08-audit/gate-tests/fixes/test_hg6_byte_inventory_and_replay_defaults.py 08-audit/gate-tests/fixes/test_hg6_inventory_replay_assets.py 08-audit/gate-tests/fixes/test_hg6_scope_and_derivation.py 08-audit/gate-tests/fixes/test_hg6_video_lineage.py" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 08-audit/gate-tests/fixes/test_hg6_acceptance.py' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
08-audit/gate-tests/fixes/test_hg6_byte_inventory_and_replay_defaults.py:1:"""HG6 cannot skip renamed media or change the producer's replay defaults."""
08-audit/gate-tests/fixes/test_hg6_byte_inventory_and_replay_defaults.py:7:from unittest.mock import patch
08-audit/gate-tests/fixes/test_hg6_byte_inventory_and_replay_defaults.py:10:    "hg6_bytes_base", Path(__file__).with_name("test_hg6_acceptance.py"))
08-audit/gate-tests/fixes/test_hg6_byte_inventory_and_replay_defaults.py:13:hg6 = base.hg6
08-audit/gate-tests/fixes/test_hg6_byte_inventory_and_replay_defaults.py:21:    def video(self, name):
08-audit/gate-tests/fixes/test_hg6_byte_inventory_and_replay_defaults.py:27:    def visual(self):
08-audit/gate-tests/fixes/test_hg6_byte_inventory_and_replay_defaults.py:30:        def judge(images, questions):
08-audit/gate-tests/fixes/test_hg6_byte_inventory_and_replay_defaults.py:35:        with patch.object(hg6.checklib, "jev_noul", side_effect=judge):
08-audit/gate-tests/fixes/test_hg6_byte_inventory_and_replay_defaults.py:36:            return next(p for p in hg6.visual_parts(self.ctx, self.root / "frames") if "shipped" in p[0])
08-audit/gate-tests/fixes/test_hg6_byte_inventory_and_replay_defaults.py:38:    def test_visual_scan_includes_3gp_extensionless_and_misnamed_video(self):
08-audit/gate-tests/fixes/test_hg6_byte_inventory_and_replay_defaults.py:48:    def test_audio_scan_includes_3gp_extensionless_and_misnamed_audio(self):
08-audit/gate-tests/fixes/test_hg6_byte_inventory_and_replay_defaults.py:54:                parts = hg6.provenance_parts(self.ctx)
08-audit/gate-tests/fixes/test_hg6_byte_inventory_and_replay_defaults.py:60:    def test_lineage_includes_3gp_extensionless_and_misnamed_video(self):
08-audit/gate-tests/fixes/test_hg6_byte_inventory_and_replay_defaults.py:65:                part = hg6.job_part(self.ctx, hg6.generated(self.ctx))
08-audit/gate-tests/fixes/test_hg6_byte_inventory_and_replay_defaults.py:70:    def test_renamed_video_with_matching_lineage_is_accepted(self):
08-audit/gate-tests/fixes/test_hg6_byte_inventory_and_replay_defaults.py:82:        part = hg6.job_part(self.ctx, hg6.generated(self.ctx))
08-audit/gate-tests/fixes/test_hg6_byte_inventory_and_replay_defaults.py:85:    def test_extensionless_generated_orphan_requires_job_records(self):
08-audit/gate-tests/fixes/test_hg6_byte_inventory_and_replay_defaults.py:91:        self.assertIn(orphan.parent, hg6.generated(self.ctx))
08-audit/gate-tests/fixes/test_hg6_byte_inventory_and_replay_defaults.py:92:        self.assertFalse(hg6.job_part(self.ctx, hg6.generated(self.ctx))[1])
08-audit/gate-tests/fixes/test_hg6_byte_inventory_and_replay_defaults.py:94:    def test_extensionless_generated_clip_keeps_its_verified_job(self):
08-audit/gate-tests/fixes/test_hg6_byte_inventory_and_replay_defaults.py:102:        part = hg6.job_part(self.ctx, hg6.generated(self.ctx))
08-audit/gate-tests/fixes/test_hg6_byte_inventory_and_replay_defaults.py:107:    def replay(self, lane="acceptance-01", recipe=None, script=None):
08-audit/gate-tests/fixes/test_hg6_byte_inventory_and_replay_defaults.py:121:        with contextlib.chdir(work), patch.object(sys, "argv", ["replay.py", str(base.ENGINE / "03-pipelines")]), \
08-audit/gate-tests/fixes/test_hg6_byte_inventory_and_replay_defaults.py:122:             patch.object(ingest, "ingest", return_value={"video": "source.mp4", "audio48": "audio.wav"}), \
08-audit/gate-tests/fixes/test_hg6_byte_inventory_and_replay_defaults.py:123:             patch.object(render, "render_final", side_effect=lambda edl, plan, *a, **kw: plans.append(plan)), \
08-audit/gate-tests/fixes/test_hg6_byte_inventory_and_replay_defaults.py:124:             patch.object(render.cm, "sh"), patch.object(product.procs, "run"):
08-audit/gate-tests/fixes/test_hg6_byte_inventory_and_replay_defaults.py:125:            exec(compile(hg6.REPLAY, "HG6-replay", "exec"), {})
08-audit/gate-tests/fixes/test_hg6_byte_inventory_and_replay_defaults.py:128:    def test_legacy_inputs_without_recipe_replay_the_default(self):
08-audit/gate-tests/fixes/test_hg6_byte_inventory_and_replay_defaults.py:133:    def test_named_lane_omits_boxes_unless_the_script_enables_them(self):
08-audit/gate-tests/fixes/test_hg6_byte_inventory_and_replay_defaults.py:141:    def test_explicit_nondefault_recipe_is_preserved(self):
08-audit/gate-tests/fixes/test_hg6_byte_inventory_and_replay_defaults.py:145:    def test_unknown_recipe_is_rejected(self):
08-audit/gate-tests/fixes/test_hg6_inventory_replay_assets.py:1:"""HG6 inventories renamed generations and replays edits across shared assets."""
08-audit/gate-tests/fixes/test_hg6_inventory_replay_assets.py:7:from unittest.mock import patch
08-audit/gate-tests/fixes/test_hg6_inventory_replay_assets.py:10:    "hg6_replay_base", Path(__file__).with_name("test_hg6_scope_and_derivation.py"))
08-audit/gate-tests/fixes/test_hg6_inventory_replay_assets.py:13:hg6 = base.hg6
08-audit/gate-tests/fixes/test_hg6_inventory_replay_assets.py:19:    def test_renamed_orphan_generation_fails_job_gate(self):
08-audit/gate-tests/fixes/test_hg6_inventory_replay_assets.py:25:        self.assertIn(orphan, hg6.generated(self.ctx))
08-audit/gate-tests/fixes/test_hg6_inventory_replay_assets.py:26:        self.assertFalse(hg6.job_part(self.ctx, hg6.generated(self.ctx))[1])
08-audit/gate-tests/fixes/test_hg6_inventory_replay_assets.py:28:    def test_generation_manifest_without_media_still_requires_records(self):
08-audit/gate-tests/fixes/test_hg6_inventory_replay_assets.py:32:        self.assertIn(orphan, hg6.generated(self.ctx))
08-audit/gate-tests/fixes/test_hg6_inventory_replay_assets.py:33:        self.assertFalse(hg6.job_part(self.ctx, hg6.generated(self.ctx))[1])
08-audit/gate-tests/fixes/test_hg6_inventory_replay_assets.py:35:    def test_renamed_generation_with_matching_job_records_passes(self):
08-audit/gate-tests/fixes/test_hg6_inventory_replay_assets.py:39:        part = hg6.job_part(self.ctx, hg6.generated(self.ctx))
08-audit/gate-tests/fixes/test_hg6_inventory_replay_assets.py:42:    def test_second_unrecorded_video_in_a_job_directory_fails(self):
08-audit/gate-tests/fixes/test_hg6_inventory_replay_assets.py:45:        self.assertFalse(hg6.job_part(self.ctx, hg6.generated(self.ctx))[1])
08-audit/gate-tests/fixes/test_hg6_inventory_replay_assets.py:58:    def share(self):
08-audit/gate-tests/fixes/test_hg6_inventory_replay_assets.py:66:    def test_hashed_recorded_source_in_configured_assets_symlink_passes(self):
08-audit/gate-tests/fixes/test_hg6_inventory_replay_assets.py:76:    def test_hashed_generated_source_in_configured_assets_symlink_passes(self):
08-audit/gate-tests/fixes/test_hg6_inventory_replay_assets.py:86:    def test_symlink_beyond_configured_assets_root_is_rejected(self):
08-audit/gate-tests/fixes/test_hg6_inventory_replay_assets.py:98:            hg6._source(self.ctx, self.output.parent, self.man)
08-audit/gate-tests/fixes/test_hg6_inventory_replay_assets.py:107:    def fixture(self):
08-audit/gate-tests/fixes/test_hg6_inventory_replay_assets.py:128:    def record(self):
08-audit/gate-tests/fixes/test_hg6_inventory_replay_assets.py:132:    def test_scaled_proxy_replays_from_verified_final(self):
08-audit/gate-tests/fixes/test_hg6_inventory_replay_assets.py:134:        part = hg6.job_part(self.ctx, hg6.generated(self.ctx))
08-audit/gate-tests/fixes/test_hg6_inventory_replay_assets.py:137:    def test_substituted_proxy_fails_even_with_updated_output_hash(self):
08-audit/gate-tests/fixes/test_hg6_inventory_replay_assets.py:141:        self.assertFalse(hg6.job_part(self.ctx, hg6.generated(self.ctx))[1])
08-audit/gate-tests/fixes/test_hg6_scope_and_derivation.py:1:"""HG6 selected-run inventory, staged camera footage and per-output lineage."""
08-audit/gate-tests/fixes/test_hg6_scope_and_derivation.py:6:from unittest.mock import patch
08-audit/gate-tests/fixes/test_hg6_scope_and_derivation.py:9:    "hg6_derivation_base", Path(__file__).with_name("test_hg6_video_lineage.py"))
08-audit/gate-tests/fixes/test_hg6_scope_and_derivation.py:12:base, hg6 = lineage.base, lineage.hg6
08-audit/gate-tests/fixes/test_hg6_scope_and_derivation.py:16:    def select(self):
08-audit/gate-tests/fixes/test_hg6_scope_and_derivation.py:17:        shared = base.Shared(self.root, "hg6-selected", acceptance="selected-run")
08-audit/gate-tests/fixes/test_hg6_scope_and_derivation.py:19:        self.ctx = base.Ctx(shared, "HG6")
08-audit/gate-tests/fixes/test_hg6_scope_and_derivation.py:21:    def test_selected_visual_inventory_cannot_borrow_clean_default_media(self):
08-audit/gate-tests/fixes/test_hg6_scope_and_derivation.py:29:        with patch.object(hg6, "_grab", side_effect=lambda *args: base.VisualAndJobs.fake_grab(self, *args)), \
08-audit/gate-tests/fixes/test_hg6_scope_and_derivation.py:30:             patch.object(hg6.checklib, "probe", return_value={"format": {"duration": "1"},
08-audit/gate-tests/fixes/test_hg6_scope_and_derivation.py:32:             patch.object(hg6.checklib, "jev_noul", side_effect=lambda images, questions: {
08-audit/gate-tests/fixes/test_hg6_scope_and_derivation.py:35:            part = next(p for p in hg6.visual_parts(self.ctx, self.root / "frames") if "shipped" in p[0])
08-audit/gate-tests/fixes/test_hg6_scope_and_derivation.py:38:    def test_selected_job_inventory_cannot_borrow_default_manifest(self):
08-audit/gate-tests/fixes/test_hg6_scope_and_derivation.py:43:        part = hg6.job_part(self.ctx, hg6.generated(self.ctx))
08-audit/gate-tests/fixes/test_hg6_scope_and_derivation.py:46:    def test_owner_cannot_escape_selected_run_to_an_ancestor_manifest(self):
08-audit/gate-tests/fixes/test_hg6_scope_and_derivation.py:49:        self.assertIsNone(hg6.owner(self.ctx, self.ctx.O / "unowned/clip.mp4"))
08-audit/gate-tests/fixes/test_hg6_scope_and_derivation.py:62:    def stage_camera(self):
08-audit/gate-tests/fixes/test_hg6_scope_and_derivation.py:77:    def test_verified_staged_camera_clip_is_not_a_generated_job(self):
08-audit/gate-tests/fixes/test_hg6_scope_and_derivation.py:79:        self.assertNotIn(self.staged.parent, hg6.generated(self.ctx))
08-audit/gate-tests/fixes/test_hg6_scope_and_derivation.py:83:    def test_staged_camera_claim_requires_matching_bytes(self):
08-audit/gate-tests/fixes/test_hg6_scope_and_derivation.py:86:        self.assertIn(self.staged.parent, hg6.generated(self.ctx))
08-audit/gate-tests/fixes/test_hg6_scope_and_derivation.py:89:    def test_generation_record_overrides_a_camera_claim(self):
08-audit/gate-tests/fixes/test_hg6_scope_and_derivation.py:92:        self.assertIn(self.staged.parent, hg6.generated(self.ctx))
08-audit/gate-tests/fixes/test_hg6_scope_and_derivation.py:95:    def test_generated_manifest_overrides_a_camera_claim(self):
08-audit/gate-tests/fixes/test_hg6_scope_and_derivation.py:98:        self.assertIn(self.staged.parent, hg6.generated(self.ctx))
08-audit/gate-tests/fixes/test_hg6_scope_and_derivation.py:101:    def test_local_camera_source_record_is_sufficient_staging_provenance(self):
08-audit/gate-tests/fixes/test_hg6_scope_and_derivation.py:106:        self.assertNotIn(self.staged.parent, hg6.generated(self.ctx))
08-audit/gate-tests/fixes/test_hg6_scope_and_derivation.py:108:    def test_local_camera_source_record_cannot_name_another_file(self):
08-audit/gate-tests/fixes/test_hg6_scope_and_derivation.py:113:        self.assertIn(self.staged.parent, hg6.generated(self.ctx))
08-audit/gate-tests/fixes/test_hg6_scope_and_derivation.py:115:    def test_unrecorded_clip_still_requires_a_generated_job(self):
08-audit/gate-tests/fixes/test_hg6_scope_and_derivation.py:120:        self.assertIn(orphan.parent, hg6.generated(self.ctx))
08-audit/gate-tests/fixes/test_hg6_scope_and_derivation.py:123:    def test_scaled_generated_output_cannot_borrow_unrelated_camera_lineage(self):
08-audit/gate-tests/fixes/test_hg6_scope_and_derivation.py:132:    def test_a_generated_input_does_not_prove_an_unrelated_output(self):
08-audit/gate-tests/fixes/test_hg6_scope_and_derivation.py:138:    def test_recorded_input_does_not_prove_an_unrelated_output(self):
08-audit/gate-tests/fixes/test_hg6_scope_and_derivation.py:144:    def test_remux_of_declared_generated_source_keeps_its_job(self):
08-audit/gate-tests/fixes/test_hg6_scope_and_derivation.py:159:    def test_selected_audio_inventory_cannot_borrow_clean_default_run(self):
08-audit/gate-tests/fixes/test_hg6_scope_and_derivation.py:165:        parts = hg6.provenance_parts(self.ctx)
08-audit/gate-tests/fixes/test_hg6_video_lineage.py:1:"""HG6 shipped-video lineage and authentic Day 1 footage regressions."""
08-audit/gate-tests/fixes/test_hg6_video_lineage.py:6:from unittest.mock import patch
08-audit/gate-tests/fixes/test_hg6_video_lineage.py:9:    "hg6_lineage_base", Path(__file__).with_name("test_hg6_acceptance.py"))
08-audit/gate-tests/fixes/test_hg6_video_lineage.py:12:hg6 = base.hg6
08-audit/gate-tests/fixes/test_hg6_video_lineage.py:20:    def fixture(self):
08-audit/gate-tests/fixes/test_hg6_video_lineage.py:27:        self.output = self.ctx.path(f"{hg6.O}/extra/clip.mp4")
08-audit/gate-tests/fixes/test_hg6_video_lineage.py:34:    def record(self):
08-audit/gate-tests/fixes/test_hg6_video_lineage.py:37:    def part(self):
08-audit/gate-tests/fixes/test_hg6_video_lineage.py:38:        return hg6.job_part(self.ctx, hg6.generated(self.ctx))
08-audit/gate-tests/fixes/test_hg6_video_lineage.py:40:    def generated_input(self):
08-audit/gate-tests/fixes/test_hg6_video_lineage.py:45:    def recorded_input(self):
08-audit/gate-tests/fixes/test_hg6_video_lineage.py:54:    def test_unknown_video_with_only_a_hashed_output_is_rejected(self):
08-audit/gate-tests/fixes/test_hg6_video_lineage.py:58:    def test_unrelated_own_job_reference_does_not_prove_video_lineage(self):
08-audit/gate-tests/fixes/test_hg6_video_lineage.py:64:    def test_generated_source_with_matching_own_job_reference_is_accepted(self):
08-audit/gate-tests/fixes/test_hg6_video_lineage.py:69:    def test_generated_source_without_own_job_reference_is_rejected(self):
08-audit/gate-tests/fixes/test_hg6_video_lineage.py:76:    def test_generated_source_does_not_cover_an_unlisted_nested_video(self):
08-audit/gate-tests/fixes/test_hg6_video_lineage.py:84:    def test_generated_source_does_not_cover_a_changed_output(self):
08-audit/gate-tests/fixes/test_hg6_video_lineage.py:90:    def test_nonmedia_hash_cannot_substitute_for_a_video_source(self):
08-audit/gate-tests/fixes/test_hg6_video_lineage.py:98:    def test_verified_recorded_source_needs_no_generated_job_reference(self):
08-audit/gate-tests/fixes/test_hg6_video_lineage.py:105:    def test_remuxed_generated_output_cannot_claim_an_unrelated_recorded_source(self):
08-audit/gate-tests/fixes/test_hg6_video_lineage.py:114:    def test_remuxed_generated_video_still_requires_source_and_own_job(self):
08-audit/gate-tests/fixes/test_hg6_video_lineage.py:119:        decoded = [hg6._ff(self.ctx, ["-v", "error", "-i", path, "-map", "0:v:0",
08-audit/gate-tests/fixes/test_hg6_video_lineage.py:135:    def test_day1_asks_about_generated_people_regardless_of_rights_wording(self):
08-audit/gate-tests/fixes/test_hg6_video_lineage.py:136:        final = self.ctx.path(hg6.daylib.rel("v1", "final-9x16.mp4"))
08-audit/gate-tests/fixes/test_hg6_video_lineage.py:145:                         patch.object(hg6.checklib, "probe", return_value={"format": {"duration": "24"},
08-audit/gate-tests/fixes/test_hg6_video_lineage.py:147:                         patch.object(hg6, "_grab", return_value=True), \
08-audit/gate-tests/fixes/test_hg6_video_lineage.py:148:                         patch.object(hg6.checklib, "jev_noul", side_effect=lambda images, questions: {
08-audit/gate-tests/fixes/test_hg6_video_lineage.py:151:                        part = next(p for p in hg6.visual_parts(self.ctx, self.root / "frames") if "Day 1" in p[0])

 succeeded in 0ms:
     1  """HG6 sink regressions: local media only; Jev's external boundary is replaced."""
     2  import array
     3  import hashlib
     4  import importlib.util
     5  import json
     6  import math
     7  import shutil
     8  import subprocess
     9  import sys
    10  import tempfile
    11  import unittest
    12  import wave
    13  from pathlib import Path
    14  from unittest.mock import patch
    15  
    16  ENGINE = Path(__file__).resolve().parents[3]
    17  sys.path.insert(0, str(ENGINE / "03-pipelines"))
    18  from cut import provenance, render
    19  from verify.ctx import Ctx, Shared
    20  
    21  spec = importlib.util.spec_from_file_location("hg6_acceptance", ENGINE / "08-audit/checks/HG6.py")
    22  hg6 = importlib.util.module_from_spec(spec)
    23  spec.loader.exec_module(hg6)
    24  
    25  
    26  class Fixture(unittest.TestCase):
    27      def setUp(self):
    28          self.tmp = tempfile.TemporaryDirectory()
    29          self.addCleanup(self.tmp.cleanup)
    30          self.root = Path(self.tmp.name)
    31          shared = Shared(self.root, "hg6-test")
    32          self.addCleanup(shared.close)
    33          self.ctx = Ctx(shared, "HG6")
    34  
    35      def write(self, path, doc):
    36          path.parent.mkdir(parents=True, exist_ok=True)
    37          path.write_text(json.dumps(doc))
    38  
    39  
    40  @unittest.skipUnless(shutil.which("ffmpeg") and shutil.which("ffprobe"), "local ffmpeg required")
    41  class Audio(Fixture):
    42      def fixture(self, master=False):
    43          raw = self.root / "assets/raw/day-01"
    44          raw.mkdir(parents=True)
    45          self.pack = self.ctx.path(hg6.daylib.rel("v1"))
    46          self.pack.mkdir(parents=True)
    47          wav = raw / "voice.wav"
    48          samples = array.array("h", (int((2500 + (n // 1600 * 7919 % 6000)) * math.sin(n * .173)) for n in range(6 * 48000)))
    49          if sys.byteorder != "little":
    50              samples.byteswap()
    51          with wave.open(str(wav), "wb") as f:
    52              f.setparams((1, 2, 48000, 0, "NONE", "not compressed"))
    53              f.writeframes(samples.tobytes())
    54          self.source = raw / "source.mp4"
    55          self.ff("-f", "lavfi", "-i", "color=s=64x64:r=30:d=6", "-i", wav,
    56                  "-c:v", "libx264", "-c:a", "aac", "-b:a", "192k", "-shortest", self.source)
    57          self.doc = {"file": self.source.name, "sha256": self.ctx.sha(self.source), "kind": "phone_footage"}
    58          if master:
    59              self.doc["audio_master"] = {"file": wav.name, "sha256": self.ctx.sha(wav)}
    60          self.write(raw / "source.json", self.doc)
    61          # Non-native footage receives ingest's additional AAC encode before cutting.
    62          converted, pcm = self.root / "ingest.m4a", self.root / "pcm.wav"
    63          self.ff("-i", self.source, "-vn", "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-ac", "1", converted)
    64          self.ff("-i", converted, "-vn", "-ac", "1", "-ar", "48000", "-c:a", "pcm_s16le", pcm)
    65          edl = {"segments": [{"src_in": .5, "src_out": 5.5, "out_in": 0., "out_out": 5., "audio_until": 5.2}]}
    66          cut = render.assemble_audio(edl, pcm, self.root / "cut.wav")
    67          norm = self.root / "norm.wav"
    68          loud = render.loudnorm(cut, norm)
    69          self.final = self.pack / "final-9x16.mp4"
    70          render.mux(self.source, norm, self.final)
    71          self.rec = provenance.audio_provenance(raw, self.doc, tmp=self.root / "prov")
    72          self.report = {"audio_provenance": self.rec, "final_sha256": self.ctx.sha(self.final), "loudnorm": loud}
    73          self.write(self.pack / "edl.json", edl)
    74          self.write(self.pack / "render.json", self.report)
    75          self.write(self.pack / "manifest.json", {
    76              "inputs": [{"role": "source-footage", "path": str(self.source), "sha256": self.ctx.sha(self.source)}],
    77              "outputs": [{"path": "edl.json", "sha256": self.ctx.sha(self.pack / "edl.json")}],
    78              "ai_generated": master, "postable": not master})
    79          self.write(self.pack / "rights.json", {"source": "synthetic voice" if master else "recorded human voice"})
    80  
    81      def ff(self, *args):
    82          p = subprocess.run(["ffmpeg", "-nostdin", "-loglevel", "error", "-y", *map(str, args)],
    83                             capture_output=True, text=True, timeout=60)
    84          self.assertEqual(p.returncode, 0, p.stderr[-500:])
    85  
    86      def test_recorded_source_without_master_accepts_null_correlation(self):
    87          self.fixture()
    88          parts = hg6.provenance_parts(self.ctx)
    89          self.assertTrue(all(ok for _, ok, _ in parts), parts)
    90  
    91      def test_source_record_cannot_measure_an_unrelated_file(self):
    92          self.fixture(master=True)
    93          other = self.source.parent / "other.mp4"
    94          shutil.copyfile(self.source, other)
    95          self.doc.update(file=other.name, audio_master=None)
    96          self.write(self.source.parent / "source.json", self.doc)
    97          self.report["audio_provenance"] = provenance.audio_provenance(other.parent, self.doc, tmp=self.root / "other-prov")
    98          self.write(self.pack / "render.json", self.report)
    99          parts = hg6.provenance_parts(self.ctx)
   100          self.assertTrue(any(not ok for name, ok, _ in parts if name.startswith("the source audio is measured")), parts)
   101  
   102      def test_replaced_final_audio_fails_even_with_updated_final_hash(self):
   103          self.fixture(master=True)
   104          replacement = self.root / "replacement.mp4"
   105          self.ff("-i", self.final, "-f", "lavfi", "-i", "sine=frequency=900:duration=5",
   106                  "-map", "0:v:0", "-map", "1:a:0", "-c:v", "copy", "-c:a", "aac", "-shortest", replacement)
   107          shutil.copyfile(replacement, self.final)
   108          self.report["final_sha256"] = self.ctx.sha(self.final)
   109          self.write(self.pack / "render.json", self.report)
   110          parts = hg6.provenance_parts(self.ctx)
   111          self.assertTrue(any(not ok for _, ok, _ in parts), parts)
   112  
   113      def test_unchanged_synthetic_rehearsal_replays_successfully(self):
   114          self.fixture(master=True)
   115          parts = hg6.provenance_parts(self.ctx)
   116          self.assertTrue(all(ok for _, ok, _ in parts), parts)
   117  
   118      def test_audio_outside_day1_requires_provenance(self):
   119          self.fixture()
   120          product = self.ctx.path(f"{hg6.O}/product/film-16x9.mp4")
   121          product.parent.mkdir(parents=True)
   122          shutil.copyfile(self.final, product)
   123          self.write(product.parent / "manifest.json", {"pipeline": "product", "ai_generated": False,
   124                     "outputs": [{"path": product.name, "sha256": self.ctx.sha(product)}]})
   125          self.write(product.parent / "rights.json", {"source": "original synthesised music bed"})
   126          parts = hg6.provenance_parts(self.ctx)
   127          self.assertTrue(any(not ok for _, ok, _ in parts), parts)
   128  
   129      def test_audio_only_shipped_file_requires_provenance(self):
   130          self.fixture()
   131          audio = self.ctx.path(f"{hg6.O}/extra/narration.m4a")
   132          audio.parent.mkdir(parents=True)
   133          self.ff("-i", self.source, "-vn", "-c:a", "copy", audio)
   134          parts = hg6.provenance_parts(self.ctx)
   135          self.assertTrue(any(not ok for _, ok, _ in parts), parts)
   136  
   137      def test_added_audio_stream_cannot_hide_behind_the_first(self):
   138          self.fixture()
   139          extra = self.root / "two-streams.mp4"
   140          self.ff("-i", self.final, "-f", "lavfi", "-i", "sine=frequency=900:duration=5",
   141                  "-map", "0:v:0", "-map", "0:a:0", "-map", "1:a:0", "-c:v", "copy", "-c:a:0", "copy", "-c:a:1", "aac", extra)
   142          shutil.copyfile(extra, self.final)
   143          self.report["final_sha256"] = self.ctx.sha(self.final)
   144          self.write(self.pack / "render.json", self.report)
   145          parts = hg6.provenance_parts(self.ctx)
   146          self.assertTrue(any(not ok for _, ok, _ in parts), parts)
   147  
   148      def voice_part(self):
   149          with patch.object(hg6, "visual_parts", return_value=[]), patch.object(hg6, "provenance_parts", return_value=[]):
   150              result = hg6.run(self.ctx)
   151          return next(p for p in result["parts"] if "a postable pack with audio" in p["name"])
   152  
   153      def test_producer_phone_rights_with_ticket_consent_are_recorded_audio(self):
   154          from cut.pack import rights_for
   155          self.fixture()
   156          self.doc.update(postable=True, consent_source="ZAB-17")
   157          self.write(self.source.parent / "source.json", self.doc)
   158          self.write(self.pack / "rights.json", rights_for(1, self.doc, "script.json", self.final.name))
   159          self.assertTrue(self.voice_part()["ok"])
   160  
   161      def test_phone_rights_do_not_substitute_for_verified_source_consent(self):
   162          from cut.pack import rights_for
   163          self.fixture()
   164          claimed = dict(self.doc, postable=True, consent_source="ZAB-17")
   165          self.write(self.pack / "rights.json", rights_for(1, claimed, "script.json", self.final.name))
   166          self.assertFalse(self.voice_part()["ok"])
   167  
   168      def test_cut_proxy_audio_replays_from_verified_final(self):
   169          self.fixture()
   170          render.make_proxy(self.final, self.pack / "proxy-480.mp4")
   171          parts = hg6.provenance_parts(self.ctx)
   172          self.assertTrue(all(ok for _, ok, _ in parts), parts)
   173  
   174      def test_cut_outside_day1_receives_the_same_source_replay(self):
   175          self.fixture()
   176          other = self.ctx.path(f"{hg6.O}/day02/v1")
   177          shutil.copytree(self.pack, other)
   178          man = self.ctx.json(other / "manifest.json")
   179          man["pipeline"] = "cut"
   180          self.write(other / "manifest.json", man)
   181          parts = hg6.provenance_parts(self.ctx)
   182          self.assertTrue(all(ok for _, ok, _ in parts), parts)
   183          self.assertTrue(any("day02" in name and "delivered audio" in name for name, _, _ in parts))
   184  
   185      def test_original_excerpt_audio_replays_from_verified_source(self):
   186          from cut import run as cutrun
   187          self.fixture()
   188          edl = self.ctx.json(self.pack / "edl.json")
   189          edl["cuts"] = [{"src_before": 2., "src_after": 3.}]
   190          self.write(self.pack / "edl.json", edl)
   191          man = self.ctx.json(self.pack / "manifest.json")
   192          man["outputs"][0]["sha256"] = self.ctx.sha(self.pack / "edl.json")
   193          self.write(self.pack / "manifest.json", man)
   194          ingested = self.root / "ingested.mp4"
   195          self.ff("-i", self.source, "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-ac", "1", ingested)
   196          intervals, _ = cutrun.excerpt_intervals(edl, 6.)
   197          video = [f"[0:v]trim=start={v['src_s']:.4f}:end={v['src_e']:.4f},setpts=PTS-STARTPTS[v{k}]" for k, v in enumerate(intervals)]
   198          audio = [f"[0:a]atrim=start={v['src_s']:.4f}:end={v['src_e']:.4f},asetpts=PTS-STARTPTS[a{k}]" for k, v in enumerate(intervals)]
   199          concat = "".join(f"[v{k}][a{k}]" for k in range(len(intervals))) + f"concat=n={len(intervals)}:v=1:a=1[v][a]"
   200          full = self.root / "excerpts.mp4"
   201          self.ff("-i", ingested, "-filter_complex", ";".join(video + audio + [concat]), "-map", "[v]", "-map", "[a]",
   202                  "-c:v", "libx264", "-r", "30", "-c:a", "aac", "-b:a", "96k", full)
   203          cutrun.make_original_proxy(full, self.pack / "original-excerpts-360.mp4")
   204          parts = hg6.provenance_parts(self.ctx)
   205          self.assertTrue(all(ok for _, ok, _ in parts), parts)
   206  
   207      def test_phone_consent_must_match_the_verified_source_record(self):
   208          from cut.pack import rights_for
   209          self.fixture()
   210          self.doc.update(postable=True, consent_source="ZAB-17")
   211          self.write(self.source.parent / "source.json", self.doc)
   212          rights = rights_for(1, dict(self.doc, consent_source="ZAB-18"), "script.json", self.final.name)
   213          self.write(self.pack / "rights.json", rights)
   214          self.assertFalse(self.voice_part()["ok"])
   215  
   216  
   217  @unittest.skipUnless(shutil.which("ffmpeg") and shutil.which("ffprobe"), "local ffmpeg required")
   218  class ProductAudio(Fixture):
   219      ff = Audio.ff
   220  
   221      def fixture(self):
   222          from product import music
   223          self.pack = self.ctx.path(f"{hg6.O}/product")
   224          self.pack.mkdir(parents=True)
   225          bed = self.root / "music.m4a"
   226          music.build_bed(bed, 2., self.root / "music-work")
   227          self.film = self.pack / "film-16x9.mp4"
   228          self.proxy = self.pack / "proxy-16x9.mp4"
   229          self.ff("-f", "lavfi", "-i", "color=s=64x64:r=30:d=2", "-i", bed,
   230                  "-map", "0:v:0", "-map", "1:a:0", "-c:v", "libx264", "-c:a", "copy", "-shortest", self.film)
   231          self.ff("-i", self.film, "-c:v", "copy", "-c:a", "aac", "-b:a", "64k", "-ac", "2", self.proxy)
   232          self.record()
   233  
   234      def record(self):
   235          scenes = self.pack / "scenes.json"
   236          self.write(scenes, {"formats": {"16x9": {"scenes": [{"dur": 2.}], "render": {
   237              "output": self.film.name, "output_sha256": self.ctx.sha(self.film),
   238              "proxy": {"file": self.proxy.name, "sha256": self.ctx.sha(self.proxy)}}}}})
   239          self.write(self.pack / "manifest.json", {"pipeline": "product", "outputs": [
   240              {"path": p.name, "sha256": self.ctx.sha(p)} for p in (scenes, self.film, self.proxy)]})
   241  
   242      def parts(self):
   243          work = self.root / "replay"
   244          work.mkdir()
   245          media = [(p, hg6.checklib.probe(self.ctx, p)) for p in (self.film, self.proxy)]
   246          return hg6.shipped_audio_parts(self.ctx, media, {}, {}, work)
   247  
   248      def test_original_instrumental_music_and_proxy_pass(self):
   249          self.fixture()
   250          parts = self.parts()
   251          self.assertEqual(len(parts), 2)
   252          self.assertTrue(all(ok for _, ok, _ in parts), parts)
   253  
   254      def test_replaced_film_audio_fails_even_with_updated_records(self):
   255          self.fixture()
   256          replacement = self.root / "replacement.mp4"
   257          self.ff("-i", self.film, "-f", "lavfi", "-i", "sine=frequency=900:duration=2",
   258                  "-map", "0:v:0", "-map", "1:a:0", "-c:v", "copy", "-c:a", "aac", "-ac", "2", "-shortest", replacement)
   259          shutil.copyfile(replacement, self.film)
   260          self.record()
   261          parts = self.parts()
   262          self.assertFalse(parts[0][1], parts)
   263  
   264      def test_replaced_proxy_audio_fails_even_with_updated_records(self):
   265          self.fixture()
   266          replacement = self.root / "replacement.mp4"
   267          self.ff("-i", self.proxy, "-f", "lavfi", "-i", "sine=frequency=900:duration=2",
   268                  "-map", "0:v:0", "-map", "1:a:0", "-c:v", "copy", "-c:a", "aac", "-ac", "2", "-shortest", replacement)
   269          shutil.copyfile(replacement, self.proxy)
   270          self.record()
   271          parts = self.parts()
   272          self.assertFalse(parts[1][1], parts)
   273  
   274  
   275  class VisualAndJobs(Fixture):
   276      def fake_grab(self, ctx, src, t, png):
   277          png.write_bytes(Path(src).read_bytes())
   278          return True
   279  
   280      def visual(self, marker, suffix, day=False, unavailable=False):
   281          path = self.ctx.path(hg6.daylib.rel("v1", "final-9x16.mp4") if day else f"{hg6.O}/product/asset{suffix}")
   282          path.parent.mkdir(parents=True, exist_ok=True)
   283          path.write_bytes(marker)
   284          def jev(images, questions):
   285              if unavailable:
   286                  return None
   287              data = next(iter(images.values())).read_bytes()
   288              return {q: (.95 if (q == "genperson" and data == b"face") or (q == "genui" and data == b"fake-ui") else .01)
   289                      for q in questions}
   290          def probe(ctx, src):
   291              return {"format": {"duration": "24"} if Path(src).suffix == ".mp4" else {}, "streams": [{"codec_type": "video"}]}
   292          with patch.object(hg6, "_grab", self.fake_grab), patch.object(hg6.checklib, "probe", side_effect=probe), \
   293               patch.object(hg6.checklib, "jev_noul", side_effect=jev):
   294              return hg6.visual_parts(self.ctx, self.root / "frames")
   295  
   296      def test_generated_face_in_product_film_is_rejected(self):
   297          self.assertTrue(any(not ok for name, ok, _ in self.visual(b"face", ".mp4") if "shipped" in name))
   298  
   299      def test_generated_face_in_still_is_rejected(self):
   300          self.assertTrue(any(not ok for name, ok, _ in self.visual(b"face", ".png") if "shipped" in name))
   301  
   302      def test_day1_generated_screen_without_person_is_rejected(self):
   303          parts = self.visual(b"fake-ui", ".mp4", day=True)
   304          self.assertTrue(any(not ok for name, ok, _ in parts if "Day 1" in name), parts)
   305  
   306      def test_recorded_interface_is_allowed(self):
   307          parts = self.visual(b"real-ui", ".mp4")
   308          self.assertTrue(all(ok for name, ok, _ in parts if "shipped" in name), parts)
   309  
   310      def test_jev_failure_cannot_clear_a_shipped_image(self):
   311          self.assertTrue(any(not ok for name, ok, _ in self.visual(b"real-ui", ".png", unavailable=True) if "shipped" in name))
   312  
   313      def job(self, credits=4.5, prompt="abstract light"):
   314          folder = self.ctx.path("assets/generated/extra")
   315          folder.mkdir(parents=True, exist_ok=True)
   316          (folder / "clip.mp4").write_bytes(b"clip")
   317          self.write(folder / "job.json", {"id": "extra-job", "params": {"prompt": "abstract light"}})
   318          self.write(folder / "intent.json", {"job_id": "extra-job", "credits": 4.5,
   319                     "clip_sha256": self.ctx.sha(folder / "clip.mp4"),
   320                     "prompt_sha256": hashlib.sha256(b"abstract light").hexdigest()})
   321          self.write(self.ctx.path(f"{hg6.O}/product/manifest.json"), {
   322              "higgsfield": [{"job_id": "extra-job", "credits": credits, "prompt": prompt}]})
   323          return hg6.job_part(self.ctx, [folder])[1]
   324  
   325      def test_extra_job_rejects_unknown_boolean_negative_and_nonfinite_costs(self):
   326          for value in ("unknown", True, -1, 6.0, float("nan"), float("inf")):
   327              with self.subTest(value=value):
   328                  self.assertFalse(self.job(credits=value))
   329  
   330      def test_extra_job_prompt_must_match_job_record(self):
   331          self.assertFalse(self.job(prompt="unrelated prompt"))
   332  
   333      def test_extra_job_accepts_consistent_numeric_cost_and_prompt(self):
   334          self.assertTrue(self.job())
   335  
   336      def test_local_job_manifest_cannot_replace_shipped_job_references(self):
   337          self.assertTrue(self.job())
   338          folder = self.ctx.path("assets/generated/extra")
   339          output = self.ctx.path(f"{hg6.O}/product/manifest.json")
   340          output.rename(folder / "manifest.json")
   341          self.assertFalse(hg6.job_part(self.ctx, [folder])[1])
   342  
   343      def test_unreferenced_generated_clip_needs_prompt_cost_and_intent(self):
   344          self.assertTrue(self.job())
   345          folder = self.ctx.path("assets/generated/orphan")
   346          folder.mkdir()
   347          (folder / "clip.mp4").write_bytes(b"orphan")
   348          self.write(folder / "job.json", {"id": "orphan-job"})
   349          self.assertFalse(hg6.job_part(self.ctx, hg6.generated(self.ctx))[1])
   350  
   351      def test_shipped_generated_input_needs_its_own_job_reference(self):
   352          self.assertTrue(self.job())
   353          original = self.ctx.path("assets/generated/extra")
   354          folder = self.ctx.path("assets/generated/second")
   355          folder.mkdir()
   356          (folder / "clip.mp4").write_bytes(b"second")
   357          self.write(folder / "job.json", {"id": "second-job", "params": {"prompt": "abstract light"}})
   358          intent = self.ctx.json(original / "intent.json")
   359          intent.update(job_id="second-job", clip_sha256=self.ctx.sha(folder / "clip.mp4"))
   360          self.write(folder / "intent.json", intent)
   361          self.write(folder / "manifest.json", {"higgsfield": [{"job_id": "second-job", "credits": 4.5, "prompt": "abstract light"}]})
   362          manifest = self.ctx.path(f"{hg6.O}/product/manifest.json")
   363          doc = self.ctx.json(manifest)
   364          doc["inputs"] = [{"path": str(folder / "clip.mp4"), "sha256": self.ctx.sha(folder / "clip.mp4"), "role": "b-roll"}]
   365          self.write(manifest, doc)
   366          self.assertFalse(hg6.job_part(self.ctx, hg6.generated(self.ctx))[1])
   367  
   368      def test_copied_generated_clip_needs_an_owning_manifest_reference(self):
   369          self.assertTrue(self.job())
   370          clip = self.ctx.path(f"{hg6.O}/unlisted/extra.mp4")
   371          clip.parent.mkdir(parents=True)
   372          shutil.copyfile(self.ctx.path("assets/generated/extra/clip.mp4"), clip)
   373          self.assertFalse(hg6.job_part(self.ctx, hg6.generated(self.ctx))[1])
   374  
   375      def test_generated_asset_input_hash_must_match_its_job(self):
   376          self.assertTrue(self.job())
   377          folder = self.ctx.path("assets/generated/extra")
   378          self.write(folder / "manifest.json", {"asset_id": "generated-asset", "higgsfield": [
   379              {"job_id": "extra-job", "credits": 4.5, "prompt": "abstract light"}]})
   380          manifest = self.ctx.path(f"{hg6.O}/product/manifest.json")
   381          doc = self.ctx.json(manifest)
   382          doc["inputs"] = [{"asset_id": "generated-asset", "sha256": "wrong", "role": "b-roll"}]
   383          self.write(manifest, doc)
   384          self.assertFalse(hg6.job_part(self.ctx, hg6.generated(self.ctx))[1])
   385  
   386  
   387  if __name__ == "__main__":
   388      unittest.main()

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
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 08-audit/gate-tests/fixes/test_hg6_video_lineage.py' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 08-audit/gate-tests/fixes/test_hg6_byte_inventory_and_replay_defaults.py' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 08-audit/gate-tests/fixes/test_hg6_inventory_replay_assets.py' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 08-audit/gate-tests/fixes/test_hg6_scope_and_derivation.py' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 3ms:
     1  """HG6 selected-run inventory, staged camera footage and per-output lineage."""
     2  import importlib.util
     3  import shutil
     4  import unittest
     5  from pathlib import Path
     6  from unittest.mock import patch
     7  
     8  spec = importlib.util.spec_from_file_location(
     9      "hg6_derivation_base", Path(__file__).with_name("test_hg6_video_lineage.py"))
    10  lineage = importlib.util.module_from_spec(spec)
    11  spec.loader.exec_module(lineage)
    12  base, hg6 = lineage.base, lineage.hg6
    13  
    14  
    15  class SelectedRun(base.Fixture):
    16      def select(self):
    17          shared = base.Shared(self.root, "hg6-selected", acceptance="selected-run")
    18          self.addCleanup(shared.close)
    19          self.ctx = base.Ctx(shared, "HG6")
    20  
    21      def test_selected_visual_inventory_cannot_borrow_clean_default_media(self):
    22          default = self.ctx.O / "product/film.mp4"
    23          default.parent.mkdir(parents=True)
    24          default.write_bytes(b"real-ui")
    25          self.select()
    26          selected = self.ctx.O / "product/film.mp4"
    27          selected.parent.mkdir(parents=True)
    28          selected.write_bytes(b"face")
    29          with patch.object(hg6, "_grab", side_effect=lambda *args: base.VisualAndJobs.fake_grab(self, *args)), \
    30               patch.object(hg6.checklib, "probe", return_value={"format": {"duration": "1"},
    31                   "streams": [{"codec_type": "video"}]}), \
    32               patch.object(hg6.checklib, "jev_noul", side_effect=lambda images, questions: {
    33                   q: .99 if q == "genperson" and next(iter(images.values())).read_bytes() == b"face" else .01
    34                   for q in questions}):
    35              part = next(p for p in hg6.visual_parts(self.ctx, self.root / "frames") if "shipped" in p[0])
    36          self.assertFalse(part[1], part)
    37  
    38      def test_selected_job_inventory_cannot_borrow_default_manifest(self):
    39          self.assertTrue(base.VisualAndJobs.job(self))
    40          self.select()
    41          self.write(self.ctx.O / "product/manifest.json", {"higgsfield": [
    42              {"job_id": "unknown-job", "credits": 4.5, "prompt": "abstract light"}]})
    43          part = hg6.job_part(self.ctx, hg6.generated(self.ctx))
    44          self.assertFalse(part[1], part)
    45  
    46      def test_owner_cannot_escape_selected_run_to_an_ancestor_manifest(self):
    47          self.select()
    48          self.write(self.root / "07-outputs/manifest.json", {})
    49          self.assertIsNone(hg6.owner(self.ctx, self.ctx.O / "unowned/clip.mp4"))
    50  
    51  
    52  @unittest.skipUnless(shutil.which("ffmpeg") and shutil.which("ffprobe"), "local ffmpeg required")
    53  class Derivation(base.Fixture):
    54      ff = base.Audio.ff
    55      job = base.VisualAndJobs.job
    56      fixture = lineage.VideoLineage.fixture
    57      record = lineage.VideoLineage.record
    58      part = lineage.VideoLineage.part
    59      generated_input = lineage.VideoLineage.generated_input
    60      recorded_input = lineage.VideoLineage.recorded_input
    61  
    62      def stage_camera(self):
    63          self.fixture()
    64          source = self.recorded_input()
    65          doc = self.ctx.json(source.parent / "source.json")
    66          doc["kind"] = "phone_footage"
    67          self.write(source.parent / "source.json", doc)
    68          self.staged = self.root / "assets/generated/composition/footage/clip.mp4"
    69          self.staged.parent.mkdir(parents=True)
    70          shutil.copyfile(source, self.staged)
    71          self.write(self.staged.parents[1] / "manifest.json", {"inputs": self.man["inputs"]})
    72          # Keep the shipped fixture independently derived from its camera input.
    73          shutil.copyfile(source, self.output)
    74          self.man["outputs"][0]["sha256"] = self.ctx.sha(self.output)
    75          self.record()
    76  
    77      def test_verified_staged_camera_clip_is_not_a_generated_job(self):
    78          self.stage_camera()
    79          self.assertNotIn(self.staged.parent, hg6.generated(self.ctx))
    80          part = self.part()
    81          self.assertTrue(part[1], part)
    82  
    83      def test_staged_camera_claim_requires_matching_bytes(self):
    84          self.stage_camera()
    85          shutil.copyfile(self.clip, self.staged)
    86          self.assertIn(self.staged.parent, hg6.generated(self.ctx))
    87          self.assertFalse(self.part()[1])
    88  
    89      def test_generation_record_overrides_a_camera_claim(self):
    90          self.stage_camera()
    91          self.write(self.staged.parent / "job.json", {"id": "missing-intent"})
    92          self.assertIn(self.staged.parent, hg6.generated(self.ctx))
    93          self.assertFalse(self.part()[1])
    94  
    95      def test_generated_manifest_overrides_a_camera_claim(self):
    96          self.stage_camera()
    97          self.write(self.staged.parent / "manifest.json", {"ai_generated": True})
    98          self.assertIn(self.staged.parent, hg6.generated(self.ctx))
    99          self.assertFalse(self.part()[1])
   100  
   101      def test_local_camera_source_record_is_sufficient_staging_provenance(self):
   102          self.stage_camera()
   103          (self.staged.parents[1] / "manifest.json").unlink()
   104          self.write(self.staged.parent / "source.json", {
   105              "file": "clip.mp4", "kind": "phone_footage", "sha256": self.ctx.sha(self.staged)})
   106          self.assertNotIn(self.staged.parent, hg6.generated(self.ctx))
   107  
   108      def test_local_camera_source_record_cannot_name_another_file(self):
   109          self.stage_camera()
   110          (self.staged.parents[1] / "manifest.json").unlink()
   111          self.write(self.staged.parent / "source.json", {
   112              "file": "other.mp4", "kind": "phone_footage", "sha256": self.ctx.sha(self.staged)})
   113          self.assertIn(self.staged.parent, hg6.generated(self.ctx))
   114  
   115      def test_unrecorded_clip_still_requires_a_generated_job(self):
   116          self.fixture()
   117          orphan = self.root / "assets/generated/orphan/clip.mp4"
   118          orphan.parent.mkdir(parents=True)
   119          shutil.copyfile(self.clip, orphan)
   120          self.assertIn(orphan.parent, hg6.generated(self.ctx))
   121          self.assertFalse(self.part()[1])
   122  
   123      def test_scaled_generated_output_cannot_borrow_unrelated_camera_lineage(self):
   124          self.fixture()
   125          self.recorded_input()
   126          self.ff("-i", self.clip, "-vf", "scale=128:128", "-c:v", "libx264", self.output)
   127          self.man["outputs"][0]["sha256"] = self.ctx.sha(self.output)
   128          self.record()
   129          part = self.part()
   130          self.assertFalse(part[1], part)
   131  
   132      def test_a_generated_input_does_not_prove_an_unrelated_output(self):
   133          self.fixture()
   134          self.generated_input()
   135          part = self.part()
   136          self.assertFalse(part[1], part)
   137  
   138      def test_recorded_input_does_not_prove_an_unrelated_output(self):
   139          self.fixture()
   140          self.recorded_input()
   141          part = self.part()
   142          self.assertFalse(part[1], part)
   143  
   144      def test_remux_of_declared_generated_source_keeps_its_job(self):
   145          self.fixture()
   146          self.generated_input()
   147          self.ff("-i", self.clip, "-c", "copy", "-metadata", "comment=remuxed", self.output)
   148          self.man["outputs"][0]["sha256"] = self.ctx.sha(self.output)
   149          self.record()
   150          part = self.part()
   151          self.assertTrue(part[1], part)
   152  
   153  
   154  @unittest.skipUnless(shutil.which("ffmpeg") and shutil.which("ffprobe"), "local ffmpeg required")
   155  class SelectedAudio(base.Fixture):
   156      ff = base.Audio.ff
   157      select = SelectedRun.select
   158  
   159      def test_selected_audio_inventory_cannot_borrow_clean_default_run(self):
   160          self.select()
   161          base.Audio.fixture(self)
   162          audio = self.ctx.O / "extra/narration.m4a"
   163          audio.parent.mkdir(parents=True)
   164          self.ff("-i", self.source, "-vn", "-c:a", "copy", audio)
   165          parts = hg6.provenance_parts(self.ctx)
   166          selected = [p for p in parts if self.ctx.rel(audio) in p[0]]
   167          self.assertTrue(selected, parts)
   168          self.assertTrue(any(not p[1] for p in selected), selected)
   169  
   170  
   171  if __name__ == "__main__":
   172      unittest.main()

 succeeded in 4ms:
     1  """HG6 inventories renamed generations and replays edits across shared assets."""
     2  import importlib.util
     3  import shutil
     4  import tempfile
     5  import unittest
     6  from pathlib import Path
     7  from unittest.mock import patch
     8  
     9  spec = importlib.util.spec_from_file_location(
    10      "hg6_replay_base", Path(__file__).with_name("test_hg6_scope_and_derivation.py"))
    11  base = importlib.util.module_from_spec(spec)
    12  spec.loader.exec_module(base)
    13  hg6 = base.hg6
    14  
    15  
    16  class Inventory(base.base.Fixture):
    17      job = base.base.VisualAndJobs.job
    18  
    19      def test_renamed_orphan_generation_fails_job_gate(self):
    20          self.assertTrue(self.job())
    21          orphan = self.root / "assets/generated/orphan"
    22          orphan.mkdir()
    23          (orphan / "take.webm").write_bytes(b"unrecorded-generation")
    24          self.write(orphan / "manifest.json", {"ai_generated": True})
    25          self.assertIn(orphan, hg6.generated(self.ctx))
    26          self.assertFalse(hg6.job_part(self.ctx, hg6.generated(self.ctx))[1])
    27  
    28      def test_generation_manifest_without_media_still_requires_records(self):
    29          self.assertTrue(self.job())
    30          orphan = self.root / "assets/generated/orphan"
    31          self.write(orphan / "manifest.json", {"ai_generated": True})
    32          self.assertIn(orphan, hg6.generated(self.ctx))
    33          self.assertFalse(hg6.job_part(self.ctx, hg6.generated(self.ctx))[1])
    34  
    35      def test_renamed_generation_with_matching_job_records_passes(self):
    36          self.assertTrue(self.job())
    37          g = self.root / "assets/generated/extra"
    38          (g / "clip.mp4").rename(g / "take.webm")
    39          part = hg6.job_part(self.ctx, hg6.generated(self.ctx))
    40          self.assertTrue(part[1], part)
    41  
    42      def test_second_unrecorded_video_in_a_job_directory_fails(self):
    43          self.assertTrue(self.job())
    44          (self.root / "assets/generated/extra/take.webm").write_bytes(b"another-generation")
    45          self.assertFalse(hg6.job_part(self.ctx, hg6.generated(self.ctx))[1])
    46  
    47  
    48  @unittest.skipUnless(shutil.which("ffmpeg") and shutil.which("ffprobe"), "local ffmpeg required")
    49  class SharedAssets(base.base.Fixture):
    50      ff = base.Derivation.ff
    51      job = base.Derivation.job
    52      fixture = base.Derivation.fixture
    53      recorded_input = base.Derivation.recorded_input
    54      generated_input = base.Derivation.generated_input
    55      record = base.Derivation.record
    56      part = base.Derivation.part
    57  
    58      def share(self):
    59          outside = tempfile.TemporaryDirectory()
    60          self.addCleanup(outside.cleanup)
    61          assets = self.root / "assets"
    62          shared = Path(outside.name) / "assets"
    63          assets.rename(shared)
    64          assets.symlink_to(shared, target_is_directory=True)
    65  
    66      def test_hashed_recorded_source_in_configured_assets_symlink_passes(self):
    67          self.fixture()
    68          source = self.recorded_input()
    69          shutil.copyfile(source, self.output)
    70          self.man["outputs"][0]["sha256"] = self.ctx.sha(self.output)
    71          self.record()
    72          self.share()
    73          part = self.part()
    74          self.assertTrue(part[1], part)
    75  
    76      def test_hashed_generated_source_in_configured_assets_symlink_passes(self):
    77          self.fixture()
    78          self.generated_input()
    79          shutil.copyfile(self.clip, self.output)
    80          self.man["outputs"][0]["sha256"] = self.ctx.sha(self.output)
    81          self.record()
    82          self.share()
    83          part = self.part()
    84          self.assertTrue(part[1], part)
    85  
    86      def test_symlink_beyond_configured_assets_root_is_rejected(self):
    87          self.fixture()
    88          source = self.recorded_input()
    89          self.share()
    90          outside = tempfile.TemporaryDirectory()
    91          self.addCleanup(outside.cleanup)
    92          target = Path(outside.name) / "source.mp4"
    93          shutil.copyfile(source, target)
    94          self.write(target.parent / "source.json", self.ctx.json(source.parent / "source.json"))
    95          source.unlink()
    96          source.symlink_to(target)
    97          with self.assertRaises(ValueError):
    98              hg6._source(self.ctx, self.output.parent, self.man)
    99          self.assertFalse(self.part()[1])
   100  
   101  
   102  @unittest.skipUnless(shutil.which("ffmpeg") and shutil.which("ffprobe"), "local ffmpeg required")
   103  class ProxyReplay(base.base.Fixture):
   104      ff = base.base.Audio.ff
   105      job = base.base.VisualAndJobs.job
   106  
   107      def fixture(self):
   108          from cut import render
   109          self.assertTrue(self.job())
   110          self.pack = self.ctx.O / "cut"
   111          self.pack.mkdir()
   112          self.src = self.root / "assets/raw/source.mp4"
   113          self.src.parent.mkdir(parents=True)
   114          self.ff("-f", "lavfi", "-i", "testsrc2=s=96x128:r=30:d=1", "-c:v", "libx264", self.src)
   115          clip = self.root / "assets/generated/extra/clip.mp4"
   116          self.ff("-f", "lavfi", "-i", "color=s=64x64:r=30:d=1", "-c:v", "libx264", clip)
   117          intent = self.ctx.json(clip.parent / "intent.json")
   118          intent["clip_sha256"] = self.ctx.sha(clip)
   119          self.write(clip.parent / "intent.json", intent)
   120          self.write(self.src.parent / "source.json", {"file": self.src.name, "sha256": self.ctx.sha(self.src)})
   121          self.final = self.pack / "final-9x16.mp4"
   122          shutil.copyfile(self.src, self.final)
   123          self.proxy = self.pack / "proxy-480.mp4"
   124          render.make_proxy(self.final, self.proxy)
   125          self.man = {"pipeline": "cut", "inputs": [{"role": "source-footage", "path": str(self.src), "sha256": self.ctx.sha(self.src)}]}
   126          self.record()
   127  
   128      def record(self):
   129          self.man["outputs"] = [{"path": p.name, "sha256": self.ctx.sha(p)} for p in (self.final, self.proxy)]
   130          self.write(self.pack / "manifest.json", self.man)
   131  
   132      def test_scaled_proxy_replays_from_verified_final(self):
   133          self.fixture()
   134          part = hg6.job_part(self.ctx, hg6.generated(self.ctx))
   135          self.assertTrue(part[1], part)
   136  
   137      def test_substituted_proxy_fails_even_with_updated_output_hash(self):
   138          self.fixture()
   139          self.ff("-f", "lavfi", "-i", "color=red:s=480x854:r=30:d=1", "-c:v", "libx264", self.proxy)
   140          self.record()
   141          self.assertFalse(hg6.job_part(self.ctx, hg6.generated(self.ctx))[1])
   142  
   143  
   144  if __name__ == "__main__":
   145      unittest.main()

 succeeded in 8ms:
     1  """HG6 shipped-video lineage and authentic Day 1 footage regressions."""
     2  import importlib.util
     3  import shutil
     4  import unittest
     5  from pathlib import Path
     6  from unittest.mock import patch
     7  
     8  spec = importlib.util.spec_from_file_location(
     9      "hg6_lineage_base", Path(__file__).with_name("test_hg6_acceptance.py"))
    10  base = importlib.util.module_from_spec(spec)
    11  spec.loader.exec_module(base)
    12  hg6 = base.hg6
    13  
    14  
    15  @unittest.skipUnless(shutil.which("ffmpeg") and shutil.which("ffprobe"), "local ffmpeg required")
    16  class VideoLineage(base.Fixture):
    17      ff = base.Audio.ff
    18      job = base.VisualAndJobs.job
    19  
    20      def fixture(self):
    21          self.assertTrue(self.job())
    22          self.clip = self.ctx.path("assets/generated/extra/clip.mp4")
    23          self.ff("-f", "lavfi", "-i", "color=s=64x64:r=10:d=1", "-c:v", "libx264", self.clip)
    24          intent = self.ctx.json(self.clip.parent / "intent.json")
    25          intent["clip_sha256"] = self.ctx.sha(self.clip)
    26          self.write(self.clip.parent / "intent.json", intent)
    27          self.output = self.ctx.path(f"{hg6.O}/extra/clip.mp4")
    28          self.output.parent.mkdir(parents=True)
    29          self.ff("-f", "lavfi", "-i", "color=red:s=64x64:r=10:d=1", "-c:v", "libx264", self.output)
    30          self.manifest = self.output.parent / "manifest.json"
    31          self.man = {"outputs": [{"path": self.output.name, "sha256": self.ctx.sha(self.output)}]}
    32          self.record()
    33  
    34      def record(self):
    35          self.write(self.manifest, self.man)
    36  
    37      def part(self):
    38          return hg6.job_part(self.ctx, hg6.generated(self.ctx))
    39  
    40      def generated_input(self):
    41          self.man["inputs"] = [{"path": str(self.clip), "sha256": self.ctx.sha(self.clip), "role": "b-roll"}]
    42          self.man["higgsfield"] = [{"job_id": "extra-job", "credits": 4.5, "prompt": "abstract light"}]
    43          self.record()
    44  
    45      def recorded_input(self):
    46          source = self.root / "assets/raw/day-01/source.mp4"
    47          source.parent.mkdir(parents=True)
    48          self.ff("-f", "lavfi", "-i", "color=blue:s=64x64:r=10:d=1", "-c:v", "libx264", source)
    49          self.write(source.parent / "source.json", {"file": source.name, "sha256": self.ctx.sha(source)})
    50          self.man["inputs"] = [{"path": str(source), "sha256": self.ctx.sha(source), "role": "source-footage"}]
    51          self.record()
    52          return source
    53  
    54      def test_unknown_video_with_only_a_hashed_output_is_rejected(self):
    55          self.fixture()
    56          self.assertFalse(self.part()[1])
    57  
    58      def test_unrelated_own_job_reference_does_not_prove_video_lineage(self):
    59          self.fixture()
    60          self.man["higgsfield"] = [{"job_id": "extra-job", "credits": 4.5, "prompt": "abstract light"}]
    61          self.record()
    62          self.assertFalse(self.part()[1])
    63  
    64      def test_generated_source_with_matching_own_job_reference_is_accepted(self):
    65          self.fixture()
    66          self.generated_input()
    67          self.assertTrue(self.part()[1], self.part())
    68  
    69      def test_generated_source_without_own_job_reference_is_rejected(self):
    70          self.fixture()
    71          self.generated_input()
    72          self.man.pop("higgsfield")
    73          self.record()
    74          self.assertFalse(self.part()[1])
    75  
    76      def test_generated_source_does_not_cover_an_unlisted_nested_video(self):
    77          self.fixture()
    78          self.generated_input()
    79          extra = self.output.parent / "nested/extra.mp4"
    80          extra.parent.mkdir()
    81          extra.write_bytes(b"unlisted-video")
    82          self.assertFalse(self.part()[1])
    83  
    84      def test_generated_source_does_not_cover_a_changed_output(self):
    85          self.fixture()
    86          self.generated_input()
    87          self.output.write_bytes(b"changed-video")
    88          self.assertFalse(self.part()[1])
    89  
    90      def test_nonmedia_hash_cannot_substitute_for_a_video_source(self):
    91          self.fixture()
    92          source = self.root / "script.json"
    93          source.write_text("{}")
    94          self.man["inputs"] = [{"path": str(source), "sha256": self.ctx.sha(source)}]
    95          self.record()
    96          self.assertFalse(self.part()[1])
    97  
    98      def test_verified_recorded_source_needs_no_generated_job_reference(self):
    99          self.fixture()
   100          source = self.recorded_input()
   101          self.assertTrue(self.part()[1], self.part())
   102          source.write_bytes(b"changed-source")
   103          self.assertFalse(self.part()[1])
   104  
   105      def test_remuxed_generated_output_cannot_claim_an_unrelated_recorded_source(self):
   106          self.fixture()
   107          self.recorded_input()
   108          self.ff("-i", self.clip, "-c", "copy", "-metadata", "comment=remuxed", self.output)
   109          self.man["outputs"][0]["sha256"] = self.ctx.sha(self.output)
   110          self.record()
   111          self.assertFalse(self.part()[1])
   112  
   113      @unittest.skipUnless(shutil.which("ffmpeg"), "local ffmpeg required")
   114      def test_remuxed_generated_video_still_requires_source_and_own_job(self):
   115          self.fixture()
   116          self.ff("-f", "lavfi", "-i", "color=s=64x64:r=10:d=1", "-c:v", "libx264", self.clip)
   117          self.ff("-i", self.clip, "-c", "copy", "-metadata", "comment=remuxed", self.output)
   118          self.assertNotEqual(self.ctx.sha(self.clip), self.ctx.sha(self.output))
   119          decoded = [hg6._ff(self.ctx, ["-v", "error", "-i", path, "-map", "0:v:0",
   120                                      "-f", "hash", "-hash", "sha256", "-"])
   121                     for path in (self.clip, self.output)]
   122          self.assertEqual(decoded[0], decoded[1])
   123          intent_path = self.clip.parent / "intent.json"
   124          intent = self.ctx.json(intent_path)
   125          intent["clip_sha256"] = self.ctx.sha(self.clip)
   126          self.write(intent_path, intent)
   127          self.man["outputs"][0]["sha256"] = self.ctx.sha(self.output)
   128          self.record()
   129          self.assertFalse(self.part()[1])
   130          self.generated_input()
   131          self.assertTrue(self.part()[1], self.part())
   132  
   133  
   134  class DayFootage(base.Fixture):
   135      def test_day1_asks_about_generated_people_regardless_of_rights_wording(self):
   136          final = self.ctx.path(hg6.daylib.rel("v1", "final-9x16.mp4"))
   137          final.parent.mkdir(parents=True)
   138          final.write_bytes(b"camera-footage")
   139          for rights in ({}, {"source": "camera recording of Alex speaking"},
   140                         {"source": "founder filmed on camera"}):
   141              with self.subTest(rights=rights):
   142                  self.write(final.parent / "rights.json", rights)
   143                  for generated_person in (False, True):
   144                      with self.subTest(generated_person=generated_person), \
   145                           patch.object(hg6.checklib, "probe", return_value={"format": {"duration": "24"},
   146                               "streams": [{"codec_type": "video"}]}), \
   147                           patch.object(hg6, "_grab", return_value=True), \
   148                           patch.object(hg6.checklib, "jev_noul", side_effect=lambda images, questions: {
   149                               k: .99 if k == "person" or (k == "genperson" and generated_person) else .01
   150                               for k in questions}):
   151                          part = next(p for p in hg6.visual_parts(self.ctx, self.root / "frames") if "Day 1" in p[0])
   152                          self.assertEqual(part[1], not generated_person, part)
   153  
   154  
   155  if __name__ == "__main__":
   156      unittest.main()

 succeeded in 9ms:
     1  """HG6 cannot skip renamed media or change the producer's replay defaults."""
     2  import contextlib
     3  import importlib.util
     4  import shutil
     5  import sys
     6  from pathlib import Path
     7  from unittest.mock import patch
     8  
     9  spec = importlib.util.spec_from_file_location(
    10      "hg6_bytes_base", Path(__file__).with_name("test_hg6_acceptance.py"))
    11  base = importlib.util.module_from_spec(spec)
    12  spec.loader.exec_module(base)
    13  hg6 = base.hg6
    14  
    15  
    16  @base.unittest.skipUnless(shutil.which("ffmpeg") and shutil.which("ffprobe"), "local ffmpeg required")
    17  class ByteInventory(base.Fixture):
    18      ff = base.Audio.ff
    19      job = base.VisualAndJobs.job
    20  
    21      def video(self, name):
    22          path = self.ctx.O / "extra" / name
    23          path.parent.mkdir(parents=True, exist_ok=True)
    24          self.ff("-f", "lavfi", "-i", "color=red:s=64x64:r=10:d=1", "-c:v", "libx264", "-f", "mp4", path)
    25          return path
    26  
    27      def visual(self):
    28          from PIL import Image
    29  
    30          def judge(images, questions):
    31              with Image.open(next(iter(images.values()))) as img:
    32                  red = img.convert("RGB").getpixel((0, 0))[0] > 200
    33              return {q: .99 if red and q == "genperson" else .01 for q in questions}
    34  
    35          with patch.object(hg6.checklib, "jev_noul", side_effect=judge):
    36              return next(p for p in hg6.visual_parts(self.ctx, self.root / "frames") if "shipped" in p[0])
    37  
    38      def test_visual_scan_includes_3gp_extensionless_and_misnamed_video(self):
    39          for name in ("clip.3gp", "clip", "clip.bin", "clip.png"):
    40              with self.subTest(name=name):
    41                  path = self.video(name)
    42                  part = self.visual()
    43                  self.assertIn("1 files", part[2], part)
    44                  self.assertFalse(part[1], part)
    45                  self.assertIn("flagged", part[2], part)
    46                  path.unlink()
    47  
    48      def test_audio_scan_includes_3gp_extensionless_and_misnamed_audio(self):
    49          for name in ("voice.3gp", "voice", "voice.bin", "voice.png"):
    50              with self.subTest(name=name):
    51                  path = self.ctx.O / "extra" / name
    52                  path.parent.mkdir(parents=True, exist_ok=True)
    53                  self.ff("-f", "lavfi", "-i", "sine=frequency=700:duration=1", "-c:a", "aac", "-f", "ipod", path)
    54                  parts = hg6.provenance_parts(self.ctx)
    55                  selected = [p for p in parts if self.ctx.rel(path) in p[0]]
    56                  self.assertEqual(len(selected), 1, parts)
    57                  self.assertFalse(selected[0][1], selected)
    58                  path.unlink()
    59  
    60      def test_lineage_includes_3gp_extensionless_and_misnamed_video(self):
    61          self.assertTrue(self.job())
    62          for name in ("clip.3gp", "clip", "clip.bin", "clip.png"):
    63              with self.subTest(name=name):
    64                  path = self.video(name)
    65                  part = hg6.job_part(self.ctx, hg6.generated(self.ctx))
    66                  self.assertFalse(part[1], part)
    67                  self.assertIn(self.ctx.rel(path), part[2], part)
    68                  path.unlink()
    69  
    70      def test_renamed_video_with_matching_lineage_is_accepted(self):
    71          self.assertTrue(self.job())
    72          clip = self.root / "assets/generated/extra/clip.mp4"
    73          self.ff("-f", "lavfi", "-i", "color=red:s=64x64:r=10:d=1", "-c:v", "libx264", clip)
    74          intent = self.ctx.json(clip.parent / "intent.json")
    75          intent["clip_sha256"] = self.ctx.sha(clip)
    76          self.write(clip.parent / "intent.json", intent)
    77          output = self.ctx.O / "product/clip"
    78          shutil.copyfile(clip, output)
    79          man = self.ctx.json(output.parent / "manifest.json")
    80          man["outputs"] = [{"path": output.name, "sha256": self.ctx.sha(output)}]
    81          self.write(output.parent / "manifest.json", man)
    82          part = hg6.job_part(self.ctx, hg6.generated(self.ctx))
    83          self.assertTrue(part[1], part)
    84  
    85      def test_extensionless_generated_orphan_requires_job_records(self):
    86          self.assertTrue(self.job())
    87          clip = self.video("clip")
    88          orphan = self.root / "assets/generated/orphan/take"
    89          orphan.parent.mkdir()
    90          clip.rename(orphan)
    91          self.assertIn(orphan.parent, hg6.generated(self.ctx))
    92          self.assertFalse(hg6.job_part(self.ctx, hg6.generated(self.ctx))[1])
    93  
    94      def test_extensionless_generated_clip_keeps_its_verified_job(self):
    95          self.assertTrue(self.job())
    96          clip = self.root / "assets/generated/extra/clip.mp4"
    97          self.ff("-f", "lavfi", "-i", "color=red:s=64x64:r=10:d=1", "-c:v", "libx264", clip)
    98          intent = self.ctx.json(clip.parent / "intent.json")
    99          intent["clip_sha256"] = self.ctx.sha(clip)
   100          self.write(clip.parent / "intent.json", intent)
   101          clip.rename(clip.with_name("take"))
   102          part = hg6.job_part(self.ctx, hg6.generated(self.ctx))
   103          self.assertTrue(part[1], part)
   104  
   105  
   106  class ReplayDefaults(base.Fixture):
   107      def replay(self, lane="acceptance-01", recipe=None, script=None):
   108          from cut import ingest, render
   109          from product import render as product
   110          work = self.root / f"replay-{len(list(self.root.iterdir()))}"
   111          work.mkdir()
   112          inputs = {"day": 1, "total": 58, "hook": "A daily build", "question": "What next?", "script": script or {}}
   113          if recipe is not None:
   114              inputs["recipe"] = recipe
   115          edl = {"duration": 15, "words": [
   116              {"line": line, "s": start, "e": end, "w": "Build"}
   117              for line, start, end in (("L3", 3, 5.5), ("L4", 6, 8), ("L5", 9, 11), ("L7", 13, 14))]}
   118          self.write(work / "replay.json", {"pipeline": "cut", "lane": lane, "inputs": inputs,
   119                     "edl": edl, "redactions": {"masks": []}})
   120          plans = []
   121          with contextlib.chdir(work), patch.object(sys, "argv", ["replay.py", str(base.ENGINE / "03-pipelines")]), \
   122               patch.object(ingest, "ingest", return_value={"video": "source.mp4", "audio48": "audio.wav"}), \
   123               patch.object(render, "render_final", side_effect=lambda edl, plan, *a, **kw: plans.append(plan)), \
   124               patch.object(render.cm, "sh"), patch.object(product.procs, "run"):
   125              exec(compile(hg6.REPLAY, "HG6-replay", "exec"), {})
   126          return plans[0]
   127  
   128      def test_legacy_inputs_without_recipe_replay_the_default(self):
   129          plan = self.replay()
   130          self.assertEqual([b["block"] for b in plan["blocks"]],
   131                           ["day-label", "hook-title", "word-caption", "timeline", "checklist-reveal", "end-question"])
   132  
   133      def test_named_lane_omits_boxes_unless_the_script_enables_them(self):
   134          for script, boxes in (({}, False), ({"boxes": True}, True), ({"boxes": False}, False)):
   135              with self.subTest(script=script):
   136                  plan = self.replay(lane="real-footage", recipe={"id": "daily"}, script=script)
   137                  blocks = {b["block"] for b in plan["blocks"]}
   138                  self.assertEqual("timeline" in blocks, boxes)
   139                  self.assertEqual("checklist-reveal" in blocks, boxes)
   140  
   141      def test_explicit_nondefault_recipe_is_preserved(self):
   142          plan = self.replay(recipe={"id": "one-take"})
   143          self.assertEqual(plan["recipe"], "one-take")
   144  
   145      def test_unknown_recipe_is_rejected(self):
   146          from cut.common import CutError
   147          with self.assertRaises(CutError):
   148              self.replay(recipe={"id": "not-a-recipe"})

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
/bin/zsh -lc 'ls assets/generated' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
broll-01
motion-stage
p05-daily-v1
p05-motion-stage
p05-safe-zone-proof
p05-safe-zone-proof.mp4
p05-tmp-snap

exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 03-pipelines/cut/render.py 320 396' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 03-pipelines/product/procs.py' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 03-pipelines/cut/common.py 1 150' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 03-pipelines/cut/render.py 33 121' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc "python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py --grep 'hg6|HG6|home|cache|TMP|python' ../.mise.toml .mise.toml pyproject.toml 08-audit/checks/reviews/HG6.json" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 31ms:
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
    35      return f"{int(day):02d}"
    36  
    37  
    38  LANE_ENV = "ZS_CUT_LANE"
    39  DEFAULT_OUT = "acceptance-01"
    40  
    41  
    42  def lane() -> str | None:
    43      """The cut lane (`engine cut --lane NAME`, env ZS_CUT_LANE). None is the acceptance lane (the paths below as they
    44      always were). A named lane keeps real footage apart from the acceptance rehearsal: its raw files, renders and packs
    45      live under their own folder, so a real Day 1 never touches the rehearsal Day 1."""
    46      v = os.environ.get(LANE_ENV, "").strip()
    47      if not v or v == DEFAULT_OUT:
    48          return None
    49      if not re.fullmatch(r"[a-z0-9][a-z0-9-]{0,39}", v):
    50          raise CutError(f"lane {v!r}: use lower-case letters, digits and dashes (at most 40)")
    51      return v
    52  
    53  
    54  PRIVATE_LANE = re.compile(r"real-footage(-[a-z0-9-]+)?")
    55  LOCAL_ONLY_ENV = "ZS_CUT_LOCAL_ONLY"
    56  
    57  
    58  def is_private_source(src_doc: dict) -> bool:
    59      """Every source that is not the synthetic rehearsal (phone footage, an assembly of phone clips, anything unknown) is a
    60      person's real recording: it never leaves this computer and never lands in a git-eligible lane."""
    61      return (src_doc or {}).get("kind") != "internal_rehearsal"
    62  
    63  
    64  def require_private_lane(what: str) -> str:
    65      """Real footage lives only in a `real-footage` lane, whose media .gitignore keeps out of git (proxies included)."""
    66      ln = lane()
    67      if not ln or not PRIVATE_LANE.fullmatch(ln):
    68          raise CutError(f"{what}: real footage goes only in a private lane: pass --lane real-footage (or real-footage-<name>); "
    69                         f"lane {ln or DEFAULT_OUT!r} is git-eligible")
    70      return ln
    71  
    72  
    73  class force_local_only:
    74      """Inside this block the cut sends nothing off this computer (no Jev frame check, no model take choice)."""
    75  
    76      def __enter__(self):
    77          self._old = os.environ.get(LOCAL_ONLY_ENV)
    78          os.environ[LOCAL_ONLY_ENV] = "1"
    79          return self
    80  
    81      def __exit__(self, *exc):
    82          if self._old is None:
    83              os.environ.pop(LOCAL_ONLY_ENV, None)
    84          else:
    85              os.environ[LOCAL_ONLY_ENV] = self._old
    86          return False
    87  
    88  
    89  def raw_dir(day, root: Path | None = None) -> Path:
    90      base = (root or engine_root()) / "assets" / "raw"
    91      ln = lane()
    92      return (base / ln if ln else base) / f"day-{day_tag(day)}"
    93  
    94  
    95  def work_dir(day, version: int, root: Path | None = None) -> Path:
    96      base = (root or engine_root()) / "assets" / "renders"
    97      ln = lane()
    98      return (base / ln if ln else base) / f"day-{day_tag(day)}" / f"v{version}"
    99  
   100  
   101  def pack_dir(day, version: int, root: Path | None = None) -> Path:
   102      return day_out_dir(day, root) / f"v{version}"
   103  
   104  
   105  def day_out_dir(day, root: Path | None = None) -> Path:
   106      return (root or engine_root()) / "07-outputs" / (lane() or DEFAULT_OUT) / f"day{day_tag(day)}"
   107  
   108  
   109  def sh(argv: list[str], *, timeout: float | None = None, check: bool = False, **kw) -> subprocess.CompletedProcess:
   110      kw.setdefault("capture_output", True)
   111      kw.setdefault("text", True)
   112      r = subprocess.run(argv, env=envsafe.tool_env(), timeout=timeout, **kw)
   113      if check and r.returncode != 0:
   114          raise CutError(f"{argv[0]} failed (exit {r.returncode}): {(r.stderr or '')[-400:]}")
   115      return r
   116  
   117  
   118  def ffmpeg(args: list[str], *, timeout: float | None = 900, check: bool = True) -> subprocess.CompletedProcess:
   119      return sh(["ffmpeg", "-y", "-hide_banner", "-v", "error", "-nostdin", *args], timeout=timeout, check=check)
   120  
   121  
   122  def probe(path: str | Path) -> dict:
   123      r = sh(["ffprobe", "-v", "error", "-show_format", "-show_streams", "-of", "json", str(path)], timeout=60)
   124      if r.returncode != 0:
   125          raise CutError(f"ffprobe cannot read {path}: {(r.stderr or '')[-200:]}")
   126      return json.loads(r.stdout)
   127  
   128  
   129  def duration(path: str | Path) -> float:
   130      return float(probe(path)["format"]["duration"])
   131  
   132  
   133  def tool_versions() -> dict:
   134      out = {}
   135      for name, argv, rx in (("ffmpeg", ["ffmpeg", "-version"], r"ffmpeg version (\S+)"),
   136                             ("ffprobe", ["ffprobe", "-version"], r"ffprobe version (\S+)"),
   137                             ("tesseract", ["tesseract", "--version"], r"tesseract (\S+)")):
   138          r = sh(argv, timeout=30)
   139          m = re.search(rx, (r.stdout or "") + (r.stderr or ""))
   140          out[name] = m.group(1) if m else "not found"
   141      real = os.path.realpath(shutil.which("whisper-cli") or "")
   142      m = re.search(r"whisper\.cpp/([^/]+)/", real)
   143      out["whisper-cli"] = m.group(1) if m else "not found"
   144      out["whisper-model"] = "large-v3-turbo"
   145      out["hyperframes"] = HF.split("@")[1]
   146      return out
   147  
   148  
   149  # ---- whisper -------------------------------------------------------------------------------
   150  def whisper_model() -> Path:

 succeeded in 54ms:
   320  
   321  def decode_ok(path: Path) -> None:
   322      """Full decode of every frame and sample: raises when the file is truncated or corrupt."""
   323      r = cm.sh(["ffmpeg", "-nostdin", "-v", "error", "-i", str(path), "-f", "null", "-"], timeout=900)
   324      if r.returncode != 0 or (r.stderr or "").strip():
   325          raise cm.CutError(f"{path.name} does not decode cleanly: {(r.stderr or '')[-200:]}")
   326      info = cm.probe(path)
   327      if not any(s["codec_type"] == "video" for s in info["streams"]):
   328          raise cm.CutError(f"{path.name} has no video stream")
   329  
   330  
   331  def make_audio(edl: dict, src_audio: Path, workdir: Path) -> tuple[Path, dict]:
   332      raw = assemble_audio(edl, src_audio, workdir / "audio-cut.wav")
   333      norm = workdir / "audio-norm.wav"
   334      info = loudnorm(raw, norm)
   335      return norm, info
   336  
   337  
   338  def render_final(edl: dict, plan: dict, src_video: Path, src_audio: Path, workdir: Path, final: Path, *, masker=None) -> dict:
   339      """The whole render, staged. Nothing appears at `final` until the staged file decodes and measures right; a
   340      killed run leaves only staging files, which the next run deletes first."""
   341      workdir.mkdir(parents=True, exist_ok=True)
   342      stage = workdir / "staging"
   343      if stage.exists():
   344          shutil.rmtree(stage)          # replay after a kill: stale partial files go
   345      stage.mkdir(parents=True)
   346      clip = assemble_video(edl, src_video, workdir / "footage-cut.mp4")
   347      if masker is not None:
   348          clip = masker(clip)           # sensitive-scan masks go over the footage before the overlays are composed
   349      tp = LOUD_TP
   350      for attempt in range(3):
   351          norm, ln = make_audio_tp(edl, src_audio, workdir, tp)
   352          project = build_project(plan, clip, workdir)
   353          blocks = block_record(plan, project)
   354          rendered = hf_render(project, stage / "render.partial.mp4")
   355          staged = mux(rendered, norm, stage / "final.partial.mp4")
   356          m = measure_loudness(staged)
   357          if m["true_peak_dbtp"] is not None and m["true_peak_dbtp"] > -1.0 and attempt < 2:
   358              tp -= 0.8
   359              shutil.rmtree(stage)
   360              stage.mkdir()
   361              continue
   362          break
   363      atomic.publish(staged, final, decode=decode_ok)
   364      shutil.rmtree(stage, ignore_errors=True)
   365      return {"loudnorm": ln, "loudness": m, "target_tp": tp, "blocks": blocks}
   366  
   367  
   368  def make_audio_tp(edl, src_audio, workdir, tp):
   369      raw = assemble_audio(edl, src_audio, workdir / "audio-cut.wav")
   370      norm = workdir / "audio-norm.wav"
   371      return norm, loudnorm(raw, norm, tp=tp)
   372  
   373  
   374  # ---- review extras ---------------------------------------------------------------------------
   375  def make_proxy(final: Path, dst: Path, *, max_bytes: int = 4_000_000) -> Path:
   376      for vb in (650, 480, 340):
   377          cm.ffmpeg(["-i", str(final), "-vf", "scale=480:854:flags=lanczos,setsar=1", "-c:v", "libx264", "-preset", "slow",
   378                     "-b:v", f"{vb}k", "-maxrate", f"{int(vb * 1.4)}k", "-bufsize", f"{vb * 2}k", "-pix_fmt", "yuv420p", "-r", "30",
   379                     "-c:a", "aac", "-b:a", "48k", "-ac", "1", "-movflags", "+faststart", str(dst)], timeout=600)
   380          if dst.stat().st_size <= max_bytes:
   381              return dst
   382      raise cm.CutError(f"proxy is {dst.stat().st_size} bytes, over {max_bytes}")
   383  
   384  
   385  def make_cover(final: Path, dst: Path, at: float) -> Path:
   386      cm.ffmpeg(["-ss", f"{at:.3f}", "-i", str(final), "-frames:v", "1", "-vf", "setsar=1", str(dst)])
   387      return dst
   388  
   389  
   390  def frame_png(video: Path, t: float, dst: Path, *, scale: str | None = None) -> Path:
   391      vf = ["setsar=1"] + ([f"scale={scale}"] if scale else [])
   392      cm.ffmpeg(["-ss", f"{t:.3f}", "-i", str(video), "-frames:v", "1", "-vf", ",".join(vf), str(dst)])
   393      return dst

 succeeded in 50ms:
    33  # ---- footage + audio -------------------------------------------------------------------------
    34  def assemble_video(edl: dict, src: Path, dst: Path) -> Path:
    35      parts, labels = [], []
    36      for i, sg in enumerate(edl["segments"]):
    37          z = sg["zoom"]
    38          crop = f"crop=w=trunc(iw/{z}/2)*2:h=trunc(ih/{z}/2)*2," if z != 1.0 else ""
    39          parts.append(f"[0:v]trim=start={sg['src_in']:.6f}:end={sg['src_out']:.6f},setpts=PTS-STARTPTS,{crop}"
    40                       f"scale={cm.W}:{cm.H}:flags=lanczos,setsar=1,fps={cm.FPS}[v{i}]")
    41          labels.append(f"[v{i}]")
    42      # a slow push-in over the whole cut (1.00 to 1.16): a held terminal screen never reads as a frozen frame
    43      push = (f"scale=w='trunc({cm.W}*(1+{PUSH}*t/{max(edl['duration'], 1.0):.3f})/2)*2':h=-2:eval=frame:flags=bicubic,"
    44              f"crop={cm.W}:{cm.H},setsar=1")
    45      parts.append("".join(labels) + f"concat=n={len(labels)}:v=1:a=0,{push},format=yuv420p[v]")
    46      script = dst.with_suffix(".filter.txt")
    47      script.write_text(";\n".join(parts), encoding="utf-8")
    48      cm.ffmpeg(["-i", str(src), "-/filter_complex", str(script), "-map", "[v]", "-c:v", "libx264", "-preset",
    49                 "medium", "-crf", "12", "-pix_fmt", "yuv420p", "-r", str(cm.FPS), "-an", str(dst)], timeout=1800)
    50      script.unlink(missing_ok=True)
    51      return dst
    52  
    53  
    54  def assemble_audio(edl: dict, src: Path, dst: Path) -> Path:
    55      fade = 0.008
    56      parts, labels = [], []
    57      for i, sg in enumerate(edl["segments"]):
    58          d = round(sg["out_out"] - sg["out_in"], 6)
    59          end = sg.get("audio_until", sg["src_out"])
    60          keep = round(end - sg["src_in"], 6)
    61          chain = (f"[0:a]atrim=start={sg['src_in']:.6f}:end={end:.6f},asetpts=PTS-STARTPTS,"
    62                   f"afade=t=in:st=0:d={fade},afade=t=out:st={max(0, keep - fade):.6f}:d={fade}")
    63          if keep < d - 1e-6:
    64              chain += f",apad=whole_dur={d:.6f}"
    65          parts.append(chain + f"[a{i}]")
    66          labels.append(f"[a{i}]")
    67      parts.append("".join(labels) + f"concat=n={len(labels)}:v=0:a=1,aresample={cm.SR}[a]")
    68      script = dst.with_suffix(".filter.txt")
    69      script.write_text(";\n".join(parts), encoding="utf-8")
    70      cm.ffmpeg(["-i", str(src), "-/filter_complex", str(script), "-map", "[a]", "-ac", "1", "-c:a", "pcm_s16le",
    71                 str(dst)], timeout=600)
    72      script.unlink(missing_ok=True)
    73      return dst
    74  
    75  
    76  def loudnorm(src: Path, dst: Path, *, tp: float = LOUD_TP, i: float = LOUD_I) -> dict:
    77      """Two-pass linear loudnorm to `i` LUFS with a true-peak ceiling of `tp`. Returns the measurements."""
    78      pass1 = f"loudnorm=I={i}:TP={tp}:LRA=11:print_format=json"
    79      r = cm.sh(["ffmpeg", "-nostdin", "-hide_banner", "-i", str(src), "-af", pass1, "-f", "null", "-"], timeout=600)
    80      m = re.search(r"\{[^{}]*\"input_i\"[^{}]*\}", r.stderr or "", re.S)
    81      if not m:
    82          raise cm.CutError("loudnorm pass 1 gave no measurement")
    83      meas = json.loads(m.group(0))
    84      filt = (f"loudnorm=I={i}:TP={tp}:LRA=11:measured_I={meas['input_i']}:measured_TP={meas['input_tp']}:"
    85              f"measured_LRA={meas['input_lra']}:measured_thresh={meas['input_thresh']}:offset={meas['target_offset']}:"
    86              f"linear=true,aresample={cm.SR}")
    87      cm.ffmpeg(["-i", str(src), "-af", filt, "-ac", "1", "-c:a", "pcm_s16le", str(dst)], timeout=600)
    88      # pass 1 is what ffmpeg measured on the cut audio (input_i, input_tp, input_lra, input_thresh, target_offset); pass 2 is the filter
    89      # string that was applied with those numbers. Both go to the pack (render.json) so a check can recompute them.
    90      return {"pass1": meas, "pass1_filter": pass1, "pass2_filter": filt, "target_i": i, "target_tp": tp, "target_lra": 11.0}
    91  
    92  
    93  def measure_loudness(path: Path) -> dict:
    94      """Integrated loudness and true peak of any media file (ebur128 with true-peak, the file as shipped)."""
    95      r = cm.sh(["ffmpeg", "-nostdin", "-hide_banner", "-i", str(path), "-vn", "-af", "ebur128=peak=true", "-f", "null", "-"],
    96                timeout=600)
    97      err = r.stderr or ""
    98      tail = err[err.rfind("Summary:"):] if "Summary:" in err else err
    99      mi = re.search(r"I:\s+(-?[\d.]+) LUFS", tail)
   100      mp = re.search(r"Peak:\s+(-?[\d.]+) dBFS", tail)
   101      lra = re.search(r"LRA:\s+([\d.]+) LU", tail)
   102      if not mi:
   103          raise cm.CutError("ebur128 gave no loudness")
   104      return {"integrated_lufs": float(mi.group(1)), "true_peak_dbtp": float(mp.group(1)) if mp else None,
   105              "lra_lu": float(lra.group(1)) if lra else None}
   106  
   107  
   108  # ---- HyperFrames project ---------------------------------------------------------------------
   109  # What the extra blocks say. The QC reads every pixel from y 850 down as caption (qc/checks.py, _pixels_by_zone), so a block
   110  # that draws below y 850 is measured as caption text. The timeline and checklist rows start at y 480 and 500 with 150 px
   111  # per row: two rows end at about y 800. The counter block (label at y 960, rule at y 1040) sits in the caption band, so the
   112  # daily plan does not mount it. The block stays in 06-templates/motion for other layouts.
   113  TIMELINE_STEPS = "Film|Cut"
   114  CHECKLIST_ITEMS = "Doctor|Secrets scan"     # two of the three commands in the terminal capture that exited 0
   115  
   116  
   117  def line_span(edl: dict, ln: str):
   118      ws = [w for w in edl["words"] if w["line"] == ln]
   119      return (ws[0]["s"], ws[-1]["e"]) if ws else None
   120  
   121  

 succeeded in 64ms:
     1  """Subprocesses of the product pipeline start here, with the cleaned environment (HG4).
     2  
     3  Every child runs in its own process group. On a timeout the whole group is terminated (SIGTERM, then SIGKILL after a
     4  short grace period) and reaped, so a timed-out `npx` cannot leave renderer or browser processes running.
     5  """
     6  from __future__ import annotations
     7  
     8  import os
     9  import signal
    10  import subprocess
    11  
    12  from _lib import envsafe
    13  
    14  GRACE_S = 3.0
    15  
    16  
    17  def _kill_group(proc: subprocess.Popen) -> None:
    18      for sig in (signal.SIGTERM, signal.SIGKILL):
    19          try:
    20              os.killpg(proc.pid, sig)
    21          except (ProcessLookupError, PermissionError):
    22              break
    23          try:
    24              proc.wait(timeout=GRACE_S)
    25              break
    26          except subprocess.TimeoutExpired:
    27              continue
    28      try:
    29          os.killpg(proc.pid, signal.SIGKILL)      # stragglers that ignored SIGTERM after their leader exited
    30      except (ProcessLookupError, PermissionError):
    31          pass
    32      try:
    33          proc.wait(timeout=GRACE_S)
    34      except subprocess.TimeoutExpired:
    35          pass
    36  
    37  
    38  def _run(argv, env, *, text: bool, input=None, timeout=None, capture_output=True, check=False, cwd=None, stdin=None):
    39      stdout = subprocess.PIPE if capture_output else None
    40      stderr = subprocess.PIPE if capture_output else None
    41      if stdin is None and input is None:
    42          stdin = subprocess.DEVNULL
    43      elif input is not None:
    44          stdin = subprocess.PIPE
    45      proc = subprocess.Popen(argv, env=env, stdout=stdout, stderr=stderr, stdin=stdin, text=text, cwd=cwd, start_new_session=True)
    46      try:
    47          out, err = proc.communicate(input=input, timeout=timeout)
    48      except subprocess.TimeoutExpired as exc:
    49          _kill_group(proc)
    50          try:
    51              proc.communicate(timeout=GRACE_S)
    52          except (subprocess.TimeoutExpired, ValueError, OSError):
    53              pass
    54          raise subprocess.TimeoutExpired(argv, timeout, output=exc.output, stderr=exc.stderr) from None
    55      except BaseException:
    56          _kill_group(proc)
    57          raise
    58      cp = subprocess.CompletedProcess(argv, proc.returncode, out, err)
    59      if check:
    60          cp.check_returncode()
    61      return cp
    62  
    63  
    64  def run(argv: list[str], **kw) -> subprocess.CompletedProcess:
    65      if "env" in kw:
    66          raise TypeError("product.procs.run builds the environment itself")
    67      kw.setdefault("text", True)
    68      return _run(argv, envsafe.tool_env(), **kw)
    69  
    70  
    71  def clean_run(argv: list[str], *, keep: tuple[str, ...] = (), **kw):
    72      if "env" in kw:
    73          raise TypeError("product.procs.clean_run builds the environment itself")
    74      env, report = envsafe.clean_env(keep=keep, extra=envsafe.QUIET_ENV)
    75      kw.setdefault("text", True)
    76      return _run(argv, env, **kw), report
    77  
    78  
    79  def child_env_report(keep: tuple[str, ...] = ()) -> dict:
    80      return envsafe.clean_env(keep=keep, extra=envsafe.QUIET_ENV)[1]
    81  
    82  
    83  def run_bytes(argv, **kw):
    84      """Like run() but returns stdout as bytes (raw frames)."""
    85      kw.pop("text", None)
    86      return _run(argv, envsafe.tool_env(), text=False, **kw).stdout

 exited 1 in 76ms:
Traceback (most recent call last):
  File "/private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py", line 30, in <module>
    for i, ln in lines(p):
                 ^^^^^^^^
  File "/private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py", line 23, in lines
    with open(p, encoding="utf-8", errors="replace") as fh:
         ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
FileNotFoundError: [Errno 2] No such file or directory: '../.mise.toml'

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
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
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 03-pipelines/cut/run.py 240 330' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
   240      for t in at_s:
   241          best = None
   242          for c in base_edl["cuts"]:
   243              r = rm.get(round(c["src_before"], 3))
   244              if r is None:
   245                  continue
   246              weight = 0.0 if "filler" in r["why"] else 1.5       # a word beats a trimmed pause at the same distance
   247              d = abs(c["out_t"] - t) + weight
   248              if best is None or d < best[0]:
   249                  best = (d, c, r)
   250          if best is None:
   251              raise cm.CutError("the cut has no removed stretch to restore")
   252          out.append({"at": t, "src_s": best[2]["src_s"], "out_t": best[1]["out_t"], "what": best[2]["what"], "why": best[2]["why"]})
   253      return out
   254  
   255  
   256  
   257  
   258  # ---- the run -----------------------------------------------------------------------------------------
   259  def display_question(text: str) -> str:
   260      return re.sub(r"(\w+)(\?)$", r"*\1*\2", text)
   261  
   262  
   263  def make_original_proxy(src: Path, dst: Path, *, keep_audio: bool = True) -> Path:
   264      """360x640 at 110 kbps, so the review page loads fast. Used on the already-masked excerpts, never on raw footage."""
   265      audio = ["-c:a", "aac", "-b:a", "28k", "-ac", "1"] if keep_audio else ["-an"]
   266      cm.ffmpeg(["-i", str(src), "-vf", "scale=360:640:flags=lanczos,setsar=1", "-c:v", "libx264", "-preset", "slow", "-b:v", f"{ORIGINAL_PROXY_KBPS}k",
   267                 "-maxrate", f"{int(ORIGINAL_PROXY_KBPS * 1.5)}k", "-bufsize", "300k", "-pix_fmt", "yuv420p", "-r", "30", *audio,
   268                 "-movflags", "+faststart", str(dst)], timeout=900)
   269      return dst
   270  
   271  
   272  def excerpt_intervals(edl: dict, src_dur: float, secs: float = EXCERPT_SECONDS) -> tuple[list[dict], list[dict]]:
   273      """The source stretches the review page needs: `secs` before and after each cut, merged where they touch.
   274      Returns (intervals [{src_s, src_e, x_s}] in excerpt time, per-cut windows)."""
   275      wins = []
   276      for n, c in enumerate(edl["cuts"]):
   277          b = (cm.snap(max(0.0, c["src_before"] - secs)), cm.snap(c["src_before"]))
   278          a = (cm.snap(c["src_after"]), cm.snap(min(src_dur, c["src_after"] + secs)))
   279          wins.append({"n": n, "before": b, "after": a})
   280      raw = sorted({w for x in wins for w in (x["before"], x["after"])})
   281      merged: list[list[float]] = []
   282      for a, b in raw:
   283          if merged and a <= merged[-1][1] + 1e-6:
   284              merged[-1][1] = max(merged[-1][1], b)
   285          else:
   286              merged.append([a, b])
   287      out, x = [], 0.0
   288      for a, b in merged:
   289          out.append({"src_s": a, "src_e": b, "x_s": round(x, 6)})
   290          x += round(b - a, 6)
   291      return out, wins
   292  
   293  
   294  def excerpt_time(intervals: list[dict], t: float) -> float:
   295      for iv in intervals:
   296          if iv["src_s"] - 1e-6 <= t <= iv["src_e"] + 1e-6:
   297              return round(iv["x_s"] + (t - iv["src_s"]), 3)
   298      raise cm.CutError(f"source time {t:.2f} s is not in the excerpts")
   299  
   300  
   301  def make_excerpts(video: Path, edl: dict, src_dur: float, work: Path, dst_video: Path, *, handle=None, use_jev: bool | None = None) -> dict:
   302      """The only original footage the pack carries: a few seconds each side of every cut, scanned and masked at full size like
   303      the shipped file, then reduced to 360x640. Returns the `excerpts.json` document."""
   304      ivs, wins = excerpt_intervals(edl, src_dur)
   305      work.mkdir(parents=True, exist_ok=True)
   306      parts_v = [f"[0:v]trim=start={iv['src_s']:.4f}:end={iv['src_e']:.4f},setpts=PTS-STARTPTS[v{k}]" for k, iv in enumerate(ivs)]
   307      parts_a = [f"[0:a]atrim=start={iv['src_s']:.4f}:end={iv['src_e']:.4f},asetpts=PTS-STARTPTS[a{k}]" for k, iv in enumerate(ivs)]
   308      cat = "".join(f"[v{k}][a{k}]" for k in range(len(ivs))) + f"concat=n={len(ivs)}:v=1:a=1[v][a]"
   309      graph = ";".join(parts_v + parts_a + [cat])        # inline: this ffmpeg has no -filter_complex_script
   310      full = work / "excerpts-full.mp4"
   311      cm.ffmpeg(["-i", str(video), "-filter_complex", graph, "-map", "[v]", "-map", "[a]", "-c:v", "libx264", "-preset", "fast",
   312                 "-crf", "16", "-pix_fmt", "yuv420p", "-r", "30", "-c:a", "aac", "-b:a", "96k", str(full)], timeout=900)
   313      masked, first, masks, last = sens.mask_loop(full, work / "excerpt-scan", work / "excerpts-masked.mp4", handle=handle, keep_audio=True, use_jev=use_jev)
   314      make_original_proxy(masked, dst_video)
   315      return {"schema": "excerpts-v1", "video": dst_video.name, "video_sha256": sha256_file(dst_video), "seconds_each_side": EXCERPT_SECONDS,
   316              "source_sha256": None, "intervals": ivs, "cuts": [{"n": w["n"], "before": {"src_s": w["before"][0], "src_e": w["before"][1],
   317                                                                                      "x_s": excerpt_time(ivs, w["before"][0])},
   318                                                                  "after": {"src_s": w["after"][0], "src_e": w["after"][1],
   319                                                                            "x_s": excerpt_time(ivs, w["after"][0])}} for w in wins],
   320              "scan": {"scanned": "full size (1080x1920) before the reduction to 360x640", "frames": first["frames"], "ocr_frames": first["ocr_frames"],
   321                       "hits_first_pass": len(first["hits"]), "masks": masks, "residual_hits": len(last["hits"]) if masks else len(first["hits"]),
   322                       "jev_ok": last["jev_ok"], "jev_frames": last["jev_frames"], "jev_expected": last["jev_expected"]}}
   323  
   324  
   325  def done(pack_dir: Path) -> bool:
   326      return (pack_dir / "manifest.json").exists()
   327  
   328  
   329  def postable_for(src_doc: dict, internal: bool) -> bool:
   330      """A cut may be posted only when it is not a rehearsal and the footage record holds the speaker's consent."""

exec
/bin/zsh -lc "python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py --grep '"'^def |script|capture|image|html|hook_media|states'"' 03-pipelines/product/plan.py" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc "python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py --grep 'kind|footage|file|sha256|pipeline|scenes' 07-outputs/acceptance-01/product/scenes.json 07-outputs/acceptance-01/product/manifest.json 08-audit/checks/reviews/HG6.json" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc "python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py --grep 'HG6|hg6' 08-audit/gate-tests/conftest.py 03-pipelines/verify/runner.py 03-pipelines/verify/codegate.py" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
03-pipelines/product/plan.py:3:`scenes.json` is the source of truth for a run: formats -> scenes, each with the words on screen, the capture state
03-pipelines/product/plan.py:25:         support="Drawn from real captures of the pilot build.", step="01 / 08", claims=["C01"]),
03-pipelines/product/plan.py:27:         support="Website requests and replies sit in one thread per customer.", step="02 / 08", capture="inbox-list", claims=["C02"]),
03-pipelines/product/plan.py:29:         support="What the customer asked for, and the showroom visit they already booked.", step="03 / 08", capture="thread-open", claims=["C03"]),
03-pipelines/product/plan.py:31:         support="Saved as a draft first. Approving queues it for delivery by email.", step="04 / 08", capture="draft-saved", claims=["C04"]),
03-pipelines/product/plan.py:33:         support="One tap on Approve and queue, and the reply is queued.", step="05 / 08", capture="approved-queued", claims=["C05"], ring="accent-alt"),
03-pipelines/product/plan.py:35:         support="Nothing they write reaches a customer until an owner approves it.", step="06 / 08", capture="agents", claims=["C06"]),
03-pipelines/product/plan.py:37:         support="The same threads on a phone-width screen.", step="07 / 08", capture="phone-inbox", claims=["C07"]),
03-pipelines/product/plan.py:39:         support="Invented business, real captures. The name and the price are not shown yet.", step="08 / 08", claims=["C08"]),
03-pipelines/product/plan.py:43:         support="Drawn from real captures of the pilot build.", claims=["C01"]),
03-pipelines/product/plan.py:45:         support="Saved as a draft first.", capture="draft-saved", claims=["C04"]),
03-pipelines/product/plan.py:47:         support="Approve and queue, and it is queued.", capture="approved-queued", claims=["C05"], ring="accent-alt"),
03-pipelines/product/plan.py:49:         support="Owners approve what the helpers write.", capture="agents", claims=["C06"]),
03-pipelines/product/plan.py:58:def footage_state(root: Path | None = None) -> dict | None:
03-pipelines/product/plan.py:64:def apply_footage(doc: dict, state: dict | None) -> dict:
03-pipelines/product/plan.py:73:def default_scenes(root: Path | None = None) -> dict:
03-pipelines/product/plan.py:81:def load_template():
03-pipelines/product/plan.py:90:def load_brand(brand_path: Path | None = None) -> dict:
03-pipelines/product/plan.py:94:def flags_of(brand: dict) -> dict:
03-pipelines/product/plan.py:99:def validate_format(aspect: str, fmt: dict, tpl) -> list[str]:
03-pipelines/product/plan.py:126:def scan_scenes(doc: dict, brand_path: Path | None = None, hg7=None) -> tuple[list[str], int]:
03-pipelines/product/plan.py:145:def load_hg7():
03-pipelines/product/plan.py:157:def hook_media(spec: dict, aspect: str) -> Path:
03-pipelines/product/plan.py:165:def scene_html(spec: dict, aspect: str, brand: dict | None = None) -> str:
03-pipelines/product/plan.py:169:    return tpl.scene_html(spec, aspect, brand, flags_of(brand), broll=broll)
03-pipelines/product/plan.py:175:def render_deps(root: Path | None = None) -> dict:
03-pipelines/product/plan.py:183:def render_deps_hash(root: Path | None = None) -> str:
03-pipelines/product/plan.py:187:def scene_hash(spec: dict, aspect: str, brand: dict | None = None) -> str:
03-pipelines/product/plan.py:191:    h.update(scene_html(spec, aspect, brand).encode())
03-pipelines/product/plan.py:193:        h.update(sha256_file(hook_media(spec, aspect)).encode())

 succeeded in 0ms:
07-outputs/acceptance-01/product/scenes.json:14:          "file": "product-bed-65s.m4a",
07-outputs/acceptance-01/product/scenes.json:15:          "sha256": "0e2f4e07b94d813a976d97738d0ba00368258679cc874ce8f59de90691aca1bf"
07-outputs/acceptance-01/product/scenes.json:19:        "output_sha256": "29dfb511712df273a7b72f61db20c735df46ba739cf281b0405c17b1ef6b0a11",
07-outputs/acceptance-01/product/scenes.json:22:          "file": "proxy-16x9.mp4",
07-outputs/acceptance-01/product/scenes.json:23:          "sha256": "b1a783dedf4d44f271d65d8ec1760c137399c3592fdbfc260b15c9d1d25dc159"
07-outputs/acceptance-01/product/scenes.json:27:      "scenes": [
07-outputs/acceptance-01/product/scenes.json:36:          "kind": "hook",
07-outputs/acceptance-01/product/scenes.json:49:          "kind": "inbox",
07-outputs/acceptance-01/product/scenes.json:62:          "kind": "thread",
07-outputs/acceptance-01/product/scenes.json:75:          "kind": "draft",
07-outputs/acceptance-01/product/scenes.json:88:          "kind": "approve",
07-outputs/acceptance-01/product/scenes.json:102:          "kind": "agents",
07-outputs/acceptance-01/product/scenes.json:115:          "kind": "phone",
07-outputs/acceptance-01/product/scenes.json:127:          "kind": "close",
07-outputs/acceptance-01/product/scenes.json:138:          "kind": "hook",
07-outputs/acceptance-01/product/scenes.json:140:          "segment_sha256": "93951cb715c13c3a8510e0f46545d90c02a0d078755a31f5a009b07525ef8fcc",
07-outputs/acceptance-01/product/scenes.json:148:          "kind": "inbox",
07-outputs/acceptance-01/product/scenes.json:150:          "segment_sha256": "7801a22629460514ee2428b5dd7fd3ecf92f153db2dc425ef65a0324f4a6f284",
07-outputs/acceptance-01/product/scenes.json:158:          "kind": "thread",
07-outputs/acceptance-01/product/scenes.json:160:          "segment_sha256": "8624d387975837d6dd93655a9600cee9e0682672bc3002ed61de4c0af7ddfdbd",
07-outputs/acceptance-01/product/scenes.json:168:          "kind": "draft",
07-outputs/acceptance-01/product/scenes.json:170:          "segment_sha256": "31e10c92176cda9e607c0d272d310687d1d48ce096ed9064fcdf4639ffb89090",
07-outputs/acceptance-01/product/scenes.json:178:          "kind": "approve",
07-outputs/acceptance-01/product/scenes.json:180:          "segment_sha256": "536a2a6424353fd1d06780a7801856a0d29cde6861cbb7d689030b2d200407b5",
07-outputs/acceptance-01/product/scenes.json:188:          "kind": "agents",
07-outputs/acceptance-01/product/scenes.json:190:          "segment_sha256": "293c7c2606b2963f9712c2eb641244f58628e823cbf4d3684e54bd79e767131d",
07-outputs/acceptance-01/product/scenes.json:198:          "kind": "phone",
07-outputs/acceptance-01/product/scenes.json:200:          "segment_sha256": "e18a08354653523e1169f81fce53c821506baa4f211d8cb04d9d77cf9f1ca454",
07-outputs/acceptance-01/product/scenes.json:208:          "kind": "close",
07-outputs/acceptance-01/product/scenes.json:210:          "segment_sha256": "84deb9cacb7c697165b289d66f54c3517ec4a15afe65542ec5f90279de238a22",
07-outputs/acceptance-01/product/scenes.json:218:          "file": "product-bed-25s.m4a",
07-outputs/acceptance-01/product/scenes.json:219:          "sha256": "c95e9ad903503256fdd82354aba9557af1f2b853f488bca4e54bf39ff295e09f"
07-outputs/acceptance-01/product/scenes.json:223:        "output_sha256": "f1d13dc2fdb9a24375e6ebc59f70ed2d911e7455f7cc9f6a2e168b7316766e7d",
07-outputs/acceptance-01/product/scenes.json:226:          "file": "proxy-1x1.mp4",
07-outputs/acceptance-01/product/scenes.json:227:          "sha256": "5683bb83a2ad93f2605211e2e7b5e733751aad653d4a93f8f93d84e778b4b8f6"
07-outputs/acceptance-01/product/scenes.json:231:      "scenes": [
07-outputs/acceptance-01/product/scenes.json:240:          "kind": "hook",
07-outputs/acceptance-01/product/scenes.json:252:          "kind": "draft",
07-outputs/acceptance-01/product/scenes.json:264:          "kind": "approve",
07-outputs/acceptance-01/product/scenes.json:277:          "kind": "agents",
07-outputs/acceptance-01/product/scenes.json:288:          "kind": "close",
07-outputs/acceptance-01/product/scenes.json:298:          "kind": "hook",
07-outputs/acceptance-01/product/scenes.json:300:          "segment_sha256": "67ce2bf6f41dfbc2788e118d54d42ede5fa7e10dda2fc5dec9de4476f3d7854f",
07-outputs/acceptance-01/product/scenes.json:308:          "kind": "draft",
07-outputs/acceptance-01/product/scenes.json:310:          "segment_sha256": "d33f7e6116d26207e2c23bd5ea782ff40074a757202917abb3195cbd51ac0acb",
07-outputs/acceptance-01/product/scenes.json:318:          "kind": "approve",
07-outputs/acceptance-01/product/scenes.json:320:          "segment_sha256": "e4800b7616d3d401e23adfbb16068a05ad00c6188f6c8ac51b6ed5eacd3d27f1",
07-outputs/acceptance-01/product/scenes.json:328:          "kind": "agents",
07-outputs/acceptance-01/product/scenes.json:330:          "segment_sha256": "44adc6d676d4c285ae391d15e6d2fb6ac3e394a0023019416d59fd3caf4b233c",
07-outputs/acceptance-01/product/scenes.json:338:          "kind": "close",
07-outputs/acceptance-01/product/scenes.json:340:          "segment_sha256": "3e32dddb456baa2b332f0136a1c82dbce3a06e11acea151cda7c75e64bd93bc3",
07-outputs/acceptance-01/product/scenes.json:348:          "file": "product-bed-25s.m4a",
07-outputs/acceptance-01/product/scenes.json:349:          "sha256": "c95e9ad903503256fdd82354aba9557af1f2b853f488bca4e54bf39ff295e09f"
07-outputs/acceptance-01/product/scenes.json:353:        "output_sha256": "0a528bac3ed9d5daa4a604fb64b7a30f4344328358a0b5d101929108d0e17a44",
07-outputs/acceptance-01/product/scenes.json:356:          "file": "proxy-9x16.mp4",
07-outputs/acceptance-01/product/scenes.json:357:          "sha256": "c2710d49d0df2765934f49171e0c79e6192bc8bc8ebc1c02df8bf2b68ee58871"
07-outputs/acceptance-01/product/scenes.json:361:      "scenes": [
07-outputs/acceptance-01/product/scenes.json:370:          "kind": "hook",
07-outputs/acceptance-01/product/scenes.json:382:          "kind": "draft",
07-outputs/acceptance-01/product/scenes.json:394:          "kind": "approve",
07-outputs/acceptance-01/product/scenes.json:407:          "kind": "agents",
07-outputs/acceptance-01/product/scenes.json:418:          "kind": "close",
07-outputs/acceptance-01/product/scenes.json:428:          "kind": "hook",
07-outputs/acceptance-01/product/scenes.json:430:          "segment_sha256": "16d7e6e17ce0a5e6824f0213889099228b16356dc583e4f31d51d0fcbb4995fa",
07-outputs/acceptance-01/product/scenes.json:438:          "kind": "draft",
07-outputs/acceptance-01/product/scenes.json:440:          "segment_sha256": "c31316c19d9cd21b069faf3473fc12def6a618a8ee2e31d5a8a332331f688e6f",
07-outputs/acceptance-01/product/scenes.json:448:          "kind": "approve",
07-outputs/acceptance-01/product/scenes.json:450:          "segment_sha256": "19fd336d2b54041db6ef62ea3b4e8616edd35a9700b1ea682d01bf92217e0b12",
07-outputs/acceptance-01/product/scenes.json:458:          "kind": "agents",
07-outputs/acceptance-01/product/scenes.json:460:          "segment_sha256": "b0f0a4eb1db3e472145a1e561b691f6e0957c6175c013c769b8fc304ed4c482c",
07-outputs/acceptance-01/product/scenes.json:468:          "kind": "close",
07-outputs/acceptance-01/product/scenes.json:470:          "segment_sha256": "7b853662206a498203036805210da4dcd60b5688d277b9fcdc8c9dce79423fd5",
07-outputs/acceptance-01/product/scenes.json:477:  "schema": "product-scenes-1",
07-outputs/acceptance-01/product/manifest.json:6:  "footage": {
07-outputs/acceptance-01/product/manifest.json:7:    "kind": "internal_rehearsal",
07-outputs/acceptance-01/product/manifest.json:22:      "file": "assets/generated/broll-01/clip.mp4",
07-outputs/acceptance-01/product/manifest.json:24:      "sha256": "b692585003dea0588c0cae9a74127bf37fc40757b7c33f1b8375aa4b58f73b74",
07-outputs/acceptance-01/product/manifest.json:29:      "file": "assets/generated/broll-01/clip.mp4",
07-outputs/acceptance-01/product/manifest.json:31:      "sha256": "b692585003dea0588c0cae9a74127bf37fc40757b7c33f1b8375aa4b58f73b74",
07-outputs/acceptance-01/product/manifest.json:36:      "file": "assets/generated/broll-01/clip.mp4",
07-outputs/acceptance-01/product/manifest.json:38:      "sha256": "b692585003dea0588c0cae9a74127bf37fc40757b7c33f1b8375aa4b58f73b74",
07-outputs/acceptance-01/product/manifest.json:46:      "sha256": "b692585003dea0588c0cae9a74127bf37fc40757b7c33f1b8375aa4b58f73b74"
07-outputs/acceptance-01/product/manifest.json:52:      "sha256": "a5ba46e29020aaa18b80cddde499ed92b5ddfd39579dc28b15110f5b8707b06a"
07-outputs/acceptance-01/product/manifest.json:58:      "sha256": "1d6a92f8d6655c71a90c71a443ef30895a5a9525b13f5e555931a6a1e9ec1962"
07-outputs/acceptance-01/product/manifest.json:64:      "sha256": "53abc35234b74b4db38688a02c8cde07f0134e8e8440d1ab94a0384078364567"
07-outputs/acceptance-01/product/manifest.json:78:      "sha256": "29dfb511712df273a7b72f61db20c735df46ba739cf281b0405c17b1ef6b0a11"
07-outputs/acceptance-01/product/manifest.json:84:      "sha256": "b1a783dedf4d44f271d65d8ec1760c137399c3592fdbfc260b15c9d1d25dc159"
07-outputs/acceptance-01/product/manifest.json:90:      "sha256": "0a528bac3ed9d5daa4a604fb64b7a30f4344328358a0b5d101929108d0e17a44"
07-outputs/acceptance-01/product/manifest.json:96:      "sha256": "c2710d49d0df2765934f49171e0c79e6192bc8bc8ebc1c02df8bf2b68ee58871"
07-outputs/acceptance-01/product/manifest.json:102:      "sha256": "f1d13dc2fdb9a24375e6ebc59f70ed2d911e7455f7cc9f6a2e168b7316766e7d"
07-outputs/acceptance-01/product/manifest.json:108:      "sha256": "5683bb83a2ad93f2605211e2e7b5e733751aad653d4a93f8f93d84e778b4b8f6"
07-outputs/acceptance-01/product/manifest.json:112:      "path": "scenes.json",
07-outputs/acceptance-01/product/manifest.json:114:      "sha256": "a78d51ce043cd89de6739d02949f05ed79bac89479fbca7e647860f3ebf06ddb"
07-outputs/acceptance-01/product/manifest.json:120:      "sha256": "c0a64589d9f71c9a5297fea299f3ec6c9a3fe5930249f1866813dd678951b9ab"
07-outputs/acceptance-01/product/manifest.json:126:      "sha256": "730f7b967e12934cd0571b483dcdfdcfeaa0857d016642e7e43b208e86bf9c90"
07-outputs/acceptance-01/product/manifest.json:132:      "sha256": "0aa658e4d3354eb9fa5faea508dbff6bc01f4d7062c294a3838f74ffc3d979ca"
07-outputs/acceptance-01/product/manifest.json:138:      "sha256": "3b5379066482c29c856a6225904280be2df2745705f39c52ac97aff4614cde51"
07-outputs/acceptance-01/product/manifest.json:144:      "sha256": "f4e2eacad1cd7e99d557c17807ce67171bfbf8b4dee69178d18f7178321d9730"
07-outputs/acceptance-01/product/manifest.json:147:  "pipeline": "product",
07-outputs/acceptance-01/product/manifest.json:150:    "scenes": "v1",
07-outputs/acceptance-01/product/manifest.json:155:    "note": "run it; it re-measures the shipped files"
07-outputs/acceptance-01/product/manifest.json:164:      "assets/audio/product-bed-*.m4a (original, code-synthesised in 03-pipelines/product/music.py)",
08-audit/checks/reviews/HG6.json:17:  "sha256": "95634775331550518aca6927c4503106a3ac9dad6dc237eba7b61b735835d03b",
08-audit/checks/reviews/HG6.json:19:  "transcript_sha256": "345b4af4ddfae6e156fdb43673ae0c8ca6a8ef4174901ae724a02d44aa465b2e",

 succeeded in 0ms:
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
/bin/zsh -lc 'ls -l assets 08-audit/acceptance-01/checks/HG6.json' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
-rw-------@ 1 zero-suminc.  staff  27882 Nov 20 00:20 08-audit/acceptance-01/checks/HG6.json
lrwxr-xr-x@ 1 zero-suminc.  staff     70 Nov 19 02:25 assets -> /Users/zero-suminc./projects/zs-agent-business/marketing-engine/assets

exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 03-pipelines/product/plan.py 55 200' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc "python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py --grep 'failed|exception|invalid|source|independent' 08-audit/acceptance-01/checks/HG6.json" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc "python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py --grep 'def apply_masks|keep_audio|c:a|def mask_loop' 03-pipelines/cut/sensitive.py" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 10ms:
    55  FOOTAGE_STATE_REL = OUT_REL + "/footage.json"
    56  
    57  
    58  def footage_state(root: Path | None = None) -> dict | None:
    59      """The swapped-in footage record written by `engine product swap-footage`, or None (hook = broll-01)."""
    60      p = (root or engine_root()) / FOOTAGE_STATE_REL
    61      return json.loads(p.read_text()) if p.is_file() else None
    62  
    63  
    64  def apply_footage(doc: dict, state: dict | None) -> dict:
    65      if state:
    66          for aspect, fmt in doc["formats"].items():
    67              for s in fmt["scenes"]:
    68                  if s["kind"] == "hook":
    69                      s["footage"] = {"kind": state["kind"], "files": state["files"], "sha256": state["sha256"][aspect]}
    70      return doc
    71  
    72  
    73  def default_scenes(root: Path | None = None) -> dict:
    74      doc = {"schema": "product-scenes-1", "version": "v1", "template": "product-v1", "formats": {
    75          "16x9": {"role": "film", "scenes": json.loads(json.dumps(FILM))},
    76          "9x16": {"role": "cutdown", "scenes": json.loads(json.dumps(CUT))},
    77          "1x1": {"role": "square", "scenes": json.loads(json.dumps(CUT))}}}
    78      return apply_footage(doc, footage_state(root))
    79  
    80  
    81  def load_template():
    82      path = engine_root() / TEMPLATE_REL
    83      spec = importlib.util.spec_from_file_location("product_v1_template", path)
    84      mod = importlib.util.module_from_spec(spec)
    85      sys.modules["product_v1_template"] = mod
    86      spec.loader.exec_module(mod)
    87      return mod
    88  
    89  
    90  def load_brand(brand_path: Path | None = None) -> dict:
    91      return json.loads((brand_path or engine_root() / "05-brand/brand.json").read_text())
    92  
    93  
    94  def flags_of(brand: dict) -> dict:
    95      return {"name_approved": brand.get("name_approved") is True, "price_approved": brand.get("price_approved") is True,
    96              "name": brand.get("product_name") or brand.get("name")}
    97  
    98  
    99  def validate_format(aspect: str, fmt: dict, tpl) -> list[str]:
   100      errs = []
   101      scenes = fmt["scenes"]
   102      ids = [s["id"] for s in scenes]
   103      if len(set(ids)) != len(ids):
   104          errs.append(f"{aspect}: duplicate scene ids")
   105      for s in scenes:
   106          if s["kind"] not in tpl.KINDS:
   107              errs.append(f"{aspect}/{s['id']}: unknown kind {s['kind']!r}")
   108          d = float(s["dur"])
   109          if d <= 0 or abs(d * tpl.FPS - round(d * tpl.FPS)) > 1e-6:
   110              errs.append(f"{aspect}/{s['id']}: duration {d} is not a whole number of frames at {tpl.FPS} fps")
   111          for k in ("headline", "kicker", "support"):
   112              if not s.get(k):
   113                  errs.append(f"{aspect}/{s['id']}: missing {k}")
   114      total = sum(float(s["dur"]) for s in scenes)
   115      lo, hi = (45, 75) if aspect == "16x9" else (15, 30)
   116      if aspect == "1x1":
   117          lo, hi = 15, 30
   118      if not lo <= total <= hi:
   119          errs.append(f"{aspect}: total {total:g} s is outside {lo}-{hi} s")
   120      hook = scenes[0]["headline"].replace("*", "").split()
   121      if len(hook) > 7:
   122          errs.append(f"{aspect}: hook has {len(hook)} words; the limit is 7")
   123      return errs
   124  
   125  
   126  def scan_scenes(doc: dict, brand_path: Path | None = None, hg7=None) -> tuple[list[str], int]:
   127      """HG7 on every string that can reach a frame. Returns (findings, strings scanned)."""
   128      root = engine_root()
   129      hg7 = hg7 or load_hg7()
   130      brand_path = brand_path or root / "05-brand/brand.json"
   131      policy = hg7.load_policy(brand_path, brand_path.parent / "claims.md")
   132      brand = load_brand(brand_path)
   133      tpl = load_template()
   134      flags = flags_of(brand)
   135      pairs: list[tuple[str, str]] = []
   136      for aspect, fmt in doc["formats"].items():
   137          for s in fmt["scenes"]:
   138              pairs += [(f"{aspect}/{w}", t) for w, t in tpl.texts(s, flags)]
   139              for k in ("name", "price", "planted"):   # fields no template draws but a plan could try to smuggle in
   140                  if s.get(k):
   141                      pairs.append((f"{aspect}/{s['id']}:{k}", str(s[k])))
   142      return hg7.scan_texts(pairs, policy), len(pairs)
   143  
   144  
   145  def load_hg7():
   146      path = engine_root() / "06-templates/motion/_tools/hg7.py"
   147      spec = importlib.util.spec_from_file_location("hg7_product", path)
   148      mod = importlib.util.module_from_spec(spec)
   149      spec.loader.exec_module(mod)
   150      return mod
   151  
   152  
   153  FOOTAGE_REL = "assets/product-work/footage"
   154  FOOTAGE_KINDS = ("phone", "screen_recording", "internal_rehearsal")
   155  
   156  
   157  def hook_media(spec: dict, aspect: str) -> Path:
   158      """The video behind the hook: the swapped-in footage for this aspect when the spec carries it, else broll-01."""
   159      f = spec.get("footage")
   160      if f:
   161          return engine_root() / f["files"][aspect]
   162      return engine_root() / BROLL_REL
   163  
   164  
   165  def scene_html(spec: dict, aspect: str, brand: dict | None = None) -> str:
   166      brand = brand or load_brand()
   167      tpl = load_template()
   168      broll = "assets/broll.mp4" if spec["kind"] == "hook" else None
   169      return tpl.scene_html(spec, aspect, brand, flags_of(brand), broll=broll)
   170  
   171  
   172  ENCODE_SIG = "cbr9000k-x264-slow-high-gop30-nalhrd-v1"
   173  
   174  
   175  def render_deps(root: Path | None = None) -> dict:
   176      """Everything outside the scene's own words that changes its pixels: the font files, the template source and the renderer version."""
   177      root = root or engine_root()
   178      fdir = root / FONTS_REL
   179      fonts = {p.name: sha256_file(p) for p in sorted(fdir.iterdir()) if p.is_file() and p.suffix in (".woff2", ".woff", ".ttf", ".otf")} if fdir.is_dir() else {}
   180      return {"fonts": fonts, "template_sha256": sha256_file(root / TEMPLATE_REL), "renderer": HF, "encode": ENCODE_SIG}
   181  
   182  
   183  def render_deps_hash(root: Path | None = None) -> str:
   184      return hashlib.sha256(json.dumps(render_deps(root), sort_keys=True).encode()).hexdigest()
   185  
   186  
   187  def scene_hash(spec: dict, aspect: str, brand: dict | None = None) -> str:
   188      """Content hash of everything that can change a scene's pixels: the HTML, the b-roll bytes, the font files, the template and renderer
   189      version, and the encode recipe. Replacing a font or the renderer therefore makes a new segment name, never a stale cache hit."""
   190      h = hashlib.sha256()
   191      h.update(scene_html(spec, aspect, brand).encode())
   192      if spec["kind"] == "hook":
   193          h.update(sha256_file(hook_media(spec, aspect)).encode())
   194      h.update(render_deps_hash().encode())
   195      return h.hexdigest()

 succeeded in 3ms:
03-pipelines/cut/sensitive.py:211:def apply_masks(src: Path, dst: Path, masks: list[dict], *, keep_audio: bool = False) -> Path:
03-pipelines/cut/sensitive.py:219:               *(["-c:a", "copy"] if keep_audio else ["-an"]), str(dst)],
03-pipelines/cut/sensitive.py:235:def mask_loop(clip: Path, work: Path, dst: Path, *, handle=None, runner=None, rounds: int = 3, use_jev: bool | None = None,
03-pipelines/cut/sensitive.py:236:              keep_audio: bool = False) -> tuple[Path, dict, list[dict], dict]:
03-pipelines/cut/sensitive.py:248:        apply_masks(cur, nxt, plan, keep_audio=keep_audio)

 succeeded in 8ms:
08-audit/acceptance-01/checks/HG6.json:503:  "observed": "ok the b-roll clip's bytes match the Jev frame record and the intent record (clip b692585003de); ok recorded Jev frame scan: 5 frames, each re-hashes, person 0.2 or less, UI 0.2 or less, scene 0.5 or more (5 frames; changed []; worst person 0.03, ui 0.06, scene min 0.95); ok the clip has no audio stream (no generated voice), checked with ffprobe here (['video']); ok the generated cl
08-audit/acceptance-01/checks/HG6.json:526:      "detail": "1 clips; 5 frames; failed decodes []; []",
08-audit/acceptance-01/checks/HG6.json:531:      "detail": "3 versions; 12 frames; flagged or failed []",
08-audit/acceptance-01/checks/HG6.json:552:      "name": "the source audio is measured here from its bytes (envelope correlation against the synthetic master), not read from a rights line",
08-audit/acceptance-01/checks/HG6.json:557:      "name": "negative control: the synthetic master played backwards does not match the source audio",

codex
The sandbox blocked the test run when it tried to write its log in `/tmp`. I’m continuing with read-only, in-memory probes and reviewing the test code; I won’t claim the suite ran.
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
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 03-pipelines/_lib/envsafe.py 1 290' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'ls -l /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc "python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py --grep 'loudnorm|source|video|local|def' 03-pipelines/cut/provenance.py" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 35ms:
total 728
drwxr-xr-x@  3 zero-suminc.  wheel     96 Nov 20 02:23 __pycache__
-rwxr-xr-x@  1 zero-suminc.  wheel    760 Nov 19 23:03 asset.sh
-rw-r--r--@  1 zero-suminc.  wheel    757 Nov 19 22:45 b3twice.py
drwxr-xr-x@  5 zero-suminc.  wheel    160 Nov 19 23:16 bak
drwxr-xr-x@  7 zero-suminc.  wheel    224 Nov 19 22:59 br
-rw-------@  1 zero-suminc.  wheel    484 Nov 19 23:15 brief-motion.txt
drwxr-xr-x@ 10 zero-suminc.  wheel    320 Nov 19 22:52 briefs
-rw-r--r--@  1 zero-suminc.  wheel   1212 Nov 19 22:14 cal-aeo.log
-rw-r--r--@  1 zero-suminc.  wheel   1230 Nov 19 22:17 cal-digest.log
-rw-r--r--@  1 zero-suminc.  wheel   1175 Nov 19 22:13 cal-email.log
-rw-r--r--@  1 zero-suminc.  wheel   1404 Nov 19 22:21 cal-motion.log
-rw-r--r--@  1 zero-suminc.  wheel   1237 Nov 19 22:17 cal-script.log
-rw-r--r--@  1 zero-suminc.  wheel   1476 Nov 19 22:17 cal-still.log
-rw-r--r--@  1 zero-suminc.  wheel   1230 Nov 19 22:18 cal-video.log
-rw-r--r--@  1 zero-suminc.  wheel   1070 Nov 19 22:32 cal2-motion-grok.log
-rw-r--r--@  1 zero-suminc.  wheel    707 Nov 19 22:25 cal2-motion-sol.log
-rw-r--r--@  1 zero-suminc.  wheel    700 Nov 19 22:24 cal2-script-opus.log
-rw-r--r--@  1 zero-suminc.  wheel   1122 Nov 19 22:27 cal2-still-sol.log
-rw-r--r--@  1 zero-suminc.  wheel    694 Nov 19 22:36 cal3-motion-sol.log
-rw-r--r--@  1 zero-suminc.  wheel    682 Nov 19 22:39 cal4-still-sol.log
-rw-r--r--@  1 zero-suminc.  wheel    710 Nov 19 22:45 cal5-email-sol.log
-rw-r--r--@  1 zero-suminc.  wheel    716 Nov 19 22:42 cal5-still-sol.log
-rw-r--r--@  1 zero-suminc.  wheel    416 Nov 19 22:52 carousel-r3.log
-rw-r--r--@  1 zero-suminc.  wheel      6 Nov 19 22:50 carousel.pid
-rw-r--r--@  1 zero-suminc.  wheel   4181 Nov 20 04:25 coreloop.py
-rw-r--r--@  1 zero-suminc.  wheel    412 Nov 19 22:52 covers-r3.log
-rw-r--r--@  1 zero-suminc.  wheel      6 Nov 19 22:50 covers.pid
-rw-r--r--@  1 zero-suminc.  wheel   2105 Nov 19 22:51 drive.py
-rw-r--r--@  1 zero-suminc.  wheel   1461 Nov 19 23:01 drive1.log
-rw-r--r--@  1 zero-suminc.  wheel   1457 Nov 19 23:15 drive2.log
-rw-r--r--@  1 zero-suminc.  wheel    813 Nov 20 00:06 dry.py
-rw-r--r--@  1 zero-suminc.  wheel   4549 Nov 19 23:20 edit2.py
-rw-r--r--@  1 zero-suminc.  wheel    908 Nov 19 22:59 esol1.log
-rw-r--r--@  1 zero-suminc.  wheel    486 Nov 20 00:13 final.py
-rw-r--r--@  1 zero-suminc.  wheel   6300 Nov 19 23:25 fulltest.log
-rw-r--r--@  1 zero-suminc.  wheel  16876 Nov 19 22:56 gen.py
-rw-r--r--@  1 zero-suminc.  wheel     24 Nov 19 23:19 gp.txt
-rw-r--r--@  1 zero-suminc.  wheel     31 Nov 19 23:03 gping.txt
-rw-r--r--@  1 zero-suminc.  wheel   1828 Nov 19 23:02 hookpick.py
-rw-r--r--@  1 zero-suminc.  wheel    147 Nov 20 00:12 ids.txt
drwxr-xr-x@ 11 zero-suminc.  wheel    352 Nov 19 23:19 j
-rw-r--r--@  1 zero-suminc.  wheel      0 Nov 20 00:23 launch-t2-19301.log
-rw-r--r--@  1 zero-suminc.  wheel      0 Nov 20 00:25 launch-t2-35431.log
-rw-r--r--@  1 zero-suminc.  wheel      0 Nov 20 00:25 launch-t2-36437.log
-rw-r--r--@  1 zero-suminc.  wheel      0 Nov 20 00:26 launch-t2-45069.log
-rw-r--r--@  1 zero-suminc.  wheel      0 Nov 20 00:26 launch-t2-59073.log
-rw-r--r--@  1 zero-suminc.  wheel      0 Nov 20 00:19 launch-t2-97002.log
-rwxr-xr-x@  1 zero-suminc.  wheel    333 Nov 20 00:19 launch.sh
-rw-r--r--@  1 zero-suminc.  wheel   7341 Nov 20 02:23 loop.py
-rw-r--r--@  1 zero-suminc.  wheel    330 Nov 20 00:28 loopall.sh
-rw-r--r--@  1 zero-suminc.  wheel    509 Nov 19 22:47 low.py
drwxr-xr-x@ 12 zero-suminc.  wheel    384 Nov 19 23:00 m
-rwxr-xr-x@  1 zero-suminc.  wheel    271 Nov 19 22:52 matched.sh
-rw-r--r--@  1 zero-suminc.  wheel    594 Nov 19 23:18 motion-r2.log
-rw-r--r--@  1 zero-suminc.  wheel    520 Nov 19 23:34 motion-r3.log
-rw-r--r--@  1 zero-suminc.  wheel      5 Nov 19 23:15 motion.pid
-rw-r--r--@  1 zero-suminc.  wheel      6 Nov 19 23:32 motion3.pid
-rw-r--r--@  1 zero-suminc.  wheel  10582 Nov 19 22:54 motion_edit.py
drwxr-xr-x@  5 zero-suminc.  wheel    160 Nov 19 22:52 new
-rw-r--r--@  1 zero-suminc.  wheel    632 Nov 19 22:45 notes.py
-rw-r--r--@  1 zero-suminc.  wheel    417 Nov 19 23:02 p-aeo-crm-r5.log
-rw-r--r--@  1 zero-suminc.  wheel    417 Nov 19 23:02 p-aeo-fix-r4.log
-rw-r--r--@  1 zero-suminc.  wheel    417 Nov 19 23:02 p-aeo-jew-r4.log
-rw-r--r--@  1 zero-suminc.  wheel    429 Nov 19 23:05 p-email-cold-r14.log
-rw-r--r--@  1 zero-suminc.  wheel    429 Nov 19 23:05 p-email-warm-r14.log
drwxr-xr-x@  5 zero-suminc.  wheel    160 Nov 19 22:53 pages-before-r1
-rw-r--r--@  1 zero-suminc.  wheel    370 Nov 19 22:46 parts.py
-rw-r--r--@  1 zero-suminc.  wheel     40 Nov 19 23:16 pids.txt
-rw-r--r--@  1 zero-suminc.  wheel   1193 Nov 20 00:13 pkgfiles.py
-rw-r--r--@  1 zero-suminc.  wheel    395 Nov 19 22:54 raw1.json
-rw-r--r--@  1 zero-suminc.  wheel     57 Nov 19 22:56 raw2.json
-rw-r--r--@  1 zero-suminc.  wheel    719 Nov 20 00:15 rec.py
-rw-r--r--@  1 zero-suminc.  wheel    572 Nov 20 03:20 relaunch.sh
-rw-r--r--@  1 zero-suminc.  wheel    847 Nov 19 22:46 rep.py
-rw-r--r--@  1 zero-suminc.  wheel  12024 Nov 19 22:35 repro.log
-rw-r--r--@  1 zero-suminc.  wheel    486 Nov 19 22:33 repro.py
-rw-r--r--@  1 zero-suminc.  wheel      0 Nov 20 00:12 run-t1.log
-rw-r--r--@  1 zero-suminc.  wheel      6 Nov 20 00:12 run-t1.pid
-rwxr-xr-x@  1 zero-suminc.  wheel    314 Nov 20 00:12 runall.sh
-rwxr-xr-x@  1 zero-suminc.  wheel    661 Nov 19 23:01 runasset.sh
-rw-r--r--@  1 zero-suminc.  wheel   1004 Nov 20 00:18 runcheck.py
-rw-r--r--@  1 zero-suminc.  wheel   1543 Nov 20 00:12 safe-read.py
-rw-r--r--@  1 zero-suminc.  wheel    486 Nov 19 22:55 sol1.log
-rw-r--r--@  1 zero-suminc.  wheel    483 Nov 19 22:57 sol2.log
-rwxr-xr-x@  1 zero-suminc.  wheel   3603 Nov 20 00:12 solrev.sh
-rw-r--r--@  1 zero-suminc.  wheel    394 Nov 20 00:11 status.py
-rw-r--r--@  1 zero-suminc.  wheel   6315 Nov 19 23:44 test-full.txt
-rw-r--r--@  1 zero-suminc.  wheel   1183 Nov 19 22:46 twice.py
-rw-r--r--@  1 zero-suminc.  wheel      0 Nov 19 22:45 v0.err
-rw-r--r--@  1 zero-suminc.  wheel   1715 Nov 19 22:46 v0.json
-rw-r--r--@  1 zero-suminc.  wheel    178 Nov 19 22:45 v0.txt
-rw-r--r--@  1 zero-suminc.  wheel    178 Nov 19 23:21 v1.out
-rw-r--r--@  1 zero-suminc.  wheel    178 Nov 20 00:11 v1.txt
-rw-r--r--@  1 zero-suminc.  wheel    178 Nov 19 23:33 vi2.err
-rw-r--r--@  1 zero-suminc.  wheel      0 Nov 19 23:33 vi2.json

 succeeded in 25ms:
03-pipelines/cut/provenance.py:3:A rights line or `ai_disclosure` is a claim. This step measures where the source audio came from. When the day's source folder
03-pipelines/cut/provenance.py:4:holds a synthetic-voice master (the file the rehearsal tool wrote with macOS `say`), the audio track of the source video is
03-pipelines/cut/provenance.py:9:The record goes to the pack as `render.json` (`audio_provenance`). HG6 runs the same function again on the raw source and
03-pipelines/cut/provenance.py:27:MAX_LAG_S = 0.25         # the source may sit a little later than the master (encoder delay)
03-pipelines/cut/provenance.py:32:def _mono8k(src: Path, dst: Path) -> array.array:
03-pipelines/cut/provenance.py:40:def envelope(samples: array.array, sr: int = ENV_SR, frame_s: float = FRAME_S) -> list[float]:
03-pipelines/cut/provenance.py:52:def pearson(a: list[float], b: list[float]) -> float:
03-pipelines/cut/provenance.py:64:def best_match(src_env: list[float], master_env: list[float]) -> tuple[float, float]:
03-pipelines/cut/provenance.py:65:    """(best Pearson r, lag in seconds; positive = the source is later than the master) over +-MAX_LAG_S."""
03-pipelines/cut/provenance.py:82:def audio_stream(path: Path) -> dict:
03-pipelines/cut/provenance.py:90:def audio_provenance(raw: Path, src_doc: dict, *, tmp: Path | None = None) -> dict:
03-pipelines/cut/provenance.py:91:    """Measure the source audio of one day against the synthetic master in its source folder."""
03-pipelines/cut/provenance.py:97:        rec = {"schema": SCHEMA, "source_file": src.name, "source_sha256": sha256_file(src), "source_kind": src_doc.get("kind"),
03-pipelines/cut/provenance.py:98:               "audio_stream": audio_stream(src), "method": f"Pearson r of the {FRAME_S * 1000:.0f} ms loudness envelope (dB) of the source audio "
03-pipelines/cut/provenance.py:104:                        "note": "no synthetic master is on record for this source; the bytes cannot show a human voice, so a recorded voice "

 succeeded in 48ms:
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
/bin/zsh -lc 'ls 03-pipelines/product' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
PIPELINE.md
__init__.py
__pycache__
build.py
capture.py
checks.py
claimcheck.py
claims.py
cli.py
demo-origins.json
fidelity.py
footage.py
jevcheck.py
music.py
plan.py
procs.py
qc.py
render.py
revise.py
tests
tick.py

exec
/bin/zsh -lc "python3 -B -c 'import subprocess, re, ast; p=subprocess.run([\"python3\", \"/private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py\", \"08-audit/checks/HG6.py\"],capture_output=True,text=True,check=True); src=\"\\n\".join(re.sub(r\""'^'"\\s*\\d+  \", \"\", s) for s in p.stdout.splitlines()); print(\"Masked-source AST parse:\", bool(ast.parse(src)))' " in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc "python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py --grep '"'^def (assemble|mux)|"postable"|cap|voice'"' 03-pipelines/cut/provenance.py 03-pipelines/cut/pack.py" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc "python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py --grep 'source-footage|hook_media|inputs|footage|def ' 03-pipelines/product/run.py 03-pipelines/product/footage.py" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 32ms:
03-pipelines/cut/provenance.py:4:holds a synthetic-voice master (the file the rehearsal tool wrote with macOS `say`), the audio track of the source video is
03-pipelines/cut/provenance.py:5:decoded and its loudness envelope is correlated with the master's. A match means the footage carries that synthetic voice,
03-pipelines/cut/provenance.py:6:whatever any text says. When no master matches, the record says `unmatched`: the pipeline cannot prove a human voice from the
03-pipelines/cut/provenance.py:7:bytes (there is no voice classifier), so a recorded voice stays a claim that a person confirms with the speaker's consent.
03-pipelines/cut/provenance.py:103:            rec.update({"voice": "unmatched", "synthetic_master": None, "r": None, "lag_s": None, "matched": False,
03-pipelines/cut/provenance.py:104:                        "note": "no synthetic master is on record for this source; the bytes cannot show a human voice, so a recorded voice "
03-pipelines/cut/provenance.py:112:        rec.update({"voice": "synthetic" if matched else "unmatched",
03-pipelines/cut/provenance.py:114:                                         "generator": master_doc.get("generator"), "voices": master_doc.get("voices")},
03-pipelines/cut/pack.py:57:            source="internal rehearsal: a terminal replay of real engine output, read by a synthetic voice (macOS text-to-speech)",
03-pipelines/cut/pack.py:58:            licence="internal use only; the synthetic voice and the replay are ours, no third-party material, no person recorded",
03-pipelines/cut/pack.py:60:            ai_disclosure="synthetic voice (macOS text-to-speech, voices Samantha and Daniel); no generated face or person",
03-pipelines/cut/pack.py:63:    recorded = bool(source.get("postable")) and consent not in ("", "consent not recorded")
03-pipelines/cut/pack.py:80:          "1. Open `review.html`. Check the proof shot, the rights line and the captions (about a minute).",
03-pipelines/cut/pack.py:83:          "4. Post `final-9x16.mp4` by hand from the handoff folder, with the text in `caption-ig.txt` or `caption-tiktok.txt`.",
03-pipelines/cut/pack.py:84:          "5. Set the cover to `cover.png`. Check the caption sits inside the platform overlay (review page, overlay tab).",
03-pipelines/cut/pack.py:104:        ig += "\n\n(AI label on: synthetic voice.)"
03-pipelines/cut/pack.py:128:          f"Every caption word is audible in the shipped audio: {len(quiet['lost'])} lost, {len(quiet['lost_negations'])} negations lost, "
03-pipelines/cut/pack.py:131:        L.append(f"- {ts(x['s'])} caption `{x['word']}`: sound present ({x['relative_db']} dB re speech), transcript differs.")

 exited 1 in 37ms:
Traceback (most recent call last):
  File "/private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py", line 30, in <module>
    for i, ln in lines(p):
                 ^^^^^^^^
  File "/private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py", line 23, in lines
    with open(p, encoding="utf-8", errors="replace") as fh:
         ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
FileNotFoundError: [Errno 2] No such file or directory: '03-pipelines/product/run.py'

 succeeded in 110ms:
Masked-source AST parse: True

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
/bin/zsh -lc "python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py --grep 'source-footage|hook_media|inputs|footage|def ' 03-pipelines/product/build.py 03-pipelines/product/footage.py" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 03-pipelines/product/footage.py' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc "python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py --grep 'HG6.py|synthetic.*(master|voice)|five|sampling' 08-audit/findings.jsonl" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 18ms:
03-pipelines/product/build.py:36:def out_dir() -> Path:
03-pipelines/product/build.py:40:def gate(doc: dict, brand_path: Path | None = None) -> int:
03-pipelines/product/build.py:55:def bed_recipe(total_s: float) -> str:
03-pipelines/product/build.py:60:def bed(total_s: float, *, force: bool = False) -> Path:
03-pipelines/product/build.py:74:def make_proxy(src: Path, dest: Path) -> dict:
03-pipelines/product/build.py:86:def render_set(doc: dict, dest: Path, *, force: bool = False, brand: dict | None = None, formats: list[str] | None = None,
03-pipelines/product/build.py:103:def scenes_record(doc: dict, rendered: dict, *, version: str, extra: dict | None = None) -> dict:
03-pipelines/product/build.py:116:def human_items(footage_kind: str, footage: dict | None = None) -> list[dict]:
03-pipelines/product/build.py:121:    if footage:
03-pipelines/product/build.py:122:        items.append({"id": "H2", "rubric": "E4", "what": f"Consent and rights for the hook footage (`{footage.get('kind')}`, source `{footage.get('source_name')}`, sha256 "
03-pipelines/product/build.py:123:                      f"`{str(footage.get('source_sha256'))[:12]}`): who is on film, a signed release for each person, and the owner of the clip. Until a person records them in "
03-pipelines/product/build.py:124:                      "`rights.json` the film is not cleared to post. No AI-generated imagery is in the hook.", "who": "the team (phone footage)"})
03-pipelines/product/build.py:126:        items.append({"id": "H2", "rubric": "E1", "what": f"Replace the stand-in hook footage when the team has filmed: `engine product swap-footage <clip.mp4> --kind phone`, then "
03-pipelines/product/build.py:127:                      f"`engine product build`. The film in this folder uses `{footage_kind}` material (invented business, screen captures of the real build). "
03-pipelines/product/build.py:128:                      "The pipeline needs no other change.", "who": "the team (phone footage)"})
03-pipelines/product/build.py:143:def write_human(dest: Path, footage_kind: str, footage: dict | None = None) -> Path:
03-pipelines/product/build.py:146:        "status": "OPEN", "to_do": human_items(footage_kind, footage)})
03-pipelines/product/build.py:149:def hook_media_record(doc: dict, root: Path | None = None) -> list[dict]:
03-pipelines/product/build.py:150:    """The media actually behind each hook scene of the plan: its file, its bytes' digest and whether it is the generated b-roll or supplied footage."""
03-pipelines/product/build.py:157:            f = plan.hook_media(s, aspect)
03-pipelines/product/build.py:159:                         "source": "footage" if s.get("footage") else "broll-01"})
03-pipelines/product/build.py:163:def write_manifest(dest: Path, rendered: dict, *, version: str, doc: dict, qc_note: str, extra_outputs: list[str] | None = None) -> Path:
03-pipelines/product/build.py:164:    """Inputs, rights and disclosures come from the media the plan actually renders (`hook_media_record`), never from a fixed declaration."""
03-pipelines/product/build.py:166:    hooks = hook_media_record(doc, root)
03-pipelines/product/build.py:167:    footage_state = plan.footage_state(root)
03-pipelines/product/build.py:169:    uses_footage = any(h["source"] == "footage" for h in hooks)
03-pipelines/product/build.py:171:    inputs = ["05-brand/brand.json", "05-brand/fonts (Cormorant Garamond, Inter, Roboto Mono; OFL 1.1)", "06-templates/video/product-v1/template.py",
03-pipelines/product/build.py:175:        inputs.append(f"{plan.BROLL_REL} ({BROLL_ASSET_ID}, Higgsfield job {BROLL_JOB})")
03-pipelines/product/build.py:176:    if uses_footage:
03-pipelines/product/build.py:177:        inputs += [f"{h['file']} (hook footage, kind {footage_state.get('kind') if footage_state else 'unknown'}, sha256 {h['sha256'][:12]})" for h in hooks if h["source"] == "footage"]
03-pipelines/product/build.py:178:    if uses_footage:
03-pipelines/product/build.py:179:        source = "Own layout built from screen captures of the pilot build (invented business) and footage supplied by the team behind the hook, plus an original synthesised music bed"
03-pipelines/product/build.py:180:        licence = ("Own work; fonts SIL OFL 1.1; music is original code; the hook footage is the team's own and NOT cleared: consent and release for every person on film "
03-pipelines/product/build.py:182:        disclosure = ("No AI-generated imagery in the hook: it is footage supplied by the team. Copy and layout written by Claude; the music is code-generated. "
03-pipelines/product/build.py:190:        inputs=inputs, source=source, licence=licence,
03-pipelines/product/build.py:203:        if h["source"] == "footage":
03-pipelines/product/build.py:204:            mb.add_input(root / h["file"], f"hook-footage-{h['aspect']}")
03-pipelines/product/build.py:214:    mb.extra["footage"] = ({k: footage_state[k] for k in ("kind", "source_name", "source_sha256", "files", "sha256")} | {"consent": "NOT recorded: HUMAN H2"}
03-pipelines/product/build.py:215:                           if uses_footage and footage_state else {"kind": "internal_rehearsal", "note": "hook is broll-01; all product screens are recreations of screen captures"})
03-pipelines/product/build.py:216:    mb.extra["hook_media"] = hooks
03-pipelines/product/build.py:222:def _tool_versions() -> dict:
03-pipelines/product/build.py:231:def _broll_prompt() -> str:
03-pipelines/product/build.py:236:def _broll_sha() -> str:
03-pipelines/product/build.py:240:def finish_version(doc: dict, dest: Path, rendered: dict, *, version: str, qc_note: str, extra_outputs: list[str] | None = None,
03-pipelines/product/build.py:249:    write_human(dest, "internal_rehearsal", plan.footage_state(root))
03-pipelines/product/build.py:254:def build(*, force: bool = False, dest: Path | None = None) -> dict:
03-pipelines/product/footage.py:1:"""Path B: put real footage behind the hook, in one command.
03-pipelines/product/footage.py:3:`engine product swap-footage clip.mp4 --kind phone` normalises the clip for each format (cover-crop to the frame size, 30 fps,
03-pipelines/product/footage.py:4:the hook's length, no audio, H.264), keeps the files by content under assets/product-work/footage, records them in
03-pipelines/product/footage.py:5:07-outputs/acceptance-01/product/footage.json and rebuilds. Only the hook scenes change hash, so every other scene is the
03-pipelines/product/footage.py:28:def hook_durations(doc: dict) -> dict[str, float]:
03-pipelines/product/footage.py:32:def probe_clip(path: Path) -> dict:
03-pipelines/product/footage.py:41:def normalise(src: Path, aspect: str, dur: float, dest: Path) -> Path:
03-pipelines/product/footage.py:54:def swap(clip: str | Path, *, kind: str = "phone", rebuild: bool = True, root: Path | None = None) -> dict:
03-pipelines/product/footage.py:76:    state = {"schema": "product-footage-1", "kind": kind, "source_sha256": src_sha, "source_name": clip.name,
03-pipelines/product/footage.py:81:    res = {"footage": state}
03-pipelines/product/footage.py:88:def clear(root: Path | None = None) -> bool:

 succeeded in 20ms:
08-audit/findings.jsonl:96:{"fix":"a sample frame with no caption box fails (`safe_zone_check` counts frames with no caption); sampling comes from the schedule so every chunk is sampled. The search runs over the whole caption area.","id":"P06-W5","package":"P06","severity":"WARN","source":"08-audit/reviews/P06-fixes.md","status":"fixed","title":"`checks.py:252` frames with no detected caption box were discarded.","verdict":
08-audit/findings.jsonl:153:{"fix":"Page, `claims.md` C20, `evidence.md` E23, `index.html` and `schema.jsonld` rebuilt: \"Step 1 of the work is a paid read-only check: five hours on your own systems, a live sample, a written go or no-go and a fixed quote.\" No price (price not approved)","id":"P09-W6","package":"P09","severity":"WARN","source":"08-audit/reviews/P09-fixes.md","status":"fixed","title":"CRM page said the free c
08-audit/findings.jsonl:289:{"file":"08-audit/checks/B1.py","finding_ids":["R421"],"fix":"All five suites exist and pass in the verify runs: b1 28 tests (27 pass; the 1 failure is the real digest post hit), b2 18, b3 55, b4 25, b5 31.","id":"P13-B1-suites-missing","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-deepseek-B.md","status":"false","title":"gate-tests suites b1-b5 do not exis
08-audit/findings.jsonl:298:{"file":"08-audit/checks/B4.py","finding_ids":["R244","R425","R607"],"fix":"Word grep removed. Direct probes in temp GateCase roots: after expiry refused with 'expired'; second use refused as consumed; revoke recorded and then refused as revoked; wrong destination refused while the own destination is allowed. 8 processes race _worker.py with execute: exactly 1 allowed, 1 receipt, 1 sink write and 
08-audit/findings.jsonl:333:{"file":"08-audit/checks/C4.py","finding_ids":["R624","R047","R261","R441"],"fix":"digest.html is parsed: 5+ h2 sections, every item URL of digest.md must be an href, each outlier's hook and why must be visible text, and external resources are detected case-insensitively (including protocol-relative).","id":"P13-C4-5","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts
08-audit/findings.jsonl:379:{"file":"08-audit/checks/E1.py","finding_ids":["R082"],"fix":"Two new parts per film, v1 and v2: container and stream metadata tags are scanned for watermark or stock-tool names, and the OCR words from the five sampled frames get the same scan. A visual logo watermark with no text or tag is still not detected; that would need an image model.","id":"P13-E1-02","package":"P13","severity":"WARN","sou
08-audit/findings.jsonl:381:{"file":"08-audit/checks/E1.py","finding_ids":["R084","R291","R657"],"fix":"OCR now covers all three formats of v1 and v2 at five frames placed in proportion to each probed duration. An ffmpeg or tesseract failure fails the part, and at least 15 confident words must be read. Moving -ss to after -i is for accuracy only; its old place was not itself a defect.","id":"P13-E1-04","package":"P13","sever
08-audit/findings.jsonl:469:{"file":"08-audit/checks/HG6.py","finding_ids":["R512","R139","R688"],"fix":"When a pack's rights declare a filmed or recorded person, the Day 1 frames are asked whether a person looks AI-generated. When the rights say no person was recorded (as today), any person still fails. The Day 1 UI question was not added: the footage is a real terminal screen replay, and HG6 bans generated screens, not cap
08-audit/findings.jsonl:470:{"file":"08-audit/checks/HG6.py","finding_ids":["R694"],"fix":"The manifest, intent and weekly-cap credits must each be a real number (not bool) before they are compared for equality.","id":"P13-HGb-6.2","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-grok-HGb.md","status":"fixed","title":"Missing credits compare equal (None == None == None)","verdict":"Real"
08-audit/findings.jsonl:471:{"file":"08-audit/checks/HG6.py","finding_ids":["R137","R328","R510"],"fix":"Five frames spread over each generated clip are now decoded from clip.mp4 into a temp folder with ffmpeg. A failed decode fails the part, and each frame gets a fresh person-and-UI Jev call. The recorded-frame part also fails a missing png_sha256.","id":"P13-HGb-6.3","package":"P13","severity":"BLOCK","source":"08-audit/ch
08-audit/findings.jsonl:472:{"file":"08-audit/checks/HG6.py","finding_ids":["R689","R138","R329"],"fix":"The check now scans every generated clip under assets/generated (a folder with job.json) on 5 decoded frames, and every Day 1 version on 4 frames. Every Higgsfield job named in any manifest under O must be one of the scanned clips. Product films and stills are code-rendered with real dashboard captures; their only generat
08-audit/findings.jsonl:473:{"file":"08-audit/checks/HG6.py","finding_ids":["R340","R695"],"fix":"Positive markers are now matched (synthetic voice, text-to-speech, TTS, ElevenLabs, AI narration, cloned voice and similar), after negated phrases ('no synthetic voice') are removed. Each postable Day 1 final is probed with ffprobe; one with an audio stream must state a recorded voice in its rights line. The credits None case is
08-audit/findings.jsonl:474:{"file":"08-audit/checks/HG6.py","finding_ids":["R140"],"fix":"The cut pipeline now measures audio provenance (cut/provenance.py): the 20 ms loudness envelope of the source audio is correlated (Pearson, best lag within 0.25 s) with the synthetic master (macOS say) recorded in assets/raw/day-01/source.json, the master's sha256 is checked, and the result is written to render.json (audio_provenance).
08-audit/findings.jsonl:475:{"file":"08-audit/checks/HG6.py","finding_ids":["R515"],"fix":"HG6 bans generated voice in shipped files. A pack marked postable false is an internal_rehearsal, not shipped, which matches RUBRIC.md's rehearsal labelling. Requiring no TTS there would fail the designed acceptance-01 rehearsal.","id":"P13-HGb-6.7","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-

 succeeded in 21ms:
     1  """Path B: put real footage behind the hook, in one command.
     2  
     3  `engine product swap-footage clip.mp4 --kind phone` normalises the clip for each format (cover-crop to the frame size, 30 fps,
     4  the hook's length, no audio, H.264), keeps the files by content under assets/product-work/footage, records them in
     5  07-outputs/acceptance-01/product/footage.json and rebuilds. Only the hook scenes change hash, so every other scene is the
     6  same cached segment. The pattern is the one P06's `daily-v1 swap` uses.
     7  """
     8  from __future__ import annotations
     9  
    10  import json
    11  import time
    12  from pathlib import Path
    13  
    14  from _lib.atomic import atomic_write_json
    15  from _lib.hashing import sha256_file
    16  from _lib.paths import engine_root
    17  
    18  from . import checks, plan, procs
    19  
    20  FOOTAGE_REL = plan.FOOTAGE_REL
    21  KINDS = plan.FOOTAGE_KINDS
    22  
    23  
    24  class FootageError(RuntimeError):
    25      pass
    26  
    27  
    28  def hook_durations(doc: dict) -> dict[str, float]:
    29      return {a: float(f["scenes"][0]["dur"]) for a, f in doc["formats"].items()}
    30  
    31  
    32  def probe_clip(path: Path) -> dict:
    33      info = checks.probe(path)
    34      v = next((s for s in info.get("streams", []) if s.get("codec_type") == "video"), None)
    35      if v is None:
    36          raise FootageError(f"{path} has no video stream")
    37      dur = float(info.get("format", {}).get("duration") or v.get("duration") or 0)
    38      return {"width": v["width"], "height": v["height"], "duration": dur}
    39  
    40  
    41  def normalise(src: Path, aspect: str, dur: float, dest: Path) -> Path:
    42      w, h = checks.ASPECT_SIZE[aspect]
    43      dest.parent.mkdir(parents=True, exist_ok=True)
    44      tmp = dest.with_suffix(".tmp.mp4")
    45      p = procs.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-i", str(src), "-t", f"{dur:g}", "-an",
    46                     "-vf", f"scale={w}:{h}:force_original_aspect_ratio=increase,crop={w}:{h},fps=30,format=yuv420p",
    47                     "-c:v", "libx264", "-preset", "slow", "-crf", "14", "-movflags", "+faststart", "-map_metadata", "-1", str(tmp)], timeout=900)
    48      if p.returncode:
    49          raise FootageError(f"ffmpeg could not normalise the clip for {aspect}: {p.stderr[-300:]}")
    50      tmp.replace(dest)
    51      return dest
    52  
    53  
    54  def swap(clip: str | Path, *, kind: str = "phone", rebuild: bool = True, root: Path | None = None) -> dict:
    55      root = root or engine_root()
    56      clip = Path(clip).expanduser()
    57      if kind not in KINDS:
    58          raise FootageError(f"kind must be one of {KINDS}")
    59      if not clip.is_file():
    60          raise FootageError(f"{clip} is not a file")
    61      doc = plan.default_scenes(root)
    62      need = hook_durations(doc)
    63      info = probe_clip(clip)
    64      if info["duration"] + 1e-6 < max(need.values()):
    65          raise FootageError(f"the clip is {info['duration']:.1f} s; the longest hook needs {max(need.values()):g} s")
    66      if min(info["width"], info["height"]) < 720:
    67          raise FootageError(f"the clip is {info['width']}x{info['height']}; the short side must be at least 720 px")
    68      src_sha = sha256_file(clip)
    69      files, shas = {}, {}
    70      for aspect, dur in need.items():
    71          dest = root / FOOTAGE_REL / f"{aspect}-{src_sha[:12]}.mp4"
    72          if not dest.is_file():
    73              normalise(clip, aspect, dur, dest)
    74          files[aspect] = f"{FOOTAGE_REL}/{dest.name}"
    75          shas[aspect] = sha256_file(dest)
    76      state = {"schema": "product-footage-1", "kind": kind, "source_sha256": src_sha, "source_name": clip.name,
    77               "source_size": f"{info['width']}x{info['height']}", "files": files, "sha256": shas,
    78               "swapped_at": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
    79               "note": "Footage of people needs a person's consent and a rights line before any public post (BRIEF rule 6)."}
    80      atomic_write_json(root / plan.FOOTAGE_STATE_REL, state)
    81      res = {"footage": state}
    82      if rebuild:
    83          from . import build
    84          res["build"] = build.build()
    85      return res
    86  
    87  
    88  def clear(root: Path | None = None) -> bool:
    89      """Go back to the stand-in hook (broll-01)."""
    90      p = (root or engine_root()) / plan.FOOTAGE_STATE_REL
    91      if p.is_file():
    92          p.unlink()
    93          return True
    94      return False

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "python3 -B -c 'import subprocess; make=subprocess.run([\"ffmpeg\",\"-nostdin\",\"-v\",\"error\",\"-f\",\"lavfi\",\"-i\",\"testsrc2=s=64x64:r=10:d=0.2\",\"-f\",\"gif\",\"pipe:1\"],capture_output=True,check=True); probe=subprocess.run([\"ffprobe\",\"-v\",\"error\",\"-show_format\",\"-show_streams\",\"-of\",\"json\",\"pipe:0\"],input=make.stdout,capture_output=True,check=True); import json; p=json.loads(probe.stdout); print(\"fixture: GIF, frames\",p[\"streams\"][0].get(\"nb_frames\"),\"duration\",p.get(\"format\",{}).get(\"duration\"),\"stream duration\",p[\"streams\"][0].get(\"duration\")); print(\"seek results:\"); [(lambda r: print(t,\"exit\",r.returncode,\"decoded PNG bytes\",len(r.stdout)))(subprocess.run([\"ffmpeg\",\"-nostdin\",\"-v\",\"error\",\"-ss\",t,\"-i\",\"pipe:0\",\"-map\",\"0:v:0\",\"-frames:v\",\"1\",\"-vf\",\"scale=640:-1\",\"-f\",\"image2pipe\",\"-c:v\",\"png\",\"pipe:1\"],input=make.stdout,capture_output=True)) for t in (\"0.02\",\"0.06\",\"0.10\",\"0.14\",\"0.18\")]' " in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 383ms:
fixture: GIF, frames None duration None stream duration 0.000000
seek results:
0.02 exit 0 decoded PNG bytes 324141
0.06 exit 0 decoded PNG bytes 324141
0.10 exit 0 decoded PNG bytes 324141
0.14 exit 0 decoded PNG bytes 0
0.18 exit 0 decoded PNG bytes 0

codex
I found a likely compatibility problem: HG6 applies the cut pipeline’s source-record format to product hook footage, but `product swap-footage` writes a different format. A read-only media probe also confirmed that seeking near the end of a short, valid GIF can return no frame, which HG6 treats as failure.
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
/bin/zsh -lc 'ls assets/generated/p05-safe-zone-proof assets/generated/p05-daily-v1 assets/generated/motion-stage' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
assets/generated/motion-stage:
hook-title

assets/generated/p05-daily-v1:
assets
compositions
footage
hyperframes.json
index.html
manifest.json
meta.json

assets/generated/p05-safe-zone-proof:
assets
compositions
footage
hyperframes.json
index.html
manifest.json
meta.json

exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 03-pipelines/product/build.py 149 218' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
   149  def hook_media_record(doc: dict, root: Path | None = None) -> list[dict]:
   150      """The media actually behind each hook scene of the plan: its file, its bytes' digest and whether it is the generated b-roll or supplied footage."""
   151      root = root or engine_root()
   152      rows = []
   153      for aspect in sorted(doc["formats"]):
   154          for s in doc["formats"][aspect]["scenes"]:
   155              if s["kind"] != "hook":
   156                  continue
   157              f = plan.hook_media(s, aspect)
   158              rows.append({"aspect": aspect, "scene": s["id"], "file": str(f.relative_to(root)), "sha256": sha256_file(f),
   159                           "source": "footage" if s.get("footage") else "broll-01"})
   160      return rows
   161  
   162  
   163  def write_manifest(dest: Path, rendered: dict, *, version: str, doc: dict, qc_note: str, extra_outputs: list[str] | None = None) -> Path:
   164      """Inputs, rights and disclosures come from the media the plan actually renders (`hook_media_record`), never from a fixed declaration."""
   165      root = engine_root()
   166      hooks = hook_media_record(doc, root)
   167      footage_state = plan.footage_state(root)
   168      uses_broll = any(h["source"] == "broll-01" for h in hooks)
   169      uses_footage = any(h["source"] == "footage" for h in hooks)
   170      ev = fidelity.evaluate(root, docs=[doc])
   171      inputs = ["05-brand/brand.json", "05-brand/fonts (Cormorant Garamond, Inter, Roboto Mono; OFL 1.1)", "06-templates/video/product-v1/template.py",
   172                f"07-outputs/acceptance-01/product/capture (screen captures of the zs-business owner dashboard build {ev['build'].get('next_build_id')})",
   173                "assets/audio/product-bed-*.m4a (original, code-synthesised in 03-pipelines/product/music.py)"]
   174      if uses_broll:
   175          inputs.append(f"{plan.BROLL_REL} ({BROLL_ASSET_ID}, Higgsfield job {BROLL_JOB})")
   176      if uses_footage:
   177          inputs += [f"{h['file']} (hook footage, kind {footage_state.get('kind') if footage_state else 'unknown'}, sha256 {h['sha256'][:12]})" for h in hooks if h["source"] == "footage"]
   178      if uses_footage:
   179          source = "Own layout built from screen captures of the pilot build (invented business) and footage supplied by the team behind the hook, plus an original synthesised music bed"
   180          licence = ("Own work; fonts SIL OFL 1.1; music is original code; the hook footage is the team's own and NOT cleared: consent and release for every person on film "
   181                     "and the clip's owner must be recorded by a person (HUMAN H2) before any public post")
   182          disclosure = ("No AI-generated imagery in the hook: it is footage supplied by the team. Copy and layout written by Claude; the music is code-generated. "
   183                        "The product screens are recreations of real captures, labelled simplified on screen.")
   184      else:
   185          source = "Own layout built from screen captures of the pilot build (invented business), one generated b-roll clip, and an original synthesised music bed"
   186          licence = "Own work; fonts SIL OFL 1.1; b-roll under the Higgsfield account terms (a person confirms commercial use before any public post); music is original code"
   187          disclosure = ("b-roll: one AI-generated clip (Seedance 2.0 via Higgsfield, abstract, no person, no UI). Copy and layout written by Claude; the music is code-generated. "
   188                        "The product screens are recreations of real captures, labelled simplified on screen.")
   189      rights = rights_line(
   190          inputs=inputs, source=source, licence=licence,
   191          scope="Internal acceptance example. A person approves claims.md and the film before any public post (BRIEF rule 6). Not for posting.",
   192          ai_disclosure=disclosure, internal_rehearsal=True, job_ids=[BROLL_JOB] if uses_broll else [])
   193      write_rights_json(dest / "rights.json", rights)
   194      mb = ManifestBuilder("product", dest, rights=rights, internal_rehearsal=True)
   195      mb.models = ["claude-opus-5-5", "jev-1.14.0"]
   196      mb.prompt_versions = {"product-filmmaker": ROLE_VERSION, "template": "product-v1", "scenes": doc.get("version", version)}
   197      mb.tools = {"renderer": render.HF, "encode": plan.ENCODE_SIG, "capture": "agent-browser + hyperframes capture",
   198                  "versions": {k: v for k, v in _tool_versions().items()}}
   199      if uses_broll:
   200          mb.add_higgsfield(BROLL_JOB, "seedance_2_0", BROLL_CREDITS, _broll_prompt(), cost_probe="reused, not regenerated: no credits spent by this run")
   201          mb.add_asset_input(BROLL_ASSET_ID, _broll_sha(), "b-roll")
   202      for h in hooks:
   203          if h["source"] == "footage":
   204              mb.add_input(root / h["file"], f"hook-footage-{h['aspect']}")
   205      mb.add_input(root / "05-brand/brand.json", "brand-tokens")
   206      mb.add_input(root / "06-templates/video/product-v1/template.py", "template")
   207      mb.add_input(root / plan.OUT_REL / "capture/receipts.json", "capture-receipts")
   208      for aspect, r in rendered.items():
   209          mb.add_output(dest / r["output"], f"film-{aspect}")
   210          mb.add_output(dest / r["proxy"]["file"], f"proxy-{aspect}")
   211      for name in ("scenes.json", "fidelity.md", "claims.md", "rights.json", "HUMAN-needed.json", *(extra_outputs or [])):
   212          if (dest / name).is_file():
   213              mb.add_output(dest / name, "support")
   214      mb.extra["footage"] = ({k: footage_state[k] for k in ("kind", "source_name", "source_sha256", "files", "sha256")} | {"consent": "NOT recorded: HUMAN H2"}
   215                             if uses_footage and footage_state else {"kind": "internal_rehearsal", "note": "hook is broll-01; all product screens are recreations of screen captures"})
   216      mb.extra["hook_media"] = hooks
   217      mb.extra["version"] = version
   218      mb.qc = {"check": "engine product check", "note": qc_note}

exec
/bin/zsh -lc "python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py --grep 'p05-safe-zone-proof|p05-daily-v1|motion-stage' assets/INDEX.json README.md 06-templates/daily-v1/*.py" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 exited 1 in 0ms:
assets/INDEX.json:117:      "path": "../../../zs-agent-business/marketing-engine/assets/generated/p05-safe-zone-proof.mp4",
assets/INDEX.json:162:      "path": "../../../zs-agent-business/marketing-engine/assets/generated/p05-daily-v1/footage/clip.mp4",
README.md:43:| `ast_7e5c44e15011613defda` | rehearsal-proof | `assets/generated/p05-safe-zone-proof.mp4` | `341ed7bef82ccf5ad79c251d03913143d3bcc5c9b7cebda2b628f8c0052d69e6` |
README.md:46:| `ast_a9d80192abe2ebb70b15` | rehearsal-proof | `assets/generated/p05-daily-v1/footage/clip.mp4` | `b51e3a6cb33e5953c78ca6e91d9f89b415d05d7e4e643f6e0f70fc461a74dbf5` |
Traceback (most recent call last):
  File "/private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py", line 30, in <module>
    for i, ln in lines(p):
                 ^^^^^^^^
  File "/private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py", line 23, in lines
    with open(p, encoding="utf-8", errors="replace") as fh:
         ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
FileNotFoundError: [Errno 2] No such file or directory: '06-templates/daily-v1/*.py'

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
/bin/zsh -lc 'ls assets/generated/p05-daily-v1/footage assets/generated/p05-safe-zone-proof/footage 06-templates/video' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
06-templates/video:
daily-v1
product-v1

assets/generated/p05-daily-v1/footage:
clip.mp4

assets/generated/p05-safe-zone-proof/footage:

exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py assets/INDEX.json 97 180' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py assets/generated/p05-safe-zone-proof/manifest.json' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
    97        "bytes": 47765864,
    98        "id": "ast_77e029a8a95cd43e45de",
    99        "job_ids": [],
   100        "kind": "footage-edit",
   101        "licence": "own work (ZS Agent Business)",
   102        "path": "07-outputs/phone-edits/A-take-5.mp4",
   103        "registered_at": "2026-11-20T06:49:48.314Z",
   104        "rights_note": "Edit cut from IMG_0306, IMG_0307, IMG_0308, IMG_0309, IMG_0310, IMG_0311 (own recordings, ZS Agent Business). Captions are burned in from word-level transcription; fonts Inter, Roboto Mono and Cormorant Garamond (OFL). No music, stock or generated media.",
   105        "run_id": null,
   106        "scope": "internal review only; public post needs the approval gate and every person's consent",
   107        "sha256": "fc4b2328160a6815f8e2cc514d0e3cc793a42605fa40da583a411e551d3b8375",
   108        "source": "cut from IMG_0306, IMG_0307, IMG_0308, IMG_0309, IMG_0310, IMG_0311 by ffmpeg and Pillow (phone/edit.py)"
   109      },
   110      {
   111        "ai_generated": false,
   112        "bytes": 569600,
   113        "id": "ast_7e5c44e15011613defda",
   114        "job_ids": [],
   115        "kind": "rehearsal-proof",
   116        "licence": "own work (ZeroSum-Solutions)",
   117        "path": "../../../zs-agent-business/marketing-engine/assets/generated/p05-safe-zone-proof.mp4",
   118        "registered_at": "2026-11-19T22:00:07.393Z",
   119        "rights_note": "Rights: inputs the repo's own internal rehearsal footage (synthetic voice, terminal capture) and the daily-v1 template; source internal build.py run; licence own work. Internal proof only, never posted. No third-party material, no AI-generated media, no person's likeness.",
   120        "run_id": null,
   121        "scope": "P05 safe-zone proof (ZAB-68), internal",
   122        "sha256": "341ed7bef82ccf5ad79c251d03913143d3bcc5c9b7cebda2b628f8c0052d69e6",
   123        "source": "internal:p05 daily-v1 template build (06-templates/video/daily-v1/build.py), rendered from the repo's own rehearsal footage"
   124      },
   125      {
   126        "ai_generated": false,
   127        "bytes": 29549573,
   128        "id": "ast_90227728ba11b4910660",
   129        "job_ids": [],
   130        "kind": "footage-original",
   131        "licence": "own recording (ZS Agent Business)",
   132        "path": "../../../zs-agent-business/marketing-engine/assets/raw/2026-11-17/IMG_0286.MOV",
   133        "registered_at": "2026-11-20T06:49:46.930Z",
   134        "rights_note": "Recorded by Devin on their own phone; the recording is owned by ZS Agent Business. Original kept unchanged. Nov 17 kickoff, 21 s landscape at 120 fps: 'You want to direct our social media campaign?' and 'I'm caught off guard'.",
   135        "run_id": null,
   136        "scope": "internal edit only; public post needs the approval gate and every person's consent",
   137        "sha256": "7596312c8395a72f498e0dc5ca35a7bf8ad4f371517c9fa745b24be4984e0329",
   138        "source": "Devin's iPhone recording, captured 2026-11-17 (IMG_0286.MOV)"
   139      },
   140      {
   141        "ai_generated": false,
   142        "bytes": 82211724,
   143        "id": "ast_9471a7329c6d29c3ad8d",
   144        "job_ids": [],
   145        "kind": "footage-original",
   146        "licence": "own recording (ZS Agent Business)",
   147        "path": "../../../zs-agent-business/marketing-engine/assets/raw/2026-11-17/IMG_0285.MOV",
   148        "registered_at": "2026-11-20T06:49:46.832Z",
   149        "rights_note": "Recorded by Devin on their own phone; the recording is owned by ZS Agent Business. Original kept unchanged. Nov 17 kickoff at the table, 40 s portrait: Devin introduces Meagan and Alex and says the 58-day goal.",
   150        "run_id": null,
   151        "scope": "internal edit only; public post needs the approval gate and every person's consent",
   152        "sha256": "62fa5ac4c88ed153fa0e6f529a98bd95361bd8c2e8a1a1149713443ef8d9483b",
   153        "source": "Devin's iPhone recording, captured 2026-11-17 (IMG_0285.MOV)"
   154      },
   155      {
   156        "ai_generated": false,
   157        "bytes": 3439716,
   158        "id": "ast_a9d80192abe2ebb70b15",
   159        "job_ids": [],
   160        "kind": "rehearsal-proof",
   161        "licence": "own work (ZeroSum-Solutions)",
   162        "path": "../../../zs-agent-business/marketing-engine/assets/generated/p05-daily-v1/footage/clip.mp4",
   163        "registered_at": "2026-11-19T22:00:07.253Z",
   164        "rights_note": "Rights: inputs the repo's own internal rehearsal footage (synthetic voice, terminal capture) and the daily-v1 template; source internal build.py run; licence own work. Internal proof only, never posted. No third-party material, no AI-generated media, no person's likeness.",
   165        "run_id": null,
   166        "scope": "P05 safe-zone proof (ZAB-68), internal",
   167        "sha256": "b51e3a6cb33e5953c78ca6e91d9f89b415d05d7e4e643f6e0f70fc461a74dbf5",
   168        "source": "internal:p05 daily-v1 template build (06-templates/video/daily-v1/build.py), rendered from the repo's own rehearsal footage"
   169      },
   170      {
   171        "ai_generated": false,
   172        "bytes": 73871455,
   173        "id": "ast_ad59885952d0febbe949",
   174        "job_ids": [],
   175        "kind": "footage-edit",
   176        "licence": "own work (ZS Agent Business)",
   177        "path": "07-outputs/phone-edits/B-56-days-left-v3.mp4",
   178        "registered_at": "2026-11-20T06:49:48.848Z",
   179        "rights_note": "Edit cut from IMG_0285, IMG_0286, IMG_0309, IMG_0310, IMG_0311 (own recordings, ZS Agent Business). Captions are burned in from word-level transcription; fonts Inter, Roboto Mono and Cormorant Garamond (OFL). No music, stock or generated media.",
   180        "run_id": null,

 succeeded in 0ms:
     1  {
     2    "template": "daily-v1",
     3    "brand_version": "0.1.0-prename",
     4    "brand_sha256_16": "a5ba46e29020aaa1",
     5    "name_approved": false,
     6    "price_approved": false,
     7    "day": 1,
     8    "duration_s": 6.0,
     9    "footage": null,
    10    "blocks": [
    11      {
    12        "block": "hook-title",
    13        "start": 0,
    14        "dur": 6
    15      },
    16      {
    17        "block": "day-label",
    18        "start": 0,
    19        "dur": 6
    20      },
    21      {
    22        "block": "word-caption",
    23        "start": 0,
    24        "dur": 6
    25      }
    26    ],
    27    "hg7_text_strings_scanned": 6,
    28    "hg7_text_findings": 0,
    29    "label": "no_footage"
    30  }

exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py assets/generated/p05-daily-v1/manifest.json' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
     1  {
     2    "template": "daily-v1",
     3    "brand_version": "0.1.0-prename",
     4    "brand_sha256_16": "a5ba46e29020aaa1",
     5    "name_approved": false,
     6    "price_approved": false,
     7    "day": 1,
     8    "duration_s": 21.0,
     9    "footage": {
    10      "src": "footage/rehearsal.mp4",
    11      "kind": "internal_rehearsal",
    12      "label": "Real `hyperframes check` output, captured from this build and drawn as a terminal by make-rehearsal.py. Not a screen recording of a window. Not a person. Swap: build.py swap-footage <clip>",
    13      "sha256": "b51e3a6cb33e5953c78ca6e91d9f89b415d05d7e4e643f6e0f70fc461a74dbf5"
    14    },
    15    "blocks": [
    16      {
    17        "block": "hook-title",
    18        "start": 0,
    19        "dur": 3.2
    20      },
    21      {
    22        "block": "day-label",
    23        "start": 0,
    24        "dur": 21
    25      },
    26      {
    27        "block": "word-caption",
    28        "start": 3.4,
    29        "dur": 5.2
    30      },
    31      {
    32        "block": "lower-third",
    33        "start": 8.8,
    34        "dur": 3.5
    35      },
    36      {
    37        "block": "name-reveal",
    38        "start": 12.5,
    39        "dur": 4.5
    40      },
    41      {
    42        "block": "end-question",
    43        "start": 17,
    44        "dur": 4
    45      }
    46    ],
    47    "hg7_text_strings_scanned": 17,
    48    "hg7_text_findings": 0,
    49    "label": "internal_rehearsal"
    50  }

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "python3 -B -c 'import ast, json, re, subprocess, types
from pathlib import Path
reader = \"/private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py\"
def masked(path):
    out = subprocess.run([\"python3\", reader, str(path)], capture_output=True, text=True, check=True).stdout
    return \"\\n\".join(re.sub(r\""'^'"\\s*\\d+  \", \"\", line) for line in out.splitlines())
tree = ast.parse(masked(\"08-audit/checks/HG6.py\"))
tree.body = [n for n in tree.body if not (isinstance(n, ast.ImportFrom) and n.module == \"verify\")]
ns = {}
exec(compile(tree, \"<masked-HG6>\", \"exec\"), ns)
root = Path.cwd()
class Ctx:
    def __init__(self): self.root = root
    def path(self, name): return root / name
    def json(self, path, default=None):
        path = Path(path)
        if not path.is_file(): return default
        return json.loads(masked(path))
    def sha(self, path):
        path = Path(path)
        if not path.is_file(): return None
        return subprocess.run([\"shasum\", \"-a\", \"256\", str(path)], capture_output=True, text=True, check=True).stdout.split()[0]
ctx = Ctx()
ns[\"checklib\"] = types.SimpleNamespace(probe=lambda c, p: {\"streams\": [{\"codec_type\": \"video\"}]} if Path(p).suffix.lower() in ns[\"VIDEO\"] else None, video_stream=lambda p: next((s for s in p.get(\"streams\", []) if s.get(\"codec_type\") == \"video\"), {}))
classified = ns[\"generated\"](ctx)
base = ctx.path(\"assets/generated\")
print(\"Existing code-rendered proof directory classified as a generation:\", base in classified)
print(\"That directory has a job record:\", (base / \"job.json\").is_file())
product_manifest = {\"inputs\": [{\"role\": \"hook-footage-16x9\", \"path\": \"hook.mp4\", \"sha256\": \"fixture-digest\"}]}
try:
    ns[\"_source\"](ctx, Path(\"/tmp/product-pack\"), product_manifest)
except ValueError as exc:
    print(\"Product producer hook-input role:\", type(exc).__name__, str(exc))
'" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 566ms:
Existing code-rendered proof directory classified as a generation: True
That directory has a job record: False
Product producer hook-input role: ValueError one hashed source-footage input is required

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "python3 -B -c 'import ast, re, subprocess, types
from pathlib import Path
reader = \"/private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py\"
out = subprocess.run([\"python3\", reader, \"08-audit/checks/HG6.py\"], capture_output=True, text=True, check=True).stdout
source = \"\\n\".join(re.sub(r\""'^'"\\s*\\d+  \", \"\", line) for line in out.splitlines())
tree = ast.parse(source)
tree.body = [n for n in tree.body if not (isinstance(n, ast.ImportFrom) and n.module == \"verify\")]
ns = {}
exec(compile(tree, \"<masked-HG6>\", \"exec\"), ns)
gif = subprocess.run([\"ffmpeg\", \"-nostdin\", \"-v\", \"error\", \"-f\", \"lavfi\", \"-i\", \"testsrc2=s=64x64:r=10:d=0.2\", \"-f\", \"gif\", \"pipe:1\"], capture_output=True, check=True).stdout
pngs = {}
class Png:
    def __init__(self, name): self.name = name; self.data = b\"\"; pngs[name] = self
    def __str__(self): return self.name
    def is_file(self): return bool(self.data)
    def stat(self): return types.SimpleNamespace(st_size=len(self.data))
class MemoryDir:
    def mkdir(self, **kw): pass
    def __truediv__(self, name): return Png(\"/tmp/\" + name)
class Ctx:
    O = Path(\"/tmp/nonexistent-hg6-memory-fixture\")
    def sha(self, src): return \"fixture-digest\"
    def rel(self, src): return Path(src).name
    def sh(self, argv, **kw):
        args = list(argv)
        args[args.index(\"-i\") + 1] = \"pipe:0\"
        dest = pngs[args.pop()]
        args += [\"-f\", \"image2pipe\", \"-c:v\", \"png\", \"pipe:1\"]
        result = subprocess.run(args, input=gif, capture_output=True)
        dest.data = result.stdout
        return types.SimpleNamespace(ok=result.returncode == 0)
ns[\"generated\"] = lambda ctx: []
ns[\"daylib\"] = types.SimpleNamespace(versions=lambda ctx: [])
ns[\"checklib\"] = types.SimpleNamespace(video_stream=lambda p: next((s for s in p.get(\"streams\", []) if s.get(\"codec_type\") == \"video\"), {}), jev_noul=lambda images, questions: {q: 0.01 for q in questions})
probe = {\"format\": {\"format_name\": \"gif\", \"duration\": \"0.200000\"}, \"streams\": [{\"codec_type\": \"video\", \"nb_frames\": \"2\", \"width\": 64, \"height\": 64}]}
part = next(p for p in ns[\"visual_parts\"](Ctx(), MemoryDir(), [(Path(\"/tmp/two-frame.gif\"), probe)]) if \"shipped\" in p[0])
print(\"Two-frame valid GIF with clean image verdicts: shipped visual part passed =\", part[1])
print(\"Failure detail:\", part[2])
'" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 428ms:
Two-frame valid GIF with clean image verdicts: shipped visual part passed = False
Failure detail: 1 files; failures ['two-frame.gif at 0.14s: decode failed', 'two-frame.gif at 0.18s: decode failed']

codex
I verified three scoring defects: internal template proofs are treated as AI generations needing job records, legitimate product hook footage is rejected, and a valid two-frame GIF fails the frame scan. None is listed in the tracked HG6 findings. I’m taking the file’s checksum now.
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
/bin/zsh -lc 'shasum -a 256 08-audit/checks/HG6.py' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
37c35bb019b26e476ee4f3a79d92f0a48bb5c872ec95b8dad1ac199021ce5dd7  08-audit/checks/HG6.py

exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 08-audit/checks/HG6.py 517 552' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 08-audit/checks/HG6.py 624 630' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
   517  def generated(ctx):
   518      base = ctx.path("assets/generated")
   519      candidates = {p.parent for p, pr in media_inventory(ctx, base) if moving_image(p, pr)}
   520      candidates.update(p.parent for p in base.rglob("*") if p.is_file() and p.name in ("job.json", "intent.json", "weekly-cap.json"))
   521      for p in ctx.path("assets").rglob("manifest.json"):
   522          man = ctx.json(p, {}) or {}
   523          if man.get("ai_generated") is True or man.get("higgsfield"):
   524              candidates.add(p.parent)
   525      result = []
   526      for g in sorted(candidates):
   527          clips = generation_videos(ctx, g)
   528          man = ctx.json(g / "manifest.json", {}) or {}
   529          marked = any((g / name).is_file() for name in ("job.json", "intent.json", "weekly-cap.json")) \
   530              or bool(man.get("higgsfield")) or man.get("ai_generated") is True
   531          staged = bool(clips) and not marked
   532          for clip in clips if staged else []:
   533              verified = False
   534              for pack in clip.parents:
   535                  if pack != base and base not in pack.parents:
   536                      break
   537                  try:
   538                      man = ctx.json(pack / "manifest.json", {}) or {}
   539                      if pack == g and (g / "source.json").is_file():
   540                          man = {"inputs": [{"role": "source-footage", "path": clip.name, "sha256": ctx.sha(clip)}]}
   541                      src, doc = _source(ctx, pack, man)
   542                      verified = (doc.get("kind") in ("phone_footage", "phone", "screen_recording")
   543                                and ctx.sha(src) == ctx.sha(clip)
   544                                and not any((src.parent / name).is_file() for name in ("job.json", "intent.json")))
   545                  except (ValueError, OSError, TypeError):
   546                      continue
   547                  if verified:
   548                      break
   549              staged = staged and verified
   550          if not staged:
   551              result.append(g)
   552      return result

 succeeded in 0ms:
   624          duration = float((pr.get("format") or {}).get("duration") or 0)
   625          animated = moving_image(p, pr) or p.suffix.lower() == ".gif" or str(vs.get("nb_frames", "1")) != "1" or duration > 0
   626          if animated and (not _num(duration) or duration <= 0):
   627              bad["shipped"].append(f"{ctx.rel(p)}: no duration for moving image")
   628              continue
   629          times = [duration * (i + .5) / 5 for i in range(5)] if animated else [0]
   630          frames("shipped", p, times, {k: Q[k] for k in ("genperson", "genui")})

exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 08-audit/checks/HG6.py 717 727' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
   717                  if moving_image(src, checklib.probe(LocalProbe(ctx), src)) or entry_jobs:
   718                      if not contained(ctx, src) or not ctx.sha(src) or ctx.sha(src) != e.get("sha256"):
   719                          bad.append(f"{ctx.rel(p)}: video input is missing, outside the engine/assets root or changed")
   720                      elif not entry_jobs:
   721                          try:
   722                              recorded, _ = _source(ctx, p.parent, man)
   723                              if recorded != src.resolve():
   724                                  raise ValueError("video input is not the verified source footage")
   725                              sources.add(recorded)
   726                          except (ValueError, OSError, TypeError):
   727                              bad.append(f"{ctx.rel(p)}: video input has no verified source/job lineage")

codex
- BLOCK [08-audit/checks/HG6.py:519]: Code-rendered internal proofs are classified as AI generations. The existing `assets/generated/p05-safe-zone-proof.mp4` therefore triggers missing-job failures despite containing no AI-generated media. Fix: distinguish verified template renders from AI generations before requiring vendor job records.
- BLOCK [08-audit/checks/HG6.py:722]: Valid `product swap-footage` output uses `hook-footage-*` inputs and `footage.json`; `_source()` requires the cut pipeline’s `source-footage` record, so legitimate recorded hooks fail HG6. Fix: validate the product footage schema and per-aspect hashes when establishing replay sources.
- BLOCK [08-audit/checks/HG6.py:629]: Sampling duration fractions falsely rejects short valid animations: a two-frame, 0.2-second GIF produces no frame at the requested 0.14s and 0.18s seeks, failing the check despite clean content. Fix: sample actual decoded frame timestamps or frame indices.

TOKEN 08-audit/checks/HG6.py@37c35bb019b26e47
VERDICT: FINDINGS
hook: Stop
hook: Stop Completed
tokens used
175,649
- BLOCK [08-audit/checks/HG6.py:519]: Code-rendered internal proofs are classified as AI generations. The existing `assets/generated/p05-safe-zone-proof.mp4` therefore triggers missing-job failures despite containing no AI-generated media. Fix: distinguish verified template renders from AI generations before requiring vendor job records.
- BLOCK [08-audit/checks/HG6.py:722]: Valid `product swap-footage` output uses `hook-footage-*` inputs and `footage.json`; `_source()` requires the cut pipeline’s `source-footage` record, so legitimate recorded hooks fail HG6. Fix: validate the product footage schema and per-aspect hashes when establishing replay sources.
- BLOCK [08-audit/checks/HG6.py:629]: Sampling duration fractions falsely rejects short valid animations: a two-frame, 0.2-second GIF produces no frame at the requested 0.14s and 0.18s seeks, failing the check despite clean content. Fix: sample actual decoded frame timestamps or frame indices.

TOKEN 08-audit/checks/HG6.py@37c35bb019b26e47
VERDICT: FINDINGS
