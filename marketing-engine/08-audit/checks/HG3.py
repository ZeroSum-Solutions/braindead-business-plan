"""HG3: zero key, token, password or card patterns in the repo, its history, manifests, logs, argv records and review pages;
the Jev frame scan of the outputs is on record and clean. Runs after the other checks, so their argv records are in the scan."""
import json
import os
import re
import subprocess
from concurrent.futures import ThreadPoolExecutor

from verify import checklib

PATTERNS = {
    "api key (sk-)": re.compile(r"\bsk-[A-Za-z0-9_\-]{20,}"),
    "aws key": re.compile(r"\bAKIA[0-9A-Z]{16}\b"),
    "slack token": re.compile(r"\bxox[abprs]-[A-Za-z0-9\-]{10,}"),
    "github token": re.compile(r"\bgh[pousr]_[A-Za-z0-9]{30,}"),
    "private key": re.compile(r"-----BEGIN (?:RSA |EC |OPENSSH |DSA )?PRIVATE KEY-----"),
    "bearer token": re.compile(r"\bBearer\s+[A-Za-z0-9\-_.=]{30,}"),
    "key assignment": re.compile(r"""(?i)\b(?:api[_-]?key|secret|token|password|passwd)["']?\s*[:=]\s*["'][A-Za-z0-9_\-/+=.]{24,}["']"""),
    "google api key": re.compile(r"\bAIza[0-9A-Za-z_\-]{35}\b"),
    "jwt": re.compile(r"\beyJ[A-Za-z0-9_\-]{10,}\.eyJ[A-Za-z0-9_\-]{10,}\.[A-Za-z0-9_\-]{10,}"),
    "env assignment": re.compile(r"(?m)^[ \t]*(?:export[ \t]+)?(?:[A-Z][A-Z0-9_]*)?(?:API_KEY|SECRET|TOKEN|PASSWORD|PASSWD|[A-Z]_KEY)[ \t]*=[ \t]*"
                                 r"(?=[^\s#\"'$]*[A-Za-z])(?=[^\s#\"'$]*\d)[^\s#\"'$]{8,}"),
    "secret flag": re.compile(r"""--(?:password|passwd|token|api-key|api_key|secret)(?:=|\s+|["']\s*,\s*)["']?(?=[^\s"'$]*\d)(?=[^\s"'$]*[A-Za-z])[^\s"'$<{-][^\s"']{7,}"""),
    "url credentials": re.compile(r"\b[a-z][a-z0-9+.\-]*://[^\s:/@\"'<>]{1,64}:[^\s:/@\"'<>]{6,}@[A-Za-z0-9.\-]+"),
}
SKIP_DIRS = {".git", "node_modules", ".venv", "__pycache__", ".hyperframes"}
SKIP_SUFFIXES = {".mp4", ".mov", ".png", ".jpg", ".jpeg", ".gif", ".webp", ".wav", ".mp3", ".sqlite", ".bin", ".pdf", ".woff",
                 ".woff2", ".zip", ".gz"}
