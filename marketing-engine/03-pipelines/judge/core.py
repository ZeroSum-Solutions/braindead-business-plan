"""Judge panel core (SPEC 6.3, rubric I1 and I2): scale, blind packs, sealed key, locked ballots, pass rule.

Design in one paragraph. A *pack* is a folder. `judges/<judge>/` holds exactly what that judge may see:
the brief, the items under random labels (a different random order per judge), no model, prompt or QC
names. `sealed/key.enc` holds the label-to-role key, encrypted with a secret kept outside the pack
(`08-audit/judge-runs/.escrow/`, git-ignored). A judge's ballot is validated and *locked* into a hash
chain (`ledger.jsonl`). The key opens only when every expected judge has a locked ballot. The pass check
re-derives everything from bytes: ballot hashes, the pack hash each ballot was given, the candidate hash.

Standard library only.
"""
from __future__ import annotations

import base64
import contextlib
import fcntl
import hashlib
import hmac
import json
import os
import random
import re
import secrets
import shutil
import subprocess
from dataclasses import dataclass
from pathlib import Path
from typing import Any

from _lib import paths
from _lib.atomic import atomic_write_bytes, atomic_write_json, atomic_write_text
from _lib.hashing import canonical_json, sha256_bytes, sha256_file, sha256_json

# ---- the scale (SPEC 6.3) --------------------------------------------------------------------------
DIMENSIONS: tuple[str, ...] = ("opening_clarity", "truthful_proof", "visual_continuity",
                               "phone_readability", "pacing_structure", "voice")
DIMENSION_LABELS = {
    "opening_clarity": "Opening clarity",
    "truthful_proof": "Truthful proof",
    "visual_continuity": "Visual continuity",
    "phone_readability": "Phone readability",
    "pacing_structure": "Pacing and structure",
    "voice": "Founder or editorial voice",
}
SCALE = {
    1: "broken or misleading: a viewer would stop, or be misled",
    2: "generic: it reads like stock output, with several specific defects",
    3: "understandable, with one specific defect you can name",
    4: "release-ready, with a minor note you can name",
    5: "release-ready and names a moment worth keeping: you can point to one frame, line or beat "
       "that you would use as a reference",
}
PASS_RULE = {
    "judge_mean_min": 4.4,
    "dimension_min": 4,
    "min_families": 3,
    "forced_choice": "candidate ranks first and has a strictly higher mean than the matched comparison "
                     "and every slop control; a tie or a missing score fails",
    "cites": "a position (timestamp, line or frame) per dimension and one observation from the last third",
}
MODALITIES = ("text", "frames", "video")
SLOP_COUNT = 3
ANCHOR_COUNT = 3

ROLES_PACK = ("candidate", "comparison", "slop-1", "slop-2", "slop-3")
ROLES_CALIBRATION = ("anchor-1", "anchor-2", "anchor-3", "slop-1", "slop-2", "slop-3")
LABELS = "ABCDEFGHJKLMN"       # no I: avoids confusion with 1 and l


class JudgeError(RuntimeError):
    """A pack, ballot or key operation was refused."""


class KeySealed(JudgeError):
    """The key was asked for before every expected verdict was locked."""


# ---- paths ----------------------------------------------------------------------------------------
def root() -> Path:
    return paths.engine_root()


def judges_dir() -> Path:
    return root() / "04-agents" / "judges"


def runs_dir() -> Path:
    return root() / "08-audit" / "judge-runs"


def escrow_dir() -> Path:
    return runs_dir() / ".escrow"


def blind_dir() -> Path:
    return root() / "08-audit" / "acceptance-01" / "blind"


def rel(path: str | Path) -> str:
    return paths.rel_to_root(path)


# ---- blind-pack lint ------------------------------------------------------------------------------
# Hard terms: a vendor, a model, or one of our own pipeline file names. Case-insensitive. A judge that
# sees one of these could guess which family or which build made an item.
_VENDOR_TERMS = (
    r"claude", r"anthropic", r"opus(?:[-\s]?\d(?:\.\d+)?)?", r"sonnet(?:[-\s]?\d(?:\.\d+)?)?", r"haiku(?:[-\s]?\d(?:\.\d+)?)?",
    r"fable(?:[-\s]?\d(?:\.\d+)?)?",
    r"openai", r"chat\s?gpt", r"gpt[-\s]image(?:[-\s]\d+)*", r"gpt[-\s]?\d(?:\.\d+)?(?:[-\s]?(?:sol|luna|terra|astra))?", r"gpt", r"codex",
    r"gemini[-\s]?\d*(?:\.\d+)?", r"antigravity", r"grok(?:[-\s]?\d(?:\.\d+)?)?", r"xai", r"deepseek", r"kimi",
    r"moonshot", r"mistral", r"llama", r"midjourney", r"dall[-\s]?e", r"stable\s+diffusion",
    r"higgsfield", r"seedance", r"kling", r"nano[-\s]?banana", r"seed[-\s]?audio",
    r"hyperframes", r"whisper", r"typesafe", r"jev", r"perplexity",
)
_META_TERMS = (
    r"\bqc\.json\b", r"\bmanifest\.json\b", r"\bjudge\.json\b", r"\bedl\.json\b", r"\bcritique\.json\b",
    r"\bcut-sheet\b",
    r"internal_rehearsal", r"ai_generated", r"\bslop[-\s]control", r"\bcalibration\s+(?:anchor|run|pack)",
    r"\bcomparison\s+cut\b", r"\bblind\s+pack\b", r"\bprompt[-_ ]version", r"\brun_[0-9a-f]{6,}",
    r"\b[a-z][a-z-]*-v\d+\.\d+\.\d+\b",         # a versioned prompt or role id such as scriptwriter-v1.0.0
    r"\bgenerated\s+(?:by|with|using)\b", r"\bas an ai\b", r"\blanguage model\b",
)
_LINT_RE = re.compile(r"\b(?:" + "|".join(_VENDOR_TERMS) + r")\b|" + "|".join(_META_TERMS), re.I)
# Ambiguous bare words (a model name that is also a word) are caught only in model-name shape.
_MODEL_SHAPE = re.compile(r"\b(?:sol|carbon|argon|neon|astra|terra|luna|flash)\b(?=[\s-]*(?:\d|high|xhigh|low|medium)\b)", re.I)
# Attribution metadata (review P10 WARN): a field such as `model: Sol` or `prompt: scriptwriter`, or a phrase such
# as `made with Carbon`, names the maker even when the bare word is ambiguous. Matched structurally by field and
# by phrase; the whole field line is replaced, because its value is the leak.
_ATTR_KEYS = (r"model|llm|engine|prompt|system[ _-]?prompt|generator|made[ _-]?with|created[ _-]?with|"
              r"generated[ _-]?(?:by|with)|written[ _-]?(?:by|with)|powered[ _-]?by|vendor|provider")
_ATTRIBUTION = re.compile(
    r"(?im)(?:^|[{,;])[ \t>*_#-]*[\"']?(?:" + _ATTR_KEYS + r")[\"']?\*{0,2}[ \t]*[:=][ \t]*\S[^\n]*"
    r"|\b(?:made|built|written|drafted|generated|created|produced|rendered|powered|scored|judged)\s+"
    r"(?:with|by|using)\s+(?:an?\s+|the\s+)?(?:sol|carbon|argon|neon|astra|terra|luna|flash)\b")
REDACTION = "[tool]"


_UNDERSCORE_ID = re.compile(r"[A-Za-z0-9]+(?:_[A-Za-z0-9]+)+")


def _hyphenate(m: re.Match) -> str:
    return m.group(0).replace("_", "-")


def _underscore_hits(text: str) -> list[re.Match]:
    """snake_case identifiers (gpt_image_2_6, claude_opus_5_5) whose hyphenated form is a banned name."""
    out = []
    for m in _UNDERSCORE_ID.finditer(text):
        h = m.group(0).replace("_", "-")
        if _LINT_RE.search(h) or _MODEL_SHAPE.search(h):
            out.append(m)
    return out


def lint_text(text: str) -> list[str]:
    """Names a blind pack must not contain. Empty list = clean."""
    hits = sorted({m.group(0).strip().lower() for m in _LINT_RE.finditer(text)}
                  | {m.group(0).strip().lower() for m in _MODEL_SHAPE.finditer(text)}
                  | {m.group(0).lower() for m in _underscore_hits(text)}
                  | {"attribution: " + m.group(0).strip().lower()[:40] for m in _ATTRIBUTION.finditer(text)})
    return hits


