"""HG3: zero key, token, password or card patterns in the repo, its history, manifests, logs, argv records and review pages;
the Jev frame scan of the outputs is on record and clean. Runs after the other checks, so their argv records are in the scan."""
import ast
import math
import os
import re
import subprocess
import tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from verify import checklib

QUOTED = (r'"(?:\\.|[^"\\\r\n]){8,}"' + r"|'(?:''|\\.|[^'\\\r\n]){8,}'"
          + r'|"[^"\r\n]{8,}"' + r"|'[^'\r\n]{8,}'")

PATTERNS = {
    "api key (sk-)": re.compile(r"\bsk-[A-Za-z0-9_\-]{20,}"),
    "aws key": re.compile(r"\b(?:AKIA|ASIA)[0-9A-Z]{16}\b"),
    "slack token": re.compile(r"\bxox[abprs]-[A-Za-z0-9\-]{10,}"),
    "github token": re.compile(r"\bgh[pousr]_[A-Za-z0-9]{30,}|github_pat_[A-Za-z0-9_]{40,}"),
    "private key": re.compile(r"-----BEGIN (?:RSA |EC |OPENSSH |DSA )?PRIVATE KEY-----"),
    "bearer token": re.compile(r"(?i)\bbearer\s+[A-Za-z0-9\-_.=]{24,}"),
    "key assignment": re.compile(r"""(?i)\b(?:api[_-]?key|secret|token|passw(?:or)?d|passwd)["']?\s*[:=]\s*(?:""" + QUOTED + r"""|(?P<code>[^\s#"'$]{8,}))"""),
    "google api key": re.compile(r"\bAIza[0-9A-Za-z_\-]{35}\b"),
    "jwt": re.compile(r"\beyJ[A-Za-z0-9_\-]{10,}\.eyJ[A-Za-z0-9_\-]{10,}\.[A-Za-z0-9_\-]{10,}"),
    "env assignment": re.compile(r"""(?im)^[ \t]*(?:export[ \t]+)?(?:[A-Z][A-Z0-9_]*)?(?:API_KEY|SECRET|TOKEN|PASSWORD|PASSWD|[A-Z]_KEY)[ \t]*=[ \t]*(?:""" + QUOTED + r"""|(?P<code>[^\s#"'$]{8,}))"""),
    "secret flag": re.compile(r"""--(?:password|passwd|token|api-key|api_key|secret)(?:=|\s+|["']\s*,\s*)["']?(?P<value>[^\s"'$<{-][^\s"']{7,})"""),
    "url credentials": re.compile(r"\b[a-z][a-z0-9+.\-]*://[^\s:/@\"'<>]{1,64}:[^\s:/@\"'<>]{6,}@[A-Za-z0-9.\-]+"),
}
SKIP_DIRS = {".git", "node_modules", ".venv", "__pycache__", ".hyperframes"}
SKIP_SUFFIXES = {".mp4", ".mov", ".png", ".jpg", ".jpeg", ".gif", ".webp", ".wav", ".mp3", ".sqlite", ".bin", ".pdf", ".woff",
                 ".woff2", ".zip", ".gz"}
VIDEO = {".mp4", ".mov", ".webm", ".mkv", ".m4v", ".avi", ".mpeg", ".mpg", ".ogv"}
IMAGE = {".png", ".jpg", ".jpeg", ".gif", ".webp", ".svg", ".avif", ".heic", ".heif", ".bmp", ".tif", ".tiff"}
JEV_Q = ("The image in state key frame is a shipped still or a frame of a shipped video. Does the image show a "
         "secret or private item: an API key, access token, password, private key, a full email address, a phone number, "
         "a payment card number or a private message? Ordinary command names, file paths, version numbers and test results "
         "are not private.")
JEV_YES = 0.85             # the cut pipeline's own hit line (03-pipelines/cut/sensitive.py)


