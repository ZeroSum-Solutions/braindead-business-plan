# Safe-zone evidence

Version: safe-zones.json 0.1, brand 0.1.0-prename. Status: `adopted_pending_phone_confirmation`.

## What is proven now (automated)

| Check | Command | Result |
|---|---|---|
| No element outside the TikTok, Reels and Shorts clear bands | `hyperframes check` with the default `--safe-zone` (run by `mb check`) | 12 of 12 blocks, 0 `outside_safe_zone` findings. Output: `06-templates/motion/_reports/check-all.txt` (it also holds the two 16:9 footage blocks, match-push and presenter-split, which pass the same check) |
| Adopted zone drawn over a real block frame | `mb overlay` | `05-brand/references/safe-zone-overlay-360x640.png` |
| Text under 28 px or contrast under 4.5:1 | same check run | 0 findings |

The overlay colours: white outline = adopted content zone (stepped: x 120-888 for y 288-840, x 120-780 for y 840-1248); violet box = caption
band (x 120-780, y 1000-1248); amber boxes = platform UI areas; red wash = outside the zone.

## What is NOT proven yet (needs a person)

A phone screenshot of a private draft in each app. The overlay above is drawn on a render, not on
a phone. Steps and the one-command ingest: `PHONE-CAPTURE-NEEDED.md`.

## Known tight spots

- hook-title: the fourth line of the default hook ends at about y 1000, on the top edge of the
  caption band. Captions start after the hook exits, so they do not collide in daily-v1. If a hook
  grows to five lines the 7-word limit already prevents it.
- Any text box that reaches below y 840 must end at x 780 (TikTok lower band). Blocks follow this.