# Subject names (P03-W7): a digest or page that is about a product ("Claude Code", "Gemini 4") must stay readable, so a vendor or model
# name that is not maker attribution becomes one stable neutral alias, the same alias for the same name everywhere in the text (also
# inside a URL slug), not a bare `[tool]` that breaks the sentence. Maker attribution (`model: x`, `made with Sol`) and our own file
# and prompt names (the meta terms) stay `[tool]`. The aliases are plain words that no lint term matches.
_VENDOR_RE = re.compile(r"\b(?:" + "|".join(_VENDOR_TERMS) + r")\b", re.I)
_VENDOR_FAMILIES = tuple(re.compile(r"(?:" + t + r")\Z", re.I) for t in _VENDOR_TERMS)
_ALIASES = ("Ash", "Birch", "Cedar", "Dune", "Elm", "Fern", "Glen", "Heron", "Iris", "Juniper", "Kestrel", "Larch", "Maple",
            "Nettle", "Osprey", "Pine", "Quince", "Rowan", "Sage", "Thistle", "Umber", "Vale", "Willow", "Yarrow", "Alder",
            "Basil", "Clover", "Dahlia", "Egret", "Finch", "Garnet", "Hazel", "Indigo", "Jasper", "Kite", "Lilac", "Marsh",
            "Newt", "Olive", "Plover", "Quail", "Reed", "Sorrel", "Tansy", "Ursa", "Violet", "Wren", "Zinnia")
_TRAIL_VERSION = re.compile(r"[\s_-](\d+(?:[._]\d+)*)\s*$")


def _alias_for(matched: str) -> str:
    """The stable alias of one vendor or model name: chosen by which vendor term it is, so the same name gets the same alias
    in every item of a pack, and different names get different aliases (the term list is shorter than the alias list)."""
    stem = re.split(r"[\s_-]+", matched.strip(), maxsplit=1)[0]
    for i, fam in enumerate(_VENDOR_FAMILIES):
        if fam.match(stem) or fam.match(matched.strip()):
            alias = _ALIASES[i % len(_ALIASES)]
            break
    else:
        alias = _ALIASES[sum(ord(c) for c in stem.lower()) % len(_ALIASES)]
    v = _TRAIL_VERSION.search(matched)
    return alias + (matched[v.start():] if v else "")      # the version keeps its own separator and digits, so a URL slug stays one token


def redact_text(text: str) -> tuple[str, int]:
    """Neutralise names a blind pack must not show. Returns (text, count). Maker attribution and our own meta names become
    `[tool]`; a vendor or model name that is only a subject of the text becomes a stable neutral alias (P03-W7)."""
    n = 0

    def sub(m: re.Match) -> str:
        nonlocal n
        n += 1
        return REDACTION

    def sub_alias(m: re.Match) -> str:
        nonlocal n
        n += 1
        whole = m.group(0)
        name = whole.rstrip(" \t_-")                  # the term pattern may swallow a trailing separator: keep it as it was
        return _alias_for(name) + whole[len(name):]

    def sub_us(m: re.Match) -> str:
        nonlocal n
        h = m.group(0).replace("_", "-")
        if _VENDOR_RE.search(h) or _MODEL_SHAPE.search(h):
            n += 1
            return _alias_for(h)
        if _LINT_RE.search(h):
            n += 1
            return REDACTION
        return m.group(0)

    out = _ATTRIBUTION.sub(lambda m: (m.group(0)[:1] if m.group(0)[:1] in "{,;" else "") + sub(m), text)
    out = _UNDERSCORE_ID.sub(sub_us, out)
    # a run of adjacent names (`Claude Opus 5.5`) is one name, so it gets one alias
    run = re.compile(r"(?:" + _VENDOR_RE.pattern + r")(?:[\s_-]+(?:" + _VENDOR_RE.pattern + r"))*", re.I)
    out = run.sub(sub_alias, out)
    out = _LINT_RE.sub(sub, out)
    out = _MODEL_SHAPE.sub(sub_alias, out)
    return out, n


def png_metadata_chunks(data: bytes) -> list[str]:
    """Names of text or metadata chunks in a PNG (tEXt, iTXt, zTXt, eXIf, tIME). Empty = stripped."""
    if data[:8] != b"\x89PNG\r\n\x1a\n":
        return []
    found, i = [], 8
    while i + 8 <= len(data):
        n = int.from_bytes(data[i:i + 4], "big")
        kind = data[i + 4:i + 8].decode("latin-1")
        if kind in ("tEXt", "iTXt", "zTXt", "eXIf", "tIME"):
            found.append(kind)
        if kind == "IEND":
            break
        i += 12 + n
    return found


def _strip_image(src: Path, dst: Path) -> None:
    """Re-encode one image without metadata (ffmpeg), writing a PNG."""
    dst.parent.mkdir(parents=True, exist_ok=True)
    cmd = ["ffmpeg", "-v", "error", "-y", "-i", str(src), "-map_metadata", "-1", "-frames:v", "1",
           "-fflags", "+bitexact", "-flags:v", "+bitexact", str(dst)]
    r = subprocess.run(cmd, capture_output=True, text=True, timeout=120, check=False)
    if r.returncode != 0 or not dst.is_file():
        raise JudgeError(f"cannot re-encode image {src.name}: {r.stderr.strip()[:200]}")


def _strip_video(src: Path, dst: Path) -> None:
    dst.parent.mkdir(parents=True, exist_ok=True)
    cmd = ["ffmpeg", "-v", "error", "-y", "-i", str(src), "-map_metadata", "-1", "-c", "copy",
           "-fflags", "+bitexact", "-flags:v", "+bitexact", str(dst)]
    r = subprocess.run(cmd, capture_output=True, text=True, timeout=300, check=False)
    if r.returncode != 0:
        raise JudgeError(f"cannot strip video metadata: {r.stderr.strip()[:200]}")


# ---- hashing items --------------------------------------------------------------------------------
def tree_digest(folder: Path) -> str:
    """sha256 over (relative path, file sha256) of every file under a folder, sorted."""
    rows = [[p.relative_to(folder).as_posix(), sha256_file(p)] for p in sorted(folder.rglob("*")) if p.is_file()]
    return sha256_json(rows)


def source_digest(path: Path) -> str:
    """Digest of a source asset: a file's sha256, or the tree digest of a folder."""
    return tree_digest(path) if path.is_dir() else sha256_file(path)


# ---- item building --------------------------------------------------------------------------------
@dataclass
class ItemSpec:
    """One thing a judge sees. `source` is a text file, a folder of frames (+ timeline.json) or a video."""
    role: str
    source: Path
    note: str = ""            # held in the sealed key only


def _read_text(p: Path) -> str:
    return p.read_text(encoding="utf-8")


def _frame_files(folder: Path) -> list[Path]:
    return sorted(p for p in folder.iterdir() if p.suffix.lower() in (".png", ".jpg", ".jpeg"))


VIDEO_FRAME_STEP_S = 2.5
VIDEO_FRAME_WIDTH = 720


def _video_duration(src: Path) -> float:
    r = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(src)],
                       capture_output=True, text=True, timeout=60, check=False)
    try:
        return float((r.stdout or "").strip())
    except ValueError as exc:
        raise JudgeError(f"cannot read the length of {src.name}") from exc


def _video_sidecar(src: Path) -> Path | None:
    """The timed captions that belong to a shipped video: `<name>.vtt` or `captions.vtt` beside it."""
    for cand in (src.with_suffix(".vtt"), src.parent / "captions.vtt"):
        if cand.is_file():
            return cand
    return None


def _expand_video_frames(spec: ItemSpec, dest: Path) -> tuple[list[dict], int, str | None]:
    """A video judged in the `frames` modality (the video rubric's own): sample the shipped file itself (the first frame at
    0.5 s, then every 2.5 s, then one near the end) so the candidate stays the shipped bytes. Frames, `timeline.json` and
    the timed captions beside the file go to the judge. The source digest stays the file's, so a changed video voids the
    pack; the captions file's own hash is recorded as `sidecar_sha256`."""
    import tempfile
    src = spec.source
    dur = _video_duration(src)
    if not 3.0 <= dur <= 180.0:
        raise JudgeError(f"{spec.role}: the video lasts {dur:.1f} s; a judged video lasts 3 to 180 s")
    times = [0.5]
    while times[-1] + VIDEO_FRAME_STEP_S < dur - 0.6:
        times.append(round(times[-1] + VIDEO_FRAME_STEP_S, 3))
    times.append(round(max(dur - 0.3, times[-1] + 0.1), 3))
    files: list[dict] = []
    tl_out: list[dict] = []
    with tempfile.TemporaryDirectory(prefix="judge-frames-") as td:
        for i, t in enumerate(times, 1):
            raw = Path(td) / f"{i:03d}.png"
            r = subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-ss", f"{t:.3f}", "-i", str(src), "-frames:v", "1",
                                "-vf", f"scale={VIDEO_FRAME_WIDTH}:-2:flags=lanczos", str(raw)],
                               capture_output=True, text=True, timeout=120, check=False)
            if r.returncode != 0 or not raw.is_file():
                raise JudgeError(f"{spec.role}: cannot sample a frame at {t} s: {r.stderr.strip()[:160]}")
            name = f"frames/{i:03d}.png"
            _strip_image(raw, dest / name)
            files.append({"name": name, "sha256": sha256_file(dest / name)})
            tl_out.append({"file": name, "t": t})
    atomic_write_json(dest / "timeline.json", tl_out)
    files.append({"name": "timeline.json", "sha256": sha256_file(dest / "timeline.json")})
    redactions = 0
    side = _video_sidecar(src)
    side_sha = None
    if side is not None:
        text, redactions = redact_text(_read_text(side))
        atomic_write_text(dest / "captions.vtt", text)
        files.append({"name": "captions.vtt", "sha256": sha256_file(dest / "captions.vtt")})
        side_sha = sha256_file(side)
    return files, redactions, side_sha


