# How this video was made: 7686279705795841310.mp4

**In one line**: Kane announces that ChatGPT (GPT-6 Astra in Codex) can now edit video by controlling DaVinci Resolve over an MCP, calls it a seminal moment, admits the edits are imperfect, and tells video creators to
**How it was made**: Mixed production: 3D render 31% + screen recording / screenshot 30% + live action 23% + code / template render 11% + film / TV footage 4% + AI-generated video 1%

- 1:20 · vertical 9:16 · 63 shots, 1.3s each on average
- Confidence 60%, based on: tool measurements + AI assistant reviewed 63 shots
- ⚠️ 37 points are uncertain, see “Open questions”

![storyboard](storyboard.jpg)

# Part one · Breakdown: how this video is built

## What makes it work

- **The hook**: 0 to 3 s: spoken "ChatGPT can now automatically edit your videos with GPT-6 Astra" over a red "CHATGPT CAN NOW EDIT VIDEOS" headline bar, a screen recording of the actual prompt, a laptop with editing
- 0-4 s: headline bar repeats the spoken claim while three different top-half visuals cut every 1 s, then the OpenAI Astra title card lands at 3.2 s.
- 4-6 s: first punch-in to full-frame talking head with audience call-out "if you make video content of any kind" gives the viewer a reason to stay.
- 12-28 s: real screen recordings of Codex driving DaVinci Resolve (cuts, B-roll, text, animation, audio mix) keep each listed capability on screen.
- 49-57 s: honest concession ("not perfect") then "But ... seminal moment ... four-minute mile" re-hooks before the close.
- 76-80 s: soft call to action to try it out, text-free, hard cut at the end.

## Production pipeline at a glance

| Stage | What this video uses | Remake approach |
|---|---|---|
| **Base picture** | 3D render 15 shots (31%), screen recording / screenshot 21 shots (30%), live action 14 shots (23%), code / template render 9 shots (11%), film / TV footage 2 shots (4%), AI-generated video 2 shots (1%); includes real material in 37 shots (57%) | filmed in 1 scene; AI in 10 generations; screen recording / motion graphics in code; cut from the source film |
| **Packaging** | text label ×138 (2 of them follow an object): "ChatGPT", "CHATGPT CAN", "NOW EDIT VIDEO", "can now", "@The_Alex", "@higgsfield_ai" …; counter ×1: "191"; SFX hits on: text label in ×6, cut ×6 | export `packaging/overlays.ass` for timeline alignment |
| **Sound** | voice（TTS voice-over）, music (106 BPM, to confirm), 7 distinct effects (13 hits) | voice: TTS voice-over; music: find a track with the same tempo and mood; effects: add from a library at the listed times |

## Content and structure

**Narrative line**

Keep this line in a remake: same order, same job at each step, with the point refilled from your own cases, numbers and material, so it is more than a change of subject.

| Time | Shots | Job | What it says |
|---|---|---|---|
| 0.0–13.1s | #1–#11 | grab attention | Hook: states the news and who it is for ("if you make video content"), stakes = a massive advantage. |
| 13.1–32.1s | #12–#29 | add information | Explains what the tool does: Codex + GPT-6 Astra controls DaVinci Resolve over an MCP. |
| 32.1–38.5s | #30–#32 | set the mood | Emotional claim: wildest thing he has seen, like alien technology. |
| 38.5–49.5s | #33–#42 | show evidence | Shows it works across short and long form, 3D, motion graphics, After Effects. |
| 49.5–58.1s | #43–#49 | turn | Concession: edits are not perfect, hard to do with no mistakes. Then the "But". |
| 58.1–78.2s | #50–#60 | deliver the conclusion | Framing: seminal moment, four-minute mile of automated editing, early AGI feel. |
| 78.2–80.5s | #61–#63 | call to action | Soft CTA: if you make content, try this out, it only gets better. |

**Script** (local speech recognition, unchecked; trust on-screen subtitles for names and homophones)

| Time | Who | Line | Delivery |
|---|---|---|---|
| 0.0–5.9s | narration | ChatUBT can now automatically edit your videos with GBT6 Astra and if you make video content of any kind, | measured: rate normal (3.2 words/s), wide pitch movement |
| 5.9–12.6s | narration | the people that learn how to use this are going to have a massive advantage What you're watching is GT6 Astra in Codex. | measured: rate fast (3.4 words/s), wide pitch movement |
| 12.7–20.5s | narration | Con Da Vinci Reolve using an MCP in Leman's termsChattBt can now control your editing timeline for you it can make cuts, | measured: rate normal (2.8 words/s) |
| 20.5–24.1s | narration | delete bad takes, find be roll, add text and graphics, | measured: rate normal (2.8 words/s) |
| 24.1–28.4s | narration | create custom animations and mix the sound and audio all automatic. | measured: rate normal (2.5 words/s) |
| 28.7–38.2s | narration | All you have to do as the human is creative direct by talking Now as a creator and someone who used to spend eight hours per video editing, this is one of the wildest things I've ever seen. | measured: rate fast (4.0 words/s), wide pitch movement |
| 38.2–71.6s | narration | it literally feels like self-ed alien technology has just been given to the content world and this worked for short form video longform video 3D animations and blender motion graphics and after effect | measured: rate fast (3.5 words/s), wide pitch movement |
| 71.7–76.0s | narration | s the threshold into the early stages of what feels like AGI, so if you make content, | measured: rate fast (4.0 words/s), wide pitch movement |
| 76.0–80.5s | narration | I really recommend trying this out because it will only get better and better from here. | measured: rate fast (3.6 words/s) |

## Shot list

