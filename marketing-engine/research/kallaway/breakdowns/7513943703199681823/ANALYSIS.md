# ANALYSIS: 7513943703199681823, "Scientists are building computers using living human brain cells" (organic hit, 2025-06-09)

Catalogue (2026-11-29): 2.2M views (62.7x era B median), 239.3k likes, 7,471 comments, 35.9k shares, engagement 12.85%, share rate 1.63%, 93.6 s, 1080x1920, 70 shots.
Review: `rea-video review` merged by claude (70/70 shots by eye). The tool's "AI video 88%" label is wrong: the top half is stock/lab/news footage, renders, UI screen recordings and graphics, the bottom half is Kallaway on camera. The "TTS female voice" guess is also wrong: he speaks on camera (lips match the voice). The persistent "KITHE/KITH" text in OCR is noise.

## Hook (0 to 3 s)
- **Spoken, verbatim (0.07-3.52 s):** "This is a breakthrough in the future of computing that pink liquid,"; continues to 6.8 s: "it's full of living human brain cells and here's the crazy part, scientists are combining those brain cells with traditional silicon to build computers that are alive."
- **On screen 0-3 s:** word captions "This / breakthrough / in the / of computing." (yellow, brown outline) in the middle seam; red box label "MAJOR COMPUTING BREAKTHROUGH" (white and yellow type) over the b-roll from 0.0 to 2.8 s; at 2.8 s the b-roll is a pink-liquid dish with a red arrow and caption "That pink liquid." The label repeats the voice (adds "major") rather than a second message.
- `hook_visual`: frame 1 = macro of a petri dish with pink liquid (top half), Kallaway talking with a hand gesture (bottom half). At 1 s: lab robot pipetting; the pink dish returns at 2.8-3.6 s with the arrow.
- `hook_type`: `curiosity_gap` (secondary `bold_claim`; the first sentence is vague, the payload "living human brain cells" comes at 3.5 s).
- `hook_named_entity`: none. `hook_number`: none in 3 s (first number "40 million watts" at 51 s).
- `time_to_first_cut_s` 1.13; `shots_in_first_3s` 4; `time_to_topic_clear_s` about 6.8 (brain cells plus computers); "computing" is said at 2.7 s but only the arrow-marked pink dish makes it concrete at 2.8 s.

