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
    bin/engine measure run --due [--no-fetch] [--notify] [--now T]   # free public reads + capture requests + missed rows (schedule: every 4 h or less)
    bin/engine measure fetch <post-url>                      # read-only probe: print the public numbers, store nothing
    bin/engine measure post-receipt --approval <apr_...|digest> --url U --posted-at T --posted-by NAME [--spec-id S] [--dry-run]

## Steps

| step | tool | inputs | output | owner | approval |
|---|---|---|---|---|---|
| 1 parse | `measure/parsers.py` | platform export (IG insights JSON, YouTube Analytics JSON, TikTok CSV, manual record) | `Reading` rows; a bad record is an error, never a zero | engine | none |
| 2 join | `measure/store.py post_index` | reading native id and platform, `posts.data.native_id` | the post row; no post means an orphan, not stored | engine | none |
| 3 window | `measure/windows.py` | actual publication time, capture time | 24h, 48h or 7d, or "stray" (early or late) | engine | none |
| 4 write | `measure/store.py ingest` | step 3 | `metrics` rows, idempotency key per post, window, source and values | engine | none |
| 5 close | `measure/store.py close_windows` | clock, posts | a "missed" row for every closed window with no in-window read | engine | none |
| 6 verify | `measure/verify.py run_h1` | the stored data | H1 checks | engine | none |

## Free public collection (`measure/collect.py`)

`run --due` reads the public view, like and comment counts of every live post whose 24h, 48h or 7d window is open and holds no reading
yet. The read is `yt-dlp --skip-download --dump-single-json --no-playlist`: public metadata only, no login, no cookies, no money.
It covers YouTube and Shorts, TikTok and Instagram Reels URLs.

- A reading is stored as source `public_ytdlp`, timezone UTC, native window "lifetime to capture". Views fill the `views` metric with
  its numerator, denominator and field. Likes and comments are stored in `data.extra` as the same kind of cell. Capture time is the
  `captured_at` of the row; the window is chosen from the post's publication time.
- One public reading per post and window: the run does not poll again once a window holds one, so views that grow between two runs never
  make two differing numbers.
- A count the platform hides (YouTube hides comments on some videos) is `unavailable` with a reason, never zero. Hold, average watch time,
  saves, follows and sends are never read from a public page.
- Two source tiers. `public_ytdlp` is public; analytics exports (`ig_graph_insights`, `youtube_analytics`, `tiktok_studio_csv`,
  `manual_screenshot`) are official. Disputes are decided inside a tier. A later official export never turns a public reading into a
  dispute, and official rows sort first in every snapshot. Lift takes the first row that holds the metric, so an official number wins when both exist.
- Where a platform blocks the read (Instagram answers a script with "empty media response"; TikTok does so on some days), the run writes
  ONE capture request per post and window to `07-outputs/measure/capture-requests/<post>-<window>.json` and `.md`: the exact post, the
  Studio or Insights page, the fields to screenshot, the deadline, and an import template for `--kind manual_screenshot`. With `--notify`
  the request is also posted to the internal #agent-inbox channel. When the window passes with no reading, `close_windows` writes the
  "missed" row and the request is marked `missed`; a reading imported in time marks it `fulfilled`. Missed windows are never back-filled.
- A passing failure (network, timeout) waits for the next run until 3 hours are left in the window; then it becomes a capture request.
- The tolerances are 6h, 6h and 12h, so run the step every 4 hours or less. A daily run misses windows.
- A post URL that is a short link or a profile cannot be read: the run reports it as skipped with the reason.
- The rehearsal store is never fetched.

## Post receipt (`measure/receipt.py`)

The engine never publishes; a person posts the approved bytes by hand. `post-receipt` records that it happened and writes ONE live
`posts` row joined to everything it came from: the consumed `post` approval, its `handoff.receipt`, the registered envelope (account,
surface, destination, files with SHA-256), the asset and render rows carrying those hashes, the spec and the script (pillar, hook type,
format, ending type, template, caption style, first frame, length, blocks, prompt versions, models), the public URL and the publication
time. The spec gets `post_id` so the learn join finds it.

- Refused, with the reason named: unknown approval; approval not consumed or no handoff receipt; an approval that does not trace to the
  gate's audit chain (`ledger.cross_check`); a URL that names no single post or sits on another platform than the approved destination;
  a naive, future or pre-handoff publication time; no spec join (give `--spec-id`; it is recorded as person-supplied); a public post that
  another approval already holds.
- A post published outside the approved window is recorded with `outside_approved_window: true` and a warning, not hidden.
- Idempotent: one approval gives one post. The same call again writes nothing; another URL for the same approval is refused.

## Fixture wall (`measure/fixtures.py`)

Rehearsal rows live in `data/_rehearsal/` and the store refuses them in a live file. As a second wall, a row in a live table that still
carries a fixture mark (`approved_by` internal_rehearsal, `approval_ref` starting `rehearsal:`, poster `rehearsal-fixture`, source
`internal:rehearsal`, a rehearsal, example, localhost or file URL, `data.label` internal_rehearsal, `data.synthetic`, a metric whose
confirmation mode is `fixture`, or a metric of such a post) is left out of ingest, windows, snapshots, the learn join and the dashboard
totals, and is named by the live H1 check `no fixture or synthetic row sits in the live store`, which fails. The Python marks and the SQL
the dashboard carries come from one list; a test runs both on SQLite and compares.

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
- Live H1 adds the fixture check; the rehearsal H1 keeps its eight checks.

## Done check

`bin/engine measure verify --rehearsal` prints `H1 PASS`; with an extra post that has no spec it prints `FAIL` and exits 1.
