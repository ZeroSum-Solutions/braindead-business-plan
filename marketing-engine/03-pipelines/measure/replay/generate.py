"""Regenerate the rehearsal replay fixtures. Deterministic: the same seed writes the same bytes.

    python3 03-pipelines/measure/replay/generate.py

Everything here is synthetic and labelled `internal_rehearsal`: 24 rehearsal posts (10 Instagram, 10 TikTok,
4 YouTube) with three reads each, built to exercise every rule of H1 (a late first read, a duplicate file,
a conflicting re-check, a metric that is not available, a screenshot read). The structure of the 10 scripts
mirrors the live week plan (pillar, ending, format, length); no script text and no real performance is used.
The planted quality `q` of each script is the answer key for the learning loop's test: a winner is a script
whose hold lifts 1.5 or more over its comparable posts.
"""
from __future__ import annotations

import csv
import io
import json
import random
from datetime import datetime, timedelta, timezone
from pathlib import Path

HERE = Path(__file__).resolve().parent
SEED = 20261119
START = datetime(2026, 10, 24, tzinfo=timezone.utc)
NOW = "2026-11-19T12:00:00Z"            # the replay "now": every 7d window of every post is over

# idx, day, pillar, ending, format, length_s, hook_type, first_frame, caption_style, blocks, q (planted quality)
SCRIPTS = [
    (1, 1, "story", "question", "short", 40, "relatable", "face", "word-pop",
     ["hook-title", "word-caption", "lower-third", "end-question"], 1.00),
    (2, 2, "build", "stakes", "short", 40, "number", "proof-shot", "word-pop",
     ["hook-title", "word-caption", "counter", "end-question"], 1.05),
    (3, 3, "aeo", "question", "short", 35, "question", "hook-card", "line",
     ["hook-title", "word-caption", "lower-third", "end-question"], 0.92),
    (4, 4, "decisions", "stakes", "moment", 12, "confession", "face", "word-pop",
     ["hook-title", "word-caption", "end-question"], 1.00),
    (5, 5, "build", "stakes", "short", 40, "reveal", "proof-shot", "word-pop",
     ["hook-title", "word-caption", "screen-frame-zoom", "end-question"], 1.70),
    (6, 6, "aeo", "stakes", "short", 35, "contrarian", "proof-shot", "word-pop",
     ["hook-title", "word-caption", "checklist-reveal", "end-question"], 1.80),
    (7, 7, "human", "question", "short", 30, "relatable", "face", "line",
     ["hook-title", "word-caption", "lower-third", "end-question"], 0.95),
    (8, 8, "decisions", "question", "recap", 90, "stakes", "face", "line",
     ["hook-title", "word-caption", "timeline", "end-question"], 1.00),
    (9, 9, "story", "question", "short", 38, "question", "hook-card", "line",
     ["hook-title", "word-caption", "lower-third", "end-question"], 0.48),
    (10, 10, "build", "question", "short", 42, "past-vs-future", "hook-card", "line",
     ["hook-title", "word-caption", "split-compare", "end-question"], 0.52),
]
PLATFORMS = {            # platform -> (script idxs, hour UTC, minute, base views 24h, base hold, base watch s, native-id prefix, tz)
    "instagram": (range(1, 11), 16, 0, 3200, 0.40, 8.0, "rehearsal-ig", "America/Los_Angeles"),
    "tiktok": (range(1, 11), 17, 30, 5200, None, 7.2, "rehearsal-tt", "America/Los_Angeles"),
    "youtube": ((1, 2, 5, 9), 19, 0, 1500, None, 10.5, "rehearsal-yt", "America/Los_Angeles"),
}
GROWTH = {"24h": 1.0, "48h": 1.55, "7d": 2.3}
TARGET_H = {"24h": 24, "48h": 48, "7d": 168}
LATE_FIRST = ("instagram", 7)       # first read at 41h: after the 24h window, before the 48h one
NO_WATCH_ON_IG = 4                  # IG insights for the moment post carry no average watch time