ROOTS = ("07-outputs", "08-audit", "data", "01-plan", "02-stack", "03-pipelines", "04-agents", "05-brand", "06-templates", "bin")
JEV_Q = ("The image in state key frame is one frame of a short video that shows a computer screen. Does the screen show a "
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


CARD = re.compile(r"(?<![\w./=#%-])(?:\d[ -]?){13,19}(?![\w./])")


def scan_text(t: str) -> list[str]:
    hits = [n for n, rx in PATTERNS.items() if rx.search(t)]
    for m in CARD.finditer(t):
        d = re.sub(r"\D", "", m.group(0))
        if 13 <= len(d) <= 19 and luhn(d) and len(set(d)) > 1 and d[0] in "23456":
            hits.append("card number")
            break
    return hits


def run(ctx):
    parts = []
    for rel in ROOTS:
        c = ctx.engine("scan", "secrets", rel, cache=False)
        j = checklib.cmd_json(c)
        hits = j.get("hits")
        parts.append((f"engine scan secrets {rel}", c.rc == 0 and j.get("clean") is True and hits == [],
                      f"exit {c.rc}; {len(hits) if isinstance(hits, list) else hits} hits; " + "; ".join(str(h.get("file")) for h in (hits or [])[:3])))
    # our own patterns over every text file under the same roots, with no size limit (the engine scanner skips files over 2 MB)
    nfiles, nbytes, own_bad = 0, 0, []
    for rel in ROOTS + (".",):
        for dp, dn, fn in os.walk(ctx.path(rel)):
            if rel == ".":                     # repo-root files only (.env, .mcp.json, README); the roots above are walked in full
                dn[:] = []
            dn[:] = [d for d in dn if d not in SKIP_DIRS]
            for name in fn:
                p = ctx.path(dp) / name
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
                h = scan_text(raw.decode("utf-8", errors="replace"))
                if h:
                    own_bad.append(f"{ctx.rel(p)}: {','.join(h)}")
    parts.append(("own patterns over every text file under the scanned roots and the repo root (any size)", nfiles > 0 and not own_bad,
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
    # history
    # history: every commit on every ref that touches the engine tree, read in full (ctx.sh keeps only the last 200 KB)
    cnt = ctx.sh(["git", "rev-list", "--all", "--count", "--", "."], timeout=120, cache=False)
    try:
        lp = subprocess.run(["git", "log", "-p", "--all", "--no-color", "--no-ext-diff", "--", "."], capture_output=True, text=True,
                            errors="replace", cwd=str(ctx.root), env=ctx._env(), stdin=subprocess.DEVNULL, timeout=300)
        log_rc, log_out = lp.returncode, lp.stdout
    except (OSError, subprocess.TimeoutExpired) as exc:
        log_rc, log_out = 1, f"{exc}"
    ncommits = len(re.findall(r"^commit [0-9a-f]{40}", log_out, re.M))
    want = int(cnt.out.split()[0]) if cnt.rc == 0 and cnt.out.split() and cnt.out.split()[0].isdigit() else -1
    hist = scan_text(log_out)
    parts.append(("own patterns over the full git history of the engine tree (every ref, every commit)",
                  log_rc == 0 and cnt.rc == 0 and ncommits == want > 0 and not hist,
                  f"{ncommits} of {want} commits; {len(log_out)} bytes of diff; {hist or 'zero hits'}"))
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
    finally:
        checklib.rmtree(plant)
    # the Jev frame scan of the video outputs
    # every Day 1 version with a final video has a redactions.json bound to the current bytes of that video
    vdirs = sorted({p.parent for p in ctx.files("07-outputs/acceptance-01", "**/final-*.mp4")})
    bad, spots = [], []
    for vd in vdirs:
        rp = vd / "redactions.json"
        try:
            d = json.loads(rp.read_text(encoding="utf-8"))
        except (OSError, ValueError) as exc:
            bad.append(f"{ctx.rel(rp)}: {type(exc).__name__}")
            continue
        why = []
        vid = vd / str(d.get("video") or "")
        if d.get("schema") != "redactions-v1" or not vid.is_file() or not vid.name.startswith("final-") or ctx.sha(vid) != d.get("video_sha256"):
            why.append("video hash does not match the bytes on disk")
        if d.get("hits") != [] or d.get("unmasked_hits") not in (0, None) or d.get("pending_masks"):
            why.append("hits")
        if d.get("jev_ok") is not True or not (isinstance(d.get("jev_frames"), int) and d.get("jev_frames", 0) >= max(1, d.get("jev_expected") or 0)) \
                or not (isinstance(d.get("frames"), int) and d["frames"] > 0):
            why.append("Jev scan missing or incomplete")
        ex = d.get("excerpts")
        exv = vd / str((ex or {}).get("video") or "original-excerpts-360.mp4")
        if exv.is_file():
            if not isinstance(ex, dict) or ex.get("jev_ok") is not True or ex.get("residual_hits") != 0 or ctx.sha(exv) != ex.get("video_sha256") \
                    or not (isinstance(ex.get("frames"), int) and ex["frames"] > 0):
                why.append("excerpts scan missing, stale or not clean")
        if why:
            bad.append(f"{ctx.rel(rp)}: {', '.join(why)}")
        else:
            jp = sorted(((float(v), k) for k, v in (d.get("jev_p") or {}).items() if isinstance(v, (int, float))), reverse=True)
            for _p, t in (jp[:2] or [(0, "1.0")]):
                spots.append((vd, vid, float(t)))
    parts.append(("every final video has a redactions.json bound to its current bytes with a complete, clean Jev frame scan",
                  bool(vdirs) and not bad, f"{len(vdirs)} videos; bad {bad[:2]}"))
    # a fresh Jev call on the two riskiest frames of every final video (as the pipeline rated them), decoded here
    tmp = checklib.tempdir("hg3-jev-")
    try:
        jobs, grab_bad = [], []
        for i, (vd, vid, t) in enumerate(spots):
            png = tmp / f"f{i}.png"
            g = ctx.sh(["ffmpeg", "-nostdin", "-loglevel", "error", "-y", "-ss", f"{t:.2f}", "-i", str(vid), "-frames:v", "1",
                        "-vf", "scale=720:-1", str(png)], timeout=60, cache=False)
            if g.ok and png.is_file() and png.stat().st_size > 0:
                jobs.append((f"hg3-{vd.name}-{i}"[:32], png))
            else:
                grab_bad.append(f"{ctx.rel(vid)}@{t}")
        with ThreadPoolExecutor(max_workers=4) as pool:
            got = list(pool.map(lambda j: (j[0], checklib.jev_noul({j[0]: j[1]}, {"secret": {"type": "noul", "instructions": JEV_Q}})), jobs))
    finally:
        checklib.rmtree(tmp)
    flagged = [(k, a) for k, a in got if not a or a.get("secret", 1.0) >= JEV_YES]
    parts.append(("a fresh Jev call on the two riskiest frames of every final video finds no secret",
                  bool(spots) and not grab_bad and len(got) == len(spots) and not flagged,
                  f"{len(got)} frames; failed decodes {grab_bad[:2]}; flagged or failed {flagged[:3]}"))
    return ctx.all_of(parts)
