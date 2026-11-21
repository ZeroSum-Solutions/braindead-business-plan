"""Shared helpers of the cut pipeline: paths, the sanitised subprocess, ffprobe, whisper, WAV maths.

Everything runs with the cleaned tool environment (HG4): no API key, token or billed Anthropic or OpenAI variable
reaches ffmpeg, whisper-cli, tesseract or HyperFrames. Standard library only: heavy pixel work goes to a `uv run
--with pillow` child (see draw_worker.py).
"""
from __future__ import annotations

import array
import glob
import json
import math
import os
import re
import shutil
import subprocess
import wave
from pathlib import Path

from _lib import envsafe
from _lib.hashing import sha256_file
from _lib.paths import engine_root

FPS = 30
W, H = 1080, 1920
HF = "hyperframes@0.9.70"
SR = 48000


class CutError(RuntimeError):
    """A pipeline step refused or failed. The message names the step and the number."""


def day_tag(day: int | str) -> str:
    return f"{int(day):02d}"


LANE_ENV = "ZS_CUT_LANE"
DEFAULT_OUT = "acceptance-01"


def lane() -> str | None:
    """The cut lane (`engine cut --lane NAME`, env ZS_CUT_LANE). None is the acceptance lane (the paths below as they
    always were). A named lane keeps real footage apart from the acceptance rehearsal: its raw files, renders and packs
    live under their own folder, so a real Day 1 never touches the rehearsal Day 1."""
    v = os.environ.get(LANE_ENV, "").strip()
    if not v or v == DEFAULT_OUT:
        return None
    if not re.fullmatch(r"[a-z0-9][a-z0-9-]{0,39}", v):
        raise CutError(f"lane {v!r}: use lower-case letters, digits and dashes (at most 40)")
    return v


PRIVATE_LANE = re.compile(r"real-footage(-[a-z0-9-]+)?")
LOCAL_ONLY_ENV = "ZS_CUT_LOCAL_ONLY"


def is_private_source(src_doc: dict) -> bool:
    """Every source that is not the synthetic rehearsal (phone footage, an assembly of phone clips, anything unknown) is a
    person's real recording: it never leaves this computer and never lands in a git-eligible lane."""
    return (src_doc or {}).get("kind") != "internal_rehearsal"


def require_private_lane(what: str) -> str:
    """Real footage lives only in a `real-footage` lane, whose media .gitignore keeps out of git (proxies included)."""
    ln = lane()
    if not ln or not PRIVATE_LANE.fullmatch(ln):
        raise CutError(f"{what}: real footage goes only in a private lane: pass --lane real-footage (or real-footage-<name>); "
                       f"lane {ln or DEFAULT_OUT!r} is git-eligible")
    return ln


class force_local_only:
    """Inside this block the cut sends nothing off this computer (no Jev frame check, no model take choice)."""

    def __enter__(self):
        self._old = os.environ.get(LOCAL_ONLY_ENV)
        os.environ[LOCAL_ONLY_ENV] = "1"
        return self

    def __exit__(self, *exc):
        if self._old is None:
            os.environ.pop(LOCAL_ONLY_ENV, None)
        else:
            os.environ[LOCAL_ONLY_ENV] = self._old
        return False


def raw_dir(day, root: Path | None = None) -> Path:
    base = (root or engine_root()) / "assets" / "raw"
    ln = lane()
    return (base / ln if ln else base) / f"day-{day_tag(day)}"


def work_dir(day, version: int, root: Path | None = None) -> Path:
    base = (root or engine_root()) / "assets" / "renders"
    ln = lane()
    return (base / ln if ln else base) / f"day-{day_tag(day)}" / f"v{version}"


def pack_dir(day, version: int, root: Path | None = None) -> Path:
    return day_out_dir(day, root) / f"v{version}"


def day_out_dir(day, root: Path | None = None) -> Path:
    return (root or engine_root()) / "07-outputs" / (lane() or DEFAULT_OUT) / f"day{day_tag(day)}"


def sh(argv: list[str], *, timeout: float | None = None, check: bool = False, **kw) -> subprocess.CompletedProcess:
    kw.setdefault("capture_output", True)
    kw.setdefault("text", True)
    r = subprocess.run(argv, env=envsafe.tool_env(), timeout=timeout, **kw)
    if check and r.returncode != 0:
        raise CutError(f"{argv[0]} failed (exit {r.returncode}): {(r.stderr or '')[-400:]}")
    return r


