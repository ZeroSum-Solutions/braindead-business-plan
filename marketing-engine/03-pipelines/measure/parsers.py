"""Parsers for the four read paths (SPEC P10). Each returns (readings, errors); a bad record is an error,
never a silent zero. No parser calls a network: a live fetch is a separate, read-only step that writes a
file these parsers read.

  ig_graph_insights   Instagram Graph insights JSON: {"media_id", "captured_at", "timezone", "data": [{"name", "values": [{"value"}]}]}
  youtube_analytics   YouTube Analytics rows: {"video_id", "captured_at", "timezone", "rows": {"views", "averageViewDuration", ...}}
  tiktok_studio_csv   TikTok Studio export (CSV). The export has no capture time or timezone: the caller supplies both.
  manual_screenshot   A screenshot read, confirmed by Jev or a person. An unconfirmed record is refused.
"""
from __future__ import annotations

import csv
import io
import json
import re
from zoneinfo import ZoneInfo, ZoneInfoNotFoundError

from .normalise import (ParseError, Reading, count_cell, finish, hold_cell, mean_watch_cell, num)
from .windows import iso, parse_ts

CONFIRM_MODES = ("jev", "human")        # "fixture" is allowed only for the rehearsal replay


def _ts(v, what: str) -> str:
    if not isinstance(v, str):
        raise ParseError(f"{what} is missing")
    try:
        return iso(parse_ts(v))
    except ValueError as e:
        raise ParseError(f"{what}: {e}") from None


def _tz(v, what: str = "timezone") -> str:
    if not isinstance(v, str) or not v.strip():
        raise ParseError(f"{what} is required: every reading keeps the timezone of its source")
    name = v.strip()
    try:
        ZoneInfo(name)
    except (ZoneInfoNotFoundError, ValueError, OSError):
        raise ParseError(f"{what} {name!r} is not an IANA timezone name (for example America/Los_Angeles or UTC)") from None
    return name


def _collection(doc, key: str, origin: str) -> tuple[list, list[str]]:
    """The list of captures inside a JSON document. A root or collection of the wrong type is a structured parse error
    (JSON null, a number or a string used to crash the parsers with TypeError)."""
    caps = doc.get(key, doc) if isinstance(doc, dict) else doc
    if isinstance(caps, dict):
        caps = [caps]
    if not isinstance(caps, list):
        return [], [f"{origin}: expected a JSON object or an array of captures, got {type(caps).__name__ if caps is not None else 'null'}"]
    return caps, []


# ---- Instagram Graph insights --------------------------------------------------------------------
def parse_ig(doc, origin: str = "ig") -> tuple[list[Reading], list[str]]:
    caps, errs = _collection(doc, "captures", origin)
    out = []
    for i, c in enumerate(caps):
        where = f"{origin}[{i}]"
        try:
            fields = {}
            for d in c.get("data", []):
                vals = d.get("values") or []
                if len(vals) != 1:
                    raise ParseError(f"insight {d.get('name')!r} must carry exactly one value")
                fields[d["name"]] = vals[0].get("value")
            r = Reading(str(c["media_id"]), "instagram", _ts(c.get("captured_at"), "captured_at"), "ig_graph_insights",
                        _tz(c.get("timezone")), "lifetime to capture", origin=where)
            views = count_cell(fields["views"], "views", "views")["value"] if fields.get("views") is not None else None
            if views is not None:
                r.values["views"] = count_cell(views, "views", "views")
            for col, fld in (("sends", "shares"), ("saves", "saved"), ("follows", "follows")):
                if fields.get(fld) is not None:
                    r.values[col] = count_cell(fields[fld], fld, fld)
            if fields.get("reels_skip_rate") is not None:
                cell = hold_cell(fields["reels_skip_rate"], views)
                if cell:
                    r.values["three_sec_hold"] = cell
            if fields.get("ig_reels_avg_watch_time") is not None:
                avg_s = num(fields["ig_reels_avg_watch_time"], "ig_reels_avg_watch_time") / 1000.0
                tot = fields.get("ig_reels_video_view_total_time")
                cell = mean_watch_cell(avg_s, num(tot, "ig_reels_video_view_total_time") / 1000.0 if tot is not None else None,
                                       views, "ig_reels_avg_watch_time")
                if cell:
                    r.values["avg_watch_s"] = cell
            if fields.get("reach") is not None:
                r.extra["reach"] = int(num(fields["reach"], "reach"))
            out.append(finish(r))
        except (ParseError, KeyError, TypeError, AttributeError) as e:
            errs.append(f"{where}: {e}")
    return out, errs


