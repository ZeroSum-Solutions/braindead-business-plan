# ANALYSIS: 7428977458147249450 (3D-printed neighborhood, $99k homes)

Creator Kane Kallaway. TikTok, posted 2024-10-23. 11.7M views, 88.6k shares. 60.4 s, 1080x1920, 23.976 fps.
Review: rea-video review merged by Claude (58/58 shots, `by=claude`, English). Files: `review_answers.json`, `breakdown.json`.

## Tool corrections (read first)
- The tool's "AI video" label is wrong. 47 of 58 shots changed label on review. The b-roll is archviz and CG renders (ICON house designs, Vitruvius interface renders, NASA/Mars habitat renders), press/product footage of the robots, and screen recordings of the Vitruvius UI. The speaker is Kallaway on camera, in his own voice. No TTS.
- The "TTS, female-leaning" voice guess is wrong for the same reason.
- ASR mishears: "I" / "Icon" is ICON; "Viruvius" is Vitruvius. The transcript is truncated in the 29-55 s block (one VTT cue holds about 26 s and ends "icons using th...").
- SFX files disagree: sound.md lists 2, packaging lists 5. I use 5 (about 0.8 per 10 s).
- Text OCR counts 157 items. That overcounts (same caption re-read per frame). My count is about 18 text events per 10 s (about 110 in total: caption chunks plus labels).
- Merged verdict still shows some shots as disputed ai_video (shot 7 and a few others); on the frames those are CG renders.

## Corrected transcript (against on-screen captions)
0.0 "This company 3D printed an entire neighborhood, all those houses were printed with those giant machines,"
5.4 "but get this, because they're printed, people can design wild looking homes that are actually affordable to build."
12.9 "The company behind this is called ICON, and to build their homes they designed two state-of-the-art robots: the Vulcan"
16.9 "and the Phoenix. Now the Phoenix is an insane feat of engineering, it's a multistory crane that can lay an entire home foundation in just 24 hours."
25.1 "But here's where it gets wild. ICON also built Vitruvius, an AI architect."
29.4 "You just type in what kind of house you want, bedrooms, bathrooms, style, and it helps you custom build your dream home. They have hundreds of unique designs and the customization is nearly endless."
38.3 "But here's why this all really matters. Companies like ICON could help solve the housing crisis."
43.0 "They think they can get construction costs down below $25 per square foot."
46.8 "That's eight times lower than California."
49.0 "All these design concepts you're seeing cost less than $99,000 to build."
52.9 "And one more thing. ICON is using this technology to build test structures for Mars."
58.3 "And not going to lie, that Mars 2 bed 2 bath is looking pretty sweet."
(Segment 29-55 s reconstructed from captions and the frames, not from ASR.)

## Hook (0-3 s)
- hook_words: "This company 3D printed an entire neighborhood, all those houses were printed with those giant machines,"
- On-screen 0-3 s: gold serif chunks "This company / 3D printed / an entire / neighborhood." and a red box "FUTURE OF HOMEBUILDING" with an up-arrow (in from about 0.5 s). Overlay repeats the voice and adds a second message (the red label gives the frame: future of homebuilding).
- hook_visual: frame 1 is a render of a printed wall/house at once (object, no face in the top half; Kallaway is in the bottom half). At 1 s a house render with the printer.
- hook_type: `this_thing` ("This company ..."). Secondary: wonder / scale claim.
- hook_named_entity: none in the hook (ICON is first said at 12.9 s).
- hook_number: none in the hook. First number is "24 hours" at about 21-24 s. Price held back.
- time_to_first_cut_s 0.50. shots_in_first_3s: 4.
- time_to_topic_clear_s: about 2.8 (object visible from 0; "3D printed an entire neighborhood" completes by 2.8 s).

