"""Free collection of public post numbers (ZAB-68, audit action 9 / missing item 7).

For a published post with a public URL (YouTube or Shorts, TikTok, Instagram Reel) this reads the public view, like and comment
counts with `yt-dlp --dump-single-json --skip-download` (read-only metadata; no login, no cookies, no money) at the 24h, 48h and 7d
windows and stores them as one `public_ytdlp` reading per post and window.

Rules:
  * one public reading per post and window: the first one inside the window is kept and the run does not poll again, so a
    re-run never creates two numbers that differ only because views grew;
  * a count the platform did not give is "unavailable", never zero (YouTube hides comment counts on some videos);
  * hold, average watch time, saves and follows are never read from a public page: they stay unavailable;
  * a platform that blocks the read (TikTok and Instagram answer a script with a block or a login wall) gives ONE specific capture
    request for Devin per post and window, written to `07-outputs/measure/capture-requests/`. If the window passes with no reading,
    `close_windows` writes the "missed" row and the request is marked missed;
  * a fixture or synthetic post is never fetched in the live store, and a rehearsal store is never fetched at all.
"""
from __future__ import annotations

import json
import re
import shutil
import subprocess
from dataclasses import dataclass
from datetime import datetime, timedelta, timezone
from pathlib import Path
from urllib.parse import parse_qs, urlparse

from _lib import envsafe, paths
from _lib.data import Store

from . import fixtures
from . import store as mstore
from .definitions import TOLERANCE_H, WINDOWS
from .normalise import ParseError, Reading, count_cell, finish
from .windows import age_hours, classify, iso, parse_ts, valid_ts

PUBLIC_SOURCE = "public_ytdlp"
PLATFORM_OF_HOST = (("youtube.com", "youtube"), ("youtu.be", "youtube"), ("tiktok.com", "tiktok"), ("instagram.com", "instagram"))
#: when a read fails for a passing reason, the window gets a capture request only when this many hours or fewer are left
LAST_CHANCE_H = 3.0
ALTERNATIVE = "A CSV export of the content table also works (`--kind tiktok_studio_csv` for TikTok Studio)."


class FetchError(Exception):
    """A public read failed. `kind`: blocked (the platform refuses a script), not_found, transient (network, timeout, tool)."""

    def __init__(self, kind: str, message: str):
        super().__init__(message)
        self.kind = kind
        self.message = message


def parse_post_url(url) -> tuple[str, str] | None:
    """(platform, native id) from a public post URL, or None when the URL names no single post (short links, profiles)."""
    if not isinstance(url, str):
        return None
    try:
        u = urlparse(url.strip())
    except ValueError:
        return None
    host = (u.hostname or "").lower()
    plat = next((p for h, p in PLATFORM_OF_HOST if host == h or host.endswith("." + h)), None)
    if u.scheme not in ("http", "https") or plat is None:
        return None
    segs = [s for s in u.path.split("/") if s]
    if plat == "youtube":
        if host.endswith("youtu.be"):
            vid = segs[0] if segs else None
        elif segs[:1] in (["shorts"], ["live"], ["embed"], ["v"]) and len(segs) > 1:
            vid = segs[1]
        else:
            vid = (parse_qs(u.query).get("v") or [None])[0]
        return ("youtube", vid) if vid and re.fullmatch(r"[A-Za-z0-9_-]{11}", vid) else None
    if plat == "tiktok":
        m = re.fullmatch(r"/@[^/]+/video/(\d{8,25})/?", u.path)
        return ("tiktok", m.group(1)) if m else None
    for i, s in enumerate(segs[:-1]):
        if s in ("reel", "reels", "p", "tv") and re.fullmatch(r"[A-Za-z0-9_-]{5,20}", segs[i + 1]):
            return ("instagram", segs[i + 1])
    return None


# ---- the read --------------------------------------------------------------------------------------
def _ytdlp_path() -> str | None:
    return shutil.which("yt-dlp") or next((p for p in ("/opt/homebrew/bin/yt-dlp", "/usr/local/bin/yt-dlp") if Path(p).exists()), None)


