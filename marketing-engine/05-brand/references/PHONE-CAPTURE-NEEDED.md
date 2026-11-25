# Phone capture needed (HUMAN step, safe zones)

Status: NOT DONE. `05-brand/safe-zones.json` is `adopted_pending_phone_confirmation`.

Why: the adopted zone comes from the HyperFrames `--safe-zone` tables for TikTok, Reels and
Shorts, intersected. It is stricter than the SPEC starting values. Nobody has yet looked at it
inside the real apps on a real phone. An agent cannot do this: it needs a signed-in phone and
the real app chrome.

## What a team member does (10 minutes)

1. Render the proof clip (this file's folder holds nothing to upload, the clip is made by the pipeline):
   `06-templates/video/daily-v1/build.py --proof`  (writes `assets/generated/p05-safe-zone-proof.mp4`,
   a clip that draws the adopted zone and holds the hook, a day label and a caption on screen).
2. Put it on the phone and open it as a PRIVATE draft in each app: Instagram Reels, TikTok,
   YouTube Shorts. Do not publish. Private or "only me" only.
3. With the app UI showing (like button, caption, profile, progress bar), take one phone
   screenshot per app, with the clip paused on the frame that shows the hook, day label and caption.
4. For each screenshot run (crop it to the video area first so it is 9:16):
   `06-templates/motion/_tools/mb phone-overlay --image <file> --platform instagram|tiktok|youtube`
   It saves the screenshot and an overlay here and adds an entry to `safe-zones.json`
   (`verification.phone_captures`, state `recorded_awaiting_human_confirmation`).
5. Open each `phone-<platform>-<date>-overlay.png`. Pass condition: no app button, caption or
   progress bar touches the white box, and nothing from the video that matters sits in the red wash.
6. If something touches the box, edit `adopted` in `safe-zones.json`, run `mb sync && mb check`,
   re-take the screenshot. When all three pass, set `status` to `phone_confirmed`.

Rubric: D7 (safe zones backed by a phone screenshot) cannot pass until step 6 is done.
