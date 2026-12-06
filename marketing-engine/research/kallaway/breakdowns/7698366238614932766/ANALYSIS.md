# ANALYSIS 7698366238614932766 (repost, 39.9k views)

Visual review: claude, 65/65 shots merged (`rea-video apply-review --by claude`). Note: the tool's "AI video" label was wrong for
this video: the host layer is live action (Kallaway, own studio), the b-roll is Terafab concept renders (3D), press/event footage
(Musk, Jensen Huang), stock and promo footage, plus a few template graphics. Source of speech: local ASR, corrected against captions
("Eon" = Elon, "Terraab" = Terafab, "Gock" = Grok, "Opimus" = Optimus). The voice is Kallaway's own, not TTS (the tool's TTS guess is wrong).

This is the repost of 7676104609177423134. The frames, audio, shots and text are the same edit (see PAIR-COMPARISON.md). All picture, sound and story values below are the same as the original; only the catalogue numbers and caption differ. OCR text counts are 186 vs 183 (noise from re-encoding).

Catalogue: 39,900 views (1.1x era median), 3,104 likes, 82 comments, 187 shares, posted 2026-10-19 (60 days after the original), caption "Elon is now creating the largest building in human history... #tech #ai..."

## 1. Hook (0 to 3 s)
- `hook_words`: "Elon is now creating the biggest building in human history, the Terafab" (0.0 to 4.0 s, one sentence).
- `hook_text_overlay`: 0.0 s "THE" slides in; 0.5 to 4.1 s title card "THE TERAFAB IS INSANE" (TERAFAB orange). Word captions in the first 3 s: "Elon is" (0.0), "now creating" (0.5), "the biggest" (1.0), "building" (1.9), "in" (2.5), "human", "history" (2.7 to 3.1). Captions repeat the voice; the title adds the verdict "insane".
- `hook_visual`: frame 1 (0.0 s) Elon Musk on a blue-lit stage with a microphone; 0.5 s Terafab 3D slabs on top and Kallaway on the bottom half; no face-only opening, a named person is on screen at 0 s.
- `hook_type`: news_just ("Elon is now creating...") with a superlative bold claim.
- `hook_named_entity`: Elon at 0.0 s (spoken and on stage footage); Terafab at 0.5 s (title) and 3.8 s (spoken).
- `hook_number`: none in the hook (the first number is "three times bigger than Central Park" at about 11.5 s).
- `time_to_first_cut_s`: 0.50. `shots_in_first_3s`: 5 (cuts at 0.50, 1.13, 1.79, 2.50 s).
- `time_to_topic_clear_s`: 2.5 (renders plus title name the object from 0.5 s; "biggest building in human history" is complete at 3.1 s).

