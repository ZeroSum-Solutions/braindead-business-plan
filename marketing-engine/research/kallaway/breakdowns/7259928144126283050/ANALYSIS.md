# ANALYSIS: 7259928144126283050 "Animated content just changed forever"

TikTok 2023-07-26, 79.2 s, 7.6M views, 14.5% engagement, 96k shares (most on the account), era A, organic hit (rank sources: `findings/dissection-set.csv`, `accounts/tiktok-ranked.csv`). Review merged by claude (51/51 shots). Tool corrections: the "AI video" label is wrong; the bottom or full frame is Kallaway on camera (real), b-roll is South Park show footage and screen recordings of Fable's demo. The tool's "TTS voice-over" guess is also unreliable: he is on camera with mouth in sync, so the voice is his own (not verified by ear).

## Hook (0-3 s)
- Spoken, verbatim: "This is going to blow your mind. This company, Fable, figured out how to use AI to recreate South Park" (ASR: "This is going blow your mind This company fable figured out..."; "fable" confirmed by "FABLE" on his shirt at 1.5 s and the Fable tweet at 67 s). First full stop at about 2.0 s.
- On-screen text 0-3 s, verbatim: "This is gonna" (0.0), "blow your mind." (0.4-1.5), "This company" (1.5), then "figured out" (2.0). It repeats the voice (word-by-word caption), adds no second message. Caption is yellow bold, at the lower third.
- hook_visual: frame 1 is Kallaway full-frame, direct to camera, black cap; at 0.4 s split screen with a Stranger Things mind-blown clip (Eleven, hands at head); at 2.0 s South Park kids at the bus stop. The named object (South Park) is on screen at 2.0 s.
- hook_type: `curiosity_gap` (bold claim "blow your mind") with `this_thing` structure ("This company..."); `news_just` is implied.
- hook_named_entity: South Park at about 4.5 s spoken (on screen 2.0 s), Fable at 1.5 s (shirt, label) and 3.0 s spoken.
- hook_number: first number "1,200 characters" at about 15 s (late).
- time_to_first_cut_s 0.38; shots_in_first_3s 4 (0.0, 0.4, 1.5, 2.0).
- time_to_topic_clear_s about 4.5 (AI recreates South Park); 2.0 s by picture.

## Rhythm and picture
- duration 79.2 s, 51 shots, 6.3 cuts per 10 s (thirds: 24, 13, 14 shots, so 9.1 / 4.9 / 5.3 per 10 s: fast start then slower).
- median shot 1.1 s; longest 5.7 s (shot 27, 28.8-34.4 s, the Simulation map panning while he explains agent roaming); shortest 0.38 s.
- layout: mixed. 19 shots (30% of time) full-frame talking head; 32 shots split screen with b-roll in the top half and Kallaway in the bottom half. He is on camera 100% of the time.
- talking_head_share: 1.00 on camera (0.30 full-frame, 0.70 split-screen bottom). broll_share 0.70 (top half).
- broll_source: South Park show footage and stills (about 31% of time), screen recordings and tweet screenshots of Fable's Simulation (about 21%), AI-generated South Park-style stills tagged "AI generated" (shots 23-25) and South Park-style Harrison Ford and Marc Andreessen avatars (shots 39-40), one film clip (Stranger Things). No 3D render and no AI video in the strict sense.
- camera_motion: b-roll has slow push and pan in about a third of shots; the talking head is locked off with handheld-like zooms in post.
- visual_change_rate: new picture about every 1.1 s (median); b-roll changes with each new sentence.

## Text and captions
- Caption: word-by-word, 1-3 words per chunk, yellow bold with black outline, centred at the split line (about 55% down), 136 subtitle lines. Burned-in labels from the source clips (South Park Elementary sign, "AI generated" tags, "THE SIMULATION") belong to the b-roll.
- caption_coverage about 95% of speech. keyword_labels 0 (no separate big labels). text_events_per_10s about 17 (136 caption lines in 79 s plus 3 styled text).
- design_fundamentals: layout thirds no (50/50 split); cinematic text no; palette with red accent no; dotted/half-tone background no; shape theory no. This is a plain news-explainer format, not Joseph's animated style.

## Sound
- Voice: on camera, 280 words in 79.2 s = about 212 wpm overall (about 3.8 words/s while speaking); voice coverage 64% measured by the tool (tool undercounts).
- Music: bed 167 BPM (also 83 or 333), F major, in 2.0-76.0 s, ends before the video; source to confirm, probably stock. 18% of cuts land on a beat (chance 14%), so cuts are not beat-driven.
- SFX: 4 hits in 79 s (0.5 per 10 s): pop at 1.5 ("FABLE" label), pop at 30.2 and 68.7, click at 32.3. Sparse.
- silence_beats: 0.4-0.6 s gaps at 18.1, 29.6, 44.2-46.0 and 78.2-78.6 ("It sounds fitting" button).