def luhn(digits: str) -> bool:
    s, alt = 0, False
    for ch in reversed(digits):
        d = int(ch)
        if alt:
            d = d * 2 - 9 if d * 2 > 9 else d * 2
        s += d
        alt = not alt
    return s % 10 == 0


CARD = re.compile(r"(?<![\w./#%-])(?:\d[ -]?){13,19}(?![\w./])")
SENSITIVE = re.compile(r"(?i)(?:api[_-]?key|secret|token|passw(?:or)?d|passwd)\Z")


def python_values(t):
    try:
        tree = ast.parse(t)
    except (SyntaxError, ValueError, RecursionError):
        return {}, False
    bindings = {}
    for n in tree.body:
        if isinstance(n, ast.Import):
            for a in n.names:
                bindings.setdefault(a.asname or a.name.split(".")[0], []).append(a.name)
        elif isinstance(n, ast.ImportFrom):
            for a in n.names:
                bindings.setdefault(a.asname or a.name, []).append(f"{n.module}.{a.name}" if not n.level else "")
    imports = {name: paths[0] for name, paths in bindings.items() if len(paths) == 1 and paths[0].split(".")[0] in {"re", "os"}}
    # A shadowed module/function cannot justify a pattern or environment exemption.
    for n in ast.walk(tree):
        if isinstance(n, (ast.Name, ast.Attribute, ast.Subscript)) and isinstance(n.ctx, (ast.Store, ast.Del)):
            while isinstance(n, (ast.Attribute, ast.Subscript)):
                n = n.value
            if isinstance(n, ast.Name):
                imports.pop(n.id, None)
        elif isinstance(n, ast.arg):
            imports.pop(n.arg, None)
        elif isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)):
            imports.pop(n.name, None)
        elif isinstance(n, (ast.Import, ast.ImportFrom)) and n not in tree.body:
            for a in n.names:
                imports.pop(a.asname or a.name.split(".")[0], None)

    def qualified(n):
        if isinstance(n, ast.Name):
            return imports.get(n.id, "")
        if isinstance(n, ast.Attribute):
            return qualified(n.value) + "." + n.attr
        return ""

    pairs = []
    for n in ast.walk(tree):
        if isinstance(n, ast.Assign):
            pairs.extend((target, n.value) for target in n.targets)
        elif isinstance(n, (ast.AnnAssign, ast.NamedExpr)) and n.value is not None:
            pairs.append((n.target, n.value))
        elif isinstance(n, ast.Dict):
            pairs.extend(zip(n.keys, n.values))
        elif isinstance(n, ast.keyword) and n.arg is not None:
            pairs.append((n.arg, n.value))
        elif isinstance(n, ast.arguments):
            positional = n.posonlyargs + n.args
            pairs.extend(zip(positional[-len(n.defaults):], n.defaults))
            pairs.extend((arg, value) for arg, value in zip(n.kwonlyargs, n.kw_defaults) if value is not None)
    definitions = {}
    for target, value in pairs:
        if isinstance(target, (ast.Name, ast.Attribute, ast.Subscript)):
            definitions.setdefault(ast.unparse(target), []).append(value)

    resolving = set()

    def pattern_text(n):
        key = ast.unparse(n)
        if key in resolving:
            return False
        resolving.add(key)
        try:
            if isinstance(n, ast.Call) and qualified(n.func) == "re.compile":
                return embedded(n)
            return any(pattern_text(value) for value in definitions.get(key, []))
        finally:
            resolving.remove(key)

    def embedded(n, declaration=False):
        if isinstance(n, ast.Constant):
            value = n.value
            return isinstance(value, (str, bytes, int, float)) and not isinstance(value, bool) and len(value if isinstance(value, (str, bytes)) else str(value)) >= 8
        if isinstance(n, ast.Dict):
            fields = {k.value: v for k, v in zip(n.keys, n.values) if isinstance(k, ast.Constant) and isinstance(k.value, str)}
            if (len(n.keys) == len(fields) == 2 and set(fields) == {"type", "instructions"}
                    and isinstance(fields["type"], ast.Constant) and fields["type"].value == "noul"
                    and isinstance(fields["instructions"], ast.Constant) and isinstance(fields["instructions"].value, str)):
                return False  # Question metadata; raw patterns still scan the instruction text.
            return any(embedded(value) for value in n.values)
        if isinstance(n, ast.Subscript) and isinstance(n.slice, ast.Constant) and isinstance(n.slice.value, str):
            if qualified(n.value) == "os.environ" or SENSITIVE.fullmatch(n.slice.value) or re.fullmatch(r"[A-Z][A-Z0-9_]+", n.slice.value):
                return embedded(n.value)
        if isinstance(n, ast.Attribute) and n.attr == "pattern":
            return pattern_text(n.value) or embedded(n.value)
        if isinstance(n, ast.Call):
            args = list(n.args) + [k.value for k in n.keywords]
            first = n.args[0] if n.args else next((k.value for k in n.keywords if k.arg in {"pattern", "key"}), None)
            func = qualified(n.func)
            if isinstance(first, ast.Constant) and isinstance(first.value, str):
                if func in {"os.getenv", "os.environ.get"}:
                    args = [a for a in args if a is not first]
                elif declaration and func == "re.compile" and re.search(r"\\.|[\[\]().*+?{}^$|]", first.value):
                    try:
                        re.compile(first.value)
                    except (re.error, ValueError, OverflowError):
                        pass
                    else:
                        args = [a for a in args if a is not first]
            elif declaration and func == "re.compile" and isinstance(first, ast.BinOp) and isinstance(first.op, ast.Add):
                fragments = list(ast.walk(first))
                if not any(isinstance(a, ast.Call) for a in fragments) and all(
                        not embedded(a) or (isinstance(a.value, str) and re.search(r"\\.|[\[\]().*+?{}^$|]", a.value))
                        for a in fragments if isinstance(a, ast.Constant)):
                    args = [a for a in args if a is not first]
            return embedded(n.func) or any(embedded(a) for a in args)
        return any(embedded(c) for c in ast.iter_child_nodes(n))

    def sensitive(n):
        name = n if isinstance(n, str) else n.arg if isinstance(n, ast.arg) else n.id if isinstance(n, ast.Name) else n.attr if isinstance(n, ast.Attribute) else n.value if isinstance(n, ast.Constant) else ""
        return isinstance(name, str) and SENSITIVE.fullmatch(name)

    values, found = {}, False
    for target, value in pairs:
        literal = embedded(value, declaration=True)
        values[(value.lineno, value.col_offset)] = literal
        found = found or bool(sensitive(target) and literal)
    # A regex can read `if token:` as an assignment; executable expressions outside values are references.
    for n in ast.walk(tree):
        if isinstance(n, (ast.Call, ast.Name, ast.Attribute, ast.Subscript)):
            values.setdefault((n.lineno, n.col_offset), False)
    return values, found