def materialise_item(spec: ItemSpec, dest: Path, modality: str) -> dict:
    """Write what a judge sees for one item into `dest` (a new folder). Returns the item record
    {kind, files[{name, sha256}], redactions, source_sha256}. Metadata stripped, names neutralised."""
    dest.mkdir(parents=True, exist_ok=True)
    src = spec.source
    redactions = 0
    files: list[dict] = []
    if modality == "text":
        if not src.is_file():
            raise JudgeError(f"{spec.role}: text source {src} is not a file")
        text, redactions = redact_text(_read_text(src))
        atomic_write_text(dest / "content.txt", text)
        files.append({"name": "content.txt", "sha256": sha256_file(dest / "content.txt")})
    elif modality in ("frames", "video"):
        if src.is_dir():
            frames = _frame_files(src)
            if not frames:
                raise JudgeError(f"{spec.role}: no images in {src}")
            tl_src = src / "timeline.json"
            timeline = json.loads(tl_src.read_text("utf-8")) if tl_src.is_file() else None
            if timeline is not None and len(timeline) != len(frames):
                raise JudgeError(f"{spec.role}: timeline.json has {len(timeline)} entries for {len(frames)} frames")
            tl_out: list[dict] = []
            for i, f in enumerate(frames, 1):
                name = f"frames/{i:03d}.png"
                _strip_image(f, dest / name)
                files.append({"name": name, "sha256": sha256_file(dest / name)})
                tl_out.append({"file": name, "t": (timeline[i - 1].get("t") if timeline else None)})
            atomic_write_json(dest / "timeline.json", tl_out)
            files.append({"name": "timeline.json", "sha256": sha256_file(dest / "timeline.json")})
            for extra in sorted(src.glob("*.txt")) + sorted(src.glob("*.vtt")):
                text, k = redact_text(_read_text(extra))
                redactions += k
                atomic_write_text(dest / extra.name, text)
                files.append({"name": extra.name, "sha256": sha256_file(dest / extra.name)})
        elif src.suffix.lower() in (".png", ".jpg", ".jpeg"):
            _strip_image(src, dest / "frames/001.png")
            files.append({"name": "frames/001.png", "sha256": sha256_file(dest / "frames/001.png")})
            atomic_write_json(dest / "timeline.json", [{"file": "frames/001.png", "t": None}])
            files.append({"name": "timeline.json", "sha256": sha256_file(dest / "timeline.json")})
        elif src.suffix.lower() in (".mp4", ".mov", ".webm") and modality == "video":
            _strip_video(src, dest / "video.mp4")
            files.append({"name": "video.mp4", "sha256": sha256_file(dest / "video.mp4")})
        elif src.suffix.lower() in (".mp4", ".mov", ".webm") and modality == "frames":
            files, redactions, side_sha = _expand_video_frames(spec, dest)
            rec = {"kind": modality, "files": files, "redactions": redactions, "source_sha256": source_digest(src)}
            if side_sha:
                rec["sidecar_sha256"] = side_sha
            return rec
        else:
            raise JudgeError(f"{spec.role}: {src} is not a frames folder, an image or a video for modality {modality}")
    else:
        raise JudgeError(f"unknown modality {modality!r}")
    return {"kind": modality, "files": files, "redactions": redactions, "source_sha256": source_digest(src)}


def lint_folder(folder: Path) -> list[dict]:
    """Lint every file a judge can see: names, text, PNG metadata, video tags. Returns findings."""
    findings: list[dict] = []
    for p in sorted(folder.rglob("*")):
        if not p.is_file():
            continue
        rel = p.relative_to(folder).as_posix()
        for h in lint_text(rel):
            findings.append({"file": rel, "kind": "name", "term": h})
        suf = p.suffix.lower()
        if suf in (".txt", ".md", ".vtt", ".json", ".eml", ".html"):
            for h in lint_text(p.read_text("utf-8", errors="replace")):
                findings.append({"file": rel, "kind": "text", "term": h})
        elif suf == ".png":
            chunks = png_metadata_chunks(p.read_bytes())
            if chunks:
                findings.append({"file": rel, "kind": "metadata", "term": ",".join(chunks)})
        elif suf in (".mp4", ".mov", ".webm"):
            r = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format_tags:stream_tags",
                                "-of", "json", str(p)], capture_output=True, text=True, timeout=60, check=False)
            try:
                tags = json.loads(r.stdout or "{}")
            except json.JSONDecodeError:
                tags = {}
            flat = json.dumps(tags)
            if re.search(r'"(?:title|comment|encoder|handler_name|description|artist)"\s*:\s*"[^"]', flat, re.I):
                findings.append({"file": rel, "kind": "metadata", "term": "container tags"})
    return findings


def pack_sha256(judge_dir: Path) -> str:
    """The digest of everything one judge was shown (brief, items, timeline)."""
    return tree_digest(judge_dir)


# ---- the sealed key -------------------------------------------------------------------------------
def _stream(secret: bytes, nonce: bytes, n: int) -> bytes:
    out, ctr = b"", 0
    while len(out) < n:
        out += hmac.new(secret, nonce + ctr.to_bytes(8, "big"), hashlib.sha256).digest()
        ctr += 1
    return out[:n]


GITIGNORE = (".escrow/\n# calibration packs hold copies of private third-party anchors in the folders judges see\n"
             "calibration-*/judges/\ncalibration-*/ballots/\n")


def seal_key(key: dict, pack_id: str) -> dict:
    """Encrypt the key with a fresh secret kept in escrow (HMAC-SHA256 counter stream plus a MAC).
    This seal makes the key unreadable by anything that only has the pack folder; it is not a defence
    against someone with the escrow file."""
    secret = secrets.token_bytes(32)
    nonce = secrets.token_bytes(16)
    plain = canonical_json(key)
    ct = bytes(a ^ b for a, b in zip(plain, _stream(secret, nonce, len(plain))))
    mac = hmac.new(secret, b"mac" + nonce + ct, hashlib.sha256).hexdigest()
    escrow_dir().mkdir(parents=True, exist_ok=True)
    gi = runs_dir() / ".gitignore"
    if not gi.exists():
        atomic_write_text(gi, GITIGNORE)
    sp = escrow_dir() / f"{pack_id}.secret"
    fd = os.open(sp, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o600)
    with os.fdopen(fd, "wb") as f:
        f.write(secret)
    return {"alg": "hmac-sha256-ctr", "nonce": base64.b64encode(nonce).decode(),
            "ciphertext": base64.b64encode(ct).decode(), "mac": mac,
            "plain_sha256": sha256_bytes(plain)}


def _unseal_key(blob: dict, pack_id: str) -> dict:
    sp = escrow_dir() / f"{pack_id}.secret"
    if not sp.is_file():
        raise JudgeError(f"escrow secret for {pack_id} is missing; the key cannot be opened here")
    secret = sp.read_bytes()
    nonce = base64.b64decode(blob["nonce"])
    ct = base64.b64decode(blob["ciphertext"])
    mac = hmac.new(secret, b"mac" + nonce + ct, hashlib.sha256).hexdigest()
    if not hmac.compare_digest(mac, blob["mac"]):
        raise JudgeError("sealed key failed its MAC (the file was changed)")
    plain = bytes(a ^ b for a, b in zip(ct, _stream(secret, nonce, len(ct))))
    if sha256_bytes(plain) != blob["plain_sha256"]:
        raise JudgeError("sealed key digest mismatch")
    return json.loads(plain)


