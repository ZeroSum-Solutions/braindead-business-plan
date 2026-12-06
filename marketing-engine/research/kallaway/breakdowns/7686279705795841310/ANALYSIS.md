# ANALYSIS: 7686279705795841310 (ChatGPT edits videos, GPT-6 Astra)

Creator Kane Kallaway, TikTok, posted 2026-09-16, 80.5 s, 1080x1920, 23.976 fps. Group: `baseline_median`.
Stats (catalogue 2026-11-29): 89.5k views (2.5x era C organic median in the ranked csv, 2.7x in the dissection set), 4,651 likes, 112 comments, 783 shares. Engagement 6.2%, share rate 0.87% (organic median 0.56%), comment rate 0.13%.
Class: organic (no `#ad`, no sponsor tag). Review: merged by `claude` (63 of 63 shots read by eye; `rea-video summary` shows "VLM: claude reviewed 63/63 shots by eye").

Tool corrections (the frames override the tool):
- The "AI video 62%" label is wrong. After review: screen recordings (Codex and DaVinci Resolve), stock or third-party clips, motion-graphics clips from other creators, 3D/game-engine demo renders. The tool still keeps `cg_3d` on a few shots where I read screen capture (shots 1, 3, 29), so treat the final `made~` mix as approximate.
- The tool's "TTS, female-leaning" voice label is wrong: it is Kane's own voice, on camera.
- ASR garbles names ("ChatUBT", "GBT6", "Con Da Vinci Reolve", "self-ed alien technology") and drops text between 38 s and 71 s. Names below come from the on-screen captions.

## 1. Hook (0 to 3 s)

| Variable | Value |
|---|---|
| `hook_words` | "ChatGPT can now automatically edit your videos with GPT-6 Astra" (spoken 0.0 to ~4.0 s, 10 words) |
| Spoken, first 3 s verbatim | "ChatGPT can now automatically edit your videos" (ASR heard "ChatUBT can now automatically edit your videos with GBT6 Astra") |
| `hook_text_overlay` | Headline bar "CHATGPT CAN NOW EDIT VIDEOS" (white/orange on red, types on at 0.5 s, fades out 3.0 s). Repeats the voice. Word captions in the lower half: "ChatGPT" 0.0, "can now" 0.5, "automatically" 0.9, "edit" 1.5, "your videos" 2.0, "with GPT-6 Astra." 2.5. Credit tags "@The_Alex" 0.9 and "@higgsfield_ai" 1.5. Typed prompt text on the top screen: "take the sequence C1082-001, on pro project file, and trim" |
| `hook_visual` | Frame 1: top half = screen recording of a ChatGPT/Codex prompt box with text being typed, blue-red gradient; bottom half = Kane, grinning, hands moving. 1 s: DaVinci timeline. 1.6 s: laptop with editing software. 2.5 s: dark silhouette clip. 3.2 s: OpenAI "Introducing GPT-6 ASTRA" title card |
| `hook_type` | `news_just` ("X can now ..."), with an audience call-out in the next sentence |
| `hook_named_entity` | Brands: ChatGPT at 0.0 s, GPT-6 Astra at ~3.0 s |
| `hook_number` | None in the hook. First number: "eight hours per video" at ~32 s |
| `time_to_first_cut_s` | 1.63 (the headline bar and the top-half picture change at 0.5 and 1.0 s inside shot 1) |
| `shots_in_first_3s` | 3 (4 including the 3.2 s cut) |
| `time_to_topic_clear_s` | 2.5 ("edit your videos" is spoken and the bar says it from 0.5 s) |

## 2. Rhythm and picture