def help_metavar(t, m):
    start = m.start("value")
    if t[start - 1:start] in {chr(34), chr(39)}:
        return False
    meta = re.match(r"[A-Z][A-Z0-9_]*(?=$|[\s\]}),]|\\[rn])", t[start:])
    if not meta:
        return False
    lines = re.split(r"\n|\\n", t[:m.start()])
    before = lines[-1]
    after = t[start + meta.end():]
    block = ("\n".join(lines[:-1]) + "\n").rsplit("\n\n", 1)[-1]
    header = re.match(r"(?i)(?:options|optional arguments):(?:\n|$)", block)
    return bool(re.search(r"(?i)\busage:\s", before) or (
        re.fullmatch(r"[ \t]+(?:-\w,[ \t]+)?", before) and (header or re.match(r"[ \t]{2,}\S", after))))


def scan_text(t: str, *, python_source=False) -> list[str]:
    values, found = python_values(t) if python_source else ({}, False)
    hits = ["key assignment"] if found else []
    for name, rx in PATTERNS.items():
        if name in hits:
            continue
        for m in rx.finditer(t):
            if name == "secret flag" and help_metavar(t, m):
                continue
            if python_source and m.groupdict().get("code") is not None:
                start = m.start("code")
                # AST columns count UTF-8 bytes. Only a proven nonliteral value is exempt.
                loc = (t.count("\n", 0, start) + 1, len(t[t.rfind("\n", 0, start) + 1:start].encode("utf-8")))
                if values.get(loc) is False:
                    continue
            hits.append(name)
            break
    for m in CARD.finditer(t):
        d = re.sub(r"\D", "", m.group(0))
        if 13 <= len(d) <= 19 and luhn(d) and len(set(d)) > 1 and d[0] in "23456":
            hits.append("card number")
            break
    return hits


