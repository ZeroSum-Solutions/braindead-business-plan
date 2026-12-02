# Monday review, week 2026-W49

Computed by `analyst-v1.0.0` from the live tables at 2026-11-30T15:00:07Z, window 7d. Reporting cohort: posts whose 7d read arrived in the 7 days before 2026-11-30 (0 of 0 posts). Every figure below was computed by code from stored rows; no model wrote a number. Lift = a post's value divided by the median of the trailing 10 earlier comparable posts (same platform, format and length band, same window), and needs at least 3 of them. Winner: lift 1.5 or more on 3-second hold or average watch. Loser: 0.6 or less.

## Decide this Monday

Three changes and one experiment are proposed below. None is applied. Say yes or no to each; the answer is recorded in the `reviews` row.

## Judge calibration

**not tuned: 0 of 30 needed posts have both a judge score and a lift (0 posts exist). No judge threshold or weight was changed.**

- carbon: not tuned, 0 of 30 needed posts have this judge's score and a lift
- grok: not tuned, 0 of 30 needed posts have this judge's score and a lift
- opus: not tuned, 0 of 30 needed posts have this judge's score and a lift
- sol: not tuned, 0 of 30 needed posts have this judge's score and a lift

## Winners (0)

No winners this week.

No winners this week.

## Losers (0)

No losers this week.

No losers this week.

0 posts sit between the thresholds. 0 posts have no lift yet (fewer than 3 comparable earlier posts, or the metric is unavailable); they are not called.

## One experiment

- **Variable:** ending_type: stakes against question.
- **Hypothesis:** Posts with ending_type=stakes get a higher average-watch lift than posts with ending_type=question, all else equal. Basis: no field separates winners from losers yet, so the test starts on the script ending, which the week plan already varies. Organic posts, small numbers: a pointer, not proof of cause.
- **Stop rule:** Post 6 per arm (12 posts), one arm per slot, alternating, every other spec field held the same. Stop at the first of: 12 posts read at 7d; 2027-01-11; an arm whose first 3 posts all have lift at or below 0.6 (drop that arm). Judge on average-watch lift only (posts on a platform that gives no avg watch s read are left out of the count and not replaced by another metric). Call a winner only if its median 7d average-watch lift is at least 0.3 higher AND it beats its paired post in at least 5 of 6 pairs; otherwise record 'no difference' and end it.
- **Status:** proposed. A person starts it or drops it.

### Earlier experiments against their stop rules

- Experiment exp_5bf1e1d007da609935aa (ending_type: stakes against question) was proposed for week 2026-W48 and no person has started it. Nothing is counted against its stop rule.

## Three proposed changes

1. Start the experiment below on the next free slot, then change nothing else in the week plan. One variable at a time keeps the result readable. Reversible: yes.
2. Hold the week plan as it is and collect reads until 30 posts have a judge score and a lift. Below 30 posts the judges stay untuned. Reversible: yes.
3. Add the 7d read date of every post to the calendar so no window closes unread. Missed windows cannot be recovered. Reversible: yes.

## Data quality

- 0 window(s) closed with no in-window read (a late read is stored but never fills it): none.
- 0 disputed window(s): two readings disagree, both kept, neither used: none.
- 0 hold or watch cells are unavailable, shown as unavailable and never as zero.
- 0 orphan posts (no spec). Every post joins to its spec and script.

## What this review cannot say

These are organic posts and small numbers. A winner shows what went with a good week, not what caused it. Nothing here is tuned from it until 30 posts hold both a judge score and a lift.