## Rhythm and picture
- 60.39 s, 58 shots. cuts_per_10s 9.44 overall. Thirds: 10.9 / 7.9 / 9.4. Median shot 0.90 s. Longest 3.46 s (shot 35, the Vitruvius design mosaic).
- Layout: mixed. 77.1% vertical split screen (b-roll top, Kallaway bottom), 17.3% full-frame talking head, 5.6% picture-in-picture (shots 4-5: circular face over full b-roll). Kallaway is on camera in about 94% of the runtime if you count the split bottom half.
- Full-frame talking-head punch-ins are the rehook beats: shots 6 (6.2 s), 14 (11.2), 16 (13.1), 21 (18.1), 28 (25.1), 34 (32.3), 38 (38.3), 42 (43.0), 45 (46.8), 52 (52.9). Each is 0.6-2 s with one big white glow keyword.
- B-roll source: CG archviz renders about 59%, live/press footage about 22%, screen recording/UI about 9%, template/graphic cards about 6%. Not AI video.
- Camera motion: nearly every b-roll shot has a push or pan (smooth_move). Visual change at least every 1.5 s in 52 of 58 shots (H9 mostly holds; shots over 1.5 s: 6).
- Design fundamentals: layout thirds yes (text upper half, b-roll centre, speaker bottom); cinematic text yes (gold serif); red accent yes (red label boxes); dotted background no; shape theory partial.

## Text and captions
- caption_style: gold serif, 2-3 word chunks, centred on the seam between b-roll and speaker, one chunk per beat. Full-frame shots switch to single large white words with glow.
- Large labels separate from captions: "FUTURE OF HOMEBUILDING" (red box, 0.5 s), "But this..." (5.4 s), "VULCAN" (16.4), "PHOENIX" (17.2), "24 HOURS" (24.0), Vitruvius UI tag, "$25/FT2" (45.0), "8X LOWER" with script "California" (46.8), "$99,000" caption (51.0). About 10 labels.
- caption_coverage: close to 100% of speech.
- text_events_per_10s: about 18 (own count).

## Sound
- Voice: on camera, Kallaway's own voice, no voice-over. About 215 wpm (estimate; tool measures 3.0-3.9 words/s). Voice coverage about 72-80%.
- Music: 81 BPM bed, enters near 13 s, ends before the video, likely library music; ducked under voice.
- SFX: 5 (packaging) or 2 (sound.md). Pop at 27.0 on the Vitruvius label, whoosh at 45.3 on the $25 label. sfx_per_10s about 0.8.
- Silence beats: none over 0.4 s. Speech is continuous.

## Story (beats and rehooks)
| t | beat |
|---|---|
| 0.0 | hook: company 3D prints a neighborhood |
| 5.4 | twist/rehook: "but get this" |
| 7.4 | stakes: wild designs, actually affordable |
| 12.9 | context: ICON named; robots Vulcan, Phoenix |
| 20.9 | proof: foundation in 24 hours |
| 25.1 | rehook: "but here's where it gets wild" |
| 29.4 | mechanism: Vitruvius, type a prompt; hundreds of designs |
| 38.3 | rehook: "but here's why this all really matters" |
| 40.2 | stakes/implication: housing crisis |
| 43.0 | proof: below $25 per sq ft |
| 46.8 | proof: 8x lower than California |
| 49.0 | payoff: concepts under $99,000 (about 51 s, 84%) |
| 52.9 | rehook: "and one more thing" |
| 53.7 | Mars test structures |
| 58.3 | ending joke |
- Rehooks: 5.4, 25.1, 38.3, 52.9 (spoken) plus 10 full-frame punch-ins; gap between spoken rehooks 8-20 s.
- Open loops: "how is it affordable" (opened 0-5 s, closed 20.9-51 s), "what's the price" (implicit; closed at 51 s). Open at 25% (15 s): 2; at 50%: 2; at 75%: 1.
- numbers_count about 7: two robots, 24 hours, hundreds of designs, $25/sq ft, 8x, $99,000, 2 bed 2 bath.
- payoff_time_pct: about 84 (the $99,000 line; the $25 number lands at 75%).
- ending: opinion/joke, hard stop at 60.4 s. No CTA. No question.
- brand: ICON first spoken 12.9 s; 4 mentions; Vitruvius 1. NASA appears on screen at the end. No paid brand.