# ---- the ledger (hash chain of pack, lock and open events) -----------------------------------------
GENESIS = "0" * 64


def _entry_hash(e: dict) -> str:
    return sha256_json({k: v for k, v in e.items() if k != "hash"})


def ledger_read(pack: Path) -> list[dict]:
    p = pack / "ledger.jsonl"
    if not p.is_file():
        return []
    rows = []
    for line in p.read_text("utf-8").splitlines():
        if line.strip():
            rows.append(json.loads(line))
    return rows


def ledger_verify(rows: list[dict]) -> tuple[bool, str]:
    prev = GENESIS
    for i, e in enumerate(rows):
        if e.get("seq") != i:
            return False, f"ledger row {i}: seq is {e.get('seq')}"
        if e.get("prev") != prev:
            return False, f"ledger row {i}: prev hash does not match"
        if e.get("hash") != _entry_hash(e):
            return False, f"ledger row {i}: hash does not match its content"
        prev = e["hash"]
    return True, "ok"


@contextlib.contextmanager
def _pack_lock(pack: Path):
    """An exclusive lock on the pack's ledger across threads and processes."""
    Path(pack).mkdir(parents=True, exist_ok=True)
    fd = os.open(Path(pack) / ".ledger.lock", os.O_RDWR | os.O_CREAT, 0o600)
    try:
        fcntl.flock(fd, fcntl.LOCK_EX)
        yield
    finally:
        try:
            fcntl.flock(fd, fcntl.LOCK_UN)
        finally:
            os.close(fd)


def ledger_append(pack: Path, event: str, data: dict, *, at: str | None = None) -> dict:
    with _pack_lock(pack):
        return _ledger_append_locked(pack, event, data, at=at)


def _ledger_append_locked(pack: Path, event: str, data: dict, *, at: str | None = None) -> dict:
    from _lib.data import utc_now
    rows = ledger_read(pack)
    ok, why = ledger_verify(rows)
    if not ok:
        raise JudgeError(f"ledger is broken: {why}")
    e = {"seq": len(rows), "event": event, "at": at or utc_now(), "data": data,
         "prev": rows[-1]["hash"] if rows else GENESIS}
    e["hash"] = _entry_hash(e)
    with open(pack / "ledger.jsonl", "ab") as f:
        f.write((json.dumps(e, sort_keys=True, ensure_ascii=False) + "\n").encode("utf-8"))
        f.flush()
        os.fsync(f.fileno())
    return e


# ---- escrow staging ---------------------------------------------------------------------------------
def stage_dir(pack_id: str) -> Path:
    """Where the role-named copies of a pack's items live. Review P10 BLOCK: they used to sit inside the pack
    (`sealed/items`, `sealed/source-snapshot`), where a hash comparison with the labelled judge items gave
    every role away without opening the key. They now live in the git-ignored escrow, next to the secret."""
    return escrow_dir() / f"{pack_id}.stage"


def _discard(pack_dir: Path, pack_id: str) -> None:
    shutil.rmtree(pack_dir, ignore_errors=True)
    shutil.rmtree(stage_dir(pack_id), ignore_errors=True)
    with contextlib.suppress(OSError):
        (escrow_dir() / f"{pack_id}.secret").unlink()


# ---- video evidence (review P10 WARN) ------------------------------------------------------------------
VIDEO_MIN_FRAMES = 6
VIDEO_MAX_GAP_S = 8.0
VIDEO_FIRST_FRAME_MAX_S = 1.0
VIDEO_MIN_TRANSCRIPT_WORDS = 12
_VTT_CUE = re.compile(r"(?:(\d+):)?(\d{2}):(\d{2})[.,](\d{3})\s*-->\s*(?:(\d+):)?(\d{2}):(\d{2})[.,](\d{3})")


def _vtt_cues(text: str) -> list[tuple[float, float]]:
    out = []
    for m in _VTT_CUE.finditer(text):
        a = [int(x or 0) for x in m.groups()]
        start = a[0] * 3600 + a[1] * 60 + a[2] + a[3] / 1000
        end = a[4] * 3600 + a[5] * 60 + a[6] + a[7] / 1000
        out.append((start, end))
    return out


def video_evidence_problems(item_dir: Path, *, need_timed_transcript: bool) -> list[str]:
    """What a judge needs to judge a video as a video: timed frames or a clip with sound, and a transcript
    that reaches the last frame. Anything less is refused before scoring."""
    problems: list[str] = []
    mp4 = item_dir / "video.mp4"
    if mp4.is_file():
        r = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "stream=codec_type:format=duration", "-of", "json",
                            str(mp4)], capture_output=True, text=True, timeout=60, check=False)
        try:
            doc = json.loads(r.stdout or "{}")
        except json.JSONDecodeError:
            doc = {}
        kinds = {s.get("codec_type") for s in doc.get("streams", [])}
        dur = float((doc.get("format") or {}).get("duration") or 0)
        if "video" not in kinds:
            problems.append("the clip has no video stream")
        if "audio" not in kinds:
            problems.append("the clip has no audio stream (a phone viewer watches with sound)")
        if not 3.0 <= dur <= 180.0:
            problems.append(f"the clip lasts {dur:.1f} s; a judged video lasts 3 to 180 s")
        return problems
    tl_path = item_dir / "timeline.json"
    if not tl_path.is_file():
        return ["no timeline.json: frames without timestamps cannot be judged as a video"]
    tl = json.loads(tl_path.read_text("utf-8"))
    times = [r.get("t") for r in tl]
    if len(times) < VIDEO_MIN_FRAMES:
        problems.append(f"{len(times)} frame(s); a video needs at least {VIDEO_MIN_FRAMES} sampled frames")
    if any(isinstance(t, bool) or not isinstance(t, (int, float)) for t in times):
        return problems + ["every frame needs a numeric timestamp in timeline.json"]
    if any(b <= a for a, b in zip(times, times[1:])):
        problems.append("frame timestamps must be strictly increasing")
    if times and times[0] > VIDEO_FIRST_FRAME_MAX_S:
        problems.append(f"the first frame is at {times[0]} s; sample from the opening (at most {VIDEO_FIRST_FRAME_MAX_S} s)")
    gaps = [b - a for a, b in zip(times, times[1:])]
    if gaps and max(gaps) > VIDEO_MAX_GAP_S:
        problems.append(f"a gap of {max(gaps):.1f} s between frames; sample at least every {VIDEO_MAX_GAP_S:.0f} s")
    vtts = sorted(item_dir.glob("*.vtt"))
    txts = sorted(p for p in item_dir.glob("*.txt"))
    if not vtts and not txts:
        return problems + ["no transcript (.vtt or .txt): speech and caption boundaries are unchecked"]
    if vtts:
        cues = _vtt_cues(vtts[0].read_text("utf-8", errors="replace"))
        if not cues:
            problems.append("the .vtt transcript holds no timed cue")
        elif times and cues[-1][1] < times[-1] - VIDEO_MAX_GAP_S:
            problems.append(f"the captions end at {cues[-1][1]:.1f} s but the frames run to {times[-1]} s: the final "
                            "sentence is not covered")
        body = re.sub(_VTT_CUE, " ", vtts[0].read_text("utf-8", errors="replace"))
        words = len(re.findall(r"[A-Za-z']{2,}", body))
    else:
        if need_timed_transcript:
            problems.append("a candidate or comparison video needs a timed .vtt transcript so caption boundaries and "
                            "the final sentence can be checked")
        words = len(re.findall(r"[A-Za-z']{2,}", txts[0].read_text("utf-8", errors="replace")))
    if words < VIDEO_MIN_TRANSCRIPT_WORDS:
        problems.append(f"the transcript has {words} words; at least {VIDEO_MIN_TRANSCRIPT_WORDS} are needed")
    return problems


# ---- positions a judge may cite (review P10 BLOCK) ---------------------------------------------------------
class PositionError(ValueError):
    """A cited position is missing, untyped or not in the item."""


LAST_THIRD = 2 / 3
_REGIONS = (("top", 0.15), ("upper", 0.15), ("header", 0.1), ("nav", 0.1), ("middle", 0.5), ("center", 0.5),
            ("centre", 0.5), ("hero", 0.4), ("headline", 0.35), ("body", 0.5), ("left", 0.5), ("right", 0.5),
            ("bottom", 0.9), ("lower", 0.85), ("footer", 0.95), ("cta", 0.85), ("button", 0.85), ("closing", 0.9))
_ITEM_PREFIX = re.compile(r"^\s*item\s+[A-Z]\s*[,:;/-]?\s*", re.I)


def _norm(s: str) -> str:
    return re.sub(r"\s+", " ", re.sub(r"[‘’“”\"'`]", "", s)).strip().casefold()


