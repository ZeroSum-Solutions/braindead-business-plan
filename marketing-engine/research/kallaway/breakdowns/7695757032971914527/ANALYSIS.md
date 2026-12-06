# ANALYSIS: 7695757032971914527, "This company built one of the most advanced AI satellites in the world" (baseline_median, 2026-10-12)

Catalogue (2026-11-29): 34.0k views (1.0x era C median), 3,202 likes, 38 comments, 180 shares, engagement 10.06%, share rate 0.53%, 80.75 s, 59 shots.
Review: merged by claude (59/59 shots by eye). Tool's "AI video" label is wrong: b-roll is satellite imagery/stock, renders and detection graphics; the bottom half or a face circle is Kallaway on camera; voice is his own, not TTS. The sticker the tool found (44.6 s) is a false positive: his face in the corner circle.

## Hook (0 to 3 s)
- **Spoken, verbatim (0.04-about 4 s):** "This company built one of the most advanced AI satellites in the world".
- **On screen 0-3 s:** word captions "This company built / advanced / AI satellites / in the world." (white); a red-box label "THE FUTURE" with orange "AI SATELLITES" over the b-roll from 0.5 to 3.1 s; frame 1 is a dark blue space glow, then Earth-from-orbit footage with a faint satellite grid at 1.1 s. The label repeats the voice ("AI satellites").
- `hook_visual`: frame 1 dark blue, no distinct object; at 1 s a generic globe.
- `hook_type`: `this_thing` (a superlative statement about a company; no gap, no number, no oddity). `hook_named_entity`: none in the hook (Planet Labs at about 9.6 s). `hook_number`: none ("one of the most").
- `time_to_first_cut_s` 1.13; `shots_in_first_3s` 5; `time_to_topic_clear_s` about 3.0 ("AI satellites").
- The concrete image arrives at 4.0-7.4 s: "can detect the model of the car in your driveway from space", aerial footage with a "Hyundai Elantra" tag at 7.0 s. It is the video's best beat and sits after the hook.

