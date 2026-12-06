# How this video was made: 7259928144126283050.mp4

**In one line**: Kallaway explains Fable's "The Simulation", an AI system that auto-generates South Park episodes, using a split screen of show clips and demo footage over him on camera.
**How it was made**: Mixed production: film / TV footage 31% + live action 30% + screen recording / screenshot 21% + 3D render 12% + AI-generated video 7% (38% of the duration lacks evidence for live action vs AI, to confirm)

- 1:19 · vertical 9:16 · 51 shots, 1.6s each on average
- Confidence 61%, based on: tool measurements + AI assistant reviewed 51 shots
- ⚠️ 32 points are uncertain, see “Open questions”

![storyboard](storyboard.jpg)

# Part one · Breakdown: how this video is built

## What makes it work

- **The hook**: 0-5s: on-camera "This is going to blow your mind. This company Fable figured out how to use AI to recreate South Park"; full-frame face with yellow caption, a Stranger Things mind-blown clip at 0.4s, 
- 0-2s: familiar IP (South Park) plus a reaction clip give instant topic recognition
- 5-8s: "but here's what's crazy, this isn't some shitty AI version" pre-empts the objection and re-hooks
- 59-69s: honest complication (they do not own the IP) followed by "seven original shows" keeps curiosity open to the end
- Split screen keeps his face on screen all 79 s while b-roll changes every ~1.5 s

## Production pipeline at a glance

| Stage | What this video uses | Remake approach |
|---|---|---|
| **Base picture** | film / TV footage 18 shots (31%), live action 19 shots (30%), screen recording / screenshot 6 shots (21%), 3D render 3 shots (12%), AI-generated video 5 shots (7%); includes real material in 44 shots (85%) | filmed in 1 scene; AI in 4 generations; screen recording / motion graphics in code; cut from the source film |
| **Packaging** | 136 subtitle lines (middle/top, up to 7 rows): yellow text, red outline, keywords highlighted in black, line height 3.0%; entrance: hard in×98, scale pop×7, fade in×6, type-on×4; keywords change colour as they are spoken; styled text ×3 (large size, multi-colour / gradient, thick outline, red fill): "SOUTHPARK", "Nr", "STOP"; text label ×79 (2 of them follow an object): "FABLE", "STC", "SOUTH PARK EL", "STOP", "MENTARY", "R-1" …; counter ×2: "11", "111"; SFX hits on: text label in ×1, subtitle in ×1; Placed by spoken line ×11 (with new wording they follow the line, not the old second): text label "SOUTH PARK EL" → 0.3s before "South Park.", on "southpark", styled text "SOUTHPARK" → 0.7s into "South Park.", on "southpark", text label "SOUTH PARK" → 0.5s before "South Park charact", on "southpark" … | export `packaging/subtitles.srt` for timeline alignment |
| **Sound** | voice（TTS voice-over）, music (167 BPM, to confirm), 3 distinct effects (4 hits) | voice: TTS voice-over; music: find a track with the same tempo and mood; effects: add from a library at the listed times |

## Content and structure

**Narrative line**

Keep this line in a remake: same order, same job at each step, with the point refilled from your own cases, numbers and material, so it is more than a change of subject.

| Time | Shots | Job | What it says |
|---|---|---|---|
| 0.0–2.0s | #1–#3 | grab attention | Promise a mind-blowing result: AI recreates a famous show |
| 2.0–16.3s | #4–#12 | set the scene | Name the company, the show and the claim that it is not a bad AI copy |
| 16.3–51.6s | #13–#36 | add information | Explain the method: train a model on show images, then generate new characters and scenes → Show the mechanism: AI agents roam a virtual town; a prompt produces an episode |
| 51.6–62.6s | #37–#41 | show evidence | Capabilities: full automated episode, custom direction, insert yourself |
| 62.6–72.8s | #42–#47 | turn | Complication: real but they do not own the IP; originals are coming |
| 72.8–79.2s | #48–#51 | deliver the conclusion | Conclusion: this will change animated content; name of the platform |

**Script** (local speech recognition, unchecked; trust on-screen subtitles for names and homophones)

<details class="ref"><summary>all 16 lines</summary>

| Time | Who | Line | Delivery |
|---|---|---|---|
| 0.1–5.2s | narration | This is going blow your mind This company fable figured out how to use AI to recreate South Park, | measured: rate fast (3.7 words/s), wide pitch movement |
| 5.2–8.2s | narration | but here's what's crazy This isn't some shitty AI version, | measured: rate normal (3.3 words/s), wide pitch movement |
| 8.2–14.3s | narration | it's actually funny and they didn't just make one episode they built an engine that can make unlimited episodes of, | measured: rate normal (3.3 words/s), wide pitch movement |
| 14.3–18.1s | narration | Any animated show it's insane so they started by taking images of 1, | fast, upbeat explainer delivery; measured: rate fast (3.5 words/s), wide pitch movement |
| 18.1–29.6s | narration | 200 South Park characters and 600 background scenes and they used them to train an AI model this allowed them to create infinite combinations of new characters and new scenes then they built this virt | measured: rate normal (3.1 words/s), wide pitch movement |
| 29.7–31.2s | narration | Where the characters are AI bots, | measured: rate fast (3.9 words/s), wide pitch movement |
| 31.2–38.7s | narration | they can freely roam around the map and interact with each other to make an episode they enter a high level prompt of what they want to happen in this example, | fast, upbeat explainer delivery; measured: rate fast (4.2 words/s), wide pitch movement |
| 38.7–44.2s | narration | an evil corporation creating a robot pig but it could be any storyline with any of the characters, then they run it. | fast, upbeat explainer delivery; measured: rate fast (4.0 words/s) |
| 44.2–45.8s | narration | And the result is a full episode. | measured: rate fast (4.5 words/s), flatter than the other lines, higher than this speaker's other lines |
| 46.0–50.9s | narration | The characters, dialogue, voices and editing is all done by AI automatically if they want, | measured: rate normal (3.1 words/s) |
| 50.9–56.1s | narration | they can add more customization to a scene or give specific instructions to a certain character, | measured: rate normal (3.1 words/s) |
| 56.1–58.9s | narration | they can also easily insert anyone, including U orI. | fast, upbeat explainer delivery; measured: rate normal (3.2 words/s), wide pitch movement, higher than this speaker's other lines |
| 59.0–69.0s | narration | Into the show what's crazy is that this is real and works today Now the team said they just use South Park to demonstrate the tech and they don't plan to make more episodes because they don't own the  | measured: rate fast (4.0 words/s), wide pitch movement |
| 69.0–71.5s | narration | but they do have seven of their own original shows. | fast, upbeat explainer delivery; measured: rate fast (4.0 words/s) |
| 71.6–78.2s | narration | Lied up to release this year I don't see how this platform doesn't completely change animated content the team calls it the simulation. | fast, upbeat explainer delivery; measured: rate fast (3.5 words/s), wide pitch movement |
| 78.6–79.2s | narration | It sounds fitting. | fast, upbeat explainer delivery; measured: rate fast (5.0 words/s), flatter than the other lines, lower than this speaker's other lines, quieter than the other lines |

</details>

## Shot list