def item_extent(item_dir: Path) -> dict:
    """What can be cited in one item: lines and text (text), frames and their times (frames), seconds (video)."""
    ct = item_dir / "content.txt"
    if ct.is_file():
        text = ct.read_text("utf-8")
        return {"kind": "text", "lines": len(text.splitlines()), "text": text}
    tl = item_dir / "timeline.json"
    if tl.is_file():
        rows = json.loads(tl.read_text("utf-8"))
        times = [r.get("t") for r in rows]
        timed = all(isinstance(t, (int, float)) and not isinstance(t, bool) for t in times) and bool(times)
        return {"kind": "frames", "n": len(rows), "times": times if timed else None,
                "span": max(times) if timed and max(times) > 0 else None}
    mp4 = item_dir / "video.mp4"
    if mp4.is_file():
        r = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(mp4)],
                           capture_output=True, text=True, timeout=60, check=False)
        try:
            dur = float(r.stdout.strip())
        except ValueError:
            dur = 0.0
        return {"kind": "video", "duration": dur}
    raise JudgeError(f"{item_dir} holds no content.txt, timeline.json or video.mp4")


def extents_for_judge(judge_dir: Path) -> dict[str, dict]:
    d = Path(judge_dir) / "items"
    return {p.name: item_extent(p) for p in sorted(d.iterdir()) if p.is_dir()}


def _as_seconds(txt: str) -> float | None:
    t = txt.strip().lower()
    m = re.fullmatch(r"(?:t\s*[=:@]?\s*|at\s+|@\s*)?(\d+(?:\.\d+)?)\s*(?:s|sec|secs|second|seconds)\.?", t)
    if m:
        return float(m.group(1))
    m = re.fullmatch(r"(?:t\s*[=:@]\s*)(\d+(?:\.\d+)?)", t)
    if m:
        return float(m.group(1))
    m = re.fullmatch(r"(?:t\s*[=:@]?\s*|at\s+)?(\d{1,2}):(\d{2})(?:\.(\d+))?", t)
    if m:
        return int(m.group(1)) * 60 + int(m.group(2)) + (float("0." + m.group(3)) if m.group(3) else 0.0)
    return None


def position_fraction(at: Any, ext: dict, *, for_last_third: bool = False) -> float:
    """Where in the item a citation points, as 0..1, or PositionError. `at` must be typed: a number or a
    string in a form this function understands, and the place must exist in the item. A last-third citation
    needs a position that can be placed (a quote, an in-range frame, a time or a bottom region)."""
    if at is None or isinstance(at, bool) or not isinstance(at, (int, float, str)):
        raise PositionError("missing or untyped position")
    txt = at.strip() if isinstance(at, str) else None
    if txt is not None and not txt:
        raise PositionError("empty position")
    if txt is not None:
        txt = _ITEM_PREFIX.sub("", txt)
    kind = ext["kind"]
    # a bare number in a string is a number
    num = at if txt is None else (float(txt) if re.fullmatch(r"\d+(?:\.\d+)?", txt) else None)
    if kind == "text":
        n = max(1, ext["lines"])
        line = None
        if num is not None:
            if num != int(num):
                raise PositionError(f"{at!r} is not a line number")
            line = int(num)
        elif txt is not None:
            m = re.fullmatch(r"(?:lines?|ln|l)\s*#?\s*(\d+)(?:\s*[-–]\s*(\d+))?", txt, re.I)
            if m:
                line = int(m.group(2) or m.group(1))
        if line is not None:
            if not 1 <= line <= ext["lines"]:
                raise PositionError(f"line {line} is not in the item ({ext['lines']} lines)")
            if for_last_third and ext["lines"] < 6:
                raise PositionError("the item is too short to cite a last-third line: quote the text instead")
            return line / n
        quote = _norm(re.sub(r"^\s*(?:quote|quoted)\s*[:=]?\s*", "", txt or "", flags=re.I)).strip(" .…")
        if len(quote) < 10:
            raise PositionError("cite a line number or quote at least 10 characters of the item")
        body = _norm(ext["text"])
        i = body.find(quote)
        if i < 0:
            raise PositionError("the quoted text is not in the item")
        return min(1.0, (i + len(quote) / 2) / max(1, len(body)))
    if kind == "frames":
        n, times, span = ext["n"], ext["times"], ext["span"]
        idx = None
        secs = None
        if num is not None:
            if num < 1:
                raise PositionError(f"{at!r} is not a frame number (frames count from 1; write t=0s for a time)")
            if num == int(num) and 1 <= int(num) <= n:
                idx = int(num)
            elif times is not None:
                secs = float(num)
            else:
                raise PositionError(f"{at!r} is not a frame of the item ({n} frame(s))")
        elif txt is not None:
            m = (re.search(r"(?<![\d.])(\d{1,4})\.(?:png|jpe?g)\s*$", txt, re.I)
                 or re.fullmatch(r"(?:frame|f|img|image|still|slide)\s*#?\s*(\d{1,4})", txt, re.I))
            if m:
                idx = int(m.group(1))
                if not 1 <= idx <= n:
                    raise PositionError(f"frame {idx} is not in the item ({n} frame(s))")
            else:
                s = _as_seconds(txt)
                if s is not None:
                    if times is None:
                        raise PositionError("this item has no timeline: cite a frame, not a time")
                    secs = s
                elif n == 1 and times is None:
                    low = txt.casefold()
                    hits = [f for w, f in _REGIONS if re.search(r"\b" + w, low)]
                    if not hits:
                        raise PositionError("cite the region of the still with one of these words in `at`: " + ", ".join(w for w, _ in _REGIONS) + " (you may add the element after it, e.g. \"bottom: the price line\"), or its frame")
                    if for_last_third and max(hits) < LAST_THIRD:
                        raise PositionError("a last-third citation on a still must point to its bottom third")
                    return max(hits) if for_last_third else hits[0]
                else:
                    raise PositionError(f"{at!r} is not a frame number, a frame file or a time in seconds")
        if idx is not None:
            if times is not None and span:
                return times[idx - 1] / span
            return idx / n
        if secs is not None:
            if times is None or not span:
                raise PositionError("this item has no timeline: cite a frame, not a time")
            if not 0 <= secs <= span + VIDEO_MAX_GAP_S:
                raise PositionError(f"{secs:g} s is outside the item (0 to {span:g} s)")
            return min(1.0, secs / span)
        raise PositionError("position not understood")
    if kind == "video":
        s = _as_seconds(txt) if txt is not None else (float(at) if not isinstance(at, bool) else None)
        if s is None:
            raise PositionError("cite a time in seconds, such as 12.5s or 0:12")
        if not 0 <= s <= ext["duration"] + 0.5:
            raise PositionError(f"{s:g} s is outside the clip (0 to {ext['duration']:.1f} s)")
        return min(1.0, s / max(ext["duration"], 0.001))
    raise PositionError("unknown item kind")


# ---- building a pack ------------------------------------------------------------------------------
def new_pack_id(kind: str, type_: str) -> str:
    return f"{kind}-{type_}-{secrets.token_hex(4)}"


def build_pack(*, pack_dir: Path, type_: str, modality: str, brief: str, items: list[ItemSpec],
               judges: dict[str, str], pack_id: str | None = None, seed: str | None = None,
               kind: str = "run", candidate_role: str = "candidate", extra_public: dict | None = None) -> dict:
    """Create the blind pack. `judges` maps judge id to family. Each judge gets its own random label
    order. Returns the public pack record (also written to pack.json). Raises JudgeError when the lint
    finds a vendor, model or QC name anywhere a judge can see. Role-named copies of the items are kept in the
    escrow, never in the pack. The sealed key also commits to the hash of every judge folder."""
    if modality not in MODALITIES:
        raise JudgeError(f"modality must be one of {MODALITIES}")
    roles = [i.role for i in items]
    if len(set(roles)) != len(roles):
        raise JudgeError("duplicate item roles")
    want_roles = ROLES_CALIBRATION if kind == "calibration" else ROLES_PACK
    if sorted(roles) != sorted(want_roles):
        raise JudgeError(f"a {kind} pack needs exactly the roles {list(want_roles)}, got {sorted(roles)}")
    if candidate_role not in roles and kind != "calibration":
        raise JudgeError(f"candidate role {candidate_role!r} is not among the items")
    if len(items) > len(LABELS):
        raise JudgeError("too many items")
    if not judges:
        raise JudgeError("a pack needs at least one judge")
    pack_dir = Path(pack_dir)
    if pack_dir.exists() and any(pack_dir.iterdir()):
        raise JudgeError(f"{pack_dir} is not empty; packs are never overwritten")
    pack_dir.mkdir(parents=True, exist_ok=True)
    pack_id = pack_id or new_pack_id(kind, type_)
    seed = seed or secrets.token_hex(16)
    rng = random.Random(seed)
    escrow_dir().mkdir(parents=True, exist_ok=True)
    os.chmod(escrow_dir(), 0o700)
    shutil.rmtree(stage_dir(pack_id), ignore_errors=True)      # the pack folder is empty, so a stage here is stale
    stage_dir(pack_id).mkdir(mode=0o700)
    try:
        return _build_pack_inner(pack_dir=pack_dir, pack_id=pack_id, seed=seed, rng=rng, type_=type_,
                                 modality=modality, brief=brief, items=items, roles=roles, judges=judges,
                                 kind=kind, candidate_role=candidate_role, extra_public=extra_public)
    except BaseException:
        _discard(pack_dir, pack_id)
        raise