## Rhythm and picture
- 93.6 s, 70 shots, 7.37 cuts/10 s (thirds: 9.6, 6.4, 6.4), median shot 1.21 s, longest 3.71 s (#67, full-frame talking head at 84.8 s, "but over time..."), 23 of 70 shots longer than 1.5 s.
- Layout by duration: split screen (b-roll top, him bottom) 63%, full-frame talking head 32% (16 shots; mostly on emphasis words: "And", "that", "It's pretty", "listen", "SUPER", "But...", the closing line), full-frame b-roll 5% (glowing brain renders at 3.6-5.9 s, pink dish with arrow, "Why" graphic with a face circle at 21.9 s). He is visible 95% of the time.
- `broll_share` 68% of runtime shows b-roll. `broll_source`: stock/lab footage (about 45 shots), renders and stock animation (brain, Pong TV, device renders), screen recordings and UI (Gemini chat at 36.5-38.4 s, device readout 4.91 / 20.76 at 9.1 s and 79.9 s), graphics (binary digits, "SYSTEM ERROR" card at 54 s, green LED grids, a red vs blue watts comparison at 50.7 s), product shots (Cortical Labs device at 80-92 s). No generative AI video seen.
- `visual_change_rate`: a picture change about every 1.2 s; per-shot camera is mostly slow push or drift on stock clips.
- `design_fundamentals`: layout thirds no (50/50 split instead); cinematic text no (word captions plus big keyword labels); palette partly (yellow/brown caption, red label boxes); dotted background no; shape theory no.

## Text and captions
- Word-by-word captions, 1 to 3 words per chunk, centred on the seam between b-roll and face, bold, yellow fill with brown outline, key words highlighted (blue/white on a few). Coverage about 100% of speech.
- Large keyword labels separate from captions: "MAJOR COMPUTING BREAKTHROUGH" (0-2.8 s), "human brain cells" (5 s, 150+ px), "alive!" (11.4 s), "Why" (21.9 s), "SUPER" (about 45 s), "But..." (64.8 s), "2,000,000X" counter (57 s). Counters 10 (oxygen readouts and the 2,000,000X).
- `text_events_per_10s` 27.4 as measured (256 items; inflated by OCR of b-roll text and counters; caption chunks alone are roughly 14 per 10 s).

## Sound
- Voice: on camera, human, no TTS. 321 words in 93.6 s = 206 wpm overall, no pauses over 0.4 s (voice on 79% of the tool's mask; continuous).
- Music: a bed from 13.5 s to the end, tool tempo 80 BPM (could be 40 or 159), source unknown (probably library), section changes at 12.5, 31.5, 58, 65, 70 s; 17% of cuts on a beat (chance 15%), so cuts are not beat-locked. Ends with the video.
- SFX: 3 hits found (ding 5.7 s on a cut, other 26.8 s, click 57.1 s on the "2,000,000X" counter) = 0.3 per 10 s. Almost no sound design.

## Story
Beats (t in s): 0 hook (pink liquid, "breakthrough"); 3.5 stakes ("living human brain cells"); 6.0 rehook ("here's the crazy part"); 6.8 mechanism (combine cells with silicon, "computers that are alive"); 12.2 context ("biocomputing"); 15.8 mechanism (neurons think and learn); 19.6 rehook (viewer objection "why are they doing this"); 26.5 rehook ("well listen to this"); 31.5 mechanism (no training needed, vs AI energy and data); 47.6 implication ("super efficient"); 50.7 proof (40 million watts vs 20 watts, "2 million times"); 61 implication ("secret weapon" for hardest computing problems); 65.3 twist ("one massive problem": cells die away from 98.6 F, chips run hot; "But..." full-frame at 64.8 s); 72.6 twist deepens ("wild situation", almost impossible to keep alive); 79.7 proof (Cortical Labs sells them for $35,000); 83.7 implication (stability will come); 89 payoff (living computers that think like humans).
- `open_loops`: "what is the pink liquid" (opened 0, closed 3.5-6.8); "why do this" (19.6, closed 31.5); "what is the catch" (65.3, closed 72.6, left open to 89 as hope). Open at 25%: 1, at 50%: 0 (proof just closed), at 75%: 1.
- `rehooks`: 6.0, 19.6, 26.5, 65.3, 72.6 (five; the gap between them is 6 to 14 s until 26.5, then a 39 s run of pure mechanism/proof, then 65 s twist).
- `numbers_count` 5 said (40 million watts, 20 watts, 2 million times, 98.6 F, $35,000) plus on-screen oxygen readouts. `payoff_time_pct` 85 (the $35,000 product proves it is real; the thesis line lands at 96%). The headline number is not in the hook.
- `ending`: opinion plus hard stop ("I think soon we're going to have living computers that literally think like humans", cut at 93.5 s). `cta`: none. `brand_first_mention_s` 79.7, `brand_mentions` 1 spoken (Cortical Labs, ASR "Quatical") plus its logo on screen 80-92 s; Gemini appears on screen only (37 s).
- Silence: none. The longest uninterrupted shot is 3.7 s.

## Topic and outcome
- `topic_angle` `science_breakthrough`; `viewer_stake` `wonder` (with an ethics and fear undertone: growing human brain cells); `share_trigger` `wow_object` plus `debate` (7,471 comments, the most of the tech hits).
- Catalogue: era B, organic, 62.7x median, share rate 1.63% (about 3x the organic median 0.56%).

## Joseph's 17 scene types
Fit about 17 of 70 shots (24%): 1 one-object showcase (pink dish with arrow 2.8-3.6 s, Pong TV 18.7 s, devices at 80-92 s); 12 brain animations (glowing brain 3.6-5.9 s, "Why" brain graphic 21.9 s); 8 Claude and AI prompt scenes (Gemini window 36.5-38.4 s); 6 graphs and numbers (watts comparison and "2,000,000X" 50-61 s); 10 UI elements (device readouts, digit demo 45 s). The rest `none`. Fewer than half fit, as FRAMEWORK.md section 5 predicted for this content line.

## Why it worked
- **H1 concrete-object hook: supported.** Frame 1 is a physical object (pink liquid dish); the red arrow and caption "That pink liquid" point at it at 2.8 s; the claim "living human brain cells" at 3.5 s is a body-and-wonder image, not a product feature.
- **H3 stakes then twist: supported.** Rehook "here's the crazy part" at 6.0 s (6% in), objection-then-"listen to this" at 19.6 and 26.5 s, a real twist at 65 s (70%, "one massive problem") with a full-frame "But..." beat, and a hopeful opinion close. The twist is emotional (alive things die when hot), not technical.
- **H8 number held back: mixed.** 2,000,000X at 55-61 s (62%) and $35,000 at 79.7 s (85%) come late; the ending is an opinion, no CTA. Fits the pilot pattern but the hook itself carries no number.
- **H4 edit is table stakes: supported by this pair** (see the sibling analysis: 7.37 vs 7.18 cuts/10 s, 206 vs 206 wpm, identical caption and layout).
- **H7 low talking-head share: contradicted here.** He is on screen 95% of the time (32% full frame); the hit has more face time than the baseline (78%).
- H2: no CTA and a high share rate (1.63%), but the share trigger is wow and debate, not one named audience. Not separable from the baseline on CTA.
- Topic: the "Scientists are..." caption template is the catalogue's best (median 462k); the content is the most shareable science object type (living human cells), with the highest comment count of the set.

```json
{"id":"7513943703199681823","duration_s":93.6,"shot_count":70,"cuts_per_10s":7.37,"median_shot_s":1.21,"time_to_first_cut_s":1.13,"shots_in_first_3s":4,"hook_words":"This is a breakthrough in the future of computing that pink liquid,","hook_text_overlay":"MAJOR COMPUTING BREAKTHROUGH (red box label, 0-2.8 s) + captions 'This breakthrough in the of computing.' + 'That pink liquid.' with red arrow at 2.8 s","hook_type":"curiosity_gap","time_to_topic_clear_s":6.8,"talking_head_share":0.95,"broll_share":0.68,"layout":"split_screen","caption_style":"word-by-word, 1-3 words, centred at the seam, bold yellow with brown outline, keyword highlights, big keyword labels","text_events_per_10s":27.4,"voice_wpm":206,"music_bpm":80,"sfx_per_10s":0.3,"beats":[[0,"hook"],[3.5,"stakes"],[6.8,"mechanism"],[12.2,"context"],[15.8,"mechanism"],[31.5,"mechanism"],[47.6,"implication"],[50.7,"proof"],[61,"implication"],[65.3,"twist"],[72.6,"twist"],[79.7,"proof"],[83.7,"implication"],[89,"payoff"]],"rehooks":[[6.0,"here's the crazy part"],[19.6,"Now if you're like me, you're probably wondering one thing why are they doing this"],[26.5,"Well listen to this"],[65.3,"There is just one massive problem"],[72.6,"so we have this wild situation"]],"numbers_count":5,"payoff_time_pct":85,"ending":"opinion","cta":"none","brand_first_mention_s":79.7,"brand_mentions":1,"topic_angle":"science_breakthrough","viewer_stake":"wonder","share_trigger":"wow_object","scene_types":["1","12","8","6","10","none"]}
```