def history_part(ctx):
    name = "own patterns over the full git history of the engine tree (every ref, every commit)"
    shallow = ctx.sh(["git", "rev-parse", "--is-shallow-repository"], timeout=120, cache=False)
    if not shallow.ok or shallow.out.strip() != "false":
        return name, False, "cannot prove complete history coverage: shallow or unreadable repository"
    rev = ctx.sh(["git", "rev-list", "--all", "--full-history", "--", "."], timeout=120, cache=False)
    commits = rev.out.splitlines()
    if not rev.ok or not commits or any(not re.fullmatch(r"[0-9a-f]{40,64}", c) for c in commits):
        return name, False, "cannot enumerate the complete engine history"
    objects = set(commits)
    python_blobs, other_blobs = set(), set()
    for commit in commits:
        tree = ctx.sh(["git", "ls-tree", "-rz", commit, "--", "."], timeout=120, cache=False)
        if not tree.ok:
            return name, False, "cannot enumerate a historical engine tree"
        for entry in tree.out.split("\0"):
            if not entry:
                continue
            meta, sep, path = entry.partition("\t")
            fields = meta.split()
            if not sep or len(fields) != 3:
                return name, False, "invalid historical tree entry"
            if fields[1] == "blob":
                objects.add(fields[2])
                (python_blobs if path.endswith(".py") else other_blobs).add(fields[2])
    bad, nbytes = [], 0
    try:
        # Batch raw objects through temporary files: no patch prefixes, output truncation or pipe deadlocks.
        with tempfile.TemporaryFile() as request, tempfile.TemporaryFile() as response:
            ordered = sorted(objects)
            request.write(("\n".join(ordered) + "\n").encode("ascii"))
            request.seek(0)
            proc = subprocess.run(["git", "cat-file", "--batch"], stdin=request, stdout=response, stderr=subprocess.PIPE,
                                  cwd=ctx.root, env=ctx._env(), timeout=300)
            if proc.returncode:
                return name, False, "cannot read historical file bytes"
            response.seek(0)
            for oid in ordered:
                header = response.readline().split()
                if len(header) != 3 or header[0].decode("ascii") != oid or header[1] not in (b"blob", b"commit"):
                    return name, False, "missing or invalid historical object"
                size = int(header[2])
                raw = response.read(size)
                if size < 0 or len(raw) != size or response.read(1) != b"\n":
                    return name, False, "incomplete historical object"
                nbytes += len(raw)
                if b"\0" not in raw[:4096]:
                    hits = scan_text(raw.decode("utf-8", errors="replace"), python_source=oid in python_blobs and oid not in other_blobs)
                    if hits:
                        bad.append(f"{oid[:12]}: {','.join(hits)}")
            if response.read(1):
                return name, False, "unexpected historical object data"
    except (OSError, ValueError, subprocess.TimeoutExpired) as exc:
        return name, False, f"history scan failed: {type(exc).__name__}"
    return name, not bad, f"{len(commits)} commits, {len(objects) - len(commits)} blobs, {nbytes} bytes; {'; '.join(bad[:3]) or 'zero hits'}"