| Variable | Value |
|---|---|
| `duration_s`, `shot_count` | 80.5 s, 63 shots |
| `cuts_per_10s` | 7.7 overall; by thirds 9.7 / 7.1 / 6.3 (pace falls through the video) |
| `median_shot_s`, `longest_shot_s` | 1.00 s, 3.84 s (shot 30, 32.1 to 35.9 s: Kane's own social profile card, the longest because the caption and card animate inside it) |
| Shots under 1.5 s | 39 of 63 (62%) |
| Layout | Split screen: top half b-roll or screen recording, bottom half Kane on camera. 13 punch-ins to full-frame talking head (22% of the time, each 1 to 2.5 s, one big word as caption, usually on an emphasis word: "massive", "all", "this", "pretty", "But", "OpenAI"). One full-frame screen recording with a round face overlay (shot 6, 2%). Split screen 76% |
| `talking_head_share` | Face visible about 100% of the time (bottom half or full frame). Full-frame talking head 22% |
| `broll_share` | 78% of the time something other than Kane fills part of the frame (the top half in split mode) |
| `broll_source` | By count of shots: screen recording of Codex or DaVinci Resolve and text outputs about 55%; third-party clips credited by @handle (motion graphics, game and 3D demos, AI-style clips) about 30%; OpenAI launch-video title card twice (3.2 s and 68.7 s, same footage); stock-style photo (laptop) once; Kane's own profile card once |
| `visual_change_rate` | Something changes at least every 0.5 s: caption word swap, bar type-on, or shot cut |
| `camera_motion` | Kane shots are locked-off with digital punch-ins. B-roll shots mostly drift or push in (smooth_move on 50 of 63 per the tool) |
| Joseph's design fundamentals | Layout thirds: no (halves, not thirds; no masked-out speaker card). Cinematic text with red accent: partly (red headline bar, white sans word captions, one italic serif word "massive"). Dark ground: yes. Dotted/halftone background: no. 20 px rounded corners: only inside the third-party clips |

Scene types (Joseph's 17), by shot: 8 Claude and AI prompts: 1, 6, 19, 25, 29. 10 UI elements: 8 to 11, 13, 15, 17, 21, 23, 27, 38, 39 (Resolve UI). 2 iPhone/video showcase: 12, 14, 16 (clip inside the editor). 7 personal brand: 30. 1 one-object showcase (loosely): 40, 41, 44 to 48, 54, 55, 59. `none`: 2 to 4, 22, 24, 26, 32 to 36, 50, 51, 53, 57, 60 to 63 and every full-frame talking-head shot. 17 CTA end card: absent. About 36 of 63 shots (57%) fit a type by picture content under a loose reading, but none fits by layout (no text-top, visual-centre, masked-speaker-bottom). Verdict: Joseph's types describe an Instagram education style that this TikTok news format does not use.

## 3. Text and captions

| Variable | Value |
|---|---|
| `caption_style` | 1 to 3 words per chunk, centred under the b-roll at the seam of the split, small white bold sans with soft shadow; words pop on the beat of speech. Full-frame punch-ins use one large word (white sans; italic serif for "massive"). Headline bar (red box, white and orange bold) on 0.5 to 3.0 s only |
| `caption_coverage` | About 100% of speech |
| `keyword_labels` | One: the headline bar "CHATGPT CAN NOW EDIT VIDEOS" in 0 to 3 s (type-on). Everything else is word captions or third-party clip text ("ASTRA", "In 2025", "BUT", "Most of them will fail.") |
| `text_events_per_10s` | About 17 (tool count of 139 text items, many are UI text in the screen recordings) |
| Credit tags | About 10 clips carry an X-style "@handle" credit: @higgsfield_ai, @rewind02, @ForwardEditor, @habibepta, @pallavmac, @bridgemindai, @jumperz, @flaceju (legibility approximate) |

## 4. Sound

| Variable | Value |
|---|---|
| `voice` | On camera, Kane's own voice (the TTS guess is wrong). About 185 words per minute from the ASR count (244 words; the ASR drops text 38 to 71 s, so the true rate is higher, call it 190 to 200). Voice on 78% of the duration |
| `music` | Bed present on 92% of the duration, tool says 106 BPM (also 53 or 211), F major, stock-library lean, hard-cut at the end. Not verified by ear |
| `sfx_per_10s` | 1.6 (13 hits detected: click 1, whoosh 3, pop 7, ding 1, other 1). Unverified; tool lists land on text pops (9) and cuts (4) |
| `silence_beats` | None over 0.4 s found |

## 5. Story

Corrected script (times from captions; 38 to 71 s reconstructed from captions because the ASR is garbled):
- 0.0 "ChatGPT can now automatically edit your videos with GPT-6 Astra,"
- 4.2 "and if you make video content of any kind, the people that learn how to use this are going to have a massive advantage."
- 10.0 "What you're watching is GPT-6 Astra in Codex controlling DaVinci Resolve using an MCP."
- 15.3 "In layman's terms, ChatGPT can now control your editing timeline for you."
- 19.4 "It can make cuts, delete bad takes, find B-roll, add text and graphics, create custom animations and mix the sound and audio, all automatic."
- 28.7 "All you have to do as the human is creative direct by talking."
- 32.1 "Now, as a creator and someone who used to spend eight hours per video editing, this is one of the wildest things I've ever seen."
- 38.2 "It literally feels like self-editing alien technology has just been given to the content world, and this works for short-form video, long-form video, 3D animations, motion graphics and After Effects."
- 48.9 "It's pretty wild."
- 49.5 "Now I'll be the first to admit the edits and workflow here are not perfect. It'd be very tough to make a video like this automatically without any mistakes."
- 56.8 "But this feels like a seminal moment because we have just broken the four-minute mile of automated video editing" (uncertain 62 to 68 s: "in ... most of the ... fully ... directable")
- 68.7 "... because of GPT-6 Astra ... crossed the threshold into the early stages of what feels like AGI."
- 76.0 "So if you make content, I really recommend trying this out because it will only get better and better from here."

| Variable | Value |
|---|---|
| `beats` | 0.0 hook; 4.2 stakes ("massive advantage", an audience call-out, not a number); 10.0 mechanism (Codex + Resolve + MCP); 15.3 implication in plain words; 19.4 proof list (6 capabilities, each with its own screen); 28.7 mechanism ("you direct by talking"); 32.1 stakes (eight hours, wildest thing); 38.2 proof (formats); 49.5 twist (concession "not perfect"); 56.8 twist/implication ("But ... seminal moment"); 62 to 76 implication (AGI, early stages); 76.0 cta |
| `open_loops` | Almost none. The hook is answered at 12 to 28 s and nothing new is opened. The only open question is "does it really work?", answered by the concession at 49.5 s |
| `rehooks` | 10.0 "What you're watching is GPT-6 Astra in Codex ..." (reveals the screen is real); 32.1 "one of the wildest things I've ever seen"; 38.2 "self-editing alien technology"; 56.8 "But this feels like a seminal moment ..." The first strong re-hook is at 12% and the next at 40%; the "But" turn is at 70% |
| `numbers_count` | 4 (eight hours, four-minute mile, GPT-6, "In 2025" card). No price, no size |
| `payoff_time_pct` | About 35% (the capability list ends at 28.4 s; the rest is reaction) |
| `ending` | `cta` (soft): "I really recommend trying this out because it will only get better"; music hard-cuts. No keyword, no link, no follow ask |
| `cta` | Soft recommendation at 76.0 s, to "make content" viewers. No comment word, no link, no end card |
| `brand_mentions` | First at 0.0 s. About 9 named on voice or captions: ChatGPT x3, GPT-6 Astra x3, Codex, DaVinci Resolve, OpenAI x1 (caption at 70.5 s). Plus OpenAI's "Astra" title card twice and about 10 creator credit tags. No sponsor, no disclosure, no discount or link |

## 6. Topic and outcome

| Variable | Value |
|---|---|
| `topic_angle` | `ai_tool_news` |
| `viewer_stake` | `utility` (edit faster) plus `status/identity` (be early, "the people that learn how to use this ... advantage") |
| `share_trigger` | `useful_to_coworker`: send it to an editor or fellow creator. Share rate 0.87% is above the organic median (0.56%) and comments are low, in line with no comment CTA |
| `era`, `class` | C, organic (nothing in the video says sponsored) |

## 7. Why it worked / didn't (hypotheses in FRAMEWORK.md section 4)

Result: a near-median-plus post (2.5 to 2.7x median) with healthy share rate and 6.2% engagement.

- Worked: a direct "X can now" news line with the headline bar repeating it, a niche audience call-out in the second sentence ("if you make video content"), and screen recordings that show the claim rather than describe it. Viewers who edit have a clear person to send it to (H2 supported: share rate above median, no comment CTA).
- Held it back: the story is a feature list. It states the claim, shows six capabilities, reacts, concedes it is imperfect, and recommends trying it. There is no question open at 25% and the first "But" arrives at 70%. The first 60% is pure statement with no turn. That fits the 4.2 reading that a hit needs an early twist.
- H1 (concrete object in the hook): not supported here. The opening picture is a text prompt in a UI, not a physical thing. The topic is clear at 2.5 s, but it is an abstract product. This matches the "baseline opens on an abstract product" side of H1.
- H3 (stakes in 5 s, twist early): mixed. Stakes ("massive advantage") come at 4.2 to 9.7 s, but there is no early "but" beat and the first re-hook is at 12%; the twist is at 70%.
- H4 (edit pace is table stakes): supported. 7.7 cuts per 10 s here against 7.8 in the paid control (7645299083573267742): same split-screen template, same caption style, same sfx density class.
- H5 (paid fails on story, not craft): this video is the organic one and it is the one that carries the brand in the hook (0.0 s), a feature list and a closing recommendation. See the comparison in the paid video's ANALYSIS.md: H5 as written looks contradicted.
- H7 (b-roll first, low talking head): not supported. Kane is on screen for about 100% of the video (split bottom half), and 22% is full-frame.
- H8 (hold the number back): not applicable, no headline number.
- H9 (visual change every 1.5 s): supported by caption swaps and shot cuts; 62% of shots are under 1.5 s and the longest is 3.84 s.

Organic vs paid, in one table (full notes in the paid video's file):

| | This video (organic) | 7645299083573267742 (likely boosted) |
|---|---|---|
| Brand in hook | ChatGPT 0.0 s, GPT-6 Astra ~3 s: a named product | OpenAI 0.0 s: the company as the subject, no product named |
| Script shape | Feature list, concession, recommendation | Story with open loop, turn ("Until now"), implication list, dated payoff |
| Ending | Soft CTA "try this out" | Hard stop on "got creative" |
| Layout | Split screen 76%, full TH 22% | Split 69%, full TH 15%, full-frame b-roll with face overlay 16% |
| Share rate | 0.87% | 0.002% |

```json
{
  "id": "7686279705795841310",
  "duration_s": 80.5,
  "shot_count": 63,
  "cuts_per_10s": 7.7,
  "median_shot_s": 1.0,
  "time_to_first_cut_s": 1.63,
  "shots_in_first_3s": 3,
  "hook_words": "ChatGPT can now automatically edit your videos with GPT-6 Astra",
  "hook_text_overlay": "CHATGPT CAN NOW EDIT VIDEOS (headline bar, repeats voice) + word captions + prompt text on screen",
  "hook_type": "news_just",
  "time_to_topic_clear_s": 2.5,
  "talking_head_share": 1.0,
  "broll_share": 0.78,
  "layout": "split_screen",
  "caption_style": "1-3 words per chunk, centred at the split seam, small white bold sans; large single word on full-frame punch-ins; red/orange headline bar 0.5-3.0 s only",
  "text_events_per_10s": 17.3,
  "voice_wpm": 190,
  "music_bpm": 106,
  "sfx_per_10s": 1.6,
  "beats": [[0.0, "hook"], [4.2, "stakes"], [10.0, "mechanism"], [15.3, "implication"], [19.4, "proof"], [28.7, "mechanism"], [32.1, "stakes"], [38.2, "proof"], [49.5, "twist"], [56.8, "twist"], [62.0, "implication"], [76.0, "cta"]],
  "rehooks": [[10.0, "What you're watching is GPT-6 Astra in Codex controlling DaVinci Resolve"], [32.1, "one of the wildest things I've ever seen"], [38.2, "it literally feels like self-editing alien technology"], [56.8, "But this feels like a seminal moment"]],
  "numbers_count": 4,
  "payoff_time_pct": 35,
  "ending": "cta",
  "cta": "soft recommendation at 76.0 s: try this out, it only gets better; no keyword or link",
  "brand_first_mention_s": 0.0,
  "brand_mentions": 9,
  "topic_angle": "ai_tool_news",
  "viewer_stake": "utility",
  "share_trigger": "useful_to_coworker",
  "scene_types": [8, 10, 2, 7, 1, "none"]
}
```