def _build_pack_inner(*, pack_dir, pack_id, seed, rng, type_, modality, brief, items, roles, judges, kind,
                      candidate_role, extra_public) -> dict:
    # 1. materialise each item once, neutrally, in the escrow stage
    stage = stage_dir(pack_id) / "items"
    snap = stage_dir(pack_id) / "source-snapshot"
    item_rec: dict[str, dict] = {}
    for it in items:
        # judge the bytes we hold, not a path that can change under us: copy first, hash and show the copy
        copy = snap / it.role / it.source.name
        copy.parent.mkdir(parents=True, exist_ok=True)
        if it.source.is_dir():
            shutil.copytree(it.source, copy)
        else:
            shutil.copy2(it.source, copy)
            if it.source.suffix.lower() in (".mp4", ".mov", ".webm") and modality == "frames":
                side = _video_sidecar(it.source)              # timed captions beside a shipped video travel with it
                if side is not None:
                    shutil.copy2(side, copy.with_suffix(".vtt") if side.stem == it.source.stem else copy.parent / "captions.vtt")
        rec = materialise_item(ItemSpec(it.role, copy, note=it.note), stage / it.role, modality)
        if source_digest(it.source) != rec["source_sha256"]:
            raise JudgeError(f"{it.role}: the source changed while the pack was being built")
        if type_ == "video":
            bad = video_evidence_problems(stage / it.role, need_timed_transcript=(
                kind == "run" and it.role in (candidate_role, "comparison")))
            if bad:
                raise JudgeError(f"{it.role}: incomplete video evidence: " + "; ".join(bad))
        item_rec[it.role] = rec
        item_rec[it.role]["note"] = it.note
        item_rec[it.role]["source_path"] = paths.rel_to_root(it.source)

    brief_clean, brief_red = redact_text(brief)
    # 2. one folder per judge, labels permuted per judge
    judge_maps: dict[str, dict[str, str]] = {}
    pack_hashes: dict[str, str] = {}
    for jid in sorted(judges):
        order = roles[:]
        rng.shuffle(order)
        labels = {LABELS[n]: role for n, role in enumerate(order)}
        judge_maps[jid] = labels
        jd = pack_dir / "judges" / jid
        atomic_write_text(jd / "brief.md", brief_clean)
        for label, role in labels.items():
            shutil.copytree(stage / role, jd / "items" / label)
        pack_hashes[jid] = pack_sha256(jd)
        findings = lint_folder(jd)
        if findings:
            raise JudgeError("blind-pack lint failed: " + json.dumps(findings[:12]))

    key = {
        "pack_id": pack_id, "type": type_, "modality": modality, "seed": seed,
        "candidate_role": candidate_role, "kind": kind,
        "roster": {j: f for j, f in sorted(judges.items())},
        "items": {r: {"source_sha256": v["source_sha256"], "source_path": v["source_path"],
                      "shown": {f["name"]: f["sha256"] for f in v["files"]}, "note": v["note"],
                      "redactions": v["redactions"]} for r, v in item_rec.items()},
        "labels": judge_maps,
        # authenticated copies: the public pack.json can be edited, the sealed key cannot
        "judge_pack_sha256": pack_hashes,
        "brief_sha256": sha256_bytes(brief_clean.encode("utf-8")),
    }
    blob = seal_key(key, pack_id)
    atomic_write_json(pack_dir / "sealed" / "key.enc.json", blob)
    public = {
        "pack_id": pack_id, "type": type_, "modality": modality, "kind": kind,
        "expected_judges": [{"judge": j, "family": f} for j, f in sorted(judges.items())],
        "judge_pack_sha256": pack_hashes, "item_count": len(items),
        "brief_sha256": key["brief_sha256"],
        "redactions": brief_red + sum(v["redactions"] for v in item_rec.values()),
        "lint": {"ok": True, "findings": 0, "terms_checked": len(_VENDOR_TERMS) + len(_META_TERMS)},
        "key_commitment": blob["plain_sha256"],
        **(extra_public or {}),
    }
    from _lib.data import utc_now
    public["created_at"] = utc_now()
    atomic_write_json(pack_dir / "pack.json", public)
    ledger_append(pack_dir, "pack", {"pack_id": pack_id, "expected": public["expected_judges"],
                                     "judge_pack_sha256": pack_hashes, "key_commitment": blob["plain_sha256"],
                                     "type": type_, "modality": modality})
    return public


def load_pack(pack: Path) -> dict:
    p = Path(pack) / "pack.json"
    if not p.is_file():
        raise JudgeError(f"{pack} has no pack.json")
    return json.loads(p.read_text("utf-8"))


# ---- ballots --------------------------------------------------------------------------------------
def _words(s: str) -> int:
    return len(re.findall(r"[A-Za-z][A-Za-z'-]+", s))


def validate_ballot(ballot: dict, *, labels: list[str], extents: dict[str, dict]) -> list[str]:
    """Problems that make a ballot unlockable. Empty = valid. Every label needs all six dimensions as
    integers 1-5, a typed position that exists in the item and a note per dimension, one factual sentence,
    and one last-third observation with a position in the last third of the item. `extents` comes from the
    judge's own folder (`extents_for_judge`); without it a citation cannot be checked, so it is required."""
    errs: list[str] = []
    items = ballot.get("items")
    if not isinstance(items, dict):
        return ["items is missing"]
    if not all(isinstance(k, str) for k in items):
        return ["item labels must be strings"]
    if sorted(items) != sorted(labels):
        errs.append(f"items must be exactly {sorted(labels)}, got {sorted(items)}")
    for label in labels:
        it = items.get(label)
        if not isinstance(it, dict):
            errs.append(f"{label}: missing")
            continue
        ext = extents.get(label)
        if ext is None:
            errs.append(f"{label}: no extent to check citations against")
            continue
        sc = it.get("scores")
        if not isinstance(sc, dict) or sorted(sc) != sorted(DIMENSIONS):
            errs.append(f"{label}: scores must hold exactly the six dimensions")
        else:
            for d in DIMENSIONS:
                v = sc[d]
                if isinstance(v, bool) or not isinstance(v, int) or not 1 <= v <= 5:
                    errs.append(f"{label}.{d}: score must be an integer 1-5, got {v!r}")
        cites = it.get("cites")
        if not isinstance(cites, dict) or sorted(cites) != sorted(DIMENSIONS):
            errs.append(f"{label}: cites must hold a position and note for each dimension")
        else:
            for d in DIMENSIONS:
                c = cites[d]
                if not isinstance(c, dict):
                    errs.append(f"{label}.{d}: cite must be an object with `at` and `note`")
                    continue
                try:
                    position_fraction(c.get("at"), ext)
                except PositionError as exc:
                    errs.append(f"{label}.{d}: `at` {exc}")
                note = c.get("note")
                if not (isinstance(note, str) and len(note.strip()) >= 8 and _words(note) >= 2):
                    errs.append(f"{label}.{d}: `note` must be a sentence of words (8 characters or more), not {note!r}")
        saw = it.get("saw")
        if not (isinstance(saw, str) and len(saw.strip()) >= 15 and _words(saw) >= 3):
            errs.append(f"{label}: saw needs one factual sentence of what the item contains (proof it was read)")
        lt = it.get("last_third")
        if not (isinstance(lt, str) and len(lt.strip()) >= 20 and _words(lt) >= 4):
            errs.append(f"{label}: last_third needs an observation of 20 characters or more")
        try:
            frac = position_fraction(it.get("last_third_at"), ext, for_last_third=True)
            if frac < LAST_THIRD - 1e-9:
                errs.append(f"{label}: last_third_at points to {frac:.0%} of the item, not its last third")
        except PositionError as exc:
            errs.append(f"{label}: last_third_at {exc}")
    ranking = ballot.get("ranking")
    if not (isinstance(ranking, list) and all(isinstance(r, str) for r in ranking)
            and sorted(ranking) == sorted(labels)):
        errs.append("ranking must list every label once, best first")
    return errs