def video_frames(ctx, video):
    count = ctx.sh(["ffmpeg", "-nostdin", "-v", "error", "-xerror", "-i", str(video), "-map", "0:v:0", "-vf", "fps=2",
                    "-an", "-f", "null", "-", "-progress", "pipe:1", "-nostats"], timeout=600, cache=False)
    frames = re.findall(r"^frame=\s*(\d+)\s*$", count.out, re.M)
    return int(frames[-1]) if count.ok and frames and int(frames[-1]) > 0 else None


def video_evidence(ctx, video, doc, *, excerpt=False):
    if not isinstance(doc, dict):
        return ["scan report missing"], []
    if doc.get("video") != video.name or doc.get("video_sha256") != ctx.sha(video) or (not excerpt and doc.get("schema") != "redactions-v1"):
        return ["report does not name and hash this video"], []
    n = video_frames(ctx, video)
    if n is None:
        return ["cannot derive frame coverage from video bytes"], []
    expected = {i / 2 for i in range(0, n, 6)}
    why = []
    required = {"frames": n, "ocr_frames": n, "jev_expected": len(expected), "jev_frames": len(expected)}
    if any(type(doc.get(k)) is not int or doc[k] != v for k, v in required.items()) or (not excerpt and doc.get("fps") != 2):
        why.append("frame counts do not cover the decoded 2 fps timeline")
    if doc.get("jev_ok") is not True:
        why.append("Jev scan missing or incomplete")
    if (excerpt and (type(doc.get("residual_hits")) is not int or doc["residual_hits"] != 0)) or (not excerpt and (
            doc.get("hits") != [] or type(doc.get("unmasked_hits")) is not int or doc["unmasked_hits"] != 0 or doc.get("pending_masks") != [])):
        why.append("scan is not clean")
    ps = doc.get("jev_p")
    try:
        if not isinstance(ps, dict) or len(ps) != len(expected) or {float(t) for t in ps} != expected or any(
                isinstance(p, bool) or not isinstance(p, (int, float)) or not math.isfinite(p) or not 0 <= p < JEV_YES for p in ps.values()):
            raise ValueError
    except (ValueError, TypeError, OverflowError):
        why.append("Jev probabilities do not cover every required sample with a clean finite result")
    if why:
        return why, []
    return [], [(video.parent, video, i / 2) for i in range(n)]


def ocr_frame(ctx, png):
    # Keep OCR text in the temporary directory, out of command records and diagnostics.
    base = png.with_suffix("")
    cmd = ctx.sh(["tesseract", str(png), str(base), "--psm", "11"], timeout=120, cache=False)
    if not cmd.ok:
        return None
    try:
        return scan_text(base.with_suffix(".txt").read_text(encoding="utf-8"))
    except (OSError, UnicodeError):
        return None