def default_runner(url: str, timeout: float = 90.0) -> tuple[int, str, str]:
    exe = _ytdlp_path()
    if not exe:
        raise FetchError("transient", "yt-dlp is not installed on this machine")
    argv = [exe, "--skip-download", "--no-warnings", "--no-playlist", "--no-cache-dir", "--socket-timeout", "20",
            "--dump-single-json", url]
    try:
        p = subprocess.run(argv, capture_output=True, text=True, timeout=timeout, stdin=subprocess.DEVNULL, env=envsafe.tool_env())
    except subprocess.TimeoutExpired:
        raise FetchError("transient", f"yt-dlp timed out after {timeout:.0f}s") from None
    except OSError as e:
        raise FetchError("transient", f"yt-dlp could not start: {e}") from None
    return p.returncode, p.stdout, p.stderr


_BLOCKED = re.compile(r"(ip address is blocked|login required|log in|sign in|empty media response|rate[- ]limit|http error 429|"
                      r"too many requests|private|confirm you.re not a bot|age[- ]restricted|requires authentication|cookies)", re.I)
_GONE = re.compile(r"(video unavailable|has been removed|does not exist|no longer available|http error 404|not found|deleted)", re.I)


def classify_failure(stderr: str) -> str:
    s = stderr or ""
    if _GONE.search(s) and not _BLOCKED.search(s):
        return "not_found"
    if _BLOCKED.search(s):
        return "blocked"
    return "transient"


def fetch_metadata(url: str, *, runner=None) -> dict:
    """Public metadata of one post. Raises FetchError. `runner(url) -> (returncode, stdout, stderr)` is the test seam."""
    code, out, err = (runner or default_runner)(url)
    if code != 0 or not (out or "").strip() or out.strip() == "null":
        msg = " ".join((err or "").split())[:300] or f"yt-dlp exited {code} with no output"
        raise FetchError(classify_failure(err), msg)
    try:
        meta = json.loads(out)
    except json.JSONDecodeError:
        raise FetchError("transient", "yt-dlp output was not JSON") from None
    if not isinstance(meta, dict):
        raise FetchError("transient", "yt-dlp output was not a JSON object")
    return meta


def _count(meta: dict, key: str, what: str) -> dict | None:
    v = meta.get(key)
    if v is None:
        return None
    try:
        return count_cell(v, key, what)
    except ParseError:
        return None


def reading_from_metadata(meta: dict, *, platform: str, native_id: str, captured_at: str) -> Reading:
    """One public reading. Views fill the `views` metric; likes and comments go to `extra` as full cells (numerator, denominator,
    field). Everything the public page cannot give is unavailable with a reason."""
    r = Reading(native_id, platform, captured_at, PUBLIC_SOURCE, "UTC", "lifetime to capture (public page count)", origin="yt-dlp")
    views = _count(meta, "view_count", "views")
    if views:
        r.values["views"] = views
    for name, key in (("likes", "like_count"), ("comments", "comment_count")):
        c = _count(meta, key, name)
        if c:
            r.extra[name] = c
        else:
            r.extra[name] = {"value": None, "status": "unavailable", "reason": "the platform did not show this count"}
    ts = meta.get("timestamp") or meta.get("release_timestamp")
    if isinstance(ts, (int, float)) and not isinstance(ts, bool):
        r.extra["platform_upload_ts"] = iso(datetime.fromtimestamp(ts, timezone.utc))
    r.extra["extractor"] = meta.get("extractor_key") or meta.get("extractor")
    why = "a public page does not show it; it needs the platform's own analytics"
    for m in ("three_sec_hold", "avg_watch_s", "saves", "follows", "sends"):
        r.unavailable[m] = why
    if "views" not in r.values:
        r.unavailable["views"] = "the platform did not show a view count"
    return finish(r)


# ---- capture requests ------------------------------------------------------------------------------
def requests_dir(root: Path | None = None) -> Path:
    return (root or paths.engine_root()) / "07-outputs" / "measure" / "capture-requests"


def _request_name(post_id: str, window: str) -> str:
    return f"{post_id}-{window}"