## Story
Beats: 0.0 hook (promise); 2.0-5.2 context (Fable recreates South Park); 5.2-8.2 stakes/turn ("here's what's crazy, this isn't some shitty AI version, it's actually funny"); 8.2-14.3 mechanism teaser (an engine for unlimited episodes of any animated show); 14.3 proof (1,200 characters, 600 backgrounds, trained model); 23-30 mechanism (infinite combinations, virtual world); 31-44 mechanism (AI agents roam, prompt "evil corporation creating a robot pig", run it); 44.2 payoff 1 (full episode); 46-59 proof (everything automated, customisable, insert yourself: Harrison Ford, Marc Andreessen); 59.0 rehook ("what's crazy is that this is real and works today"); 59-69 twist (they don't own the IP, demo only); 69 open loop (seven original shows); 71.6 implication ("I don't see how this platform doesn't completely change animated content"); 77 payoff 2 (name: the Simulation); 78.6 closer "It sounds fitting."
- open_loops: Q1 "can AI make a funny episode?" raised 5.2, answered about 44; Q2 "can it work for any show?" raised 8.2, answered 14-30; Q3 "will they make more episodes?" raised 59.0, answered 59-69; open at 25%: 2, 50%: 1, 75%: 1.
- rehooks: [5.2, "but here's what's crazy this isn't some shitty AI version"], [59.0, "what's crazy is that this is real and works today"], [69.0, "but they do have seven of their own original shows"].
- numbers_count 5 (1,200, 600, seven, "this year", one "episode"). payoff_time_pct: first payoff 56% (44.2 s), name reveal 98%.
- ending: opinion plus hard stop ("It sounds fitting."); cta none; brand_first_mention 1.5 s (Fable, shirt) / 3.0 s (spoken); brand_mentions: Fable 1 spoken, "the Simulation" 1 spoken (plus on-screen labels); South Park 5.

## Topic and outcome
- topic_angle `company_story` / `ai_tool_news` with a `business_of_celebrity`-like known-IP hook (South Park). viewer_stake `wonder` plus `status/identity` (creators and fans: "animated content changed forever"). share_trigger `fan_identity` (South Park fans) and `wow_object`, plus "send to animators / creators".
- views 7.6M, 216x era median, eng 14.5%, share rate 1.26%, class organic hit, era A.

## Scene types (Joseph's 17)
Fit rate low: about 9 of 32 b-roll shots fit anything. 2 iPhone/video showcase: Simulation map recording (11, 27, 29, 37); 10 UI elements: UI panels (31, 33, 37); 1 one-object showcase: tweet screenshots (45, 47); everything else `none` (South Park clips, full-frame talking head). 17 CTA end card absent. Fit rate under half: matches the risk in FRAMEWORK section 5, the TikTok hit uses a b-roll news format, not Joseph's animated style.

## Why it worked / didn't (hypotheses, FRAMEWORK section 4)
- H1 concrete-object hook: supported. South Park is on screen by 2.0 s and named by 4.5 s; topic clear by 4.5 s. The object is a known show, not a thing.
- H2 share trigger, no comment CTA: supported. No CTA, 1.26% share rate; named viewer is a South Park or animation fan or a creator.
- H3 stakes inside 5 s then twist: supported. "blow your mind" at 0.4 s, "here's what's crazy" at 5.2 s, second rehook at 59 s (75% mark, later than the "before 40%" rule: only the 5.2 s rehook is early).
- H4 pace is table stakes: neutral to mixed. 6.3 cuts per 10 s is lower than the 9.6 of the 3D-home pilot and the other hit here (10.5), yet it is still a hit. Edit speed does not carry this video.
- H5 paid posts fail on story: supported by contrast. The brand (Fable) is named early but as the subject of a story, with a twist and no product CTA.
- H7 b-roll first, low talking-head: contradicted in the sense that Kallaway is on screen 100% of the time (split screen); full-frame head is only 30%.
- H8 headline number held back: not supported; the numbers (1,200, 600) come mid-video and the payoff is a name, not a number.
- H9 new picture every 1.5 s: mostly supported (median 1.1 s, one 5.7 s shot of the same map).
- H10 repost luck: n/a.
Strongest reasons it performed: (1) famous IP plus "AI recreated it" is an instantly shareable idea for fans; (2) an explicit objection and its answer at 5.2 s ("not some shitty version"), then a held complication (no IP rights) and a second open loop (seven original shows) to the end; (3) every sentence has matching footage, so the explanation is never abstract.

```json
{"id":"7259928144126283050","duration_s":79.2,"shot_count":51,"cuts_per_10s":6.3,"median_shot_s":1.1,"time_to_first_cut_s":0.38,"shots_in_first_3s":4,"hook_words":"This is going to blow your mind. This company, Fable, figured out how to use AI to recreate South Park","hook_text_overlay":"This is gonna / blow your mind. / This company / figured out","hook_type":"curiosity_gap","time_to_topic_clear_s":4.5,"talking_head_share":1.0,"broll_share":0.7,"layout":"mixed","caption_style":"word-by-word 1-3 words, yellow bold with black outline, centred at the split line","text_events_per_10s":17,"voice_wpm":212,"music_bpm":167,"sfx_per_10s":0.5,"beats":[[0.0,"hook"],[2.0,"context"],[5.2,"stakes"],[8.2,"mechanism"],[14.3,"proof"],[23.0,"mechanism"],[31.2,"mechanism"],[44.2,"payoff"],[46.0,"proof"],[59.0,"twist"],[69.0,"twist"],[71.6,"implication"],[77.0,"payoff"]],"rehooks":[[5.2,"but here's what's crazy this isn't some shitty AI version"],[59.0,"what's crazy is that this is real and works today"],[69.0,"but they do have seven of their own original shows"]],"numbers_count":5,"payoff_time_pct":56,"ending":"opinion","cta":"none","brand_first_mention_s":1.5,"brand_mentions":2,"topic_angle":"company_story","viewer_stake":"wonder","share_trigger":"fan_identity","scene_types":["none","iphone_video_showcase","ui_elements","one_object_showcase"]}
```
