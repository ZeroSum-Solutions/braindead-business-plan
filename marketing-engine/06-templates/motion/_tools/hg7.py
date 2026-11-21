"""HG7 text gate, shared by `mb` and daily-v1 `build.py`.

One rule: every string that can reach the screen (hook, captions, block variables, labels) goes through
`scan_texts` before a project is written, and the rendered frames go through `ocr_gate` before a cut is
accepted. While `name_approved` is false the withheld names (`name`, `product_name`, `name_candidates`)
may not appear anywhere. While `price_approved` is false no price may appear anywhere. Banned phrases
and patterns from `05-brand/claims.md` apply always. Pure standard library for the text gate; the OCR gate
calls the `tesseract` binary when it is on PATH and says so when it is not.
"""
import json, re, shutil, subprocess, tempfile, unicodedata
from pathlib import Path


def norm(s):
    s = unicodedata.normalize("NFKC", str(s))
    s = re.sub(r"[​-‏⁠﻿­]", "", s)        # zero-width and soft hyphen
    return s


def squash(s):
    return re.sub(r"[^a-z0-9]+", "", norm(s).lower())


def load_policy(brand_path, claims_path=None):
    brand = json.loads(Path(brand_path).read_text())
    claims_path = Path(claims_path) if claims_path else Path(brand_path).parent / "claims.md"
    spec = json.loads(re.search(r"```json\n(.*?)```", claims_path.read_text(), re.S).group(1))
    names = [brand.get("name"), brand.get("product_name")] + list(brand.get("name_candidates") or [])
    names = [n.strip() for n in names if isinstance(n, str) and n.strip()]
    return {
        "name_gate": brand.get("name_approved") is not True,
        "price_gate": brand.get("price_approved") is not True,
        "names": names,
        "phrases": spec["banned_phrases"],
        "patterns": spec["banned_patterns"],
        "price_patterns": spec.get("price_patterns", []),
    }


def scan_text(text, policy, where="text"):
    """Return a list of finding strings for one piece of on-screen text."""
    t = norm(text)
    low = t.lower()
    out = []
    if policy["name_gate"]:
        sq = squash(t)
        for n in policy["names"]:
            word = re.search(rf"(?<![a-z0-9]){re.escape(norm(n).lower())}(?![a-z0-9])", low)
            sq_hit = len(squash(n)) >= 4 and squash(n) in sq
            if word or sq_hit:
                out.append(f"{where}: shows the withheld product name (name_approved is false): {text!r}")
                break
    for ph in policy["phrases"]:
        if re.search(rf"(?<![a-z0-9]){re.escape(ph)}(?![a-z0-9])", low):
            out.append(f"{where}: banned phrase {ph!r}: {text!r}")
    for pat in policy["patterns"]:
        if re.search(pat, t, re.I):
            out.append(f"{where}: banned pattern {pat}: {text!r}")
    if policy["price_gate"]:
        for pat in policy["price_patterns"]:
            if re.search(pat, t, re.I):
                out.append(f"{where}: shows a price (price_approved is false): {text!r}")
                break
    return out


def walk_strings(obj, path=""):
    if isinstance(obj, str):
        yield path or "value", obj
        # a JSON string (the caption block takes cues as one) may hide more text
        s = obj.strip()
        if s[:1] in "[{":
            try:
                yield from walk_strings(json.loads(s), path)
            except ValueError:
                pass
    elif isinstance(obj, dict):
        for k, v in obj.items():
            yield from walk_strings(v, f"{path}.{k}" if path else str(k))
    elif isinstance(obj, (list, tuple)):
        for i, v in enumerate(obj):
            yield from walk_strings(v, f"{path}[{i}]")


def scan_texts(pairs, policy):
    """pairs: iterable of (where, text). Also scans the whole run of text joined, so a name split over cues is caught."""
    pairs = list(pairs)
    out = []
    for where, text in pairs:
        out += scan_text(text, policy, where)
    joined = " ".join(t for _, t in pairs)
    for kind in ("withheld product name", "shows a price"):
        if not any(kind in f for f in out):
            out += [f for f in scan_text(joined, policy, "all on-screen text joined") if kind in f]
    return out


def ocr_available():
    return shutil.which("tesseract") is not None


def ocr_image(path):
    r = subprocess.run(["tesseract", str(path), "-", "--psm", "11"], capture_output=True, text=True)
    return r.stdout


def ocr_gate(video, policy, every_s=1.0, workdir=None, ocr=None):
    """Sample the rendered video, OCR each frame, scan the text. Returns (findings, frames_checked, ocr_name)."""
    ocr = ocr or (ocr_image if ocr_available() else None)
    if ocr is None:
        return ["ocr unavailable: install tesseract; rendered-frame QC did not run"], 0, "none"
    tmp = Path(workdir or tempfile.mkdtemp(prefix="hg7-ocr-"))
    tmp.mkdir(parents=True, exist_ok=True)
    r = subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", str(video), "-vf", f"fps=1/{every_s:g}", str(tmp / "f%04d.png")], capture_output=True, text=True)
    if r.returncode:
        return [f"ocr: ffmpeg failed: {r.stderr[-200:]}"], 0, "none"
    frames = sorted(tmp.glob("f*.png"))
    out = []
    for i, f in enumerate(frames):
        txt = ocr(f)
        out += scan_text(txt, policy, f"frame at {i * every_s:g}s")
    return out, len(frames), "tesseract" if ocr is ocr_image else "custom"