def request_text(post: dict, window: str, failure: FetchError, opens: datetime, closes: datetime) -> str:
    plat = post["platform"]
    where = {"tiktok": "TikTok Studio, Analytics, this video (or a CSV export of the content table)",
             "instagram": "Instagram, Professional dashboard, Insights for this reel",
             "youtube": "YouTube Studio, Analytics, this video"}.get(plat, "the platform's own analytics")
    return (f"Capture request: {plat} post {post['id']}, {window} window.\n"
            f"Post: {post.get('url')}\n"
            f"Read it between {iso(opens)} and {iso(closes)} (UTC). After that the {window} reading is marked missed and is never back-filled.\n"
            f"Why a script cannot: {failure.message}\n"
            f"Do: open {where}. Screenshot the numbers with the time visible: views, likes, comments, shares, saves, average watch time, "
            f"follows (and the skip rate or 3-second hold if the page shows it).\n"
            f"Then: save the screenshot, and run `bin/engine measure import --file <record.json> --kind manual_screenshot`; "
            f"a template is in the .json next to this note. {ALTERNATIVE}")


def write_capture_request(post: dict, window: str, failure: FetchError, now: datetime, *, root: Path | None = None) -> dict:
    """One request per post and window. Re-written only to change its state, never duplicated."""
    posted = parse_ts(post["posted_at"])
    opens, closes = posted + timedelta(hours=WINDOWS[window]), posted + timedelta(hours=WINDOWS[window] + TOLERANCE_H[window])
    d = requests_dir(root)
    d.mkdir(parents=True, exist_ok=True)
    stem = d / _request_name(post["id"], window)
    nid = (post.get("data") or {}).get("native_id")
    doc = {"post_id": post["id"], "platform": post["platform"], "url": post.get("url"), "window": window, "status": "open",
           "opens_at": iso(opens), "closes_at": iso(closes), "first_requested_at": iso(now), "failure_kind": failure.kind,
           "failure": failure.message, "ask": request_text(post, window, failure, opens, closes),
           "import_template": {"records": [{"native_id": nid, "platform": post["platform"], "captured_at": "<ISO time of the screenshot, e.g. 2026-11-20T18:05:00Z>",
                                            "timezone": "<IANA name, e.g. America/Los_Angeles>", "native_window": "as shown in the screenshot",
                                            "screenshot_ref": "<path or name of the screenshot>",
                                            "confirmation": {"mode": "human", "confirmed": True, "ref": "<who read it, and when>"},
                                            "fields": {"views": None, "sends": None, "saves": None, "follows": None,
                                                       "three_sec_hold": None, "avg_watch_s": None}}]}}
    path = stem.with_suffix(".json")
    if path.exists():
        try:
            old = json.loads(path.read_text(encoding="utf-8"))
            if old.get("status") == "open":
                doc["first_requested_at"] = old.get("first_requested_at", doc["first_requested_at"])
        except (OSError, ValueError):
            pass
    path.write_text(json.dumps(doc, indent=1, sort_keys=True) + "\n", encoding="utf-8")
    stem.with_suffix(".md").write_text(doc["ask"] + "\n", encoding="utf-8")
    return {"path": str(path), "post": post["id"], "window": window, "status": "open", "closes_at": doc["closes_at"], "ask": doc["ask"]}


def settle_requests(store: Store, now: datetime, *, root: Path | None = None) -> list[dict]:
    """Mark a request fulfilled when its window holds a reading, or missed when the window is over with none."""
    d = requests_dir(root)
    out = []
    if not d.is_dir():
        return out
    snaps = None
    for f in sorted(d.glob("*.json")):
        try:
            doc = json.loads(f.read_text(encoding="utf-8"))
        except (OSError, ValueError):
            continue
        if doc.get("status") != "open":
            continue
        snaps = snaps if snaps is not None else mstore.snapshots(store, rehearsal=False, now=now)
        state = ((snaps.get(doc.get("post_id")) or {}).get(doc.get("window")) or {}).get("state")
        new = "fulfilled" if state in ("ok", "disputed") else "missed" if state == "missed" or now > parse_ts(doc["closes_at"]) else None
        if new:
            doc["status"], doc["settled_at"] = new, iso(now)
            f.write_text(json.dumps(doc, indent=1, sort_keys=True) + "\n", encoding="utf-8")
            out.append({"post": doc["post_id"], "window": doc["window"], "status": new, "path": str(f)})
    return out


