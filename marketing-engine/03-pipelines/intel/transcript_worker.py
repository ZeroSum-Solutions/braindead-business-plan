"""Child process for sources.fetch_transcripts. Reads video ids on stdin, prints one JSON line
{id: {"text": str|null, "status": str}}. Runs under `uv run --with youtube-transcript-api==1.2.5`.
Captions only; nothing is downloaded or stored here. The status says why a video has no text:
ok, ip_blocked, rate_limited, captions_disabled, no_transcript, video_unavailable, skipped_after_block, error:<Name>."""
import json
import sys
import time

from youtube_transcript_api import YouTubeTranscriptApi

BLOCKED = ("IpBlocked", "RequestBlocked")
STATUS = {"TranscriptsDisabled": "captions_disabled", "NoTranscriptFound": "no_transcript", "VideoUnavailable": "video_unavailable",
          "VideoUnplayable": "video_unavailable", "TooManyRequests": "rate_limited", "IpBlocked": "ip_blocked",
          "RequestBlocked": "ip_blocked", "AgeRestricted": "video_unavailable"}


def status_of(exc: Exception) -> str:
    name = type(exc).__name__
    return STATUS.get(name, f"error:{name}")


ids = [l.strip() for l in sys.stdin if l.strip()]
api = YouTubeTranscriptApi()
out = {}
blocked_run = 0
for vid in ids:
    if blocked_run >= 3:                                   # YouTube refuses this address: stop asking, say so
        out[vid] = {"text": None, "status": "skipped_after_block"}
        continue
    text, status = None, "ok"
    for attempt in range(2):
        try:
            snippets = api.fetch(vid, languages=["en", "en-US", "en-GB"]).to_raw_data()
            text = " ".join(s["text"].replace("\n", " ") for s in snippets).strip() or None
            status = "ok" if text else "no_transcript"
            break
        except Exception as exc:  # captions off, blocked, or rate limited
            status = status_of(exc)
            if status in ("rate_limited", "ip_blocked") and attempt == 0:
                time.sleep(4)
                continue
            break
    blocked_run = blocked_run + 1 if status in ("ip_blocked", "rate_limited") else 0
    out[vid] = {"text": text, "status": status}
    time.sleep(0.4)
print(json.dumps(out))