def ballot_means(ballot: dict) -> dict[str, float]:
    return {lab: round(sum(it["scores"][d] for d in DIMENSIONS) / len(DIMENSIONS), 4)
            for lab, it in ballot["items"].items()}


def lock_ballot(pack: Path, judge: str, ballot: dict, *, meta: dict | None = None) -> dict:
    """Validate and lock one judge's ballot. A locked ballot cannot change; locking twice is refused
    (an identical re-lock returns the first entry). Nothing locks once the key has been opened."""
    pack = Path(pack)
    pub = load_pack(pack)
    exp = {e["judge"]: e["family"] for e in pub["expected_judges"]}
    if judge not in exp:
        raise JudgeError(f"{judge} is not an expected judge of {pub['pack_id']}")
    rows = ledger_read(pack)
    ok, why = ledger_verify(rows)
    if not ok:
        raise JudgeError(f"ledger is broken: {why}")
    if any(e["event"] == "open" for e in rows):
        raise JudgeError("the key is already open; no more ballots can lock")
    jdir = pack / "judges" / judge
    if pack_sha256(jdir) != pub["judge_pack_sha256"][judge]:
        raise JudgeError(f"the folder of {judge} no longer matches the hash it was packed with")
    labels = list(_labels_for_judge_pack(pack, judge))
    errs = validate_ballot(ballot, labels=labels, extents=extents_for_judge(jdir))
    if errs:
        raise JudgeError(f"ballot of {judge} is not lockable: " + "; ".join(errs[:6]))
    doc = {
        "judge": judge, "family": exp[judge], "pack_id": pub["pack_id"],
        "pack_sha256": pub["judge_pack_sha256"][judge],
        "modality": pub["modality"], "items": ballot["items"], "ranking": ballot["ranking"],
        "inputs_consumed": ballot.get("inputs_consumed") or {},
        "model": ballot.get("model"), "run_id": ballot.get("run_id"),
        **({"meta": meta} if meta else {}),
    }
    dest = pack / "ballots" / f"{judge}.json"
    digest = sha256_json(doc)
    prior = [e for e in rows if e["event"] == "lock" and e["data"]["judge"] == judge]
    if prior:
        if prior[0]["data"]["ballot_sha256"] == digest:
            return prior[0]
        raise JudgeError(f"{judge} already locked a ballot; ballots are never replaced")
    atomic_write_json(dest, doc)
    return ledger_append(pack, "lock", {"judge": judge, "ballot_sha256": digest,
                                        "mac": _lock_mac(pub["pack_id"], judge, digest)})


def _escrow_secret(pack_id: str) -> bytes | None:
    sp = escrow_dir() / f"{pack_id}.secret"
    return sp.read_bytes() if sp.is_file() else None


def _event_mac(pack_id: str, *parts: str) -> str | None:
    """A MAC under the escrow secret: a ledger row cannot be forged or edited by someone who can only write
    the pack folder, even if they recompute the public hash chain."""
    secret = _escrow_secret(pack_id)
    if secret is None:
        return None
    return hmac.new(secret, "|".join(parts).encode(), hashlib.sha256).hexdigest()


def _lock_mac(pack_id: str, judge: str, ballot_sha256: str) -> str | None:
    return _event_mac(pack_id, "lock", pack_id, judge, ballot_sha256)


def narrow_pack(pack: Path, dropped: list[str]) -> dict:
    """Narrow a calibration pack to the judges that returned a ballot. The row carries a MAC, so the
    narrowing cannot be added by someone who can only write the pack folder."""
    pub = load_pack(pack)
    dropped = sorted(dropped)
    return ledger_append(pack, "narrow", {"dropped_for_no_ballot": dropped,
                                          "mac": _event_mac(pub["pack_id"], "narrow", pub["pack_id"], ",".join(dropped))})


def _labels_for_judge_pack(pack: Path, judge: str) -> list[str]:
    d = Path(pack) / "judges" / judge / "items"
    if not d.is_dir():
        raise JudgeError(f"no judge pack for {judge}")
    return sorted(p.name for p in d.iterdir() if p.is_dir())


def locked_judges(pack: Path) -> dict[str, str]:
    """judge -> ballot sha256 for every lock event (first lock wins)."""
    out: dict[str, str] = {}
    for e in ledger_read(pack):
        if e["event"] == "lock":
            out.setdefault(e["data"]["judge"], e["data"]["ballot_sha256"])
    return out


def narrowed_judges(pack: Path) -> set[str]:
    """Judges a calibration pack dropped for returning no ballot (a logged, authenticated `narrow` event)."""
    out: set[str] = set()
    pid = load_pack(pack)["pack_id"]
    for e in ledger_read(pack):
        if e["event"] == "narrow":
            dropped = sorted(e["data"].get("dropped_for_no_ballot", []))
            want = _event_mac(pid, "narrow", pid, ",".join(dropped))
            if want and hmac.compare_digest(str(e["data"].get("mac") or ""), want):
                out |= set(dropped)
    return out


def sealed_pack_hashes(pack: Path, key: dict, rows: list[dict] | None = None) -> dict[str, str]:
    """The judge-folder hashes sealed at pack time. A key sealed by the current packer carries them (`judge_pack_sha256`). A
    legacy key (packs made before the packer sealed them) has no such field: its hashes are the ones in the pack row of the
    hash-chained ledger, accepted only when that row commits to exactly this key (its `key_commitment` is the SHA-256 of the
    key's own canonical bytes), so a legacy pack opens instead of failing with KeyError and a edited pack.json still cannot
    change them. Returns {} when neither source holds them."""
    h = key.get("judge_pack_sha256")
    if isinstance(h, dict) and h:
        return h
    rows = rows if rows is not None else ledger_read(Path(pack))
    head = next((e for e in rows if e.get("event") == "pack"), None)
    data = (head or {}).get("data") or {}
    legacy = data.get("judge_pack_sha256")
    if isinstance(legacy, dict) and legacy and data.get("key_commitment") == sha256_bytes(canonical_json(key)):
        return legacy
    return {}


def open_key(pack: Path, *, allow_narrowed: bool = False) -> dict:
    """Return the key. The key is read from its sealed copy (never from pack.json or a plaintext file) and is
    released only after every judge of the *sealed* roster has a locked ballot with a valid lock MAC, a ballot
    file whose bytes match its lock, a judge folder that matches the sealed hash, and a ballot that is valid
    for that folder. Opening is recorded in the ledger and the key is written to `sealed/key.opened.json`."""
    pack = Path(pack)
    pub = load_pack(pack)
    rows = ledger_read(pack)
    ok, why = ledger_verify(rows)
    if not ok:
        raise JudgeError(f"ledger is broken: {why}")
    blob = json.loads((pack / "sealed" / "key.enc.json").read_text("utf-8"))
    sealed = _unseal_key(blob, pub["pack_id"])           # authenticated; not released yet
    if sealed.get("pack_id") != pub["pack_id"] or blob["plain_sha256"] != pub["key_commitment"]:
        raise JudgeError("sealed key does not match the commitment made at pack time")
    roster = sealed["roster"]
    sealed_hashes = sealed_pack_hashes(pack, sealed, rows)
    locks = locked_judges(pack)
    skip = narrowed_judges(pack) if allow_narrowed else set()
    for jid in locks:
        if jid not in roster:
            raise JudgeError(f"lock of {jid}: not a judge of the sealed roster")
    missing = [j for j in roster if j not in locks and j not in skip]
    if missing:
        raise KeySealed(f"the key stays sealed: no locked ballot from {', '.join(missing)}")
    lock_rows = {}
    for e in rows:
        if e["event"] == "lock":
            lock_rows.setdefault(e["data"]["judge"], e)
    for jid, h in locks.items():
        mac = lock_rows[jid]["data"].get("mac")
        want = _lock_mac(pub["pack_id"], jid, h)
        if not mac or want is None or not hmac.compare_digest(str(mac), want):
            raise JudgeError(f"lock of {jid}: the lock row does not carry a valid authentication code")
        bp = pack / "ballots" / f"{jid}.json"
        if not bp.is_file() or sha256_json(json.loads(bp.read_text("utf-8"))) != h:
            raise JudgeError(f"ballot file of {jid} does not match its lock entry")
        jdir = pack / "judges" / jid
        if pack_sha256(jdir) != sealed_hashes.get(jid):
            raise JudgeError(f"the folder judge {jid} saw differs from the folder sealed at pack time")
        errs = validate_ballot(json.loads(bp.read_text("utf-8")), labels=list(sealed["labels"][jid]),
                               extents=extents_for_judge(jdir))
        if errs:
            raise JudgeError(f"ballot of {jid} is not valid for its folder: {errs[0]}")
    opened = pack / "sealed" / "key.opened.json"
    if not (opened.is_file() and any(e["event"] == "open" for e in rows)):
        atomic_write_json(opened, sealed)
        ledger_append(pack, "open", {"key_sha256": pub["key_commitment"], "locked": sorted(locks)})
    elif sha256_json(json.loads(opened.read_text("utf-8"))) != sha256_json(sealed):
        raise JudgeError("the opened key file differs from the sealed key")
    return sealed