# ---- YouTube Analytics ---------------------------------------------------------------------------
def parse_youtube(doc, origin: str = "yt") -> tuple[list[Reading], list[str]]:
    caps, errs = _collection(doc, "captures", origin)
    out = []
    for i, c in enumerate(caps):
        where = f"{origin}[{i}]"
        try:
            rows = c["rows"]
            span = f'{c.get("start_date", "publish")} to {c.get("end_date", "capture")}'
            r = Reading(str(c["video_id"]), "youtube", _ts(c.get("captured_at"), "captured_at"), "youtube_analytics",
                        _tz(c.get("timezone")), f"cumulative, {span}", origin=where)
            views = None
            if rows.get("views") is not None:
                r.values["views"] = count_cell(rows["views"], "views", "views")
                views = r.values["views"]["value"]
            for col, fld in (("sends", "shares"), ("follows", "subscribersGained")):
                if rows.get(fld) is not None:
                    r.values[col] = count_cell(rows[fld], fld, fld)
            if rows.get("averageViewDuration") is not None:
                tot = rows.get("estimatedMinutesWatched")
                cell = mean_watch_cell(rows["averageViewDuration"], num(tot, "estimatedMinutesWatched") * 60.0 if tot is not None else None,
                                       views, "average_view_duration_s")
                if cell:
                    r.values["avg_watch_s"] = cell
            r.unavailable["saves"] = "YouTube Analytics has no saves field"
            r.unavailable["three_sec_hold"] = "YouTube Analytics has no 3-second field; average view duration is not a hold"
            out.append(finish(r))
        except (ParseError, KeyError, TypeError, AttributeError) as e:
            errs.append(f"{where}: {e}")
    return out, errs


# ---- TikTok Studio CSV ---------------------------------------------------------------------------
_TT_COLS = {
    "id": ("video id", "post id", "id"),
    "link": ("video link", "link", "url"),
    "views": ("video views", "views", "total views"),
    "shares": ("shares", "total shares"),
    "saves": ("saves", "favorites", "total saves", "total favorites"),
    "follows": ("new followers", "followers gained", "total new followers"),
    "avg": ("average watch time (s)", "average watch time", "avg watch time (s)", "average time watched (s)"),
    "total": ("total play time (s)", "total watch time (s)", "total time watched (s)"),
    "full": ("watched full video (%)", "watched full video", "completion rate"),
}


def _col(header: list[str], key: str) -> int | None:
    low = [h.strip().lower() for h in header]
    for name in _TT_COLS[key]:
        if name in low:
            return low.index(name)
    return None


def _tt_id(row: list[str], idc: int | None, linkc: int | None) -> str:
    if idc is not None and row[idc].strip():
        return row[idc].strip()
    if linkc is not None and row[linkc].strip():
        m = re.search(r"/video/(\d+)", row[linkc])
        if m:
            return m.group(1)
    raise ParseError("row has no video id and no video link with /video/<id>")