def ffmpeg(args: list[str], *, timeout: float | None = 900, check: bool = True) -> subprocess.CompletedProcess:
    return sh(["ffmpeg", "-y", "-hide_banner", "-v", "error", "-nostdin", *args], timeout=timeout, check=check)


def probe(path: str | Path) -> dict:
    r = sh(["ffprobe", "-v", "error", "-show_format", "-show_streams", "-of", "json", str(path)], timeout=60)
    if r.returncode != 0:
        raise CutError(f"ffprobe cannot read {path}: {(r.stderr or '')[-200:]}")
    return json.loads(r.stdout)


def duration(path: str | Path) -> float:
    return float(probe(path)["format"]["duration"])


def tool_versions() -> dict:
    out = {}
    for name, argv, rx in (("ffmpeg", ["ffmpeg", "-version"], r"ffmpeg version (\S+)"),
                           ("ffprobe", ["ffprobe", "-version"], r"ffprobe version (\S+)"),
                           ("tesseract", ["tesseract", "--version"], r"tesseract (\S+)")):
        r = sh(argv, timeout=30)
        m = re.search(rx, (r.stdout or "") + (r.stderr or ""))
        out[name] = m.group(1) if m else "not found"
    real = os.path.realpath(shutil.which("whisper-cli") or "")
    m = re.search(r"whisper\.cpp/([^/]+)/", real)
    out["whisper-cli"] = m.group(1) if m else "not found"
    out["whisper-model"] = "large-v3-turbo"
    out["hyperframes"] = HF.split("@")[1]
    return out


# ---- whisper -------------------------------------------------------------------------------
def whisper_model() -> Path:
    from _lib import versions
    lock = versions.load_lock()
    pat = os.path.expanduser(lock["tools"]["whisper-cli"]["files"][0]["glob"])
    hits = sorted(glob.glob(pat))
    if not hits:
        raise CutError("whisper large-v3-turbo model file not found (see 02-stack/versions.lock.json)")
    return Path(hits[0])


def lexicon_prompt(root: Path | None = None, limit: int = 700) -> str:
    """The whisper initial prompt: lexicon terms, joined, capped. Comment lines are skipped."""
    p = (root or engine_root()) / "05-brand" / "lexicon.txt"
    terms = [t.strip() for t in p.read_text(encoding="utf-8").splitlines() if t.strip() and not t.startswith("#")]
    out = ""
    for t in terms:
        if len(out) + len(t) + 2 > limit:
            break
        out += t + ", "
    return out.rstrip(", ") + "."


def to_wav16(src: Path, dst: Path, *, mono: bool = True) -> Path:
    ffmpeg(["-i", str(src), "-vn", "-ac", "1" if mono else "2", "-ar", "16000", "-c:a", "pcm_s16le", str(dst)])
    return dst


def whisper_words(wav: Path, *, prompt: str = "", workdir: Path | None = None) -> list[dict]:
    """Word list [{w, s, e, p}] in seconds from whisper-cli large-v3-turbo (DTW token timestamps, one word each)."""
    workdir = workdir or wav.parent
    stem = workdir / (wav.stem + ".whisper")
    argv = ["whisper-cli", "-m", str(whisper_model()), "-f", str(wav), "-l", "en", "-ojf", "-of", str(stem),
            "-np", "-nt", "--dtw", "large.v3.turbo", "-sow", "-ml", "1"]
    if prompt:
        argv += ["--prompt", prompt]
    r = sh(argv, timeout=1800)
    js = Path(str(stem) + ".json")
    if r.returncode != 0 or not js.is_file():
        raise CutError(f"whisper-cli failed (exit {r.returncode}): {(r.stderr or '')[-300:]}")
    return parse_whisper_json(json.loads(js.read_text(encoding="utf-8")))


def parse_whisper_json(d: dict) -> list[dict]:
    """One entry per word. The word's span is its first and last real token (the trailing '.' token is what
    whisper stretches over a pause, so it is left out)."""
    words: list[dict] = []
    for seg in d.get("transcription", []):
        toks = [t for t in seg.get("tokens", []) if not t["text"].startswith("[_")]
        text = seg.get("text", "").strip()
        if not text:
            continue
        core = [t for t in toks if re.search(r"[A-Za-z0-9]", t["text"])] or toks
        s = (core[0] if core else seg)["offsets"]["from"] / 1000.0
        e = (core[-1] if core else seg)["offsets"]["to"] / 1000.0
        p = min((t["p"] for t in core), default=0.0)
        words.append({"w": text, "s": round(s, 3), "e": round(max(e, s), 3), "p": round(p, 3)})
    return words


