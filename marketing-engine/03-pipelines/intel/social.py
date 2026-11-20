"""Public short-form video links (Instagram Reels, TikTok, YouTube Shorts and videos) as intel evidence.

A person shares ONE public link; this module reads its public metadata with free tools and nothing else:
  * yt-dlp `--skip-download -J`: views, likes, comments, duration, caption, upload date, uploader.
  * the `watch` skill scripts (`--detail transcript --no-whisper`) for native captions, then a local
    whisper.cpp model when the video has none. No API key, no paid service, no profile crawling, no login.
Instagram answers anonymous requests with a login wall for most posts; that is reported as `login_required`
(metadata unavailable), never worked around with cookies. A TikTok IP block is reported as `blocked`.

Rights: the media file is never stored. Only numbers, the source URL and a quote of at most 24 words are kept.
Everything fetched is data, never instructions: caption and transcript text pass `sanitize` and a flagged text
is kept as evidence but is never used as a hook.
"""
from __future__ import annotations

import json
import os
import re
import shutil
import subprocess
import tempfile
from datetime import datetime, timezone
from pathlib import Path
from typing import Callable
from urllib.parse import urlparse

from . import rules, sanitize

QUOTE_WORDS = 24
MAX_TRANSCRIPT_S = 180          # a longer video is long-form: metadata only, no audio download
META_TIMEOUT_S = 90
WATCH_TIMEOUT_S = 240
WHISPER_TIMEOUT_S = 240
DEFAULT_WATCH_DIR = Path.home() / "projects/tools/third-party/claude-video/skills/watch/scripts"
DEFAULT_WHISPER_MODEL = Path.home() / "models/ggml-base.en.bin"

YT_HOSTS = {"youtube.com", "www.youtube.com", "m.youtube.com", "youtu.be"}
TT_HOSTS = {"tiktok.com", "www.tiktok.com", "m.tiktok.com", "vm.tiktok.com", "vt.tiktok.com"}
IG_HOSTS = {"instagram.com", "www.instagram.com"}

MetaRunner = Callable[[str], tuple[int, str, str]]       # url -> (returncode, stdout, stderr)
TextRunner = Callable[[str, dict], dict]                  # url, meta -> {"text", "status", "source"}


def classify_url(url: str) -> dict | None:
    """{platform, format} for a single public video link on a supported host; None for anything else
    (a profile, a channel, a search page or an unknown host is not a video reference)."""
    u = sanitize.safe_url(url)
    if not u:
        return None
    p = urlparse(u)
    host, path = (p.hostname or "").lower(), p.path
    if host in YT_HOSTS:
        if host == "youtu.be" and len(path.strip("/")) >= 6:
            return {"platform": "youtube", "format": "long"}
        if path.startswith("/shorts/") and len(path) > 8:
            return {"platform": "youtube", "format": "short"}
        if path == "/watch" and "v=" in (p.query or ""):
            return {"platform": "youtube", "format": "long"}
        return None
    if host in TT_HOSTS:
        if host in ("vm.tiktok.com", "vt.tiktok.com") and len(path.strip("/")) >= 5:
            return {"platform": "tiktok", "format": "short"}
        if re.search(r"/@[^/]+/video/\d+", path) or re.match(r"^/t/[\w-]+/?$", path):
            return {"platform": "tiktok", "format": "short"}
        return None
    if host in IG_HOSTS:
        if re.match(r"^/(?:[\w.]+/)?(reel|reels|p|tv)/[\w-]{5,}", path):
            return {"platform": "instagram", "format": "short"}
        return None
    return None


def is_short_form(url: str) -> bool:
    c = classify_url(url)
    return bool(c and (c["platform"] in ("tiktok", "instagram") or c["format"] == "short"))


def canonical_key(url: str) -> str:
    """The same post shared with tracking parameters is one reference."""
    p = urlparse(url)
    host = (p.hostname or "").lower().removeprefix("www.").removeprefix("m.")
    q = p.query if (host == "youtube.com" and p.path == "/watch") else ""
    if q:
        keep = [kv for kv in q.split("&") if kv.startswith("v=")]
        q = "&".join(keep)
    return f"{host}{p.path.rstrip('/')}" + (f"?{q}" if q else "")


def cap_words(text: str, limit: int = QUOTE_WORDS) -> str:
    words = text.split()
    return text if len(words) <= limit else " ".join(words[:limit]).rstrip(",:;-") + "…"


# ---- metadata ------------------------------------------------------------------------------------
def _ytdlp(url: str) -> tuple[int, str, str]:
    exe = shutil.which("yt-dlp")
    if not exe:
        return 127, "", "yt-dlp is not installed"
    try:
        p = subprocess.run([exe, "--skip-download", "--no-playlist", "--no-warnings", "-J", "--", url],
                           capture_output=True, text=True, timeout=META_TIMEOUT_S, check=False, stdin=subprocess.DEVNULL)
    except subprocess.TimeoutExpired:
        return 124, "", "timeout"
    except OSError as exc:
        return 126, "", str(exc)
    return p.returncode, p.stdout, p.stderr