def parse_tiktok_csv(text: str, *, captured_at: str, timezone: str, origin: str = "tiktok") -> tuple[list[Reading], list[str]]:
    """TikTok Studio does not give a 3-second hold: that metric stays unavailable. A hold is never worked out from watch time."""
    try:
        cap, tz = _ts(captured_at, "captured_at"), _tz(timezone)
    except ParseError as e:
        return [], [f"{origin}: {e}"]
    rd = csv.reader(io.StringIO(text))
    try:
        header = next(rd)
    except StopIteration:
        return [], [f"{origin}: empty file"]
    cols = {k: _col(header, k) for k in _TT_COLS}
    if cols["id"] is None and cols["link"] is None:
        return [], [f"{origin}: no 'Video ID' or 'Video link' column"]
    out, errs = [], []
    for n, row in enumerate(rd, 2):
        if not any(c.strip() for c in row):
            continue
        where = f"{origin}:line {n}"
        try:
            if len(row) < len(header):
                raise ParseError("row is shorter than the header")
            r = Reading(_tt_id(row, cols["id"], cols["link"]), "tiktok", cap, "tiktok_studio_csv", tz,
                        "lifetime to export", origin=where)

            def cell(k):
                i = cols[k]
                v = row[i].strip().replace(",", "") if i is not None else ""
                return None if v in ("", "-", "--") else v
            views = None
            if cell("views") is not None:
                r.values["views"] = count_cell(cell("views"), "video_views", "views")
                views = r.values["views"]["value"]
            for col, k in (("sends", "shares"), ("saves", "saves"), ("follows", "follows")):
                if cell(k) is not None:
                    r.values[col] = count_cell(cell(k), k, k)
            if cell("avg") is not None:
                c2 = mean_watch_cell(cell("avg"), cell("total"), views, "avg_watch_time_s")
                if c2:
                    r.values["avg_watch_s"] = c2
            if cell("full") is not None:
                full = num(cell("full").rstrip("%"), "watched full video")
                r.extra["completion_rate"] = round(full / 100.0 if full > 1 else full, 6)
            r.unavailable["three_sec_hold"] = "TikTok Studio has no 3-second field; average watch time is not a hold"
            out.append(finish(r))
        except (ParseError, KeyError, TypeError) as e:
            errs.append(f"{where}: {e}")
    return out, errs


# ---- manual screenshot read ----------------------------------------------------------------------
def parse_manual(doc, *, allow_fixture: bool = False, origin: str = "manual") -> tuple[list[Reading], list[str]]:
    """A screenshot read. It counts only when Jev or a person confirmed it against the image."""
    recs, errs = _collection(doc, "records", origin)
    modes = CONFIRM_MODES + (("fixture",) if allow_fixture else ())
    out = []
    for i, c in enumerate(recs):
        where = f"{origin}[{i}]"
        try:
            conf = c.get("confirmation") or {}
            if conf.get("confirmed") is not True or conf.get("mode") not in modes:
                raise ParseError(f"not confirmed: needs confirmation.mode in {list(modes)} and confirmed=true")
            if conf["mode"] in CONFIRM_MODES and not (isinstance(conf.get("ref"), str) and conf["ref"].strip()):
                raise ParseError("not confirmed: a jev or human confirmation needs confirmation.ref (the Jev run id or the person's note)")
            f = c["fields"]
            r = Reading(str(c["native_id"]), c["platform"], _ts(c.get("captured_at"), "captured_at"), "manual_screenshot",
                        _tz(c.get("timezone")), c.get("native_window", "as shown in the screenshot"), origin=where,
                        confirmation={"mode": conf["mode"], "ref": conf.get("ref"), "screenshot": c.get("screenshot_ref")})
            views = None
            if f.get("views") is not None:
                r.values["views"] = count_cell(f["views"], "views", "views")
                views = r.values["views"]["value"]
            for col in ("sends", "saves", "follows"):
                if f.get(col) is not None:
                    r.values[col] = count_cell(f[col], col, col)
            if f.get("three_sec_hold") is not None:
                cell = hold_cell(f["three_sec_hold"], views, "three_sec_hold", is_hold=True)
                if cell:
                    r.values["three_sec_hold"] = cell
            if f.get("avg_watch_s") is not None:
                cell = mean_watch_cell(f["avg_watch_s"], f.get("total_watch_s"), views, "avg_watch_s")
                if cell:
                    r.values["avg_watch_s"] = cell
            out.append(finish(r))
        except (ParseError, KeyError, TypeError, AttributeError) as e:
            errs.append(f"{where}: {e}")
    return out, errs


def parse_file(kind: str, text: str, **kw) -> tuple[list[Reading], list[str]]:
    if kind == "tiktok_studio_csv":
        return parse_tiktok_csv(text, captured_at=kw.get("captured_at"), timezone=kw.get("timezone"), origin=kw.get("origin", "tiktok"))
    try:
        doc = json.loads(text)
    except json.JSONDecodeError as e:
        return [], [f"{kw.get('origin', kind)}: not valid JSON ({e})"]
    if kind == "ig_graph_insights":
        return parse_ig(doc, kw.get("origin", "ig"))
    if kind == "youtube_analytics":
        return parse_youtube(doc, kw.get("origin", "yt"))
    if kind == "manual_screenshot":
        return parse_manual(doc, allow_fixture=kw.get("allow_fixture", False), origin=kw.get("origin", "manual"))
    raise ValueError(f"unknown source kind {kind!r}")
