# plan

The 66-day calendar (P04, SPEC section 3.4): one row per day from Monday 2026-11-23 (Day 1) to Wednesday 2027-01-27 (Day 66).
Soft launch to friends and family is Thursday 2027-01-14 (Day 53). The go/no-go check is Wednesday 2027-01-13 (Day 52).

## Commands

    bin/engine plan build [--no-themes] [--fresh]    # calendar.json, calendar.html, data/calendar.jsonl, then the check
    bin/engine plan check [calendar.json]            # exit 1 on any problem
    bin/engine plan html                             # re-render the page
    bin/engine plan brief --date D [--out F] [--post-card]   # the day's card from the calendar and the script; Slack #agent-inbox only with the flag
    bin/engine plan week --from D [--out DIR]        # plan for the 7 days from D, with unused mined events
    bin/engine calendar check                        # same check; see ../calendar/PIPELINE.md

## Steps

| step | tool | inputs | output | owner | approval |
|---|---|---|---|---|---|
| 1 structure | `plan/build.py` (pure code) | launch plan weeks, `plane/zab-keys.json`, `week/scripts.json`, `data/events.jsonl` | 66 rows: day, date, plan week, pillar, format, milestone, owner, status, hours | plan | none |
| 2 themes | Claude Opus 5.5, code filter | rows for Days 9 to 66, launch plan text | one short topic per day; a failed line falls back to the ticket title | plan | none |
| 3 check | `plan/build.py check` | `calendar.json` | PASS or FAIL lines | plan | none |
| 4 brief and week | `plan/brief.py` (pure code) | `calendar.json`, `week/day-NN.md`, events and ideas tables | `07-outputs/briefs/<date>.md`, `07-outputs/plans/<date>/week-plan.{json,md}` | plan | none (a post to #agent-inbox is internal) |
| 5 render | `plan/render.py` (brand tokens, embedded fonts) | `calendar.json`, `05-brand/brand.json` | `calendar.html` | plan | none |

## Rules

- Days 1 to 8 take pillar, format and title from the linted scripts. Days 9 to 66 follow a weekday pillar rotation, at most 2 days of one pillar per week.
- Hours per full week: Devin 40, Alex 15, Meagan 15 (ZAB-46 minimums). The final partial week (Mon to Wed) must be at least the prorated share and not above the target.
- Meagan is on camera only in the first or the last video, and only the one she said yes to (`script/rules.json`
  `meagan_on_camera_days`, empty until a person records her yes). Alex's other business never appears.
- Every row names a known ZAB ticket (from `plane/zab-keys.json` plus ZAB-45, ZAB-51, ZAB-53). Links point at the team's private Plane.
- Plan only: nothing here posts, sends or spends.

## Done check

`bin/engine plan check` prints PASS for: 66 rows, every date, the Day 1, Day 53 and Day 66 rows, row fields, weekly hours.
