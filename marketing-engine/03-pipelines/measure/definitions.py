"""What a metric is, which windows exist and how far a read may sit past a window start.

Every figure the engine shows is one of these metrics. The table columns are fixed (SPEC 3.5), so each
metric row holds the value in its column and, for the same metric, a numerator, a denominator, a source, a
timezone and a native window in `numerators`, `denominators` and `data.metric_meta`.

Rules kept here (SPEC P10):
  * a metric that was not read is None ("unavailable"), never zero;
  * 3-second hold comes only from a field that measures it. It is never inferred from average watch time;
  * saves come only from a saves field, never from likes; completion never from duration.
"""
from __future__ import annotations

from dataclasses import dataclass

#: snapshot windows, hours after the actual publication time
WINDOWS: dict[str, int] = {"24h": 24, "48h": 48, "7d": 168}

#: how many hours past the window start a read still counts for that window. A read before the start
#: never counts (the numbers are still growing). A read after start + tolerance is "late": it is kept,
#: but it does not fill the window.
TOLERANCE_H: dict[str, float] = {"24h": 6.0, "48h": 6.0, "7d": 12.0}


@dataclass(frozen=True)
class Metric:
    name: str            # table column
    kind: str            # count | ratio | mean
    unit: str
    label: str
    numerator: str       # what the numerator counts
    denominator: str     # what the denominator counts
    #: source fields that may fill it. A field outside this list can never fill it.
    fields: tuple[str, ...]


METRICS: dict[str, Metric] = {m.name: m for m in (
    Metric("views", "count", "plays", "Views", "plays", "1 (a count)",
           ("views", "plays", "video_views")),
    Metric("three_sec_hold", "ratio", "share of plays", "3-second hold",
           "plays that kept watching past second 3", "plays",
           ("reels_skip_rate", "three_sec_hold", "viewed_past_3s_rate")),
    Metric("avg_watch_s", "mean", "seconds", "Average watch time",
           "total seconds watched", "plays",
           ("ig_reels_avg_watch_time", "avg_watch_s", "average_view_duration_s", "avg_watch_time_s")),
    Metric("sends", "count", "shares", "Sends", "shares or sends", "1 (a count)",
           ("shares", "sends")),
    Metric("saves", "count", "saves", "Saves", "saves", "1 (a count)", ("saved", "saves")),
    Metric("follows", "count", "follows", "Follows", "new followers from the post", "1 (a count)",
           ("follows", "new_followers", "subscribers_gained")),
)}
METRIC_NAMES: tuple[str, ...] = tuple(METRICS)

#: the two metrics the learning loop ranks on (SPEC 5)
LIFT_METRICS: tuple[str, ...] = ("three_sec_hold", "avg_watch_s")

SOURCES = ("ig_graph_insights", "youtube_analytics", "tiktok_studio_csv", "manual_screenshot", "public_ytdlp")
#: sources that read a public page; they never carry hold, watch time, saves or follows, and never dispute an official reading
PUBLIC_SOURCES = ("public_ytdlp",)
SOURCE_PLATFORM = {"ig_graph_insights": "instagram", "youtube_analytics": "youtube",
                   "tiktok_studio_csv": "tiktok"}

UNAVAILABLE = "unavailable"

#: duration bands for "comparable posts" (same platform, format, band, window)
DURATION_BANDS: tuple[tuple[float, float | None, str], ...] = (
    (0, 15, "under-15s"), (15, 45, "15-45s"), (45, 75, "45-75s"), (75, None, "75s-plus"),
)


def duration_band(length_s: float | None) -> str | None:
    if length_s is None:
        return None
    for lo, hi, name in DURATION_BANDS:
        if length_s >= lo and (hi is None or length_s < hi):
            return name
    return None