| # | Frame | Time | What it says | Picture | Camera | Made with |
|---|---|---|---|---|---|---|
| 1 | ![#1](shots/shot_001_first.jpg) | 0:00.0 · 1.6s | grab attention: Hook: states the news and who it is for ("if… | Top half: screen recording of a ChatGPT/Codex prompt box typ… | smooth move | 3D render |
| 2 | ![#2](shots/shot_002_first.jpg) | 0:01.6 · 0.9s | grab attention: Hook: states the news and who it is for ("if… | Top half: stock-style photo/video of a laptop running video-… | smooth move | live action |
| 3 | ![#3](shots/shot_003_first.jpg) | 0:02.5 · 0.7s | grab attention: Hook: states the news and who it is for ("if… | Top half: dark shot of a silhouetted head with a yellow ball… | smooth move | 3D render |
| 4 | ![#4](shots/shot_004_first.jpg) | 0:03.2 · 1.0s | grab attention: Hook: states the news and who it is for ("if… | Top half: OpenAI "INTRODUCING GPT-6 ASTRA" launch-video titl… | smooth move | film / TV footage |
| 5 | ![#5](shots/shot_005_first.jpg) | 0:04.2 · 2.2s | grab attention: Hook: states the news and who it is for ("if… | Full-frame Kane on camera, home studio, black cap and hoodie… | smooth move | live action |
| 6 | ![#6](shots/shot_006_first.jpg) | 0:06.3 · 2.0s | grab attention: Hook: states the news and who it is for ("if… | Full-frame screen recording of a Codex chat panel (blue mess… | smooth move | screen recording / screenshot |
| 7 | ![#7](shots/shot_007_first.jpg) | 0:08.3 · 1.4s | grab attention: Hook: states the news and who it is for ("if… | Full-frame Kane on camera, home studio, black cap and hoodie… | handheld shake | live action |
| 8 | ![#8](shots/shot_008_first.jpg) | 0:09.7 · 0.5s | grab attention: Hook: states the news and who it is for ("if… | Top half: screen recording of DaVinci Resolve / Premiere tim… | smooth move | screen recording / screenshot |
| 9 | ![#9](shots/shot_009_first.jpg) | 0:10.2 · 0.6s | grab attention: Hook: states the news and who it is for ("if… | Top half: screen recording of DaVinci Resolve / Premiere tim… | smooth move | screen recording / screenshot |
| 10 | ![#10](shots/shot_010_first.jpg) | 0:10.8 · 1.0s | grab attention: Hook: states the news and who it is for ("if… | Top half: screen recording of DaVinci Resolve / Premiere tim… | smooth move | screen recording / screenshot |
| 11 | ![#11](shots/shot_011_first.jpg) | 0:11.8 · 1.3s | grab attention: Hook: states the news and who it is for ("if… | Top half: screen recording of DaVinci Resolve / Premiere tim… | smooth move | screen recording / screenshot |
| 12 | ![#12](shots/shot_012_first.jpg) | 0:13.1 · 0.5s | add information: Explains what the tool does: Codex + GPT-6 … | Top half: DaVinci Resolve viewer showing a real clip (couple… | smooth move | screen recording / screenshot |
| 13 | ![#13](shots/shot_013_first.jpg) | 0:13.6 · 0.3s | add information: Explains what the tool does: Codex + GPT-6 … | Top half: screen recording of DaVinci Resolve / Premiere tim… | smooth move | screen recording / screenshot |
| 14 | ![#14](shots/shot_014_first.jpg) | 0:13.8 · 0.2s | add information: Explains what the tool does: Codex + GPT-6 … | Top half: DaVinci Resolve viewer showing a real clip (couple… | whole-frame zoom / pan | screen recording / screenshot |
| 15 | ![#15](shots/shot_015_first.jpg) | 0:14.1 · 0.5s | add information: Explains what the tool does: Codex + GPT-6 … | Top half: screen recording of DaVinci Resolve / Premiere tim… | smooth move | screen recording / screenshot |
| 16 | ![#16](shots/shot_016_first.jpg) | 0:14.6 · 0.3s | add information: Explains what the tool does: Codex + GPT-6 … | Top half: DaVinci Resolve viewer showing a real clip (couple… | smooth move | screen recording / screenshot |
| 17 | ![#17](shots/shot_017_first.jpg) | 0:14.8 · 0.4s | add information: Explains what the tool does: Codex + GPT-6 … | Top half: screen recording of DaVinci Resolve / Premiere tim… | smooth move | screen recording / screenshot |
| 18 | ![#18](shots/shot_018_first.jpg) | 0:15.3 · 0.8s | add information: Explains what the tool does: Codex + GPT-6 … | Full-frame Kane on camera, home studio, black cap and hoodie… | smooth move | live action |
| 19 | ![#19](shots/shot_019_first.jpg) | 0:16.0 · 2.8s | add information: Explains what the tool does: Codex + GPT-6 … | Top half: dark screenshot of a Codex/ChatGPT text output or … | smooth move | screen recording / screenshot |
| 20 | ![#20](shots/shot_020_first.jpg) | 0:18.9 · 0.5s | add information: Explains what the tool does: Codex + GPT-6 … | Full-frame Kane on camera, home studio, black cap and hoodie… | handheld shake | live action |
| 21 | ![#21](shots/shot_021_first.jpg) | 0:19.4 · 1.8s | add information: Explains what the tool does: Codex + GPT-6 … | Top half: DaVinci Resolve with an AI-generated monster-in-ci… | smooth move | screen recording / screenshot |
| 22 | ![#22](shots/shot_022_first.jpg) | 0:21.2 · 0.3s | add information: Explains what the tool does: Codex + GPT-6 … | Top half: AI-generated cinematic clips (purple lightning sto… | smooth move | AI-generated video |
| 23 | ![#23](shots/shot_023_first.jpg) | 0:21.6 · 0.1s | add information: Explains what the tool does: Codex + GPT-6 … | Top half: DaVinci Resolve with an AI-generated monster-in-ci… | smooth move | screen recording / screenshot |
| 24 | ![#24](shots/shot_024_first.jpg) | 0:21.7 · 0.8s | add information: Explains what the tool does: Codex + GPT-6 … | Top half: AI-generated cinematic clips (purple lightning sto… | smooth move | AI-generated video |
| 25 | ![#25](shots/shot_025_first.jpg) | 0:22.5 · 1.7s | add information: Explains what the tool does: Codex + GPT-6 … | Top half: dark screenshot of a Codex/ChatGPT text output or … | smooth move | screen recording / screenshot |
| 26 | ![#26](shots/shot_026_first.jpg) | 0:24.2 · 2.1s | add information: Explains what the tool does: Codex + GPT-6 … | Top half: custom animation test, a red-and-black kanji tile … | smooth move | code / template render |
| 27 | ![#27](shots/shot_027_first.jpg) | 0:26.3 · 1.4s | add information: Explains what the tool does: Codex + GPT-6 … | Top half: Resolve Fairlight audio tracks with green clips be… | smooth move | screen recording / screenshot |
| 28 | ![#28](shots/shot_028_first.jpg) | 0:27.7 · 1.0s | add information: Explains what the tool does: Codex + GPT-6 … | Full-frame Kane on camera, home studio, black cap and hoodie… | handheld shake | live action |
| 29 | ![#29](shots/shot_029_first.jpg) | 0:28.7 · 3.4s | add information: Explains what the tool does: Codex + GPT-6 … | Top half: dark screenshot of a Codex/ChatGPT text output or … | smooth move | 3D render |
| 30 | ![#30](shots/shot_030_first.jpg) | 0:32.1 · 3.8s | set the mood: Emotional claim: wildest thing he has seen, li… | Top half: screenshot of Kane's own Instagram-style profile c… | smooth move | screen recording / screenshot |
| 31 | ![#31](shots/shot_031_first.jpg) | 0:35.9 · 1.9s | set the mood: Emotional claim: wildest thing he has seen, li… | Full-frame Kane on camera, home studio, black cap and hoodie… | smooth move | live action |
| 32 | ![#32](shots/shot_032_first.jpg) | 0:37.8 · 0.7s | set the mood: Emotional claim: wildest thing he has seen, li… | Top half: third-party motion-graphics clip (white card with … | smooth move | code / template render |
| 33 | ![#33](shots/shot_033_first.jpg) | 0:38.5 · 0.7s | show evidence: Shows it works across short and long form, 3D… | Top half: third-party motion-graphics clip (white card with … | static (subject moves) | code / template render |
| 34 | ![#34](shots/shot_034_first.jpg) | 0:39.2 · 0.2s | show evidence: Shows it works across short and long form, 3D… | Top half: third-party motion-graphics clip (white card with … | static | code / template render |
| 35 | ![#35](shots/shot_035_first.jpg) | 0:39.3 · 0.7s | show evidence: Shows it works across short and long form, 3D… | Top half: third-party motion-graphics clip (white card with … | static (subject moves) | code / template render |
| 36 | ![#36](shots/shot_036_first.jpg) | 0:40.0 · 0.8s | show evidence: Shows it works across short and long form, 3D… | Top half: third-party motion-graphics clip (white card with … | smooth move | code / template render |
| 37 | ![#37](shots/shot_037_first.jpg) | 0:40.8 · 2.1s | show evidence: Shows it works across short and long form, 3D… | Full-frame Kane on camera, home studio, black cap and hoodie… | smooth move | live action |
| 38 | ![#38](shots/shot_038_first.jpg) | 0:42.9 · 1.5s | show evidence: Shows it works across short and long form, 3D… | Top half: DaVinci Resolve with colour scopes / a purple crea… | smooth move | screen recording / screenshot |
| 39 | ![#39](shots/shot_039_first.jpg) | 0:44.4 · 1.0s | show evidence: Shows it works across short and long form, 3D… | Top half: DaVinci Resolve with colour scopes / a purple crea… | smooth move | screen recording / screenshot |
| 40 | ![#40](shots/shot_040_first.jpg) | 0:45.4 · 1.7s | show evidence: Shows it works across short and long form, 3D… | Top half: top-down 3D city animation with a cursor ("3D anim… | smooth move | 3D render |
| 41 | ![#41](shots/shot_041_first.jpg) | 0:47.1 · 1.8s | show evidence: Shows it works across short and long form, 3D… | Top half: pink sports car with neon green outline in a round… | static (subject moves) | 3D render |
| 42 | ![#42](shots/shot_042_first.jpg) | 0:48.9 · 0.6s | show evidence: Shows it works across short and long form, 3D… | Full-frame Kane on camera, home studio, black cap and hoodie… | smooth move | live action |
| 43 | ![#43](shots/shot_043_first.jpg) | 0:49.5 · 0.8s | turn: Concession: edits are not perfect, hard to do with no … | Full-frame Kane on camera, home studio, black cap and hoodie… | smooth move | live action |
| 44 | ![#44](shots/shot_044_first.jpg) | 0:50.4 · 1.5s | turn: Concession: edits are not perfect, hard to do with no … | Top half: 3D scene of a rocket (small in a dark room with a … | smooth move | 3D render |
| 45 | ![#45](shots/shot_045_first.jpg) | 0:51.9 · 1.0s | turn: Concession: edits are not perfect, hard to do with no … | Top half: 3D scene of a rocket (small in a dark room with a … | smooth move | 3D render |
| 46 | ![#46](shots/shot_046_first.jpg) | 0:52.9 · 2.0s | turn: Concession: edits are not perfect, hard to do with no … | Top half: 3D scene of a rocket (small in a dark room with a … | static (subject moves) | 3D render |
| 47 | ![#47](shots/shot_047_first.jpg) | 0:54.9 · 1.1s | turn: Concession: edits are not perfect, hard to do with no … | Top half: 3D scene of a rocket (small in a dark room with a … | smooth move | 3D render |
| 48 | ![#48](shots/shot_048_first.jpg) | 0:56.0 · 0.8s | turn: Concession: edits are not perfect, hard to do with no … | Top half: 3D scene of a rocket (small in a dark room with a … | smooth move | 3D render |
| 49 | ![#49](shots/shot_049_first.jpg) | 0:56.8 · 1.4s | turn: Concession: edits are not perfect, hard to do with no … | Full-frame Kane on camera, home studio, black cap and hoodie… | static (subject moves) | live action |
| 50 | ![#50](shots/shot_050_first.jpg) | 0:58.1 · 2.5s | deliver the conclusion: Framing: seminal moment, four-minute… | Top half: photoreal house exterior and interior renders in a… | static | 3D render |
| 51 | ![#51](shots/shot_051_first.jpg) | 1:00.6 · 1.6s | deliver the conclusion: Framing: seminal moment, four-minute… | Top half: photoreal house exterior and interior renders in a… | smooth move | 3D render |
| 52 | ![#52](shots/shot_052_first.jpg) | 1:02.2 · 1.1s | deliver the conclusion: Framing: seminal moment, four-minute… | Full-frame Kane on camera, home studio, black cap and hoodie… | smooth move | live action |
| 53 | ![#53](shots/shot_053_first.jpg) | 1:03.3 · 1.7s | deliver the conclusion: Framing: seminal moment, four-minute… | Top half: Blender window with a locomotive 3D model. Bottom:… | static | screen recording / screenshot |
| 54 | ![#54](shots/shot_054_first.jpg) | 1:05.0 · 1.3s | deliver the conclusion: Framing: seminal moment, four-minute… | Top half: game-engine character scenes (gold mage with staff… | smooth move | 3D render |
| 55 | ![#55](shots/shot_055_first.jpg) | 1:06.3 · 0.8s | deliver the conclusion: Framing: seminal moment, four-minute… | Top half: game-engine character scenes (gold mage with staff… | smooth move | 3D render |
| 56 | ![#56](shots/shot_056_first.jpg) | 1:07.1 · 1.5s | deliver the conclusion: Framing: seminal moment, four-minute… | Full-frame Kane on camera, home studio, black cap and hoodie… | static (subject moves) | live action |
| 57 | ![#57](shots/shot_057_first.jpg) | 1:08.7 · 1.9s | deliver the conclusion: Framing: seminal moment, four-minute… | Top half: the same OpenAI "INTRODUCING GPT-6 ASTRA" title an… | smooth move | film / TV footage |
| 58 | ![#58](shots/shot_058_first.jpg) | 1:10.5 · 2.3s | deliver the conclusion: Framing: seminal moment, four-minute… | Full-frame Kane on camera, home studio, black cap and hoodie… | static (subject moves) | live action |
| 59 | ![#59](shots/shot_059_first.jpg) | 1:12.8 · 3.0s | deliver the conclusion: Framing: seminal moment, four-minute… | Top half: 3D claw-machine animation with coloured balls. Bot… | smooth move | 3D render |
| 60 | ![#60](shots/shot_060_first.jpg) | 1:15.8 · 2.3s | deliver the conclusion: Framing: seminal moment, four-minute… | Top half: black frame with white wireframe rocket line art a… | smooth move | code / template render |
| 61 | ![#61](shots/shot_061_first.jpg) | 1:18.2 · 0.9s | call to action: Soft CTA: if you make content, try this out,… | Top half: web-page screenshot with text "products are b..." … | smooth move | screen recording / screenshot |
| 62 | ![#62](shots/shot_062_first.jpg) | 1:19.1 · 0.4s | call to action: Soft CTA: if you make content, try this out,… | Top half: white ASCII/pixel chain pattern on black (credit @… | static (subject moves) | code / template render |
| 63 | ![#63](shots/shot_063_first.jpg) | 1:19.5 · 1.0s | call to action: Soft CTA: if you make content, try this out,… | Top half: pixel-type "BUT" that dissolves into an eye close-… | static | code / template render |

## Cast, scenes and props

- **Visual style**: Dark home-studio talking head, split-screen b-roll with credit tags to X creators.

| Id | Name | Kind | Look | Role | Voice | Shots |
|---|---|---|---|---|---|---|
| A | Kane Kallaway | other | Short dark hair, black baseball cap, black oversized hoodie, speaks directly to camera with open hand gestures. | host | His own voice (human recording), fast, energetic; the tool's "TTS, female-leanin | #1–#63 |

- Character consistency: Kane Kallaway appear across multiple shots; lock an anchor image first and feed it as reference in later shots

**Scenes**

| Scene | Where | When | Set / light | Shots |
|---|---|---|---|---|
| S1 | Home studio | night | Window blinds with a lit lamp, shelving with bottles, cool teal LED strip, dark room | #1–#63 |

**Props / products / logos**

- Codex / DaVinci Resolve screens (shots #1, #6, #8–#12, #14, #16, #19, #21, #23, #25, #27, #29, #38, #39, #53, #61): Real application UI recorded from the agent run
- Third-party clips with @handle credit tags (shots #2, #12, #14, #16, #19, #26, #29, #33–#36, #46, #47, #54, #55, #60, #62, #63): Clips from other creators (rewind02, habibepta, ForwardEditor, bridgemindai, jumperz, pallavmac, higgsfield_ai)

## Camera and lighting

- Framing: shot size close-up 95%, medium close-up 5%; subject is a face (shot size from face height)
- Camera: moving camera (gimbal / handheld pan) 56%, fixed camera (tripod / mount / on the desk) 28%, handheld 16%; typical move push-in
- Lighting: Soft key from the front, warm practical bulb and cool teal LED strip in the background shelf, dark home-studio room. (image reading; pixel measurements in the fold below)
- Grade: natural (close to the original colours); normal saturation, normal contrast, normal blacks, overall neutral
- Format: talking head (face as subject 100%, objects / hands as subject 0%, handheld 72%); image readers: Talking-head news explainer with b-roll (split screen), not AI-generated video.

<details class="ref"><summary>Per-item measurements and image readings (11)</summary>

| Aspect | Item | Verdict | Sources |
|---|---|---|---|
| Framing | shot size | close-up | measured |
| Camera | camera support | moving camera (gimbal / handheld pan) | measured |
| Camera | set-ups / locations | One locked-off front-facing medium close-up at eye level, vertical 9:16, shallow depth of field. Punch-in crops (digital zoom) used to vary framing between full-frame and split-screen bottom half. | agent review |
| Camera | likely gear | Mirrorless camera on a stand, fast prime lens, 4K cropped to 9:16. | agent review |
| Lighting | soft / hard | soft light (wide lit-to-shadow ramp) | measured |
| Lighting | colour temperature | warm (about 3000–4000K) | measured |
| Lighting | overall lighting | Soft key from the front, warm practical bulb and cool teal LED strip in the background shelf, dark home-studio room. | agent review |
| Grade | colour grade | natural (close to the original colours) | measured |
| Grade | overall grade | Dark, low-key, warm highlights against teal-blue accents; contrast lifted slightly. | agent review |
| Editing | editing style | Split screen (top b-roll, bottom Kane) cut every 1 to 2 s with jump cuts, push-ins and full-frame talking-head punch-ins on emphasis words; one-word-at-a-time captions; pop/whoosh sfx on text. | agent review |
| Format | video format | Talking-head news explainer with b-roll (split screen), not AI-generated video. | measured: talking head; agent review |

- Note: lighting ratio, soft / hard, colour temperature and shot size are measured on the subject's pixels (the face when there is one, otherwise the in-focus region, which is an estimate); platform transcodes crush the shadows, so hardness and fill read conservative; camera angle, light source, catchlight and rim light follow the image readers. Where measurement and readers disagree, both are listed.

</details>

## Packaging layer (subtitles / styled text / stickers / sound-effect hits)

- text label ×138 (2 of them follow an object): "ChatGPT", "CHATGPT CAN", "NOW EDIT VIDEO", "can now", "@The_Alex", "@higgsfield_ai" …
- counter ×1: "191"
- SFX hits on: text label in ×6, cut ×6

<details class="ref"><summary>text timeline (120 rows)</summary>

| Time | Kind | Text | Style | In / out | SFX |
|---|---|---|---|---|---|
| 0.00–0.50s | text label | ChatGPT | white text, line height 2.8% (about 54px) | — | — |
| 0.50–1.60s | text label · follows an object | CHATGPT CAN | white text, red outline, bold, line height 3.3% (about 63px) | type-on / hard out | — |
| 0.50–1.60s | text label · follows an object | NOW EDIT VIDEOS | orange text, red box, keywords highlighted in white, bold, line height 3.3% (about 63px) | type-on / hard out | — |
| 0.50–0.60s | text label | can now | white text, bold, line height 2.0% (about 39px) | hard in / hard out | — |
| 0.90–1.50s | text label | @The_Alex | black text, white outline, line height 2.6% (about 50px) | hard in / hard out | click |
| 1.50–2.10s | text label | @higgsfield_ai | black text, white outline, keywords highlighted in grey, line height 2.5% (about 48px) | fade out | — |
| 1.50–1.60s | text label | edit | white text, line height 2.8% (about 54px) | hard out | — |
| 2.00–2.70s | text label | CHATGPT CAN | white text, red outline, bold, line height 3.2% (about 62px) | hard in / slide out | — |
| 2.00–3.00s | text label | NOW EDIT VIDEOS | orange text, red box, keywords highlighted in white, bold, line height 3.5% (about 67px) | hard in / fade out | — |
| 2.00–2.10s | text label | your videos | white text, line height 3.0% (about 59px) | hard out | — |
| 2.50–4.20s | text label | with GPT-6 Astra. | white text, line height 2.7% (about 51px) | hard out | — |
| 3.40–4.20s | text label | ASTRA | yellow text, grey outline, line height 14.3% (about 275px) | hard in / hard out | pop |
| 3.90–4.20s | text label | And if you make | white text, line height 3.2% (about 61px) | fade in | pop |
| 4.20–5.40s | text label | video content | white text, line height 2.8% (about 54px) | hard out | — |
| 5.40–6.30s | text label | of any kind, | white text, line height 3.1% (about 60px) | hard in / hard out | — |
| 8.30–8.90s | text label | massive | white text, grey outline, line height 7.6% (about 146px) | hard in / hard out | — |
| 8.90–9.70s | text label | advantage | white text, grey outline, line height 10.0% (about 192px) | hard in / hard out | — |
| 9.50–9.60s | text label | Actual Reso | grey text, line height 1.3% (about 26px) | hard in / hard out | pop |
| 9.50–9.60s | text label | ASTRA ／ Gods Green Earth ／ Full Music v7 | grey text, line height 1.2% (about 22px) | hard in / hard out | — |
| 9.50–9.60s | text label | 00:0000:01 | grey text, keywords highlighted in grey, line height 1.1% (about 21px) | hard in / hard out | — |
| 9.50–9.60s | text label | 01:00:04:19 | grey text, line height 1.0% (about 20px) | hard in / hard out | — |
| 9.50–9.60s | text label | Maste | grey text, line height 0.9% (about 17px) | hard in / hard out | — |
| 9.50–9.60s | text label | 01:00:06:00 | grey text, line height 1.7% (about 33px) | hard in / hard out | — |
| 9.50–9.60s | text label | What | white text, line height 2.7% (about 52px) | hard in / hard out | — |
| 15.40–15.70s | text label | terms | white text, grey outline, line height 8.7% (about 166px) | hard in / hard out | — |
| 18.90–19.20s | text label | you | white text, grey outline, line height 9.7% (about 186px) | hard in / fade out | — |
| 21.50–21.60s | text label | Al Studio ⏎ Filmera_clip195_V1-0028.mp4 | grey text, line height 1.6% (about 31px) | hard in / hard out | — |
| 21.50–21.60s | text label | Fit | white text, line height 1.2% (about 24px) | hard in / hard out | — |
| 21.50–22.50s | text label | find B-roll, | white text, line height 3.0% (about 58px) | hard out | — |
| 22.00–22.10s | text label | Sound Library | black text, line height 1.7% (about 33px) | hard in / hard out | — |
| 22.00–22.10s | text label | Effects | grey text, line height 1.4% (about 27px) | hard in / hard out | — |
| 22.00–22.10s | text label | Media Pool | grey text, keywords highlighted in grey, line height 1.3% (about 26px) | hard in / hard out | — |
| 22.00–22.10s | text label | Index | black text, keywords highlighted in grey, line height 1.3% (about 26px) | hard in / hard out | — |
| 22.00–22.10s | text label | Ke | grey text, line height 1.0% (about 20px) | hard in / hard out | — |
| 22.00–22.10s | text label | Bin 81 | white text, line height 1.3% (about 26px) | hard in / hard out | — |
| 22.00–22.10s | text label | Q | black text, grey outline, bold, line height 1.1% (about 21px) | hard in / hard out | — |
| 22.00–22.10s | text label | 00:00 | black text, white outline, line height 1.3% (about 26px) | hard in / hard out | — |
| 22.00–22.10s | text label | Fit | white text, line height 1.2% (about 22px) | hard in / hard out | — |
| 22.00–22.10s | text label | Master / Filmera / XI GUA JUN / 5 / Bin  | grey text, keywords highlighted in grey, line height 1.2% (about 24px) | hard in / hard out | — |
| 22.00–22.10s | text label | Filmera_... | grey text, line height 1.7% (about 33px) | hard in / hard out | — |
| 22.00–22.10s | text label | Filmera_... | grey text, line height 1.7% (about 33px) | hard in / hard out | — |
| 22.00–22.10s | text label | Filmera_e... | grey text, line height 1.5% (about 28px) | hard in / hard out | — |
| 22.00–22.10s | text label | Filmera_ci.. | grey text, line height 1.2% (about 24px) | hard in / hard out | — |
| 22.00–22.10s | text label | Filmera_cll.. | grey text, line height 1.7% (about 33px) | hard in / hard out | — |
| 22.00–22.10s | text label | Filmera_cli.. | black text, line height 1.2% (about 24px) | hard in / hard out | — |
| 22.00–22.10s | text label | Filmera_cll... | grey text, keywords highlighted in black, line height 1.2% (about 24px) | hard in / hard out | — |
| 22.00–22.10s | text label | Filmera_el... | grey text, line height 1.7% (about 33px) | hard in / hard out | — |
| 22.00–22.10s | text label | Filmera_cll.. | grey text, line height 1.2% (about 24px) | hard in / hard out | — |
| 22.00–22.10s | text label | Filmera_cl... | grey text, line height 1.2% (about 24px) | hard in / hard out | — |
| 22.00–22.10s | text label | Filmera_cll.... | grey text, line height 1.2% (about 24px) | hard in / hard out | — |
| 22.00–22.10s | text label | Filmera_e... | grey text, line height 1.7% (about 33px) | hard in / hard out | — |
| 22.00–22.10s | text label | Filmera_e... | grey text, line height 1.7% (about 33px) | hard in / hard out | — |
| 22.00–22.10s | text label | Filmera_cl... | grey text, line height 1.6% (about 30px) | hard in / hard out | — |
| 22.00–22.10s | text label | Filmera_cl... | grey text, line height 1.2% (about 24px) | hard in / hard out | — |
| 22.00–22.10s | text label | Fllmera_c... | grey text, line height 1.5% (about 28px) | hard in / hard out | — |
| 22.00–22.10s | text label | Fllmera_el... | grey text, line height 1.5% (about 28px) | hard in / hard out | — |
| 22.00–22.10s | text label | Filmera_cll... | grey text, keywords highlighted in black, line height 1.2% (about 24px) | hard in / hard out | — |
| 22.00–22.10s | text label | Filmera_cl... | grey text, line height 1.7% (about 33px) | hard in / hard out | — |
| 22.00–22.10s | text label | Filmera_c.., | grey text, line height 1.5% (about 28px) | hard in / hard out | — |
| 22.00–22.10s | text label | Fllmera_l... | black text, grey outline, line height 1.5% (about 28px) | hard in / hard out | — |
| 22.00–22.10s | text label | Filmera_... | black text, keywords highlighted in grey, line height 1.6% (about 30px) | hard in / hard out | — |
| 27.80–28.70s | text label | erstand code | white text, line height 1.2% (about 24px) | hard in / hard out | — |
| 27.90–28.70s | text label | automatically | white text, grey outline, keywords highlighted in orange, line height 11.6% (about 223px) | hard in / hard out | — |
| 28.30–28.70s | text label | All you have | white text, line height 2.8% (about 54px) | hard in / hard out | — |
| 28.40–28.70s | text label | Build a new feature, | white text, line height 1.7% (about 33px) | fade in / hard out | — |
| 28.40–28.70s | text label | app.or tool | grey text, keywords highlighted in white, line height 1.9% (about 36px) | fade in / hard out | — |
| 28.50–30.10s | text label | @ForwardEditor | black text, white outline, line height 2.3% (about 44px) | pop / hard out | — |
| 28.50–28.60s | text label | ore and | grey text, line height 1.7% (about 33px) | hard in / hard out | — |
| 28.50–28.70s | text label | Fix issues and failur | grey text, keywords highlighted in white, line height 1.5% (about 28px) | hard in / hard out | — |
| 31.50–31.60s | text label | @ForwardEditor | black text, white outline, line height 2.3% (about 44px) | hard in / hard out | — |
| 36.00–36.20s | text label | of | white text, grey outline, line height 9.1% (about 174px) | hard in / hard out | — |
| 36.40–36.80s | text label | rwildest | grey text, white outline, line height 8.7% (about 166px) | hard in / hard out | — |
| 37.00–37.20s | text label | ever | white text, grey outline, keywords highlighted in orange, line height 6.6% (about 126px) | hard in / hard out | — |
| 37.50–37.80s | text label | seen | white text, grey outline, line height 6.3% (about 122px) | hard in / hard out | — |
| 40.90–41.20s | text label | been | white text, grey outline, line height 8.4% (about 162px) | fade in / hard out | — |
| 41.40–41.80s | text label | given | grey text, white outline, line height 11.7% (about 225px) | hard in / hard out | — |
| 42.00–42.10s | text label | content | white text, grey outline, line height 7.9% (about 151px) | hard in / hard out | — |
| 42.50–42.90s | text label | world | white text, grey outline, line height 8.7% (about 166px) | hard in / hard out | — |
| 45.40–47.00s | text label | 30 Chips | black text, keywords highlighted in grey, line height 1.8% (about 35px) | hard in / slide out | — |
| 45.40–47.10s | text label | 0 Data | grey text, line height 1.6% (about 30px) | hard in / hard out | — |
| 45.40–47.10s | text label | Party 1/6 | grey text, keywords highlighted in grey, line height 1.3% (about 26px) | hard in / hard out | — |
| 45.40–47.10s | text label | District | black text, line height 1.1% (about 21px) | hard in / hard out | — |
| 45.40–47.10s | text label | Tab | black text, keywords highlighted in grey, line height 0.7% (about 14px) | hard in / hard out | — |
| 45.40–47.10s | text label | RUN SAVED | grey text, keywords highlighted in grey, line height 1.0% (about 20px) | hard in / hard out | — |
| 45.40–46.40s | text label | 3D animations | white text, line height 2.7% (about 52px) | hard in / hard out | — |
| 45.50–46.60s | text label | @anshuc | grey text, line height 2.0% (about 39px) | hard in / shrink out | — |
| 45.50–46.10s | text label | BREAK THE FINAL ALLOCATION | black text, line height 1.4% (about 28px) | hard in | — |
| 46.00–46.90s | text label | BREAK THE FINAL ALLOCATION ⏎ Area secure | black text, line height 1.3% (about 26px) | hard in / hard out | — |
| 46.40–47.00s | text label | in Blender, | white text, line height 3.2% (about 61px) | hard in | — |
| 47.00–48.90s | text label | @amirmushich | blue text, keywords highlighted in white, line height 2.0% (about 39px) | hard out | — |
| 47.00–48.00s | text label | motion graphics | white text, line height 2.7% (about 52px) | hard out | — |
| 48.00–48.90s | text label | in After Effects | white text, line height 2.7% (about 52px) | hard in / hard out | — |
| 49.00–49.20s | text label | rwild | white text, grey outline, keywords highlighted in orange, line height 10.3% (about 198px) | hard in / hard out | — |
| 49.50–49.80s | counter | 191 | orange text, brown outline, keywords highlighted in black, line height 39.7% (about 762px) | hard in | — |
| 49.50–49.70s | text label | be | white text, grey outline, line height 9.3% (about 179px) | hard in / hard out | — |
| 50.00–50.10s | text label | admit | white text, grey outline, line height 9.1% (about 174px) | hard in / hard out | — |
| 50.40–50.90s | text label | the edits | white text, line height 2.8% (about 54px) | hard in / hard out | — |
| 51.40–51.90s | text label | here | white text, line height 3.1% (about 60px) | hard in / hard out | — |
| 52.90–54.90s | text label | @pallavmac | black text, white outline, line height 2.3% (about 44px) | hard in / hard out | — |
| 54.90–56.60s | text label | @bridgemindai | grey text, white outline, line height 2.1% (about 41px) | hard in / slide out | — |
| 56.00–56.80s | text label | BridgeMind | black text, line height 4.0% (about 76px) | hard in / hard out | — |
| 56.00–56.70s | text label | PEREG | grey text, line height 2.1% (about 41px) | hard in / fade out | — |
| 56.90–57.10s | text label | like | grey text, black outline, keywords highlighted in white, line height 9.2% (about 177px) | hard in / hard out | — |
| 57.50–58.10s | text label | seminal | white text, grey outline, line height 9.0% (about 172px) | hard in / hard out | — |
| 58.00–62.20s | text label | @realYunfanYe | black text, white outline, keywords highlighted in white, line height 2.5% (about 48px) | pop / hard out | — |
| 58.00–58.10s | text label | because we have | white text, line height 2.7% (about 51px) | hard in / hard out | — |
| 58.10–60.60s | text label | YIS ATNUA / NOUYS | grey text, black outline, bold, line height 0.7% (about 13px) | hard in | — |
| 58.20–60.60s | text label | CALIFORNIA / A 1926 CLASSIC, REIMAGINED | grey text, line height 1.2% (about 24px) | slide in / hard out | — |
| 58.50–59.30s | text label | just broken | white text, line height 2.8% (about 54px) | hard in / hard out | — |
| 59.30–60.00s | text label | the four minute | white text, line height 2.7% (about 52px) | hard in | — |
| 60.00–60.10s | text label | mile | white text, line height 2.7% (about 52px) | hard out | — |
| 60.50–61.10s | text label | of automated video | white text, line height 2.7% (about 51px) | pop / hard out | — |
| 61.50–61.60s | text label | editing. | white text, line height 3.8% (about 72px) | — | — |
| 61.80–62.20s | text label | so | white text, grey outline, line height 7.4% (about 142px) | hard in / hard out | — |
| 62.40–62.60s | text label | few | white text, grey outline, line height 9.1% (about 174px) | hard in / hard out | — |
| 62.90–63.30s | text label | years | white text, grey outline, line height 9.8% (about 188px) | hard in / hard out | — |
| 65.00–66.80s | text label | @jumperz | grey text, white outline, line height 2.3% (about 44px) | fade out | — |
| 67.50–67.70s | text label | only | grey text, white outline, line height 11.9% (about 228px) | hard in / hard out | — |
| 68.00–68.60s | text label | possible | white text, grey outline, line height 10.1% (about 194px) | hard in / hard out | other |
| 68.40–68.60s | text label | AS | white text, grey outline, keywords highlighted in orange, line height 13.6% (about 261px) | hard in / hard out | — |

</details>

- Remake: styled version in `packaging/overlays.ass`

## Sound

**Voice**

- female-leaning
- Source: TTS voice-over
- Remake: TTS voice-over: CapCut text-to-speech or another TTS tool, with a similar voice and pace

**Music**

- Tempo: 106 BPM; F major; ending: cut off hard
- Source: to confirm
- Remake: The original track leans stock library music: search a library by BPM / mood / key for a similar track, or generate a royalty-free track in a similar style with AI

**Sound effects** (13 hits, 7 distinct sounds)

| Sound | Listen | Type | Times used | At | On screen |
|---|---|---|---|---|---|
| F1 | [listen](sfx/sfx_01.wav) | click | 1 | 1.0s | text label "@The_Alex" appears |
| F2 | [listen](sfx/sfx_02.wav) | whoosh | 3 | 1.7s, 38.0s, 68.7s | cut; text label "ASTRA" appears |
| F3 | [listen](sfx/sfx_03.wav) | pop | 4 | 3.2s, 9.7s, 10.2s, 40.6s | text label "ASTRA" appears; text label "Actual Reso" appears; cut |
| F4 | [listen](sfx/sfx_04.wav) | pop | 2 | 3.7s, 39.3s | text label "And if you make" appears; cut |
| F5 | [listen](sfx/sfx_05.wav) | ding | 1 | 6.4s | cut |
| F6 | [listen](sfx/sfx_06.wav) | pop | 1 | 28.7s | cut |
| F7 | [listen](sfx/sfx_07.wav) | other | 1 | 68.1s | text label "possible" appears |

- Remake: play each sound, find a similar one in your editor's library and place it at the times under “At”

**Listen to the tracks**

- voice: [stems/vocals.wav](stems/vocals.wav)
- music: [stems/music.wav](stems/music.wav)

<details class="ref"><summary>Sound measurements and evidence</summary>

![audio](audio.png)

- Loudness -16.4 dBFS, peak -1.0 dBFS
- sound runs across cuts, laid in post as one bed (background changes 6.1dB at cuts vs 5.5dB within shots)
- Voice on 78% of the duration, pitch about 214.1Hz
- Voice source: TTS voice-over (TTS voice-over 64%, human recording 27%, native dialogue from the AI video model 9%)
  - Voice and background sound run across cuts: the voice-over was laid on separately in post (TTS or a human voice-over)
- tempo may also be 52.7/210.9 BPM; music on 92% of the duration (0.0–80.0s); section changes at 4.5s, 12.5s, 19.0s, 23.0s, 44.0s, 48.0s; 24% of cuts land on a beat (chance: about 23%)
- Music source: to confirm (stock library music 63%, well-known song 23%, AI-generated music 13%)
  - The music is a bed under the picture: in a regular video the bed usually comes from a stock library (prior)
  - The voice is speech / narration, not singing (sustained-pitch ratio 0.12): a regular "voice-over + music bed" video
  - The music is hard-cut at the end (still at full level when the video stops): typical of a trimmed existing track
  - Nothing about this track beyond the format prior and weak cues like the ending (no source heard, no platform music tag): source to confirm; an AI-generated bed cannot be told from a library bed here
  - How to confirm: Check the music tag on the original Douyin / Xiaohongshu / TikTok post: a song title → existing track; "original sound - @creator" → uploaded by the creator (for music videos, usually an AI song)
  - How to confirm: Run it through Shazam / ACRCloud or another song-ID service: a hit means an existing song

</details>

## Open questions

- Shot #1 (0.0–1.6s): 3D render at only 51% confidence, runner-up AI-generated video
- Shot #2 (1.6–2.5s): Live action or AI, to confirm: the platform transcode erased the noise cues; this shot carries no 24fps-source duplicate frames, but the file is not native 30fps throughout, needs an image reader
- Shot #3 (2.5–3.2s): Tools say 3D render, the image review says AI-generated video; on the AI / live-action axis the fusion follows the tools (eval-calibrated): check the frames to see whether the review's evidence is really visible
- Shot #4 (3.2–4.2s): film / TV footage rests on a single image reader (the tools cannot measure this class): film / TV footage is easily confused with AI dramas and self-shot footage, take another look
- Shot #6 (6.3–8.3s): screen recording / screenshot at only 49% confidence, runner-up code / template render
- Shot #8 (9.7–10.2s): screen recording / screenshot at only 35% confidence, runner-up AI-generated video
- Shot #9 (10.2–10.8s): screen recording / screenshot at only 40% confidence, runner-up code / template render
- Shot #11 (11.8–13.1s): screen recording / screenshot at only 49% confidence, runner-up AI-generated video
- Shot #12 (13.1–13.6s): screen recording / screenshot at only 36% confidence, runner-up AI-generated video
- Shot #13 (13.6–13.8s): screen recording / screenshot at only 48% confidence, runner-up code / template render
- Shot #14 (13.8–14.1s): screen recording / screenshot at only 48% confidence, runner-up AI-generated video
- Shot #15 (14.1–14.6s): screen recording / screenshot at only 48% confidence, runner-up code / template render
- Shot #16 (14.6–14.8s): screen recording / screenshot at only 34% confidence, runner-up AI-generated video
- Shot #17 (14.8–15.3s): screen recording / screenshot at only 40% confidence, runner-up code / template render
- Shot #19 (16.0–18.9s): screen recording / screenshot at only 43% confidence, runner-up AI-generated video
- Shot #22 (21.2–21.6s): Live action / stop motion or AI, to confirm: no AIGC label; 24fps-source marks appear in AI video, stop motion and cinema-camera footage alike
- Shot #23 (21.6–21.7s): screen recording / screenshot at only 32% confidence, runner-up AI-generated video
- Shot #24 (21.7–22.5s): Live action / stop motion or AI, to confirm: no AIGC label; 24fps-source marks appear in AI video, stop motion and cinema-camera footage alike
- Shot #25 (22.5–24.2s): screen recording / screenshot at only 50% confidence, runner-up AI-generated video
- Shot #27 (26.3–27.7s): screen recording / screenshot at only 48% confidence, runner-up AI-generated video
- Shot #29 (28.7–32.1s): 3D render at only 50% confidence, runner-up AI-generated video
- Shot #30 (32.1–35.9s): screen recording / screenshot at only 42% confidence, runner-up AI-generated video
- Shot #38 (42.9–44.4s): screen recording / screenshot at only 32% confidence, runner-up AI-generated video
- Shot #38 (42.9–44.4s): embedded video clip: real material or generated, to confirm
- Shot #39 (44.4–45.4s): screen recording / screenshot at only 32% confidence, runner-up AI-generated video
- Shot #39 (44.4–45.4s): photo / image: real material or generated, to confirm
- Shot #40 (45.4–47.1s): 3D render at only 44% confidence, runner-up AI-generated video
- Shot #46 (52.9–54.9s): 3D render at only 56% confidence, runner-up AI-generated video
- Shot #50 (58.1–60.6s): 3D render at only 49% confidence, runner-up AI-generated video
- Shot #53 (63.3–65.0s): screen recording / screenshot at only 31% confidence, runner-up AI-generated video
- Shot #54 (65.0–66.3s): 3D render at only 58% confidence, runner-up AI-generated video
- Shot #55 (66.3–67.1s): 3D render at only 56% confidence, runner-up AI-generated video
- Shot #57 (68.7–70.5s): film / TV footage rests on a single image reader (the tools cannot measure this class): film / TV footage is easily confused with AI dramas and self-shot footage, take another look
- Shot #61 (78.2–79.1s): screen recording / screenshot at only 39% confidence, runner-up AI-generated video
- Shot #63 (79.5–80.5s): photo / image: real material or generated, to confirm
- No AI listened to the soundtrack (the review covered the picture only): real voice versus TTS is inferred from the waveform; the effects were found on the separated effects track and their types are estimated from the sound. Play the stems and each effect under “Sound” to check
- music source to confirm: most likely stock library music (63%); how to check is under “Sound”

# Part two · Remake plan

Planned for **MiniMax H3 / H3 Max**: ≤15 s per call, several shots per call, takes reference video (3 clips, ≤15 s in all), ≤9 reference images, first / last frame, native sound. Name another model and the split, lengths and prompts are redone for it.

## Remake it yourself: do it in this order

Copy the method and the rhythm, not the pictures: keep what each part does and fill it with your own content and material.

This is a 3D / animation. Do the steps in this order; the detail for each is in the matching subsection below. 30% of the time is a screen tutorial / software demo; its steps are included.

1. **Write the content**: write yours in the same 7 steps as the original (narrative line under “Content and structure”)
2. **Collect material**: the real material in the picture (live footage, clip from a film / series, UI screenshot, screen recording) needs the original files, listed under “What to prepare”; one reference image per recurring character to lock appearance across shots: Kane Kallaway
3. **Generate**: 10 calls (26 s), several shots each. Each shot gets one source frame for composition (subtitles erased, in `remake/refs/`), the swapped-in people, animals and products get reference images, and the prompt lists the shots in order
4. **Adapt the prompts to your model**: each unit's draft is already laid out in MiniMax H3 / H3 Max's shot, tag and audio format; refine it against the model's prompt guide before generating (or run `rea-video plan <folder> --rewrite-prompts`)
5. **Live shots**: 14 shots to film yourself; camera and light under “Shoot” below
6. **Motion graphics**: have the agent make an editable first version and change the text and pictures on top of it rather than starting from scratch; the first version is only a start, where it differs from the original is under “Code build”
7. **Voice**: the original is TTS voice-over; record it yourself or use TTS; 9 lines with their pace in the script table under “Sound”; delivery per “Acting and emotion”
8. **Edit**: follow the order and lengths in the shot list; the original has 63 shots at 1.3s each; 14 transitions under “Edit”
9. **Subtitles and styled text**: timing and style under “Packaging layer”
10. **Music**: find a track at the same tempo and mood (source: to confirm, about 106 BPM, F major)
11. **Sound effects**: 13; place similar ones from a library at the times under “Sound”
12. **Put it together and compare**: hand the shots you made to the agent; it places them on the original timeline, keeps the original where yours are missing, and renders a side-by-side comparison with the original

### What to prepare

- Real files shown in the picture (screenshots, photos, recordings; get the originals):
  - **clip from a film / series** (whole frame): shots #4, #57, 2.8s in all
  - **UI screenshot** (whole frame): shots #6, #8–#17, #19, #21, #23, #25, #27, #30, #38, #39, #53, #61, 24.4s in all
  - **screen recording** (part of the frame x72% y6% w28% h45%): shots #25, 1.7s in all

### Shoot

Shoot every shot of one scene before moving to the next; within a scene, shoot the wider sizes first and the close-ups last so the lighting is set only once. Leave about 1s of handle at both ends of every take.

**S1**: shots #2, #5, #7, #18, #20, #28, #31, #37, #42, #43, #49, #52, #56, #58 (18.43s on screen); Home studio, Window blinds with a lit lamp, shelving with bottles, cool teal LED strip, dark room
- Lighting: night / low-light ambient, no dedicated fill, key light frame left, three-quarter front, warm (about 3000–4000K)
- Setup medium close-up · moving camera (gimbal / handheld pan) · pull-out: shots #2, 0.88s on screen, shoot about 2.9s
- Setup close-up · moving camera (gimbal / handheld pan) · pan / track/pull-out/push-in/static: shots #5, #18, #31, #37, #42, #43, #52, 9.51s on screen, shoot about 23.5s
- Setup close-up · handheld · pan / track/push-in/static: shots #7, #20, #28, 2.88s on screen, shoot about 8.9s
- Setup close-up · fixed camera (tripod / mount / on the desk) · static: shots #49, #56, #58, 5.17s on screen, shoot about 11.2s

### AI generation

**10 generations, 26 s in total**

> ⚠️ G1, G2, G3, G4, G5, G6, G7, G8, G9, G10: the prompts are the tool's drafts, already in MiniMax H3 / H3 Max's layout. Check them against the model's conventions and good prompts for similar shots, then put the finals into `remake/prompts.json`; `rea-video plan` then checks the format.

- **How it is generated**: multi-shot from key frames

| Part | Shots | Time | Length | Prepare |
|---|---|---|---|---|
| G1 | #1 | 0.0–1.6s | generate 4s, trim to 1.6s | reference images |
| G2 | #3 | 2.5–3.2s | generate 4s, trim to 0.7s | reference images |
| G3 | #22, #24 | 21.2–21.6s, 21.7–22.5s | generate 4s, trim to 1.2s | reference images |
| G4 | #29 | 28.7–32.1s | generate 4s, trim to 3.4s | reference images |
| G5 | #40, #41 | 45.4–48.9s | 3.5s | reference images |
| G6 | #44–#47 | 50.4–56.0s | 5.6s | reference images |
| G7 | #48 | 56.0–56.8s | generate 4s, trim to 0.8s | reference images |
| G8 | #50, #51 | 58.1–62.2s | generate 5s, trim to 4.0s | reference images |
| G9 | #54, #55 | 65.0–67.1s | generate 4s, trim to 2.1s | reference images |
| G10 | #59 | 72.8–75.8s | generate 4s, trim to 3.0s | reference images |

<details class="ref"><summary>Why it is split this way</summary>

- Grouping: consecutive shots share a call where they fit, ≤10s per call, ≤4 shots; a long stretch is cut at a scene change first
- Inputs: the model also takes reference video, but key frames are used here: one key frame per shot fixes composition and look, swapped-in things get their own images
- Audio: the model can generate action sound effects and ambience along with the picture; voice-over is better done as separate TTS and mixed in, so copy and timing stay editable
- Packaging: the text label on the generated shots is post-production packaging: keep it out of the prompts (erased from source references) and lay it back on from the packaging timeline after generation

</details>

<details><summary>Frames to make first (17)</summary>

When swapping people or products, or switching to shot-by-shot image-to-video, prepare each shot's first frame as below:

| Shot | Role | How | Reference images | Save as |
|---|---|---|---|---|
| #1 | first frame | text-to-image (also serves as character anchor image) | `shots/shot_001_first.jpg` (source first frame: composition and style reference) | `remake/redrawn/shot001.png` |
| #3 | first frame | image-to-image / reference edit (lock character look) | anchor frame from shot #1 (locks Kane Kallaway look and outfit); `shots/shot_003_first.jpg` (source first frame: shot framing and pose reference) | `remake/redrawn/shot003.png` |
| #22 | first frame | image-to-image / reference edit (lock character look) | anchor frame from shot #1 (locks Kane Kallaway look and outfit); `shots/shot_022_first.jpg` (source first frame: shot framing and pose reference) | `remake/redrawn/shot022.png` |
| #24 | first frame | image-to-image / reference edit (lock character look) | anchor frame from shot #1 (locks Kane Kallaway look and outfit); `shots/shot_024_first.jpg` (source first frame: shot framing and pose reference) | `remake/redrawn/shot024.png` |
| #29 | first frame | image-to-image / reference edit (lock character look) | anchor frame from shot #1 (locks Kane Kallaway look and outfit); `shots/shot_029_first.jpg` (source first frame: shot framing and pose reference) | `remake/redrawn/shot029.png` |
| #40 | first frame | image-to-image / reference edit (lock character look) | anchor frame from shot #1 (locks Kane Kallaway look and outfit); `shots/shot_040_first.jpg` (source first frame: shot framing and pose reference) | `remake/redrawn/shot040.png` |
| #41 | first frame | image-to-image / reference edit (lock character look) | anchor frame from shot #1 (locks Kane Kallaway look and outfit); `shots/shot_041_first.jpg` (source first frame: shot framing and pose reference) | `remake/redrawn/shot041.png` |
| #44 | first frame | image-to-image / reference edit (lock character look) | anchor frame from shot #1 (locks Kane Kallaway look and outfit); `shots/shot_044_first.jpg` (source first frame: shot framing and pose reference) | `remake/redrawn/shot044.png` |
| #45 | first frame | image-to-image / reference edit (lock character look) | anchor frame from shot #1 (locks Kane Kallaway look and outfit); `shots/shot_045_first.jpg` (source first frame: shot framing and pose reference) | `remake/redrawn/shot045.png` |
| #46 | first frame | image-to-image / reference edit (lock character look) | anchor frame from shot #1 (locks Kane Kallaway look and outfit); `shots/shot_046_first.jpg` (source first frame: shot framing and pose reference) | `remake/redrawn/shot046.png` |
| #47 | first frame | image-to-image / reference edit (lock character look) | anchor frame from shot #1 (locks Kane Kallaway look and outfit); `shots/shot_047_first.jpg` (source first frame: shot framing and pose reference) | `remake/redrawn/shot047.png` |
| #48 | first frame | image-to-image / reference edit (lock character look) | anchor frame from shot #1 (locks Kane Kallaway look and outfit); `shots/shot_048_first.jpg` (source first frame: shot framing and pose reference) | `remake/redrawn/shot048.png` |
| #50 | first frame | image-to-image / reference edit (lock character look) | anchor frame from shot #1 (locks Kane Kallaway look and outfit); `shots/shot_050_first.jpg` (source first frame: shot framing and pose reference) | `remake/redrawn/shot050.png` |
| #51 | first frame | image-to-image / reference edit (lock character look) | anchor frame from shot #1 (locks Kane Kallaway look and outfit); `shots/shot_051_first.jpg` (source first frame: shot framing and pose reference) | `remake/redrawn/shot051.png` |
| #54 | first frame | image-to-image / reference edit (lock character look) | anchor frame from shot #1 (locks Kane Kallaway look and outfit); `shots/shot_054_first.jpg` (source first frame: shot framing and pose reference) | `remake/redrawn/shot054.png` |
| #55 | first frame | image-to-image / reference edit (lock character look) | anchor frame from shot #1 (locks Kane Kallaway look and outfit); `shots/shot_055_first.jpg` (source first frame: shot framing and pose reference) | `remake/redrawn/shot055.png` |
| #59 | first frame | image-to-image / reference edit (lock character look) | anchor frame from shot #1 (locks Kane Kallaway look and outfit); `shots/shot_059_first.jpg` (source first frame: shot framing and pose reference) | `remake/redrawn/shot059.png` |

- **#1 first frame (text-to-image (also serves as character anchor image))**
  - Image prompt: Vertical 9:16. medium close-up, subject in the lower middle of the frame, camera push-in. Top half: screen recording of a ChatGPT/Codex prompt box typing "take the sequence C1082-001, on pro project file, and trim" over a blue-red gradient; red headline bar. Bottom half: Kane on camera, hands moving, small white word caption "ChatGPT"
- **#3 first frame (image-to-image / reference edit (lock character look))**
  - Image prompt: Keep the exact facial features and outfit from shot #1's anchor image: Vertical 9:16. medium close-up, subject in the lower middle of the frame. Top half: dark shot of a silhouetted head with a yellow ball hanging on a drawn line, slow drift (looks like an AI or CG clip); headline bar fading out. Bottom: Kane
- **#22 first frame (image-to-image / reference edit (lock character look))**
  - Image prompt: Keep the exact facial features and outfit from shot #1's anchor image: Vertical 9:16. medium shot, subject in the lower middle of the frame, camera pull-out. Top half: AI-generated cinematic clips (purple lightning storm; man in suit sitting before ruins) shown as the agent's B-roll. Bottom: Kane
- **#24 first frame (image-to-image / reference edit (lock character look))**
  - Image prompt: Keep the exact facial features and outfit from shot #1's anchor image: Vertical 9:16. medium close-up, subject in the lower middle of the frame, camera push-in. Top half: AI-generated cinematic clips (purple lightning storm; man in suit sitting before ruins) shown as the agent's B-roll. Bottom: Kane
- **#29 first frame (image-to-image / reference edit (lock character look))**
  - Image prompt: Keep the exact facial features and outfit from shot #1's anchor image: Vertical 9:16. medium close-up, subject in the lower middle of the frame, camera pan / track. Top half: dark screenshot of a Codex/ChatGPT text output or the "What should we build?" start screen; credit tag @ForwardEditor. Bottom: Kane
- **#40 first frame (image-to-image / reference edit (lock character look))**
  - Image prompt: Keep the exact facial features and outfit from shot #1's anchor image: Vertical 9:16. medium close-up, subject in the lower middle of the frame, camera push-in. Top half: top-down 3D city animation with a cursor ("3D animations"). Bottom: Kane
- **#41 first frame (image-to-image / reference edit (lock character look))**
  - Image prompt: Keep the exact facial features and outfit from shot #1's anchor image: Vertical 9:16. medium close-up, subject in the lower middle of the frame. Top half: pink sports car with neon green outline in a rounded card ("motion graphics"). Bottom: Kane
- **#44 first frame (image-to-image / reference edit (lock character look))**
  - Image prompt: Keep the exact facial features and outfit from shot #1's anchor image: Vertical 9:16. medium close-up, subject in the lower middle of the frame, camera push-in. Top half: 3D scene of a rocket (small in a dark room with a man watching; spiral-staircase building with tiny figures; rocket on a launch pad; BridgeMind "07" capsule close-up) shown as proof of automatic 3D/Blender work; credit tags @pallavmac, @bridgemindai. Bottom: Kane. The BridgeMind logo is incidental, not a sponsor read
- **#45 first frame (image-to-image / reference edit (lock character look))**
  - Image prompt: Keep the exact facial features and outfit from shot #1's anchor image: Vertical 9:16. medium close-up, subject in the lower middle of the frame. Top half: 3D scene of a rocket (small in a dark room with a man watching; spiral-staircase building with tiny figures; rocket on a launch pad; BridgeMind "07" capsule close-up) shown as proof of automatic 3D/Blender work; credit tags @pallavmac, @bridgemindai. Bottom: Kane. The BridgeMind logo is incidental, not a sponsor read
- **#46 first frame (image-to-image / reference edit (lock character look))**
  - Image prompt: Keep the exact facial features and outfit from shot #1's anchor image: Vertical 9:16. medium close-up, subject in the lower middle of the frame, camera push-in. Top half: 3D scene of a rocket (small in a dark room with a man watching; spiral-staircase building with tiny figures; rocket on a launch pad; BridgeMind "07" capsule close-up) shown as proof of automatic 3D/Blender work; credit tags @pallavmac, @bridgemindai. Bottom: Kane. The BridgeMind logo is incidental, not a sponsor read
- **#47 first frame (image-to-image / reference edit (lock character look))**
  - Image prompt: Keep the exact facial features and outfit from shot #1's anchor image: Vertical 9:16. medium close-up, subject in the lower middle of the frame. Top half: 3D scene of a rocket (small in a dark room with a man watching; spiral-staircase building with tiny figures; rocket on a launch pad; BridgeMind "07" capsule close-up) shown as proof of automatic 3D/Blender work; credit tags @pallavmac, @bridgemindai. Bottom: Kane. The BridgeMind logo is incidental, not a sponsor read
- **#48 first frame (image-to-image / reference edit (lock character look))**
  - Image prompt: Keep the exact facial features and outfit from shot #1's anchor image: Vertical 9:16. medium close-up, subject in the lower middle of the frame. Top half: 3D scene of a rocket (small in a dark room with a man watching; spiral-staircase building with tiny figures; rocket on a launch pad; BridgeMind "07" capsule close-up) shown as proof of automatic 3D/Blender work; credit tags @pallavmac, @bridgemindai. Bottom: Kane. The BridgeMind logo is incidental, not a sponsor read
- **#50 first frame (image-to-image / reference edit (lock character look))**
  - Image prompt: Keep the exact facial features and outfit from shot #1's anchor image: Vertical 9:16. medium close-up, subject in the lower middle of the frame. Top half: photoreal house exterior and interior renders in a collage (automated video of architecture), credit tag. Bottom: Kane
- **#51 first frame (image-to-image / reference edit (lock character look))**
  - Image prompt: Keep the exact facial features and outfit from shot #1's anchor image: Vertical 9:16. medium close-up, subject in the lower middle of the frame. Top half: photoreal house exterior and interior renders in a collage (automated video of architecture), credit tag. Bottom: Kane
- **#54 first frame (image-to-image / reference edit (lock character look))**
  - Image prompt: Keep the exact facial features and outfit from shot #1's anchor image: Vertical 9:16. medium close-up, subject in the lower middle of the frame, camera push-in. Top half: game-engine character scenes (gold mage with staff; purple robot) with credit tag @jumperz. Bottom: Kane
- **#55 first frame (image-to-image / reference edit (lock character look))**
  - Image prompt: Keep the exact facial features and outfit from shot #1's anchor image: Vertical 9:16. medium close-up, subject in the lower middle of the frame, camera push-in. Top half: game-engine character scenes (gold mage with staff; purple robot) with credit tag @jumperz. Bottom: Kane
- **#59 first frame (image-to-image / reference edit (lock character look))**
  - Image prompt: Keep the exact facial features and outfit from shot #1's anchor image: Vertical 9:16. medium close-up, subject in the lower middle of the frame, camera push-in. Top half: 3D claw-machine animation with coloured balls. Bottom: Kane. Caption "into the"

</details>

<details><summary>G1 · shots #1 · 1.6s</summary>

- reference images: source frames of shots #1 (subtitles erased)

Draft prompt (in MiniMax H3 / H3 Max's layout; check it and put the final into remake/prompts.json before generating):

```text
integrated_multimodal_description: Generate the shots below in order in one go, hard cuts between them; each shot takes composition, size and camera from its source frame image. Vertical 9:16; night / low-light ambient, no dedicated fill, soft light, warm tones, background sharp.
[Shot 1] Top half: screen recording of a ChatGPT/Codex prompt box typing "take the sequence C1082-001, on pro project file, and trim" over a blue-red gradient; red headline bar. Bottom half: Kane on camera, hands moving, small white word caption "ChatGPT". (composition: <Picture 1>)
overall_soundscape: Only the natural sounds of the actions on screen.
non_diegetic_music: N/A
```

</details>

<details><summary>G2 · shots #3 · 0.7s</summary>

- reference images: source frames of shots #3 (subtitles erased)

Draft prompt (in MiniMax H3 / H3 Max's layout; check it and put the final into remake/prompts.json before generating):

```text
integrated_multimodal_description: Generate the shots below in order in one go, hard cuts between them; each shot takes composition, size and camera from its source frame image. Vertical 9:16; night / low-light ambient, no dedicated fill, soft light, warm tones, background sharp.
[Shot 1] Top half: dark shot of a silhouetted head with a yellow ball hanging on a drawn line, slow drift (looks like an AI or CG clip); headline bar fading out. Bottom: Kane. (composition: <Picture 1>)
overall_soundscape: Only the natural sounds of the actions on screen.
non_diegetic_music: N/A
```

</details>

<details><summary>G3 · shots #22, #24 · 1.2s</summary>

- reference images: source frames of shots #22, #24 (subtitles erased)

- these shots are separated by inserts in the cut: generate them together and put the inserts back in the edit

Draft prompt (in MiniMax H3 / H3 Max's layout; check it and put the final into remake/prompts.json before generating):

```text
integrated_multimodal_description: Generate the shots below in order in one go, hard cuts between them; each shot takes composition, size and camera from its source frame image. Vertical 9:16; night / low-light ambient, no dedicated fill, soft light, warm tones, background sharp.
[Shot 1] Top half: AI-generated cinematic clips (purple lightning storm; man in suit sitting before ruins) shown as the agent's B-roll. Bottom: Kane. (composition: <Picture 1>)
[Shot 2] At 00:00.334, the camera cuts to: Top half: AI-generated cinematic clips (purple lightning storm; man in suit sitting before ruins) shown as the agent's B-roll. Bottom: Kane. (composition: <Picture 2>)
overall_soundscape: Only the natural sounds of the actions on screen.
non_diegetic_music: N/A
```

</details>

<details><summary>G4 · shots #29 · 3.4s</summary>

- reference images: source frames of shots #29 (subtitles erased)

Draft prompt (in MiniMax H3 / H3 Max's layout; check it and put the final into remake/prompts.json before generating):

```text
integrated_multimodal_description: Generate the shots below in order in one go, hard cuts between them; each shot takes composition, size and camera from its source frame image. Vertical 9:16; night / low-light ambient, no dedicated fill, soft light, warm tones, background sharp.
[Shot 1] Top half: dark screenshot of a Codex/ChatGPT text output or the "What should we build?" start screen; credit tag @ForwardEditor. Bottom: Kane. (composition: <Picture 1>)
overall_soundscape: Only the natural sounds of the actions on screen.
non_diegetic_music: N/A
```

</details>

<details><summary>G5 · shots #40, #41 · 3.5s</summary>

- reference images: source frames of shots #40, #41 (subtitles erased)

Draft prompt (in MiniMax H3 / H3 Max's layout; check it and put the final into remake/prompts.json before generating):

```text
integrated_multimodal_description: Generate the shots below in order in one go, hard cuts between them; each shot takes composition, size and camera from its source frame image. Vertical 9:16; night / low-light ambient, no dedicated fill, soft light, warm tones, background sharp.
[Shot 1] Top half: top-down 3D city animation with a cursor ("3D animations"). Bottom: Kane. (composition: <Picture 1>)
[Shot 2] At 00:01.710, the camera cuts to: Top half: pink sports car with neon green outline in a rounded card ("motion graphics"). Bottom: Kane. (composition: <Picture 2>)
overall_soundscape: Only the natural sounds of the actions on screen.
non_diegetic_music: N/A
```

</details>

<details><summary>G6 · shots #44–#47 · 5.6s</summary>

- reference images: source frames of shots #44, #45, #46, #47 (subtitles erased)

Draft prompt (in MiniMax H3 / H3 Max's layout; check it and put the final into remake/prompts.json before generating):

```text
integrated_multimodal_description: Generate the shots below in order in one go, hard cuts between them; each shot takes composition, size and camera from its source frame image. Vertical 9:16; night / low-light ambient, no dedicated fill, soft light, warm tones, background sharp.
[Shot 1] Top half: 3D scene of a rocket (small in a dark room with a man watching; spiral-staircase building with tiny figures; rocket on a launch pad; BridgeMind "07" capsule close-up) shown as proof of automatic 3D/Blender work; credit tags @pallavmac, @bridgemindai. Bottom: Kane. The BridgeMind logo is incidental, not a sponsor read. (composition: <Picture 1>)
[Shot 2] At 00:01.502, the camera cuts to: Top half: 3D scene of a rocket (small in a dark room with a man watching; spiral-staircase building with tiny figures; rocket on a launch pad; BridgeMind "07" capsule close-up) shown as proof of automatic 3D/Blender work; credit tags @pallavmac, @bridgemindai. Bottom: Kane. The BridgeMind logo is incidental, not a sponsor read. (composition: <Picture 2>)
[Shot 3] At 00:02.503, the camera cuts to: Top half: 3D scene of a rocket (small in a dark room with a man watching; spiral-staircase building with tiny figures; rocket on a launch pad; BridgeMind "07" capsule close-up) shown as proof of automatic 3D/Blender work; credit tags @pallavmac, @bridgemindai. Bottom: Kane. The BridgeMind logo is incidental, not a sponsor read. (composition: <Picture 3>)
[Shot 4] At 00:04.505, the camera cuts to: Top half: 3D scene of a rocket (small in a dark room with a man watching; spiral-staircase building with tiny figures; rocket on a launch pad; BridgeMind "07" capsule close-up) shown as proof of automatic 3D/Blender work; credit tags @pallavmac, @bridgemindai. Bottom: Kane. The BridgeMind logo is incidental, not a sponsor read. (composition: <Picture 4>)
overall_soundscape: Only the natural sounds of the actions on screen.
non_diegetic_music: N/A
```

</details>

<details><summary>G7 · shots #48 · 0.8s</summary>

- reference images: source frames of shots #48 (subtitles erased)

Draft prompt (in MiniMax H3 / H3 Max's layout; check it and put the final into remake/prompts.json before generating):

```text
integrated_multimodal_description: Generate the shots below in order in one go, hard cuts between them; each shot takes composition, size and camera from its source frame image. Vertical 9:16; night / low-light ambient, no dedicated fill, soft light, warm tones, background sharp.
[Shot 1] Top half: 3D scene of a rocket (small in a dark room with a man watching; spiral-staircase building with tiny figures; rocket on a launch pad; BridgeMind "07" capsule close-up) shown as proof of automatic 3D/Blender work; credit tags @pallavmac, @bridgemindai. Bottom: Kane. The BridgeMind logo is incidental, not a sponsor read. (composition: <Picture 1>)
overall_soundscape: Only the natural sounds of the actions on screen.
non_diegetic_music: N/A
```

</details>

<details><summary>G8 · shots #50, #51 · 4.0s</summary>

- reference images: source frames of shots #50, #51 (subtitles erased)

Draft prompt (in MiniMax H3 / H3 Max's layout; check it and put the final into remake/prompts.json before generating):

```text
integrated_multimodal_description: Generate the shots below in order in one go, hard cuts between them; each shot takes composition, size and camera from its source frame image. Vertical 9:16; night / low-light ambient, no dedicated fill, soft light, warm tones, background sharp.
[Shot 1] Top half: photoreal house exterior and interior renders in a collage (automated video of architecture), credit tag. Bottom: Kane. (composition: <Picture 1>)
[Shot 2] At 00:02.461, the camera cuts to: Top half: photoreal house exterior and interior renders in a collage (automated video of architecture), credit tag. Bottom: Kane. (composition: <Picture 2>)
overall_soundscape: Only the natural sounds of the actions on screen.
non_diegetic_music: N/A
```

</details>

<details><summary>G9 · shots #54, #55 · 2.1s</summary>

- reference images: source frames of shots #54, #55 (subtitles erased)

Draft prompt (in MiniMax H3 / H3 Max's layout; check it and put the final into remake/prompts.json before generating):

```text
integrated_multimodal_description: Generate the shots below in order in one go, hard cuts between them; each shot takes composition, size and camera from its source frame image. Vertical 9:16; night / low-light ambient, no dedicated fill, soft light, warm tones, background sharp.
[Shot 1] Top half: game-engine character scenes (gold mage with staff; purple robot) with credit tag @jumperz. Bottom: Kane. (composition: <Picture 1>)
[Shot 2] At 00:01.335, the camera cuts to: Top half: game-engine character scenes (gold mage with staff; purple robot) with credit tag @jumperz. Bottom: Kane. (composition: <Picture 2>)
overall_soundscape: Only the natural sounds of the actions on screen.
non_diegetic_music: N/A
```

</details>

<details><summary>G10 · shots #59 · 3.0s</summary>

- reference images: source frames of shots #59 (subtitles erased)

Draft prompt (in MiniMax H3 / H3 Max's layout; check it and put the final into remake/prompts.json before generating):

```text
integrated_multimodal_description: Generate the shots below in order in one go, hard cuts between them; each shot takes composition, size and camera from its source frame image. Vertical 9:16; night / low-light ambient, no dedicated fill, soft light, warm tones, background sharp.
[Shot 1] Top half: 3D claw-machine animation with coloured balls. Bottom: Kane. Caption "into the". (composition: <Picture 1>)
overall_soundscape: Only the natural sounds of the actions on screen.
non_diegetic_music: N/A
```

</details>

<details><summary>Prompt guides for MiniMax H3 / H3 Max</summary>

- https://huggingface.co/MiniMaxAI/MiniMax-H3/raw/main/docs/VIDEO_PROMPT_WRITING_GUIDE_base_en.md
- https://huggingface.co/MiniMaxAI/MiniMax-H3/raw/main/docs/VIDEO_PROMPT_WRITING_GUIDE_ref_en.md
- https://platform.minimax.io/docs/api-reference/video-generation-v2-create
- https://docs.comfy.org/tutorials/video/minimax/minimax-h3-prompt-guide.md

</details>

### Code build

Have a strong coding model (such as Claude Opus 5.5 or later, or the Gemini 4 series) rebuild it in code as one project, optionally on an HTML video framework such as HyperFrames or Remotion: cuts, transitions and each shot's key frames from "Rhythm and key frames", layout, colours and elements from the scenes below. Text and UI are 100% controllable, changing copy is a data change.

`rea-video code-remake <breakdown folder>` only makes a quick draft: it renders `code/remake.mp4` from each scene's sampled points / cut-out, motion and background glow and scores it. Particles, point clouds and data visualisations on a dark ground come close; an illustrated character's acting and morph transitions do not.

- Part 1: shots #6 (6.3–8.3s); #6 use real screen recordings
- Part 2: shots #8–#17 (9.7–15.3s); #8–#17 use real screen recordings
- Part 3: shots #19 (16.0–18.9s); #19 use real screen recordings
- Part 4: shots #21 (19.4–21.2s); #21 use real screen recordings
- Part 5: shots #23 (21.6–21.7s); #23 use real screen recordings
- Part 6: shots #25–#27 (22.5–27.7s); #25, #27 use real screen recordings
- Part 7: shots #30 (32.1–35.9s); #30 use real screen recordings
- Part 8: shots #32–#36 (37.8–40.8s)
- Part 9: shots #38, #39 (42.9–45.4s); #38, #39 use real screen recordings
- Part 10: shots #53 (63.3–65.0s); #53 use real screen recordings
- Part 11: shots #60–#63 (75.8–80.5s); #61 use real screen recordings

Remake assets (all in the report folder; hand them over together with the data below to whoever writes the code, or to an LLM):
- `shots/shot_XXX_first.jpg` / `_last.jpg`: first / last frame of each shot at full size, for layout, type size and margins
- `shots/shot_XXX_strip.jpg`: key frames about every 0.5 s, to follow the animation
- `shots/shot_XXX_elements.jpg` and `_el_NN.jpg` / `_st_NN.jpg` / `_ly_NN.jpg`: full-size crop of every element once settled, numbered as in the motion timeline; redraw shapes from them, cut out icons, logos and illustrations that cannot be redrawn
- `packaging/overlays.ass`, `packaging/timeline.json`: timing, position and colour of the text

How to build the pictures (by the measured picture type):
- data chart: SVG / D3 scales for axes and marks, numbers counted up with interpolate(), bars / lines grown with spring()
- vector shapes: SVG shapes + interpolate() / spring() keyframes, positions and timing measured from the frame
- kinetic type: Word-by-word spring() entrances (offset + scale + opacity), highlight boxes on key words; match font, size and leading from the frame

| Shot | Time | Build | Picture | Camera | Colours | On-screen text |
|---|---|---|---|---|---|---|
| #6 | 6.3–8.3s | data chart | Full-frame screen recording of a Codex chat panel (blue message bubble reads "What you're watching is GPT-6 Astra in Codex ... controlling DaVinci Resolve using an MCP") on an orange-pink wallpaper, small round Kane face overlay top-left. | pull out 2%/s, picture drifts left | ground #1b1d1b · #131011 #02506d #2f3031 #4d4641 · drawn #484549 #e2554a #87879d #e1e1e1 | Offtine-A / it / Export |
| #8 | 9.7–10.2s | data chart | Top half: screen recording of DaVinci Resolve / Premiere timeline with the agent cutting; viewer flickers between clip and black. Bottom: Kane. | pull out 74%/s, picture drifts right | white, orange | is GPT-6 Astra / @rewind02 / 01:00:00:12 |
| #9 | 10.2–10.8s | data chart | Top half: screen recording of DaVinci Resolve / Premiere timeline with the agent cutting; viewer flickers between clip and black. Bottom: Kane. | push in 1%/s | ground #07090b · #1c1d1e #272727 #564842 #7d736e · drawn #977359 #564b47 #8196a4 | is GPT-6 Astra / @rewind02 / 01:00:11:00 |
| #10 | 10.8–11.8s | data chart | Top half: screen recording of DaVinci Resolve / Premiere timeline with the agent cutting; viewer flickers between clip and black. Bottom: Kane. | push in 2%/s | ground #0d0c10 · #212224 #3d3c3b #655246 #817772 · drawn #a6724a #52453f #5a7791 #bec0bc | is GPT-6 Astra / A1 / VO / @rewind02 / God's green earth. / ts a gift that we so often overlo |
| #11 | 11.8–13.1s | data chart | Top half: screen recording of DaVinci Resolve / Premiere timeline with the agent cutting; viewer flickers between clip and black. Bottom: Kane. | push in 2%/s | white, orange | ns / Master / @rewind02 / iste / RA /Gods Green Earth /Full Music v7 / Edited |
| #12 | 13.1–13.6s | data chart | Top half: DaVinci Resolve viewer showing a real clip (couple and child, ruins) with the edit page below; credit tag @rewind02. Bottom: Kane. | push in 2%/s | white, orange | DaVinci Resolve / @rewind02 / 01:00:11:00 |
| #13 | 13.6–13.8s | data chart | Top half: screen recording of DaVinci Resolve / Premiere timeline with the agent cutting; viewer flickers between clip and black. Bottom: Kane. | push in 1%/s | ground #0e0d12 · #000002 #222022 #393232 #80746c · drawn #81766f #4c413e #a97045 #d0dbdb | DaVinci Resolve / Gods Green Earth / Full Music v7 / Editex / @rewind02 / Typo / 01:00:06:00 |
| #14 | 13.8–14.1s | data chart | Top half: DaVinci Resolve viewer showing a real clip (couple and child, ruins) with the edit page below; credit tag @rewind02. Bottom: Kane. | push in 2%/s | white, orange | using an MCP. / Typography sources / 01:00:06:00 / @rewind02 |
| #15 | 14.1–14.6s | vector shapes | Top half: screen recording of DaVinci Resolve / Premiere timeline with the agent cutting; viewer flickers between clip and black. Bottom: Kane. | push in 1%/s | ground #0e0d12 · #000002 #222022 #3c3232 #5f4d45 · drawn #8f796a #434043 #83583a | using an MCP. / 01:00:34:0 / @rewind02 |
| #16 | 14.6–14.8s | vector shapes | Top half: DaVinci Resolve viewer showing a real clip (couple and child, ruins) with the edit page below; credit tag @rewind02. Bottom: Kane. | push in 2%/s | white | using an MCP. / 01:00:25:0 / @rewind02 |
| #17 | 14.8–15.3s | data chart | Top half: screen recording of DaVinci Resolve / Premiere timeline with the agent cutting; viewer flickers between clip and black. Bottom: Kane. | static frame, elements move inside it | ground #0b0b0f · #000002 #1d1c1e #2c292a #524743 · drawn #81756e #4a403e #ac7348 #d2dbd8 | using an MCP. / 01:00:11: / @rewind02 |
| #19 | 16.0–18.9s | data chart | Top half: dark screenshot of a Codex/ChatGPT text output or the "What should we build?" start screen; credit tag @ForwardEditor. Bottom: Kane. | pull out 11%/s, picture drifts right | white, orange, red | ported but unplaced.Normal-speed listening remains unverified. / @ForwardEditor / Edit Anth / [on-screen prompt text]|
| #21 | 19.4–21.2s | data chart | Top half: DaVinci Resolve with an AI-generated monster-in-city clip in the viewer. Bottom: Kane. | picture drifts left | white, orange | @EHuanglu / Filmera_di., / Filmera_cI... / Filmera_cll... / Filmera_cli.. / Filmera_cl. |
| #23 | 21.6–21.7s | vector shapes | Top half: DaVinci Resolve with an AI-generated monster-in-city clip in the viewer. Bottom: Kane. | static frame, elements move inside it | white, orange | find B-roll, / @EHuangluytrames / Al Studio / 00:00:03:00 / Filmera_clip171_V1-0005.mp4 / 00:00 |
| #25 | 22.5–24.2s | data chart | Top half: dark screenshot of a Codex/ChatGPT text output or the "What should we build?" start screen; credit tag @ForwardEditor. Bottom: Kane. | picture drifts left | white, orange | with the BrollL / @ForwardEditor / Yesterday 1151 PM / [on-screen prompt text]|
| #26 | 24.2–26.3s | data chart | Top half: custom animation test, a red-and-black kanji tile morphing on a white rounded card inside an After Effects/Fusion window. Bottom: Kane. | pull out 29%/s, picture drifts right | white, orange | dno / Demo Scenes / @dashiAlxz / 0-358 / Color / Add L |
| #27 | 26.3–27.7s | data chart | Top half: Resolve Fairlight audio tracks with green clips being moved (the "mix the sound" beat). Bottom: Kane. | picture drifts left | orange, white | all / Gods Green Earth PLAYBACK7 / @rewind02 / rth / PLAYBACK7 / 00:00:00 / 01:00:17:00 |
| #30 | 32.1–35.9s | data chart | Top half: screenshot of Kane's own Instagram-style profile card (handle, posts, followers) over a gradient, used as the "creator" illustration. Bottom: Kane. | pull out 10%/s, picture drifts up, rotates | white, orange, red | 540 / following / followers / posts / Kallaway / Al School |
| #32 | 37.8–38.5s | kinetic type | Top half: third-party motion-graphics clip (white card with typing cursor "I", dial reading "202", glitch ASCII pixel field, halftone, "In 2025" type card); credit tag @habibepta. Bottom: Kane. | push in 1%/s, picture drifts left | white | In2024 / feels like |
| #33 | 38.5–39.2s | data chart | Top half: third-party motion-graphics clip (white card with typing cursor "I", dial reading "202", glitch ASCII pixel field, halftone, "In 2025" type card); credit tag @habibepta. Bottom: Kane. | static frame, elements move inside it | ground #000002 · #0d0c10 #251f22 #806c5f #4e4038 · drawn #f8f8f8 #877c74 #61483e #af7549 | self editing / @habibepta / 00 / x:737 y:418 / x:935 y:418 / x1155y.419 |
| #34 | 39.2–39.3s | vector shapes | Top half: third-party motion-graphics clip (white card with typing cursor "I", dial reading "202", glitch ASCII pixel field, halftone, "In 2025" type card); credit tag @habibepta. Bottom: Kane. | static | orange, white | self editing. / @habibepta / 000000X |
| #35 | 39.3–40.0s | data chart | Top half: third-party motion-graphics clip (white card with typing cursor "I", dial reading "202", glitch ASCII pixel field, halftone, "In 2025" type card); credit tag @habibepta. Bottom: Kane. | static frame, elements move inside it | ground #000204 · #110f12 #2c2225 #7f6c61 #54443e · drawn #f7f6f6 #867e76 #5b4841 #ac7248 | alien technology / @habibepta / x:737 y:418 / x1155y419 / x:935 y:418 / y:478 |
| #36 | 40.0–40.8s | vector shapes | Top half: third-party motion-graphics clip (white card with typing cursor "I", dial reading "202", glitch ASCII pixel field, halftone, "In 2025" type card); credit tag @habibepta. Bottom: Kane. | static frame, elements move inside it | white | alien technology |
| #38 | 42.9–44.4s | vector shapes | Top half: DaVinci Resolve with colour scopes / a purple creature render in the viewer ("long form video"). Bottom: Kane. | push in 2%/s | orange, white, blue | @EXM |
| #39 | 44.4–45.4s | data chart | Top half: DaVinci Resolve with colour scopes / a purple creature render in the viewer ("long form video"). Bottom: Kane. | push in 2%/s | white, orange | Iong form video, / 00:00:03:04 / Filmera_clip186_V1-0023.mp4 / Media / @EHuanglu / 00:00:46:22 |
| #53 | 63.3–65.0s | vector shapes | Top half: Blender window with a locomotive 3D model. Bottom: Kane. | static | white, orange | @tomkrcha |
| #60 | 75.8–78.2s | data chart | Top half: black frame with white wireframe rocket line art and the word STARSHIP (credit @flaceju). Bottom: Kane. | static frame, elements move inside it | ground #000002 · #0e0c0f #211e20 #3a3333 #5e4f47 · drawn #847972 #4f433e #a97046 #e1e4e1 | @flaceju / x885 y:93 / abibepta / FrontierAl. / In your hands. / // starship.starbase |
| #61 | 78.2–79.1s | vector shapes | Top half: web-page screenshot with text "products are b..." on white. Bottom: Kane. | pull out 5%/s, picture drifts right | white, orange | bepta / x911 y:139 / @habibepta / ontierAl / yourhands / Buid something Lovatin |
| #62 | 79.1–79.5s | vector shapes | Top half: white ASCII/pixel chain pattern on black (credit @habibepta). Bottom: Kane. | static frame, elements move inside it | white, orange | only get better / @habibepta |
| #63 | 79.5–80.5s | vector shapes | Top half: pixel-type "BUT" that dissolves into an eye close-up with the clip text "Most of them will fail." (text belongs to the third-party clip). Bottom: Kane. | static | white, orange | Most of them wil / @habibepta |

Per-shot motion timeline (measured: positions in % of frame width / height, colours sampled once the element settles; read together with the key-frame strip)

<details class="ref"><summary>Motion #6 6.3–8.3s · 4 events</summary>

![#6 6.3–8.3s](shots/shot_006_strip.jpg)

- Ground #1b1d1b; other main colours #131011 #02506d #2f3031 #4d4641; drawn layer #484549 #e2554a #87879d #e1e1e1
Element crops (numbers match the motion list below; L = the continuously moving layer mid-shot and at the end, S = elements that never move), full-size files in `shots/`:

![#6 6.3–8.3s](shots/shot_006_elements.jpg)

- [crop L1](shots/shot_006_ly_01.jpg) [crop L2](shots/shot_006_ly_02.jpg) · Continuous layer: 46% of the frame moves through the whole shot (x 0%–100%, y 0%–100%), e.g. drifting gradients, particle flow, breathing glow
1. 6.41–6.74s · bottom (x 11%–96%, y 70%–80%) · disappears, moves rightward, ease-out · #676767 · text “Offtine-A / Medlos / Oggetto” · [crop](shots/shot_006_el_01.jpg)
2. 6.94–8.21s · middle (x 0%–100%, y 26%–57%) · changes, moves rightward, linear · #1c1c1b · text “ties / Effect Controls / Bin: TEMP” · [crop](shots/shot_006_el_02.jpg)
3. 7.07–8.21s · bottom (x 0%–100%, y 55%–100%) · appears, slides downward, ease-in-out · #025170 · text “that learn / (CC / how to use this” · [crop](shots/shot_006_el_03.jpg)
4. 7.07–7.94s · middle right (x 40%–100%, y 60%–68%) · disappears, moves rightward, ease-in-out · #17293a · text “(CC / Media of / Media-ht” · [crop](shots/shot_006_el_04.jpg)

</details>

<details class="ref"><summary>Motion #8 9.7–10.2s · 0 events</summary>

- No element motion measured (still picture or only slight changes)

</details>

<details class="ref"><summary>Motion #9 10.2–10.8s · 7 events</summary>

![#9 10.2–10.8s](shots/shot_009_strip.jpg)

- Ground #07090b; other main colours #1c1d1e #272727 #564842 #7d736e; drawn layer #977359 #564b47 #8196a4
Element crops (numbers match the motion list below; L = the continuously moving layer mid-shot and at the end, S = elements that never move), full-size files in `shots/`:

![#9 10.2–10.8s](shots/shot_009_elements.jpg)

- S1. never moves: shape / text block · x 4%–23%, y 2%–5% · #8d8f8f · text “@rewind02” · [crop](shots/shot_009_st_01.jpg)
- S2. never moves: shape / text block · x 34%–66%, y 53%–56% · #f9f6f9 · text “is GPT-6 Astra” · [crop](shots/shot_009_st_02.jpg)
- S3. never moves: vertical line · x 0%–3%, y 56%–79% · #756d67 · [crop](shots/shot_009_st_03.jpg)
- S4. never moves: shape / text block · x 6%–33%, y 56%–80% · #8b7a6d · [crop](shots/shot_009_st_04.jpg)
- S5. never moves: shape / text block · x 74%–85%, y 58%–65% · #212c44 · [crop](shots/shot_009_st_05.jpg)
- S6. never moves: shape / text block · x 88%–100%, y 59%–66% · #504e57 · [crop](shots/shot_009_st_06.jpg)
- S7. never moves: shape / text block · x 60%–65%, y 65%–71% · #fcfad7 · [crop](shots/shot_009_st_07.jpg)
- S8. never moves: shape / text block · x 0%–16%, y 83%–88% · #0d2644 · [crop](shots/shot_009_st_08.jpg)
- [crop L1](shots/shot_009_ly_01.jpg) [crop L2](shots/shot_009_ly_02.jpg) · Continuous layer: 6% of the frame moves through the whole shot (x 2%–100%, y 16%–96%), e.g. drifting gradients, particle flow, breathing glow
1. 10.29–10.35s · top (x 0%–100%, y 0%–10%) · disappears, instant · #6e747c · text “@rewind02” · [crop](shots/shot_009_el_01.jpg)
2. 10.29–10.69s · top (x 0%–100%, y 12%–50%) · changes, moves leftward, ease-out · #262626 · text “01:00:11:00 / HTLEOT” · [crop](shots/shot_009_el_02.jpg)
3. 10.29–10.75s · bottom (x 29%–62%, y 59%–80%) · changes, moves rightward, linear · #6d4c33 · [crop](shots/shot_009_el_03.jpg)
4. 10.29–10.75s · bottom right (x 67%–100%, y 61%–84%) · changes, moves downward, ease-in-out · #3e332e · [crop](shots/shot_009_el_04.jpg)
5. 10.29–10.75s · bottom left (x 16%–47%, y 81%–97%) · changes, ease-in-out · #6f4a2e · [crop](shots/shot_009_el_05.jpg)
6. 10.29–10.55s · bottom right (x 84%–100%, y 94%–100%) · disappears, unfolds downward (draw-on / grow / wipe), linear · #282838 · [crop](shots/shot_009_el_06.jpg)
7. 10.35–10.69s · bottom right (x 67%–73%, y 64%–71%) · disappears, moves downward, ease-out · #814d35 · [crop](shots/shot_009_el_07.jpg)

</details>

<details class="ref"><summary>Motion #10 10.8–11.8s · 5 events</summary>

![#10 10.8–11.8s](shots/shot_010_strip.jpg)

- Ground #0d0c10; other main colours #212224 #3d3c3b #655246 #817772; drawn layer #a6724a #52453f #5a7791 #bec0bc
Element crops (numbers match the motion list below; L = the continuously moving layer mid-shot and at the end, S = elements that never move), full-size files in `shots/`:

![#10 10.8–11.8s](shots/shot_010_elements.jpg)

- S1. never moves: shape / text block · x 4%–23%, y 2%–5% · #8d8d90 · text “@rewind02” · [crop](shots/shot_010_st_01.jpg)
- S2. never moves: shape / text block · x 34%–66%, y 53%–56% · #f9f6f9 · text “is GPT-6 Astra” · [crop](shots/shot_010_st_02.jpg)
- S3. never moves: vertical line · x 0%–2%, y 56%–79% · #756e68 · [crop](shots/shot_010_st_03.jpg)
- S4. never moves: shape / text block · x 6%–34%, y 56%–79% · #8b7a6d · [crop](shots/shot_010_st_04.jpg)
- S5. never moves: shape / text block · x 73%–85%, y 58%–65% · #222d46 · [crop](shots/shot_010_st_05.jpg)
- S6. never moves: shape / text block · x 88%–100%, y 59%–66% · #514f59 · [crop](shots/shot_010_st_06.jpg)
- S7. never moves: shape / text block · x 60%–64%, y 66%–73% · #503e10 · [crop](shots/shot_010_st_07.jpg)
- S8. never moves: shape / text block · x 0%–16%, y 83%–88% · #0d2744 · [crop](shots/shot_010_st_08.jpg)
- [crop L1](shots/shot_010_ly_01.jpg) [crop L2](shots/shot_010_ly_02.jpg) · Continuous layer: 3% of the frame moves through the whole shot (x 4%–98%, y 6%–92%), e.g. drifting gradients, particle flow, breathing glow
1. 10.91–11.71s · top (x 16%–100%, y 0%–11%) · disappears, moves rightward, ease-in-out · #69757f · text “@rewind02 / God's green earth. / ts a gift that we so often overlo” · [crop](shots/shot_010_el_01.jpg)
2. 10.91–11.58s · top (x 53%–71%, y 12%–29%) · changes, moves downward, ease-in-out · #292929 · [crop](shots/shot_010_el_02.jpg)
3. 11.04–11.58s · top right (x 82%–100%, y 21%–29%) · changes, ease-in-out · #262626 · [crop](shots/shot_010_el_03.jpg)
4. 11.38–11.71s · bottom (x 31%–60%, y 59%–76%) · changes, moves leftward, linear · #5e442f · [crop](shots/shot_010_el_04.jpg)
5. 11.64–11.71s · bottom right (x 82%–100%, y 68%–86%) · changes, instant · #544130 · [crop](shots/shot_010_el_05.jpg)

</details>

<details class="ref"><summary>Motion #11 11.8–13.1s · 0 events</summary>

- No element motion measured (still picture or only slight changes)

</details>

<details class="ref"><summary>Motion #12 13.1–13.6s · 0 events</summary>

- No element motion measured (still picture or only slight changes)

</details>

<details class="ref"><summary>Motion #13 13.6–13.8s · 1 events</summary>

![#13 13.6–13.8s](shots/shot_013_strip.jpg)

- Ground #0e0d12; other main colours #000002 #222022 #393232 #80746c; drawn layer #81766f #4c413e #a97045 #d0dbdb
Element crops (numbers match the motion list below; L = the continuously moving layer mid-shot and at the end, S = elements that never move), full-size files in `shots/`:

![#13 13.6–13.8s](shots/shot_013_elements.jpg)

- S1. never moves: horizontal line · x 0%–100%, y 37%–38% · #2e2e2e · [crop](shots/shot_013_st_01.jpg)
- S2. never moves: shape / text block · x 32%–68%, y 53%–56% · #f3f0f4 · text “DaVinci Resolve” · [crop](shots/shot_013_st_02.jpg)
- S3. never moves: shape / text block · x 6%–34%, y 56%–80% · #8b7a6d · [crop](shots/shot_013_st_03.jpg)
- S4. never moves: shape / text block · x 71%–85%, y 58%–66% · #22304b · [crop](shots/shot_013_st_04.jpg)
- S5. never moves: shape / text block · x 88%–100%, y 59%–66% · #504d58 · [crop](shots/shot_013_st_05.jpg)
- S6. never moves: shape / text block · x 82%–100%, y 67%–83% · #66605b · [crop](shots/shot_013_st_06.jpg)
- S7. never moves: shape / text block · x 86%–100%, y 78%–88% · #565d74 · [crop](shots/shot_013_st_07.jpg)
- S8. never moves: shape / text block · x 0%–18%, y 83%–88% · #0d2343 · [crop](shots/shot_013_st_08.jpg)
- [crop L1](shots/shot_013_ly_01.jpg) [crop L2](shots/shot_013_ly_02.jpg) · Continuous layer: 5% of the frame moves through the whole shot (x 0%–100%, y 0%–99%), e.g. drifting gradients, particle flow, breathing glow
1. 13.62–13.76s · middle (x 38%–67%, y 56%–67%) · changes, moves downward, instant · #201c1a · [crop](shots/shot_013_el_01.jpg)

</details>

<details class="ref"><summary>Motion #14 13.8–14.1s · 0 events</summary>

- No element motion measured (still picture or only slight changes)

</details>

<details class="ref"><summary>Motion #15 14.1–14.6s · 4 events</summary>

![#15 14.1–14.6s](shots/shot_015_strip.jpg)

- Ground #0e0d12; other main colours #000002 #222022 #3c3232 #5f4d45; drawn layer #8f796a #434043 #83583a
Element crops (numbers match the motion list below; L = the continuously moving layer mid-shot and at the end, S = elements that never move), full-size files in `shots/`:

![#15 14.1–14.6s](shots/shot_015_elements.jpg)

- S1. never moves: shape / text block · x 4%–23%, y 2%–5% · #868786 · text “@rewind02” · [crop](shots/shot_015_st_01.jpg)
- S2. never moves: horizontal line · x 40%–100%, y 45%–48% · #2d2d2d · [crop](shots/shot_015_st_02.jpg)
- S3. never moves: vertical line · x 0%–3%, y 56%–79% · #716c66 · [crop](shots/shot_015_st_03.jpg)
- S4. never moves: shape / text block · x 6%–34%, y 56%–80% · #8b7a6d · [crop](shots/shot_015_st_04.jpg)
- S5. never moves: shape / text block · x 71%–85%, y 58%–66% · #22304a · [crop](shots/shot_015_st_05.jpg)
- S6. never moves: shape / text block · x 88%–100%, y 59%–66% · #504d57 · [crop](shots/shot_015_st_06.jpg)
- S7. never moves: shape / text block · x 82%–100%, y 67%–79% · #917c59 · [crop](shots/shot_015_st_07.jpg)
- S8. never moves: shape / text block · x 0%–17%, y 83%–88% · #0d2342 · [crop](shots/shot_015_st_08.jpg)
- [crop L1](shots/shot_015_ly_01.jpg) [crop L2](shots/shot_015_ly_02.jpg) · Continuous layer: 4% of the frame moves through the whole shot (x 2%–100%, y 0%–95%), e.g. drifting gradients, particle flow, breathing glow
1. 14.16–14.50s · middle (x 31%–69%, y 52%–76%) · changes, moves downward, ease-in-out · #49382d · text “using an MCP.” · [crop](shots/shot_015_el_01.jpg)
2. 14.16–14.50s · bottom right (x 80%–100%, y 78%–100%) · changes, moves leftward, ease-out · #261a1b · [crop](shots/shot_015_el_02.jpg)
3. 14.16–14.50s · bottom (x 24%–51%, y 81%–100%) · changes, moves upward, linear · #6c492e · [crop](shots/shot_015_el_03.jpg)
4. 14.30–14.36s · bottom right (x 56%–84%, y 91%–100%) · changes, instant · #0b090d · [crop](shots/shot_015_el_04.jpg)

</details>

<details class="ref"><summary>Motion #16 14.6–14.8s · 0 events</summary>

- No element motion measured (still picture or only slight changes)

</details>

<details class="ref"><summary>Motion #17 14.8–15.3s · 1 events</summary>

![#17 14.8–15.3s](shots/shot_017_strip.jpg)

- Ground #0b0b0f; other main colours #000002 #1d1c1e #2c292a #524743; drawn layer #81756e #4a403e #ac7348 #d2dbd8
Element crops (numbers match the motion list below; L = the continuously moving layer mid-shot and at the end, S = elements that never move), full-size files in `shots/`:

![#17 14.8–15.3s](shots/shot_017_elements.jpg)

- S1. never moves: horizontal line · x 0%–100%, y 37%–38% · #2d2d2d · [crop](shots/shot_017_st_01.jpg)
- S2. never moves: horizontal line · x 40%–89%, y 46%–49% · #2d2d2d · text “01:00:16:00 / 01:00:24:00” · [crop](shots/shot_017_st_02.jpg)
- S3. never moves: shape / text block · x 34%–66%, y 53%–56% · #f1eef2 · text “using an MCP.” · [crop](shots/shot_017_st_03.jpg)
- S4. never moves: shape / text block · x 6%–34%, y 56%–80% · #8b7a6d · [crop](shots/shot_017_st_04.jpg)
- S5. never moves: shape / text block · x 71%–85%, y 58%–67% · #22304a · [crop](shots/shot_017_st_05.jpg)
- S6. never moves: shape / text block · x 88%–100%, y 59%–66% · #504d58 · [crop](shots/shot_017_st_06.jpg)
- S7. never moves: shape / text block · x 82%–100%, y 67%–83% · #665d5a · [crop](shots/shot_017_st_07.jpg)
- S8. never moves: shape / text block · x 84%–100%, y 78%–91% · #565970 · [crop](shots/shot_017_st_08.jpg)
- Continuous layer: 2% of the frame moves through the whole shot (x 20%–100%, y 1%–96%), e.g. drifting gradients, particle flow, breathing glow
1. 14.91–15.18s · bottom (x 36%–62%, y 62%–84%) · changes, ease-in-out · #624535 · [crop](shots/shot_017_el_01.jpg)

</details>

<details class="ref"><summary>Motion #19 16.0–18.9s · 0 events</summary>

- No element motion measured (still picture or only slight changes)

</details>

<details class="ref"><summary>Motion #21 19.4–21.2s · 0 events</summary>

- No element motion measured (still picture or only slight changes)

</details>

<details class="ref"><summary>Motion #23 21.6–21.7s · 0 events</summary>

- No element motion measured (still picture or only slight changes)

</details>

<details class="ref"><summary>Motion #25 22.5–24.2s · 0 events</summary>

- No element motion measured (still picture or only slight changes)

</details>

<details class="ref"><summary>Motion #26 24.2–26.3s · 0 events</summary>

- No element motion measured (still picture or only slight changes)

</details>

<details class="ref"><summary>Motion #27 26.3–27.7s · 0 events</summary>

- No element motion measured (still picture or only slight changes)

</details>

<details class="ref"><summary>Motion #30 32.1–35.9s · 0 events</summary>

- No element motion measured (still picture or only slight changes)

</details>

<details class="ref"><summary>Motion #32 37.8–38.5s · 0 events</summary>

- No element motion measured (still picture or only slight changes)

</details>

<details class="ref"><summary>Motion #33 38.5–39.2s · 0 events</summary>

![#33 38.5–39.2s](shots/shot_033_strip.jpg)

- Ground #000002; other main colours #0d0c10 #251f22 #806c5f #4e4038; drawn layer #f8f8f8 #877c74 #61483e #af7549
Element crops (numbers match the motion list below; L = the continuously moving layer mid-shot and at the end, S = elements that never move), full-size files in `shots/`:

![#33 38.5–39.2s](shots/shot_033_elements.jpg)

- S1. never moves: shape / text block · x 0%–100%, y 51%–100% · #0b090b · text “self editing” · [crop](shots/shot_033_st_01.jpg)
- S2. never moves: shape / text block · x 33%–36%, y 89%–91% · #c38f5b · [crop](shots/shot_033_st_02.jpg)
- S3. never moves: shape / text block · x 31%–33%, y 94%–96% · #7c5431 · [crop](shots/shot_033_st_03.jpg)
- [crop L1](shots/shot_033_ly_01.jpg) [crop L2](shots/shot_033_ly_02.jpg) · Continuous layer: 5% of the frame moves through the whole shot (x 4%–100%, y 18%–99%), e.g. drifting gradients, particle flow, breathing glow

</details>

<details class="ref"><summary>Motion #34 39.2–39.3s · 0 events</summary>

- No element motion measured (still picture or only slight changes)

</details>

<details class="ref"><summary>Motion #35 39.3–40.0s (flash cut: the picture opens bright and settles in 0.1s) · 4 events</summary>

![#35 39.3–40.0s (flash cut: the picture opens bright and settles in 0.1s)](shots/shot_035_strip.jpg)

- Ground #000204; other main colours #110f12 #2c2225 #7f6c61 #54443e; drawn layer #f7f6f6 #867e76 #5b4841 #ac7248
Element crops (numbers match the motion list below; L = the continuously moving layer mid-shot and at the end, S = elements that never move), full-size files in `shots/`:

![#35 39.3–40.0s (flash cut: the picture opens bright and settles in 0.1s)](shots/shot_035_elements.jpg)

- S1. never moves: shape / text block · x 69%–100%, y 51%–57% · #1e1b29 · [crop](shots/shot_035_st_01.jpg)
- S2. never moves: shape / text block · x 0%–34%, y 56%–88% · #89776b · [crop](shots/shot_035_st_02.jpg)
- S3. never moves: shape / text block · x 42%–49%, y 57%–62% · #192326 · [crop](shots/shot_035_st_03.jpg)
- S4. never moves: shape / text block · x 68%–86%, y 58%–71% · #222e46 · [crop](shots/shot_035_st_04.jpg)
- S5. never moves: shape / text block · x 87%–100%, y 58%–66% · #504f58 · [crop](shots/shot_035_st_05.jpg)
- S6. never moves: shape / text block · x 98%–100%, y 68%–73% · #f2e9e0 · [crop](shots/shot_035_st_06.jpg)
- S7. never moves: shape / text block · x 98%–100%, y 75%–78% · #493b30 · [crop](shots/shot_035_st_07.jpg)
- [crop L1](shots/shot_035_ly_01.jpg) [crop L2](shots/shot_035_ly_02.jpg) · Continuous layer: 3% of the frame moves through the whole shot (x 7%–100%, y 21%–96%), e.g. drifting gradients, particle flow, breathing glow
1. 39.40–39.93s · bottom right (x 67%–100%, y 62%–85%) · changes, unfolds rightward (draw-on / grow / wipe), ease-in-out · #121011 · [crop](shots/shot_035_el_01.jpg)
2. 39.60–39.66s · middle (x 31%–69%, y 52%–56%) · changes, instant · #878488 · text “alien technology” · [crop](shots/shot_035_el_02.jpg)
3. 39.66–40.00s · bottom right (x 62%–98%, y 79%–100%) · changes, unfolds downward (draw-on / grow / wipe), ease-in · #412d25 · [crop](shots/shot_035_el_03.jpg)
4. 39.80–40.00s · top (x 0%–100%, y 14%–51%) · changes, moves rightward, linear · #312929 · text “x:737 y:418 / x1155y419 / 207” · [crop](shots/shot_035_el_04.jpg)

</details>

<details class="ref"><summary>Motion #36 40.0–40.8s · 0 events</summary>

- No element motion measured (still picture or only slight changes)

</details>

<details class="ref"><summary>Motion #38 42.9–44.4s · 0 events</summary>

- No element motion measured (still picture or only slight changes)

</details>

<details class="ref"><summary>Motion #39 44.4–45.4s · 0 events</summary>

- No element motion measured (still picture or only slight changes)

</details>

<details class="ref"><summary>Motion #53 63.3–65.0s · 0 events</summary>

- No element motion measured (still picture or only slight changes)

</details>

<details class="ref"><summary>Motion #60 75.8–78.2s · 3 events</summary>

![#60 75.8–78.2s](shots/shot_060_strip.jpg)

- Ground #000002; other main colours #0e0c0f #211e20 #3a3333 #5e4f47; drawn layer #847972 #4f433e #a97046 #e1e4e1
Element crops (numbers match the motion list below; L = the continuously moving layer mid-shot and at the end, S = elements that never move), full-size files in `shots/`:

![#60 75.8–78.2s](shots/shot_060_elements.jpg)

- S1. never moves: shape / text block · x 4%–18%, y 2%–5% · #888888 · text “@flaceju / abibepta” · [crop](shots/shot_060_st_01.jpg)
- S2. never moves: shape / text block · x 76%–100%, y 51%–57% · #1a1a29 · [crop](shots/shot_060_st_02.jpg)
- S3. never moves: shape / text block · x 0%–34%, y 55%–88% · #867569 · [crop](shots/shot_060_st_03.jpg)
- S4. never moves: shape / text block · x 69%–100%, y 57%–67% · #3f3b49 · [crop](shots/shot_060_st_04.jpg)
- S5. never moves: shape / text block · x 47%–57%, y 59%–64% · #1c1818 · [crop](shots/shot_060_st_05.jpg)
- S6. never moves: shape / text block · x 92%–100%, y 67%–78% · #8d7954 · [crop](shots/shot_060_st_06.jpg)
- S7. never moves: shape / text block · x 87%–91%, y 69%–72% · #38372d · [crop](shots/shot_060_st_07.jpg)
- S8. never moves: shape / text block · x 96%–100%, y 80%–85% · #22415b · [crop](shots/shot_060_st_08.jpg)
- [crop L1](shots/shot_060_ly_01.jpg) [crop L2](shots/shot_060_ly_02.jpg) · Continuous layer: 18% of the frame moves through the whole shot (x 0%–100%, y 0%–100%), e.g. drifting gradients, particle flow, breathing glow
1. 77.36–78.09s · top (x 13%–91%, y 0%–26%) · disappears, moves leftward, ease-in · #414141 · text “@flaceju / // starship.starbase / 01 // Built and launc” · [crop](shots/shot_060_el_01.jpg)
2. 77.36–77.83s · bottom right (x 56%–91%, y 65%–100%) · changes, moves downward, linear · #161112 · [crop](shots/shot_060_el_02.jpg)
3. 78.03–78.09s · middle left (x 4%–31%, y 42%–48%) · disappears, instant · #9d9d9d · text “RSHIP / SHIP / KSHIP” · [crop](shots/shot_060_el_03.jpg)

</details>

<details class="ref"><summary>Motion #61 78.2–79.1s · 0 events</summary>

- No element motion measured (still picture or only slight changes)

</details>

<details class="ref"><summary>Motion #62 79.1–79.5s · 0 events</summary>

- No element motion measured (still picture or only slight changes)

</details>

<details class="ref"><summary>Motion #63 79.5–80.5s · 0 events</summary>

- No element motion measured (still picture or only slight changes)

</details>

### Film / TV source

- These shots are cut from existing films or series: find the same clips in the source and cut them; rights belong to the studio and commercial use needs a licence. Without the source, shoot them yourself with the same shot size, camera setup and lighting, or approximate them with AI

- 3.2–4.2s 1 shot
- 68.7–70.5s 1 shot

### Acting and emotion

In a prompt, describe the visible expression and movement rather than words like “happy” or “sad”, and keep it smaller rather than bigger (strong emotion words tend to give mask faces and forced smiles); get the expression right in the first frame; for shots with lines, make the voice with its delivery first and let the picture act to it. For generated shots the Face and Movement below are already in the generation-unit prompts.

<details class="ref"><summary>all 13 shots</summary>

| Shot | Who | Emotion (strength) | Face | Movement / change | Delivery | How to get it |
|---|---|---|---|---|---|---|
| #5 | Kane Kallaway | excited, conversatio | raised eyebrows, wide smile, eyes squeeze shut on emphasis | hands gesture in front of chest | — | actor plays it |
| #7 | Kane Kallaway | excited, conversatio | raised eyebrows, wide smile, eyes squeeze shut on emphasis | hands gesture in front of chest | — | actor plays it |
| #18 | Kane Kallaway | excited, conversatio | raised eyebrows, wide smile, eyes squeeze shut on emphasis | hands gesture in front of chest | — | actor plays it |
| #20 | Kane Kallaway | excited, conversatio | raised eyebrows, wide smile, eyes squeeze shut on emphasis | hands gesture in front of chest | — | actor plays it |
| #28 | Kane Kallaway | excited, conversatio | raised eyebrows, wide smile, eyes squeeze shut on emphasis | hands gesture in front of chest | — | actor plays it |
| #31 | Kane Kallaway | excited, conversatio | raised eyebrows, wide smile, eyes squeeze shut on emphasis | hands gesture in front of chest | — | actor plays it |
| #37 | Kane Kallaway | excited, conversatio | raised eyebrows, wide smile, eyes squeeze shut on emphasis | hands gesture in front of chest | — | actor plays it |
| #42 | Kane Kallaway | excited, conversatio | raised eyebrows, wide smile, eyes squeeze shut on emphasis | hands gesture in front of chest | — | actor plays it |
| #43 | Kane Kallaway | excited, conversatio | raised eyebrows, wide smile, eyes squeeze shut on emphasis | hands gesture in front of chest | — | actor plays it |
| #49 | Kane Kallaway | excited, conversatio | raised eyebrows, wide smile, eyes squeeze shut on emphasis | hands gesture in front of chest | — | actor plays it |
| #52 | Kane Kallaway | excited, conversatio | raised eyebrows, wide smile, eyes squeeze shut on emphasis | hands gesture in front of chest | — | actor plays it |
| #56 | Kane Kallaway | excited, conversatio | raised eyebrows, wide smile, eyes squeeze shut on emphasis | hands gesture in front of chest | — | actor plays it |
| #58 | Kane Kallaway | excited, conversatio | raised eyebrows, wide smile, eyes squeeze shut on emphasis | hands gesture in front of chest | — | actor plays it |

</details>

- **actor plays it**: Filmed: hand the face, movement and delivery to the actor as direction, and rehearse the pauses and tone against the original once

### Edit

- Cut in the order and lengths of the shot list
- Approach: Split screen (top b-roll, bottom Kane) cut every 1 to 2 s with jump cuts, push-ins and full-frame talking-head punch-ins on emphasis words; one-word-at-a-time captions; pop/whoosh sfx on text.
- Rhythm: 46.2 cuts per minute, 1.32s average live-action shot; 2 camera set-up(s) / location(s); 0 jump cut(s) and 0 punch-in(s) within the same set-up; inserts (screenshots / screen recordings / cards / stock) take 77%; transitions cut×48, flash cut×1, jump cut×13

**Transitions**

| Time | Into shot | Transition |
|---|---|---|
| 39.3–39.5s | #35 | flash cut, 0.1s |

## Appendix

### Shot by shot

Each shot has two parts: what is visible on screen, and how the tools infer it was made (with the basis); remake prompts last. Folded by default.

<details class="ref"><summary>#1 00:00.000–00:01.627 · 3D render + code / editor overlays (subtitles, title)</summary>

![shot_001](shots/shot_001.jpg)

**Visible on screen** (check against the frames)
- Picture: Top half: screen recording of a ChatGPT/Codex prompt box typing "take the sequence C1082-001, on pro project file, and trim" over a blue-red gradient; red headline bar. Bottom half: Kane on camera, hands moving, small white word caption "ChatGPT".
- Framing / light: medium close-up; centred; camera push-in; key light frontal (from the camera side; both sides of the subject about equally bright); soft light (almost no lit / shadow edge); cool tone
- Text on objects in the scene (not subtitles): pro project file, and tri, pro project file, and trim., NC, automatically, @higgsfield_ai
- Text track (subtitle/middle): CHATGPT / NOW EDIT VI / CHATGPT CAN / NOW EDIT VIDEC
- Text track (subtitle/middle): ChatGPT / can now / edit
- [AI assistant review] Real UI chrome, cursor or page layout visible; flat panels, text rendering of an actual application.

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: 3D render 51%, AI-generated video 16%, live action 13% (fused_agent)
- Material: rendered by the creator
- Basis (tool measurements, not necessarily visible to the eye):
  - Rendered texture: 44% flat colour blocks, 95% of pixels use only 110 colours, 38% axis-aligned edges
  - Platform transcode (Douyin/TikTok) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: 3D render: a video model gives an approximation (see the generation units); for precise multiple angles, model in 3D and render in Blender

</details>

<details class="ref"><summary>#2 00:01.627–00:02.503 · live action + code / editor overlays (subtitles, title, static graphics); brings in real material (live footage)</summary>

![shot_002](shots/shot_002.jpg)

**Visible on screen** (check against the frames)
- Picture: Top half: stock-style photo/video of a laptop running video-editing software on a desk with a large monitor behind; credit tag @higgsfield_ai; headline bar. Bottom: Kane.
- Camera / lighting: medium close-up; moving camera (gimbal / handheld pan); night / low-light ambient, no dedicated fill; key light frame left, three-quarter front; lighting ratio about 1.4:1 (0.5 stops); soft light (wide lit-to-shadow ramp)
- Text on objects in the scene (not subtitles): with GPT-6 Astra.
- Text track (subtitle/middle): CHATGPT CAN / NOW EDIT VIDEOS
- Text track (subtitle/middle): your videos
- Text track (title/top): @higgsfield
- [AI assistant review] Natural lighting, real objects, camera-like blur; stock-style footage.

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: live action 51%, AI-generated video 16%, film / TV footage 12% (fused_agent)
- ⚠️ To confirm: Live action or AI, to confirm: the platform transcode erased the noise cues; this shot carries no 24fps-source duplicate frames, but the file is not native 30fps throughout, needs an image reader
- Material: the user's real material: live footage
- Basis (tool measurements, not necessarily visible to the eye):
  - Low-light shot: 49% of the frame is near-black but grainy (not a solid fill), flat blocks cover only 6% of the lit part, and there is a face: the flat blocks / small palette come from crushed shadows, not counted as rendered texture
  - Photographic texture: noise σ=0.17, 190 colours, 21% flat blocks
  - Platform transcode (Douyin/TikTok) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: Source is live action: reshoot per the shooting plan (shot size / camera setup / lighting); run rea-video plan --mode ai to remake with AI instead; real material the user must supply: live footage (whole frame)

</details>

<details class="ref"><summary>#3 00:02.503–00:03.212 · 3D render</summary>

![shot_003](shots/shot_003.jpg)

**Visible on screen** (check against the frames)
- Picture: Top half: dark shot of a silhouetted head with a yellow ball hanging on a drawn line, slow drift (looks like an AI or CG clip); headline bar fading out. Bottom: Kane.
- Framing / light: medium close-up; centred; key light frontal (from the camera side; both sides of the subject about equally bright); soft light (wide lit-to-shadow ramp); neutral tone
- Text on objects in the scene (not subtitles): S, with GPT-6 Astra., INTRODUCINGGPT-6
- [AI assistant review] Looks like generated or heavily stylised cinematic imagery (credit tags point to AI creators); uncertain.

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: 3D render 56%, code / template render 20%, AI-generated video 9% (fused_agent)
- ⚠️ Disputed: Tools say 3D render, the image review says AI-generated video; on the AI / live-action axis the fusion follows the tools (eval-calibrated): check the frames to see whether the review's evidence is really visible
- Material: rendered by the creator
- Basis (tool measurements, not necessarily visible to the eye):
  - Rendered texture: 39% flat colour blocks, 95% of pixels use only 74 colours, 39% axis-aligned edges
  - Platform transcode (Douyin/TikTok) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: 3D render: a video model gives an approximation (see the generation units); for precise multiple angles, model in 3D and render in Blender

</details>

<details class="ref"><summary>#4 00:03.212–00:04.171 · film / TV footage + code / editor overlays (text labels, title, static graphics); brings in real material (clip from a film / series)</summary>

![shot_004](shots/shot_004.jpg)

**Visible on screen** (check against the frames)
- Picture: Top half: OpenAI "INTRODUCING GPT-6 ASTRA" launch-video title animation over a film-set background (the letters wipe in). Bottom: Kane. This is the first on-screen product name.
- Framing / light: medium close-up; centred; key light frame left, three-quarter front; soft light (wide lit-to-shadow ramp); neutral tone
- Text track (text/middle): ASTRA
- Text track (text/middle): with GPT-6 Astra.
- Text track (text/middle): And if you make
- Text track (title/top): INTRODUCING GPT-6
- [AI assistant review] Branded launch-video title animation composited on stock set footage.

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: film / TV footage 37%, live action 19%, code / template render 14% (fused_agent)
- ⚠️ To confirm: film / TV footage rests on a single image reader (the tools cannot measure this class): film / TV footage is easily confused with AI dramas and self-shot footage, take another look
- Material: film / TV source (rights belong to the studio): clip from a film / series
- Basis (tool measurements, not necessarily visible to the eye):
  - Low-light shot: 43% of the frame is near-black but grainy (not a solid fill), flat blocks cover only 7% of the lit part, and there is a face: the flat blocks / small palette come from crushed shadows, not counted as rendered texture
  - Photographic texture: noise σ=0.23, 155 colours, 16% flat blocks
  - Platform transcode (Douyin/TikTok) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: Film / TV footage: the picture is cut from an existing film, series or short drama; a remake has to find the same clip in the source and cut it (rights belong to the studio, commercial use needs a licence); without the source, shoot it yourself with the same shot size, camera setup and lighting, or approximate it with AI; real material the user must supply: clip from a film / series (whole frame)

</details>

<details class="ref"><summary>#5 00:04.171–00:06.340 · live action + code / editor overlays (subtitles); brings in real material (live footage)</summary>

![shot_005](shots/shot_005.jpg)

**Visible on screen** (check against the frames)
- Picture: Full-frame Kane on camera, home studio, black cap and hoodie, big word-by-word caption in the middle of the frame (white sans, italic serif for "massive").
- Acting: excited, conversatio · raised eyebrows, wide smile, eyes squeeze shut on emphasis
- Camera / lighting: close-up; moving camera (gimbal / handheld pan); low key (subject lit on its own, background held black); key light frontal (from the camera side; both sides of the subject about equally bright); lighting ratio about 1.1:1 (0.2 stops); soft light (almost no lit / shadow edge)
- Text track (subtitle/middle): video content / of any kind,
- [AI assistant review] Real camera: skin texture, hand motion blur, sensor noise, depth of field on home-studio background.

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: live action 73%, AI-generated video 10%, AI avatar (talking head) 8% (fused_agent)
- Material: the user's real material: live footage
- Basis (tool measurements, not necessarily visible to the eye):
  - Low-light shot: 62% of the frame is near-black but grainy (not a solid fill), flat blocks cover only 1% of the lit part, and there is a face: the flat blocks / small palette come from crushed shadows, not counted as rendered texture
  - Photographic texture: noise σ=0.09, 73 colours, 38% flat blocks
  - Platform transcode (Douyin/TikTok) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: Source is live action: reshoot per the shooting plan (shot size / camera setup / lighting); run rea-video plan --mode ai to remake with AI instead; real material the user must supply: live footage (whole frame)

</details>

<details class="ref"><summary>#6 00:06.340–00:08.300 · screen recording / screenshot; brings in real material (UI screenshot)</summary>

![shot_006](shots/shot_006.jpg)

**Visible on screen** (check against the frames)
- Picture: Full-frame screen recording of a Codex chat panel (blue message bubble reads "What you're watching is GPT-6 Astra in Codex ... controlling DaVinci Resolve using an MCP") on an orange-pink wallpaper, small round Kane face overlay top-left.
- Text track (text in the picture/bottom): Medlos / Oggetto / Meaua / Midie
- Text track (text in the picture/bottom): TIMECI / 00:00 / C1082-001.MP4 [V]
- Text track (text in the picture/middle): Export / ties / Effect Controls / Bin:TEMPLATE
- Text track (text in the picture/middle): Bin: TEMP / ptions / Graphics / C1082-001
- [AI assistant review] Real UI chrome, cursor or page layout visible; flat panels, text rendering of an actual application.

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: screen recording / screenshot 49%, code / template render 16%, 3D render 11% (fused_agent)
- Material: the user's real material: UI screenshot
- Basis (tool measurements, not necessarily visible to the eye):
  - Rendered texture: 53% flat colour blocks, 95% of pixels use only 63 colours, 42% axis-aligned edges
  - Platform transcode (Douyin/TikTok) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: Screen recording / screenshot: rebuild from a real screen recording or web screenshot; real material the user must supply: UI screenshot (whole frame)

</details>

<details class="ref"><summary>#7 00:08.300–00:09.676 · live action + code / editor overlays (subtitles, text labels, title); brings in real material (live footage)</summary>

![shot_007](shots/shot_007.jpg)

**Visible on screen** (check against the frames)
- Picture: Full-frame Kane on camera, home studio, black cap and hoodie, big word-by-word caption in the middle of the frame (white sans, italic serif for "massive").
- Acting: excited, conversatio · raised eyebrows, wide smile, eyes squeeze shut on emphasis
- Camera / lighting: close-up; handheld; coloured ambient light (RGB lights / neon); key light frame left, three-quarter front; lighting ratio about 1.6:1 (0.7 stops); soft light (wide lit-to-shadow ramp)
- Text track (subtitle/middle): massive / advantage
- Text track (text/middle): 01:00:06:00
- Text track (text/middle): What
- Text track (title/top): Actual Reso / @rewind02 / ASTRA | Gods Green Earth | Full Music v7 / Maste
- [AI assistant review] Real camera: skin texture, hand motion blur, sensor noise, depth of field on home-studio background.

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: live action 73%, AI-generated video 10%, AI avatar (talking head) 8% (fused_agent)
- Material: the user's real material: live footage
- Basis (tool measurements, not necessarily visible to the eye):
  - Low-light shot: 57% of the frame is near-black but grainy (not a solid fill), flat blocks cover only 4% of the lit part, and there is a face: the flat blocks / small palette come from crushed shadows, not counted as rendered texture
  - Photographic texture: noise σ=0.10, 78 colours, 36% flat blocks
  - Platform transcode (Douyin/TikTok) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: Source is live action: reshoot per the shooting plan (shot size / camera setup / lighting); run rea-video plan --mode ai to remake with AI instead; real material the user must supply: live footage (whole frame)

</details>

<details class="ref"><summary>#8 00:09.676–00:10.219 · screen recording / screenshot; brings in real material (UI screenshot)</summary>

![shot_008](shots/shot_008.jpg)

**Visible on screen** (check against the frames)
- Picture: Top half: screen recording of DaVinci Resolve / Premiere timeline with the agent cutting; viewer flickers between clip and black. Bottom: Kane.
- Text track (text in the picture/middle): 2POEM / _CIFp
- Text track (text in the picture/middle): is GPT-6 Astra
- Text track (text in the picture/top): @rewind02
- Text track (text in the picture/top): 01:00:00:12
- [AI assistant review] Real UI chrome, cursor or page layout visible; flat panels, text rendering of an actual application.

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: screen recording / screenshot 35%, AI-generated video 13%, code / template render 12% (fused_agent)
- Material: the user's real material: UI screenshot
- Basis (tool measurements, not necessarily visible to the eye):
  - Low-light shot: 40% of the frame is near-black but grainy (not a solid fill), flat blocks cover only 18% of the lit part, and there is a face: the flat blocks / small palette come from crushed shadows, not counted as rendered texture
  - Platform transcode (Douyin/TikTok) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: Screen recording / screenshot: rebuild from a real screen recording or web screenshot; real material the user must supply: UI screenshot (whole frame)

</details>

<details class="ref"><summary>#9 00:10.219–00:10.844 · screen recording / screenshot; brings in real material (UI screenshot)</summary>

![shot_009](shots/shot_009.jpg)

**Visible on screen** (check against the frames)
- Picture: Top half: screen recording of DaVinci Resolve / Premiere timeline with the agent cutting; viewer flickers between clip and black. Bottom: Kane.
- Text track (text in the picture/middle): HTLEOT
- Text track (text in the picture/middle): is GPT-6 Astra
- Text track (text in the picture/top): @rewind02
- Text track (text in the picture/top): 01:00:11:00
- [AI assistant review] Real UI chrome, cursor or page layout visible; flat panels, text rendering of an actual application.

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: screen recording / screenshot 40%, code / template render 18%, 3D render 12% (fused_agent)
- Material: the user's real material: UI screenshot
- Basis (tool measurements, not necessarily visible to the eye):
  - Rendered texture: 44% flat colour blocks, 95% of pixels use only 65 colours, 39% axis-aligned edges
  - Platform transcode (Douyin/TikTok) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: Screen recording / screenshot: rebuild from a real screen recording or web screenshot; real material the user must supply: UI screenshot (whole frame)

</details>

<details class="ref"><summary>#10 00:10.844–00:11.803 · screen recording / screenshot; brings in real material (UI screenshot)</summary>

![shot_010](shots/shot_010.jpg)

**Visible on screen** (check against the frames)
- Picture: Top half: screen recording of DaVinci Resolve / Premiere timeline with the agent cutting; viewer flickers between clip and black. Bottom: Kane.
- Text track (text in the picture/middle): ETLE02 / POEM / ps / TLE-0150
- Text track (text in the picture/middle): is GPT-6 Astra
- Text track (text in the picture/middle): TITLES / LE0230
- Text track (text in the picture/middle): A1
- [AI assistant review] Real UI chrome, cursor or page layout visible; flat panels, text rendering of an actual application.

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: screen recording / screenshot 64%, code / template render 8%, AI-generated video 7% (fused_agent)
- Material: the user's real material: UI screenshot
- Basis (tool measurements, not necessarily visible to the eye):
  - OCR reads 6 lines of small text: the frame holds a UI / document screenshot
  - Rendered texture: 36% flat colour blocks, 95% of pixels use only 106 colours, 36% axis-aligned edges
  - Platform transcode (Douyin/TikTok) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: Screen recording / screenshot: rebuild from a real screen recording or web screenshot; real material the user must supply: UI screenshot (whole frame)

</details>

<details class="ref"><summary>#11 00:11.803–00:13.096 · screen recording / screenshot; brings in real material (UI screenshot)</summary>

![shot_011](shots/shot_011.jpg)

**Visible on screen** (check against the frames)
- Picture: Top half: screen recording of DaVinci Resolve / Premiere timeline with the agent cutting; viewer flickers between clip and black. Bottom: Kane.
- Text track (text in the picture/middle): nart Bins / T_FULL / TITLEOT / Every heartbeaf,every breath
- Text track (text in the picture/middle): Titles / 01:00:11:00
- Text track (text in the picture/middle): V2 / Video2 / 01:00:0800 / 01:00:00:00
- Text track (text in the picture/middle): in Codex / controlling / DaVinci Resolve
- [AI assistant review] Real UI chrome, cursor or page layout visible; flat panels, text rendering of an actual application.

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: screen recording / screenshot 49%, AI-generated video 11%, code / template render 8% (fused_agent)
- Material: the user's real material: UI screenshot
- Basis (tool measurements, not necessarily visible to the eye):
  - Low-light shot: 47% of the frame is near-black but grainy (not a solid fill), flat blocks cover only 17% of the lit part, and there is a face: the flat blocks / small palette come from crushed shadows, not counted as rendered texture
  - Photographic texture: noise σ=0.09, 62 colours, 34% flat blocks
  - Platform transcode (Douyin/TikTok) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: Screen recording / screenshot: rebuild from a real screen recording or web screenshot; real material the user must supply: UI screenshot (whole frame)

</details>

<details class="ref"><summary>#12 00:13.096–00:13.555 · screen recording / screenshot; brings in real material (UI screenshot)</summary>

![shot_012](shots/shot_012.jpg)

**Visible on screen** (check against the frames)
- Picture: Top half: DaVinci Resolve viewer showing a real clip (couple and child, ruins) with the edit page below; credit tag @rewind02. Bottom: Kane.
- Text track (text in the picture/middle): Eight biion souls, / each siving their own lives.
- Text track (text in the picture/middle): 01:00:00:00 / 01:00:08:00 / 01:00:16:00
- Text track (text in the picture/middle): DaVinci Resolve
- Text track (text in the picture/top): @rewind02 / 01:00:11:00
- [AI assistant review] Real UI chrome, cursor or page layout visible; flat panels, text rendering of an actual application.

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: screen recording / screenshot 36%, AI-generated video 16%, live action 12% (fused_agent)
- Material: the user's real material: UI screenshot
- Basis (tool measurements, not necessarily visible to the eye):
  - Low-light shot: 35% of the frame is near-black but grainy (not a solid fill), flat blocks cover only 9% of the lit part, and there is a face: the flat blocks / small palette come from crushed shadows, not counted as rendered texture
  - Photographic texture: noise σ=0.22, 194 colours, 17% flat blocks
  - Platform transcode (Douyin/TikTok) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: Screen recording / screenshot: rebuild from a real screen recording or web screenshot; real material the user must supply: UI screenshot (whole frame)

</details>

<details class="ref"><summary>#13 00:13.555–00:13.847 · screen recording / screenshot; brings in real material (UI screenshot)</summary>

![shot_013](shots/shot_013.jpg)

**Visible on screen** (check against the frames)
- Picture: Top half: screen recording of DaVinci Resolve / Premiere timeline with the agent cutting; viewer flickers between clip and black. Bottom: Kane.
- Text track (text in the picture/middle): Eight billion souls, / each fiving their own lives
- Text track (text in the picture/middle): 01:00:00:00 / 01:00:08
- Text track (text in the picture/middle): DaVinci Resolve
- Text track (text in the picture/top): Gods Green Earth | Full Music v7 / Editex / @rewind02 / Typo
- [AI assistant review] Real UI chrome, cursor or page layout visible; flat panels, text rendering of an actual application.

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: screen recording / screenshot 48%, code / template render 13%, 3D render 11% (fused_agent)
- Material: the user's real material: UI screenshot
- Basis (tool measurements, not necessarily visible to the eye):
  - Rendered texture: 47% flat colour blocks, 95% of pixels use only 51 colours, 30% axis-aligned edges
  - Platform transcode (Douyin/TikTok) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: Screen recording / screenshot: rebuild from a real screen recording or web screenshot; real material the user must supply: UI screenshot (whole frame)

</details>

<details class="ref"><summary>#14 00:13.847–00:14.097 · screen recording / screenshot; brings in real material (UI screenshot)</summary>

![shot_014](shots/shot_014.jpg)

**Visible on screen** (check against the frames)
- Picture: Top half: DaVinci Resolve viewer showing a real clip (couple and child, ruins) with the edit page below; credit tag @rewind02. Bottom: Kane.
- Text track (text in the picture/middle): building our own worlds / that Gods green earth laughs at.
- Text track (text in the picture/middle): 01:00:08:00 / 01:00:16:00
- Text track (text in the picture/middle): using an MCP.
- Text track (text in the picture/top): Typography sources / 01:00:06:00 / @rewind02
- [AI assistant review] Real UI chrome, cursor or page layout visible; flat panels, text rendering of an actual application.

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: screen recording / screenshot 47%, AI-generated video 16%, still image + pan/zoom 11% (fused_agent)
- Material: the user's real material: UI screenshot
- Basis (tool measurements, not necessarily visible to the eye):
  - Whole frame moves as one rigid transform (96% inliers, 0.09px residual, no local motion) → pan/zoom on a still image: zoom +1.9%/s, pan 7px/s
  - Low-light shot: 34% of the frame is near-black but grainy (not a solid fill), flat blocks cover only 7% of the lit part, and there is a face: the flat blocks / small palette come from crushed shadows, not counted as rendered texture
  - Photographic texture: noise σ=0.22, 200 colours, 16% flat blocks
  - Platform transcode (Douyin/TikTok) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: Screen recording / screenshot: rebuild from a real screen recording or web screenshot; real material the user must supply: UI screenshot (whole frame)

</details>

<details class="ref"><summary>#15 00:14.097–00:14.556 · screen recording / screenshot; brings in real material (UI screenshot)</summary>

![shot_015](shots/shot_015.jpg)

**Visible on screen** (check against the frames)
- Picture: Top half: screen recording of DaVinci Resolve / Premiere timeline with the agent cutting; viewer flickers between clip and black. Bottom: Kane.
- Text track (text in the picture/middle): reflectierrol
- Text track (text in the picture/middle): 01:00:24:00
- Text track (text in the picture/middle): using an MCP.
- Text track (text in the picture/top): Gods Green Eartn FNAt 7b / 01:00:34:0 / @rewind02
- [AI assistant review] Real UI chrome, cursor or page layout visible; flat panels, text rendering of an actual application.

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: screen recording / screenshot 48%, code / template render 13%, 3D render 11% (fused_agent)
- Material: the user's real material: UI screenshot
- Basis (tool measurements, not necessarily visible to the eye):
  - Rendered texture: 47% flat colour blocks, 95% of pixels use only 49 colours, 30% axis-aligned edges
  - Platform transcode (Douyin/TikTok) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: Screen recording / screenshot: rebuild from a real screen recording or web screenshot; real material the user must supply: UI screenshot (whole frame)

</details>

<details class="ref"><summary>#16 00:14.556–00:14.848 · screen recording / screenshot; brings in real material (UI screenshot)</summary>

![shot_016](shots/shot_016.jpg)

**Visible on screen** (check against the frames)
- Picture: Top half: DaVinci Resolve viewer showing a real clip (couple and child, ruins) with the edit page below; credit tag @rewind02. Bottom: Kane.
- Text track (text in the picture/middle): 01:00:24:00
- Text track (text in the picture/middle): using an MCP.
- Text track (text in the picture/top): rource / 01:00:25:0 / @rewind02
- [AI assistant review] Real UI chrome, cursor or page layout visible; flat panels, text rendering of an actual application.

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: screen recording / screenshot 34%, AI-generated video 18%, live action 13% (fused_agent)
- Material: the user's real material: UI screenshot
- Basis (tool measurements, not necessarily visible to the eye):
  - Low-light shot: 38% of the frame is near-black but grainy (not a solid fill), flat blocks cover only 7% of the lit part, and there is a face: the flat blocks / small palette come from crushed shadows, not counted as rendered texture
  - Photographic texture: noise σ=0.25, 97 colours, 16% flat blocks
  - Platform transcode (Douyin/TikTok) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: Screen recording / screenshot: rebuild from a real screen recording or web screenshot; real material the user must supply: UI screenshot (whole frame)

</details>

<details class="ref"><summary>#17 00:14.848–00:15.265 · screen recording / screenshot; brings in real material (UI screenshot)</summary>

![shot_017](shots/shot_017.jpg)

**Visible on screen** (check against the frames)
- Picture: Top half: screen recording of DaVinci Resolve / Premiere timeline with the agent cutting; viewer flickers between clip and black. Bottom: Kane.
- Text track (text in the picture/middle): What is imagination,if not a / reflection of a wished reaiity?
- Text track (text in the picture/middle): 01:00:00:00 / 1:00:08:00 / 01:00:16:00 / 01:00:24:00
- Text track (text in the picture/middle): using an MCP.
- Text track (text in the picture/top): 01:00:11: / @rewind02
- [AI assistant review] Real UI chrome, cursor or page layout visible; flat panels, text rendering of an actual application.

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: screen recording / screenshot 40%, code / template render 15%, 3D render 13% (fused_agent)
- Material: the user's real material: UI screenshot
- Basis (tool measurements, not necessarily visible to the eye):
  - Rendered texture: 47% flat colour blocks, 95% of pixels use only 52 colours, 30% axis-aligned edges
  - Platform transcode (Douyin/TikTok) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: Screen recording / screenshot: rebuild from a real screen recording or web screenshot; real material the user must supply: UI screenshot (whole frame)

</details>

<details class="ref"><summary>#18 00:15.265–00:16.016 · live action + code / editor overlays (text labels, subtitles, title); brings in real material (live footage)</summary>

![shot_018](shots/shot_018.jpg)

**Visible on screen** (check against the frames)
- Picture: Full-frame Kane on camera, home studio, black cap and hoodie, big word-by-word caption in the middle of the frame (white sans, italic serif for "massive").
- Acting: excited, conversatio · raised eyebrows, wide smile, eyes squeeze shut on emphasis
- Camera / lighting: close-up; moving camera (gimbal / handheld pan); low key (subject lit on its own, background held black); key light frontal (from the camera side; both sides of the subject about equally bright); lighting ratio about 1.2:1 (0.2 stops); soft light (almost no lit / shadow edge)
- Text track (text/middle): terms
- Text track (subtitle/middle): thing.So go collect those files and make / yeah, yeah.That's the end of the prompt.
- Text track (text/middle): d a 1:33 rough cut, open in Resolve with
- Text track (text/middle): but unplaced.Normal-speed listening rema
- [AI assistant review] Real camera: skin texture, hand motion blur, sensor noise, depth of field on home-studio background.

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: live action 73%, AI-generated video 10%, AI avatar (talking head) 8% (fused_agent)
- Material: the user's real material: live footage
- Basis (tool measurements, not necessarily visible to the eye):
  - Low-light shot: 65% of the frame is near-black but grainy (not a solid fill), flat blocks cover only 1% of the lit part, and there is a face: the flat blocks / small palette come from crushed shadows, not counted as rendered texture
  - Photographic texture: noise σ=0.08, 70 colours, 39% flat blocks
  - Platform transcode (Douyin/TikTok) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: Source is live action: reshoot per the shooting plan (shot size / camera setup / lighting); run rea-video plan --mode ai to remake with AI instead; real material the user must supply: live footage (whole frame)

</details>

<details class="ref"><summary>#19 00:16.016–00:18.852 · screen recording / screenshot; brings in real material (UI screenshot)</summary>

![shot_019](shots/shot_019.jpg)

**Visible on screen** (check against the frames)
- Picture: Top half: dark screenshot of a Codex/ChatGPT text output or the "What should we build?" start screen; credit tag @ForwardEditor. Bottom: Kane.
- Text track (text in the picture/middle): yeah, yeah.That's the end of the prompt. / 00:00:00:100 / 00:00:00:10 / 0:04:20:00
- Text track (text in the picture/middle): nd saved a 1:33 rough cut, open in Resol / 00:00:00:10 / LA / V2
- Text track (text in the picture/middle): ported but unplaced.Normal-speed listeni
- Text track (text in the picture/middle): can now / control your / editing timeline
- [AI assistant review] Real UI chrome, cursor or page layout visible; flat panels, text rendering of an actual application.

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: screen recording / screenshot 43%, AI-generated video 11%, code / template render 11% (fused_agent)
- Material: the user's real material: UI screenshot
- Basis (tool measurements, not necessarily visible to the eye):
  - Low-light shot: 48% of the frame is near-black but grainy (not a solid fill), flat blocks cover only 18% of the lit part, and there is a face: the flat blocks / small palette come from crushed shadows, not counted as rendered texture
  - Platform transcode (Douyin/TikTok) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: Screen recording / screenshot: rebuild from a real screen recording or web screenshot; real material the user must supply: UI screenshot (whole frame)

</details>

<details class="ref"><summary>#20 00:18.852–00:19.394 · live action + code / editor overlays (static graphics); brings in real material (live footage)</summary>

![shot_020](shots/shot_020.jpg)

**Visible on screen** (check against the frames)
- Picture: Full-frame Kane on camera, home studio, black cap and hoodie, big word-by-word caption in the middle of the frame (white sans, italic serif for "massive").
- Acting: excited, conversatio · raised eyebrows, wide smile, eyes squeeze shut on emphasis
- Camera / lighting: close-up; handheld; night / low-light ambient, no dedicated fill; key light frame left, three-quarter front; lighting ratio about 1.7:1 (0.8 stops); soft light (wide lit-to-shadow ramp)
- Text track (text/middle): you
- [AI assistant review] Real camera: skin texture, hand motion blur, sensor noise, depth of field on home-studio background.

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: live action 73%, AI-generated video 10%, AI avatar (talking head) 8% (fused_agent)
- Material: the user's real material: live footage
- Basis (tool measurements, not necessarily visible to the eye):
  - Low-light shot: 64% of the frame is near-black but grainy (not a solid fill), flat blocks cover only 4% of the lit part, and there is a face: the flat blocks / small palette come from crushed shadows, not counted as rendered texture
  - Photographic texture: noise σ=0.07, 70 colours, 42% flat blocks
  - Platform transcode (Douyin/TikTok) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: Source is live action: reshoot per the shooting plan (shot size / camera setup / lighting); run rea-video plan --mode ai to remake with AI instead; real material the user must supply: live footage (whole frame)

</details>

<details class="ref"><summary>#21 00:19.394–00:21.230 · screen recording / screenshot; brings in real material (UI screenshot)</summary>

![shot_021](shots/shot_021.jpg)

**Visible on screen** (check against the frames)
- Picture: Top half: DaVinci Resolve with an AI-generated monster-in-city clip in the viewer. Bottom: Kane.
- Text track (text in the picture/middle): Timeline 215v / Timeline 216 / Timeline 217 / Timeline 218
- Text track (text in the picture/middle): V2 / Video 2 / V1 / Video1
- Text track (text in the picture/middle): A1 / PMA / Audio1 / DaVinci Resolve Studio 21
- Text track (text in the picture/middle): It can make cuts, / delete bad takes, / meline 218 x Timellne 219Tmeline 220  / Timeline 221Tmellne 222
- [AI assistant review] Real UI chrome, cursor or page layout visible; flat panels, text rendering of an actual application.

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: screen recording / screenshot 62%, AI-generated video 8%, code / template render 7% (fused_agent)
- Material: the user's real material: UI screenshot
- Basis (tool measurements, not necessarily visible to the eye):
  - OCR reads 6 lines of small text: the frame holds a UI / document screenshot
  - Platform transcode (Douyin/TikTok) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: Screen recording / screenshot: rebuild from a real screen recording or web screenshot; real material the user must supply: UI screenshot (whole frame)

</details>

<details class="ref"><summary>#22 00:21.230–00:21.563 · AI-generated video + code / editor overlays (text labels, title, static graphics)</summary>

![shot_022](shots/shot_022.jpg)

**Visible on screen** (check against the frames)
- Picture: Top half: AI-generated cinematic clips (purple lightning storm; man in suit sitting before ruins) shown as the agent's B-roll. Bottom: Kane.
- Framing / light: medium shot; centred; camera pull-out; key light frame left, three-quarter front; soft light (wide lit-to-shadow ramp); cool tone
- Text track (text/middle): era_cll.
- Text track (text/middle): find B-roll,.
- Text track (title/top): @EHuangluy / Keyframes / Al Studio / Fit
- Text track (title/top): ra_cll.
- [AI assistant review] Looks like generated or heavily stylised cinematic imagery (credit tags point to AI creators); uncertain.

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: AI-generated video 46%, 3D render 21%, live action 16% (fused_agent)
- ⚠️ To confirm: Live action / stop motion or AI, to confirm: no AIGC label; 24fps-source marks appear in AI video, stop motion and cinema-camera footage alike
- Material: AI-generated
- Basis (tool measurements, not necessarily visible to the eye):
  - Low-light shot: 41% of the frame is near-black but grainy (not a solid fill), flat blocks cover only 3% of the lit part, and there is a face: the flat blocks / small palette come from crushed shadows, not counted as rendered texture
  - Photographic texture: noise σ=0.21, 295 colours, 17% flat blocks
  - Platform transcode (Douyin/TikTok) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: Source is AI-generated: remake it with a video model; which shots share a call and what it is fed (the source clip, keyframes or first / last frames) depend on the chosen model, see the generation units in the remake plan

</details>

<details class="ref"><summary>#23 00:21.563–00:21.688 · screen recording / screenshot; brings in real material (UI screenshot)</summary>

![shot_023](shots/shot_023.jpg)

**Visible on screen** (check against the frames)
- Picture: Top half: DaVinci Resolve with an AI-generated monster-in-city clip in the viewer. Bottom: Kane.
- Text track (text in the picture/middle): find B-roll,
- Text track (text in the picture/top): @EHuangluytrames / Al Studio / 00:00:03:00 / Filmera_clip171_V1-0005.mp4
- [AI assistant review] Real UI chrome, cursor or page layout visible; flat panels, text rendering of an actual application.

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: screen recording / screenshot 32%, AI-generated video 17%, live action 13% (fused_agent)
- Material: the user's real material: UI screenshot
- Basis (tool measurements, not necessarily visible to the eye):
  - Low-light shot: 44% of the frame is near-black but grainy (not a solid fill), flat blocks cover only 5% of the lit part, and there is a face: the flat blocks / small palette come from crushed shadows, not counted as rendered texture
  - Photographic texture: noise σ=0.18, 100 colours, 19% flat blocks
  - Platform transcode (Douyin/TikTok) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: Screen recording / screenshot: rebuild from a real screen recording or web screenshot; real material the user must supply: UI screenshot (whole frame)

</details>

<details class="ref"><summary>#24 00:21.688–00:22.523 · AI-generated video + code / editor overlays (subtitles, title, static graphics)</summary>

![shot_024](shots/shot_024.jpg)

**Visible on screen** (check against the frames)
- Picture: Top half: AI-generated cinematic clips (purple lightning storm; man in suit sitting before ruins) shown as the agent's B-roll. Bottom: Kane.
- Framing / light: medium close-up; centred; camera push-in; key light frontal (from the camera side; both sides of the subject about equally bright); soft light (almost no lit / shadow edge); cool tone
- Text on objects in the scene (not subtitles): Filmera_cl..., Filmera_e..., So now, I see that 'm still dictating, so I forgot to send, Filmera_..., Filmera_ci..
- Text track (subtitle/middle): Filmera_el... / Filmera_cll.. / Filmera_cl... / Filmera_cll....
- Text track (subtitle/middle): Filmera_cl... / Filmera_e... / So now, I see that 'm still dictating, s / me opinions on what I want the next cut 
- Text track (subtitle/middle): Fitmera_cl... / Fllmera_c... / Fllmera_el... / Filmera_cll...
- Text track (subtitle/middle): Filmera_c.., / Filmera_cl... / Fllmera_l... / Filmera_...
- [AI assistant review] Looks like generated or heavily stylised cinematic imagery (credit tags point to AI creators); uncertain.

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: AI-generated video 53%, live action 18%, 3D render 11% (fused_agent)
- ⚠️ To confirm: Live action / stop motion or AI, to confirm: no AIGC label; 24fps-source marks appear in AI video, stop motion and cinema-camera footage alike
- Material: AI-generated
- Basis (tool measurements, not necessarily visible to the eye):
  - Low-light shot: 36% of the frame is near-black but grainy (not a solid fill), flat blocks cover only 9% of the lit part, and there is a face: the flat blocks / small palette come from crushed shadows, not counted as rendered texture
  - OCR reads 7 lines of small text: the frame holds a UI / document screenshot
  - Photographic texture: noise σ=0.21, 137 colours, 19% flat blocks
  - Platform transcode (Douyin/TikTok) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: Source is AI-generated: remake it with a video model; which shots share a call and what it is fed (the source clip, keyframes or first / last frames) depend on the chosen model, see the generation units in the remake plan

</details>

<details class="ref"><summary>#25 00:22.523–00:24.191 · screen recording / screenshot; brings in real material (UI screenshot, screen recording)</summary>

![shot_025](shots/shot_025.jpg)

**Visible on screen** (check against the frames)
- Picture: Top half: dark screenshot of a Codex/ChatGPT text output or the "What should we build?" start screen; credit tag @ForwardEditor. Bottom: Kane.
- Text track (text in the picture/middle): this. Is not going to be perfect. Okay,  / "plausible denia / The begin / ning dip needs to start earfier. Bad jum
- Text track (text in the picture/middle): catch this edge case in the future. And  / e. So now, I see that 'm still dictating / ome opinions on what I want the next cut / aeg wog dn snoo mew um Bog ppe am aeye s
- Text track (text in the picture/middle): with the BrollL
- Text track (text in the picture/middle): add text / and graphics, / create custom
- [AI assistant review] Real UI chrome, cursor or page layout visible; flat panels, text rendering of an actual application.

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: screen recording / screenshot 50%, AI-generated video 13%, live action 10% (fused_agent)
- Material: the user's real material: UI screenshot, screen recording
  - screen recording: a light UI panel holding 9 text items (9 of them small type)
- Basis (tool measurements, not necessarily visible to the eye):
  - Low-light shot: 54% of the frame is near-black but grainy (not a solid fill), flat blocks cover only 8% of the lit part, and there is a face: the flat blocks / small palette come from crushed shadows, not counted as rendered texture
  - OCR reads 6 lines of small text: the frame holds a UI / document screenshot
  - Photographic texture: noise σ=0.13, 118 colours, 25% flat blocks
  - Platform transcode (Douyin/TikTok) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: Screen recording / screenshot: rebuild from a real screen recording or web screenshot; real material the user must supply: UI screenshot (whole frame), screen recording (part of the frame x72% y6% w28% h45%)

</details>

<details class="ref"><summary>#26 00:24.191–00:26.276 · code / template render</summary>

![shot_026](shots/shot_026.jpg)

**Visible on screen** (check against the frames)
- Picture: Top half: custom animation test, a red-and-black kanji tile morphing on a white rounded card inside an After Effects/Fusion window. Bottom: Kane.
- Text track (text in the picture/middle): RGB / Swa /  Library / 2/4
- Text track (text in the picture/middle): Alice / 100.0 / 0.0
- Text track (text in the picture/middle): S + click path  / Hold S / Space  / Space + click + drag
- Text track (text in the picture/middle): Distribution / %69 / KO / Name
- [AI assistant review] Flat vector dots, lines and type on solid ground; generated graphics, no material texture.

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: code / template render 63%, screen recording / screenshot 6%, AI-generated video 5% (fused_agent)
- Material: rendered by the creator
- Basis (tool measurements, not necessarily visible to the eye):
  - Low-light shot: 54% of the frame is near-black but grainy (not a solid fill), flat blocks cover only 16% of the lit part, and there is a face: the flat blocks / small palette come from crushed shadows, not counted as rendered texture
  - OCR reads 8 lines of small text: the frame holds a UI / document screenshot
  - Platform transcode (Douyin/TikTok) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: Code render: have a strong coding model (such as Claude Opus 5.5 or later, or the Gemini 4 series) rebuild it in code from the rhythm, key frames and layout, optionally on an HTML video framework such as HyperFrames or Remotion; 100% controllable, no video model needed

</details>

<details class="ref"><summary>#27 00:26.276–00:27.694 · screen recording / screenshot; brings in real material (UI screenshot)</summary>

![shot_027](shots/shot_027.jpg)

**Visible on screen** (check against the frames)
- Picture: Top half: Resolve Fairlight audio tracks with green clips being moved (the "mix the sound" beat). Bottom: Kane.
- Text track (text in the picture/middle): VO_02_on.wav / 02 / on.wav
- Text track (text in the picture/middle): VO_04_D_sion.wav / MMUO / VO_04_D.sion.wav / REMUC
- Text track (text in the picture/middle): mix the sound / and audio
- Text track (text in the picture/middle): VO_06_EN / sson.wa
- [AI assistant review] Real UI chrome, cursor or page layout visible; flat panels, text rendering of an actual application.

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: screen recording / screenshot 48%, AI-generated video 11%, code / template render 9% (fused_agent)
- Material: the user's real material: UI screenshot
- Basis (tool measurements, not necessarily visible to the eye):
  - Low-light shot: 31% of the frame is near-black but grainy (not a solid fill), flat blocks cover only 10% of the lit part, and there is a face: the flat blocks / small palette come from crushed shadows, not counted as rendered texture
  - Photographic texture: noise σ=0.14, 93 colours, 20% flat blocks
  - Platform transcode (Douyin/TikTok) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: Screen recording / screenshot: rebuild from a real screen recording or web screenshot; real material the user must supply: UI screenshot (whole frame)

</details>

<details class="ref"><summary>#28 00:27.694–00:28.654 · live action + code / editor overlays (text labels, subtitles, title); brings in real material (live footage)</summary>

![shot_028](shots/shot_028.jpg)

**Visible on screen** (check against the frames)
- Picture: Full-frame Kane on camera, home studio, black cap and hoodie, big word-by-word caption in the middle of the frame (white sans, italic serif for "massive").
- Acting: excited, conversatio · raised eyebrows, wide smile, eyes squeeze shut on emphasis
- Camera / lighting: close-up; handheld; night / low-light ambient, no dedicated fill; key light frame left, three-quarter front; lighting ratio about 2.4:1 (1.3 stops); soft light (wide lit-to-shadow ramp)
- Text track (text/middle): automatically
- Text track (text/middle): What should we build?
- Text track (subtitle/middle): ore and / Build a new feature, / Review code and / erstand code
- Text track (text/middle): e projed
- [AI assistant review] Real camera: skin texture, hand motion blur, sensor noise, depth of field on home-studio background.

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: live action 73%, AI-generated video 10%, AI avatar (talking head) 8% (fused_agent)
- Material: the user's real material: live footage
- Basis (tool measurements, not necessarily visible to the eye):
  - Low-light shot: 64% of the frame is near-black but grainy (not a solid fill), flat blocks cover only 3% of the lit part, and there is a face: the flat blocks / small palette come from crushed shadows, not counted as rendered texture
  - Photographic texture: noise σ=0.07, 71 colours, 39% flat blocks
  - Platform transcode (Douyin/TikTok) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: Source is live action: reshoot per the shooting plan (shot size / camera setup / lighting); run rea-video plan --mode ai to remake with AI instead; real material the user must supply: live footage (whole frame)

</details>

<details class="ref"><summary>#29 00:28.654–00:32.074 · 3D render + code / editor overlays (title)</summary>

![shot_029](shots/shot_029.jpg)

**Visible on screen** (check against the frames)
- Picture: Top half: dark screenshot of a Codex/ChatGPT text output or the "What should we build?" start screen; credit tag @ForwardEditor. Bottom: Kane.
- Framing / light: medium close-up; centred; camera pan / track; key light frame left, three-quarter front; soft light (wide lit-to-shadow ramp); cool tone
- Text on objects in the scene (not subtitles): Build a new feature,, Review codeand, app.or tool, to do., ng, as the human.
- [AI assistant review] Real UI chrome, cursor or page layout visible; flat panels, text rendering of an actual application.

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: 3D render 50%, AI-generated video 17%, live action 14% (fused_agent)
- Material: rendered by the creator
- Basis (tool measurements, not necessarily visible to the eye):
  - Low-light shot: 63% of the frame is near-black but grainy (not a solid fill), flat blocks cover only 26% of the lit part, and there is a face: the flat blocks / small palette come from crushed shadows, not counted as rendered texture
  - Rendered texture: 33% flat colour blocks, 95% of pixels use only 74 colours, 29% axis-aligned edges
  - Platform transcode (Douyin/TikTok) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: 3D render: a video model gives an approximation (see the generation units); for precise multiple angles, model in 3D and render in Blender

</details>

<details class="ref"><summary>#30 00:32.074–00:35.911 · screen recording / screenshot; brings in real material (UI screenshot)</summary>

![shot_030](shots/shot_030.jpg)

**Visible on screen** (check against the frames)
- Picture: Top half: screenshot of Kane's own Instagram-style profile card (handle, posts, followers) over a gradient, used as the "creator" illustration. Bottom: Kane.
- Text track (text in the picture/middle): Al School / Life / human / Hi, here's your day at a
- Text track (text in the picture/middle): and someone who. / Prompt the model with a DNA seouence / r  daily rundown / and someone who
- Text track (text in the picture/middle): the tractors? / of your tumor / ATGGCCATGCTTAAAGCC / Tracker
- Text track (text in the picture/middle): Generate a Sequence / Tracker Bot / On it-looking for an 0 / 7:5
- [AI assistant review] Real UI chrome, cursor or page layout visible; flat panels, text rendering of an actual application.

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: screen recording / screenshot 42%, AI-generated video 16%, live action 12% (fused_agent)
- Material: the user's real material: UI screenshot
- Basis (tool measurements, not necessarily visible to the eye):
  - Low-light shot: 58% of the frame is near-black but grainy (not a solid fill), flat blocks cover only 5% of the lit part, and there is a face: the flat blocks / small palette come from crushed shadows, not counted as rendered texture
  - OCR reads 5 lines of small text: the frame holds a UI / document screenshot
  - Photographic texture: noise σ=0.17, 132 colours, 25% flat blocks
  - Platform transcode (Douyin/TikTok) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: Screen recording / screenshot: rebuild from a real screen recording or web screenshot; real material the user must supply: UI screenshot (whole frame)

</details>

<details class="ref"><summary>#31 00:35.911–00:37.788 · live action + code / editor overlays (subtitles); brings in real material (live footage)</summary>

![shot_031](shots/shot_031.jpg)

**Visible on screen** (check against the frames)
- Picture: Full-frame Kane on camera, home studio, black cap and hoodie, big word-by-word caption in the middle of the frame (white sans, italic serif for "massive").
- Acting: excited, conversatio · raised eyebrows, wide smile, eyes squeeze shut on emphasis
- Camera / lighting: close-up; moving camera (gimbal / handheld pan); low key (subject lit on its own, background held black); key light frame left, three-quarter front; lighting ratio about 1.4:1 (0.4 stops); soft light (wide lit-to-shadow ramp)
- Text track (subtitle/middle): of / rwildest / ever / seen
- [AI assistant review] Real camera: skin texture, hand motion blur, sensor noise, depth of field on home-studio background.

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: live action 73%, AI-generated video 10%, AI avatar (talking head) 8% (fused_agent)
- Material: the user's real material: live footage
- Basis (tool measurements, not necessarily visible to the eye):
  - Low-light shot: 63% of the frame is near-black but grainy (not a solid fill), flat blocks cover only 3% of the lit part, and there is a face: the flat blocks / small palette come from crushed shadows, not counted as rendered texture
  - Photographic texture: noise σ=0.09, 70 colours, 39% flat blocks
  - Platform transcode (Douyin/TikTok) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: Source is live action: reshoot per the shooting plan (shot size / camera setup / lighting); run rea-video plan --mode ai to remake with AI instead; real material the user must supply: live footage (whole frame)

</details>

<details class="ref"><summary>#32 00:37.788–00:38.455 · code / template render</summary>

![shot_032](shots/shot_032.jpg)

**Visible on screen** (check against the frames)
- Picture: Top half: third-party motion-graphics clip (white card with typing cursor "I", dial reading "202", glitch ASCII pixel field, halftone, "In 2025" type card); credit tag @habibepta. Bottom: Kane.
- Text track (text in the picture/middle): In2024
- Text track (text in the picture/middle): feels like
- [AI assistant review] Flat vector dots, lines and type on solid ground; generated graphics, no material texture.

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: code / template render 72%, 3D render 5%, 2D animation 5% (fused_agent)
- Material: rendered by the creator
- Basis (tool measurements, not necessarily visible to the eye):
  - Low-light shot: 33% of the frame is near-black but grainy (not a solid fill), flat blocks cover only 0% of the lit part, and there is a face: the flat blocks / small palette come from crushed shadows, not counted as rendered texture
  - Photographic texture: noise σ=0.19, 52 colours, 13% flat blocks
  - Platform transcode (Douyin/TikTok) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: Code render: have a strong coding model (such as Claude Opus 5.5 or later, or the Gemini 4 series) rebuild it in code from the rhythm, key frames and layout, optionally on an HTML video framework such as HyperFrames or Remotion; 100% controllable, no video model needed

</details>

<details class="ref"><summary>#33 00:38.455–00:39.164 · code / template render</summary>

![shot_033](shots/shot_033.jpg)

**Visible on screen** (check against the frames)
- Picture: Top half: third-party motion-graphics clip (white card with typing cursor "I", dial reading "202", glitch ASCII pixel field, halftone, "In 2025" type card); credit tag @habibepta. Bottom: Kane.
- Text track (text in the picture/middle): 202 / OXXXX000000
- Text track (text in the picture/middle): self editing
- Text track (text in the picture/middle): OXO
- Text track (text in the picture/top): @habibepta / 00 / X / XL
- [AI assistant review] Flat vector dots, lines and type on solid ground; generated graphics, no material texture.

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: code / template render 52%, 3D render 23%, 2D animation 12% (fused_agent)
- Material: rendered by the creator
- Basis (tool measurements, not necessarily visible to the eye):
  - Rendered texture: 49% flat colour blocks, 95% of pixels use only 65 colours, 20% axis-aligned edges
  - Platform transcode (Douyin/TikTok) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content
  - 100% of sampled frames show a frontal face on a fixed camera, voice on the audio track

- Remake: Code render: have a strong coding model (such as Claude Opus 5.5 or later, or the Gemini 4 series) rebuild it in code from the rhythm, key frames and layout, optionally on an HTML video framework such as HyperFrames or Remotion; 100% controllable, no video model needed

</details>

<details class="ref"><summary>#34 00:39.164–00:39.331 · code / template render</summary>

![shot_034](shots/shot_034.jpg)

**Visible on screen** (check against the frames)
- Picture: Top half: third-party motion-graphics clip (white card with typing cursor "I", dial reading "202", glitch ASCII pixel field, halftone, "In 2025" type card); credit tag @habibepta. Bottom: Kane.
- Text track (text in the picture/middle): X0XXX0800000
- Text track (text in the picture/middle): XO/ / OXO
- Text track (text in the picture/middle): self editing.
- Text track (text in the picture/top): X80 / X / @habibepta
- [AI assistant review] Flat vector dots, lines and type on solid ground; generated graphics, no material texture.

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: code / template render 62%, AI-generated video 7%, AI avatar (talking head) 6% (fused_agent)
- Material: rendered by the creator
- Basis (tool measurements, not necessarily visible to the eye):
  - Low-light shot: 79% of the frame is near-black but grainy (not a solid fill), flat blocks cover only 0% of the lit part, and there is a face: the flat blocks / small palette come from crushed shadows, not counted as rendered texture
  - Photographic texture: noise σ=0.08, 58 colours, 39% flat blocks
  - Platform transcode (Douyin/TikTok) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content
  - 100% of sampled frames show a frontal face on a fixed camera, voice on the audio track

- Remake: Code render: have a strong coding model (such as Claude Opus 5.5 or later, or the Gemini 4 series) rebuild it in code from the rhythm, key frames and layout, optionally on an HTML video framework such as HyperFrames or Remotion; 100% controllable, no video model needed

</details>

<details class="ref"><summary>#35 00:39.331–00:40.040 · code / template render</summary>

![shot_035](shots/shot_035.jpg)

**Visible on screen** (check against the frames)
- Picture: Top half: third-party motion-graphics clip (white card with typing cursor "I", dial reading "202", glitch ASCII pixel field, halftone, "In 2025" type card); credit tag @habibepta. Bottom: Kane.
- Text track (text in the picture/middle): 207 / In2023
- Text track (text in the picture/middle): alien technology
- Text track (text in the picture/top): @habibepta
- Text track (text in the picture/top): x:737 y:418 / x1155y419 / X / x:935 y:418
- [AI assistant review] Flat vector dots, lines and type on solid ground; generated graphics, no material texture.

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: code / template render 52%, 3D render 23%, 2D animation 12% (fused_agent)
- Material: rendered by the creator
- Basis (tool measurements, not necessarily visible to the eye):
  - Rendered texture: 49% flat colour blocks, 95% of pixels use only 62 colours, 21% axis-aligned edges
  - Platform transcode (Douyin/TikTok) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content
  - 100% of sampled frames show a frontal face on a fixed camera, voice on the audio track

- Remake: Code render: have a strong coding model (such as Claude Opus 5.5 or later, or the Gemini 4 series) rebuild it in code from the rhythm, key frames and layout, optionally on an HTML video framework such as HyperFrames or Remotion; 100% controllable, no video model needed

</details>

<details class="ref"><summary>#36 00:40.040–00:40.791 · code / template render</summary>

![shot_036](shots/shot_036.jpg)

**Visible on screen** (check against the frames)
- Picture: Top half: third-party motion-graphics clip (white card with typing cursor "I", dial reading "202", glitch ASCII pixel field, halftone, "In 2025" type card); credit tag @habibepta. Bottom: Kane.
- Text track (text in the picture/middle): alien technology
- [AI assistant review] Flat vector dots, lines and type on solid ground; generated graphics, no material texture.

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: code / template render 72%, 3D render 5%, 2D animation 5% (fused_agent)
- Material: rendered by the creator
- Basis (tool measurements, not necessarily visible to the eye):
  - Low-light shot: 32% of the frame is near-black but grainy (not a solid fill), flat blocks cover only 0% of the lit part, and there is a face: the flat blocks / small palette come from crushed shadows, not counted as rendered texture
  - Photographic texture: noise σ=0.20, 50 colours, 11% flat blocks
  - Platform transcode (Douyin/TikTok) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: Code render: have a strong coding model (such as Claude Opus 5.5 or later, or the Gemini 4 series) rebuild it in code from the rhythm, key frames and layout, optionally on an HTML video framework such as HyperFrames or Remotion; 100% controllable, no video model needed

</details>

<details class="ref"><summary>#37 00:40.791–00:42.918 · live action + code / editor overlays (subtitles); brings in real material (live footage)</summary>

![shot_037](shots/shot_037.jpg)

**Visible on screen** (check against the frames)
- Picture: Full-frame Kane on camera, home studio, black cap and hoodie, big word-by-word caption in the middle of the frame (white sans, italic serif for "massive").
- Acting: excited, conversatio · raised eyebrows, wide smile, eyes squeeze shut on emphasis
- Camera / lighting: close-up; moving camera (gimbal / handheld pan); low key (subject lit on its own, background held black); key light frame left, three-quarter front; lighting ratio about 1.6:1 (0.7 stops); soft light (wide lit-to-shadow ramp)
- Text track (subtitle/middle): been / given / content / world
- [AI assistant review] Real camera: skin texture, hand motion blur, sensor noise, depth of field on home-studio background.

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: live action 73%, AI-generated video 10%, AI avatar (talking head) 8% (fused_agent)
- Material: the user's real material: live footage
- Basis (tool measurements, not necessarily visible to the eye):
  - Low-light shot: 63% of the frame is near-black but grainy (not a solid fill), flat blocks cover only 3% of the lit part, and there is a face: the flat blocks / small palette come from crushed shadows, not counted as rendered texture
  - Photographic texture: noise σ=0.08, 69 colours, 41% flat blocks
  - Platform transcode (Douyin/TikTok) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: Source is live action: reshoot per the shooting plan (shot size / camera setup / lighting); run rea-video plan --mode ai to remake with AI instead; real material the user must supply: live footage (whole frame)

</details>

<details class="ref"><summary>#38 00:42.918–00:44.419 · screen recording / screenshot; brings in real material (UI screenshot)</summary>

![shot_038](shots/shot_038.jpg)

**Visible on screen** (check against the frames)
- Picture: Top half: DaVinci Resolve with colour scopes / a purple creature render in the viewer ("long form video"). Bottom: Kane.
- Text track (text in the picture/middle): And this works / short form video,
- Text track (text in the picture/top): -LITTLELIGHTv1 / @EXMU / @EXMZ7 / @EXM
- [AI assistant review] Real UI chrome, cursor or page layout visible; flat panels, text rendering of an actual application.

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: screen recording / screenshot 32%, AI-generated video 17%, live action 13% (fused_agent)
- Material: the user's real material: UI screenshot; real or not, to confirm: embedded video clip
- Basis (tool measurements, not necessarily visible to the eye):
  - Low-light shot: 61% of the frame is near-black but grainy (not a solid fill), flat blocks cover only 0% of the lit part, and there is a face: the flat blocks / small palette come from crushed shadows, not counted as rendered texture
  - Photographic texture: noise σ=0.24, 170 colours, 19% flat blocks
  - Platform transcode (Douyin/TikTok) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: Screen recording / screenshot: rebuild from a real screen recording or web screenshot; real material the user must supply: UI screenshot (whole frame)

</details>

<details class="ref"><summary>#39 00:44.419–00:45.420 · screen recording / screenshot; brings in real material (UI screenshot)</summary>

![shot_039](shots/shot_039.jpg)

**Visible on screen** (check against the frames)
- Picture: Top half: DaVinci Resolve with colour scopes / a purple creature render in the viewer ("long form video"). Bottom: Kane.
- Text track (text in the picture/middle): Iong form video,
- Text track (text in the picture/top): 00:00:03:04 / Filmera_clip186_V1-0023.mp4 / 80:0:0000 / Media
- [AI assistant review] Real UI chrome, cursor or page layout visible; flat panels, text rendering of an actual application.

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: screen recording / screenshot 32%, AI-generated video 15%, live action 11% (fused_agent)
- Material: the user's real material: UI screenshot; real or not, to confirm: photo / image
- Basis (tool measurements, not necessarily visible to the eye):
  - Low-light shot: 36% of the frame is near-black but grainy (not a solid fill), flat blocks cover only 15% of the lit part, and there is a face: the flat blocks / small palette come from crushed shadows, not counted as rendered texture
  - Photographic texture: noise σ=0.19, 162 colours, 23% flat blocks
  - Platform transcode (Douyin/TikTok) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: Screen recording / screenshot: rebuild from a real screen recording or web screenshot; real material the user must supply: UI screenshot (whole frame)

</details>

<details class="ref"><summary>#40 00:45.420–00:47.130 · 3D render + code / editor overlays (subtitles, static graphics)</summary>

![shot_040](shots/shot_040.jpg)

**Visible on screen** (check against the frames)
- Picture: Top half: top-down 3D city animation with a cursor ("3D animations"). Bottom: Kane.
- Framing / light: medium close-up; centred; camera push-in; key light frame left, three-quarter front; soft light (wide lit-to-shadow ramp); neutral tone
- Text track (subtitle/middle): RUN SAVED / 3D animationsd / 3D animations / in Blender,
- Text track (title/top): 30 Chips /  Data / Party 1/6 / District
- [AI assistant review] Clean geometry and shading of renders or game-engine scenes; could be AI or real-time engine output, uncertain.

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: AI-generated video 34%, 3D render 31%, code / template render 13% (fused_agent)
- Material: rendered by the creator
- Basis (tool measurements, not necessarily visible to the eye):
  - Low-light shot: 49% of the frame is near-black but grainy (not a solid fill), flat blocks cover only 1% of the lit part, and there is a face: the flat blocks / small palette come from crushed shadows, not counted as rendered texture
  - Photographic texture: noise σ=0.28, 96 colours, 16% flat blocks
  - Platform transcode (Douyin/TikTok) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: 3D render: a video model gives an approximation (see the generation units); for precise multiple angles, model in 3D and render in Blender

</details>

<details class="ref"><summary>#41 00:47.130–00:48.924 · 3D render + code / editor overlays (subtitles, title)</summary>

![shot_041](shots/shot_041.jpg)

**Visible on screen** (check against the frames)
- Picture: Top half: pink sports car with neon green outline in a rounded card ("motion graphics"). Bottom: Kane.
- Framing / light: medium close-up; centred; key light frontal (from the camera side; both sides of the subject about equally bright); soft light (wide lit-to-shadow ramp); cool tone
- Text track (subtitle/middle): motion graphics / in After Effects
- Text track (title/top): @amirmushich / Veyra.Concepted for life
- Text track (title/top): veyra. Concepted for life
- [AI assistant review] Clean geometry and shading of renders or game-engine scenes; could be AI or real-time engine output, uncertain.

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: 3D render 42%, AI-generated video 23%, code / template render 18% (fused_agent)
- Material: rendered by the creator
- Basis (tool measurements, not necessarily visible to the eye):
  - Low-light shot: 40% of the frame is near-black but grainy (not a solid fill), flat blocks cover only 15% of the lit part, and there is a face: the flat blocks / small palette come from crushed shadows, not counted as rendered texture
  - Photographic texture: noise σ=0.14, 130 colours, 24% flat blocks
  - Platform transcode (Douyin/TikTok) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content
  - 100% of sampled frames show a frontal face on a fixed camera, voice on the audio track

- Remake: 3D render: a video model gives an approximation (see the generation units); for precise multiple angles, model in 3D and render in Blender

</details>

<details class="ref"><summary>#42 00:48.924–00:49.550 · live action + code / editor overlays (subtitles); brings in real material (live footage)</summary>

![shot_042](shots/shot_042.jpg)

**Visible on screen** (check against the frames)
- Picture: Full-frame Kane on camera, home studio, black cap and hoodie, big word-by-word caption in the middle of the frame (white sans, italic serif for "massive").
- Acting: excited, conversatio · raised eyebrows, wide smile, eyes squeeze shut on emphasis
- Camera / lighting: close-up; moving camera (gimbal / handheld pan); low key (subject lit on its own, background held black); key light frame left (side light); lighting ratio about 2.6:1 (1.4 stops); medium-soft
- Text track (subtitle/middle): rwild / be
- Text track (text/middle): 191
- [AI assistant review] Real camera: skin texture, hand motion blur, sensor noise, depth of field on home-studio background.

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: live action 73%, AI-generated video 10%, AI avatar (talking head) 8% (fused_agent)
- Material: the user's real material: live footage
- Basis (tool measurements, not necessarily visible to the eye):
  - Low-light shot: 61% of the frame is near-black but grainy (not a solid fill), flat blocks cover only 4% of the lit part, and there is a face: the flat blocks / small palette come from crushed shadows, not counted as rendered texture
  - Photographic texture: noise σ=0.08, 71 colours, 41% flat blocks
  - Platform transcode (Douyin/TikTok) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: Source is live action: reshoot per the shooting plan (shot size / camera setup / lighting); run rea-video plan --mode ai to remake with AI instead; real material the user must supply: live footage (whole frame)

</details>

<details class="ref"><summary>#43 00:49.550–00:50.384 · live action + code / editor overlays (text labels); brings in real material (live footage)</summary>

![shot_043](shots/shot_043.jpg)

**Visible on screen** (check against the frames)
- Picture: Full-frame Kane on camera, home studio, black cap and hoodie, big word-by-word caption in the middle of the frame (white sans, italic serif for "massive").
- Acting: excited, conversatio · raised eyebrows, wide smile, eyes squeeze shut on emphasis
- Camera / lighting: close-up; moving camera (gimbal / handheld pan); low key (subject lit on its own, background held black); key light frontal (from the camera side; both sides of the subject about equally bright); lighting ratio about 1.0:1 (0.0 stops); soft light (almost no lit / shadow edge)
- Text track (text/middle): admit
- [AI assistant review] Real camera: skin texture, hand motion blur, sensor noise, depth of field on home-studio background.

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: live action 73%, AI-generated video 10%, AI avatar (talking head) 8% (fused_agent)
- Material: the user's real material: live footage
- Basis (tool measurements, not necessarily visible to the eye):
  - Low-light shot: 64% of the frame is near-black but grainy (not a solid fill), flat blocks cover only 1% of the lit part, and there is a face: the flat blocks / small palette come from crushed shadows, not counted as rendered texture
  - Photographic texture: noise σ=0.08, 67 colours, 41% flat blocks
  - Platform transcode (Douyin/TikTok) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: Source is live action: reshoot per the shooting plan (shot size / camera setup / lighting); run rea-video plan --mode ai to remake with AI instead; real material the user must supply: live footage (whole frame)

</details>

<details class="ref"><summary>#44 00:50.384–00:51.885 · 3D render + code / editor overlays (subtitles, static graphics)</summary>

![shot_044](shots/shot_044.jpg)

**Visible on screen** (check against the frames)
- Picture: Top half: 3D scene of a rocket (small in a dark room with a man watching; spiral-staircase building with tiny figures; rocket on a launch pad; BridgeMind "07" capsule close-up) shown as proof of automatic 3D/Blender work; credit tags @pallavmac, @bridgemindai. Bottom: Kane. The BridgeMind logo is incidental, not a sponsor read.
- Framing / light: medium close-up; centred; camera push-in; key light frontal (from the camera side; both sides of the subject about equally bright); soft light (almost no lit / shadow edge); neutral tone
- Text on objects in the scene (not subtitles): and workflow
- Text track (subtitle/middle): the edits / here
- [AI assistant review] Clean geometry and shading of renders or game-engine scenes; could be AI or real-time engine output, uncertain.

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: 3D render 56%, AI-generated video 18%, code / template render 10% (fused_agent)
- Material: rendered by the creator
- Basis (tool measurements, not necessarily visible to the eye):
  - Low-light shot: 51% of the frame is near-black but grainy (not a solid fill), flat blocks cover only 24% of the lit part, and there is a face: the flat blocks / small palette come from crushed shadows, not counted as rendered texture
  - Platform transcode (Douyin/TikTok) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: 3D render: a video model gives an approximation (see the generation units); for precise multiple angles, model in 3D and render in Blender

</details>

<details class="ref"><summary>#45 00:51.885–00:52.886 · 3D render</summary>

![shot_045](shots/shot_045.jpg)

**Visible on screen** (check against the frames)
- Picture: Top half: 3D scene of a rocket (small in a dark room with a man watching; spiral-staircase building with tiny figures; rocket on a launch pad; BridgeMind "07" capsule close-up) shown as proof of automatic 3D/Blender work; credit tags @pallavmac, @bridgemindai. Bottom: Kane. The BridgeMind logo is incidental, not a sponsor read.
- Framing / light: medium close-up; centred; key light frame left, three-quarter front; soft light (wide lit-to-shadow ramp); neutral tone
- Text on objects in the scene (not subtitles): are not perfect yet.
- [AI assistant review] Clean geometry and shading of renders or game-engine scenes; could be AI or real-time engine output, uncertain.

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: 3D render 53%, AI-generated video 21%, code / template render 9% (fused_agent)
- Material: rendered by the creator
- Basis (tool measurements, not necessarily visible to the eye):
  - Low-light shot: 45% of the frame is near-black but grainy (not a solid fill), flat blocks cover only 20% of the lit part, and there is a face: the flat blocks / small palette come from crushed shadows, not counted as rendered texture
  - Platform transcode (Douyin/TikTok) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: 3D render: a video model gives an approximation (see the generation units); for precise multiple angles, model in 3D and render in Blender

</details>

<details class="ref"><summary>#46 00:52.886–00:54.888 · 3D render + code / editor overlays (title)</summary>

![shot_046](shots/shot_046.jpg)

**Visible on screen** (check against the frames)
- Picture: Top half: 3D scene of a rocket (small in a dark room with a man watching; spiral-staircase building with tiny figures; rocket on a launch pad; BridgeMind "07" capsule close-up) shown as proof of automatic 3D/Blender work; credit tags @pallavmac, @bridgemindai. Bottom: Kane. The BridgeMind logo is incidental, not a sponsor read.
- Framing / light: medium close-up; centred; camera push-in; key light frontal (from the camera side; both sides of the subject about equally bright); soft light (almost no lit / shadow edge); neutral tone
- Text on objects in the scene (not subtitles): 088, very tough, to make a video, like this, 087
- Text track (title/top): @pallavmac
- [AI assistant review] Clean geometry and shading of renders or game-engine scenes; could be AI or real-time engine output, uncertain.

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: 3D render 39%, AI-generated video 26%, code / template render 16% (fused_agent)
- Material: rendered by the creator
- Basis (tool measurements, not necessarily visible to the eye):
  - Low-light shot: 39% of the frame is near-black but grainy (not a solid fill), flat blocks cover only 1% of the lit part, and there is a face: the flat blocks / small palette come from crushed shadows, not counted as rendered texture
  - Photographic texture: noise σ=0.27, 70 colours, 14% flat blocks
  - Platform transcode (Douyin/TikTok) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content
  - 100% of sampled frames show a frontal face on a fixed camera, voice on the audio track

- Remake: 3D render: a video model gives an approximation (see the generation units); for precise multiple angles, model in 3D and render in Blender

</details>

<details class="ref"><summary>#47 00:54.888–00:56.014 · 3D render + code / editor overlays (subtitles, title)</summary>

![shot_047](shots/shot_047.jpg)

**Visible on screen** (check against the frames)
- Picture: Top half: 3D scene of a rocket (small in a dark room with a man watching; spiral-staircase building with tiny figures; rocket on a launch pad; BridgeMind "07" capsule close-up) shown as proof of automatic 3D/Blender work; credit tags @pallavmac, @bridgemindai. Bottom: Kane. The BridgeMind logo is incidental, not a sponsor read.
- Framing / light: medium close-up; centred; key light frontal (from the camera side; both sides of the subject about equally bright); soft light (wide lit-to-shadow ramp); cool tone
- Text on objects in the scene (not subtitles): automatically, without any, mistakes., INEI07, 07
- Text track (subtitle/middle): BridgeMind / PEREG
- Text track (title/top): @bridgemindai
- [AI assistant review] Clean geometry and shading of renders or game-engine scenes; could be AI or real-time engine output, uncertain.

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: 3D render 56%, AI-generated video 17%, code / template render 11% (fused_agent)
- Material: rendered by the creator
- Basis (tool measurements, not necessarily visible to the eye):
  - Rendered texture: 29% flat colour blocks, 95% of pixels use only 89 colours, 35% axis-aligned edges
  - Platform transcode (Douyin/TikTok) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: 3D render: a video model gives an approximation (see the generation units); for precise multiple angles, model in 3D and render in Blender

</details>

<details class="ref"><summary>#48 00:56.014–00:56.765 · 3D render + code / editor overlays (subtitles, title)</summary>

![shot_048](shots/shot_048.jpg)

**Visible on screen** (check against the frames)
- Picture: Top half: 3D scene of a rocket (small in a dark room with a man watching; spiral-staircase building with tiny figures; rocket on a launch pad; BridgeMind "07" capsule close-up) shown as proof of automatic 3D/Blender work; credit tags @pallavmac, @bridgemindai. Bottom: Kane. The BridgeMind logo is incidental, not a sponsor read.
- Framing / light: medium close-up; centred; key light frame left, three-quarter front; soft light (wide lit-to-shadow ramp); neutral tone
- Text on objects in the scene (not subtitles): INE/07, mistakes.
- Text track (subtitle/middle): BridgeMind / PEREG
- Text track (title/top): @bridgemindai
- [AI assistant review] Clean geometry and shading of renders or game-engine scenes; could be AI or real-time engine output, uncertain.

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: 3D render 52%, AI-generated video 20%, code / template render 11% (fused_agent)
- Material: rendered by the creator
- Basis (tool measurements, not necessarily visible to the eye):
  - Low-light shot: 32% of the frame is near-black but grainy (not a solid fill), flat blocks cover only 14% of the lit part, and there is a face: the flat blocks / small palette come from crushed shadows, not counted as rendered texture
  - Platform transcode (Douyin/TikTok) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: 3D render: a video model gives an approximation (see the generation units); for precise multiple angles, model in 3D and render in Blender

</details>

<details class="ref"><summary>#49 00:56.765–00:58.141 · live action + code / editor overlays (subtitles, text labels, title); brings in real material (live footage)</summary>

![shot_049](shots/shot_049.jpg)

**Visible on screen** (check against the frames)
- Picture: Full-frame Kane on camera, home studio, black cap and hoodie, big word-by-word caption in the middle of the frame (white sans, italic serif for "massive").
- Acting: excited, conversatio · raised eyebrows, wide smile, eyes squeeze shut on emphasis
- Camera / lighting: close-up; fixed camera (tripod / mount / on the desk); night / low-light ambient, no dedicated fill; key light frame left, three-quarter front; lighting ratio about 2.2:1 (1.1 stops); hard light (sharp shadow edge)
- Text track (subtitle/middle): like / seminal
- Text track (text/middle): because we have
- Text track (title/top): @realYunfanYe
- [AI assistant review] Real camera: skin texture, hand motion blur, sensor noise, depth of field on home-studio background.

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: live action 72%, AI avatar (talking head) 9%, AI-generated video 9% (fused_agent)
- Material: the user's real material: live footage
- Basis (tool measurements, not necessarily visible to the eye):
  - Low-light shot: 62% of the frame is near-black but grainy (not a solid fill), flat blocks cover only 5% of the lit part, and there is a face: the flat blocks / small palette come from crushed shadows, not counted as rendered texture
  - Photographic texture: noise σ=0.08, 66 colours, 41% flat blocks
  - Platform transcode (Douyin/TikTok) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content
  - 100% of sampled frames show a frontal face on a fixed camera, voice on the audio track

- Remake: Source is live action: reshoot per the shooting plan (shot size / camera setup / lighting); run rea-video plan --mode ai to remake with AI instead; real material the user must supply: live footage (whole frame)

</details>

<details class="ref"><summary>#50 00:58.141–01:00.602 · 3D render + code / editor overlays (subtitles, title)</summary>

![shot_050](shots/shot_050.jpg)

**Visible on screen** (check against the frames)
- Picture: Top half: photoreal house exterior and interior renders in a collage (automated video of architecture), credit tag. Bottom: Kane.
- Framing / light: medium close-up; centred; key light frame left, three-quarter front; soft light (wide lit-to-shadow ramp); neutral tone
- Text track (subtitle/middle): 1836 Webster Street / CALIFORNIA / A 1926 CLASSIC, REIMAGINED / 070 / YIS ATNUA / NOUYS
- Text track (subtitle/middle): just broken / the four minute / mile / of automated video
- Text track (title/top): @realYunfanYe
- [AI assistant review] Clean geometry and shading of renders or game-engine scenes; could be AI or real-time engine output, uncertain.

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: 3D render 34%, AI-generated video 31%, code / template render 14% (fused_agent)
- Material: rendered by the creator
- Basis (tool measurements, not necessarily visible to the eye):
  - Low-light shot: 51% of the frame is near-black but grainy (not a solid fill), flat blocks cover only 0% of the lit part, and there is a face: the flat blocks / small palette come from crushed shadows, not counted as rendered texture
  - Photographic texture: noise σ=0.22, 140 colours, 28% flat blocks
  - Platform transcode (Douyin/TikTok) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content
  - 100% of sampled frames show a frontal face on a fixed camera, voice on the audio track

- Remake: 3D render: a video model gives an approximation (see the generation units); for precise multiple angles, model in 3D and render in Blender

</details>

<details class="ref"><summary>#51 01:00.602–01:02.187 · 3D render + code / editor overlays (subtitles, text labels, title)</summary>

![shot_051](shots/shot_051.jpg)

**Visible on screen** (check against the frames)
- Picture: Top half: photoreal house exterior and interior renders in a collage (automated video of architecture), credit tag. Bottom: Kane.
- Framing / light: medium close-up; centred; key light frame left, three-quarter front; soft light (wide lit-to-shadow ramp); neutral tone
- Text track (subtitle/middle): of automated video / editing.
- Text track (text/middle): so
- Text track (title/top): @realYunfanYe
- [AI assistant review] Clean geometry and shading of renders or game-engine scenes; could be AI or real-time engine output, uncertain.

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: 3D render 42%, AI-generated video 23%, code / template render 18% (fused_agent)
- Material: rendered by the creator
- Basis (tool measurements, not necessarily visible to the eye):
  - Low-light shot: 47% of the frame is near-black but grainy (not a solid fill), flat blocks cover only 5% of the lit part, and there is a face: the flat blocks / small palette come from crushed shadows, not counted as rendered texture
  - Photographic texture: noise σ=0.15, 105 colours, 29% flat blocks
  - Platform transcode (Douyin/TikTok) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: 3D render: a video model gives an approximation (see the generation units); for precise multiple angles, model in 3D and render in Blender

</details>

<details class="ref"><summary>#52 01:02.187–01:03.313 · live action + code / editor overlays (subtitles); brings in real material (live footage)</summary>

![shot_052](shots/shot_052.jpg)

**Visible on screen** (check against the frames)
- Picture: Full-frame Kane on camera, home studio, black cap and hoodie, big word-by-word caption in the middle of the frame (white sans, italic serif for "massive").
- Acting: excited, conversatio · raised eyebrows, wide smile, eyes squeeze shut on emphasis
- Camera / lighting: close-up; moving camera (gimbal / handheld pan); low key (subject lit on its own, background held black); key light frontal (from the camera side; both sides of the subject about equally bright); lighting ratio about 1.1:1 (0.1 stops); soft light (almost no lit / shadow edge)
- Text track (subtitle/middle): few / years
- [AI assistant review] Real camera: skin texture, hand motion blur, sensor noise, depth of field on home-studio background.

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: live action 73%, AI-generated video 10%, AI avatar (talking head) 8% (fused_agent)
- Material: the user's real material: live footage
- Basis (tool measurements, not necessarily visible to the eye):
  - Low-light shot: 65% of the frame is near-black but grainy (not a solid fill), flat blocks cover only 1% of the lit part, and there is a face: the flat blocks / small palette come from crushed shadows, not counted as rendered texture
  - Photographic texture: noise σ=0.07, 70 colours, 40% flat blocks
  - Platform transcode (Douyin/TikTok) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: Source is live action: reshoot per the shooting plan (shot size / camera setup / lighting); run rea-video plan --mode ai to remake with AI instead; real material the user must supply: live footage (whole frame)

</details>

<details class="ref"><summary>#53 01:03.313–01:04.982 · screen recording / screenshot; brings in real material (UI screenshot)</summary>

![shot_053](shots/shot_053.jpg)

**Visible on screen** (check against the frames)
- Picture: Top half: Blender window with a locomotive 3D model. Bottom: Kane.
- Text track (text in the picture/middle): most of the / editing workflow / will be
- Text track (text in the picture/top): @tomkrcha
- [AI assistant review] Real UI chrome, cursor or page layout visible; flat panels, text rendering of an actual application.

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: screen recording / screenshot 31%, AI-generated video 14%, 3D render 12% (fused_agent)
- Material: the user's real material: UI screenshot
- Basis (tool measurements, not necessarily visible to the eye):
  - Platform transcode (Douyin/TikTok) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content
  - 100% of sampled frames show a frontal face on a fixed camera, voice on the audio track

- Remake: Screen recording / screenshot: rebuild from a real screen recording or web screenshot; real material the user must supply: UI screenshot (whole frame)

</details>

<details class="ref"><summary>#54 01:04.982–01:06.316 · 3D render + code / editor overlays (title)</summary>

![shot_054](shots/shot_054.jpg)

**Visible on screen** (check against the frames)
- Picture: Top half: game-engine character scenes (gold mage with staff; purple robot) with credit tag @jumperz. Bottom: Kane.
- Framing / light: medium close-up; centred; camera push-in; key light frame left, three-quarter front; soft light (wide lit-to-shadow ramp); neutral tone
- Text on objects in the scene (not subtitles): Awaken the flame., fully, programmable
- Text track (title/top): @jumperz
- [AI assistant review] Clean geometry and shading of renders or game-engine scenes; could be AI or real-time engine output, uncertain.

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: 3D render 40%, AI-generated video 25%, code / template render 17% (fused_agent)
- Material: rendered by the creator
- Basis (tool measurements, not necessarily visible to the eye):
  - Low-light shot: 35% of the frame is near-black but grainy (not a solid fill), flat blocks cover only 2% of the lit part, and there is a face: the flat blocks / small palette come from crushed shadows, not counted as rendered texture
  - Photographic texture: noise σ=0.21, 216 colours, 16% flat blocks
  - Platform transcode (Douyin/TikTok) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: 3D render: a video model gives an approximation (see the generation units); for precise multiple angles, model in 3D and render in Blender

</details>

<details class="ref"><summary>#55 01:06.316–01:07.109 · 3D render + code / editor overlays (title)</summary>

![shot_055](shots/shot_055.jpg)

**Visible on screen** (check against the frames)
- Picture: Top half: game-engine character scenes (gold mage with staff; purple robot) with credit tag @jumperz. Bottom: Kane.
- Framing / light: medium close-up; centred; camera push-in; key light frame left, three-quarter front; soft light (wide lit-to-shadow ramp); neutral tone
- Text on objects in the scene (not subtitles): Embrace the shadows., 19, and directable., all
- Text track (title/top): @jumperz
- [AI assistant review] Clean geometry and shading of renders or game-engine scenes; could be AI or real-time engine output, uncertain.

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: 3D render 39%, AI-generated video 26%, code / template render 16% (fused_agent)
- Material: rendered by the creator
- Basis (tool measurements, not necessarily visible to the eye):
  - Low-light shot: 39% of the frame is near-black but grainy (not a solid fill), flat blocks cover only 2% of the lit part, and there is a face: the flat blocks / small palette come from crushed shadows, not counted as rendered texture
  - Photographic texture: noise σ=0.20, 164 colours, 17% flat blocks
  - Platform transcode (Douyin/TikTok) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: 3D render: a video model gives an approximation (see the generation units); for precise multiple angles, model in 3D and render in Blender

</details>

<details class="ref"><summary>#56 01:07.109–01:08.652 · live action + code / editor overlays (subtitles, text labels, title); brings in real material (live footage)</summary>

![shot_056](shots/shot_056.jpg)

**Visible on screen** (check against the frames)
- Picture: Full-frame Kane on camera, home studio, black cap and hoodie, big word-by-word caption in the middle of the frame (white sans, italic serif for "massive").
- Acting: excited, conversatio · raised eyebrows, wide smile, eyes squeeze shut on emphasis
- Camera / lighting: close-up; fixed camera (tripod / mount / on the desk); low key (subject lit on its own, background held black); key light frontal (from the camera side; both sides of the subject about equally bright); lighting ratio about 1.2:1 (0.2 stops); soft light (almost no lit / shadow edge)
- Text track (subtitle/middle): only / possible
- Text track (subtitle/middle): AS / A
- Text track (text/middle): because of GPT-6 Astra.
- Text track (title/top): INTRODUCING GPT-6
- [AI assistant review] Real camera: skin texture, hand motion blur, sensor noise, depth of field on home-studio background.

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: live action 72%, AI avatar (talking head) 9%, AI-generated video 9% (fused_agent)
- Material: the user's real material: live footage
- Basis (tool measurements, not necessarily visible to the eye):
  - Low-light shot: 63% of the frame is near-black but grainy (not a solid fill), flat blocks cover only 1% of the lit part, and there is a face: the flat blocks / small palette come from crushed shadows, not counted as rendered texture
  - Photographic texture: noise σ=0.08, 74 colours, 41% flat blocks
  - Platform transcode (Douyin/TikTok) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content
  - 100% of sampled frames show a frontal face on a fixed camera, voice on the audio track

- Remake: Source is live action: reshoot per the shooting plan (shot size / camera setup / lighting); run rea-video plan --mode ai to remake with AI instead; real material the user must supply: live footage (whole frame)

</details>

<details class="ref"><summary>#57 01:08.652–01:10.529 · film / TV footage + code / editor overlays (text labels, title, static graphics); brings in real material (clip from a film / series)</summary>

![shot_057](shots/shot_057.jpg)

**Visible on screen** (check against the frames)
- Picture: Top half: the same OpenAI "INTRODUCING GPT-6 ASTRA" title animation used at 3.2 s, replayed on the words "because of GPT-6 Astra". Bottom: Kane.
- Framing / light: medium close-up; centred; key light frame left, three-quarter front; soft light (wide lit-to-shadow ramp); neutral tone
- Text track (text/middle): ASTRA
- Text track (text/middle): because of GPT-6 Astra.
- Text track (text/middle): OpenAl
- Text track (title/top): INTRODUCING GPT-6
- [AI assistant review] Branded launch-video title animation composited on stock set footage.

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: film / TV footage 37%, live action 19%, code / template render 14% (fused_agent)
- ⚠️ To confirm: film / TV footage rests on a single image reader (the tools cannot measure this class): film / TV footage is easily confused with AI dramas and self-shot footage, take another look
- Material: film / TV source (rights belong to the studio): clip from a film / series
- Basis (tool measurements, not necessarily visible to the eye):
  - Low-light shot: 43% of the frame is near-black but grainy (not a solid fill), flat blocks cover only 7% of the lit part, and there is a face: the flat blocks / small palette come from crushed shadows, not counted as rendered texture
  - Photographic texture: noise σ=0.24, 142 colours, 16% flat blocks
  - Platform transcode (Douyin/TikTok) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: Film / TV footage: the picture is cut from an existing film, series or short drama; a remake has to find the same clip in the source and cut it (rights belong to the studio, commercial use needs a licence); without the source, shoot it yourself with the same shot size, camera setup and lighting, or approximate it with AI; real material the user must supply: clip from a film / series (whole frame)

</details>

<details class="ref"><summary>#58 01:10.529–01:12.781 · live action + code / editor overlays (subtitles); brings in real material (live footage)</summary>

![shot_058](shots/shot_058.jpg)

**Visible on screen** (check against the frames)
- Picture: Full-frame Kane on camera, home studio, black cap and hoodie, big word-by-word caption in the middle of the frame (white sans, italic serif for "massive").
- Acting: excited, conversatio · raised eyebrows, wide smile, eyes squeeze shut on emphasis
- Camera / lighting: close-up; fixed camera (tripod / mount / on the desk); low key (subject lit on its own, background held black); key light frontal (from the camera side; both sides of the subject about equally bright); lighting ratio about 1.0:1 (0.0 stops); soft light (almost no lit / shadow edge)
- Text track (subtitle/middle): essentially / crossed / threshold
- [AI assistant review] Real camera: skin texture, hand motion blur, sensor noise, depth of field on home-studio background.

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: live action 72%, AI avatar (talking head) 9%, AI-generated video 9% (fused_agent)
- Material: the user's real material: live footage
- Basis (tool measurements, not necessarily visible to the eye):
  - Low-light shot: 62% of the frame is near-black but grainy (not a solid fill), flat blocks cover only 1% of the lit part, and there is a face: the flat blocks / small palette come from crushed shadows, not counted as rendered texture
  - Photographic texture: noise σ=0.09, 73 colours, 38% flat blocks
  - Platform transcode (Douyin/TikTok) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content
  - 100% of sampled frames show a frontal face on a fixed camera, voice on the audio track

- Remake: Source is live action: reshoot per the shooting plan (shot size / camera setup / lighting); run rea-video plan --mode ai to remake with AI instead; real material the user must supply: live footage (whole frame)

</details>

<details class="ref"><summary>#59 01:12.781–01:15.826 · 3D render + code / editor overlays (subtitles, title, static graphics)</summary>

![shot_059](shots/shot_059.jpg)

**Visible on screen** (check against the frames)
- Picture: Top half: 3D claw-machine animation with coloured balls. Bottom: Kane. Caption "into the".
- Framing / light: medium close-up; centred; camera push-in; key light frontal (from the camera side; both sides of the subject about equally bright); soft light (almost no lit / shadow edge); neutral tone
- Text track (subtitle/middle): gloop. / PRIZE TO AIM / PRIZE / RIZE TO AIM
- Text track (subtitle/middle): EXTURE / Six little reasons to play. / XTURE / TURE
- Text track (subtitle/middle): early stages / of what / feels like AGI. / feels like AGI..
- Text track (title/top): THE GOC / @holytrinity / EGO / @hotytrinity
- [AI assistant review] Clean geometry and shading of renders or game-engine scenes; could be AI or real-time engine output, uncertain.

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: 3D render 53%, AI-generated video 20%, code / template render 9% (fused_agent)
- Material: rendered by the creator
- Basis (tool measurements, not necessarily visible to the eye):
  - Platform transcode (Douyin/TikTok) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: 3D render: a video model gives an approximation (see the generation units); for precise multiple angles, model in 3D and render in Blender

</details>

<details class="ref"><summary>#60 01:15.826–01:18.161 · code / template render</summary>

![shot_060](shots/shot_060.jpg)

**Visible on screen** (check against the frames)
- Picture: Top half: black frame with white wireframe rocket line art and the word STARSHIP (credit @flaceju). Bottom: Kane.
- Text track (text in the picture/middle): RSHIP / SHIP / KSHIP
- Text track (text in the picture/middle): So if you make content, / I really / recommend / trying this out
- Text track (text in the picture/middle): 03 //13 October / 03//13 October / wer caught a returning / 04// Super Hea
- Text track (text in the picture/top): @flaceju / x885 y:93 / abibepta / FrontierAl.
- [AI assistant review] Flat vector dots, lines and type on solid ground; generated graphics, no material texture.

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: code / template render 54%, 3D render 23%, 2D animation 12% (fused_agent)
- Material: rendered by the creator
- Basis (tool measurements, not necessarily visible to the eye):
  - Rendered texture: 50% flat colour blocks, 95% of pixels use only 56 colours, 16% axis-aligned edges
  - Platform transcode (Douyin/TikTok) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: Code render: have a strong coding model (such as Claude Opus 5.5 or later, or the Gemini 4 series) rebuild it in code from the rhythm, key frames and layout, optionally on an HTML video framework such as HyperFrames or Remotion; 100% controllable, no video model needed

</details>

<details class="ref"><summary>#61 01:18.161–01:19.079 · screen recording / screenshot; brings in real material (UI screenshot)</summary>

![shot_061](shots/shot_061.jpg)

**Visible on screen** (check against the frames)
- Picture: Top half: web-page screenshot with text "products are b..." on white. Bottom: Kane.
- Text track (text in the picture/middle): system for teams / are by
- Text track (text in the picture/middle): 359y:678 / x722 y:676
- Text track (text in the picture/middle): ding / only get better
- Text track (text in the picture/top): bepta / x911 y:139 / @habibepta
- [AI assistant review] Real UI chrome, cursor or page layout visible; flat panels, text rendering of an actual application.

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: screen recording / screenshot 39%, AI-generated video 14%, live action 10% (fused_agent)
- Material: the user's real material: UI screenshot
- Basis (tool measurements, not necessarily visible to the eye):
  - Low-light shot: 47% of the frame is near-black but grainy (not a solid fill), flat blocks cover only 0% of the lit part, and there is a face: the flat blocks / small palette come from crushed shadows, not counted as rendered texture
  - Photographic texture: noise σ=0.19, 116 colours, 19% flat blocks
  - Platform transcode (Douyin/TikTok) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: Screen recording / screenshot: rebuild from a real screen recording or web screenshot; real material the user must supply: UI screenshot (whole frame)

</details>

<details class="ref"><summary>#62 01:19.079–01:19.496 · code / template render</summary>

![shot_062](shots/shot_062.jpg)

**Visible on screen** (check against the frames)
- Picture: Top half: white ASCII/pixel chain pattern on black (credit @habibepta). Bottom: Kane.
- Text track (text in the picture/middle): only get better
- Text track (text in the picture/top): @habibepta
- [AI assistant review] Flat vector dots, lines and type on solid ground; generated graphics, no material texture.

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: code / template render 62%, AI-generated video 7%, AI avatar (talking head) 6% (fused_agent)
- Material: rendered by the creator
- Basis (tool measurements, not necessarily visible to the eye):
  - Low-light shot: 63% of the frame is near-black but grainy (not a solid fill), flat blocks cover only 0% of the lit part, and there is a face: the flat blocks / small palette come from crushed shadows, not counted as rendered texture
  - Photographic texture: noise σ=0.10, 59 colours, 35% flat blocks
  - Platform transcode (Douyin/TikTok) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content
  - 100% of sampled frames show a frontal face on a fixed camera, voice on the audio track

- Remake: Code render: have a strong coding model (such as Claude Opus 5.5 or later, or the Gemini 4 series) rebuild it in code from the rhythm, key frames and layout, optionally on an HTML video framework such as HyperFrames or Remotion; 100% controllable, no video model needed

</details>

<details class="ref"><summary>#63 01:19.496–01:20.455 · code / template render</summary>

![shot_063](shots/shot_063.jpg)

**Visible on screen** (check against the frames)
- Picture: Top half: pixel-type "BUT" that dissolves into an eye close-up with the clip text "Most of them will fail." (text belongs to the third-party clip). Bottom: Kane.
- Text track (text in the picture/middle): and better / from here.
- Text track (text in the picture/middle): Most of them wil
- Text track (text in the picture/top): @habibepta
- [AI assistant review] Flat vector dots, lines and type on solid ground; generated graphics, no material texture.

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: code / template render 62%, AI-generated video 7%, AI avatar (talking head) 6% (fused_agent)
- Material: rendered by the creator; real or not, to confirm: photo / image
- Basis (tool measurements, not necessarily visible to the eye):
  - Low-light shot: 65% of the frame is near-black but grainy (not a solid fill), flat blocks cover only 0% of the lit part, and there is a face: the flat blocks / small palette come from crushed shadows, not counted as rendered texture
  - Photographic texture: noise σ=0.18, 81 colours, 30% flat blocks
  - Platform transcode (Douyin/TikTok) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content
  - 100% of sampled frames show a frontal face on a fixed camera, voice on the audio track

- Remake: Code render: have a strong coding model (such as Claude Opus 5.5 or later, or the Gemini 4 series) rebuild it in code from the rhythm, key frames and layout, optionally on an HTML video framework such as HyperFrames or Remotion; 100% controllable, no video model needed

</details>

### Metadata clues

- Encoder: `Lavf58.76.100`
- platform: Douyin/TikTok

### Notes

- Deterministic forensics is reliable on motion, whole-frame pan/zoom, rendered texture and 24→30 fps conversion; telling live action from AI from 3D needs image reading (a VLM or an AI assistant's review), and a look at the frames yourself.
- Platform transcoding usually strips metadata; missing metadata proves nothing.
- The full data is in `breakdown.json`; the package for models starts at `VIDEO.md`.

---

Made with [REA-VIDEO](https://github.com/JuneYaooo/rea-video) · https://github.com/JuneYaooo/rea-video