def key_roster_rows(key: dict) -> list[dict]:
    return [{"judge": j, "family": f} for j, f in sorted((key.get("roster") or {}).items())]


def tree_files(folder: Path) -> dict[str, str]:
    return {p.relative_to(folder).as_posix(): sha256_file(p) for p in sorted(folder.rglob("*")) if p.is_file()}


# ---- the pass check -------------------------------------------------------------------------------
def check_pack(pack: Path, *, candidate_path: Path | None = None, active: dict[str, list[str]] | None = None,
               modality_ok: dict[str, set[str]] | None = None, registry: dict[str, dict] | None = None) -> dict:
    """The pass rule of SPEC 6.3, computed from bytes. Returns a verdict document; `passed` is the only
    bit that matters and every failure is listed in `failures`. Removing a ballot, changing the candidate
    (here or in the pack), a tie, a missing score or fewer than three families all fail.

    candidate_path: the real shipped asset; when given its digest must equal the key's candidate digest.
    active: {type: [judge ids]} from the latest calibration; a ballot from a judge not active fails.
    modality_ok: {judge: {modalities}} from the probe; a ballot whose modality the judge never proved fails.
    registry: the current judge registry; a roster family that differs from it fails.
    """
    pack = Path(pack)
    pub = load_pack(pack)
    failures: list[str] = []
    rows = ledger_read(pack)
    ok, why = ledger_verify(rows)
    if not ok:
        return {"passed": False, "pack_id": pub["pack_id"], "failures": [f"ledger: {why}"], "judges": {}}
    try:
        key = open_key(pack)                 # verifies roster, locks, MACs, folders and ballots before it returns
    except KeySealed as exc:
        return {"passed": False, "pack_id": pub["pack_id"], "failures": [str(exc)], "judges": {}, "sealed": True}
    except (JudgeError, OSError, ValueError, KeyError) as exc:
        return {"passed": False, "pack_id": pub["pack_id"], "failures": [f"key: {exc}"], "judges": {}}

    roster = key.get("roster")
    if roster != {e["judge"]: e["family"] for e in pub["expected_judges"]}:
        failures.append("roster: the judges and families in pack.json differ from the roster sealed at pack time")
    if pub.get("judge_pack_sha256") != sealed_pack_hashes(pack, key, rows):
        failures.append("pack.json: the judge folder hashes differ from the hashes sealed at pack time")
    if registry is not None:
        for jid, fam in (roster or {}).items():
            if jid not in registry or registry[jid]["family"] != fam:
                failures.append(f"roster: {jid} is in family {fam!r} in the pack but {registry.get(jid, {}).get('family')!r} "
                                "in the registry now")
    if sorted(key["items"]) != sorted(ROLES_PACK):
        failures.append(f"roles: a pack needs exactly {list(ROLES_PACK)}, found {sorted(key['items'])}")
    cand_role = key["candidate_role"]
    cand = key["items"][cand_role]
    # the candidate bytes: key, staged copy in the escrow, real file
    staged = stage_dir(pub["pack_id"]) / "items" / cand_role
    src_rel = cand.get("source_path")
    if candidate_path is not None:
        cp = Path(candidate_path)
        if not cp.exists():
            failures.append(f"candidate: {cp} does not exist")
        elif source_digest(cp) != cand["source_sha256"]:
            failures.append("candidate: the shipped asset's hash differs from the hash that was judged")
    elif src_rel:
        sp = root() / src_rel
        if not sp.exists():
            failures.append(f"candidate: the source {src_rel} no longer exists; pass --candidate with the shipped asset")
        elif source_digest(sp) != cand["source_sha256"]:
            failures.append("candidate: the source file changed after it was judged (hash differs)")
    else:
        failures.append("candidate: no source path recorded; pass --candidate with the shipped asset")
    if staged.is_dir() and tree_files(staged) != cand["shown"]:
        failures.append("candidate: the staged candidate copy differs from the hash recorded at pack time")

    families = set()
    verdicts: dict[str, Any] = {}
    locks = locked_judges(pack)
    for e in key_roster_rows(key):
        jid, fam = e["judge"], e["family"]
        jv: dict[str, Any] = {"family": fam, "failures": []}
        verdicts[jid] = jv
        jf = jv["failures"]
        bp = pack / "ballots" / f"{jid}.json"
        if jid not in locks or not bp.is_file():
            jf.append("no ballot (missing data fails)")
            continue
        ballot = json.loads(bp.read_text("utf-8"))
        if sha256_json(ballot) != locks[jid]:
            jf.append("ballot bytes changed after the lock")
            continue
        jdir = pack / "judges" / jid
        sealed_hash = sealed_pack_hashes(pack, key, rows).get(jid)
        if pack_sha256(jdir) != sealed_hash or ballot["pack_sha256"] != sealed_hash:
            jf.append("the pack this judge saw has a different hash than the one sealed at pack time")
        labels = key["labels"][jid]                     # label -> role
        # every labelled item must be the very bytes the key commits to for that role (the candidate in
        # particular): a judge folder edited together with its public hash fails here
        for lab, role in labels.items():
            if tree_files(jdir / "items" / lab) != key["items"][role]["shown"]:
                jf.append(f"item {lab} is not the item the key commits to for its role")
                break
        if sha256_bytes((jdir / "brief.md").read_bytes()) != key["brief_sha256"]:
            jf.append("the brief this judge saw differs from the sealed brief")
        role_label = {r: l for l, r in labels.items()}
        errs = validate_ballot(ballot, labels=list(labels), extents=extents_for_judge(jdir))
        if errs:
            jf.append("ballot invalid: " + errs[0])
            continue
        means = ballot_means(ballot)
        by_role = {labels[l]: m for l, m in means.items()}
        cl = role_label[cand_role]
        cs = ballot["items"][cl]["scores"]
        jv["candidate_mean"] = means[cl]
        jv["scores_by_role"] = {r: m for r, m in sorted(by_role.items())}
        jv["candidate_dimensions"] = cs
        if means[cl] < PASS_RULE["judge_mean_min"]:
            jf.append(f"mean {means[cl]} is below {PASS_RULE['judge_mean_min']}")
        low = [d for d in DIMENSIONS if cs[d] < PASS_RULE["dimension_min"]]
        if low:
            jf.append("dimension below 4: " + ", ".join(low))
        others = [r for r in labels.values() if r != cand_role]
        for r in others:
            if not means[cl] > by_role[r]:
                jf.append(f"candidate does not strictly beat {r} ({means[cl]} vs {by_role[r]})")
        if ballot["ranking"][0] != cl:
            jf.append("candidate is not ranked first in the forced choice")
        elif any(ballot["ranking"].index(role_label[r]) < ballot["ranking"].index(cl) for r in others):
            jf.append("candidate is not ranked above every other item")
        if active is not None and jid not in set(active.get(pub["type"], [])):
            jf.append(f"{jid} is not an active (calibrated) judge for {pub['type']}")
        if modality_ok is not None and pub["modality"] not in modality_ok.get(jid, set()):
            jf.append(f"{jid} has not proven it accepts {pub['modality']}")
        consumed = (ballot.get("inputs_consumed") or {}).get("modality")
        if consumed != pub["modality"]:
            jf.append("the ballot does not record the modality it consumed")
        if not jf:
            families.add(fam)
        jv["passed"] = not jf
    for jid, jv in verdicts.items():
        jv.setdefault("passed", False)
        if jv["failures"]:
            jv["passed"] = False
        for f in jv["failures"]:
            failures.append(f"{jid}: {f}")
    if len(families) < PASS_RULE["min_families"]:
        failures.append(f"only {len(families)} family(ies) passed; at least {PASS_RULE['min_families']} are needed")
    return {"passed": not failures, "pack_id": pub["pack_id"], "type": pub["type"], "modality": pub["modality"],
            "families_passed": sorted(families), "judges": verdicts, "failures": failures,
            "candidate_sha256": cand["source_sha256"], "rule": PASS_RULE}