# ---- the daily step --------------------------------------------------------------------------------
@dataclass
class Plan:
    post: dict
    window: str
    age_h: float
    left_h: float


def due_reads(store: Store, now: datetime) -> list[Plan]:
    """Live posts with a window that is open for reading right now and holds no ok reading yet."""
    snaps = mstore.snapshots(store, rehearsal=False, now=now)
    plans = []
    for p in fixtures.live_posts(store):
        if not valid_ts(p.get("posted_at")) or not p.get("url"):
            continue
        age = age_hours(p["posted_at"], iso(now))
        w = classify(age)
        if w is None:
            continue
        state = ((snaps.get(p["id"]) or {}).get(w) or {}).get("state")
        if state in ("ok", "disputed"):
            continue
        plans.append(Plan(p, w, age, WINDOWS[w] + TOLERANCE_H[w] - age))
    return plans


def collect_due(store: Store, now: datetime, *, runner=None, root: Path | None = None, run_id: str | None = None,
                notify=None) -> dict:
    """Fetch every due public reading, store it, write capture requests for blocked platforms. Live store only."""
    rep = {"attempted": 0, "stored": 0, "blocked": [], "failed": [], "capture_requests": [], "skipped": []}
    for p in fixtures.live_posts(store):
        # a post the engine will not read is said so, never dropped without a word
        if not p.get("url") or parse_post_url(p["url"]) is None:
            if valid_ts(p.get("posted_at")) and classify(age_hours(p["posted_at"], iso(now))) is not None:
                rep["skipped"].append({"post": p["id"], "reason": "the URL names no single public post (short link or profile): give the canonical post URL"})
    for plan in due_reads(store, now):
        p = plan.post
        parsed = parse_post_url(p["url"])
        if parsed is None or parsed[0] != p["platform"]:
            continue
        rep["attempted"] += 1
        try:
            meta = fetch_metadata(p["url"], runner=runner)
        except FetchError as e:
            item = {"post": p["id"], "window": plan.window, "platform": p["platform"], "kind": e.kind, "message": e.message}
            if e.kind == "transient" and plan.left_h > LAST_CHANCE_H:
                rep["failed"].append(item | {"note": "will try again at the next run; the window is still open for "
                                             f"{plan.left_h:.1f}h"})
                continue
            (rep["blocked"] if e.kind == "blocked" else rep["failed"]).append(item)
            req = write_capture_request(p, plan.window, e, now, root=root)
            rep["capture_requests"].append(req)
            if notify:
                notify(req)
            continue
        nid = (p.get("data") or {}).get("native_id") or parsed[1]
        r = reading_from_metadata(meta, platform=p["platform"], native_id=str(nid), captured_at=iso(now))
        up = r.extra.get("platform_upload_ts")
        if up and abs(age_hours(p["posted_at"], up)) > 1.0:
            r.extra["publish_time_mismatch"] = {"post_row_posted_at": p["posted_at"], "platform_upload_ts": up,
                                                "note": "the window uses the post row's time; check it"}
        rep_i = mstore.ingest(store, [r], rehearsal=False, run_id=run_id)
        rep["stored"] += rep_i["written"]
        if rep_i["orphans"]:
            rep["failed"].append({"post": p["id"], "window": plan.window, "kind": "not_stored", "message": rep_i["orphans"][0]["reason"]})
    rep["settled_requests"] = settle_requests(store, now, root=root)
    return rep


def slack_notifier(zs_slack: str | None = None):
    """Post a capture request to the internal #agent-inbox channel (allowed: internal, not a real person). Off unless asked."""
    exe = zs_slack or str(Path.home() / "bin" / "zs-slack")

    def send(req: dict) -> None:
        subprocess.run([exe, "--key", f"capture:{req['post']}:{req['window']}", "--every", "86400", "inbox", req["ask"]],
                       capture_output=True, text=True, timeout=60, stdin=subprocess.DEVNULL, check=False)
    return send