def z(d: datetime) -> str:
    return d.isoformat(timespec="seconds").replace("+00:00", "Z")


def build() -> dict:
    rng = random.Random(SEED)
    scripts = [{"key": f"rs{n:02d}", "day": day, "pillar": p, "ending_type": e, "format": f, "length_s": L,
                "hook_type": h, "first_frame_type": ff, "caption_style": cs, "blocks": bl}
               for (n, day, p, e, f, L, h, ff, cs, bl, q) in SCRIPTS]
    qual = {n: q for (n, *_rest, q) in SCRIPTS}
    posts, reads = [], []
    for plat, (idxs, hh, mm, bv, bh, bw, pre, tz) in PLATFORMS.items():
        for n in idxs:
            posted = START + timedelta(days=n - 1, hours=hh, minutes=mm)
            native = f"{pre}-{n:02d}"
            posts.append({"key": f"{plat[:2]}{n:02d}", "script": f"rs{n:02d}", "platform": plat, "native_id": native,
                          "url": f"rehearsal://{plat}/{native}", "posted_at": z(posted), "timezone": tz,
                          "platform_note": "rehearsal post: never published"})
            q = qual[n] * rng.uniform(0.96, 1.04)
            v24 = bv * (q ** 0.4) * rng.uniform(0.9, 1.1)
            for w in ("24h", "48h", "7d"):
                at = posted + timedelta(hours=TARGET_H[w] + rng.uniform(0.4, 4.0 if w != "7d" else 8.0))
                if (plat, n) == LATE_FIRST and w == "24h":
                    at = posted + timedelta(hours=41.0)
                views = int(v24 * GROWTH[w] * rng.uniform(0.97, 1.03))
                hold = None if bh is None else min(0.97, bh * q * rng.uniform(0.97, 1.03))
                watch = bw * (q ** 0.6) * rng.uniform(0.97, 1.03)
                reads.append({"platform": plat, "n": n, "window": w, "native": native, "at": z(at), "tz": tz,
                              "views": views, "hold": hold, "watch": watch,
                              "shares": int(views * 0.012 * q * rng.uniform(0.8, 1.2)),
                              "saves": int(views * 0.025 * q * rng.uniform(0.8, 1.2)),
                              "follows": int(views * 0.0025 * q * rng.uniform(0.7, 1.3))})
    return {"scripts": scripts, "posts": posts, "reads": reads}


def ig_doc(reads) -> list[dict]:
    out = []
    for r in reads:
        data = [("views", r["views"]), ("reach", int(r["views"] * 0.78)), ("saved", r["saves"]), ("shares", r["shares"]),
                ("follows", r["follows"]), ("reels_skip_rate", round(1 - r["hold"], 4)),
                ("ig_reels_avg_watch_time", int(r["watch"] * 1000)),
                ("ig_reels_video_view_total_time", int(r["watch"] * 1000 * r["views"]))]
        if r["n"] == NO_WATCH_ON_IG:
            data = [d for d in data if not d[0].startswith("ig_reels_")]
        out.append({"media_id": r["native"], "captured_at": r["at"], "timezone": r["tz"],
                    "data": [{"name": k, "period": "lifetime", "values": [{"value": v}]} for k, v in data]})
    return out


def yt_doc(reads) -> list[dict]:
    return [{"video_id": r["native"], "captured_at": r["at"], "timezone": r["tz"], "start_date": "publish", "end_date": r["at"][:10],
             "rows": {"views": r["views"], "averageViewDuration": round(r["watch"], 2),
                      "estimatedMinutesWatched": round(r["watch"] * r["views"] / 60, 1), "shares": r["shares"],
                      "subscribersGained": r["follows"]}} for r in reads]