| # | Frame | Time | What it says | Picture | Camera | Made with |
|---|---|---|---|---|---|---|
| 1 | ![#1](shots/shot_001_first.jpg) | 0:00.0 · 0.4s | grab attention: Promise a mind-blowing result: AI recreates … | Full-frame talking head: Kallaway (black cap, black hoodie, … | smooth move | live action |
| 2 | ![#2](shots/shot_002_first.jpg) | 0:00.4 · 1.1s | grab attention: Promise a mind-blowing result: AI recreates … | Top: Millie Bobby Brown as Eleven (Stranger Things clip) han… | handheld shake | film / TV footage |
| 3 | ![#3](shots/shot_003_first.jpg) | 0:01.5 · 0.5s | grab attention: Promise a mind-blowing result: AI recreates … | Full-frame talking head: Kallaway (black cap, black hoodie, … | smooth move | live action |
| 4 | ![#4](shots/shot_004_first.jpg) | 0:02.0 · 3.4s | set the scene: Name the company, the show and the claim that… | Top: South Park kids (Stan, Kyle, Cartman, Kenny) at the bus… | static (subject moves) | film / TV footage |
| 5 | ![#5](shots/shot_005_first.jpg) | 0:05.5 · 0.8s | set the scene: Name the company, the show and the claim that… | Full-frame talking head: Kallaway (black cap, black hoodie, … | smooth move | live action |
| 6 | ![#6](shots/shot_006_first.jpg) | 0:06.3 · 0.6s | set the scene: Name the company, the show and the claim that… | Top: South Park Elementary exterior still from the show; bot… | static | film / TV footage |
| 7 | ![#7](shots/shot_007_first.jpg) | 0:06.9 · 1.5s | set the scene: Name the company, the show and the claim that… | Top: South Park classroom interior, show frame; bottom: Kall… | static | film / TV footage |
| 8 | ![#8](shots/shot_008_first.jpg) | 0:08.4 · 1.0s | set the scene: Name the company, the show and the claim that… | Full-frame talking head: Kallaway (black cap, black hoodie, … | smooth move | live action |
| 9 | ![#9](shots/shot_009_first.jpg) | 0:09.4 · 1.6s | set the scene: Name the company, the show and the claim that… | Top: Cartman close-up, show footage; bottom: Kallaway. | static (subject moves) | film / TV footage |
| 10 | ![#10](shots/shot_010_first.jpg) | 0:11.0 · 0.5s | set the scene: Name the company, the show and the claim that… | Top: South Park title-card town shot with "THE SIMULATION" l… | static | film / TV footage |
| 11 | ![#11](shots/shot_011_first.jpg) | 0:11.5 · 4.1s | set the scene: Name the company, the show and the claim that… | Top: screen recording of the Simulation top-down map with ti… | static (subject moves) | screen recording / screenshot |
| 12 | ![#12](shots/shot_012_first.jpg) | 0:15.6 · 0.8s | set the scene: Name the company, the show and the claim that… | Full-frame talking head: Kallaway (black cap, black hoodie, … | smooth move | live action |
| 13 | ![#13](shots/shot_013_first.jpg) | 0:16.3 · 1.3s | add information: Explain the method: train a model on show i… | Top: Stan on black, show character cutout; bottom: Kallaway. | static (subject moves) | film / TV footage |
| 14 | ![#14](shots/shot_014_first.jpg) | 0:17.6 · 0.5s | add information: Explain the method: train a model on show i… | Top: Kenny on black, show character cutout; bottom: Kallaway… | smooth move | film / TV footage |
| 15 | ![#15](shots/shot_015_first.jpg) | 0:18.1 · 1.5s | add information: Explain the method: train a model on show i… | Top: South Park cast group wide shot with logo; bottom: Kall… | smooth move | film / TV footage |
| 16 | ![#16](shots/shot_016_first.jpg) | 0:19.6 · 0.4s | add information: Explain the method: train a model on show i… | Top: South Park town buildings background scene; bottom: Kal… | static | film / TV footage |
| 17 | ![#17](shots/shot_017_first.jpg) | 0:20.0 · 0.5s | add information: Explain the method: train a model on show i… | Top: South Park road background scene; bottom: Kallaway. | static | film / TV footage |
| 18 | ![#18](shots/shot_018_first.jpg) | 0:20.6 · 0.5s | add information: Explain the method: train a model on show i… | Top: South Park Elementary background scene; bottom: Kallawa… | static | film / TV footage |
| 19 | ![#19](shots/shot_019_first.jpg) | 0:21.1 · 0.6s | add information: Explain the method: train a model on show i… | Top: South Park mountains background scene; bottom: Kallaway… | smooth move | film / TV footage |
| 20 | ![#20](shots/shot_020_first.jpg) | 0:21.6 · 0.9s | add information: Explain the method: train a model on show i… | Full-frame talking head: Kallaway (black cap, black hoodie, … | smooth move | live action |
| 21 | ![#21](shots/shot_021_first.jpg) | 0:22.6 · 1.1s | add information: Explain the method: train a model on show i… | Full-frame talking head: Kallaway (black cap, black hoodie, … | smooth move | live action |
| 22 | ![#22](shots/shot_022_first.jpg) | 0:23.7 · 1.0s | add information: Explain the method: train a model on show i… | Top: white slide from the paper video: "AI model for creatin… | static (subject moves) | 3D render |
| 23 | ![#23](shots/shot_023_first.jpg) | 0:24.6 · 1.1s | add information: Explain the method: train a model on show i… | Top: AI-generated red-haired South Park-style character with… | static (subject moves) | AI-generated video |
| 24 | ![#24](shots/shot_024_first.jpg) | 0:25.8 · 1.1s | add information: Explain the method: train a model on show i… | Top: AI-generated South Park-style school building with "AI … | static | AI-generated video |
| 25 | ![#25](shots/shot_025_first.jpg) | 0:26.9 · 1.0s | add information: Explain the method: train a model on show i… | Top: AI-generated South Park-style office interior with "AI … | static | AI-generated video |
| 26 | ![#26](shots/shot_026_first.jpg) | 0:27.9 · 0.8s | add information: Explain the method: train a model on show i… | Full-frame talking head: Kallaway (black cap, black hoodie, … | smooth move | live action |
| 27 | ![#27](shots/shot_027_first.jpg) | 0:28.8 · 5.6s | add information: Show the mechanism: AI agents roam a virtua… | Top: Simulation top-down map, agents roaming roads; bottom: … | smooth move | 3D render |
| 28 | ![#28](shots/shot_028_first.jpg) | 0:34.4 · 0.8s | add information: Show the mechanism: AI agents roam a virtua… | Full-frame talking head: Kallaway (black cap, black hoodie, … | smooth move | live action |
| 29 | ![#29](shots/shot_029_first.jpg) | 0:35.2 · 2.6s | add information: Show the mechanism: AI agents roam a virtua… | Top: Simulation map with agents entering buildings; bottom: … | static (subject moves) | screen recording / screenshot |
| 30 | ![#30](shots/shot_030_first.jpg) | 0:37.7 · 0.7s | add information: Show the mechanism: AI agents roam a virtua… | Full-frame talking head: Kallaway (black cap, black hoodie, … | smooth move | live action |
| 31 | ![#31](shots/shot_031_first.jpg) | 0:38.5 · 2.6s | add information: Show the mechanism: AI agents roam a virtua… | Top: screen recording of the Simulation UI with a prompt pan… | static | screen recording / screenshot |
| 32 | ![#32](shots/shot_032_first.jpg) | 0:41.0 · 2.5s | add information: Show the mechanism: AI agents roam a virtua… | Full-frame talking head: Kallaway (black cap, black hoodie, … | handheld shake | live action |
| 33 | ![#33](shots/shot_033_first.jpg) | 0:43.5 · 1.2s | add information: Show the mechanism: AI agents roam a virtua… | Top: Simulation UI with running log panel; bottom: Kallaway. | static | screen recording / screenshot |
| 34 | ![#34](shots/shot_034_first.jpg) | 0:44.7 · 0.4s | add information: Show the mechanism: AI agents roam a virtua… | Top: black frame "THE SIMULATION" with a point of light; bot… | static (subject moves) | film / TV footage |
| 35 | ![#35](shots/shot_035_first.jpg) | 0:45.1 · 5.7s | add information: Show the mechanism: AI agents roam a virtua… | Top: South Park school bus with a red-haired woman, episode … | static (subject moves) | film / TV footage |
| 36 | ![#36](shots/shot_036_first.jpg) | 0:50.8 · 0.8s | add information: Show the mechanism: AI agents roam a virtua… | Full-frame talking head: Kallaway (black cap, black hoodie, … | smooth move | live action |
| 37 | ![#37](shots/shot_037_first.jpg) | 0:51.6 · 4.3s | show evidence: Capabilities: full automated episode, custom … | Top: Simulation map with a settings overlay panel (cast, pro… | static | screen recording / screenshot |
| 38 | ![#38](shots/shot_038_first.jpg) | 0:56.0 · 1.8s | show evidence: Capabilities: full automated episode, custom … | Full-frame talking head: Kallaway (black cap, black hoodie, … | smooth move | live action |
| 39 | ![#39](shots/shot_039_first.jpg) | 0:57.8 · 0.9s | show evidence: Capabilities: full automated episode, custom … | Top: South Park-style Harrison Ford avatar (insert-anyone de… | static (subject moves) | AI-generated video |
| 40 | ![#40](shots/shot_040_first.jpg) | 0:58.7 · 1.0s | show evidence: Capabilities: full automated episode, custom … | Top: South Park-style Marc Andreessen avatar; bottom: Kallaw… | static | AI-generated video |
| 41 | ![#41](shots/shot_041_first.jpg) | 0:59.6 · 2.9s | show evidence: Capabilities: full automated episode, custom … | Full-frame talking head: Kallaway (black cap, black hoodie, … | smooth move | live action |
| 42 | ![#42](shots/shot_042_first.jpg) | 1:02.6 · 2.8s | turn: Complication: real but they do not own the IP; origina… | Top: South Park school bus with STOP sign; bottom: Kallaway. | static (subject moves) | film / TV footage |
| 43 | ![#43](shots/shot_043_first.jpg) | 1:05.4 · 0.3s | turn: Complication: real but they do not own the IP; origina… | Top: South Park school bus close; bottom: Kallaway. | smooth move | film / TV footage |
| 44 | ![#44](shots/shot_044_first.jpg) | 1:05.7 · 1.5s | turn: Complication: real but they do not own the IP; origina… | Full-frame talking head: Kallaway (black cap, black hoodie, … | smooth move | live action |
| 45 | ![#45](shots/shot_045_first.jpg) | 1:07.2 · 1.5s | turn: Complication: real but they do not own the IP; origina… | Top: screenshot of the Fable paper tweet "Announcing our pap… | static | screen recording / screenshot |
| 46 | ![#46](shots/shot_046_first.jpg) | 1:08.7 · 1.6s | turn: Complication: real but they do not own the IP; origina… | Full-frame talking head: Kallaway (black cap, black hoodie, … | smooth move | live action |
| 47 | ![#47](shots/shot_047_first.jpg) | 1:10.3 · 2.5s | turn: Complication: real but they do not own the IP; origina… | Top: tweet screenshot from The Simulation account about seve… | smooth move | 3D render |
| 48 | ![#48](shots/shot_048_first.jpg) | 1:12.8 · 2.8s | deliver the conclusion: Conclusion: this will change animate… | Full-frame talking head: Kallaway (black cap, black hoodie, … | handheld shake | live action |
| 49 | ![#49](shots/shot_049_first.jpg) | 1:15.6 · 0.8s | deliver the conclusion: Conclusion: this will change animate… | Full-frame talking head: Kallaway (black cap, black hoodie, … | smooth move | live action |
| 50 | ![#50](shots/shot_050_first.jpg) | 1:16.5 · 1.7s | deliver the conclusion: Conclusion: this will change animate… | Top: South Park town with "THE SIMULATION" title card; botto… | static | film / TV footage |
| 51 | ![#51](shots/shot_051_first.jpg) | 1:18.2 · 1.0s | deliver the conclusion: Conclusion: this will change animate… | Full-frame talking head: Kallaway (black cap, black hoodie, … | smooth move | live action |

## Cast, scenes and props

- **Visual style**: Flat 2D South Park cutout look and flat UI screen recordings on top; live-action studio talking head on bottom/full frame; soft key, dark moody set with warm practicals.

| Id | Name | Kind | Look | Role | Voice | Shots |
|---|---|---|---|---|---|---|
| A | Kane Kallaway | person | Black baseball cap, black hoodie/tee with skull graphic, dark shelving background with warm lights | narrator on camera | fast upbeat male explainer | #1, #3, #5, #8, #12 |
| B | South Park kids | cartoon character | Stan, Kyle, Cartman, Kenny in flat construction-paper style | subject of the story | none | #4, #9, #13–#15 |

- Character consistency: Kane Kallaway, South Park kids appear across multiple shots; lock an anchor image first and feed it as reference in later shots

**Scenes**

| Scene | Where | When | Set / light | Shots |
|---|---|---|---|---|
| S1 | Home studio set | n/a | dark bookshelf, warm practicals | #1, #3, #5, #8, #12 |
| S2 | South Park town | daytime snow | flat paper cutout town | #6, #7, #16–#19 |

**Props / products / logos**

- Fable "The Simulation" UI (shots #11, #27, #29, #31, #33, #37): top-down map, prompt panel
- Fable tweet (shots #45, #47): paper announcement

## Camera and lighting

- Framing: shot size close-up 91%, extreme close-up 9%; camera angle eye level; subject is a face (shot size from face height)
- Camera: moving camera (gimbal / handheld pan) 78%, handheld 22%; typical move push-in
- Lighting: soft front key, warm background practicals (image reading; pixel measurements in the fold below)
- Grade: natural (close to the original colours); normal saturation, normal contrast, normal blacks, overall neutral
- Format: talking head (face as subject 100%, objects / hands as subject 0%, handheld 100%); image readers: news explainer, split-screen voiceover

<details class="ref"><summary>Per-item measurements and image readings (22)</summary>

| Aspect | Item | Verdict | Sources |
|---|---|---|---|
| Framing | shot size | close-up | measured; agent review: medium close-up |
| Framing | camera angle | eye level | agent review |
| Framing | composition | centred, 9:16 | agent review |
| Camera | camera support | tripod | measured: moving camera (gimbal / handheld pan); agent review |
| Camera | lens | camera portrait lens | agent review |
| Camera | speed | normal | agent review |
| Camera | set-ups / locations | Locked-off front camera, medium close-up; split screen 9:16 with b-roll on top half | agent review |
| Camera | likely gear | mirrorless camera on tripod, shallow depth of field | agent review |
| Lighting | location | indoor studio set | agent review |
| Lighting | key light | front-left soft key | agent review |
| Lighting | soft / hard | soft light (wide lit-to-shadow ramp) | measured; agent review: soft |
| Lighting | fill | low fill, dark shadows | agent review |
| Lighting | rim / backlight | warm background practicals | agent review |
| Lighting | catchlight | softbox | agent review |
| Lighting | practicals | warm lamps and LED strips behind | agent review |
| Lighting | colour temperature | warm (about 3000–4000K) | measured; agent review: warm background, neutral face |
| Lighting | lighting set-up | soft key plus warm practical background | agent review |
| Lighting | overall lighting | soft front key, warm background practicals | agent review |
| Grade | colour grade | natural (close to the original colours) | measured; agent review: dark moody, warm-teal |
| Grade | overall grade | dark warm, high contrast | agent review |
| Editing | editing style | jump cuts every ~1.5 s, b-roll in top half, word-by-word yellow captions at the split line, pop SFX on labels | agent review |
| Format | video format | news explainer, split-screen voiceover | measured: talking head; agent review |

- Note: lighting ratio, soft / hard, colour temperature and shot size are measured on the subject's pixels (the face when there is one, otherwise the in-focus region, which is an estimate); platform transcodes crush the shadows, so hardness and fill read conservative; camera angle, light source, catchlight and rim light follow the image readers. Where measurement and readers disagree, both are listed.

</details>

## Packaging layer (subtitles / styled text / stickers / sound-effect hits)

- 136 subtitle lines (middle/top, up to 7 rows): yellow text, red outline, keywords highlighted in black, line height 3.0%; entrance: hard in×98, scale pop×7, fade in×6, type-on×4; keywords change colour as they are spoken
- styled text ×3 (large size, multi-colour / gradient, thick outline, red fill): "SOUTHPARK", "Nr", "STOP"
- text label ×79 (2 of them follow an object): "FABLE", "STC", "SOUTH PARK EL", "STOP", "MENTARY", "R-1" …
- counter ×2: "11", "111"
- SFX hits on: text label in ×1, subtitle in ×1
- Placed by spoken line ×11 (with new wording they follow the line, not the old second): text label "SOUTH PARK EL" → 0.3s before "South Park.", on "southpark", styled text "SOUTHPARK" → 0.7s into "South Park.", on "southpark", text label "SOUTH PARK" → 0.5s before "South Park charact", on "southpark" …

<details class="ref"><summary>text timeline (120 rows)</summary>

| Time | Kind | Text | Style | In / out | SFX |
|---|---|---|---|---|---|
| 0.00–0.40s | subtitle | This is gonna | yellow text, red outline, line height 3.8% (about 72px) | hard out | — |
| 0.40–0.90s | subtitle | blow your mind. | yellow text, red outline, line height 3.0% (about 59px) | hard in / hard out | — |
| 0.90–1.50s | subtitle | This company | yellow text, red outline, line height 3.8% (about 74px) | hard in / hard out | — |
| 1.50–1.60s | text label | FABLE | grey text, white outline, black box, line height 18.4% (about 353px) | hard in / hard out | pop |
| 2.00–2.50s | subtitle | figured out | yellow text, red outline, line height 3.4% (about 65px) | hard in / hard out | — |
| 2.00–3.10s | text label | STC | red text, red outline, line height 3.3% (about 63px) | hard out | — |
| 2.50–3.80s | subtitle | how to use A.I. | yellow text, red outline, keywords highlighted in black, line height 3.0% (about 57px) | hard in / hard out | — |
| 3.50–4.20s | text label | SOUTH PARK EL | yellow text, bold, line height 2.6% (about 50px) | hard in / hard out | — |
| 3.50–4.20s | text label | STOP | red text, red outline, yellow box, keywords highlighted in red, line height 3.0% (about 58px) | hard in / hard out | — |
| 3.80–5.50s | subtitle | South Park. | yellow text, red outline, line height 3.0% (about 57px) | hard in / hard out | — |
| 4.00–5.50s | subtitle · follows an object | Fable's AI version | yellow text, red box, line height 3.8% (about 72px) | pop / hard out | — |
| 4.50–4.60s | text label | MENTARY | black text, yellow outline, line height 2.5% (about 48px) | hard in / hard out | — |
| 4.50–4.60s | text label | R-1 | black text, line height 2.4% (about 46px) | hard in / hard out | — |
| 4.50–5.50s | styled text | SOUTHPARK | black text, yellow outline, keywords highlighted in black, line height 5.5% (about 106px) | slide in / hard out | — |
| 5.50–5.80s | subtitle | But here's | yellow text, red outline, line height 3.8% (about 72px) | hard in / hard out | — |
| 5.80–6.30s | subtitle | what's crazy... | yellow text, red outline, line height 3.8% (about 74px) | hard in / hard out | — |
| 6.30–6.90s | text label | SOUTH PARK ELEMENTARY | black text, blue outline, blue box, line height 3.3% (about 63px) | hard in / hard out | — |
| 6.30–6.90s | subtitle | This isn't some | yellow text, red outline, grey box, keywords highlighted in black, line height 3.0% (about 57px) | hard in / hard out | — |
| 6.90–8.40s | subtitle | Garrison:Today, students, we're going to | yellow text, black box, keywords highlighted in yellow, line height 1.5% (about 28px) | hard in / hard out | — |
| 6.90–8.40s | subtitle | shitty A.I. version. | yellow text, red outline, line height 3.3% (about 63px) | hard in / hard out | — |
| 8.40–9.00s | subtitle | It's actually | yellow text, red outline, line height 3.8% (about 72px) | hard in / hard out | — |
| 9.00–9.40s | subtitle | funny. | yellow text, red outline, line height 4.0% (about 76px) | hard in / hard out | — |
| 9.00–9.10s | text label | O | grey text, keywords highlighted in black, line height 1.0% (about 20px) | hard in / hard out | — |
| 9.40–11.00s | subtitle | (Mocking) | white text, line height 1.7% (about 33px) | hard in / hard out | — |
| 9.40–11.00s | text label | by myself! | yellow text, yellow outline, line height 1.5% (about 28px) | hard in / hard out | — |
| 9.50–9.60s | subtitle | And they didn't just make | yellow text, red outline, keywords highlighted in black, line height 3.3% (about 63px) | hard in / hard out | — |
| 10.00–11.00s | subtitle | one episode, | yellow text, red outline, line height 2.9% (about 56px) | hard out | — |
| 11.00–11.50s | subtitle | THE | grey text, keywords highlighted in white, line height 2.4% (about 46px) | hard in / hard out | — |
| 11.00–11.50s | text label | SIMULATION | white text, line height 3.5% (about 68px) | hard in / hard out | — |
| 11.00–11.50s | text label | LOAD LAST SAYE | grey text, keywords highlighted in white, line height 1.2% (about 24px) | hard in / hard out | — |
| 11.00–11.50s | text label | SOUTH ⏎ ARK | black text, line height 7.5% (about 143px) | hard in / hard out | — |
| 11.00–11.50s | text label | NEW SIMULATION | white text, line height 1.3% (about 26px) | hard in / hard out | — |
| 11.00–11.50s | subtitle | EDIT SCENE | blue text, line height 1.2% (about 24px) | hard in / hard out | — |
| 11.00–11.50s | subtitle | they built | yellow text, red outline, line height 3.1% (about 60px) | hard in / hard out | — |
| 11.50–12.60s | subtitle | Dean | grey text, grey outline, line height 1.2% (about 24px) | hard in / hard out | — |
| 11.50–12.00s | subtitle | an engine | yellow text, red outline, line height 3.4% (about 65px) | hard in / hard out | — |
| 11.60–12.10s | subtitle | that can make | yellow text, red outline, line height 2.5% (about 48px) | hard in / hard out | — |
| 12.50–14.00s | subtitle | unlimited episodes | yellow text, red outline, grey box, line height 2.7% (about 52px) | hard out | — |
| 13.00–13.10s | subtitle | Randy | blue text, line height 1.2% (about 24px) | hard in / hard out | — |
| 13.80–14.60s | subtitle | Woman2 | blue text, line height 1.1% (about 21px) | hard in / hard out | — |
| 14.00–14.50s | subtitle | of any | yellow text, red outline, line height 3.5% (about 68px) | hard in / fade out | — |
| 14.50–15.60s | subtitle | animated show. | yellow text, red outline, grey box, keywords highlighted in black, line height 2.9% (about 55px) | hard out | — |
| 15.00–15.10s | subtitle | Dean | orange text, black box, line height 1.0% (about 20px) | hard in / hard out | — |
| 15.50–16.30s | subtitle | It's insane. | yellow text, red outline, line height 3.4% (about 65px) | pop / hard out | — |
| 16.30–16.90s | subtitle | So they started by | yellow text, red outline, grey box, keywords highlighted in black, line height 3.4% (about 66px) | hard in / hard out | — |
| 16.90–17.50s | subtitle | taking images | yellow text, red outline, grey box, keywords highlighted in black, line height 3.6% (about 69px) | hard in / shrink out | — |
| 17.50–18.50s | subtitle | of 1200 | yellow text, red outline, line height 3.2% (about 62px) | slide out | — |
| 18.00–19.10s | text label · follows an object | SOUTH ⏎ PARK | black text, grey outline, line height 9.6% (about 184px) | pop / hard out | — |
| 18.50–18.60s | text label | PARK | black text, brown outline, line height 9.8% (about 189px) | hard in / hard out | — |
| 18.50–19.50s | subtitle | South Park characters | yellow text, red outline, keywords highlighted in black, line height 2.7% (about 52px) | slide out | — |
| 19.20–19.60s | text label | MEN | cyan text, line height 1.2% (about 24px) | pop / hard out | — |
| 19.30–19.60s | text label | WOMEN | white text, line height 1.4% (about 27px) | hard in / hard out | — |
| 19.50–20.50s | subtitle | and 600 | yellow text, red outline, line height 3.2% (about 61px) | slide out | — |
| 20.00–20.60s | text label | SOUTH ⏎ PARK | black text, grey outline, line height 3.5% (about 67px) | hard in / hard out | — |
| 20.00–20.60s | text label | SOUTH PARK ELEMENTARY | black text, blue box, line height 3.5% (about 68px) | hard in / hard out | — |
| 20.50–21.60s | subtitle | background scenes. | yellow text, red outline, keywords highlighted in black, line height 3.1% (about 59px) | hard out | — |
| 21.50–22.50s | subtitle | and they used them to | yellow text, red outline, line height 3.0% (about 57px) | type-on | — |
| 22.50–23.70s | subtitle | train an A.I. model. | yellow text, red outline, line height 3.2% (about 61px) | hard out | — |
| 23.50–23.60s | subtitle | AI model for cr ⏎ new backgro | yellow text, line height 3.2% (about 61px) | hard in / hard out | — |
| 23.50–24.30s | subtitle | This allowed them | yellow text, red outline, grey box, line height 3.0% (about 57px) | fade in / hard out (bounces / changes colour midway) | — |
| 24.00–27.90s | text label | AI generated | yellow text, red outline, line height 4.7% (about 90px) | pop / hard out (bounces / changes colour midway) | — |
| 24.30–25.80s | subtitle | combinations | yellow text, red outline, line height 2.7% (about 52px) | slide out | — |
| 25.90–26.90s | subtitle | of new characters | yellow text, red outline, grey box, keywords highlighted in brown, line height 2.9% (about 55px) | hard in / hard out | — |
| 26.90–27.90s | subtitle | and new scenes. | yellow text, red outline, grey box, keywords highlighted in black, line height 2.9% (about 55px) | hard in / hard out | — |
| 27.90–28.80s | subtitle | Then they built this | yellow text, red outline, line height 3.0% (about 59px) | hard in / hard out | — |
| 28.80–29.50s | subtitle | virtual world | yellow text, red outline, line height 3.0% (about 57px) | hard in / hard out | — |
| 28.80–29.70s | subtitle | Once upon a time, in 8 small town called | grey text, keywords highlighted in grey, line height 1.5% (about 29px) | hard in / hard out | — |
| 28.80–29.70s | text label | with psychic powers or the comeback | grey text, bold, line height 1.2% (about 24px) | hard in / hard out | — |
| 29.50–30.50s | subtitle | the characters | yellow text, red outline, keywords highlighted in black, line height 2.7% (about 52px) | hard out | — |
| 29.70–31.10s | subtitle | Once upon a time, in a small town called | grey text, keywords highlighted in grey, line height 1.4% (about 27px) | hard in | — |
| 29.90–30.10s | text label | happen.No,It's not abouta little girl | green text, bold, line height 1.5% (about 28px) | — | — |
| 30.00–30.60s | text label | YM | blue text, keywords highlighted in blue, line height 1.0% (about 19px) | fade in | — |
| 30.00–30.10s | text label | Once upon a time, in a small town called | grey text, line height 1.4% (about 27px) | — | — |
| 30.50–30.60s | text label | RAND | blue text, bold, line height 0.9% (about 18px) | hard in / hard out | — |
| 30.50–30.60s | text label | smalltown called | grey text, keywords highlighted in grey, bold, line height 1.5% (about 28px) | hard out | — |
| 30.50–31.80s | subtitle | are A.I. bots | yellow text, red outline, line height 2.6% (about 50px) | hard in / hard out | — |
| 31.00–31.10s | text label | Mer | grey text, keywords highlighted in blue, line height 0.7% (about 13px) | hard in / hard out | — |
| 31.00–31.10s | text label | ARSH | blue text, line height 1.1% (about 21px) | hard in / hard out | — |
| 31.00–31.10s | subtitle | tour of Elvis,for which I have some | grey text, line height 1.8% (about 35px) | hard in / hard out | — |
| 31.00–31.10s | text label | Stotch | blue text, grey outline, line height 0.9% (about 18px) | hard in / hard out | — |
| 31.40–31.80s | text label | his | grey text, white outline, line height 1.0% (about 20px) | hard in / slide out | — |
| 31.50–31.60s | subtitle | happeh.No.It's not about a little gir | grey text, keywords highlighted in grey, line height 1.8% (about 35px) | hard in / hard out | — |
| 31.50–31.60s | text label | tickets left if you're i | cyan text, bold, line height 1.5% (about 28px) | hard in / hard out | — |
| 31.50–34.10s | subtitle | you ⏎ with psychic powers or-the comebac | grey text, keywords highlighted in grey, line height 1.4% (about 27px) | fade out | — |
| 32.00–32.10s | text label | Black | grey text, line height 0.8% (about 15px) | hard in / hard out | — |
| 32.00–32.10s | text label | South Park, weird shit started to ⏎ happ | grey text, keywords highlighted in white, line height 1.5% (about 28px) | hard in / hard out | — |
| 32.00–32.10s | subtitle | that can freely roam | yellow text, red outline, keywords highlighted in black, line height 3.1% (about 60px) | hard in / hard out | — |
| 32.50–33.30s | subtitle | around the map | yellow text, red outline, grey box, keywords highlighted in black, line height 3.4% (about 66px) | hard out | — |
| 33.00–33.10s | styled text | Nr | grey text, grey outline, keywords highlighted in blue, line height 0.6% (about 12px) | hard in / hard out | — |
| 33.30–33.90s | subtitle | and interactd | yellow text, red outline, line height 2.5% (about 48px) | hard in / hard out | — |
| 33.50–33.60s | text label | MA | grey text, line height 0.5% (about 11px) | hard in / hard out | — |
| 33.90–34.40s | subtitle | with each other. | yellow text, red outline, grey box, keywords highlighted in black, line height 3.0% (about 59px) | hard in / hard out | — |
| 34.00–34.10s | text label | Parl | grey text, white outline, line height 1.3% (about 26px) | hard in / hard out | — |
| 34.00–34.10s | subtitle | happen.No. | brown text, keywords highlighted in grey, line height 1.7% (about 33px) | hard in / hard out | — |
| 34.40–34.90s | subtitle | an episode, | yellow text, red outline, line height 3.5% (about 68px) | hard in / shrink out | — |
| 35.00–35.60s | subtitle · follows an object | Marsh | grey text, blue outline, gradient, line height 1.4% (about 26px) | pop / hard out | — |
| 35.00–35.10s | text label | Letme | grey text, keywords highlighted in white, line height 1.8% (about 35px) | hard in / hard out | — |
| 35.00–35.10s | text label | showy | grey text, keywords highlighted in white, line height 1.3% (about 26px) | hard in / hard out | — |
| 35.00–35.10s | text label | OL | grey text, line height 0.9% (about 17px) | hard in / hard out | — |
| 35.00–35.10s | subtitle | they enter | yellow text, red outline, line height 3.4% (about 66px) | hard in / hard out | — |
| 35.20–36.30s | subtitle | a high level | red text, yellow outline, line height 2.9% (about 55px) | hard in / hard out | — |
| 35.50–35.60s | subtitle | 00 | white text, line height 0.9% (about 18px) | hard in / hard out | — |
| 36.00–37.10s | subtitle | of what should heppen. | grey text, grey outline, line height 1.2% (about 22px) | hard in | — |
| 36.00–37.70s | subtitle · follows an object | Stotch | grey text, line height 1.5% (about 28px) | hard in / hard out | — |
| 36.30–37.00s | subtitle | prompt of what | yellow text, red outline, grey box, keywords highlighted in black, line height 3.1% (about 60px) | hard in / hard out | — |
| 37.00–37.20s | subtitle | to happen. | yellow text, red outline, line height 3.2% (about 61px) | hard in / hard out | — |
| 37.50–38.50s | subtitle | In this example, | yellow text, red outline, line height 3.6% (about 68px) | type-on / hard out | — |
| 38.00–38.20s | counter | 11 | grey text, grey outline, line height 1.0% (about 20px) | hard in / hard out | — |
| 38.50–40.60s | subtitle | Welcome to the show runner subroutine. T | grey text, line height 1.2% (about 24px) | hard in | — |
| 38.50–40.10s | subtitle | RANDY MARSA | blue text, line height 1.3% (about 26px) | hard in / fade out | — |
| 38.50–38.90s | subtitle | an evil | yellow text, red outline, line height 3.2% (about 61px) | hard in / hard out | — |
| 38.90–39.60s | subtitle | corporation | yellow text, red outline, line height 3.2% (about 61px) | hard in | — |
| 40.00–41.00s | subtitle | robot pig. | red text, yellow outline, line height 3.8% (about 73px) | hard in / hard out | — |
| 40.50–40.60s | subtitle | RANDY MAASH | blue text, line height 1.2% (about 24px) | hard in / hard out | — |
| 41.00–41.50s | subtitle | But it could be | yellow text, red outline, line height 3.2% (about 61px) | hard in / hard out | — |
| 41.50–42.50s | subtitle | any storyline with | yellow text, red outline, line height 3.5% (about 68px) | hard in / hard out | — |
| 42.50–43.50s | subtitle | any of the characters. | yellow text, red outline, line height 3.0% (about 59px) | hard in / hard out | — |
| 43.50–44.30s | subtitle | suitable title for the story you are abo | grey text, line height 1.2% (about 24px) | hard in / hard out | — |
| 43.50–44.30s | subtitle | SIMULATE STORY | blue text, line height 1.3% (about 26px) | hard in / hard out | — |
| 43.50–43.60s | subtitle | Then they run it.. | yellow text, red outline, grey box, keywords highlighted in black, line height 3.0% (about 57px) | hard in / hard out | — |

</details>

| Time | Layer | Spoken line |
|---|---|---|
| 3.50s | text label "SOUTH PARK EL" | 0.3s before "South Park.", on "southpark" |
| 4.50s | styled text "SOUTHPARK" | 0.7s into "South Park.", on "southpark" |
| 18.00s | text label "SOUTH PARK" | 0.5s before "South Park charact", on "southpark" |
| 18.50s | text label "PARK" | 0.0s into "South Park charact", on "park" |
| 20.00s | text label "SOUTH PARK" | 0.5s after "South Park charact", on "southpark" |
| 33.00s | styled text "Nr" | 0.5s into "around the map" |
| 38.00s | counter "11" | 0.8s after "to happen." |
| 49.00s | styled text "STOP" | 0.5s into "by A.I." |
| 76.50s | text label "SIMULATION" | 0.5s before "The Simulation.", on "simulation" |
| 77.50s | text label "NEW SIMULATION" | 0.5s into "The Simulation.", on "simulation" |
| 77.80s | counter "111" | 0.8s into "The Simulation." |

- Remake: import `packaging/subtitles.srt` into your editor and replace the words; styled version in `packaging/overlays.ass`

## Sound

**Voice**

- Source: TTS voice-over
- Remake: TTS voice-over: CapCut text-to-speech or another TTS tool, with a similar voice and pace

**Music**

- Tempo: 167 BPM; F major; ending: ends before the video
- Source: to confirm
- Remake: The original track leans stock library music: search a library by BPM / mood / key for a similar track, or generate a royalty-free track in a similar style with AI

**Sound effects** (4 hits, 3 distinct sounds)

| Sound | Listen | Type | Times used | At | On screen |
|---|---|---|---|---|---|
| F1 | [listen](sfx/sfx_01.wav) | pop | 1 | 1.5s | text label "FABLE" appears |
| F2 | [listen](sfx/sfx_02.wav) | pop | 2 | 30.2s, 68.7s | subtitle "But they do have" appears |
| F3 | [listen](sfx/sfx_03.wav) | click | 1 | 32.3s | — |

- Remake: play each sound, find a similar one in your editor's library and place it at the times under “At”

**Listen to the tracks**

- voice: [stems/vocals.wav](stems/vocals.wav)
- music: [stems/music.wav](stems/music.wav)

<details class="ref"><summary>Sound measurements and evidence</summary>

![audio](audio.png)

- Loudness -17.2 dBFS, peak -1.0 dBFS
- sound runs across cuts, laid in post as one bed (background changes 7.0dB at cuts vs 6.7dB within shots)
- Voice on 64% of the duration, pitch about 186.9Hz
- Voice source: TTS voice-over (TTS voice-over 64%, human recording 27%, native dialogue from the AI video model 9%)
  - Voice and background sound run across cuts: the voice-over was laid on separately in post (TTS or a human voice-over)
- tempo may also be 83.4/333.4 BPM; music on 36% of the duration (2.0–76.0s); section changes at 8.0s, 14.5s, 21.5s, 46.5s, 54.5s, 66.0s, 71.5s; 18% of cuts land on a beat (chance: about 14%)
- Music source: to confirm (stock library music 60%, AI-generated music 20%, well-known song 20%)
  - The music is a bed under the picture: in a regular video the bed usually comes from a stock library (prior)
  - The voice is speech / narration, not singing (sustained-pitch ratio 0.08): a regular "voice-over + music bed" video
  - Nothing about this track beyond the format prior and weak cues like the ending (no source heard, no platform music tag): source to confirm; an AI-generated bed cannot be told from a library bed here
  - How to confirm: Check the music tag on the original Douyin / Xiaohongshu / TikTok post: a song title → existing track; "original sound - @creator" → uploaded by the creator (for music videos, usually an AI song)
  - How to confirm: Run it through Shazam / ACRCloud or another song-ID service: a hit means an existing song

</details>

## Open questions

- Shot #2 (0.4–1.5s): film / TV footage rests on a single image reader (the tools cannot measure this class): film / TV footage is easily confused with AI dramas and self-shot footage, take another look
- Shot #4 (2.0–5.5s): film / TV footage rests on a single image reader (the tools cannot measure this class): film / TV footage is easily confused with AI dramas and self-shot footage, take another look
- Shot #6 (6.3–6.9s): film / TV footage rests on a single image reader (the tools cannot measure this class): film / TV footage is easily confused with AI dramas and self-shot footage, take another look
- Shot #7 (6.9–8.4s): film / TV footage rests on a single image reader (the tools cannot measure this class): film / TV footage is easily confused with AI dramas and self-shot footage, take another look
- Shot #9 (9.4–11.0s): film / TV footage rests on a single image reader (the tools cannot measure this class): film / TV footage is easily confused with AI dramas and self-shot footage, take another look
- Shot #10 (11.0–11.5s): film / TV footage rests on a single image reader (the tools cannot measure this class): film / TV footage is easily confused with AI dramas and self-shot footage, take another look
- Shot #11 (11.5–15.6s): screen recording / screenshot at only 60% confidence, runner-up code / template render
- Shot #13 (16.3–17.6s): film / TV footage rests on a single image reader (the tools cannot measure this class): film / TV footage is easily confused with AI dramas and self-shot footage, take another look
- Shot #14 (17.6–18.1s): film / TV footage rests on a single image reader (the tools cannot measure this class): film / TV footage is easily confused with AI dramas and self-shot footage, take another look
- Shot #15 (18.1–19.6s): film / TV footage rests on a single image reader (the tools cannot measure this class): film / TV footage is easily confused with AI dramas and self-shot footage, take another look
- Shot #16 (19.6–20.0s): film / TV footage rests on a single image reader (the tools cannot measure this class): film / TV footage is easily confused with AI dramas and self-shot footage, take another look
- Shot #17 (20.0–20.6s): film / TV footage rests on a single image reader (the tools cannot measure this class): film / TV footage is easily confused with AI dramas and self-shot footage, take another look
- Shot #18 (20.6–21.1s): film / TV footage rests on a single image reader (the tools cannot measure this class): film / TV footage is easily confused with AI dramas and self-shot footage, take another look
- Shot #19 (21.1–21.6s): film / TV footage rests on a single image reader (the tools cannot measure this class): film / TV footage is easily confused with AI dramas and self-shot footage, take another look
- Shot #22 (23.7–24.6s): 3D render at only 46% confidence, runner-up code / template render
- Shot #23 (24.6–25.8s): Live action / stop motion or AI, to confirm: no AIGC label; 24fps-source marks appear in AI video, stop motion and cinema-camera footage alike
- Shot #24 (25.8–26.9s): Live action / stop motion or AI, to confirm: no AIGC label; 24fps-source marks appear in AI video, stop motion and cinema-camera footage alike
- Shot #25 (26.9–27.9s): Live action / stop motion or AI, to confirm: no AIGC label; 24fps-source marks appear in AI video, stop motion and cinema-camera footage alike
- Shot #27 (28.8–34.4s): 3D render at only 44% confidence, runner-up AI-generated video
- Shot #31 (38.5–41.0s): screen recording / screenshot at only 49% confidence, runner-up code / template render
- Shot #33 (43.5–44.7s): screen recording / screenshot at only 49% confidence, runner-up code / template render
- Shot #34 (44.7–45.1s): film / TV footage rests on a single image reader (the tools cannot measure this class): film / TV footage is easily confused with AI dramas and self-shot footage, take another look
- Shot #35 (45.1–50.8s): film / TV footage rests on a single image reader (the tools cannot measure this class): film / TV footage is easily confused with AI dramas and self-shot footage, take another look
- Shot #39 (57.8–58.7s): Live action / stop motion or AI, to confirm: no AIGC label; 24fps-source marks appear in AI video, stop motion and cinema-camera footage alike
- Shot #40 (58.7–59.6s): Live action / stop motion or AI, to confirm: no AIGC label; 24fps-source marks appear in AI video, stop motion and cinema-camera footage alike
- Shot #42 (62.6–65.4s): film / TV footage rests on a single image reader (the tools cannot measure this class): film / TV footage is easily confused with AI dramas and self-shot footage, take another look
- Shot #43 (65.4–65.7s): film / TV footage rests on a single image reader (the tools cannot measure this class): film / TV footage is easily confused with AI dramas and self-shot footage, take another look
- Shot #45 (67.2–68.7s): screen recording / screenshot at only 49% confidence, runner-up code / template render
- Shot #47 (70.3–72.8s): 3D render at only 45% confidence, runner-up AI-generated video
- Shot #50 (76.5–78.2s): film / TV footage rests on a single image reader (the tools cannot measure this class): film / TV footage is easily confused with AI dramas and self-shot footage, take another look
- No AI listened to the soundtrack (the review covered the picture only): real voice versus TTS is inferred from the waveform; the effects were found on the separated effects track and their types are estimated from the sound. Play the stems and each effect under “Sound” to check
- music source to confirm: most likely stock library music (60%); how to check is under “Sound”

# Part two · Remake plan

Planned for **MiniMax H3 / H3 Max**: ≤15 s per call, several shots per call, takes reference video (3 clips, ≤15 s in all), ≤9 reference images, first / last frame, native sound. Name another model and the split, lengths and prompts are redone for it.

## Remake it yourself: do it in this order

Copy the method and the rhythm, not the pictures: keep what each part does and fill it with your own content and material.

This is a film commentary / film-clip montage. Do the steps in this order; the detail for each is in the matching subsection below. 30% of the time is a talking head; its steps are included.

1. **Write the content**: write yours in the same 6 steps as the original (narrative line under “Content and structure”)
2. **Collect material**: the real material in the picture (live footage, clip from a film / series, screen recording, UI screenshot) needs the original files, listed under “What to prepare”; one reference image per recurring character to lock appearance across shots: Kane Kallaway, South Park kids
3. **Generate**: 4 calls (14 s), several shots each. Each shot gets one source frame for composition (subtitles erased, in `remake/refs/`), the swapped-in people, animals and products get reference images, and the prompt lists the shots in order
4. **Adapt the prompts to your model**: each unit's draft is already laid out in MiniMax H3 / H3 Max's shot, tag and audio format; refine it against the model's prompt guide before generating (or run `rea-video plan <folder> --rewrite-prompts`)
5. **Shoot**: phone held vertical, mostly close-up, eye level; light: three-quarter key + fill (standard set-up) — key from the front-side of the subject, fill light or bounce board on the other side lifting the shadows, key: LED + softbox / umbrella, 45° to the front-side, a little above eye level; grade: natural (close to the original colours) (setups under “Shoot”)
6. **Motion graphics**: have the agent make an editable first version and change the text and pictures on top of it rather than starting from scratch; the first version is only a start, where it differs from the original is under “Code build”
7. **Voice**: the original is TTS voice-over; record it yourself or use TTS; 16 lines with their pace in the script table under “Sound”; delivery per “Acting and emotion”
8. **Edit**: follow the order and lengths in the shot list; the original has 51 shots at 1.6s each; 9 transitions under “Edit”
9. **Subtitles and styled text**: import `packaging/subtitles.srt` and replace the words; timing and style under “Packaging layer”
10. **Music**: find a track at the same tempo and mood (source: to confirm, about 167 BPM, F major)
11. **Sound effects**: 4; place similar ones from a library at the times under “Sound”
12. **Put it together and compare**: hand the shots you made to the agent; it places them on the original timeline, keeps the original where yours are missing, and renders a side-by-side comparison with the original

### What to prepare

- Real files shown in the picture (screenshots, photos, recordings; get the originals):
  - **clip from a film / series** (whole frame): shots #2, #4, #6, #7, #9, #10, #13–#19, #34, #35, #42, #43, #50, 24.9s in all
  - **UI screenshot** (whole frame): shots #11, #29, #31, #33, #37, #45, 16.3s in all
  - **screen recording** (part of the frame x0% y0% w100% h48%): shots #11, 4.1s in all
  - **screen recording** (part of the frame x4% y13% w93% h25%): shots #47, 2.5s in all

### Shoot

Shoot every shot of one scene before moving to the next; within a scene, shoot the wider sizes first and the close-ups last so the lighting is set only once. Leave about 1s of handle at both ends of every take.

**S1**: shots #1, #3, #5, #8, #12, #20, #21, #26, #28, #30, #32, #36, #38, #41, #44, #46, #48, #49, #51 (23.65s on screen); Full-frame talking head: Kallaway (black cap, black hoodie, dark bookshelf set with warm practicals) speaks to camera with hand gestures; word-by-word yellow caption lower third.
- Lighting: soft key plus warm practical background
- Setup close-up · moving camera (gimbal / handheld pan) · pan / track/pull-out/push-in: shots #1, #5, #8, #20, #21, #26, #28, #30, #36, #38, #41, #44, #46, #51, 16.27s on screen, shoot about 44.3s
- Setup close-up · handheld · pan / track/push-in: shots #32, #48, 5.25s on screen, shoot about 9.3s
- Setup extreme close-up · moving camera (gimbal / handheld pan) · pan / track/push-in: shots #3, #12, #49, 2.13s on screen, shoot about 8.1s

### AI generation

**4 generations, 14 s in total**

> ⚠️ G1, G2, G3, G4: the prompts are the tool's drafts, already in MiniMax H3 / H3 Max's layout. Check them against the model's conventions and good prompts for similar shots, then put the finals into `remake/prompts.json`; `rea-video plan` then checks the format.

- **How it is generated**: multi-shot from key frames

| Part | Shots | Time | Length | Prepare |
|---|---|---|---|---|
| G1 | #22–#25 | 23.7–27.9s | generate 5s, trim to 4.3s | reference images |
| G2 | #27 | 28.8–34.4s | 5.6s | reference images |
| G3 | #39, #40 | 57.8–59.6s | generate 4s, trim to 1.9s | reference images |
| G4 | #47 | 70.3–72.8s | generate 4s, trim to 2.5s | reference images |

<details class="ref"><summary>Why it is split this way</summary>

- Grouping: consecutive shots share a call where they fit, ≤10s per call, ≤4 shots; a long stretch is cut at a scene change first
- Inputs: the model also takes reference video, but key frames are used here: one key frame per shot fixes composition and look, swapped-in things get their own images
- Audio: the model can generate action sound effects and ambience along with the picture; voice-over is better done as separate TTS and mixed in, so copy and timing stay editable
- Packaging: the subtitle, text label, styled text on the generated shots is post-production packaging: keep it out of the prompts (erased from source references) and lay it back on from the packaging timeline after generation

</details>

<details><summary>Frames to make first (8)</summary>

When swapping people or products, or switching to shot-by-shot image-to-video, prepare each shot's first frame as below:

| Shot | Role | How | Reference images | Save as |
|---|---|---|---|---|
| #22 | first frame | text-to-image (or low-denoise I2I from source frame) | `shots/shot_022_first.jpg` (source first frame: composition and style reference) | `remake/redrawn/shot022.png` |
| #23 | first frame | text-to-image (or low-denoise I2I from source frame) | `shots/shot_023_first.jpg` (source first frame: composition and style reference) | `remake/redrawn/shot023.png` |
| #24 | first frame | text-to-image (or low-denoise I2I from source frame) | `shots/shot_024_first.jpg` (source first frame: composition and style reference) | `remake/redrawn/shot024.png` |
| #25 | first frame | text-to-image (or low-denoise I2I from source frame) | `shots/shot_025_first.jpg` (source first frame: composition and style reference) | `remake/redrawn/shot025.png` |
| #27 | first frame | text-to-image (or low-denoise I2I from source frame) | `shots/shot_027_first.jpg` (source first frame: composition and style reference) | `remake/redrawn/shot027.png` |
| #39 | first frame | text-to-image (or low-denoise I2I from source frame) | `shots/shot_039_first.jpg` (source first frame: composition and style reference) | `remake/redrawn/shot039.png` |
| #40 | first frame | text-to-image (or low-denoise I2I from source frame) | `shots/shot_040_first.jpg` (source first frame: composition and style reference) | `remake/redrawn/shot040.png` |
| #47 | first frame | text-to-image (or low-denoise I2I from source frame) | `shots/shot_047_first.jpg` (source first frame: composition and style reference) | `remake/redrawn/shot047.png` |

- **#22 first frame (text-to-image (or low-denoise I2I from source frame))**
  - Image prompt: Vertical 9:16. medium close-up, subject in the lower middle of the frame. Top: white slide from the paper video: "AI model for creating new backgrounds" with scene strip; bottom: Kallaway
- **#23 first frame (text-to-image (or low-denoise I2I from source frame))**
  - Image prompt: Vertical 9:16. medium close-up, subject in the lower middle of the frame. Top: AI-generated red-haired South Park-style character with "AI generated" tag; bottom: Kallaway
- **#24 first frame (text-to-image (or low-denoise I2I from source frame))**
  - Image prompt: Vertical 9:16. medium close-up, subject in the lower middle of the frame. Top: AI-generated South Park-style school building with "AI generated" tag; bottom: Kallaway
- **#25 first frame (text-to-image (or low-denoise I2I from source frame))**
  - Image prompt: Vertical 9:16. medium close-up, subject in the lower middle of the frame. Top: AI-generated South Park-style office interior with "AI generated" tag; bottom: Kallaway
- **#27 first frame (text-to-image (or low-denoise I2I from source frame))**
  - Image prompt: Vertical 9:16. medium close-up, subject in the lower middle of the frame, camera push-in. Top: Simulation top-down map, agents roaming roads; bottom: Kallaway
- **#39 first frame (text-to-image (or low-denoise I2I from source frame))**
  - Image prompt: Vertical 9:16. medium close-up, subject in the lower middle of the frame. Top: South Park-style Harrison Ford avatar (insert-anyone demo); bottom: Kallaway
- **#40 first frame (text-to-image (or low-denoise I2I from source frame))**
  - Image prompt: Vertical 9:16. medium close-up, subject centred in frame. Top: South Park-style Marc Andreessen avatar; bottom: Kallaway
- **#47 first frame (text-to-image (or low-denoise I2I from source frame))**
  - Image prompt: Vertical 9:16. medium close-up, subject in the lower middle of the frame, camera push-in. Top: tweet screenshot from The Simulation account about seven original shows; bottom: Kallaway

</details>

<details><summary>G1 · shots #22–#25 · 4.3s</summary>

- reference images: source frames of shots #22, #23, #24, #25 (subtitles erased)

Draft prompt (in MiniMax H3 / H3 Max's layout; check it and put the final into remake/prompts.json before generating):

```text
integrated_multimodal_description: Generate the shots below in order in one go, hard cuts between them; each shot takes composition, size and camera from its source frame image. Vertical 9:16; three-quarter key + fill, soft light, warm tones, background sharp.
[Shot 1] Top: white slide from the paper video: "AI model for creating new backgrounds" with scene strip; bottom: Kallaway. (composition: <Picture 1>)
[Shot 2] At 00:00.959, the camera cuts to: Top: AI-generated red-haired South Park-style character with "AI generated" tag; bottom: Kallaway. (composition: <Picture 2>)
[Shot 3] At 00:02.085, the camera cuts to: Top: AI-generated South Park-style school building with "AI generated" tag; bottom: Kallaway. (composition: <Picture 3>)
[Shot 4] At 00:03.211, the camera cuts to: Top: AI-generated South Park-style office interior with "AI generated" tag; bottom: Kallaway. (composition: <Picture 4>)
overall_soundscape: Only the natural sounds of the actions on screen.
non_diegetic_music: N/A
```

</details>

<details><summary>G2 · shots #27 · 5.6s</summary>

- reference images: source frames of shots #27 (subtitles erased)

Draft prompt (in MiniMax H3 / H3 Max's layout; check it and put the final into remake/prompts.json before generating):

```text
integrated_multimodal_description: Generate the shots below in order in one go, hard cuts between them; each shot takes composition, size and camera from its source frame image. Vertical 9:16; three-quarter key + fill, soft light, warm tones, background sharp.
[Shot 1] Top: Simulation top-down map, agents roaming roads; bottom: Kallaway. (composition: <Picture 1>)
overall_soundscape: Only the natural sounds of the actions on screen.
non_diegetic_music: N/A
```

</details>

<details><summary>G3 · shots #39, #40 · 1.9s</summary>

- reference images: source frames of shots #39, #40 (subtitles erased)

Draft prompt (in MiniMax H3 / H3 Max's layout; check it and put the final into remake/prompts.json before generating):

```text
integrated_multimodal_description: Generate the shots below in order in one go, hard cuts between them; each shot takes composition, size and camera from its source frame image. Vertical 9:16; three-quarter key + fill, soft light, warm tones, background sharp.
[Shot 1] Top: South Park-style Harrison Ford avatar (insert-anyone demo); bottom: Kallaway. (composition: <Picture 1>)
[Shot 2] At 00:00.918, the camera cuts to: Top: South Park-style Marc Andreessen avatar; bottom: Kallaway. (composition: <Picture 2>)
overall_soundscape: Only the natural sounds of the actions on screen.
non_diegetic_music: N/A
```

</details>

<details><summary>G4 · shots #47 · 2.5s</summary>

- reference images: source frames of shots #47 (subtitles erased)

Draft prompt (in MiniMax H3 / H3 Max's layout; check it and put the final into remake/prompts.json before generating):

```text
integrated_multimodal_description: Generate the shots below in order in one go, hard cuts between them; each shot takes composition, size and camera from its source frame image. Vertical 9:16; three-quarter key + fill, soft light, warm tones, background sharp.
[Shot 1] Top: tweet screenshot from The Simulation account about seven original shows; bottom: Kallaway. (composition: <Picture 1>)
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

- Part 1: shots #11 (11.5–15.6s); #11 use real screen recordings
- Part 2: shots #29 (35.2–37.7s); #29 use real screen recordings
- Part 3: shots #31 (38.5–41.0s); #31 use real screen recordings
- Part 4: shots #33 (43.5–44.7s); #33 use real screen recordings
- Part 5: shots #37 (51.6–56.0s); #37 use real screen recordings
- Part 6: shots #45 (67.2–68.7s); #45 use real screen recordings

Remake assets (all in the report folder; hand them over together with the data below to whoever writes the code, or to an LLM):
- `shots/shot_XXX_first.jpg` / `_last.jpg`: first / last frame of each shot at full size, for layout, type size and margins
- `shots/shot_XXX_strip.jpg`: key frames about every 0.5 s, to follow the animation
- `shots/shot_XXX_elements.jpg` and `_el_NN.jpg` / `_st_NN.jpg` / `_ly_NN.jpg`: full-size crop of every element once settled, numbered as in the motion timeline; redraw shapes from them, cut out icons, logos and illustrations that cannot be redrawn
- `packaging/overlays.ass`, `packaging/timeline.json`: timing, position and colour of the text

How to build the pictures (by the measured picture type):
- UI / document: HTML / CSS cards and layout matched to the frame (radius, shadow, type sizes), elements enter with spring(); a real UI can be screen-recorded
- kinetic type: Word-by-word spring() entrances (offset + scale + opacity), highlight boxes on key words; match font, size and leading from the frame
- vector shapes: SVG shapes + interpolate() / spring() keyframes, positions and timing measured from the frame

| Shot | Time | Build | Picture | Camera | Colours | On-screen text |
|---|---|---|---|---|---|---|
| #11 | 11.5–15.6s | UI / document | Top: screen recording of the Simulation top-down map with tiny agent characters walking; bottom: Kallaway. | static frame, elements move inside it | ground #f5fcfc · #100a0b #665b59 #432f28 #a26f4b · drawn #f2f7f9 #17100e #545056 #edce7d | Randy / It's insane. / ar-tman / Stan / Kyle / Kenny |
| #29 | 35.2–37.7s | UI / document | Top: Simulation map with agents entering buildings; bottom: Kallaway. | static frame, elements move inside it | ground #f2fbfb · #0b0a0c #4f4848 #716462 #372526 · drawn #160f0f #ecf9fa #4b474f #f0d265 | In this example, / SIMULATJON / Che / Showrunner System / Welcome to the show runner subroutine. Try to come up with e / the system with e few of you. |
| #31 | 38.5–41.0s | kinetic type | Top: screen recording of the Simulation UI with a prompt panel; bottom: Kallaway. | static | ground #f2fbfb · #0b0a0c #4c4849 #71605c #3a2526 · drawn #150f10 #f5fcfb #4d4850 | Showrunner System / Welcome to the show runner subroutine. Try to come up with e / the system with a few of your own idess of whst should heppen.. / the system with a few of your own idess of what should heppen. / suitable title for the story you are about / suitable title for the story you are about. |
| #33 | 43.5–44.7s | vector shapes | Top: Simulation UI with running log panel; bottom: Kallaway. | static | ground #f3fafa · #0b0a0c #544e4f #3a2a2b #6f6c76 · drawn #161011 #f5fcfc #534d59 | Showrunner System / eubroutine. Try to come up with e / suitable title for the story you are about to simulate. Next prompt / the / system with a few of your own ideas of what should heppen. / Title |
| #37 | 51.6–56.0s | UI / document | Top: Simulation map with a settings overlay panel (cast, prompt), scroll through UI; bottom: Kallaway. | static | ground #f3fafa · #0a080b #241d2b #6b666d #4b413f · drawn #1d151a #fcfcfc #e7c36d | THE SIMULATIO / THE STMULATIO / HE SIMULATIO / HE STMULATIO / HE STMOLATTO / Edward |
| #45 | 67.2–68.7s | kinetic type | Top: screenshot of the Fable paper tweet "Announcing our paper on Generative TV & Showrunner Agents" over a map video; bottom: Kallaway. | static | ground #0a080b · #f4f8f9 #7a737b #605045 #3c2823 · drawn #fcfcfc #816552 #f2d469 #8db9cb | own the IP. / But they do have / @fablesimulation / Announcing our paper on Generative TV & Showrunner Agents! / Create episodes of TV shows with a prompt - SHOW-1 will write, / animate, direct, voice, edit for you. |

Per-shot motion timeline (measured: positions in % of frame width / height, colours sampled once the element settles; read together with the key-frame strip)

<details class="ref"><summary>Motion #11 11.5–15.6s · 8 events</summary>

![#11 11.5–15.6s](shots/shot_011_strip.jpg)

- Ground #f5fcfc; other main colours #100a0b #665b59 #432f28 #a26f4b; drawn layer #f2f7f9 #17100e #545056 #edce7d
Element crops (numbers match the motion list below; L = the continuously moving layer mid-shot and at the end, S = elements that never move), full-size files in `shots/`:

![#11 11.5–15.6s](shots/shot_011_elements.jpg)

- [crop L1](shots/shot_011_ly_01.jpg) [crop L2](shots/shot_011_ly_02.jpg) · Continuous layer: 50% of the frame moves through the whole shot (x 0%–100%, y 0%–100%), e.g. drifting gradients, particle flow, breathing glow
1. 12.20–15.34s · bottom right (x 69%–93%, y 94%–100%) · appears, unfolds leftward (draw-on / grow / wipe), ease-out · #352320 · [crop](shots/shot_011_el_01.jpg)
2. 12.47–14.14s · bottom right (x 67%–71%, y 79%–89%) · appears, unfolds leftward (draw-on / grow / wipe), ease-out · #7e5344 · [crop](shots/shot_011_el_02.jpg)
3. 13.00–13.54s · middle left (x 7%–22%, y 36%–39%) · disappears, ease-in-out · #6c6166 · [crop](shots/shot_011_el_03.jpg)
4. 14.60–15.40s · top left (x 0%–40%, y 0%–25%) · changes, moves rightward, ease-in-out · #6f656b · text “ar-tman / Edward / Charlie Fink” · [crop](shots/shot_011_el_04.jpg)
5. 14.60–15.40s · middle left (x 0%–40%, y 29%–39%) · appears, ease-in-out · #615d61 · text “Ms. Margeu / Ms.Margeu / Ms. Margeux” · [crop](shots/shot_011_el_05.jpg)
6. 14.74–15.40s · top left (x 9%–29%, y 26%–27%) · appears, slides rightward, ease-in-out · #fdfdfd · text “Meryl Streep” · [crop](shots/shot_011_el_06.jpg)
7. 14.94–15.40s · top right (x 69%–100%, y 4%–11%) · appears, slides leftward, ease-in · #6e6568 · text “Dean” · [crop](shots/shot_011_el_07.jpg)
8. 15.00–15.40s · middle left (x 13%–31%, y 40%–46%) · appears, slides leftward, ease-in · #467585 · [crop](shots/shot_011_el_08.jpg)

</details>

<details class="ref"><summary>Motion #29 35.2–37.7s · 2 events</summary>

![#29 35.2–37.7s](shots/shot_029_strip.jpg)

- Ground #f2fbfb; other main colours #0b0a0c #4f4848 #716462 #372526; drawn layer #160f0f #ecf9fa #4b474f #f0d265
Element crops (numbers match the motion list below; L = the continuously moving layer mid-shot and at the end, S = elements that never move), full-size files in `shots/`:

![#29 35.2–37.7s](shots/shot_029_elements.jpg)

- S1. never moves: shape / text block · x 0%–36%, y 0%–25% · #fdfdfd · text “the system with e few of you. / Title / Prompt” · [crop](shots/shot_029_st_01.jpg)
- S2. never moves: shape / text block · x 56%–98%, y 0%–24% · #fdfdfd · text “SIMULATJON / Che / Marsh” · [crop](shots/shot_029_st_02.jpg)
- S3. never moves: shape / text block · x 0%–82%, y 49%–100% · #090608 · text “a high level / prompt of what / to happen.” · [crop](shots/shot_029_st_03.jpg)
- S4. never moves: shape / text block · x 62%–100%, y 49%–79% · #382c1c · [crop](shots/shot_029_st_04.jpg)
- [crop L1](shots/shot_029_ly_01.jpg) [crop L2](shots/shot_029_ly_02.jpg) · Continuous layer: 15% of the frame moves through the whole shot (x 0%–100%, y 0%–100%), e.g. drifting gradients, particle flow, breathing glow
1. 35.23–36.09s · top (x 0%–100%, y 0%–50%) · changes, moves leftward, ease-in · #706b6e · text “SIMULATJON / Che / Marsh” · [crop](shots/shot_029_el_01.jpg)
2. 35.23–35.63s · bottom right (x 76%–91%, y 82%–100%) · changes, moves rightward, ease-out · #080506 · [crop](shots/shot_029_el_02.jpg)

</details>

<details class="ref"><summary>Motion #31 38.5–41.0s · 2 events</summary>

![#31 38.5–41.0s](shots/shot_031_strip.jpg)

- Ground #f2fbfb; other main colours #0b0a0c #4c4849 #71605c #3a2526; drawn layer #150f10 #f5fcfb #4d4850
Element crops (numbers match the motion list below; L = the continuously moving layer mid-shot and at the end, S = elements that never move), full-size files in `shots/`:

![#31 38.5–41.0s](shots/shot_031_elements.jpg)

- S1. never moves: shape / text block · x 38%–42%, y 52%–55% · #090608 · [crop](shots/shot_031_st_01.jpg)
- S2. never moves: shape / text block · x 44%–53%, y 78%–80% · #7b5d48 · [crop](shots/shot_031_st_02.jpg)
- [crop L1](shots/shot_031_ly_01.jpg) [crop L2](shots/shot_031_ly_02.jpg) · Continuous layer: 12% of the frame moves through the whole shot (x 9%–100%, y 25%–100%), e.g. drifting gradients, particle flow, breathing glow
1. 38.52–38.59s · middle (x 22%–78%, y 34%–45%) · changes, instant · #564a53 · text “RANDY MAASH / Pro tip:Smokinge little something / feel uninspired just talk to folks down.” · [crop](shots/shot_031_el_01.jpg)
2. 39.32–40.12s · bottom right (x 60%–100%, y 75%–100%) · changes, unfolds upward (draw-on / grow / wipe), ease-in-out · #0c0908 · [crop](shots/shot_031_el_02.jpg)

</details>

<details class="ref"><summary>Motion #33 43.5–44.7s · 1 events</summary>

![#33 43.5–44.7s](shots/shot_033_strip.jpg)

- Ground #f3fafa; other main colours #0b0a0c #544e4f #3a2a2b #6f6c76; drawn layer #161011 #f5fcfc #534d59
Element crops (numbers match the motion list below; L = the continuously moving layer mid-shot and at the end, S = elements that never move), full-size files in `shots/`:

![#33 43.5–44.7s](shots/shot_033_elements.jpg)

- [crop L1](shots/shot_033_ly_01.jpg) [crop L2](shots/shot_033_ly_02.jpg) · Continuous layer: 62% of the frame moves through the whole shot (x 0%–100%, y 0%–100%), e.g. drifting gradients, particle flow, breathing glow
1. 43.57–44.44s · bottom right (x 69%–100%, y 82%–100%) · changes, moves leftward, ease-in-out · #100b09 · [crop](shots/shot_033_el_01.jpg)

</details>

<details class="ref"><summary>Motion #37 51.6–56.0s · 7 events</summary>

![#37 51.6–56.0s](shots/shot_037_strip.jpg)

- Ground #f3fafa; other main colours #0a080b #241d2b #6b666d #4b413f; drawn layer #1d151a #fcfcfc #e7c36d
Element crops (numbers match the motion list below; L = the continuously moving layer mid-shot and at the end, S = elements that never move), full-size files in `shots/`:

![#37 51.6–56.0s](shots/shot_037_elements.jpg)

- S1. never moves: shape / text block · x 0%–69%, y 41%–100% · #090608 · text “customization / SIMULATE STORY / to a scene.” · [crop](shots/shot_037_st_01.jpg)
- S2. never moves: shape / text block · x 62%–100%, y 41%–72% · #cb9b54 · [crop](shots/shot_037_st_02.jpg)
- [crop L1](shots/shot_037_ly_01.jpg) [crop L2](shots/shot_037_ly_02.jpg) · Continuous layer: 15% of the frame moves through the whole shot (x 9%–89%, y 19%–100%), e.g. drifting gradients, particle flow, breathing glow
1. 51.70–51.97s · top (x 0%–100%, y 0%–49%) · changes, moves leftward, ease-in-out · #f7eeed · text “THE SIMULATIO / Edward / Elon Musk” · [crop](shots/shot_037_el_01.jpg)
2. 52.50–52.83s · top (x 22%–78%, y 5%–49%) · changes, moves upward, ease-in-out · #222030 · text “Elon Musk / Tom Cruise / MA.ANDREESSEN MA.” · [crop](shots/shot_037_el_02.jpg)
3. 53.17–53.57s · bottom right (x 76%–100%, y 65%–79%) · changes, moves leftward, ease-in-out · #8d614b · [crop](shots/shot_037_el_03.jpg)
4. 53.30–53.83s · bottom right (x 76%–100%, y 84%–100%) · changes, moves leftward, ease-in-out · #4b3620 · [crop](shots/shot_037_el_04.jpg)
5. 53.37–53.90s · top (x 24%–98%, y 5%–36%) · changes, moves rightward, linear · #1e1b33 · text “Elon Musk / Tom Cruise / MA.ANDREESSEN MA.” · [crop](shots/shot_037_el_05.jpg)
6. 54.83–55.90s · bottom right (x 64%–73%, y 91%–100%) · appears, slides upward, ease-in-out · #906d5a · [crop](shots/shot_037_el_06.jpg)
7. 55.50–55.90s · bottom (x 60%–69%, y 92%–100%) · appears, scales up, linear · #916c5a · [crop](shots/shot_037_el_07.jpg)

</details>

<details class="ref"><summary>Motion #45 67.2–68.7s · 4 events</summary>

![#45 67.2–68.7s](shots/shot_045_strip.jpg)

- Ground #0a080b; other main colours #f4f8f9 #7a737b #605045 #3c2823; drawn layer #fcfcfc #816552 #f2d469 #8db9cb
Element crops (numbers match the motion list below; L = the continuously moving layer mid-shot and at the end, S = elements that never move), full-size files in `shots/`:

![#45 67.2–68.7s](shots/shot_045_elements.jpg)

- [crop L1](shots/shot_045_ly_01.jpg) [crop L2](shots/shot_045_ly_02.jpg) · Continuous layer: 50% of the frame moves through the whole shot (x 2%–100%, y 0%–100%), e.g. drifting gradients, particle flow, breathing glow
1. 67.22–67.35s · bottom right (x 78%–93%, y 79%–100%) · changes, moves downward, instant · #090608 · [crop](shots/shot_045_el_01.jpg)
2. 67.55–67.75s · top (x 16%–82%, y 6%–9%) · disappears, moves rightward, linear · #cbcfcf · text “Announcing our paper on Generative TV & Showrunner Agents! / Create episodes of TV shows with a prompt - SHOW-1 will write,” · [crop](shots/shot_045_el_02.jpg)
3. 67.55–67.75s · top (x 56%–71%, y 29%–34%) · disappears, scales up, linear · #817a8d · [crop](shots/shot_045_el_03.jpg)
4. 67.55–67.75s · middle (x 2%–98%, y 48%–50%) · changes, ease-in-out · #8f8c8d · text “own the IP.” · [crop](shots/shot_045_el_04.jpg)

</details>

### Film / TV source

- These shots are cut from existing films or series: find the same clips in the source and cut them; rights belong to the studio and commercial use needs a licence. Without the source, shoot them yourself with the same shot size, camera setup and lighting, or approximate them with AI

- 0.4–1.5s 1 shot
- 2.0–5.5s 1 shot
- 6.3–8.4s 2 shots
- 9.4–11.5s 2 shots
- 16.3–21.6s 7 shots
- 44.7–50.8s 2 shots
- 62.6–65.7s 2 shots
- 76.5–78.2s 1 shot

### Acting and emotion

In a prompt, describe the visible expression and movement rather than words like “happy” or “sad”, and keep it smaller rather than bigger (strong emotion words tend to give mask faces and forced smiles); get the expression right in the first frame; for shots with lines, make the voice with its delivery first and let the picture act to it. For generated shots the Face and Movement below are already in the generation-unit prompts.

<details class="ref"><summary>all 19 shots</summary>

| Shot | Who | Emotion (strength) | Face | Movement / change | Delivery | How to get it |
|---|---|---|---|---|---|---|
| #1 | Kallaway | excited (medium) | eyes wide, raised brows, direct look to camera, mouth animated | head tilts, open-palm hand gestures at chest height | fast, upbeat explainer delivery | actor plays it |
| #3 | Kallaway | excited (medium) | eyes wide, raised brows, direct look to camera, mouth animated | head tilts, open-palm hand gestures at chest height | fast, upbeat explainer delivery | actor plays it |
| #5 | Kallaway | excited (medium) | eyes wide, raised brows, direct look to camera, mouth animated | head tilts, open-palm hand gestures at chest height | fast, upbeat explainer delivery | actor plays it |
| #8 | Kallaway | excited (medium) | eyes wide, raised brows, direct look to camera, mouth animated | head tilts, open-palm hand gestures at chest height | fast, upbeat explainer delivery | actor plays it |
| #12 | Kallaway | excited (medium) | eyes wide, raised brows, direct look to camera, mouth animated | head tilts, open-palm hand gestures at chest height | fast, upbeat explainer delivery | actor plays it |
| #20 | Kallaway | excited (medium) | eyes wide, raised brows, direct look to camera, mouth animated | head tilts, open-palm hand gestures at chest height | fast, upbeat explainer delivery | actor plays it |
| #21 | Kallaway | excited (medium) | eyes wide, raised brows, direct look to camera, mouth animated | head tilts, open-palm hand gestures at chest height | fast, upbeat explainer delivery | actor plays it |
| #26 | Kallaway | excited (medium) | eyes wide, raised brows, direct look to camera, mouth animated | head tilts, open-palm hand gestures at chest height | fast, upbeat explainer delivery | actor plays it |
| #28 | Kallaway | excited (medium) | eyes wide, raised brows, direct look to camera, mouth animated | head tilts, open-palm hand gestures at chest height | fast, upbeat explainer delivery | actor plays it |
| #30 | Kallaway | excited (medium) | eyes wide, raised brows, direct look to camera, mouth animated | head tilts, open-palm hand gestures at chest height | fast, upbeat explainer delivery | actor plays it |
| #32 | Kallaway | excited (medium) | eyes wide, raised brows, direct look to camera, mouth animated | head tilts, open-palm hand gestures at chest height | fast, upbeat explainer delivery | actor plays it |
| #36 | Kallaway | excited (medium) | eyes wide, raised brows, direct look to camera, mouth animated | head tilts, open-palm hand gestures at chest height | fast, upbeat explainer delivery | actor plays it |
| #38 | Kallaway | excited (medium) | eyes wide, raised brows, direct look to camera, mouth animated | head tilts, open-palm hand gestures at chest height | fast, upbeat explainer delivery | actor plays it |
| #41 | Kallaway | excited (medium) | eyes wide, raised brows, direct look to camera, mouth animated | head tilts, open-palm hand gestures at chest height | fast, upbeat explainer delivery | actor plays it |
| #44 | Kallaway | excited (medium) | eyes wide, raised brows, direct look to camera, mouth animated | head tilts, open-palm hand gestures at chest height | fast, upbeat explainer delivery | actor plays it |
| #46 | Kallaway | excited (medium) | eyes wide, raised brows, direct look to camera, mouth animated | head tilts, open-palm hand gestures at chest height | fast, upbeat explainer delivery | actor plays it |
| #48 | Kallaway | excited (medium) | eyes wide, raised brows, direct look to camera, mouth animated | head tilts, open-palm hand gestures at chest height | fast, upbeat explainer delivery | actor plays it |
| #49 | Kallaway | excited (medium) | eyes wide, raised brows, direct look to camera, mouth animated | head tilts, open-palm hand gestures at chest height | fast, upbeat explainer delivery | actor plays it |
| #51 | Kallaway | excited (medium) | eyes wide, raised brows, direct look to camera, mouth animated | head tilts, open-palm hand gestures at chest height | fast, upbeat explainer delivery | actor plays it |

</details>

- **actor plays it**: Filmed: hand the face, movement and delivery to the actor as direction, and rehearse the pauses and tone against the original once

### Edit

- Cut in the order and lengths of the shot list
- Approach: jump cuts every ~1.5 s, b-roll in top half, word-by-word yellow captions at the split line, pop SFX on labels
- Rhythm: 37.9 cuts per minute, 1.24s average live-action shot; 3 camera set-up(s) / location(s); 0 jump cut(s) and 0 punch-in(s) within the same set-up; inserts (screenshots / screen recordings / cards / stock) take 70%; transitions cut×41, jump cut×8, wipe×1

**Transitions**

| Time | Into shot | Transition |
|---|---|---|
| 1.5–1.8s | #3 | wipe, upwards, 0.3s |

## Appendix

### Shot by shot

Each shot has two parts: what is visible on screen, and how the tools infer it was made (with the basis); remake prompts last. Folded by default.

<details class="ref"><summary>#1 00:00.000–00:00.375 · live action + code / editor overlays (text labels); brings in real material (live footage)</summary>

![shot_001](shots/shot_001.jpg)

**Visible on screen** (check against the frames)
- Picture: Full-frame talking head: Kallaway (black cap, black hoodie, dark bookshelf set with warm practicals) speaks to camera with hand gestures; word-by-word yellow caption lower third.
- Acting: excited (medium) · eyes wide, raised brows, direct look to camera, mouth animated; delivery: fast, upbeat explainer delivery
- Camera / lighting: close-up; eye level; tripod; three-quarter key + fill (standard set-up); key light frame right, three-quarter front; lighting ratio about 1.4:1 (0.5 stops); soft light (wide lit-to-shadow ramp)
- Text track (text/middle): This is gonna
- [AI assistant review] Single on-camera person fills the frame; captions at lower third; no b-roll in the frame.

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: live action 70%, AI-generated video 12%, AI avatar (talking head) 8% (fused_agent)
- Material: the user's real material: live footage
- Basis (tool measurements, not necessarily visible to the eye):
  - Low-light shot: 59% of the frame is near-black but grainy (not a solid fill), flat blocks cover only 6% of the lit part, and there is a face: the flat blocks / small palette come from crushed shadows, not counted as rendered texture
  - Photographic texture: noise σ=0.08, 58 colours, 40% flat blocks
  - Platform transcode (Douyin/TikTok) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: Source is live action: reshoot per the shooting plan (shot size / camera setup / lighting); run rea-video plan --mode ai to remake with AI instead; real material the user must supply: live footage (whole frame)

</details>

<details class="ref"><summary>#2 00:00.375–00:01.502 · film / TV footage + code / editor overlays (text labels, subtitles); brings in real material (clip from a film / series)</summary>

![shot_002](shots/shot_002.jpg)

**Visible on screen** (check against the frames)
- Picture: Top: Millie Bobby Brown as Eleven (Stranger Things clip) hands to head in a mind-blown gesture; bottom: Kallaway on camera. Caption "blow your mind".
- Framing / light: extreme close-up; centred; key light frame right, three-quarter front; soft light (wide lit-to-shadow ramp); neutral tone
- Text track (text/bottom): FABLE
- Text track (subtitle/middle): blow your mind. / This company
- [AI assistant review] Top is a film clip of a known actress; bottom a real person on camera.

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: film / TV footage 65%, live action 18%, AI-generated video 4% (fused_agent)
- ⚠️ To confirm: film / TV footage rests on a single image reader (the tools cannot measure this class): film / TV footage is easily confused with AI dramas and self-shot footage, take another look
- Material: film / TV source (rights belong to the studio): clip from a film / series
- Basis (tool measurements, not necessarily visible to the eye):
  - Low-light shot: 32% of the frame is near-black but grainy (not a solid fill), flat blocks cover only 5% of the lit part, and there is a face: the flat blocks / small palette come from crushed shadows, not counted as rendered texture
  - Photographic texture: noise σ=0.25, 78 colours, 14% flat blocks

- Remake: Film / TV footage: the picture is cut from an existing film, series or short drama; a remake has to find the same clip in the source and cut it (rights belong to the studio, commercial use needs a licence); without the source, shoot it yourself with the same shot size, camera setup and lighting, or approximate it with AI; real material the user must supply: clip from a film / series (whole frame)

</details>

<details class="ref"><summary>#3 00:01.502–00:02.044 · live action + code / editor overlays (text labels); brings in real material (live footage)</summary>

![shot_003](shots/shot_003.jpg)

**Visible on screen** (check against the frames)
- Picture: Full-frame talking head: Kallaway (black cap, black hoodie, dark bookshelf set with warm practicals) speaks to camera with hand gestures; word-by-word yellow caption lower third.
- Acting: excited (medium) · eyes wide, raised brows, direct look to camera, mouth animated; delivery: fast, upbeat explainer delivery
- Camera / lighting: extreme close-up; eye level; tripod; single side key, very little fill (high contrast); key light frame right (side light); lighting ratio about 3.3:1 (1.7 stops); soft light (wide lit-to-shadow ramp)
- Text track (text/middle): figured out
- [AI assistant review] Single on-camera person fills the frame; captions at lower third; no b-roll in the frame.

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: live action 69%, AI-generated video 12%, AI avatar (talking head) 8% (fused_agent)
- Material: the user's real material: live footage
- Basis (tool measurements, not necessarily visible to the eye):
  - Low-light shot: 51% of the frame is near-black but grainy (not a solid fill), flat blocks cover only 6% of the lit part, and there is a face: the flat blocks / small palette come from crushed shadows, not counted as rendered texture
  - Photographic texture: noise σ=0.14, 63 colours, 29% flat blocks
  - Platform transcode (Douyin/TikTok) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: Source is live action: reshoot per the shooting plan (shot size / camera setup / lighting); run rea-video plan --mode ai to remake with AI instead; real material the user must supply: live footage (whole frame)

</details>

<details class="ref"><summary>#4 00:02.044–00:05.464 · film / TV footage + code / editor overlays (subtitles, text labels, static graphics, styled text); brings in real material (clip from a film / series)</summary>

![shot_004](shots/shot_004.jpg)

**Visible on screen** (check against the frames)
- Picture: Top: South Park kids (Stan, Kyle, Cartman, Kenny) at the bus stop, show footage; bottom: Kallaway.
- Framing / light: medium close-up; centred; key light frontal (from the camera side; both sides of the subject about equally bright); soft light (wide lit-to-shadow ramp); neutral tone
- Text track (subtitle/bottom): SOUTHPARK / SOUTH.PARK
- Text track (subtitle/middle): how to use A.I. / how to use A.I.. / to recreate / South Park.
- Text track (subtitle/middle): STC / STOP / SOUTH PARK EL / MENTARY
- Text track (text/middle): Fable's AI version
- [AI assistant review] Recognisable South Park show frame or still (flat cutout style, show logo/title card); existing TV footage, not newly made.

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: film / TV footage 59%, 2D animation 21%, 3D render 7% (fused_agent)
- ⚠️ To confirm: film / TV footage rests on a single image reader (the tools cannot measure this class): film / TV footage is easily confused with AI dramas and self-shot footage, take another look
- Material: film / TV source (rights belong to the studio): clip from a film / series
- Basis (tool measurements, not necessarily visible to the eye):
  - Platform transcode (Douyin/TikTok) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content
  - 100% of sampled frames show a frontal face on a fixed camera, voice on the audio track

- Remake: Film / TV footage: the picture is cut from an existing film, series or short drama; a remake has to find the same clip in the source and cut it (rights belong to the studio, commercial use needs a licence); without the source, shoot it yourself with the same shot size, camera setup and lighting, or approximate it with AI; real material the user must supply: clip from a film / series (whole frame)

</details>

<details class="ref"><summary>#5 00:05.464–00:06.298 · live action + code / editor overlays (subtitles); brings in real material (live footage)</summary>

![shot_005](shots/shot_005.jpg)

**Visible on screen** (check against the frames)
- Picture: Full-frame talking head: Kallaway (black cap, black hoodie, dark bookshelf set with warm practicals) speaks to camera with hand gestures; word-by-word yellow caption lower third.
- Acting: excited (medium) · eyes wide, raised brows, direct look to camera, mouth animated; delivery: fast, upbeat explainer delivery
- Camera / lighting: close-up; eye level; tripod; three-quarter key + fill (standard set-up); key light frame right, three-quarter front; lighting ratio about 1.4:1 (0.5 stops); soft light (wide lit-to-shadow ramp)
- Text track (subtitle/middle): But here's / what's crazy...
- [AI assistant review] Single on-camera person fills the frame; captions at lower third; no b-roll in the frame.

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: live action 70%, AI-generated video 12%, AI avatar (talking head) 8% (fused_agent)
- Material: the user's real material: live footage
- Basis (tool measurements, not necessarily visible to the eye):
  - Low-light shot: 60% of the frame is near-black but grainy (not a solid fill), flat blocks cover only 7% of the lit part, and there is a face: the flat blocks / small palette come from crushed shadows, not counted as rendered texture
  - Photographic texture: noise σ=0.09, 56 colours, 38% flat blocks
  - Platform transcode (Douyin/TikTok) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: Source is live action: reshoot per the shooting plan (shot size / camera setup / lighting); run rea-video plan --mode ai to remake with AI instead; real material the user must supply: live footage (whole frame)

</details>

<details class="ref"><summary>#6 00:06.298–00:06.882 · film / TV footage + code / editor overlays (text labels); brings in real material (clip from a film / series)</summary>

![shot_006](shots/shot_006.jpg)

**Visible on screen** (check against the frames)
- Picture: Top: South Park Elementary exterior still from the show; bottom: Kallaway.
- Framing / light: medium close-up; centred; key light frame right, three-quarter front; soft light (wide lit-to-shadow ramp); warm tone
- Text track (text/middle): SOUTH PARK ELEMENTARY
- Text track (text/middle): This isn't some
- [AI assistant review] Recognisable South Park show frame or still (flat cutout style, show logo/title card); existing TV footage, not newly made.

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: film / TV footage 61%, 2D animation 20%, 3D render 6% (fused_agent)
- ⚠️ To confirm: film / TV footage rests on a single image reader (the tools cannot measure this class): film / TV footage is easily confused with AI dramas and self-shot footage, take another look
- Material: film / TV source (rights belong to the studio): clip from a film / series
- Basis (tool measurements, not necessarily visible to the eye):
  - Low-light shot: 24% of the frame is near-black but grainy (not a solid fill), flat blocks cover only 10% of the lit part, and there is a face: the flat blocks / small palette come from crushed shadows, not counted as rendered texture
  - Photographic texture: noise σ=0.16, 269 colours, 19% flat blocks
  - Platform transcode (Douyin/TikTok) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content
  - 100% of sampled frames show a frontal face on a fixed camera, voice on the audio track

- Remake: Film / TV footage: the picture is cut from an existing film, series or short drama; a remake has to find the same clip in the source and cut it (rights belong to the studio, commercial use needs a licence); without the source, shoot it yourself with the same shot size, camera setup and lighting, or approximate it with AI; real material the user must supply: clip from a film / series (whole frame)

</details>

<details class="ref"><summary>#7 00:06.882–00:08.383 · film / TV footage + code / editor overlays (subtitles, text labels); brings in real material (clip from a film / series)</summary>

![shot_007](shots/shot_007.jpg)

**Visible on screen** (check against the frames)
- Picture: Top: South Park classroom interior, show frame; bottom: Kallaway.
- Framing / light: medium close-up; centred; key light frame right, three-quarter front; soft light (wide lit-to-shadow ramp); neutral tone
- Text track (subtitle/middle): Garrison:Today, students, we're going to / companies use to create new innovations 
- Text track (text/middle): shitty A.I. version.
- [AI assistant review] Recognisable South Park show frame or still (flat cutout style, show logo/title card); existing TV footage, not newly made.

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: film / TV footage 56%, 2D animation 22%, 3D render 8% (fused_agent)
- ⚠️ To confirm: film / TV footage rests on a single image reader (the tools cannot measure this class): film / TV footage is easily confused with AI dramas and self-shot footage, take another look
- Material: film / TV source (rights belong to the studio): clip from a film / series
- Basis (tool measurements, not necessarily visible to the eye):
  - Platform transcode (Douyin/TikTok) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content
  - 100% of sampled frames show a frontal face on a fixed camera, voice on the audio track

- Remake: Film / TV footage: the picture is cut from an existing film, series or short drama; a remake has to find the same clip in the source and cut it (rights belong to the studio, commercial use needs a licence); without the source, shoot it yourself with the same shot size, camera setup and lighting, or approximate it with AI; real material the user must supply: clip from a film / series (whole frame)

</details>

<details class="ref"><summary>#8 00:08.383–00:09.426 · live action + code / editor overlays (text labels, subtitles); brings in real material (live footage)</summary>

![shot_008](shots/shot_008.jpg)

**Visible on screen** (check against the frames)
- Picture: Full-frame talking head: Kallaway (black cap, black hoodie, dark bookshelf set with warm practicals) speaks to camera with hand gestures; word-by-word yellow caption lower third.
- Acting: excited (medium) · eyes wide, raised brows, direct look to camera, mouth animated; delivery: fast, upbeat explainer delivery
- Camera / lighting: close-up; eye level; tripod; three-quarter key + fill (standard set-up); key light frame right, three-quarter front; lighting ratio about 1.6:1 (0.7 stops); soft light (wide lit-to-shadow ramp)
- Text track (text/bottom): O
- Text track (subtitle/middle): It's actually / funny.
- [AI assistant review] Single on-camera person fills the frame; captions at lower third; no b-roll in the frame.

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: live action 70%, AI-generated video 12%, AI avatar (talking head) 8% (fused_agent)
- Material: the user's real material: live footage
- Basis (tool measurements, not necessarily visible to the eye):
  - Low-light shot: 56% of the frame is near-black but grainy (not a solid fill), flat blocks cover only 6% of the lit part, and there is a face: the flat blocks / small palette come from crushed shadows, not counted as rendered texture
  - Photographic texture: noise σ=0.11, 58 colours, 35% flat blocks
  - Platform transcode (Douyin/TikTok) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: Source is live action: reshoot per the shooting plan (shot size / camera setup / lighting); run rea-video plan --mode ai to remake with AI instead; real material the user must supply: live footage (whole frame)

</details>

<details class="ref"><summary>#9 00:09.426–00:11.011 · film / TV footage + code / editor overlays (subtitles, text labels, title); brings in real material (clip from a film / series)</summary>

![shot_009](shots/shot_009.jpg)

**Visible on screen** (check against the frames)
- Picture: Top: Cartman close-up, show footage; bottom: Kallaway.
- Framing / light: medium close-up; centred; key light frame right, three-quarter front; soft light (wide lit-to-shadow ramp); warm tone
- Text track (subtitle/middle): (Mocking) / by myself! / ARK
- Text track (subtitle/middle): And they didn't just make / one episode, / they built
- Text track (subtitle/middle): LOAD LAST SAYE / SOUTH / NEW SIMULATION
- Text track (text/middle): EDIT SCENE
- [AI assistant review] Recognisable South Park show frame or still (flat cutout style, show logo/title card); existing TV footage, not newly made.

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: film / TV footage 56%, 2D animation 22%, 3D render 8% (fused_agent)
- ⚠️ To confirm: film / TV footage rests on a single image reader (the tools cannot measure this class): film / TV footage is easily confused with AI dramas and self-shot footage, take another look
- Material: film / TV source (rights belong to the studio): clip from a film / series
- Basis (tool measurements, not necessarily visible to the eye):
  - Platform transcode (Douyin/TikTok) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content
  - 100% of sampled frames show a frontal face on a fixed camera, voice on the audio track

- Remake: Film / TV footage: the picture is cut from an existing film, series or short drama; a remake has to find the same clip in the source and cut it (rights belong to the studio, commercial use needs a licence); without the source, shoot it yourself with the same shot size, camera setup and lighting, or approximate it with AI; real material the user must supply: clip from a film / series (whole frame)

</details>

<details class="ref"><summary>#10 00:11.011–00:11.470 · film / TV footage + code / editor overlays (subtitles, text labels, title); brings in real material (clip from a film / series)</summary>

![shot_010](shots/shot_010.jpg)

**Visible on screen** (check against the frames)
- Picture: Top: South Park title-card town shot with "THE SIMULATION" label; bottom: Kallaway.
- Framing / light: medium close-up; centred; key light frame right, three-quarter front; hard light (sharp shadow edge); neutral tone
- Text track (subtitle/middle): LOAD LAST SAYE / SOUTH / NEW SINULATION
- Text track (subtitle/middle): EDIT SCENE / ARK
- Text track (text/middle): they built
- Text track (title/top): THE / SIMULATION
- [AI assistant review] Recognisable South Park show frame or still (flat cutout style, show logo/title card); existing TV footage, not newly made.

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: film / TV footage 68%, 2D animation 16%, AI-generated video 4% (fused_agent)
- ⚠️ To confirm: film / TV footage rests on a single image reader (the tools cannot measure this class): film / TV footage is easily confused with AI dramas and self-shot footage, take another look
- Material: film / TV source (rights belong to the studio): clip from a film / series
- Basis (tool measurements, not necessarily visible to the eye):
  - Low-light shot: 23% of the frame is near-black but grainy (not a solid fill), flat blocks cover only 4% of the lit part, and there is a face: the flat blocks / small palette come from crushed shadows, not counted as rendered texture
  - Photographic texture: noise σ=0.25, 301 colours, 14% flat blocks
  - Platform transcode (Douyin/TikTok) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content
  - 100% of sampled frames show a frontal face on a fixed camera, voice on the audio track

- Remake: Film / TV footage: the picture is cut from an existing film, series or short drama; a remake has to find the same clip in the source and cut it (rights belong to the studio, commercial use needs a licence); without the source, shoot it yourself with the same shot size, camera setup and lighting, or approximate it with AI; real material the user must supply: clip from a film / series (whole frame)

</details>

<details class="ref"><summary>#11 00:11.470–00:15.557 · screen recording / screenshot; brings in real material (UI screenshot, screen recording)</summary>

![shot_011](shots/shot_011.jpg)

**Visible on screen** (check against the frames)
- Picture: Top: screen recording of the Simulation top-down map with tiny agent characters walking; bottom: Kallaway.
- Text on objects in the scene (not subtitles): Pin
- Text track (text in the picture/middle): Elon Musk / Charlie Fink / Meryl Streep / Tom Cruise
- Text track (text in the picture/middle): Ms. Margeu / Harrison Ford / Mn Andr / Ms.Margeu
- Text track (text in the picture/middle): an engine / that can make / unlimited episodes / of any
- Text track (text in the picture/middle): Randy
- [AI assistant review] Flat white/dark UI, small agent sprites, cursor and panels: screen capture of the Simulation demo/tweet.

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: screen recording / screenshot 60%, code / template render 16%, 3D render 6% (fused_agent)
- Material: the user's real material: UI screenshot, screen recording
  - screen recording: a light UI panel holding 13 text items (13 of them small type)
- Basis (tool measurements, not necessarily visible to the eye):
  - OCR reads 6 lines of small text: the frame holds a UI / document screenshot
  - Platform transcode (Douyin/TikTok) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content
  - 100% of sampled frames show a frontal face on a fixed camera, voice on the audio track

- Remake: Screen recording / screenshot: rebuild from a real screen recording or web screenshot; real material the user must supply: UI screenshot (whole frame), screen recording (part of the frame x0% y0% w100% h48%)

</details>

<details class="ref"><summary>#12 00:15.557–00:16.308 · live action + code / editor overlays (text labels); brings in real material (live footage)</summary>

![shot_012](shots/shot_012.jpg)

**Visible on screen** (check against the frames)
- Picture: Full-frame talking head: Kallaway (black cap, black hoodie, dark bookshelf set with warm practicals) speaks to camera with hand gestures; word-by-word yellow caption lower third.
- Acting: excited (medium) · eyes wide, raised brows, direct look to camera, mouth animated; delivery: fast, upbeat explainer delivery
- Camera / lighting: extreme close-up; eye level; tripod; three-quarter key + fill (standard set-up); key light frame right, three-quarter front; lighting ratio about 1.7:1 (0.8 stops); soft light (wide lit-to-shadow ramp)
- Text track (text/middle): It's insane.
- [AI assistant review] Single on-camera person fills the frame; captions at lower third; no b-roll in the frame.

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: live action 70%, AI-generated video 12%, AI avatar (talking head) 8% (fused_agent)
- Material: the user's real material: live footage
- Basis (tool measurements, not necessarily visible to the eye):
  - Low-light shot: 56% of the frame is near-black but grainy (not a solid fill), flat blocks cover only 7% of the lit part, and there is a face: the flat blocks / small palette come from crushed shadows, not counted as rendered texture
  - Photographic texture: noise σ=0.11, 60 colours, 36% flat blocks
  - Platform transcode (Douyin/TikTok) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: Source is live action: reshoot per the shooting plan (shot size / camera setup / lighting); run rea-video plan --mode ai to remake with AI instead; real material the user must supply: live footage (whole frame)

</details>

<details class="ref"><summary>#13 00:16.308–00:17.601 · film / TV footage + code / editor overlays (subtitles); brings in real material (clip from a film / series)</summary>

![shot_013](shots/shot_013.jpg)

**Visible on screen** (check against the frames)
- Picture: Top: Stan on black, show character cutout; bottom: Kallaway.
- Framing / light: medium close-up; centred; key light frontal (from the camera side; both sides of the subject about equally bright); soft light (almost no lit / shadow edge); neutral tone
- Text track (subtitle/middle): So they started by / taking images / of 1200
- [AI assistant review] Recognisable South Park show frame or still (flat cutout style, show logo/title card); existing TV footage, not newly made.

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: film / TV footage 58%, 2D animation 21%, 3D render 7% (fused_agent)
- ⚠️ To confirm: film / TV footage rests on a single image reader (the tools cannot measure this class): film / TV footage is easily confused with AI dramas and self-shot footage, take another look
- Material: film / TV source (rights belong to the studio): clip from a film / series
- Basis (tool measurements, not necessarily visible to the eye):
  - Platform transcode (Douyin/TikTok) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content
  - 100% of sampled frames show a frontal face on a fixed camera, voice on the audio track

- Remake: Film / TV footage: the picture is cut from an existing film, series or short drama; a remake has to find the same clip in the source and cut it (rights belong to the studio, commercial use needs a licence); without the source, shoot it yourself with the same shot size, camera setup and lighting, or approximate it with AI; real material the user must supply: clip from a film / series (whole frame)

</details>

<details class="ref"><summary>#14 00:17.601–00:18.060 · film / TV footage + code / editor overlays (text labels, title); brings in real material (clip from a film / series)</summary>

![shot_014](shots/shot_014.jpg)

**Visible on screen** (check against the frames)
- Picture: Top: Kenny on black, show character cutout; bottom: Kallaway.
- Framing / light: medium close-up; centred; key light frame right, three-quarter front; soft light (wide lit-to-shadow ramp); neutral tone
- Text track (text/middle): PARK
- Text track (text/middle): of 1200
- Text track (title/top): SOUTH
- [AI assistant review] Recognisable South Park show frame or still (flat cutout style, show logo/title card); existing TV footage, not newly made.

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: film / TV footage 58%, 2D animation 21%, 3D render 7% (fused_agent)
- ⚠️ To confirm: film / TV footage rests on a single image reader (the tools cannot measure this class): film / TV footage is easily confused with AI dramas and self-shot footage, take another look
- Material: film / TV source (rights belong to the studio): clip from a film / series
- Basis (tool measurements, not necessarily visible to the eye):
  - Platform transcode (Douyin/TikTok) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: Film / TV footage: the picture is cut from an existing film, series or short drama; a remake has to find the same clip in the source and cut it (rights belong to the studio, commercial use needs a licence); without the source, shoot it yourself with the same shot size, camera setup and lighting, or approximate it with AI; real material the user must supply: clip from a film / series (whole frame)

</details>

<details class="ref"><summary>#15 00:18.060–00:19.603 · film / TV footage + code / editor overlays (subtitles, title); brings in real material (clip from a film / series)</summary>

![shot_015](shots/shot_015.jpg)

**Visible on screen** (check against the frames)
- Picture: Top: South Park cast group wide shot with logo; bottom: Kallaway.
- Framing / light: medium close-up; centred; camera push-in; key light frame right, three-quarter front; soft light (wide lit-to-shadow ramp); warm tone
- Text track (subtitle/middle): PARK / MEN / WOMEN
- Text track (subtitle/middle): South Park characters / and 600
- Text track (title/top): SOUTH / PARK RESTROOMS
- [AI assistant review] Recognisable South Park show frame or still (flat cutout style, show logo/title card); existing TV footage, not newly made.

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: film / TV footage 67%, 2D animation 16%, AI-generated video 5% (fused_agent)
- ⚠️ To confirm: film / TV footage rests on a single image reader (the tools cannot measure this class): film / TV footage is easily confused with AI dramas and self-shot footage, take another look
- Material: film / TV source (rights belong to the studio): clip from a film / series
- Basis (tool measurements, not necessarily visible to the eye):
  - Low-light shot: 25% of the frame is near-black but grainy (not a solid fill), flat blocks cover only 12% of the lit part, and there is a face: the flat blocks / small palette come from crushed shadows, not counted as rendered texture
  - Photographic texture: noise σ=0.25, 518 colours, 19% flat blocks
  - Platform transcode (Douyin/TikTok) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: Film / TV footage: the picture is cut from an existing film, series or short drama; a remake has to find the same clip in the source and cut it (rights belong to the studio, commercial use needs a licence); without the source, shoot it yourself with the same shot size, camera setup and lighting, or approximate it with AI; real material the user must supply: clip from a film / series (whole frame)

</details>

<details class="ref"><summary>#16 00:19.603–00:20.020 · film / TV footage + code / editor overlays (subtitles, text labels); brings in real material (clip from a film / series)</summary>

![shot_016](shots/shot_016.jpg)

**Visible on screen** (check against the frames)
- Picture: Top: South Park town buildings background scene; bottom: Kallaway.
- Framing / light: medium close-up; centred; key light frame right, three-quarter front; hard light (sharp shadow edge); neutral tone
- Text track (subtitle/middle): SOUTH / PARK
- Text track (text/middle): and 600
- [AI assistant review] Recognisable South Park show frame or still (flat cutout style, show logo/title card); existing TV footage, not newly made.

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: film / TV footage 57%, 2D animation 22%, 3D render 8% (fused_agent)
- ⚠️ To confirm: film / TV footage rests on a single image reader (the tools cannot measure this class): film / TV footage is easily confused with AI dramas and self-shot footage, take another look
- Material: film / TV source (rights belong to the studio): clip from a film / series
- Basis (tool measurements, not necessarily visible to the eye):
  - Platform transcode (Douyin/TikTok) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content
  - 100% of sampled frames show a frontal face on a fixed camera, voice on the audio track

- Remake: Film / TV footage: the picture is cut from an existing film, series or short drama; a remake has to find the same clip in the source and cut it (rights belong to the studio, commercial use needs a licence); without the source, shoot it yourself with the same shot size, camera setup and lighting, or approximate it with AI; real material the user must supply: clip from a film / series (whole frame)

</details>

<details class="ref"><summary>#17 00:20.020–00:20.562 · film / TV footage + code / editor overlays (text labels); brings in real material (clip from a film / series)</summary>

![shot_017](shots/shot_017.jpg)

**Visible on screen** (check against the frames)
- Picture: Top: South Park road background scene; bottom: Kallaway.
- Framing / light: medium close-up; centred; key light frontal (from the camera side; both sides of the subject about equally bright); soft light (almost no lit / shadow edge); neutral tone
- Text track (text/middle): SOUTH PARK ELEMENTARY
- Text track (text/middle): background scenes.
- [AI assistant review] Recognisable South Park show frame or still (flat cutout style, show logo/title card); existing TV footage, not newly made.

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: film / TV footage 65%, 2D animation 17%, 3D render 5% (fused_agent)
- ⚠️ To confirm: film / TV footage rests on a single image reader (the tools cannot measure this class): film / TV footage is easily confused with AI dramas and self-shot footage, take another look
- Material: film / TV source (rights belong to the studio): clip from a film / series
- Basis (tool measurements, not necessarily visible to the eye):
  - Low-light shot: 24% of the frame is near-black but grainy (not a solid fill), flat blocks cover only 13% of the lit part, and there is a face: the flat blocks / small palette come from crushed shadows, not counted as rendered texture
  - Photographic texture: noise σ=0.16, 247 colours, 21% flat blocks
  - Platform transcode (Douyin/TikTok) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content
  - 100% of sampled frames show a frontal face on a fixed camera, voice on the audio track

- Remake: Film / TV footage: the picture is cut from an existing film, series or short drama; a remake has to find the same clip in the source and cut it (rights belong to the studio, commercial use needs a licence); without the source, shoot it yourself with the same shot size, camera setup and lighting, or approximate it with AI; real material the user must supply: clip from a film / series (whole frame)

</details>

<details class="ref"><summary>#18 00:20.562–00:21.063 · film / TV footage + code / editor overlays (text labels); brings in real material (clip from a film / series)</summary>

![shot_018](shots/shot_018.jpg)

**Visible on screen** (check against the frames)
- Picture: Top: South Park Elementary background scene; bottom: Kallaway.
- Framing / light: medium close-up; centred; key light frame right, three-quarter front; soft light (wide lit-to-shadow ramp); neutral tone
- Text track (text/middle): background scenes.
- [AI assistant review] Recognisable South Park show frame or still (flat cutout style, show logo/title card); existing TV footage, not newly made.

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: film / TV footage 55%, 2D animation 23%, 3D render 8% (fused_agent)
- ⚠️ To confirm: film / TV footage rests on a single image reader (the tools cannot measure this class): film / TV footage is easily confused with AI dramas and self-shot footage, take another look
- Material: film / TV source (rights belong to the studio): clip from a film / series
- Basis (tool measurements, not necessarily visible to the eye):
  - Platform transcode (Douyin/TikTok) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content
  - 100% of sampled frames show a frontal face on a fixed camera, voice on the audio track

- Remake: Film / TV footage: the picture is cut from an existing film, series or short drama; a remake has to find the same clip in the source and cut it (rights belong to the studio, commercial use needs a licence); without the source, shoot it yourself with the same shot size, camera setup and lighting, or approximate it with AI; real material the user must supply: clip from a film / series (whole frame)

</details>

<details class="ref"><summary>#19 00:21.063–00:21.647 · film / TV footage + code / editor overlays (text labels); brings in real material (clip from a film / series)</summary>

![shot_019](shots/shot_019.jpg)

**Visible on screen** (check against the frames)
- Picture: Top: South Park mountains background scene; bottom: Kallaway.
- Framing / light: medium close-up; centred; key light frame right, three-quarter front; soft light (wide lit-to-shadow ramp); neutral tone
- Text track (text/middle): and they used them to
- [AI assistant review] Recognisable South Park show frame or still (flat cutout style, show logo/title card); existing TV footage, not newly made.

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: film / TV footage 59%, 2D animation 21%, 3D render 7% (fused_agent)
- ⚠️ To confirm: film / TV footage rests on a single image reader (the tools cannot measure this class): film / TV footage is easily confused with AI dramas and self-shot footage, take another look
- Material: film / TV source (rights belong to the studio): clip from a film / series
- Basis (tool measurements, not necessarily visible to the eye):
  - Platform transcode (Douyin/TikTok) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: Film / TV footage: the picture is cut from an existing film, series or short drama; a remake has to find the same clip in the source and cut it (rights belong to the studio, commercial use needs a licence); without the source, shoot it yourself with the same shot size, camera setup and lighting, or approximate it with AI; real material the user must supply: clip from a film / series (whole frame)

</details>

<details class="ref"><summary>#20 00:21.647–00:22.564 · live action + code / editor overlays (subtitles); brings in real material (live footage)</summary>

![shot_020](shots/shot_020.jpg)

**Visible on screen** (check against the frames)
- Picture: Full-frame talking head: Kallaway (black cap, black hoodie, dark bookshelf set with warm practicals) speaks to camera with hand gestures; word-by-word yellow caption lower third.
- Acting: excited (medium) · eyes wide, raised brows, direct look to camera, mouth animated; delivery: fast, upbeat explainer delivery
- Camera / lighting: close-up; eye level; tripod; soft frontal light (flat light); key light frontal (from the camera side; both sides of the subject about equally bright); lighting ratio about 1.3:1 (0.4 stops); soft light (almost no lit / shadow edge)
- Text track (subtitle/middle): and they used them to / train an A.I. model.
- [AI assistant review] Single on-camera person fills the frame; captions at lower third; no b-roll in the frame.

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: live action 70%, AI-generated video 12%, AI avatar (talking head) 8% (fused_agent)
- Material: the user's real material: live footage
- Basis (tool measurements, not necessarily visible to the eye):
  - Low-light shot: 55% of the frame is near-black but grainy (not a solid fill), flat blocks cover only 7% of the lit part, and there is a face: the flat blocks / small palette come from crushed shadows, not counted as rendered texture
  - Photographic texture: noise σ=0.10, 61 colours, 37% flat blocks
  - Platform transcode (Douyin/TikTok) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: Source is live action: reshoot per the shooting plan (shot size / camera setup / lighting); run rea-video plan --mode ai to remake with AI instead; real material the user must supply: live footage (whole frame)

</details>

<details class="ref"><summary>#21 00:22.564–00:23.690 · live action + code / editor overlays (text labels, subtitles); brings in real material (live footage)</summary>

![shot_021](shots/shot_021.jpg)

**Visible on screen** (check against the frames)
- Picture: Full-frame talking head: Kallaway (black cap, black hoodie, dark bookshelf set with warm practicals) speaks to camera with hand gestures; word-by-word yellow caption lower third.
- Acting: excited (medium) · eyes wide, raised brows, direct look to camera, mouth animated; delivery: fast, upbeat explainer delivery
- Camera / lighting: close-up; eye level; tripod; three-quarter key + fill (standard set-up); key light frame right, three-quarter front; lighting ratio about 1.6:1 (0.7 stops); soft light (wide lit-to-shadow ramp)
- Text track (text/middle): train an A.I. model.
- Text track (subtitle/middle): AI model for cr / new backgro
- Text track (text/middle): This allowed them
- [AI assistant review] Single on-camera person fills the frame; captions at lower third; no b-roll in the frame.

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: live action 70%, AI-generated video 12%, AI avatar (talking head) 8% (fused_agent)
- Material: the user's real material: live footage
- Basis (tool measurements, not necessarily visible to the eye):
  - Low-light shot: 52% of the frame is near-black but grainy (not a solid fill), flat blocks cover only 6% of the lit part, and there is a face: the flat blocks / small palette come from crushed shadows, not counted as rendered texture
  - Photographic texture: noise σ=0.12, 64 colours, 35% flat blocks
  - Platform transcode (Douyin/TikTok) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: Source is live action: reshoot per the shooting plan (shot size / camera setup / lighting); run rea-video plan --mode ai to remake with AI instead; real material the user must supply: live footage (whole frame)

</details>

<details class="ref"><summary>#22 00:23.690–00:24.650 · 3D render + code / editor overlays (subtitles, static graphics)</summary>

![shot_022](shots/shot_022.jpg)

**Visible on screen** (check against the frames)
- Picture: Top: white slide from the paper video: "AI model for creating new backgrounds" with scene strip; bottom: Kallaway.
- Framing / light: medium close-up; centred; key light frame right, three-quarter front; soft light (wide lit-to-shadow ramp); neutral tone
- Text track (subtitle/middle): AI model for creating / new backgrounds / AI generated
- Text track (subtitle/middle): This allowed them / infinite
- [AI assistant review] Flat white/dark UI, small agent sprites, cursor and panels: screen capture of the Simulation demo/tweet.

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: 3D render 46%, code / template render 16%, AI-generated video 15% (fused_agent)
- Material: rendered by the creator
- Basis (tool measurements, not necessarily visible to the eye):
  - Rendered texture: 41% flat colour blocks, 95% of pixels use only 202 colours, 40% axis-aligned edges
  - Platform transcode (Douyin/TikTok) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content
  - 100% of sampled frames show a frontal face on a fixed camera, voice on the audio track

- Remake: 3D render: a video model gives an approximation (see the generation units); for precise multiple angles, model in 3D and render in Blender

</details>

<details class="ref"><summary>#23 00:24.650–00:25.776 · AI-generated video + code / editor overlays (text labels)</summary>

![shot_023](shots/shot_023.jpg)

**Visible on screen** (check against the frames)
- Picture: Top: AI-generated red-haired South Park-style character with "AI generated" tag; bottom: Kallaway.
- Framing / light: medium close-up; centred; key light frontal (from the camera side; both sides of the subject about equally bright); hard light (sharp shadow edge); neutral tone
- Text track (text/middle): AI generated
- Text track (text/middle): combinations
- [AI assistant review] South Park styling with a visible "AI generated" tag or an AI likeness in show style; image output of the paper model.

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: AI-generated video 46%, 2D animation 22%, film / TV footage 17% (fused_agent)
- ⚠️ To confirm: Live action / stop motion or AI, to confirm: no AIGC label; 24fps-source marks appear in AI video, stop motion and cinema-camera footage alike
- Material: AI-generated
- Basis (tool measurements, not necessarily visible to the eye):
  - Platform transcode (Douyin/TikTok) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content
  - 100% of sampled frames show a frontal face on a fixed camera, voice on the audio track

- Remake: Source is AI-generated: remake it with a video model; which shots share a call and what it is fed (the source clip, keyframes or first / last frames) depend on the chosen model, see the generation units in the remake plan

</details>

<details class="ref"><summary>#24 00:25.776–00:26.902 · AI-generated video + code / editor overlays (text labels)</summary>

![shot_024](shots/shot_024.jpg)

**Visible on screen** (check against the frames)
- Picture: Top: AI-generated South Park-style school building with "AI generated" tag; bottom: Kallaway.
- Framing / light: medium close-up; centred; key light frame right, three-quarter front; soft light (wide lit-to-shadow ramp); neutral tone
- Text track (text/middle): AI generated
- Text track (text/middle): of new characters
- [AI assistant review] South Park styling with a visible "AI generated" tag or an AI likeness in show style; image output of the paper model.

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: AI-generated video 44%, 2D animation 23%, film / TV footage 16% (fused_agent)
- ⚠️ To confirm: Live action / stop motion or AI, to confirm: no AIGC label; 24fps-source marks appear in AI video, stop motion and cinema-camera footage alike
- Material: AI-generated
- Basis (tool measurements, not necessarily visible to the eye):
  - Platform transcode (Douyin/TikTok) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content
  - 100% of sampled frames show a frontal face on a fixed camera, voice on the audio track

- Remake: Source is AI-generated: remake it with a video model; which shots share a call and what it is fed (the source clip, keyframes or first / last frames) depend on the chosen model, see the generation units in the remake plan

</details>

<details class="ref"><summary>#25 00:26.902–00:27.945 · AI-generated video + code / editor overlays (text labels, subtitles, static graphics)</summary>

![shot_025](shots/shot_025.jpg)

**Visible on screen** (check against the frames)
- Picture: Top: AI-generated South Park-style office interior with "AI generated" tag; bottom: Kallaway.
- Framing / light: medium close-up; centred; key light frame right, three-quarter front; soft light (wide lit-to-shadow ramp); cool tone
- Text track (text/middle): AI generated
- Text track (subtitle/middle): and new scenes. / and new'scenes.
- [AI assistant review] South Park styling with a visible "AI generated" tag or an AI likeness in show style; image output of the paper model.

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: AI-generated video 46%, 2D animation 22%, film / TV footage 17% (fused_agent)
- ⚠️ To confirm: Live action / stop motion or AI, to confirm: no AIGC label; 24fps-source marks appear in AI video, stop motion and cinema-camera footage alike
- Material: AI-generated
- Basis (tool measurements, not necessarily visible to the eye):
  - Low-light shot: 24% of the frame is near-black but grainy (not a solid fill), flat blocks cover only 15% of the lit part, and there is a face: the flat blocks / small palette come from crushed shadows, not counted as rendered texture
  - Platform transcode (Douyin/TikTok) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content
  - 100% of sampled frames show a frontal face on a fixed camera, voice on the audio track

- Remake: Source is AI-generated: remake it with a video model; which shots share a call and what it is fed (the source clip, keyframes or first / last frames) depend on the chosen model, see the generation units in the remake plan

</details>

<details class="ref"><summary>#26 00:27.945–00:28.779 · live action + code / editor overlays (text labels); brings in real material (live footage)</summary>

![shot_026](shots/shot_026.jpg)

**Visible on screen** (check against the frames)
- Picture: Full-frame talking head: Kallaway (black cap, black hoodie, dark bookshelf set with warm practicals) speaks to camera with hand gestures; word-by-word yellow caption lower third.
- Acting: excited (medium) · eyes wide, raised brows, direct look to camera, mouth animated; delivery: fast, upbeat explainer delivery
- Camera / lighting: close-up; eye level; tripod; soft frontal light (flat light); key light frontal (from the camera side; both sides of the subject about equally bright); lighting ratio about 1.2:1 (0.3 stops); soft light (almost no lit / shadow edge)
- Text track (text/middle): Then they built this
- [AI assistant review] Single on-camera person fills the frame; captions at lower third; no b-roll in the frame.

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: live action 70%, AI-generated video 12%, AI avatar (talking head) 8% (fused_agent)
- Material: the user's real material: live footage
- Basis (tool measurements, not necessarily visible to the eye):
  - Low-light shot: 53% of the frame is near-black but grainy (not a solid fill), flat blocks cover only 6% of the lit part, and there is a face: the flat blocks / small palette come from crushed shadows, not counted as rendered texture
  - Photographic texture: noise σ=0.12, 63 colours, 35% flat blocks
  - Platform transcode (Douyin/TikTok) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: Source is live action: reshoot per the shooting plan (shot size / camera setup / lighting); run rea-video plan --mode ai to remake with AI instead; real material the user must supply: live footage (whole frame)

</details>

<details class="ref"><summary>#27 00:28.779–00:34.409 · 3D render + code / editor overlays (subtitles, text labels, styled text)</summary>

![shot_027](shots/shot_027.jpg)

**Visible on screen** (check against the frames)
- Picture: Top: Simulation top-down map, agents roaming roads; bottom: Kallaway.
- Framing / light: medium close-up; centred; camera push-in; key light frame right, three-quarter front; soft light (wide lit-to-shadow ramp); neutral tone
- Text track (subtitle/middle): virtual world / the characters / are A.I. bots / Stotch
- Text track (subtitle/middle): YM / Once upon a time, in 8 small town called / South Park, weird shit started to / happen.No,It's not abouta little gir!
- Text track (subtitle/middle): tour ofElvis,for which t have some / tickets left if you're interested. This. / story is about weird shit.. / tour of Elvis,for which t have some
- Text track (text/middle): Mer
- [AI assistant review] Flat white/dark UI, small agent sprites, cursor and panels: screen capture of the Simulation demo/tweet.

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: 3D render 44%, AI-generated video 18%, live action 15% (fused_agent)
- Material: rendered by the creator
- Basis (tool measurements, not necessarily visible to the eye):
  - Platform transcode (Douyin/TikTok) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: 3D render: a video model gives an approximation (see the generation units); for precise multiple angles, model in 3D and render in Blender

</details>

<details class="ref"><summary>#28 00:34.409–00:35.160 · live action + code / editor overlays (text labels, subtitles, title); brings in real material (live footage)</summary>

![shot_028](shots/shot_028.jpg)

**Visible on screen** (check against the frames)
- Picture: Full-frame talking head: Kallaway (black cap, black hoodie, dark bookshelf set with warm practicals) speaks to camera with hand gestures; word-by-word yellow caption lower third.
- Acting: excited (medium) · eyes wide, raised brows, direct look to camera, mouth animated; delivery: fast, upbeat explainer delivery
- Camera / lighting: close-up; eye level; tripod; three-quarter key + fill (standard set-up); key light frame right, three-quarter front; lighting ratio about 1.4:1 (0.5 stops); soft light (wide lit-to-shadow ramp)
- Text track (text/middle): an episode,
- Text track (text/middle): Marsh
- Text track (subtitle/middle): Letme / showy / OL
- Text track (text/middle): they enter
- [AI assistant review] Single on-camera person fills the frame; captions at lower third; no b-roll in the frame.

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: live action 70%, AI-generated video 12%, AI avatar (talking head) 8% (fused_agent)
- Material: the user's real material: live footage
- Basis (tool measurements, not necessarily visible to the eye):
  - Low-light shot: 52% of the frame is near-black but grainy (not a solid fill), flat blocks cover only 7% of the lit part, and there is a face: the flat blocks / small palette come from crushed shadows, not counted as rendered texture
  - Photographic texture: noise σ=0.11, 61 colours, 35% flat blocks
  - Platform transcode (Douyin/TikTok) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: Source is live action: reshoot per the shooting plan (shot size / camera setup / lighting); run rea-video plan --mode ai to remake with AI instead; real material the user must supply: live footage (whole frame)

</details>

<details class="ref"><summary>#29 00:35.160–00:37.746 · screen recording / screenshot; brings in real material (UI screenshot)</summary>

![shot_029](shots/shot_029.jpg)

**Visible on screen** (check against the frames)
- Picture: Top: Simulation map with agents entering buildings; bottom: Kallaway.
- Text track (text in the picture/middle): Marsh / Title / Prompt
- Text track (text in the picture/middle): See this menu? Just think of a random / titie and then type what you want to / mpt heppen in the simuletion. / SIMULATE
- Text track (text in the picture/middle): a high level / prompt of what / to happen.
- Text track (text in the picture/middle): SIMULATE STORY / Porker / Executive
- [AI assistant review] Flat white/dark UI, small agent sprites, cursor and panels: screen capture of the Simulation demo/tweet.

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: screen recording / screenshot 65%, code / template render 15%, 3D render 4% (fused_agent)
- Material: the user's real material: UI screenshot
- Basis (tool measurements, not necessarily visible to the eye):
  - OCR reads 6 lines of small text: the frame holds a UI / document screenshot
  - Rendered texture: 37% flat colour blocks, 95% of pixels use only 239 colours, 42% axis-aligned edges
  - Platform transcode (Douyin/TikTok) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content
  - 100% of sampled frames show a frontal face on a fixed camera, voice on the audio track

- Remake: Screen recording / screenshot: rebuild from a real screen recording or web screenshot; real material the user must supply: UI screenshot (whole frame)

</details>

<details class="ref"><summary>#30 00:37.746–00:38.455 · live action + code / editor overlays (text labels); brings in real material (live footage)</summary>

![shot_030](shots/shot_030.jpg)

**Visible on screen** (check against the frames)
- Picture: Full-frame talking head: Kallaway (black cap, black hoodie, dark bookshelf set with warm practicals) speaks to camera with hand gestures; word-by-word yellow caption lower third.
- Acting: excited (medium) · eyes wide, raised brows, direct look to camera, mouth animated; delivery: fast, upbeat explainer delivery
- Camera / lighting: close-up; eye level; tripod; soft frontal light (flat light); key light frontal (from the camera side; both sides of the subject about equally bright); lighting ratio about 1.2:1 (0.3 stops); soft light (almost no lit / shadow edge)
- Text track (text/bottom): 11
- Text track (text/middle): In this example,
- [AI assistant review] Single on-camera person fills the frame; captions at lower third; no b-roll in the frame.

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: live action 70%, AI-generated video 12%, AI avatar (talking head) 8% (fused_agent)
- Material: the user's real material: live footage
- Basis (tool measurements, not necessarily visible to the eye):
  - Low-light shot: 54% of the frame is near-black but grainy (not a solid fill), flat blocks cover only 6% of the lit part, and there is a face: the flat blocks / small palette come from crushed shadows, not counted as rendered texture
  - Photographic texture: noise σ=0.10, 60 colours, 37% flat blocks
  - Platform transcode (Douyin/TikTok) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: Source is live action: reshoot per the shooting plan (shot size / camera setup / lighting); run rea-video plan --mode ai to remake with AI instead; real material the user must supply: live footage (whole frame)

</details>

<details class="ref"><summary>#31 00:38.455–00:41.041 · screen recording / screenshot; brings in real material (UI screenshot)</summary>

![shot_031](shots/shot_031.jpg)

**Visible on screen** (check against the frames)
- Picture: Top: screen recording of the Simulation UI with a prompt panel; bottom: Kallaway.
- Text track (text in the picture/middle): Title / Westland Chronicles / Prompt / Researoherty
- Text track (text in the picture/middle): SIMULATE STORY / RANDY MAASH / Pro tip:Smokinge little something / RANDY MA
- Text track (text in the picture/middle): feel uninspired just talk to folks down. / at the bar. They've seen crazy things. / like UFO's and shit. Pretty mind blowing / Stuff if you ask me..
- Text track (text in the picture/middle): an evil / corporation / creating a / robot pig.
- [AI assistant review] Flat white/dark UI, small agent sprites, cursor and panels: screen capture of the Simulation demo/tweet.

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: screen recording / screenshot 49%, code / template render 24%, 3D render 9% (fused_agent)
- Material: the user's real material: UI screenshot
- Basis (tool measurements, not necessarily visible to the eye):
  - Rendered texture: 35% flat colour blocks, 95% of pixels use only 217 colours, 39% axis-aligned edges
  - Platform transcode (Douyin/TikTok) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content
  - 100% of sampled frames show a frontal face on a fixed camera, voice on the audio track

- Remake: Screen recording / screenshot: rebuild from a real screen recording or web screenshot; real material the user must supply: UI screenshot (whole frame)

</details>

<details class="ref"><summary>#32 00:41.041–00:43.502 · live action + code / editor overlays (subtitles, text labels, title); brings in real material (live footage)</summary>

![shot_032](shots/shot_032.jpg)

**Visible on screen** (check against the frames)
- Picture: Full-frame talking head: Kallaway (black cap, black hoodie, dark bookshelf set with warm practicals) speaks to camera with hand gestures; word-by-word yellow caption lower third.
- Acting: excited (medium) · eyes wide, raised brows, direct look to camera, mouth animated; delivery: fast, upbeat explainer delivery
- Camera / lighting: close-up; eye level; tripod; three-quarter key + fill (standard set-up); key light frame right, three-quarter front; lighting ratio about 1.4:1 (0.4 stops); soft light (wide lit-to-shadow ramp)
- Text track (subtitle/middle): any storyline with / any of the characters.
- Text track (subtitle/middle): Prompt / Researohere train an Al robot pig / to write infinite TV shows but it / goes horribly wrong.
- Text track (subtitle/middle): The writers Guild is on strike / beceuse of Al. / SIMULATE STORY
- Text track (text/middle): Then they run it..
- [AI assistant review] Single on-camera person fills the frame; captions at lower third; no b-roll in the frame.

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: live action 70%, AI-generated video 12%, AI avatar (talking head) 8% (fused_agent)
- Material: the user's real material: live footage
- Basis (tool measurements, not necessarily visible to the eye):
  - Low-light shot: 54% of the frame is near-black but grainy (not a solid fill), flat blocks cover only 6% of the lit part, and there is a face: the flat blocks / small palette come from crushed shadows, not counted as rendered texture
  - Photographic texture: noise σ=0.11, 63 colours, 37% flat blocks
  - Platform transcode (Douyin/TikTok) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: Source is live action: reshoot per the shooting plan (shot size / camera setup / lighting); run rea-video plan --mode ai to remake with AI instead; real material the user must supply: live footage (whole frame)

</details>

<details class="ref"><summary>#33 00:43.502–00:44.711 · screen recording / screenshot; brings in real material (UI screenshot)</summary>

![shot_033](shots/shot_033.jpg)

**Visible on screen** (check against the frames)
- Picture: Top: Simulation UI with running log panel; bottom: Kallaway.
- Text track (text in the picture/middle): Prompt / Researohere train an Al robot pig / to write infinite TV shows but it / goes horribly wrong.
- Text track (text in the picture/middle): The writers Guild is on strike / beceuse of Al. / SIMULATE STORY
- Text track (text in the picture/middle): And the result. / is a full
- Text track (text in the picture/top): Showrunner System / eubroutine. Try to come up with e / suitable title for the story you are abo / the
- [AI assistant review] Flat white/dark UI, small agent sprites, cursor and panels: screen capture of the Simulation demo/tweet.

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: screen recording / screenshot 49%, code / template render 24%, 3D render 9% (fused_agent)
- Material: the user's real material: UI screenshot
- Basis (tool measurements, not necessarily visible to the eye):
  - Rendered texture: 37% flat colour blocks, 95% of pixels use only 220 colours, 40% axis-aligned edges
  - Platform transcode (Douyin/TikTok) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content
  - 100% of sampled frames show a frontal face on a fixed camera, voice on the audio track

- Remake: Screen recording / screenshot: rebuild from a real screen recording or web screenshot; real material the user must supply: UI screenshot (whole frame)

</details>

<details class="ref"><summary>#34 00:44.711–00:45.087 · film / TV footage + code / editor overlays (subtitles, text labels, static graphics); brings in real material (clip from a film / series)</summary>

![shot_034](shots/shot_034.jpg)

**Visible on screen** (check against the frames)
- Picture: Top: black frame "THE SIMULATION" with a point of light; bottom: Kallaway.
- Framing / light: medium close-up; centred; key light frontal (from the camera side; both sides of the subject about equally bright); soft light (wide lit-to-shadow ramp); neutral tone
- Text track (subtitle/middle): ARK ELEMITARY / R-1
- Text track (text/middle): is a full
- [AI assistant review] Recognisable South Park show frame or still (flat cutout style, show logo/title card); existing TV footage, not newly made.

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: film / TV footage 55%, 2D animation 23%, 3D render 8% (fused_agent)
- ⚠️ To confirm: film / TV footage rests on a single image reader (the tools cannot measure this class): film / TV footage is easily confused with AI dramas and self-shot footage, take another look
- Material: film / TV source (rights belong to the studio): clip from a film / series
- Basis (tool measurements, not necessarily visible to the eye):
  - Platform transcode (Douyin/TikTok) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content
  - 100% of sampled frames show a frontal face on a fixed camera, voice on the audio track

- Remake: Film / TV footage: the picture is cut from an existing film, series or short drama; a remake has to find the same clip in the source and cut it (rights belong to the studio, commercial use needs a licence); without the source, shoot it yourself with the same shot size, camera setup and lighting, or approximate it with AI; real material the user must supply: clip from a film / series (whole frame)

</details>

<details class="ref"><summary>#35 00:45.087–00:50.801 · film / TV footage + code / editor overlays (subtitles, styled text); brings in real material (clip from a film / series)</summary>

![shot_035](shots/shot_035.jpg)

**Visible on screen** (check against the frames)
- Picture: Top: South Park school bus with a red-haired woman, episode frame; bottom: Kallaway.
- Framing / light: medium close-up; centred; key light frame right, three-quarter front; soft light (wide lit-to-shadow ramp); warm tone
- Text track (subtitle/middle): PAD LEMFNTARY / R- / TH PARK ELEMENTARY / TH PARK ELEMENTARY R-1
- Text track (subtitle/middle): episode. / The characters, / dialog, voices, / dialog, voices,.
- Text track (subtitle/middle): ARK / SOUTH P / CLE
- [AI assistant review] Recognisable South Park show frame or still (flat cutout style, show logo/title card); existing TV footage, not newly made.

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: film / TV footage 56%, 2D animation 22%, 3D render 8% (fused_agent)
- ⚠️ To confirm: film / TV footage rests on a single image reader (the tools cannot measure this class): film / TV footage is easily confused with AI dramas and self-shot footage, take another look
- Material: film / TV source (rights belong to the studio): clip from a film / series
- Basis (tool measurements, not necessarily visible to the eye):
  - Platform transcode (Douyin/TikTok) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content
  - 100% of sampled frames show a frontal face on a fixed camera, voice on the audio track

- Remake: Film / TV footage: the picture is cut from an existing film, series or short drama; a remake has to find the same clip in the source and cut it (rights belong to the studio, commercial use needs a licence); without the source, shoot it yourself with the same shot size, camera setup and lighting, or approximate it with AI; real material the user must supply: clip from a film / series (whole frame)

</details>

<details class="ref"><summary>#36 00:50.801–00:51.635 · live action + code / editor overlays (text labels, subtitles, title); brings in real material (live footage)</summary>

![shot_036](shots/shot_036.jpg)

**Visible on screen** (check against the frames)
- Picture: Full-frame talking head: Kallaway (black cap, black hoodie, dark bookshelf set with warm practicals) speaks to camera with hand gestures; word-by-word yellow caption lower third.
- Acting: excited (medium) · eyes wide, raised brows, direct look to camera, mouth animated; delivery: fast, upbeat explainer delivery
- Camera / lighting: close-up; eye level; tripod; soft frontal light (flat light); key light frontal (from the camera side; both sides of the subject about equally bright); lighting ratio about 1.2:1 (0.3 stops); soft light (almost no lit / shadow edge)
- Text track (text/middle): they can add
- Text track (subtitle/middle): Me.A / Mn Andreessen
- Text track (text/middle): Randy
- Text track (text/middle): more
- [AI assistant review] Single on-camera person fills the frame; captions at lower third; no b-roll in the frame.

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: live action 70%, AI-generated video 12%, AI avatar (talking head) 8% (fused_agent)
- Material: the user's real material: live footage
- Basis (tool measurements, not necessarily visible to the eye):
  - Low-light shot: 56% of the frame is near-black but grainy (not a solid fill), flat blocks cover only 7% of the lit part, and there is a face: the flat blocks / small palette come from crushed shadows, not counted as rendered texture
  - OCR reads 5 lines of small text: the frame holds a UI / document screenshot
  - Photographic texture: noise σ=0.11, 58 colours, 37% flat blocks
  - Platform transcode (Douyin/TikTok) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: Source is live action: reshoot per the shooting plan (shot size / camera setup / lighting); run rea-video plan --mode ai to remake with AI instead; real material the user must supply: live footage (whole frame)

</details>

<details class="ref"><summary>#37 00:51.635–00:55.973 · screen recording / screenshot; brings in real material (UI screenshot)</summary>

![shot_037](shots/shot_037.jpg)

**Visible on screen** (check against the frames)
- Picture: Top: Simulation map with a settings overlay panel (cast, prompt), scroll through UI; bottom: Kallaway.
- Text on objects in the scene (not subtitles): Harrison Ford, TOKEN
- Text track (text in the picture/middle): Harrison Ford / MA.ANDREESSEN MA. / ANDREESSEN / FOCUS
- Text track (text in the picture/middle): WRITE STORY / LOAD EPISODE / SET / CINEMA TICKETING
- Text track (text in the picture/middle): Randy / PROMPT / SIMULATE STORY
- Text track (text in the picture/middle): customization / to a scene. / or give / specific
- [AI assistant review] Flat white/dark UI, small agent sprites, cursor and panels: screen capture of the Simulation demo/tweet.

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: screen recording / screenshot 67%, code / template render 14%, 3D render 4% (fused_agent)
- Material: the user's real material: UI screenshot
- Basis (tool measurements, not necessarily visible to the eye):
  - OCR reads 7 lines of small text: the frame holds a UI / document screenshot
  - Rendered texture: 37% flat colour blocks, 95% of pixels use only 154 colours, 39% axis-aligned edges
  - Platform transcode (Douyin/TikTok) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content
  - 100% of sampled frames show a frontal face on a fixed camera, voice on the audio track

- Remake: Screen recording / screenshot: rebuild from a real screen recording or web screenshot; real material the user must supply: UI screenshot (whole frame)

</details>

<details class="ref"><summary>#38 00:55.973–00:57.766 · live action + code / editor overlays (subtitles); brings in real material (live footage)</summary>

![shot_038](shots/shot_038.jpg)

**Visible on screen** (check against the frames)
- Picture: Full-frame talking head: Kallaway (black cap, black hoodie, dark bookshelf set with warm practicals) speaks to camera with hand gestures; word-by-word yellow caption lower third.
- Acting: excited (medium) · eyes wide, raised brows, direct look to camera, mouth animated; delivery: fast, upbeat explainer delivery
- Camera / lighting: close-up; eye level; tripod; soft frontal light (flat light); key light frontal (from the camera side; both sides of the subject about equally bright); lighting ratio about 1.3:1 (0.4 stops); soft light (wide lit-to-shadow ramp)
- Text track (subtitle/middle): They can also / easily insert anyone
- [AI assistant review] Single on-camera person fills the frame; captions at lower third; no b-roll in the frame.

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: live action 70%, AI-generated video 12%, AI avatar (talking head) 8% (fused_agent)
- Material: the user's real material: live footage
- Basis (tool measurements, not necessarily visible to the eye):
  - Low-light shot: 55% of the frame is near-black but grainy (not a solid fill), flat blocks cover only 7% of the lit part, and there is a face: the flat blocks / small palette come from crushed shadows, not counted as rendered texture
  - Photographic texture: noise σ=0.11, 60 colours, 36% flat blocks
  - Platform transcode (Douyin/TikTok) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: Source is live action: reshoot per the shooting plan (shot size / camera setup / lighting); run rea-video plan --mode ai to remake with AI instead; real material the user must supply: live footage (whole frame)

</details>

<details class="ref"><summary>#39 00:57.766–00:58.684 · AI-generated video + code / editor overlays (subtitles, title)</summary>

![shot_039](shots/shot_039.jpg)

**Visible on screen** (check against the frames)
- Picture: Top: South Park-style Harrison Ford avatar (insert-anyone demo); bottom: Kallaway.
- Framing / light: medium close-up; centred; key light frame right, three-quarter front; soft light (wide lit-to-shadow ramp); warm tone
- Text track (subtitle/middle): Harrison Ford: Look. bovs. / r but I can't sian anything with you. / Harrison Ford / ssen:
- Text track (subtitle/middle): including you or I, / including you or I,.
- Text track (title/top): THESIMULATION / THE SIMULATION
- [AI assistant review] South Park styling with a visible "AI generated" tag or an AI likeness in show style; image output of the paper model.

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: AI-generated video 44%, 2D animation 24%, film / TV footage 16% (fused_agent)
- ⚠️ To confirm: Live action / stop motion or AI, to confirm: no AIGC label; 24fps-source marks appear in AI video, stop motion and cinema-camera footage alike
- Material: AI-generated
- Basis (tool measurements, not necessarily visible to the eye):
  - Platform transcode (Douyin/TikTok) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content
  - 100% of sampled frames show a frontal face on a fixed camera, voice on the audio track

- Remake: Source is AI-generated: remake it with a video model; which shots share a call and what it is fed (the source clip, keyframes or first / last frames) depend on the chosen model, see the generation units in the remake plan

</details>

<details class="ref"><summary>#40 00:58.684–00:59.643 · AI-generated video + code / editor overlays (subtitles, text labels, title)</summary>

![shot_040](shots/shot_040.jpg)

**Visible on screen** (check against the frames)
- Picture: Top: South Park-style Marc Andreessen avatar; bottom: Kallaway.
- Framing / light: medium close-up; centred; key light frontal (from the camera side; both sides of the subject about equally bright); soft light (wide lit-to-shadow ramp); warm tone
- Text track (subtitle/middle): Mav we ask why not? / Marc Andreessen
- Text track (text/middle): into the show..
- Text track (text/middle): What's crazy is that
- Text track (title/top): THE SIMULATION
- [AI assistant review] South Park styling with a visible "AI generated" tag or an AI likeness in show style; image output of the paper model.

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: AI-generated video 43%, 2D animation 24%, film / TV footage 16% (fused_agent)
- ⚠️ To confirm: Live action / stop motion or AI, to confirm: no AIGC label; 24fps-source marks appear in AI video, stop motion and cinema-camera footage alike
- Material: AI-generated
- Basis (tool measurements, not necessarily visible to the eye):
  - Rendered texture: 34% flat colour blocks, 95% of pixels use only 202 colours, 40% axis-aligned edges
  - Platform transcode (Douyin/TikTok) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content
  - 100% of sampled frames show a frontal face on a fixed camera, voice on the audio track

- Remake: Source is AI-generated: remake it with a video model; which shots share a call and what it is fed (the source clip, keyframes or first / last frames) depend on the chosen model, see the generation units in the remake plan

</details>

<details class="ref"><summary>#41 00:59.643–01:02.563 · live action + code / editor overlays (text labels, subtitles, title); brings in real material (live footage)</summary>

![shot_041](shots/shot_041.jpg)

**Visible on screen** (check against the frames)
- Picture: Full-frame talking head: Kallaway (black cap, black hoodie, dark bookshelf set with warm practicals) speaks to camera with hand gestures; word-by-word yellow caption lower third.
- Acting: excited (medium) · eyes wide, raised brows, direct look to camera, mouth animated; delivery: fast, upbeat explainer delivery
- Camera / lighting: close-up; eye level; tripod; three-quarter key + fill (standard set-up); key light frame right, three-quarter front; lighting ratio about 1.6:1 (0.7 stops); soft light (wide lit-to-shadow ramp)
- Text track (text/bottom): II
- Text track (subtitle/middle): What's crazy is that / this is real / and works / today.
- Text track (subtitle/middle): STOP WHEN / 3991
- Text track (text/middle): RED LIGHTS FLASH
- [AI assistant review] Single on-camera person fills the frame; captions at lower third; no b-roll in the frame.

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: live action 70%, AI-generated video 12%, AI avatar (talking head) 8% (fused_agent)
- Material: the user's real material: live footage
- Basis (tool measurements, not necessarily visible to the eye):
  - Low-light shot: 53% of the frame is near-black but grainy (not a solid fill), flat blocks cover only 6% of the lit part, and there is a face: the flat blocks / small palette come from crushed shadows, not counted as rendered texture
  - Photographic texture: noise σ=0.12, 59 colours, 34% flat blocks
  - Platform transcode (Douyin/TikTok) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: Source is live action: reshoot per the shooting plan (shot size / camera setup / lighting); run rea-video plan --mode ai to remake with AI instead; real material the user must supply: live footage (whole frame)

</details>

<details class="ref"><summary>#42 01:02.563–01:05.357 · film / TV footage + code / editor overlays (subtitles, title, static graphics); brings in real material (clip from a film / series)</summary>

![shot_042](shots/shot_042.jpg)

**Visible on screen** (check against the frames)
- Picture: Top: South Park school bus with STOP sign; bottom: Kallaway.
- Framing / light: medium close-up; centred; key light frame right, three-quarter front; hard light (sharp shadow edge); neutral tone
- Text track (subtitle/middle): STOP WHEN / 3991 / RED LIGHTS FLASH
- Text track (subtitle/middle): they just used / South Park / to demonstrate / the tech
- Text track (title/top): Chefaid / SCHOOL BUS / Chef aid / Chef_aid
- Text track (title/top): SCHOOL BUS / STOP WHEN
- [AI assistant review] Recognisable South Park show frame or still (flat cutout style, show logo/title card); existing TV footage, not newly made.

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: film / TV footage 59%, 2D animation 21%, 3D render 7% (fused_agent)
- ⚠️ To confirm: film / TV footage rests on a single image reader (the tools cannot measure this class): film / TV footage is easily confused with AI dramas and self-shot footage, take another look
- Material: film / TV source (rights belong to the studio): clip from a film / series
- Basis (tool measurements, not necessarily visible to the eye):
  - Platform transcode (Douyin/TikTok) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content
  - 100% of sampled frames show a frontal face on a fixed camera, voice on the audio track

- Remake: Film / TV footage: the picture is cut from an existing film, series or short drama; a remake has to find the same clip in the source and cut it (rights belong to the studio, commercial use needs a licence); without the source, shoot it yourself with the same shot size, camera setup and lighting, or approximate it with AI; real material the user must supply: clip from a film / series (whole frame)

</details>

<details class="ref"><summary>#43 01:05.357–01:05.691 · film / TV footage + code / editor overlays (text labels, static graphics); brings in real material (clip from a film / series)</summary>

![shot_043](shots/shot_043.jpg)

**Visible on screen** (check against the frames)
- Picture: Top: South Park school bus close; bottom: Kallaway.
- Framing / light: medium close-up; centred; key light frame right, three-quarter front; hard light (sharp shadow edge); warm tone
- Text track (text/middle): and they don't plan
- [AI assistant review] Recognisable South Park show frame or still (flat cutout style, show logo/title card); existing TV footage, not newly made.

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: film / TV footage 56%, 2D animation 22%, 3D render 8% (fused_agent)
- ⚠️ To confirm: film / TV footage rests on a single image reader (the tools cannot measure this class): film / TV footage is easily confused with AI dramas and self-shot footage, take another look
- Material: film / TV source (rights belong to the studio): clip from a film / series
- Basis (tool measurements, not necessarily visible to the eye):
  - Platform transcode (Douyin/TikTok) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: Film / TV footage: the picture is cut from an existing film, series or short drama; a remake has to find the same clip in the source and cut it (rights belong to the studio, commercial use needs a licence); without the source, shoot it yourself with the same shot size, camera setup and lighting, or approximate it with AI; real material the user must supply: clip from a film / series (whole frame)

</details>

<details class="ref"><summary>#44 01:05.691–01:07.150 · live action + code / editor overlays (text labels, subtitles, title); brings in real material (live footage)</summary>

![shot_044](shots/shot_044.jpg)

**Visible on screen** (check against the frames)
- Picture: Full-frame talking head: Kallaway (black cap, black hoodie, dark bookshelf set with warm practicals) speaks to camera with hand gestures; word-by-word yellow caption lower third.
- Acting: excited (medium) · eyes wide, raised brows, direct look to camera, mouth animated; delivery: fast, upbeat explainer delivery
- Camera / lighting: close-up; eye level; tripod; soft frontal light (flat light); key light frontal (from the camera side; both sides of the subject about equally bright); lighting ratio about 1.1:1 (0.1 stops); soft light (almost no lit / shadow edge)
- Text track (text/middle): to make more episodes
- Text track (subtitle/middle): 0:06/11:05 / 10:19 AM  Jul 18, 2023  7.5M Views
- Text track (text/middle): because
- Text track (title/top): The Simulation / @fablesimulation / Announcing our paper on Generative TV & 
- [AI assistant review] Single on-camera person fills the frame; captions at lower third; no b-roll in the frame.

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: live action 70%, AI-generated video 12%, AI avatar (talking head) 8% (fused_agent)
- Material: the user's real material: live footage
- Basis (tool measurements, not necessarily visible to the eye):
  - Low-light shot: 50% of the frame is near-black but grainy (not a solid fill), flat blocks cover only 7% of the lit part, and there is a face: the flat blocks / small palette come from crushed shadows, not counted as rendered texture
  - Photographic texture: noise σ=0.11, 62 colours, 32% flat blocks
  - Platform transcode (Douyin/TikTok) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: Source is live action: reshoot per the shooting plan (shot size / camera setup / lighting); run rea-video plan --mode ai to remake with AI instead; real material the user must supply: live footage (whole frame)

</details>

<details class="ref"><summary>#45 01:07.150–01:08.652 · screen recording / screenshot; brings in real material (UI screenshot)</summary>

![shot_045](shots/shot_045.jpg)

**Visible on screen** (check against the frames)
- Picture: Top: screenshot of the Fable paper tweet "Announcing our paper on Generative TV & Showrunner Agents" over a map video; bottom: Kallaway.
- Text track (text in the picture/middle): THE SIMULATION / e Fink / le Fink
- Text track (text in the picture/middle): own the IP.
- Text track (text in the picture/middle): But they do have
- Text track (text in the picture/top): @fablesimulation / Announcing our paper on Generative TV & 
- [AI assistant review] Flat white/dark UI, small agent sprites, cursor and panels: screen capture of the Simulation demo/tweet.

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: screen recording / screenshot 49%, code / template render 21%, 3D render 10% (fused_agent)
- Material: the user's real material: UI screenshot
- Basis (tool measurements, not necessarily visible to the eye):
  - Platform transcode (Douyin/TikTok) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content
  - 100% of sampled frames show a frontal face on a fixed camera, voice on the audio track

- Remake: Screen recording / screenshot: rebuild from a real screen recording or web screenshot; real material the user must supply: UI screenshot (whole frame)

</details>

<details class="ref"><summary>#46 01:08.652–01:10.279 · live action + code / editor overlays (subtitles); brings in real material (live footage)</summary>

![shot_046](shots/shot_046.jpg)

**Visible on screen** (check against the frames)
- Picture: Full-frame talking head: Kallaway (black cap, black hoodie, dark bookshelf set with warm practicals) speaks to camera with hand gestures; word-by-word yellow caption lower third.
- Acting: excited (medium) · eyes wide, raised brows, direct look to camera, mouth animated; delivery: fast, upbeat explainer delivery
- Camera / lighting: close-up; eye level; tripod; three-quarter key + fill (standard set-up); key light frame right, three-quarter front; lighting ratio about 1.4:1 (0.5 stops); hard light (sharp shadow edge)
- Text track (subtitle/middle): But they do have / seven of their
- [AI assistant review] Single on-camera person fills the frame; captions at lower third; no b-roll in the frame.

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: live action 70%, AI-generated video 12%, AI avatar (talking head) 8% (fused_agent)
- Material: the user's real material: live footage
- Basis (tool measurements, not necessarily visible to the eye):
  - Low-light shot: 52% of the frame is near-black but grainy (not a solid fill), flat blocks cover only 6% of the lit part, and there is a face: the flat blocks / small palette come from crushed shadows, not counted as rendered texture
  - Photographic texture: noise σ=0.13, 60 colours, 33% flat blocks
  - Platform transcode (Douyin/TikTok) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: Source is live action: reshoot per the shooting plan (shot size / camera setup / lighting); run rea-video plan --mode ai to remake with AI instead; real material the user must supply: live footage (whole frame)

</details>

<details class="ref"><summary>#47 01:10.279–01:12.823 · 3D render + code / editor overlays (subtitles, title, static graphics); brings in real material (screen recording)</summary>

![shot_047](shots/shot_047.jpg)

**Visible on screen** (check against the frames)
- Picture: Top: tweet screenshot from The Simulation account about seven original shows; bottom: Kallaway.
- Framing / light: medium close-up; centred; camera push-in; key light frame right, three-quarter front; soft light (wide lit-to-shadow ramp); neutral tone
- Text track (subtitle/middle): Simulations with attached AI TV shows la / A space exploration simulation 'The Priz / Simulations with attached AI TV shows la / A space exploration simulation 'The Priz
- Text track (subtitle/middle): A satire of Silicon Valley simulation 'E / A playful detective simulation about 'Ch / A satire of Silicon Valley simulation 'E / A satire of Silicon Valley simulation 'E
- Text track (subtitle/middle): own original shows. / own original shows / lined up / to release
- Text track (title/top): The Simulation / @fablesimulation / We are working with creators and will be
- [AI assistant review] Flat white/dark UI, small agent sprites, cursor and panels: screen capture of the Simulation demo/tweet.

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: 3D render 45%, AI-generated video 17%, live action 14% (fused_agent)
- Material: mixed (includes real material): screen recording
  - screen recording: a light UI panel holding 7 text items (7 of them small type)
- Basis (tool measurements, not necessarily visible to the eye):
  - Platform transcode (Douyin/TikTok) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: 3D render: a video model gives an approximation (see the generation units); for precise multiple angles, model in 3D and render in Blender; real material the user must supply: screen recording (part of the frame x4% y13% w93% h25%)

</details>

<details class="ref"><summary>#48 01:12.823–01:15.617 · live action + code / editor overlays (subtitles); brings in real material (live footage)</summary>

![shot_048](shots/shot_048.jpg)

**Visible on screen** (check against the frames)
- Picture: Full-frame talking head: Kallaway (black cap, black hoodie, dark bookshelf set with warm practicals) speaks to camera with hand gestures; word-by-word yellow caption lower third.
- Acting: excited (medium) · eyes wide, raised brows, direct look to camera, mouth animated; delivery: fast, upbeat explainer delivery
- Camera / lighting: close-up; eye level; tripod; three-quarter key + fill (standard set-up); key light frame right, three-quarter front; lighting ratio about 1.7:1 (0.7 stops); soft light (wide lit-to-shadow ramp)
- Text track (subtitle/middle): how this platform / doesn't / completely change / animated content.
- [AI assistant review] Single on-camera person fills the frame; captions at lower third; no b-roll in the frame.

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: live action 70%, AI-generated video 12%, AI avatar (talking head) 8% (fused_agent)
- Material: the user's real material: live footage
- Basis (tool measurements, not necessarily visible to the eye):
  - Low-light shot: 51% of the frame is near-black but grainy (not a solid fill), flat blocks cover only 6% of the lit part, and there is a face: the flat blocks / small palette come from crushed shadows, not counted as rendered texture
  - Photographic texture: noise σ=0.12, 61 colours, 33% flat blocks
  - Platform transcode (Douyin/TikTok) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: Source is live action: reshoot per the shooting plan (shot size / camera setup / lighting); run rea-video plan --mode ai to remake with AI instead; real material the user must supply: live footage (whole frame)

</details>

<details class="ref"><summary>#49 01:15.617–01:16.451 · live action + code / editor overlays (text labels); brings in real material (live footage)</summary>

![shot_049](shots/shot_049.jpg)

**Visible on screen** (check against the frames)
- Picture: Full-frame talking head: Kallaway (black cap, black hoodie, dark bookshelf set with warm practicals) speaks to camera with hand gestures; word-by-word yellow caption lower third.
- Acting: excited (medium) · eyes wide, raised brows, direct look to camera, mouth animated; delivery: fast, upbeat explainer delivery
- Camera / lighting: extreme close-up; eye level; tripod; three-quarter key + fill (standard set-up); key light frame right, three-quarter front; lighting ratio about 1.4:1 (0.5 stops); soft light (wide lit-to-shadow ramp)
- Text track (text/bottom): O
- Text track (text/middle): animated content.
- [AI assistant review] Single on-camera person fills the frame; captions at lower third; no b-roll in the frame.

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: live action 70%, AI-generated video 12%, AI avatar (talking head) 8% (fused_agent)
- Material: the user's real material: live footage
- Basis (tool measurements, not necessarily visible to the eye):
  - Low-light shot: 51% of the frame is near-black but grainy (not a solid fill), flat blocks cover only 6% of the lit part, and there is a face: the flat blocks / small palette come from crushed shadows, not counted as rendered texture
  - Photographic texture: noise σ=0.13, 64 colours, 35% flat blocks
  - Platform transcode (Douyin/TikTok) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: Source is live action: reshoot per the shooting plan (shot size / camera setup / lighting); run rea-video plan --mode ai to remake with AI instead; real material the user must supply: live footage (whole frame)

</details>

<details class="ref"><summary>#50 01:16.451–01:18.161 · film / TV footage + code / editor overlays (subtitles, title); brings in real material (clip from a film / series)</summary>

![shot_050](shots/shot_050.jpg)

**Visible on screen** (check against the frames)
- Picture: Top: South Park town with "THE SIMULATION" title card; bottom: Kallaway.
- Framing / light: medium close-up; centred; key light frame right, three-quarter front; soft light (wide lit-to-shadow ramp); neutral tone
- Text track (subtitle/bottom): 111 / So
- Text track (subtitle/middle): LOAD LAST SAVE / OUTH / NEW SIMULATION
- Text track (subtitle/middle): EDIT SCENE / ARK / OUTH / LOAD LAST SAVE
- Text track (subtitle/middle): The team calls it / The Simulation. / EDIT SCENE
- [AI assistant review] Recognisable South Park show frame or still (flat cutout style, show logo/title card); existing TV footage, not newly made.

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: film / TV footage 66%, 2D animation 16%, AI-generated video 4% (fused_agent)
- ⚠️ To confirm: film / TV footage rests on a single image reader (the tools cannot measure this class): film / TV footage is easily confused with AI dramas and self-shot footage, take another look
- Material: film / TV source (rights belong to the studio): clip from a film / series
- Basis (tool measurements, not necessarily visible to the eye):
  - Low-light shot: 23% of the frame is near-black but grainy (not a solid fill), flat blocks cover only 5% of the lit part, and there is a face: the flat blocks / small palette come from crushed shadows, not counted as rendered texture
  - Photographic texture: noise σ=0.24, 301 colours, 15% flat blocks
  - Platform transcode (Douyin/TikTok) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content
  - 100% of sampled frames show a frontal face on a fixed camera, voice on the audio track

- Remake: Film / TV footage: the picture is cut from an existing film, series or short drama; a remake has to find the same clip in the source and cut it (rights belong to the studio, commercial use needs a licence); without the source, shoot it yourself with the same shot size, camera setup and lighting, or approximate it with AI; real material the user must supply: clip from a film / series (whole frame)

</details>

<details class="ref"><summary>#51 01:18.161–01:19.204 · live action + code / editor overlays (text labels); brings in real material (live footage)</summary>

![shot_051](shots/shot_051.jpg)

**Visible on screen** (check against the frames)
- Picture: Full-frame talking head: Kallaway (black cap, black hoodie, dark bookshelf set with warm practicals) speaks to camera with hand gestures; word-by-word yellow caption lower third.
- Acting: excited (medium) · eyes wide, raised brows, direct look to camera, mouth animated; delivery: fast, upbeat explainer delivery
- Camera / lighting: close-up; eye level; tripod; three-quarter key + fill (standard set-up); key light frame right, three-quarter front; lighting ratio about 1.7:1 (0.8 stops); soft light (wide lit-to-shadow ramp)
- Text track (text/middle): Sounds fitting.
- [AI assistant review] Single on-camera person fills the frame; captions at lower third; no b-roll in the frame.

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: live action 70%, AI-generated video 12%, AI avatar (talking head) 8% (fused_agent)
- Material: the user's real material: live footage
- Basis (tool measurements, not necessarily visible to the eye):
  - Low-light shot: 53% of the frame is near-black but grainy (not a solid fill), flat blocks cover only 6% of the lit part, and there is a face: the flat blocks / small palette come from crushed shadows, not counted as rendered texture
  - Photographic texture: noise σ=0.11, 66 colours, 34% flat blocks
  - Platform transcode (Douyin/TikTok) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: Source is live action: reshoot per the shooting plan (shot size / camera setup / lighting); run rea-video plan --mode ai to remake with AI instead; real material the user must supply: live footage (whole frame)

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
