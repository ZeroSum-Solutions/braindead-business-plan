# Monday review, week 2026-W47  [INTERNAL REHEARSAL]

> Internal rehearsal. These readings are synthetic replays of 24 rehearsal posts, planted to exercise the machine. They say nothing about how real posts perform. Do not act on them outside the machine.

Computed by `analyst-v1.0.0` from the rehearsal tables at 2026-11-20T03:31:13Z, window 7d. Reporting cohort: rehearsal replay set: every rehearsal post, replayed together (the synthetic posts all predate the review week) (24 of 24 posts). Every figure below was computed by code from stored rows; no model wrote a number. Lift = a post's value divided by the median of the trailing 10 earlier comparable posts (same platform, format and length band, same window), and needs at least 3 of them. Winner: lift 1.5 or more on 3-second hold or average watch. Loser: 0.6 or less.

## Decide this Monday

Three changes and one experiment are proposed below. None is applied. Say yes or no to each; the answer is recorded in the `reviews` row.

## Judge calibration

**not tuned: 0 of 30 needed posts have both a judge score and a lift (24 posts exist). No judge threshold or weight was changed.**

## Winners (2)

| post | platform | script | views 7d | hold lift | watch lift | ending | first frame | hook | length |
|---|---|---|---|---|---|---|---|---|---|
| pst_4c3219e2022cf5faba8c | instagram | instagram day 05 | 9,075 | 1.73 | 1.42 | stakes | proof-shot | reveal | 15-45s |
| pst_4bc96c056d904336a6aa | instagram | instagram day 06 | 9,985 | 1.78 | 1.41 | stakes | proof-shot | contrarian | 15-45s |

Shared by every winner (2): ending_type = stakes; format = short; template = daily-v1; caption_style = word-pop; first_frame_type = proof-shot; length_band = 15-45s. Blocks in common: end-question, hook-title, word-caption.

## Losers (2)

| post | platform | script | views 7d | hold lift | watch lift | ending | first frame | hook | length |
|---|---|---|---|---|---|---|---|---|---|
| pst_d2d7a19f440f7c14b4c9 | instagram | instagram day 09 | 5,998 | 0.47 | 0.63 | question | hook-card | question | 15-45s |
| pst_66f2c447016fea2df44d | instagram | instagram day 10 | 5,676 | 0.56 | 0.68 | question | hook-card | past-vs-future | 15-45s |

Shared by every loser (2): ending_type = question; format = short; template = daily-v1; caption_style = line; first_frame_type = hook-card; length_band = 15-45s. Blocks in common: end-question, hook-title, word-caption.

Fields that separate them: ending_type: winners stakes, losers question; caption_style: winners word-pop, losers line; first_frame_type: winners proof-shot, losers hook-card.

7 posts sit between the thresholds. 13 posts have no lift yet (fewer than 3 comparable earlier posts, or the metric is unavailable); they are not called.

## One experiment

- **Variable:** ending_type: stakes against question.
- **Hypothesis:** Posts with ending_type=stakes get a higher average-watch lift than posts with ending_type=question, all else equal. Basis: every winner this week shows ending_type=stakes (2 posts) and every loser shows ending_type=question (2 posts). Organic posts, small numbers: a pointer, not proof of cause.
- **Stop rule:** Post 6 per arm (12 posts), one arm per slot, alternating, every other spec field held the same. Stop at the first of: 12 posts read at 7d; 2027-01-01; an arm whose first 3 posts all have lift at or below 0.6 (drop that arm). Judge on average-watch lift only (posts on a platform that gives no avg watch s read are left out of the count and not replaced by another metric). Call a winner only if its median 7d average-watch lift is at least 0.3 higher AND it beats its paired post in at least 5 of 6 pairs; otherwise record 'no difference' and end it.
- **Status:** proposed. A person starts it or drops it.

## Three proposed changes

1. Make first_frame_type = proof-shot the default for the next 5 scripts and pause first_frame_type = hook-card until the 30-post check. All 2 winners share first_frame_type = proof-shot; all 2 losers share first_frame_type = hook-card. Evidence: pst_4c3219e2022cf5faba8c, pst_4bc96c056d904336a6aa, pst_d2d7a19f440f7c14b4c9, pst_66f2c447016fea2df44d. Reversible: yes: one line in the week plan.
2. Make caption_style = word-pop the default for the next 5 scripts and pause caption_style = line until the 30-post check. All 2 winners share caption_style = word-pop; all 2 losers share caption_style = line. Evidence: pst_4c3219e2022cf5faba8c, pst_4bc96c056d904336a6aa, pst_d2d7a19f440f7c14b4c9, pst_66f2c447016fea2df44d. Reversible: yes: one line in the week plan.
3. Re-read the 1 disputed window(s) (instagram day 02 48h) in the platform app and enter the value that shows there; until then they stay out of every lift. Two readings of the same window disagree. Both are kept, neither is used. Reversible: yes.

## Data quality

- 1 window(s) closed with no in-window read (a late read is stored but never fills it): instagram day 07 24h.
- 1 disputed window(s): two readings disagree, both kept, neither used: instagram day 02 48h.
- 45 hold or watch cells are unavailable, shown as unavailable and never as zero.
- 0 orphan posts (no spec). Every post joins to its spec and script.

## What this review cannot say

These are organic posts and small numbers. A winner shows what went with a good week, not what caused it. Nothing here is tuned from it until 30 posts hold both a judge score and a lift.