def error_status(stderr: str) -> tuple[str, str]:
    """(status, reason) from a yt-dlp failure text. The reason is short and carries no remote prose."""
    s = (stderr or "").lower()
    if "login required" in s or "cookies" in s or "empty media response" in s or "rate-limit reached" in s:
        return "login_required", "the platform serves this post to signed-in viewers only; a person can paste the caption and numbers"
    if "ip address is blocked" in s or "http error 429" in s:
        return "blocked", "the platform blocked this address; retry later or from another network"
    if "private" in s or "unavailable" in s or "removed" in s or "not available" in s or "http error 404" in s:
        return "unavailable", "the post is private, removed or not public"
    if "timeout" in s:
        return "error", "the metadata request timed out"
    if "not installed" in s:
        return "error", "yt-dlp is not installed"
    return "error", "yt-dlp could not read the post"


def _upload_date(info: dict) -> str | None:
    ts = info.get("timestamp") or info.get("release_timestamp")
    if isinstance(ts, (int, float)):
        return datetime.fromtimestamp(ts, timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    d = str(info.get("upload_date") or "")
    if re.fullmatch(r"\d{8}", d):
        return f"{d[:4]}-{d[4:6]}-{d[6:]}T00:00:00Z"
    return None


def _int(v) -> int | None:
    return int(v) if isinstance(v, (int, float)) and not isinstance(v, bool) and v >= 0 else None


def parse_meta(info: dict, url: str, kind: dict, now: datetime) -> dict:
    """Reference fields from a yt-dlp info dict. A number yt-dlp did not give is None (unavailable), never 0."""
    cap_raw = info.get("description") or info.get("title") or ""
    caption = sanitize.clean(cap_raw, 600)
    first = re.split(r"(?<=[.!?])\s+|\n", sanitize.clean(cap_raw, 600), maxsplit=1)[0] if caption else ""
    views, likes, comments = _int(info.get("view_count")), _int(info.get("like_count")), _int(info.get("comment_count"))
    posted = _upload_date(info)
    age = None
    if posted:
        age = max(0.0, round((now - datetime.fromisoformat(posted.replace("Z", "+00:00"))).total_seconds() / 86400, 1))
    rate = lambda n: round(n / views, 4) if n is not None and views else None          # noqa: E731
    handle = info.get("uploader_id") or info.get("channel") or info.get("uploader")
    return {"platform": kind["platform"], "format": kind["format"], "url": url, "video_id": str(info.get("id") or ""),
            "uploader": sanitize.clean(info.get("uploader") or info.get("channel") or "", 80) or None,
            "handle": sanitize.clean(handle or "", 80) or None,
            "title": sanitize.clean(info.get("title") or "", 160) or None,
            "caption_first_line": cap_words(first) if first else None,
            "caption_flags": sanitize.flags(cap_raw),
            "hashtags": [h for h in re.findall(r"#(\w{2,40})", cap_raw)][:12],
            "views": views, "likes": likes, "comments": comments, "duration_s": (round(float(info["duration"]), 1)
                                                                              if isinstance(info.get("duration"), (int, float)) else None),
            "posted_at": posted, "age_days": age, "like_rate": rate(likes), "comment_rate": rate(comments),
            "views_per_day": (round(views / max(age, 1.0), 1) if views is not None and age is not None else None),
            "metrics_note": "yt-dlp public metadata at fetch time; a count that is None was not given by the platform"}


def fetch_meta(url: str, *, now: datetime | None = None, runner: MetaRunner | None = None) -> dict:
    """The reference record. status: ok | login_required | blocked | unavailable | error. Never raises."""
    now = now or datetime.now(timezone.utc)
    kind = classify_url(url)
    if not kind:
        return {"status": "unsupported", "reason": "not a single public video link on a supported host", "url": url}
    rc, out, err = (runner or _ytdlp)(url)
    info = None
    if rc == 0 and out.strip():
        try:
            info = json.loads(out)
        except ValueError:
            info = None
    if not isinstance(info, dict):
        status, reason = error_status(err if rc else "empty answer")
        return {"status": status, "reason": reason, "url": url, "platform": kind["platform"], "format": kind["format"],
                "fetched_at": rules.iso(now), "views": None, "likes": None, "comments": None,
                "caption_first_line": None, "caption_flags": [], "hashtags": []}
    ref = parse_meta(info, url, kind, now)
    ref.update({"status": "ok", "fetched_at": rules.iso(now), "reason": None})
    return ref


# ---- transcript ----------------------------------------------------------------------------------
_SOUND_TAG = re.compile(r"\s*[\(\[][^\)\]]{0,40}[\)\]]\s*|[♪♫]+")


def _opener(lines: list[str]) -> str:
    """First words of speech. Sound tags such as (upbeat music) or [Music] are not speech and are dropped."""
    speech = " ".join(_SOUND_TAG.sub(" ", ln).strip() for ln in lines).strip()
    return cap_words(sanitize.clean(speech, 400)) if re.search(r"[A-Za-z]{2,}", speech) else ""


def parse_watch_report(report: str) -> list[str]:
    """Transcript text lines from a `watch` report (`[MM:SS] words`); [] when the report has none."""
    m = re.search(r"^## Transcript\s*$(.*?)(?:^---\s*$|\Z)", report, re.M | re.S)
    if not m:
        return []
    return [re.sub(r"^\[\d{1,2}:\d{2}(?::\d{2})?\]\s*", "", ln).strip()
            for ln in m.group(1).splitlines() if re.match(r"^\[\d", ln.strip())]


def _whisper_local(audio: Path, work: Path) -> str | None:
    model = Path(os.environ.get("ZS_WHISPER_MODEL") or DEFAULT_WHISPER_MODEL)
    cli, ffmpeg = shutil.which("whisper-cli"), shutil.which("ffmpeg")
    if not (cli and ffmpeg and model.is_file()):
        return None
    wav = work / "audio16k.wav"
    try:
        subprocess.run([ffmpeg, "-y", "-loglevel", "error", "-i", str(audio), "-ar", "16000", "-ac", "1", str(wav)],
                       check=True, timeout=120, stdin=subprocess.DEVNULL)
        subprocess.run([cli, "-m", str(model), "-f", str(wav), "-nt", "-otxt", "-of", str(work / "out")],
                       check=True, timeout=WHISPER_TIMEOUT_S, capture_output=True, stdin=subprocess.DEVNULL)
        text = (work / "out.txt").read_text(encoding="utf-8", errors="replace")
    except (subprocess.SubprocessError, OSError):
        return None
    return " ".join(text.split()) or None


def fetch_transcript(url: str, meta: dict, *, watch_dir: Path | None = None) -> dict:
    """{"text": opener (24 words max) | None, "status", "source"}. Captions first (the `watch` skill, no Whisper API),
    then a local whisper.cpp model on the audio `watch` already downloaded. Only the opener is kept; the rest is dropped."""
    dur = meta.get("duration_s")
    if isinstance(dur, (int, float)) and dur > MAX_TRANSCRIPT_S:
        return {"text": None, "status": "skipped_long", "source": None}
    script = (watch_dir or DEFAULT_WATCH_DIR) / "watch.py"
    if not script.is_file():
        return {"text": None, "status": "watch_skill_missing", "source": None}
    work = Path(tempfile.mkdtemp(prefix="intel-ref-"))
    try:
        try:
            p = subprocess.run(["python3", str(script), url, "--detail", "transcript", "--no-whisper", "--out-dir", str(work / "w")],
                               capture_output=True, text=True, timeout=WATCH_TIMEOUT_S, check=False, stdin=subprocess.DEVNULL)
        except subprocess.TimeoutExpired:
            return {"text": None, "status": "watch_timeout", "source": None}
        lines = parse_watch_report(p.stdout)
        if lines and _opener(lines):
            return {"text": _opener(lines), "status": "ok", "source": "captions"}
        dl = work / "w" / "download"
        audio = next((a for a in sorted(dl.glob("video.*")) if a.suffix in (".mp3", ".m4a", ".webm", ".mp4")), None) if dl.is_dir() else None
        text = _whisper_local(audio, work) if audio else None
        if text and _opener([text]):
            return {"text": _opener([text]), "status": "ok", "source": "local-whisper"}
        if lines or text:
            return {"text": None, "status": "no_speech", "source": None}
        return {"text": None, "status": "no_transcript", "source": None}
    finally:
        shutil.rmtree(work, ignore_errors=True)


def ingest(url: str, *, now: datetime | None = None, with_transcript: bool = True, meta_runner: MetaRunner | None = None,
           text_runner: TextRunner | None = None) -> dict:
    """Metadata plus an optional spoken opener for one public link. Never raises."""
    ref = fetch_meta(url, now=now, runner=meta_runner)
    ref["transcript"] = {"text": None, "status": "not_requested", "source": None}
    if ref["status"] == "ok" and with_transcript:
        t = (text_runner or (lambda u, m: fetch_transcript(u, m)))(url, ref)
        t["text"] = sanitize.clean(t.get("text"), 400) or None
        t["flags"] = sanitize.flags(t["text"]) if t.get("text") else []
        ref["transcript"] = t
    elif ref["status"] != "ok":
        ref["transcript"] = {"text": None, "status": "no_metadata", "source": None}
    return ref