## Rhythm and picture
- 80.75 s, 59 shots, 7.18 cuts/10 s (thirds: 9.7, 5.6, 6.7), median shot 1.13 s, longest 4.21 s (#50, full-frame talking head at 63.3 s, "I know you're thinking"), 19 of 59 shots longer than 1.5 s.
- Layout by duration: split screen 64%, full-screen b-roll with Kallaway in a small circle at top-left 22% (13 shots: the satellite and Earth shots at 3.6-4.5 s, 12-14 s, 41-53 s, 56-80 s), full-frame talking head 14% (7 shots: "from", "But", "And", "in", "I know what", the last line). He is fully visible 78% of the time.
- `broll_share` 86%. `broll_source`: satellite imagery and aerial city footage, renders of satellites and Earth (about 30%), detection-box graphics (airport planes at 29 s, tanker at 34-36 s), mosaic grids of satellite tiles (shots 11-13, 44-46), a "Pelican 4" title card (10.9 s). Nearly all of it is generic orbit imagery, none is an unusual object.
- `design_fundamentals`: same as the sibling video (no thirds layout, no dotted background, caption plus red label).

## Text and captions
- Word-by-word captions, 1 to 3 words, centred at the seam, bold white with dark outline, key words in orange or italic ("seconds" at the end). Coverage about 100%.
- Big labels: "THE FUTURE / AI SATELLITES" (0.5-3.1 s), "Pelican 4" (10.9 s), "OIL TANKER" data tag (34-36 s), "Hyundai Elantra" (7.0 s), "real time" (69-79 s).
- `text_events_per_10s` 21.5 as measured (174 items; includes OCR noise from satellite imagery labels).

## Sound
- Voice on camera, human; 277 words in 80.75 s = 206 wpm (the same rate as the hit), continuous, no pauses over 0.4 s.
- Music: tool tempo 122 BPM, F major, ends before the video; source unknown. SFX: 12 on the packaging timeline (whoosh, click, ding, pop; 8 in sound.md) = 1.0 to 1.5 per 10 s, mostly landing on label appearances ("These satellites" 3.5 s, "real time data" 34 s, "spreading." 73 s) and the last cut (79.7 s). Slightly denser than the hit (0.3), not enough to matter.

## Story
Beats (t in s): 0 hook (company, "most advanced AI satellites"); 4.1 proof ("detect the model of the car in your driveway"); 8.6 context (Planet Labs, Pelican 4 at 10.9 s); 13.7 mechanism (normal satellites downlink raw photos); 18.8 small twist ("but planet satellites have AI chips on board", full-frame "But"); 21.5 proof (a snapshot of an airport counts planes in half a second; military positioning; cars in a Walmart lot for shopping trends); 39.6 twist ("the real innovation is what happened when you link two"); 42.4 mechanism (wide-angle satellite scans strips, tells the second where to zoom); 59 payoff line ("a security system for the entire planet"); 64.2 objection ("privacy concerns"); 66 implication (weather, hurricanes, wildfires); 73 implication; 78 payoff ("real time detailed maps of the world available in seconds").
- `open_loops`: "what is the unique thing" (about 12.5 s, closed 13.7 s); "what is the real innovation" (39.6, closed about 59 s). Open at 25%: 0, 50%: 1, 75%: 0. Privacy is raised at 64.2 s and dropped within one sentence, so it never becomes a loop.
- `rehooks`: 18.8, 39.6, 64.2.
- `numbers_count` 3 (Pelican 4, half a second, two satellites) plus on-screen decorative IDs. `payoff_time_pct` about 73 (planet security-system line); closing line at 97%. No price, no scale number.
- `ending`: opinion plus hard stop ("in seconds.", 80.75 s). `cta`: none. `brand_first_mention_s` about 9.6 (Planet Labs; brand then four more times: "Pelican 4", "planet satellites" twice), but the brand is the subject, not an ad.

## Topic and outcome
- `topic_angle` `company_story`; `viewer_stake` `wonder` with a weak `fear` (surveillance); `share_trigger` not clear (fun fact "Walmart parking lot" at best; no one to send it to). 
- Catalogue: era C, organic, 1.0x median, share rate 0.53% (at the organic median), comment rate 0.11% (hit 0.34%).

## Joseph's 17 scene types
About 14 of 59 shots fit (24%): 1 one-object showcase (satellite renders 3.6 s, 10.9 s, 13 s, 20 s cutaway, device render 26.5 s); 3 multiple-videos showcase (satellite tile mosaics, 6 shots); 6 graphs and numbers (airport and tanker detection boxes). Rest `none`.

## What differs from the hit (the same editing template)
Measured on the same template, the craft is equal: cuts 7.18 vs 7.37 per 10 s, median shot 1.13 vs 1.21 s, first-third 9.7 vs 9.6 cuts/10 s, speaking rate 206 wpm in both, same split screen with centred word captions, same red label in the first 3 s, no CTA, opinion ending. What differs:
1. **Script template, not edit template.** The hit says "Scientists are building computers using living human brain cells" (the best caption pattern in the catalogue); this one is "This company built one of the most advanced AI satellites" (the "This company" pattern, median 43.5k, and this is at 34k).
2. **No strange object in frame.** Hit frame 1 = pink liquid in a dish, arrow-called at 2.8 s; baseline frame 1 = dark blue, then a generic globe under a "THE FUTURE" label. The baseline's concrete image (car in your driveway) arrives at 4-7 s, after a vague superlative.
3. **No curiosity rehook inside the first 7 s.** The hit's "here's the crazy part" lands at 6.0 s with the payload (living human brain cells). The baseline's first re-hook is 18.8 s and it is a mechanism turn.
4. **No number reveal and no catch.** The hit holds a number (40M W vs 20 W, 2,000,000X on a big counter) and a real problem (cells die above 98.6 F, "one massive problem"). The baseline lists capabilities; its one conflict (privacy) is raised and brushed off in one sentence. Its middle (42-59 s) is pure mechanism with the lowest cut rate (5.6 per 10 s).
5. **Stake and share trigger.** Hit: human-cell wonder and an ethics debate (7.5k comments, 1.63% shares). Baseline: a company's feature set with a vague surveillance worry; 38 comments, 0.53% shares.
6. **Face time.** The baseline spends 22% of the runtime in full-screen b-roll with a small face circle and only 14% in full-frame talking head, vs 5% and 32% in the hit.
7. **Brand placement.** Brand named at 9.6 s (12%) in the baseline vs 79.7 s (85%) in the hit, where it is the proof, not the subject.

## Why it did not break out
- **H1: supports** (hit opens on a concrete object, baseline opens on an abstract superlative; baseline's concrete item is after 4 s).
- **H3: mixed** (baseline has stakes at 4 s and three re-hooks at 18.8, 39.6, 64.2 s, so spacing alone does not separate them; the hit's rehooks are curiosity or objection beats, the baseline's are mechanism turns).
- **H4: strongly supported** (every rhythm, caption and sound variable is within 10% of the hit's, except SFX density, which is higher in the baseline).
- **H7: contradicted** (the baseline has less face time, not more).
- **H8: mixed** (no held-back number in the baseline; ending is an opinion in both).
- Cannot be shown from two videos: timing and distribution luck (H10) may explain part of the 65x gap; the topic and script differences above are the only checkable ones.

```json
{"id":"7695757032971914527","duration_s":80.75,"shot_count":59,"cuts_per_10s":7.18,"median_shot_s":1.13,"time_to_first_cut_s":1.13,"shots_in_first_3s":5,"hook_words":"This company built one of the most advanced AI satellites in the world","hook_text_overlay":"THE FUTURE / AI SATELLITES (red box and orange text, 0.5-3.1 s) + captions 'This company built', 'advanced', 'AI satellites', 'in the world.'","hook_type":"this_thing","time_to_topic_clear_s":3.0,"talking_head_share":0.78,"broll_share":0.86,"layout":"split_screen","caption_style":"word-by-word, 1-3 words, centred at the seam, bold white with dark outline, orange key words","text_events_per_10s":21.5,"voice_wpm":206,"music_bpm":122,"sfx_per_10s":1.2,"beats":[[0,"hook"],[4.1,"proof"],[8.6,"context"],[13.7,"mechanism"],[18.8,"twist"],[21.5,"proof"],[39.6,"twist"],[42.4,"mechanism"],[59,"payoff"],[64.2,"twist"],[66,"implication"],[73,"implication"],[78,"payoff"]],"rehooks":[[18.8,"but planet satellites have AI chips on board"],[39.6,"but the real innovation is what happened when you link two"],[64.2,"I know you're thinking privacy concerns"]],"numbers_count":3,"payoff_time_pct":73,"ending":"opinion","cta":"none","brand_first_mention_s":9.6,"brand_mentions":4,"topic_angle":"company_story","viewer_stake":"wonder","share_trigger":"none_clear","scene_types":["1","3","6","none"]}
```