## Topic and outcome
- topic_angle: `insane_tech_object` / `company_story`. viewer_stake: wonder plus money (cheap housing). share_trigger: `wow_object`, with `useful_to_coworker` as a secondary (housing costs). Views 11.7M, shares 88.6k (0.76% share rate).

## Scene types (Joseph's 17)
`none` strictly. The format is news b-roll over a talking head, not an animation stack. Loose fits: type 1 one-object showcase (split b-roll + one label, shots 8-13, 46-51), type 10 UI elements (Vitruvius shots 29-30, 35-36), type 6 graphs and numbers (the $25/FT2 and 8X LOWER labels, 43-45). No type 17 CTA card.

## Why it worked
- H1 supports: the object (a printed house) is on screen at 0 s and named in a plain sentence; topic clear by 2.8 s.
- H2 supports: no CTA, wow-object share trigger, 0.76% shares per view.
- H3 supports: stakes ("affordable") at 7 s, "but get this" at 5.4 s, further rehooks at 25.1 and 38.3 s (the last is at 63%, so the "again before 40%" test passes at 25.1 s).
- H4 plausible, not tested here: 9.4 cuts per 10 s is high but within the format; the edit is a template. Needs the baselines.
- H7 contradicted: Kallaway is on camera the whole time (split) and full-frame 17% of the time. The b-roll is on screen about 83%, but it is a b-roll plus talking head hybrid.
- H8 supports: $25 at 75%, $99,000 at 84%, ending on a joke with no CTA.
- H9 mostly holds: 52 of 58 shots are 1.5 s or shorter; longest 3.46 s.
- H10 not testable from one video.
- Strongest reasons: (1) a concrete, visible, never-before-heard object in the first sentence with an immediate "but get this" twist; (2) a four-step escalation (robots, 24 hours, AI architect, $25/ft2 then $99k) with the price held to 84%; (3) hard-stop joke ending with no CTA and a clean "send to a friend who rents" share trigger.

```json
{
  "id": "7428977458147249450",
  "duration_s": 60.39,
  "shot_count": 58,
  "cuts_per_10s": 9.44,
  "median_shot_s": 0.90,
  "time_to_first_cut_s": 0.50,
  "shots_in_first_3s": 4,
  "hook_words": "This company 3D printed an entire neighborhood, all those houses were printed with those giant machines,",
  "hook_text_overlay": "This company / 3D printed / an entire / neighborhood. + red box FUTURE OF HOMEBUILDING (from 0.5 s)",
  "hook_type": "this_thing",
  "time_to_topic_clear_s": 2.8,
  "talking_head_share": 0.173,
  "broll_share": 0.827,
  "layout": "mixed",
  "caption_style": "gold serif 2-3 word chunks on the split seam; single large white glow words on full-frame punch-ins; red-box and oversized white labels",
  "text_events_per_10s": 18,
  "voice_wpm": 215,
  "music_bpm": 81,
  "sfx_per_10s": 0.8,
  "beats": [[0.0,"hook"],[5.4,"twist"],[7.4,"stakes"],[12.9,"context"],[20.9,"proof"],[25.1,"twist"],[29.4,"mechanism"],[38.3,"twist"],[40.2,"implication"],[43.0,"proof"],[46.8,"proof"],[49.0,"payoff"],[52.9,"twist"],[53.7,"proof"],[58.3,"ending_joke"]],
  "rehooks": [[5.4,"but get this"],[25.1,"but here's where it gets wild"],[38.3,"but here's why this all really matters"],[52.9,"and one more thing"]],
  "numbers_count": 7,
  "payoff_time_pct": 84,
  "ending": "opinion",
  "cta": "none",
  "brand_first_mention_s": 12.9,
  "brand_mentions": 4,
  "topic_angle": "insane_tech_object",
  "viewer_stake": "wonder",
  "share_trigger": "wow_object",
  "scene_types": ["none", "1_one_object_showcase", "10_ui_elements", "6_graphs_and_numbers"]
}
```