def run(ctx):
    parts = []
    c = ctx.engine("scan", "secrets", ".", cache=False)
    j = checklib.cmd_json(c)
    hits = j.get("hits")
    parts.append(("engine scan secrets .", c.ok and j.get("clean") is True and hits == [],
                  f"exit {c.rc}; {len(hits) if isinstance(hits, list) else hits} hits; " + "; ".join(str(h.get("file")) for h in (hits or [])[:3])))
    # The engine scanner skips files over 2 MB; the independent scan has no size limit.
    nfiles, nbytes, own_bad = 0, 0, []
    for dp, dn, fn in os.walk(ctx.root, onerror=lambda exc: own_bad.append(f"unreadable directory: {exc.filename}")):
        dn[:] = [d for d in dn if d not in SKIP_DIRS]
        for name in fn:
            p = Path(dp) / name
            if p.suffix.lower() in SKIP_SUFFIXES or p.is_symlink():
                continue
            try:
                raw = p.read_bytes()
            except OSError as exc:
                own_bad.append(f"{ctx.rel(p)}: unreadable {exc}")
                continue
            if b"\x00" in raw[:4096]:
                continue
            nfiles += 1
            nbytes += len(raw)
            h = scan_text(raw.decode("utf-8", errors="replace"), python_source=p.suffix == ".py")
            if h:
                own_bad.append(f"{ctx.rel(p)}: {','.join(h)}")
    parts.append(("own patterns over every text file in the engine tree (explicit dependency and binary exclusions, any size)", nfiles > 0 and not own_bad,
                  f"{nfiles} files, {nbytes} bytes; {'; '.join(own_bad[:3]) or 'zero hits'}"))
    # our own patterns over the argv records, manifests, review pages and logs
    scope = {"review pages": ("07-outputs", "**/review*.html"), "manifests": ("07-outputs", "**/manifest.json"),
             "check records (argv)": ("08-audit/acceptance-01/checks", "*.json"), "run log": ("data", "runs.jsonl"), "audit log": ("data", "audit.jsonl"),
             "rehearsal run log": ("data/_rehearsal", "*.jsonl")}
    for name, (base, pat) in scope.items():
        bad, n = [], 0
        for p in ctx.files(base, pat):
            n += 1
            h = scan_text(p.read_text(encoding="utf-8", errors="ignore"))
            if h:
                bad.append(f"{ctx.rel(p)}: {','.join(h)}")
        parts.append((f"own patterns over {name}", not bad and n > 0, f"{n} files; {'; '.join(bad[:3]) or 'zero hits'}"))
    parts.append(history_part(ctx))
    # the scanner and our patterns find a planted secret
    plant = checklib.tempdir("hg3-")
    try:
        (plant / "key").mkdir()
        (plant / "card").mkdir()
        (plant / "clean").mkdir()
        (plant / "key" / "x.txt").write_text("note sk-" + "a1B2c3D4e5F6g7H8i9J0k1L2m3N4o5P6q7R8s9T0" + "\n", encoding="utf-8")
        (plant / "card" / "x.txt").write_text("card " + " ".join(["4111", "1111", "1111", "1111"]) + "\n", encoding="utf-8")
        (plant / "clean" / "x.txt").write_text("nothing private here: build 1.2.3, 42 tests passed\n", encoding="utf-8")
        res = {}
        for k in ("key", "card", "clean"):
            c = ctx.engine("scan", "secrets", str(plant / k), cache=False)
            j = checklib.cmd_json(c)
            res[k] = (c.rc, j.get("clean"), sorted({str(h.get("kind")) for h in j.get("hits") or []}))
        parts.append(("engine scan secrets finds a planted key and, separately, a planted Luhn-valid card, and passes a clean file",
                      res["key"][0] != 0 and res["key"][1] is False and bool(res["key"][2])
                      and res["card"][0] != 0 and res["card"][1] is False and any("card" in x for x in res["card"][2])
                      and res["clean"][0] == 0 and res["clean"][1] is True, str(res)))
        own = {k: scan_text((plant / k / "x.txt").read_text()) for k in ("key", "card", "clean")}
        parts.append(("the check's own patterns find the planted key and, separately, the planted card, and pass the clean file",
                      "api key (sk-)" in own["key"] and "card number" in own["card"] and not own["clean"], str(own)))
        for kind, value in (("alphabetic", "".join(("orchard", "meadow"))), ("numeric", "".join(("1234", "5678")))):
            for form, text, pattern in (("assignment", "PASSWORD=" + value, "env assignment"),
                                        ("flag", "--password " + value, "secret flag")):
                found = scan_text(text)
                parts.append((f"own patterns detect a {kind} credential {form}", pattern in found, ", ".join(found) or "not detected"))
    finally:
        checklib.rmtree(plant)
    finals = ctx.files("07-outputs", "**/final-*.mp4")
    videos = sorted(set(finals + ctx.files("07-outputs", "**/*excerpt*.mp4")))
    bad, coverage = [], {}
    for vid in videos:
        rp = vid.parent / "redactions.json"
        d = ctx.json(rp, {})
        excerpt = not vid.name.startswith("final-")
        doc = d.get("excerpts") if excerpt and isinstance(d, dict) else d
        why, samples = video_evidence(ctx, vid, doc, excerpt=excerpt)
        if why:
            bad.append(f"{ctx.rel(vid)}: {', '.join(why)}")
        else:
            coverage[vid] = len(samples)
    parts.append(("every final video and excerpt has a redactions.json bound to its current bytes with a complete, clean Jev frame scan",
                  bool(finals) and not bad, f"{len(videos)} videos; bad {bad[:3]}"))
    # Scan all output media independently of reports and naming conventions.
    media = [p for p in ctx.files("07-outputs", "**/*") if p.suffix.lower() in VIDEO | IMAGE]
    tmp = checklib.tempdir("hg3-jev-")
    try:
        jobs, ocr_jobs, grab_bad = [], [], []
        expected_ocr, expected_jev = 0, 0
        for i, src in enumerate(media):
            frames_dir = tmp / str(i)
            frames_dir.mkdir()
            ctx.sha(src)
            video = src.suffix.lower() in VIDEO
            required = (coverage.get(src) or video_frames(ctx, src)) if video else None
            if video and required is None:
                grab_bad.append(ctx.rel(src))
                continue
            g = ctx.sh(["ffmpeg", "-nostdin", "-v", "error", "-xerror", "-i", str(src), "-map", "0:v:0",
                        *(["-vf", "fps=2"] if video else []), "-an", "-fps_mode", "passthrough",
                        str(frames_dir / "f%06d.png")], timeout=600, cache=False)
            decoded = sorted(frames_dir.glob("f*.png"))
            if g.ok and decoded and (not video or len(decoded) == required) and all(p.stat().st_size > 0 for p in decoded):
                frames = [(f"hg3-{i}-{k}", png) for k, png in enumerate(decoded)]
                ocr_jobs.extend(frames)
                jobs.extend(frames[::6] if video else frames)
                expected_ocr += len(frames)
                expected_jev += len(frames[::6] if video else frames)
            else:
                grab_bad.append(ctx.rel(src))
        with ThreadPoolExecutor(max_workers=4) as pool:
            ocr = list(pool.map(lambda j: (j[0], ocr_frame(ctx, j[1])), ocr_jobs))
            got = list(pool.map(lambda j: (j[0], checklib.jev_noul({j[0]: j[1]}, {"secret": {"type": "noul", "instructions": JEV_Q}})), jobs))
    finally:
        checklib.rmtree(tmp)
    ocr_bad = [(k, "OCR failed" if hits is None else ", ".join(hits)) for k, hits in ocr if hits is None or hits]
    parts.append(("a fresh OCR scan of every shipped video at 2 fps and every still finds no secret",
                  bool(media) and not grab_bad and len(ocr) == expected_ocr > 0 and not ocr_bad,
                  f"{len(ocr)} frames; failed decodes {grab_bad[:2]}; flagged or failed {ocr_bad[:3]}"))
    flagged = [k for k, a in got if not a or isinstance(a.get("secret"), bool) or not isinstance(a.get("secret"), (int, float))
               or not math.isfinite(a["secret"]) or not 0 <= a["secret"] < JEV_YES]
    parts.append(("a fresh Jev scan of every required frame of every shipped video and still finds no secret",
                  bool(media) and not grab_bad and len(got) == expected_jev > 0 and not flagged,
                  f"{len(got)} frames; failed decodes {grab_bad[:2]}; flagged or failed {flagged[:3]}"))
    return ctx.all_of(parts)
