# measure

`engine measure import --replay` loads rehearsal posts with three snapshots each. Every metric keeps its
numerator, denominator, source, timezone and window. A metric the source did not report is "unavailable",
never zero. The analysis side (lift, review, dashboard) is the `learn` pipeline.

## Commands

    bin/engine measure import --replay                      # 24 rehearsal posts, 34 files, rehearsal tables only
    bin/engine measure import --file F --kind ig_graph_insights|youtube_analytics|tiktok_studio_csv|manual_screenshot [--captured-at T --timezone Z] [--rehearsal]
    bin/engine measure close-windows [--rehearsal] [--now T]
    bin/engine measure status [--rehearsal]
    bin/engine measure verify --rehearsal [--json]           # the H1 checks; exit 1 on any failure

## Steps

| step | tool | inputs | output | owner | approval |
|---|---|---|---|---|---|
| 1 parse | `measure/parsers.py` | platform export (IG insights JSON, YouTube Analytics JSON, TikTok CSV, manual record) | `Reading` rows; a bad record is an error, never a zero | engine | none |
| 2 join | `measure/store.py post_index` | reading native id and platform, `posts.data.native_id` | the post row; no post means an orphan, not stored | engine | none |
| 3 window | `measure/windows.py` | actual publication time, capture time | 24h, 48h or 7d, or "stray" (early or late) | engine | none |
| 4 write | `measure/store.py ingest` | step 3 | `metrics` rows, idempotency key per post, window, source and values | engine | none |
| 5 close | `measure/store.py close_windows` | clock, posts | a "missed" row for every closed window with no in-window read | engine | none |
| 6 verify | `measure/verify.py run_h1` | the stored data | H1 checks | engine | none |

## Rules

- Windows run from the actual publication time: 24h, 48h and 168h, with 6h, 6h and 12h of tolerance after the mark. An early read never counts.
- A late first read is stored as a stray (window empty). It never fills a missed window. The missed window gets its own "missed" row.
- A duplicate import writes nothing. Two in-window readings that differ both stay, both marked `disputed`, and neither feeds lift or totals.
- Hold (3-second hold) comes only from a hold or skip-rate field. It is never inferred from average watch time. TikTok CSV and YouTube have no hold field, so hold is "unavailable" there.
- Each metric keeps `numerators`, `denominators` and `data.metric_meta[metric]` with source, timezone, window, native window and field. Counts use a denominator of 1.
- `business.py` reads `data/business_export.json` (read-only aggregates from zs-business). Without it, paid pilots, accepted work, cash and booked calls are "unavailable".
- The export is validated: counts must be whole non-negative numbers, cash a finite non-negative number; NaN, Infinity, booleans, strings, lists and a file without a dated `as_of` read "unavailable" with a reason, and an export older than 8 days is flagged stale. Nothing here raises.
- Every timezone must be an IANA name. A post whose publication time has no timezone is reported as an orphan, never a crash. A `jev` or `human` screenshot confirmation needs a `ref`.
- H1 demands the planted anomalies (a stray, a missed window, a conflict, an unavailable cell, 10 posts with three snapshots) only on the rehearsal store. A live store is checked on every rule that applies to the rows it holds.
- Rehearsal rows are labelled `internal_rehearsal`, use fixture sources and never reach a live table.

## Done check

`bin/engine measure verify --rehearsal` prints `H1 PASS`; with an extra post that has no spec it prints `FAIL` and exits 1.
