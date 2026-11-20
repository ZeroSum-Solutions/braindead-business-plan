"""Join each post to its generation spec and script (SPEC 5 step 1) and read its snapshots.

An orphan post (no spec, or a spec with no script) is returned in `orphans` and fails `engine verify H1`.
A metric read here is one of: a value, "disputed" (two readings disagree; excluded from lift), "missed"
(the window closed with no read), "open" (the window is still running) or "unavailable" (the read held no such field).
"""
from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime

from _lib.data import Store
from measure import fixtures, store as mstore
from measure.definitions import WINDOWS, duration_band
from measure.windows import parse_ts, valid_ts


@dataclass
class JPost:
    post: dict
    spec: dict | None
    script: dict | None
    snaps: dict = field(default_factory=dict)

    @property
    def id(self) -> str:
        return self.post["id"]

    @property
    def platform(self) -> str:
        return self.post["platform"]

    @property
    def posted_at(self) -> str:
        return self.post["posted_at"]

    @property
    def sd(self) -> dict:
        return (self.spec or {}).get("data") or {}

    @property
    def format(self) -> str | None:
        return self.sd.get("format") or ((self.script or {}).get("data") or {}).get("format")

    @property
    def length_s(self) -> float | None:
        return (self.spec or {}).get("length_s")

    @property
    def band(self) -> str | None:
        return duration_band(self.length_s)

    @property
    def dt(self) -> datetime:
        return parse_ts(self.posted_at)

    def metric(self, window: str, name: str) -> tuple[float | None, str, str | None]:
        """(value, status, reason). status: ok | disputed | missed | open | unavailable."""
        s = self.snaps.get(window) or {"state": "open", "rows": []}
        if s["state"] in ("missed", "open"):
            why = (s["rows"][0].get("data") or {}).get("reason") if s["rows"] else None
            return None, s["state"], why or ("window still open" if s["state"] == "open" else "no read in the window")
        if s["state"] == "disputed":
            return None, "disputed", "two readings of this window disagree; both are kept"
        # readings that are not disputed agree on every metric they both hold; one may hold a metric the other lacks
        # (a later read that adds the hold figure). The value is the first reading that has it; every row stays in `rows`.
        for row in s["rows"]:
            v = row.get(name)
            if v is not None:
                return v, "ok", None
        row = s["rows"][0]
        meta = ((row.get("data") or {}).get("metric_meta") or {}).get(name) or {}
        return None, "unavailable", meta.get("reason") or "the source did not report it"

    def display_value(self, window: str, name: str) -> tuple[float | None, str]:
        """The first read's value even when disputed (shown flagged); used only for display, never for lift."""
        s = self.snaps.get(window)
        if s and s["rows"] and s["state"] in ("ok", "disputed"):
            return next((r.get(name) for r in s["rows"] if r.get(name) is not None), None), s["state"]
        return None, (s or {}).get("state", "open")

    def tokens(self) -> dict[str, str | list[str]]:
        """Spec fields the review compares: field -> value (blocks is a list)."""
        sp = self.spec or {}
        return {"pillar": self.sd.get("pillar") or (self.script or {}).get("pillar"),
                "ending_type": self.sd.get("ending_type") or (self.script or {}).get("ending_type"),
                "hook_type": self.sd.get("hook_type"), "format": self.format, "template": sp.get("template"),
                "caption_style": sp.get("caption_style"), "first_frame_type": sp.get("first_frame_type"),
                "length_band": self.band, "blocks": sp.get("blocks") or []}


def join_posts(store: Store, *, rehearsal: bool, now: datetime) -> tuple[list[JPost], list[str]]:
    scripts = {s["id"]: s for s in store.current("scripts", rehearsal=rehearsal)}
    if not rehearsal:
        scripts.update({s["id"]: s for s in store.current("scripts", rehearsal=False)})
    spec_by_post = {s.get("post_id"): s for s in store.current("specs", rehearsal=rehearsal) if s.get("post_id")}
    snaps = mstore.snapshots(store, rehearsal=rehearsal, now=now)
    out, orphans = [], []
    def _order(r: dict):
        t = parse_ts(r["posted_at"]) if valid_ts(r.get("posted_at")) else None
        return (t is None, t.timestamp() if t else 0.0, r["id"])     # by UTC time, not by the text of the timestamp

    live_ok = store.current("posts", rehearsal=True) if rehearsal else fixtures.live_posts(store)    # a fixture mark never counts as live
    for p in sorted(live_ok, key=_order):
        spec = spec_by_post.get(p["id"])
        script = scripts.get((spec or {}).get("script_id") or p.get("script_id"))
        if spec is None or script is None or not valid_ts(p.get("posted_at")):
            orphans.append(f"post {p['id']}: " + ("no spec" if spec is None else "spec names no known script" if script is None
                                                  else "no publication time" if not p.get("posted_at")
                                                  else f"publication time {p['posted_at']!r} is not a timezone-aware ISO time"))
            continue
        out.append(JPost(p, spec, script, snaps.get(p["id"], {})))
    return out, orphans