## 2. Rhythm and picture
- 83.96 s, 65 shots, 64 cuts: 7.6 cuts per 10 s overall (thirds: 7.9, 7.5, 7.5). Median shot 1.04 s, mean 1.29 s, longest 4.96 s (shot 14, the Manhattan map), then 4.46 s (shot 15, "1700 football fields long") and 3.34 s (shot 58).
- Layouts by time: split screen (b-roll on top, Kallaway bottom, small caption between) 42.4 s = 51% (31 shots); full talking head 18.1 s = 21% (13 shots); full b-roll with no host 15.3 s = 18% (13 shots); b-roll with a round host cam 8.2 s = 10% (8 shots). Host visible in some size 72% of the time; full-frame host 21.5%.
- Pattern: the host returns full-frame every 4 to 10 s with a single big caption word, which resets attention after b-roll stretches; 56 to 82.7 s is the exception (12 shots of full b-roll, no host for about 12 s, 70.6 to 82.7 s), then he is back for "Never bet against Elon".
- B-roll source: Terafab concept renders and 3D (48% of shot time by the tool's merged count), press/event, stock and promo footage (21%), template graphics (map overlay, Grok typing card, "200 billion" text, about 6%). No screen recordings, no real AI video found.
- `visual_change_rate`: a new picture roughly every 1 s; captions change every 0.3 to 0.6 s.
- `camera_motion`: b-roll is nearly all slow push, pan or drift; host shots are fixed with a slight punch-in/out between layouts.

## 3. Text and captions
- Caption chunk: 1 to 3 words, centred, white sans with a soft shadow; small size between split halves, large bold or italic serif (e.g. "insane", "realize") on full host shots.
- Coverage: nearly 100% of speech (about 270 words, one chunk per phrase). Estimated caption events about 15 per 10 s; raw OCR lists 183 text items (noisy, includes map labels and clipped words).
- Keyword labels: title card "THE TERAFAB IS INSANE" (0.5 to 4.1 s), map labels (Manhattan boroughs, "The TeraFab complex", "3X", "COVERS CENTRAL PARK", 8.3 to 13.3 s), "700 / 1700 football fields long" (13.3 to 17.7 s), "MASTER PLAN" 3D letters (about 21.7 s), "Gro|" typing card (38.4 s), "200 billion AI chips per year" (about 61.9 to 65 s).
- Design fundamentals (Joseph): cinematic text up top, visual centre, speaker bottom: partly (split screen, but the host is a full-width video, not a masked cut-out); palette dark with an orange (not red) accent: partial; dotted or half-tone background, shape theory with 20 px rounded cards: only in 57 to 64 (rounded panels). Mostly no.

## 4. Sound
- Voice: on camera, Kallaway's own voice, about 193 words per minute (270 words in 84 s), voice on 72% of the duration, very fast and emphatic.
- Music: no distinct music bed audible; the separated "music" stem is a low residue (mean -30 dB). `music_bpm` null.
- SFX: 9 events in the packaging timeline (sound.md lists 7): ding 1.4 s, whooshes 12.9, 14.0, 20.7, 83.5 s, clicks 16.0, 39.3, 82.6 s, ding 32.3 s. About 1.1 per 10 s, lands on text appearing, not on cuts.
- Silence beats: none over 0.4 s found; the ending line "Never bet against Elon" ends the audio at the video end.

## 5. Story
Beat list with the original timestamps (s): hook 0.0; stakes 4.3 ("I don't think people realize just how insane"); proof 8.3 (Manhattan map, 3x Central Park); proof 13.3 (1700 football fields); twist 17.7 ("but the wildest part ... isn't even the size, it's the master plan"); context 21.7 (Elon asked all the chip makers to buy everything); proof 28.0 ("total chip supply is only 2% of what he needs" for Tesla, SpaceX, Grok, Optimus); mechanism 39.0 (not a play to disrupt, the only way to keep projects alive); implication 48.0 (his own chip factory, ultimate competitive advantage); proof 56.8 (200 billion AI chips per year); payoff 70.7 (master plan summary, 50x existing chip supply, orbital data centres); payoff/opinion 82.7 ("Never bet against Elon").
- `open_loops`: "master plan" opens at 17.7 s and closes at 70.7 s; "why Elon had to build it" opens at 17.7 s and closes at 39 to 48 s. Open at 25% (21 s): 2 (master plan, why); at 50% (42 s): 1 (master plan); at 75% (63 s): 1.
- `rehooks`: 4.3, 17.7, 70.1 (see json).
- `numbers_count`: 5 said (three times Central Park, 1700 football fields, 2%, 200 billion, 50x); shown also "700".
- `payoff_time_pct`: 84% (master plan summary at 70.7 s). The biggest number (200 billion) lands at about 74% (62 s).
- `ending`: opinion, hard stop at 83.96 s. `cta`: none (no follow, no keyword).
- Brand: no sponsor, no product CTA.

## 6. Topic and outcome
- `topic_angle`: company_story (Elon / Tesla supply chain); `viewer_stake`: wonder (scale) plus fandom (Musk); `share_trigger`: wow_object (the size comparisons).
- Catalogue numbers: eng rate 8.45%, share rate 0.47% (187 / 39.9k), comment rate 0.21%, class organic, era C. Per view, likes and shares are 70-86% of the original; reach is 58x lower.

## 7. Scene types (Joseph's 17)
Shots 2 to 4: one-object showcase (1) fits loosely (title on top, object, host bottom). Shots 14, 15, 50, 51: graphs and numbers (6). Shot 31: UI element (10). The other 56 shots (86%) are news/stock b-roll or full talking head and fit `none`. Fit rate 9/65 shots (14%), well under half: this is the b-roll news format, not Joseph's animated-scene format. Per the framework risk table, the playbook likely needs two formats.

## 8. Why it worked / didn't
- H10 repost outcomes are distribution luck: supports. The edit is identical (every frame SSIM >= 0.963, audio bit-identical), so the gap is not an edit effect. Viewers who did see it reacted at a similar rate (engagement 8.45% vs 9.86%, share rate 0.47% vs 0.68%), so the content still resonated; it was shown to far fewer people.
- Candidate causes, not testable here: a re-upload of a video already on the account may get less test-audience reach; the story was already told 60 days earlier to the same followers; news timing (Terafab was fresh on 2026-08-20); the caption lost "(Terafab)" and the hook phrase changed from "is creating" to "is now creating ... largest ...", plus hashtags #tech #ai instead of #ai, which does not change what the viewer sees.
- The hypotheses H1, H3, H8 are judged on the original; the repost shows the same edit does not guarantee the outcome, which weakens any claim that the edit decides the hit.
Strongest reasons for the low result: (1) same story already published and seen; (2) a late, lower-reach distribution after a re-upload; (3) no edit change that could add a new hook.

```json
{
 "duration_s": 83.96,
 "shot_count": 65,
 "cuts_per_10s": 7.6,
 "median_shot_s": 1.04,
 "time_to_first_cut_s": 0.5,
 "shots_in_first_3s": 5,
 "hook_words": "Elon is now creating the biggest building in human history, the Terafab",
 "hook_text_overlay": "Title card 'THE TERAFAB IS INSANE' (TERAFAB in orange) from 0.0 s, plus word captions 'Elon is / now creating / the biggest / building / in / human / history'; the title adds the second message 'insane', captions repeat the voice",
 "hook_type": "news_just+bold_claim",
 "time_to_topic_clear_s": 2.5,
 "talking_head_share": 0.215,
 "broll_share": 0.785,
 "layout": "mixed (split_screen 51%, full_broll 18%, full_talking_head 21%, broll+PIP cam 10%)",
 "caption_style": "1-3 word chunks; small white sans between split halves and over b-roll; big white bold or italic-serif single words at chest height on full talking head; orange highlight only in title",
 "text_events_per_10s": 15,
 "voice_wpm": 193,
 "music_bpm": null,
 "sfx_per_10s": 1.1,
 "beats": [
  [
   0,
   "hook"
  ],
  [
   4.3,
   "stakes"
  ],
  [
   8.3,
   "proof"
  ],
  [
   13.3,
   "proof"
  ],
  [
   17.7,
   "twist"
  ],
  [
   21.7,
   "context"
  ],
  [
   28.0,
   "proof"
  ],
  [
   39.0,
   "mechanism"
  ],
  [
   48.0,
   "implication"
  ],
  [
   56.8,
   "proof"
  ],
  [
   70.7,
   "payoff"
  ],
  [
   82.7,
   "payoff"
  ]
 ],
 "rehooks": [
  [
   4.3,
   "I don't think people realize just how insane this project actually is"
  ],
  [
   17.7,
   "but the wildest part of this project isn't even the size of the building, it's the master plan for why Elon had to build it"
  ],
  [
   70.1,
   "so the master plan in summary is this"
  ]
 ],
 "numbers_count": 5,
 "payoff_time_pct": 84,
 "ending": "opinion",
 "cta": "none",
 "brand_first_mention_s": 3.8,
 "brand_mentions": "no sponsor; subject brands Terafab (title 0.5 s, spoken 3.8 s), Tesla, SpaceX, Grok, Optimus, AMD, Nvidia shown as b-roll",
 "topic_angle": "company_story",
 "viewer_stake": "wonder",
 "share_trigger": "wow_object",
 "scene_types": [
  "one-object showcase (shots 2-4)",
  "graphs and numbers (14, 15)",
  "UI elements (31)",
  "graphs and numbers (50-51)",
  "none (about 56 of 65 shots)"
 ],
 "id": "7698366238614932766"
}
```