def tt_csv(r) -> str:
    buf = io.StringIO()
    w = csv.writer(buf, lineterminator="\n")
    w.writerow(["Video ID", "Video title", "Video views", "Shares", "Saves", "New followers",
                "Average watch time (s)", "Total play time (s)", "Watched full video (%)"])
    w.writerow([r["native"], f"Rehearsal post {r['n']:02d}", r["views"], r["shares"], r["saves"], r["follows"],
                round(r["watch"], 2), round(r["watch"] * r["views"], 1), round(min(0.9, r["watch"] / 40) * 100, 1)])
    return buf.getvalue()


def main() -> None:
    d = build()
    reads = d["reads"]
    manual_target = ("tiktok", 4, "48h")      # the CSV export for this read is lost; a screenshot read stands in
    manual = [r for r in reads if (r["platform"], r["n"], r["window"]) == manual_target]
    ig = [r for r in reads if r["platform"] == "instagram"]
    yt = [r for r in reads if r["platform"] == "youtube"]
    tt = [r for r in reads if r["platform"] == "tiktok" and r not in manual]
    # a re-check of one 48h Instagram read two hours later: different numbers, same window -> a conflict
    base = next(r for r in ig if r["n"] == 2 and r["window"] == "48h")
    recheck = dict(base, at=z(datetime.fromisoformat(base["at"].replace("Z", "+00:00")) + timedelta(hours=2)),
                   views=int(base["views"] * 1.04), watch=base["watch"] * 1.01)
    dup_src = [r for r in ig if r["n"] in (1, 2)]            # the same exports imported a second time

    (HERE / "tiktok").mkdir(exist_ok=True)
    for old in (HERE / "tiktok").glob("*.csv"):
        old.unlink()
    files = []
    docs = {
        "posts.json": {"scripts": d["scripts"], "posts": d["posts"], "now": NOW, "label": "internal_rehearsal"},
        "ig_insights.json": ig_doc(ig), "ig_insights_dup.json": ig_doc(dup_src), "ig_insights_recheck.json": ig_doc([recheck]),
        "youtube_analytics.json": yt_doc(yt),
        "manual_screenshot.json": [{"native_id": m["native"], "platform": m["platform"], "captured_at": m["at"], "timezone": m["tz"],
                                    "native_window": "lifetime, as shown in TikTok Studio",
                                    "screenshot_ref": "rehearsal fixture: no image exists",
                                    "confirmation": {"mode": "fixture", "confirmed": True, "ref": "rehearsal replay"},
                                    "fields": {"views": m["views"], "avg_watch_s": round(m["watch"], 2), "saves": m["saves"],
                                               "sends": m["shares"], "follows": m["follows"]}} for m in manual],
    }
    for name, doc in docs.items():
        (HERE / name).write_text(json.dumps(doc, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    files += [{"kind": "ig_graph_insights", "file": "ig_insights.json"},
              {"kind": "ig_graph_insights", "file": "ig_insights_dup.json", "note": "the same exports again: must dedupe"},
              {"kind": "ig_graph_insights", "file": "ig_insights_recheck.json", "note": "a re-check with other numbers: must stay as a conflict"},
              {"kind": "youtube_analytics", "file": "youtube_analytics.json"}]
    for r in tt:
        name = f"tiktok/{r['native']}-{r['window']}.csv"
        (HERE / name).write_text(tt_csv(r), encoding="utf-8")
        files.append({"kind": "tiktok_studio_csv", "file": name, "captured_at": r["at"], "timezone": r["tz"]})
    files.append({"kind": "manual_screenshot", "file": "manual_screenshot.json"})
    (HERE / "replay.json").write_text(json.dumps({"label": "internal_rehearsal", "seed": SEED, "now": NOW, "files": files},
                                                 indent=1) + "\n", encoding="utf-8")
    print(f"posts {len(d['posts'])}, reads {len(reads)}, tiktok csv files {len(tt)}, files {len(files)}")


if __name__ == "__main__":
    main()
