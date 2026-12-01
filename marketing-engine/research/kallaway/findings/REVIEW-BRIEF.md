# Brief: visual review + per-video analysis (one agent, two videos)

Project: marketing-engine/research/kallaway. Each video already has a rea-video
breakdown at `breakdowns/<id>/` (VIDEO.md, video/*.md, shots/, storyboard.jpg, speech transcribed by
local ASR) and its media at `top-videos/<tiktok|youtube>/<id>.mp4`. Creator: Kane Kallaway.
Ranking context per video: `findings/dissection-set.csv`, `accounts/tiktok-ranked.csv`.

For EACH of your videos:
1. Read the rea-video skill: rea-video/skills/rea-video/SKILL.md`
   (Chinese; section "看图复核并入" = visual review and merge). You are the VLM (no VLM key is set).
2. `rea-video review breakdowns/<id>` → look at the images in review_tasks.json (all priority=high,
   at least every shot contact sheet, plus storyboard.jpg). Fill review_answers.json in English:
   label_probs, evidence, description, narrative (role + point), overlay_text, top-level cast, story
   (summary, hook, highlights), aspects. Known pitfall: the tool's "AI video" label on this creator is
   usually wrong; his b-roll is news/stock/press footage, screen recordings and renders, and the
   bottom half is often him on camera (split screen). Judge from the frames.
3. `rea-video apply-review breakdowns/<id> --by claude --lang en`, then `rea-video summary
   breakdowns/<id>/breakdown.json` to confirm it merged.
4. Write `breakdowns/<id>/ANALYSIS.md`: every variable in `findings/FRAMEWORK.md` section 3 (Hook,
   Rhythm and picture, Text and captions, Sound, Story, Topic and outcome) with values and timestamps,
   using the transcript (`video/timeline.md`, report "script" table) corrected against on-screen
   captions (ASR mishears names). Quote the first 3 seconds verbatim (spoken + on-screen text). Map
   scenes to Joseph's 17 scene types where they fit (`sources/joseph-notes.md`), else `none`. Then a
   short "Why it worked / didn't" section tied to the hypotheses in FRAMEWORK.md section 4, saying
   which hypotheses this video supports or contradicts, with evidence.
5. End ANALYSIS.md with a machine-readable block: a fenced ```json object with keys id, duration_s,
   shot_count, cuts_per_10s, median_shot_s, time_to_first_cut_s, shots_in_first_3s, hook_words,
   hook_text_overlay, hook_type, time_to_topic_clear_s, talking_head_share, broll_share,
   layout (split_screen/full_talking_head/full_broll/mixed), caption_style, text_events_per_10s,
   voice_wpm, music_bpm, sfx_per_10s, beats (list of [t, beat]), rehooks (list of [t, line]),
   numbers_count, payoff_time_pct, ending, cta, brand_first_mention_s, brand_mentions,
   topic_angle, viewer_stake, share_trigger, scene_types (list).

Rules: write only inside `breakdowns/<your ids>/`. Don't commit, don't download anything new, don't
use paid APIs. Done when both videos have a merged review (summary shows your review applied) and an
ANALYSIS.md with the json block; report per video: hook verbatim, hook type, layout, cuts/10 s,
beats, and the 2-3 strongest reasons it performed as it did.