def clamp_words(words: list[dict], sil: list[tuple[float, float]], *, min_len: float = 0.06) -> list[dict]:
    """Step 4: clamp word ends with silencedetect. A word never ends inside a silence and never starts inside one:
    its end is pulled back to the silence start, its start pushed on to the silence end."""
    out = []
    for w in words:
        s, e = w["s"], w["e"]
        for a, b in sil:
            if a < e <= b + 1e-6 and a > s + min_len / 2:
                e = a
            if a - 1e-6 <= s < b and b < e - min_len / 2:
                s = b
        out.append({**w, "s": round(s, 3), "e": round(max(e, s + 0.02), 3)})
    return out


# ---- silence --------------------------------------------------------------------------------
def silences(path: Path, *, noise_db: float = -38.0, min_d: float = 0.12) -> list[tuple[float, float]]:
    r = sh(["ffmpeg", "-nostdin", "-hide_banner", "-i", str(path), "-vn", "-af",
            f"silencedetect=noise={noise_db}dB:d={min_d}", "-f", "null", "-"], timeout=600)
    out, cur = [], None
    for line in (r.stderr or "").splitlines():
        m = re.search(r"silence_start: (-?[\d.]+)", line)
        if m:
            cur = max(0.0, float(m.group(1)))
        m = re.search(r"silence_end: ([\d.]+)", line)
        if m and cur is not None:
            out.append((cur, float(m.group(1))))
            cur = None
    if cur is not None:
        out.append((cur, duration(path)))
    return out


# ---- WAV maths (stdlib) ---------------------------------------------------------------------
def read_wav(path: Path) -> tuple[array.array, int]:
    with wave.open(str(path), "rb") as w:
        if w.getsampwidth() != 2 or w.getnchannels() != 1:
            raise CutError(f"{path.name}: need 16-bit mono WAV")
        a = array.array("h")
        a.frombytes(w.readframes(w.getnframes()))
        return a, w.getframerate()


def write_wav(path: Path, samples, sr: int = SR) -> Path:
    a = samples if isinstance(samples, array.array) else array.array("h", samples)
    with wave.open(str(path), "wb") as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(sr)
        w.writeframes(a.tobytes())
    return path


def rms_db(samples, lo: int = 0, hi: int | None = None) -> float:
    seg = samples[lo:hi]
    if not len(seg):
        return -120.0
    ms = sum(x * x for x in seg) / len(seg)
    return 10 * math.log10(ms / (32768.0 ** 2)) if ms > 0 else -120.0


def gain(samples, db: float) -> array.array:
    k = 10 ** (db / 20.0)
    return array.array("h", (max(-32768, min(32767, int(round(x * k)))) for x in samples))


def lines_to_text(words: list[dict]) -> str:
    return " ".join(w["w"] for w in words)


def norm_word(w: str) -> str:
    return re.sub(r"[^a-z0-9']+", "", w.lower().replace("’", "'"))


def snap(t: float, fps: int = FPS) -> float:
    return round(round(t * fps) / fps, 6)


def jwrite(path: Path, obj) -> Path:
    from _lib.atomic import atomic_write_json
    return atomic_write_json(path, obj)


def jread(path: Path):
    return json.loads(Path(path).read_text(encoding="utf-8"))


CARD_MAX = 70   # end card text, as the end-question schema allows


def ending_text(script: dict) -> str:
    """The end card text: `ending.card` (a verbatim excerpt of the ending line) or the whole ending line."""
    line = next(l for l in script["lines"] if l["id"] == script["ending"]["line"])
    return script["ending"].get("card") or line["text"]


def ending_problem(script: dict) -> str | None:
    """Why the ending cannot be built, or None. The end card holds over the end of the video, so the ending line is the
    last line (a line after it would be spoken under the card); its card text is the line or a verbatim part of it."""
    ids = [l["id"] for l in script["lines"]]
    end = script["ending"].get("line")
    if ids and end != ids[-1]:
        return (f"ending.line {end} is not the last line ({ids[-1]}): the end card would cover the lines after it. "
                f"End on the last line; set ending.card to a part of it when it is longer than {CARD_MAX} characters")
    line = next((l["text"] for l in script["lines"] if l["id"] == end), "")
    card = script["ending"].get("card")
    if card is not None and " ".join(str(card).split()).lower() not in " ".join(line.split()).lower():
        return f"ending.card {card!r} is not words of the ending line {end} as said"
    if len(ending_text(script)) > CARD_MAX:
        return f"the end card text is {len(ending_text(script))} characters (at most {CARD_MAX}): set ending.card to a part of the line"
    return None
