# How this video was made: 7420442236481047850.mp4

**In one line**: Kallaway presents Alex Lab, a Russian engineer building a working Iron Man suit, using split-screen real workshop footage over Kallaway on camera in a 46 s story.
**How it was made**: Mixed production: live action or AI, to confirm 74% + live action 20% + 3D render 6%

- 0:46 · vertical 9:16 · 50 shots, 0.9s each on average
- Confidence 67%, based on: tool measurements + AI assistant reviewed 50 shots
- ⚠️ 40 points are uncertain, see “Open questions”

![storyboard](storyboard.jpg)

# Part one · Breakdown: how this video is built

## What makes it work

- **The hook**: 0-3.7s: "Check this out. This guy's building a real Iron Man suit in his garage." Top half a hand-held helmet with glowing eyes, news banner "RUSSIAN ENGINEER BUILDS IRONMAN SUIT"; bottom half Kallawa
- 0-1s: a physical, instantly recognisable object (Iron Man helmet) with blue glowing eyes before any words
- 3.8s: "But to do it, he had to invent..." immediate twist and whoosh SFX
- 12-35s: three concrete inventions listed with matching footage each, a new picture every ~1 s
- 36-46s: "six years" kinetic text and an Iron Man film clip close the loop

## Production pipeline at a glance

| Stage | What this video uses | Remake approach |
|---|---|---|
| **Base picture** | film / TV footage 33 shots (67%), live action 11 shots (20%), AI-generated video 3 shots (7%), 3D render 3 shots (6%); includes real material in 44 shots (87%) | filmed in 2 scenes; AI in 4 generations; cut from the source film |
| **Packaging** | styled text ×9 (large size, tilted, yellow fill, pop-in entrance): "REPRESENT", "ASCLU", "REPRESENT", "REPRESENT", "REPRESNT", "REPRESENT" …; text label ×125: "Check this out", "REPRESEY", "This guy is bu", "in his garage.", "S", "But to do it," …; SFX hits on: text label in ×3, cut ×2, styled text in ×1; 1 persistent layers (unchanged across cuts: lay each on once for its span, not per shot): text label "REPRESE" 8.9–34.1s (5 spans) | export `packaging/overlays.ass` for timeline alignment |
| **Sound** | voice（TTS voice-over）, 2 distinct effects (6 hits) | voice: TTS voice-over; effects: add from a library at the listed times |

## Content and structure

**Narrative line**

Keep this line in a remake: same order, same job at each step, with the point refilled from your own cases, numbers and material, so it is more than a change of subject.

| Time | Shots | Job | What it says |
|---|---|---|---|
| 0.0–3.8s | #1–#5 | grab attention | Show a real object and a bold claim: a guy builds an Iron Man suit in his garage |
| 3.8–8.9s | #6–#11 | turn | The catch: he had to invent a hydrogen reactor; "it's insane" raises stakes |
| 8.9–13.7s | #12–#16 | set the scene | Introduce Alex, a Russian engineer nicknamed the real Tony Stark |
| 13.7–33.6s | #17–#35 | show evidence | Three inventions that make the suit functional: reactor, pneumatic sensors, plasma thrusters |
| 33.6–40.5s | #36–#43 | turn | The craziest part: six years documented on YouTube with millions of views |
| 40.5–46.5s | #44–#50 | deliver the conclusion | The finished suit debuts soon; built from scraps in a cave |

**Script** (local speech recognition, unchecked; trust on-screen subtitles for names and homophones)

| Time | Who | Line | Delivery |
|---|---|---|---|
| 0.0–3.7s | narration | Check this out This guy's building a real I Man suit in his garage. | measured: rate fast (3.8 words/s), wide pitch movement |
| 3.7–7.8s | narration | But to do it, he had to invent the world's first personal hydrogen reactor. | measured: rate fast (3.4 words/s) |
| 7.8–8.4s | narration | It's insane. | measured: rate normal (3.0 words/s), flatter than the other lines, lower than this speaker's other lines |
| 8.4–9.1s | narration | This is Alex. | fast, upbeat explainer delivery; measured: rate fast (4.3 words/s), flatter than the other lines, lower than this speaker's other lines |
| 9.1–17.0s | narration | he's a Russian engineer and his fans call him the real Tony Star Now in order to make the suit functional, he had to invent a bunch of new things. | measured: rate fast (3.8 words/s), wide pitch movement |
| 17.0–18.1s | narration | The reactor is one. | measured: rate fast (3.8 words/s), wide pitch movement |
| 18.1–23.9s | narration | But he also built this, a pneumatic sensor system that links the suit's movement with his own, so when he flexes, | measured: rate fast (3.7 words/s), wide pitch movement |
| 23.9–26.0s | narration | it flexes, just like the one in the movie, | measured: rate fast (4.2 words/s), wide pitch movement |
| 26.0–30.8s | narration | he also designed a plasma propulsion system to make the jet thrusters and cutters actually work. | measured: rate normal (3.3 words/s), wide pitch movement, higher than this speaker's other lines |
| 31.1–31.6s | narration | Prety nuts, | fast, upbeat explainer delivery; measured: rate fast (3.7 words/s), flatter than the other lines |
| 31.6–37.3s | narration | but the craziest part of all is that he's been documenting the whole journey on YouTube six years countless videos, | measured: rate fast (3.5 words/s) |
| 37.3–46.5s | narration | his channel is called Alex Lap and every video has millions of views Now after six years the fully finished suit is about to debut soon and he really did it in a cave with a box of scraps. | measured: rate fast (4.2 words/s), wide pitch movement |

## Shot list

| # | Frame | Time | What it says | Picture | Camera | Made with |
|---|---|---|---|---|---|---|
| 1 | ![#1](shots/shot_001_first.jpg) | 0:00.0 · 0.4s | grab attention: Show a real object and a bold claim: a guy b… | Top: man holding a purple-grey Iron Man style helmet with gl… | smooth move | film / TV footage |
| 2 | ![#2](shots/shot_002_first.jpg) | 0:00.4 · 0.9s | grab attention: Show a real object and a bold claim: a guy b… | Top: workshop, half-built Iron Man suit on a stand with red … | smooth move | film / TV footage |
| 3 | ![#3](shots/shot_003_first.jpg) | 0:01.3 · 0.7s | grab attention: Show a real object and a bold claim: a guy b… | Top: armoured gauntlet and arm being assembled, same lower-t… | smooth move | film / TV footage |
| 4 | ![#4](shots/shot_004_first.jpg) | 0:02.0 · 0.9s | grab attention: Show a real object and a bold claim: a guy b… | Top: helmet and chest piece closeup, banner; bottom: Kallawa… | smooth move | film / TV footage |
| 5 | ![#5](shots/shot_005_first.jpg) | 0:02.9 · 0.8s | grab attention: Show a real object and a bold claim: a guy b… | Top: bearded man next to the suit in blue light, banner; bot… | smooth move | film / TV footage |
| 6 | ![#6](shots/shot_006_first.jpg) | 0:03.8 · 0.7s | turn: The catch: he had to invent a hydrogen reactor; "it's … | Full-frame talking head: Kallaway (black cap, black hoodie, … | smooth move | live action |
| 7 | ![#7](shots/shot_007_first.jpg) | 0:04.4 · 1.0s | turn: The catch: he had to invent a hydrogen reactor; "it's … | Top: engineering blueprints and machined parts on a desk; bo… | smooth move | film / TV footage |
| 8 | ![#8](shots/shot_008_first.jpg) | 0:05.4 · 0.7s | turn: The catch: he had to invent a hydrogen reactor; "it's … | Top: man working with tools on the helmet in a garage; botto… | smooth move | film / TV footage |
| 9 | ![#9](shots/shot_009_first.jpg) | 0:06.1 · 0.9s | turn: The catch: he had to invent a hydrogen reactor; "it's … | Top: glowing blue arc reactor close up; bottom: Kallaway. | smooth move | film / TV footage |
| 10 | ![#10](shots/shot_010_first.jpg) | 0:07.0 · 1.3s | turn: The catch: he had to invent a hydrogen reactor; "it's … | Top: chest reactor lit on armoured torso, red arrow; bottom:… | smooth move | film / TV footage |
| 11 | ![#11](shots/shot_011_first.jpg) | 0:08.3 · 0.6s | turn: The catch: he had to invent a hydrogen reactor; "it's … | Full-frame talking head: Kallaway (black cap, black hoodie, … | smooth move | live action |
| 12 | ![#12](shots/shot_012_first.jpg) | 0:08.9 · 1.1s | set the scene: Introduce Alex, a Russian engineer nicknamed … | Top: portrait of Alex, a man in a tan t-shirt in a workshop;… | static (subject moves) | film / TV footage |
| 13 | ![#13](shots/shot_013_first.jpg) | 0:10.0 · 0.7s | set the scene: Introduce Alex, a Russian engineer nicknamed … | Top: welding sparks in a dark workshop; bottom: Kallaway. | smooth move | film / TV footage |
| 14 | ![#14](shots/shot_014_first.jpg) | 0:10.7 · 0.6s | set the scene: Introduce Alex, a Russian engineer nicknamed … | Top: welder working on a metal suit piece; bottom: Kallaway. | smooth move | film / TV footage |
| 15 | ![#15](shots/shot_015_first.jpg) | 0:11.3 · 1.2s | set the scene: Introduce Alex, a Russian engineer nicknamed … | Top: dark smoky render of a chained armoured bust with glowi… | smooth move | 3D render |
| 16 | ![#16](shots/shot_016_first.jpg) | 0:12.5 · 1.2s | set the scene: Introduce Alex, a Russian engineer nicknamed … | Top: Alex standing by the finished suit with blue-lit eyes; … | smooth move | film / TV footage |
| 17 | ![#17](shots/shot_017_first.jpg) | 0:13.7 · 1.7s | show evidence: Three inventions that make the suit functiona… | Full-frame talking head: Kallaway (black cap, black hoodie, … | smooth move | live action |
| 18 | ![#18](shots/shot_018_first.jpg) | 0:15.4 · 0.6s | show evidence: Three inventions that make the suit functiona… | Top: man with hand on face lifting a helmet visor; bottom: K… | smooth move | film / TV footage |
| 19 | ![#19](shots/shot_019_first.jpg) | 0:16.1 · 1.0s | show evidence: Three inventions that make the suit functiona… | Top: hammer forging glowing metal, sparks; bottom: Kallaway. | smooth move | film / TV footage |
| 20 | ![#20](shots/shot_020_first.jpg) | 0:17.1 · 1.1s | show evidence: Three inventions that make the suit functiona… | Top: suit reactor glowing on chest, workshop; bottom: Kallaw… | smooth move | film / TV footage |
| 21 | ![#21](shots/shot_021_first.jpg) | 0:18.1 · 1.0s | show evidence: Three inventions that make the suit functiona… | Full-frame talking head: Kallaway (black cap, black hoodie, … | smooth move | live action |
| 22 | ![#22](shots/shot_022_first.jpg) | 0:19.1 · 0.5s | show evidence: Three inventions that make the suit functiona… | Full-frame talking head: Kallaway (black cap, black hoodie, … | smooth move | live action |
| 23 | ![#23](shots/shot_023_first.jpg) | 0:19.6 · 1.3s | show evidence: Three inventions that make the suit functiona… | Top: pneumatic arm assembly on a bench; bottom: Kallaway. | smooth move | film / TV footage |
| 24 | ![#24](shots/shot_024_first.jpg) | 0:20.9 · 1.6s | show evidence: Three inventions that make the suit functiona… | Top: mechanical arm linkages, red tubing; bottom: Kallaway. | smooth move | film / TV footage |
| 25 | ![#25](shots/shot_025_first.jpg) | 0:22.4 · 0.6s | show evidence: Three inventions that make the suit functiona… | Full-frame talking head: Kallaway (black cap, black hoodie, … | smooth move | live action |
| 26 | ![#26](shots/shot_026_first.jpg) | 0:23.0 · 1.3s | show evidence: Three inventions that make the suit functiona… | Top: red mechanical arm rig; bottom: Kallaway. | smooth move | film / TV footage |
| 27 | ![#27](shots/shot_027_first.jpg) | 0:24.3 · 0.8s | show evidence: Three inventions that make the suit functiona… | Top: man in AC/DC shirt demonstrating arm rig; bottom: Kalla… | smooth move | film / TV footage |
| 28 | ![#28](shots/shot_028_first.jpg) | 0:25.1 · 0.9s | show evidence: Three inventions that make the suit functiona… | Full-frame talking head: Kallaway (black cap, black hoodie, … | smooth move | live action |
| 29 | ![#29](shots/shot_029_first.jpg) | 0:26.0 · 1.3s | show evidence: Three inventions that make the suit functiona… | Top: man with blue chest glow, wearing the harness; bottom: … | smooth move | film / TV footage |
| 30 | ![#30](shots/shot_030_first.jpg) | 0:27.2 · 2.3s | show evidence: Three inventions that make the suit functiona… | Top: man in harness with propulsion rig, garage; bottom: Kal… | smooth move | film / TV footage |
| 31 | ![#31](shots/shot_031_first.jpg) | 0:29.6 · 0.6s | show evidence: Three inventions that make the suit functiona… | Top: bright plasma flame and sparks from cutter; bottom: Kal… | smooth move | film / TV footage |
| 32 | ![#32](shots/shot_032_first.jpg) | 0:30.2 · 0.6s | show evidence: Three inventions that make the suit functiona… | Top: workshop with tool walls and test rig; bottom: Kallaway… | smooth move | film / TV footage |
| 33 | ![#33](shots/shot_033_first.jpg) | 0:30.8 · 0.8s | show evidence: Three inventions that make the suit functiona… | Full-frame talking head: Kallaway (black cap, black hoodie, … | smooth move | live action |
| 34 | ![#34](shots/shot_034_first.jpg) | 0:31.6 · 1.0s | show evidence: Three inventions that make the suit functiona… | Top: man gesturing in garage with chest glow; bottom: Kallaw… | static (subject moves) | film / TV footage |
| 35 | ![#35](shots/shot_035_first.jpg) | 0:32.6 · 1.0s | show evidence: Three inventions that make the suit functiona… | Top: man arms raised, chest reactor glowing; bottom: Kallawa… | smooth move | film / TV footage |
| 36 | ![#36](shots/shot_036_first.jpg) | 0:33.6 · 0.9s | turn: The craziest part: six years documented on YouTube wit… | Top: man in work shirt in garage; bottom: Kallaway. | static (subject moves) | film / TV footage |
| 37 | ![#37](shots/shot_037_first.jpg) | 0:34.5 · 0.8s | turn: The craziest part: six years documented on YouTube wit… | Full-frame talking head: Kallaway (black cap, black hoodie, … | smooth move | live action |
| 38 | ![#38](shots/shot_038_first.jpg) | 0:35.3 · 1.0s | turn: The craziest part: six years documented on YouTube wit… | Top: kinetic "SIX YEARS" title graphic over a man in a tank … | smooth move | film / TV footage |
| 39 | ![#39](shots/shot_039_first.jpg) | 0:36.3 · 0.5s | turn: The craziest part: six years documented on YouTube wit… | Top: welding arc glow close on suit; bottom: Kallaway. | smooth move | film / TV footage |
| 40 | ![#40](shots/shot_040_first.jpg) | 0:36.9 · 0.4s | turn: The craziest part: six years documented on YouTube wit… | Top: bearded man with glasses at desk with laptop; bottom: K… | smooth move | film / TV footage |
| 41 | ![#41](shots/shot_041_first.jpg) | 0:37.3 · 1.7s | turn: The craziest part: six years documented on YouTube wit… | Top: "ALEX LAB" channel logo on a blueprint wall; bottom: Ka… | smooth move | AI-generated video |
| 42 | ![#42](shots/shot_042_first.jpg) | 0:39.0 · 0.5s | turn: The craziest part: six years documented on YouTube wit… | Top: man at lathe machining a part; bottom: Kallaway. | smooth move | film / TV footage |
| 43 | ![#43](shots/shot_043_first.jpg) | 0:39.5 · 0.9s | turn: The craziest part: six years documented on YouTube wit… | Top: purple-chrome helmet close-up; bottom: Kallaway. | smooth move | 3D render |
| 44 | ![#44](shots/shot_044_first.jpg) | 0:40.5 · 1.0s | deliver the conclusion: The finished suit debuts soon; built… | Full-frame talking head: Kallaway (black cap, black hoodie, … | smooth move | live action |
| 45 | ![#45](shots/shot_045_first.jpg) | 0:41.5 · 1.0s | deliver the conclusion: The finished suit debuts soon; built… | Top: dark glossy helmet, studio render look; bottom: Kallawa… | handheld shake | AI-generated video |
| 46 | ![#46](shots/shot_046_first.jpg) | 0:42.5 · 0.7s | deliver the conclusion: The finished suit debuts soon; built… | Top: helmet with chains and rim light; bottom: Kallaway. | smooth move | AI-generated video |
| 47 | ![#47](shots/shot_047_first.jpg) | 0:43.2 · 0.7s | deliver the conclusion: The finished suit debuts soon; built… | Top: finished suit hanging on chains, dark smoke; bottom: Ka… | static | 3D render |
| 48 | ![#48](shots/shot_048_first.jpg) | 0:43.9 · 0.8s | deliver the conclusion: The finished suit debuts soon; built… | Full-frame talking head: Kallaway (black cap, black hoodie, … | smooth move | live action |
| 49 | ![#49](shots/shot_049_first.jpg) | 0:44.7 · 0.8s | deliver the conclusion: The finished suit debuts soon; built… | Top: man in tank top lifting helmet; bottom: Robert Downey J… | smooth move | film / TV footage |
| 50 | ![#50](shots/shot_050_first.jpg) | 0:45.4 · 1.1s | deliver the conclusion: The finished suit debuts soon; built… | Top: Iron Man helmet closing with glowing eyes (film clip, g… | smooth move | film / TV footage |

## Cast, scenes and props

- **Visual style**: Real handheld workshop and press footage (grainy, warm sparks, blue glow) over a soft-lit studio talking head; dark moody grade.

| Id | Name | Kind | Look | Role | Voice | Shots |
|---|---|---|---|---|---|---|
| A | Kane Kallaway | person | Black cap, black hoodie with small logo, dark shelves with warm practicals | narrator on camera | fast upbeat explainer | #1, #6, #11, #17 |
| B | Alex (Alex Lab) | person | Bearded man, short hair, tan or grey tee, workshop | subject | none | #12, #16, #27, #36, #40, #49 |

- Character consistency: Kane Kallaway, Alex (Alex Lab) appear across multiple shots; lock an anchor image first and feed it as reference in later shots

**Scenes**

| Scene | Where | When | Set / light | Shots |
|---|---|---|---|---|
| S1 | Alex garage workshop | n/a | tool walls, welding, blue light | #1–#49 |
| S2 | Studio set | n/a | dark bookshelf, warm practicals | #6, #11, #17 |

**Props / products / logos**

- Iron Man suit and helmet (shots #1–#4, #43, #45–#47): hero object
- arc reactor (shots #9, #10, #20, #29, #35): blue glowing chest piece
- Alex Lab logo (shots #41): YouTube channel

## Camera and lighting

- Framing: shot size close-up 100%; camera angle eye level; subject is a face (shot size from face height)
- Camera: moving camera (gimbal / handheld pan) 100%; typical move push-in
- Lighting: soft front key, warm practical background (image reading; pixel measurements in the fold below)
- Grade: natural (close to the original colours); normal saturation, normal contrast, normal blacks, overall neutral

<details class="ref"><summary>Per-item measurements and image readings (21)</summary>

| Aspect | Item | Verdict | Sources |
|---|---|---|---|
| Framing | shot size | close-up | measured; agent review: medium close-up |
| Framing | camera angle | eye level | agent review |
| Framing | composition | centred, 9:16 | agent review |
| Camera | camera support | tripod | measured: moving camera (gimbal / handheld pan); agent review |
| Camera | lens | camera portrait lens | agent review |
| Camera | speed | normal | agent review |
| Camera | set-ups / locations | Locked-off front camera medium close-up, split screen 9:16 with b-roll on top | agent review |
| Camera | likely gear | mirrorless camera on tripod | agent review |
| Lighting | location | indoor studio set | agent review |
| Lighting | key light | front-left soft key | agent review |
| Lighting | soft / hard | soft light (wide lit-to-shadow ramp) | measured; agent review: soft |
| Lighting | fill | low fill, dark shadows | agent review |
| Lighting | rim / backlight | warm background practicals | agent review |
| Lighting | catchlight | softbox | agent review |
| Lighting | practicals | warm lamps and LED strips behind | agent review |
| Lighting | colour temperature | warm (about 3000–4000K) | measured; agent review: warm background, neutral face |
| Lighting | lighting set-up | soft key plus warm practical background | agent review |
| Lighting | overall lighting | soft front key, warm practical background | agent review |
| Grade | colour grade | natural (close to the original colours) | measured; agent review: dark moody, warm-teal |
| Grade | overall grade | dark warm-teal | agent review |
| Editing | editing style | cuts every ~0.9 s, top-half b-roll, caption word-by-word in yellow, big white kinetic words on full-frame beats, click/whoosh SFX | agent review |

- Note: lighting ratio, soft / hard, colour temperature and shot size are measured on the subject's pixels (the face when there is one, otherwise the in-focus region, which is an estimate); platform transcodes crush the shadows, so hardness and fill read conservative; camera angle, light source, catchlight and rim light follow the image readers. Where measurement and readers disagree, both are listed.

</details>

## Packaging layer (subtitles / styled text / stickers / sound-effect hits)

- styled text ×9 (large size, tilted, yellow fill, pop-in entrance): "REPRESENT", "ASCLU", "REPRESENT", "REPRESENT", "REPRESNT", "REPRESENT" …
- text label ×125: "Check this out", "REPRESEY", "This guy is bu", "in his garage.", "S", "But to do it," …
- SFX hits on: text label in ×3, cut ×2, styled text in ×1
- 1 persistent layers (unchanged across cuts: lay each on once for its span, not per shot): text label "REPRESE" 8.9–34.1s (5 spans)

<details class="ref"><summary>text timeline (120 rows)</summary>

| Time | Kind | Text | Style | In / out | SFX |
|---|---|---|---|---|---|
| 0.00–0.40s | text label | Check this out... | yellow text, brown outline, line height 3.1% (about 60px) | hard out | — |
| 0.00–0.60s | text label | REPRESEY | yellow text, keywords highlighted in yellow, line height 2.2% (about 42px) | — | — |
| 0.50–1.10s | text label | This guy is building | yellow text, brown outline, line height 3.1% (about 60px) | slide in / hard out | — |
| 2.90–3.80s | text label | in his garage. | yellow text, line height 3.3% (about 64px) | hard in / hard out | — |
| 3.80–4.40s | text label | But to do it, | yellow text, brown outline, line height 3.0% (about 59px) | hard in / hard out | whoosh |
| 3.90–4.30s | styled text | REPRESENT | yellow text, line height 5.9% (about 114px) | hard in / hard out | — |
| 4.00–4.10s | text label | S | black text, grey outline, bold, line height 1.9% (about 36px) | hard in / hard out | — |
| 4.00–4.10s | styled text | ASCLU | yellow text, line height 1.9% (about 36px) | hard in / hard out | — |
| 4.40–4.90s | text label | he had to | yellow text, line height 3.0% (about 59px) | hard in / hard out | — |
| 4.90–5.40s | text label | invent | yellow text, line height 2.8% (about 54px) | hard in / hard out | — |
| 5.40–6.10s | text label | 4ST CLU | white text, line height 5.5% (about 107px) | hard in / hard out | — |
| 5.40–7.00s | text label | first personal | yellow text, brown outline, line height 3.0% (about 59px) | hard in | — |
| 7.00–7.10s | text label | hydrogen | yellow text, brown outline, line height 3.4% (about 65px) | hard in / hard out | — |
| 7.50–8.30s | text label | reactor. | yellow text, brown outline, line height 2.3% (about 45px) | hard out | — |
| 8.30–8.90s | text label | It's insane. | yellow text, brown outline, line height 2.8% (about 54px) | hard in / hard out | — |
| 8.40–8.80s | styled text | REPRESENT | yellow text, grey outline, line height 4.3% (about 83px) | hard in / hard out | — |
| 8.40–8.60s | text label | OWNERS CLUS | yellow text, black outline, line height 2.1% (about 41px) | hard in / hard out | — |
| 8.90–10.00s | text label | DYouTube | grey text, black outline, bold, line height 1.2% (about 24px) | hard in / hard out | — |
| 8.90–9.60s | text label | LAS VEGAS.NEVA | brown text, brown outline, line height 1.8% (about 35px) | hard in | — |
| 8.90–10.00s | text label | This is Alex. | yellow text, line height 2.8% (about 54px) | hard in / hard out | — |
| 8.90–13.70s | text label | REPRESE | grey text, line height 1.5% (about 28px) | hard in / hard out | — |
| 9.00–9.60s | text label | 69-71 | orange text, brown outline, line height 2.0% (about 38px) | fade in | — |
| 9.50–9.70s | text label | ADA | blue text, blue outline, line height 1.2% (about 22px) | hard in / hard out | — |
| 10.00–10.20s | text label | He's a Russian | yellow text, line height 2.9% (about 55px) | hard in / fade out | — |
| 10.50–11.30s | text label | engineer. | yellow text, brown outline, line height 2.8% (about 54px) | hard out | — |
| 11.30–11.90s | text label | And his fans | yellow text, brown outline, line height 2.8% (about 54px) | hard in / hard out | — |
| 11.90–12.50s | text label | call him | yellow text, brown outline, line height 2.6% (about 50px) | hard in / hard out | — |
| 12.50–13.70s | text label | The Real Tony Stark. | yellow text, brown outline, line height 3.0% (about 57px) | hard in / hard out | — |
| 12.50–13.70s | text label | REPRESENT | yellow text, line height 2.8% (about 54px) | hard out | — |
| 13.40–13.60s | text label | Now in order | yellow text, brown outline, line height 3.2% (about 61px) | fade in / hard out | — |
| 13.70–14.10s | text label | to make | yellow text, brown outline, line height 2.8% (about 54px) | hard in / hard out | — |
| 14.20–14.80s | text label | the suit | yellow text, brown outline, line height 2.8% (about 54px) | slide in / hard out | — |
| 14.80–15.40s | text label | functional, | yellow text, brown outline, line height 2.8% (about 54px) | hard in / hard out | — |
| 15.40–16.00s | text label | he had to invent | yellow text, line height 2.7% (about 52px) | hard in / slide out | — |
| 15.50–17.60s | text label | REPRESENT | yellow text, line height 2.4% (about 46px) | hard in / hard out (bounces / changes colour midway) | — |
| 16.00–16.10s | text label | a bunch of | yellow text, line height 2.6% (about 50px) | hard in / hard out | — |
| 16.30–17.00s | text label | new things. | yellow text, brown outline, line height 3.4% (about 66px) | slide in / fade out | — |
| 17.00–18.10s | text label | The reactor is one.. | yellow text, brown outline, line height 3.0% (about 59px) | hard out | — |
| 17.50–18.10s | text label | OWRIERS CLUO | yellow text, line height 2.0% (about 39px) | pop / hard out | — |
| 18.00–18.70s | text label | built | white text, grey outline, line height 5.9% (about 113px) | type-on / hard out | — |
| 18.00–18.60s | styled text | REPRESENT | yellow text, yellow outline, line height 3.9% (about 76px) | pop | — |
| 18.40–19.10s | text label | OWN | grey text, line height 1.1% (about 20px) | hard in | — |
| 18.70–19.10s | text label | this... | white text, grey outline, line height 6.5% (about 124px) | hard in / hard out | — |
| 19.00–19.10s | styled text | REPRESNT | yellow text, line height 5.5% (about 107px) | hard in / hard out | — |
| 19.50–19.60s | text label | 310 | grey text, line height 0.9% (about 17px) | hard in / hard out | — |
| 19.50–20.10s | text label | 3M3 | grey text, bold, line height 0.9% (about 18px) | slide in | — |
| 19.50–19.60s | text label | OHEX ⏎ 310 ⏎ HEX ⏎ 3-16 ⏎ HEX | grey text, line height 1.0% (about 20px) | hard in / hard out | — |
| 19.50–20.60s | text label | M3-12-14 | grey text, line height 1.0% (about 19px) | pop / hard out (bounces / changes colour midway) | — |
| 19.50–19.60s | text label | A pneumatic | yellow text, brown outline, line height 3.0% (about 59px) | hard in / hard out | — |
| 19.50–19.60s | text label | REPRESE | yellow text, keywords highlighted in yellow, line height 1.6% (about 31px) | hard in / hard out | — |
| 19.60–20.90s | text label | sensor system | yellow text, brown outline, line height 2.3% (about 45px) | hard out | — |
| 20.00–20.10s | text label | OLE | grey text, line height 0.8% (about 15px) | hard in / hard out | — |
| 20.00–20.10s | text label | H3-34-5 ⏎ OHEX ⏎ 310 ⏎ HEX | grey text, line height 1.1% (about 21px) | hard in / hard out | — |
| 20.00–20.10s | text label | H368-10 | grey text, line height 1.0% (about 20px) | hard in / hard out | — |
| 20.00–20.10s | text label | OMS ⏎ PHEX ⏎ M3-16-18 ⏎ OHEY ⏎ M3x20 ⏎   | grey text, keywords highlighted in grey, line height 1.1% (about 20px) | hard in / hard out | — |
| 20.00–20.60s | text label | M3 | grey text, keywords highlighted in black, bold, line height 0.9% (about 18px) | fade in | — |
| 20.00–20.60s | text label | PLGEPE | grey text, bold, line height 0.6% (about 11px) | fade in | — |
| 20.00–20.60s | text label | HIX | grey text, grey outline, line height 0.8% (about 15px) | fade in | — |
| 20.50–20.60s | text label | H3-345 | grey text, line height 1.0% (about 20px) | hard in / hard out | — |
| 20.50–20.60s | text label | OLE | grey text, line height 0.8% (about 15px) | hard in / hard out | — |
| 20.50–20.60s | text label | M3 | grey text, line height 1.0% (about 20px) | hard in / hard out | — |
| 20.50–20.60s | text label | OHEX ⏎ 310 ⏎ HEX ⏎ 3-16 ⏎ AHEX ⏎ M3-16-1 | grey text, keywords highlighted in grey, line height 1.1% (about 21px) | hard in / hard out | — |
| 20.50–20.60s | text label | M320 ⏎  HEX | grey text, keywords highlighted in grey, bold, line height 0.9% (about 18px) | hard in / hard out | — |
| 20.90–21.40s | text label | that links | yellow text, brown outline, line height 2.8% (about 54px) | hard in / hard out | — |
| 20.90–24.60s | text label | REPRESENT | yellow text, line height 2.0% (about 39px) | hard in / hard out (bounces / changes colour midway) | — |
| 21.40–21.90s | text label | the suit's | yellow text, line height 2.6% (about 50px) | hard in / hard out | — |
| 21.90–22.40s | text label | movement | yellow text, line height 2.3% (about 45px) | hard in / hard out | — |
| 22.40–22.60s | text label | his | white text, grey outline, line height 6.6% (about 126px) | hard in / hard out | — |
| 22.40–22.60s | styled text | REPRESENT | yellow text, line height 4.0% (about 76px) | hard in / hard out | — |
| 23.00–23.30s | text label | So when | yellow text, brown outline, line height 3.1% (about 60px) | hard in | — |
| 23.20–25.10s | text label | he flexes, | yellow text, brown outline, line height 3.2% (about 61px) | slide in / hard out | — |
| 24.30–25.10s | text label | ACYOC | orange text, keywords highlighted in grey, line height 7.6% (about 146px) | hard in / hard out | — |
| 25.00–25.10s | text label | just like | yellow text, brown outline, line height 3.4% (about 65px) | hard in / hard out | — |
| 25.10–26.00s | text label | the movie. | yellow text, brown outline, line height 3.0% (about 59px) | — | — |
| 26.00–26.50s | text label | He also designed | yellow text, brown outline, line height 3.2% (about 61px) | hard in / hard out | — |
| 26.00–30.20s | text label | REPRESENT | yellow text, line height 2.5% (about 48px) | hard in / hard out (bounces / changes colour midway) | — |
| 26.50–26.60s | text label | DELTA | grey text, keywords highlighted in black, line height 1.1% (about 21px) | hard in / hard out | — |
| 26.50–26.70s | text label | a plasma | yellow text, line height 2.8% (about 54px) | hard in / hard out | — |
| 26.90–27.90s | text label | propulsion | yellow text, brown outline, line height 3.2% (about 61px) | type-on / hard out | — |
| 27.90–28.40s | text label | system | yellow text, brown outline, line height 3.0% (about 59px) | hard in / hard out | — |
| 28.40–29.00s | text label | to make the jet | yellow text, line height 3.0% (about 59px) | hard in / slide out | — |
| 28.90–29.10s | text label | thrusters | yellow text, line height 2.7% (about 52px) | type-on / hard out | — |
| 29.10–29.60s | text label | and cutters | yellow text, brown outline, line height 2.8% (about 54px) | hard in / hard out | — |
| 29.60–30.80s | text label | actually work. | yellow text, brown outline, line height 3.0% (about 59px) | hard out | — |
| 30.80–31.20s | text label | nuts. | yellow text, brown outline, line height 2.4% (about 46px) | hard in / hard out | — |
| 30.80–31.50s | text label | REPRESENT | yellow text, yellow outline, line height 3.6% (about 69px) | hard in / hard out | — |
| 31.00–31.30s | text label | OWERS CLU | yellow text, line height 1.7% (about 33px) | hard in / hard out | — |
| 31.30–31.60s | text label | But the craziest | yellow text, brown outline, line height 2.8% (about 54px) | hard in / hard out | — |
| 31.50–31.60s | text label | NEYER STOP | black text, line height 2.7% (about 51px) | hard in / hard out | — |
| 31.50–34.10s | text label | REPRESENT | yellow text, line height 2.5% (about 48px) | type-on / hard out | — |
| 31.60–32.10s | text label | part of all | yellow text, line height 3.1% (about 60px) | hard in / hard out | — |
| 31.90–32.20s | text label | MOTORS | yellow text, line height 8.1% (about 155px) | hard in / hard out | — |
| 32.00–32.10s | text label | VINTAGE | grey text, line height 8.2% (about 157px) | hard in / hard out | — |
| 32.10–32.60s | text label | is that | yellow text, brown outline, line height 2.9% (about 55px) | hard in / hard out | — |
| 33.00–33.20s | text label | documenting | yellow text, brown outline, line height 3.4% (about 66px) | hard in / hard out | — |
| 33.30–33.60s | text label | the whole | yellow text, line height 2.8% (about 54px) | fade in / hard out | — |
| 33.50–34.10s | text label | MOTORS | grey text, line height 8.3% (about 159px) | fade in / hard out | — |
| 33.50–34.10s | text label | VIRTAGE | grey text, line height 7.8% (about 150px) | fade in / hard out | — |
| 33.50–34.50s | text label | NEVER STOP | black text, keywords highlighted in grey, line height 2.5% (about 49px) | fade in / hard out | — |
| 34.00–34.10s | text label | SOAST | grey text, line height 1.6% (about 31px) | hard in / hard out | — |
| 34.00–34.10s | text label | A | black text, line height 2.2% (about 42px) | hard in / hard out | — |
| 34.00–34.50s | text label | journey | yellow text, brown outline, line height 3.3% (about 63px) | hard in / hard out | — |
| 34.50–34.90s | text label | on | white text, grey outline, line height 5.5% (about 105px) | hard in / hard out | — |
| 34.50–35.10s | styled text | REPRESENT | yellow text, line height 4.2% (about 80px) | hard in / shrink out | — |
| 34.90–35.30s | text label | YouTube | white text, line height 10.0% (about 192px) | hard in | — |
| 35.30–35.80s | text label | AFS | blue text, keywords highlighted in white, bold, line height 7.3% (about 140px) | hard in / fade out | — |
| 35.30–36.30s | text label | Six years. | yellow text, brown outline, line height 3.3% (about 63px) | hard in / hard out | — |
| 36.30–37.30s | text label | Countless videos. | yellow text, brown outline, line height 2.8% (about 54px) | hard in / hard out | — |
| 37.00–37.20s | text label | CALIFORNIA | orange text, line height 9.2% (about 177px) | hard in / hard out | — |
| 37.50–37.70s | text label | AB | white text, brown outline, line height 17.3% (about 333px) | hard in / hard out | — |
| 37.50–37.90s | text label | S | brown text, orange outline, line height 1.5% (about 28px) | hard in / fade out | — |
| 37.50–39.00s | text label | Alex Lab, | yellow text, brown outline, line height 2.9% (about 55px) | type-on / hard out | — |
| 38.00–38.20s | text label | parottin and peeswax | orange text, line height 1.8% (about 35px) | hard in / hard out | — |
| 38.00–38.20s | text label | mt | orange text, white box, line height 1.9% (about 37px) | hard in / hard out | — |
| 38.00–38.20s | text label | Prin ESes | white text, line height 4.1% (about 78px) | hard in / hard out | — |
| 38.50–38.80s | text label | ES | white text, red outline, line height 2.1% (about 41px) | hard in / slide out | — |
| 38.50–38.70s | text label | H | white text, red outline, line height 1.6% (about 30px) | hard in / shrink out | — |
| 38.50–38.60s | text label | ENT | yellow text, line height 1.1% (about 21px) | hard in / hard out | — |
| 39.00–39.50s | text label | and every video | yellow text, brown outline, line height 2.8% (about 54px) | hard in / hard out | — |
| 39.50–40.00s | text label | has millions | yellow text, brown outline, line height 2.7% (about 52px) | hard in | — |

</details>

- Remake: styled version in `packaging/overlays.ass`

## Sound

**Voice**

- female-leaning
- Source: TTS voice-over
- Remake: TTS voice-over: CapCut text-to-speech or another TTS tool, with a similar voice and pace

**Sound effects** (6 hits, 2 distinct sounds)

| Sound | Listen | Type | Times used | At | On screen |
|---|---|---|---|---|---|
| F1 | [listen](sfx/sfx_01.wav) | whoosh | 1 | 3.6s | text label "But to do it," appears |
| F2 | [listen](sfx/sfx_02.wav) | click | 5 | 32.5s, 42.2s, 43.3s, 44.0s, 45.7s | cut; text label "finished suit" appears; styled text "REPRESENT" appears |

- Remake: play each sound, find a similar one in your editor's library and place it at the times under “At”

**Listen to the tracks**

- voice: [stems/vocals.wav](stems/vocals.wav)

<details class="ref"><summary>Sound measurements and evidence</summary>

![audio](audio.png)

- Loudness -17.3 dBFS, peak -1.0 dBFS
- sound runs across cuts, laid in post as one bed (background changes 6.3dB at cuts vs 7.0dB within shots)
- Voice on 94% of the duration, pitch about 211.0Hz
- Voice source: TTS voice-over (TTS voice-over 64%, human recording 27%, native dialogue from the AI video model 9%)
  - Voice and background sound run across cuts: the voice-over was laid on separately in post (TTS or a human voice-over)

</details>

## Open questions

- Shot #1 (0.0–0.4s): film / TV footage rests on a single image reader (the tools cannot measure this class): film / TV footage is easily confused with AI dramas and self-shot footage, take another look
- Shot #2 (0.4–1.3s): film / TV footage rests on a single image reader (the tools cannot measure this class): film / TV footage is easily confused with AI dramas and self-shot footage, take another look
- Shot #3 (1.3–2.0s): film / TV footage rests on a single image reader (the tools cannot measure this class): film / TV footage is easily confused with AI dramas and self-shot footage, take another look
- Shot #4 (2.0–2.9s): film / TV footage rests on a single image reader (the tools cannot measure this class): film / TV footage is easily confused with AI dramas and self-shot footage, take another look
- Shot #5 (2.9–3.8s): film / TV footage rests on a single image reader (the tools cannot measure this class): film / TV footage is easily confused with AI dramas and self-shot footage, take another look
- Shot #7 (4.4–5.4s): film / TV footage rests on a single image reader (the tools cannot measure this class): film / TV footage is easily confused with AI dramas and self-shot footage, take another look
- Shot #8 (5.4–6.1s): film / TV footage rests on a single image reader (the tools cannot measure this class): film / TV footage is easily confused with AI dramas and self-shot footage, take another look
- Shot #9 (6.1–7.0s): film / TV footage rests on a single image reader (the tools cannot measure this class): film / TV footage is easily confused with AI dramas and self-shot footage, take another look
- Shot #10 (7.0–8.3s): film / TV footage rests on a single image reader (the tools cannot measure this class): film / TV footage is easily confused with AI dramas and self-shot footage, take another look
- Shot #12 (8.9–10.0s): film / TV footage rests on a single image reader (the tools cannot measure this class): film / TV footage is easily confused with AI dramas and self-shot footage, take another look
- Shot #13 (10.0–10.7s): film / TV footage rests on a single image reader (the tools cannot measure this class): film / TV footage is easily confused with AI dramas and self-shot footage, take another look
- Shot #14 (10.7–11.3s): film / TV footage rests on a single image reader (the tools cannot measure this class): film / TV footage is easily confused with AI dramas and self-shot footage, take another look
- Shot #15 (11.3–12.5s): 3D render at only 52% confidence, runner-up film / TV footage
- Shot #16 (12.5–13.7s): film / TV footage rests on a single image reader (the tools cannot measure this class): film / TV footage is easily confused with AI dramas and self-shot footage, take another look
- Shot #18 (15.4–16.1s): film / TV footage rests on a single image reader (the tools cannot measure this class): film / TV footage is easily confused with AI dramas and self-shot footage, take another look
- Shot #19 (16.1–17.1s): film / TV footage rests on a single image reader (the tools cannot measure this class): film / TV footage is easily confused with AI dramas and self-shot footage, take another look
- Shot #20 (17.1–18.1s): film / TV footage rests on a single image reader (the tools cannot measure this class): film / TV footage is easily confused with AI dramas and self-shot footage, take another look
- Shot #23 (19.6–20.9s): film / TV footage rests on a single image reader (the tools cannot measure this class): film / TV footage is easily confused with AI dramas and self-shot footage, take another look
- Shot #24 (20.9–22.4s): film / TV footage rests on a single image reader (the tools cannot measure this class): film / TV footage is easily confused with AI dramas and self-shot footage, take another look
- Shot #26 (23.0–24.3s): film / TV footage rests on a single image reader (the tools cannot measure this class): film / TV footage is easily confused with AI dramas and self-shot footage, take another look
- Shot #27 (24.3–25.1s): film / TV footage rests on a single image reader (the tools cannot measure this class): film / TV footage is easily confused with AI dramas and self-shot footage, take another look
- Shot #29 (26.0–27.2s): film / TV footage rests on a single image reader (the tools cannot measure this class): film / TV footage is easily confused with AI dramas and self-shot footage, take another look
- Shot #30 (27.2–29.6s): film / TV footage rests on a single image reader (the tools cannot measure this class): film / TV footage is easily confused with AI dramas and self-shot footage, take another look
- Shot #31 (29.6–30.2s): film / TV footage rests on a single image reader (the tools cannot measure this class): film / TV footage is easily confused with AI dramas and self-shot footage, take another look
- Shot #32 (30.2–30.8s): film / TV footage rests on a single image reader (the tools cannot measure this class): film / TV footage is easily confused with AI dramas and self-shot footage, take another look
- Shot #34 (31.6–32.6s): film / TV footage rests on a single image reader (the tools cannot measure this class): film / TV footage is easily confused with AI dramas and self-shot footage, take another look
- Shot #35 (32.6–33.6s): film / TV footage rests on a single image reader (the tools cannot measure this class): film / TV footage is easily confused with AI dramas and self-shot footage, take another look
- Shot #36 (33.6–34.5s): film / TV footage rests on a single image reader (the tools cannot measure this class): film / TV footage is easily confused with AI dramas and self-shot footage, take another look
- Shot #38 (35.3–36.3s): film / TV footage rests on a single image reader (the tools cannot measure this class): film / TV footage is easily confused with AI dramas and self-shot footage, take another look
- Shot #39 (36.3–36.9s): film / TV footage rests on a single image reader (the tools cannot measure this class): film / TV footage is easily confused with AI dramas and self-shot footage, take another look
- Shot #40 (36.9–37.3s): film / TV footage rests on a single image reader (the tools cannot measure this class): film / TV footage is easily confused with AI dramas and self-shot footage, take another look
- Shot #41 (37.3–39.0s): Tools say AI-generated video, the image review says film / TV footage; on the AI / live-action axis the fusion follows the tools (eval-calibrated): check the frames to see whether the review's evidence is really visible
- Shot #42 (39.0–39.5s): film / TV footage rests on a single image reader (the tools cannot measure this class): film / TV footage is easily confused with AI dramas and self-shot footage, take another look
- Shot #43 (39.5–40.5s): 3D render at only 37% confidence, runner-up film / TV footage
- Shot #45 (41.5–42.5s): Tools say AI-generated video, the image review says 3D render; on the AI / live-action axis the fusion follows the tools (eval-calibrated): check the frames to see whether the review's evidence is really visible
- Shot #46 (42.5–43.2s): Tools say AI-generated video, the image review says 3D render; on the AI / live-action axis the fusion follows the tools (eval-calibrated): check the frames to see whether the review's evidence is really visible
- Shot #47 (43.2–43.9s): 3D render at only 42% confidence, runner-up film / TV footage
- Shot #49 (44.7–45.4s): film / TV footage rests on a single image reader (the tools cannot measure this class): film / TV footage is easily confused with AI dramas and self-shot footage, take another look
- Shot #50 (45.4–46.5s): film / TV footage rests on a single image reader (the tools cannot measure this class): film / TV footage is easily confused with AI dramas and self-shot footage, take another look
- No AI listened to the soundtrack (the review covered the picture only): real voice versus TTS is inferred from the waveform; the effects were found on the separated effects track and their types are estimated from the sound. Play the stems and each effect under “Sound” to check

# Part two · Remake plan

Planned for **MiniMax H3 / H3 Max**: ≤15 s per call, several shots per call, takes reference video (3 clips, ≤15 s in all), ≤9 reference images, first / last frame, native sound. Name another model and the split, lengths and prompts are redone for it.

## Remake it yourself: do it in this order

Copy the method and the rhythm, not the pictures: keep what each part does and fill it with your own content and material.

This is a film commentary / film-clip montage. Do the steps in this order; the detail for each is in the matching subsection below.

1. **Collect material**: the real material in the picture (clip from a film / series, live footage) needs the original files, listed under “What to prepare”
2. **Film clips**: the clips and lengths are under “Film / TV source” below; check that you have the right to use them
3. **Write the content**: write yours in the same 6 steps as the original (narrative line under “Content and structure”)
4. **Voice**: the original is TTS voice-over; record it yourself or use TTS; 12 lines with their pace in the script table under “Sound”; delivery per “Acting and emotion”
5. **Edit**: follow the order and lengths in the shot list; the original has 50 shots at 0.9s each; 20 transitions under “Edit”
6. **Subtitles and styled text**: timing and style under “Packaging layer”
7. **Put it together and compare**: hand the shots you made to the agent; it places them on the original timeline, keeps the original where yours are missing, and renders a side-by-side comparison with the original

### What to prepare

- Real files shown in the picture (screenshots, photos, recordings; get the originals):
  - **clip from a film / series** (whole frame): shots #1–#5, #7–#10, #12–#14, #16, #18–#20, #23, #24, #26, #27, #29–#32, #34–#36, #38–#40, #42, #49, #50, 31.1s in all

### Shoot

Shoot every shot of one scene before moving to the next; within a scene, shoot the wider sizes first and the close-ups last so the lighting is set only once. Leave about 1s of handle at both ends of every take.

**S1**: shots #21, #22, #25, #28, #33, #37, #44, #48 (6.3s on screen); Alex garage workshop, tool walls, welding, blue light
- Lighting: soft key plus warm practical background
- Setup close-up · moving camera (gimbal / handheld pan) · push-in/static: shots #21, #22, #25, #28, #33, #37, #44, #48, 6.3s on screen, shoot about 22.3s

**S2**: shots #6, #11, #17 (2.96s on screen); Studio set, dark bookshelf, warm practicals
- Lighting: soft key plus warm practical background
- Setup close-up · moving camera (gimbal / handheld pan) · push-in: shots #6, #11, #17, 2.96s on screen, shoot about 9.0s

### AI generation

**4 generations, 6 s in total**

> ⚠️ G1, G2, G3, G4: the prompts are the tool's drafts, already in MiniMax H3 / H3 Max's layout. Check them against the model's conventions and good prompts for similar shots, then put the finals into `remake/prompts.json`; `rea-video plan` then checks the format.

- **How it is generated**: multi-shot from key frames

| Part | Shots | Time | Length | Prepare |
|---|---|---|---|---|
| G1 | #15 | 11.3–12.5s | generate 4s, trim to 1.2s | reference images |
| G2 | #41 | 37.3–39.0s | generate 4s, trim to 1.7s | reference images |
| G3 | #43 | 39.5–40.5s | generate 4s, trim to 0.9s | reference images |
| G4 | #45–#47 | 41.5–43.9s | generate 4s, trim to 2.4s | reference images |

<details class="ref"><summary>Why it is split this way</summary>

- Grouping: consecutive shots share a call where they fit, ≤10s per call, ≤4 shots; a long stretch is cut at a scene change first
- Inputs: the model also takes reference video, but key frames are used here: one key frame per shot fixes composition and look, swapped-in things get their own images
- Audio: the model can generate action sound effects and ambience along with the picture; voice-over is better done as separate TTS and mixed in, so copy and timing stay editable
- Packaging: the text label on the generated shots is post-production packaging: keep it out of the prompts (erased from source references) and lay it back on from the packaging timeline after generation

</details>

<details><summary>Frames to make first (6)</summary>

When swapping people or products, or switching to shot-by-shot image-to-video, prepare each shot's first frame as below:

| Shot | Role | How | Reference images | Save as |
|---|---|---|---|---|
| #15 | first frame | text-to-image (or low-denoise I2I from source frame) | `shots/shot_015_first.jpg` (source first frame: composition and style reference) | `remake/redrawn/shot015.png` |
| #41 | first frame | text-to-image (or low-denoise I2I from source frame) | `shots/shot_041_first.jpg` (source first frame: composition and style reference) | `remake/redrawn/shot041.png` |
| #43 | first frame | text-to-image (or low-denoise I2I from source frame) | `shots/shot_043_first.jpg` (source first frame: composition and style reference) | `remake/redrawn/shot043.png` |
| #45 | first frame | text-to-image (or low-denoise I2I from source frame) | `shots/shot_045_first.jpg` (source first frame: composition and style reference) | `remake/redrawn/shot045.png` |
| #46 | first frame | text-to-image (or low-denoise I2I from source frame) | `shots/shot_046_first.jpg` (source first frame: composition and style reference) | `remake/redrawn/shot046.png` |
| #47 | first frame | text-to-image (or low-denoise I2I from source frame) | `shots/shot_047_first.jpg` (source first frame: composition and style reference) | `remake/redrawn/shot047.png` |

- **#15 first frame (text-to-image (or low-denoise I2I from source frame))**
  - Image prompt: Vertical 9:16. medium close-up, subject in the lower middle of the frame, camera push-in. Top: dark smoky render of a chained armoured bust with glowing blue eye; bottom: Kallaway
- **#41 first frame (text-to-image (or low-denoise I2I from source frame))**
  - Image prompt: Vertical 9:16. medium close-up, subject in the lower middle of the frame, camera pull-out. Top: "ALEX LAB" channel logo on a blueprint wall; bottom: Kallaway
- **#43 first frame (text-to-image (or low-denoise I2I from source frame))**
  - Image prompt: Vertical 9:16. medium close-up, subject in the lower middle of the frame, camera pull-out. Top: purple-chrome helmet close-up; bottom: Kallaway
- **#45 first frame (text-to-image (or low-denoise I2I from source frame))**
  - Image prompt: Vertical 9:16. medium close-up, subject in the lower middle of the frame, camera pan / track. Top: dark glossy helmet, studio render look; bottom: Kallaway
- **#46 first frame (text-to-image (or low-denoise I2I from source frame))**
  - Image prompt: Vertical 9:16. medium close-up, subject in the lower middle of the frame, camera pan / track. Top: helmet with chains and rim light; bottom: Kallaway
- **#47 first frame (text-to-image (or low-denoise I2I from source frame))**
  - Image prompt: Vertical 9:16. medium close-up, subject in the lower middle of the frame. Top: finished suit hanging on chains, dark smoke; bottom: Kallaway

</details>

<details><summary>G1 · shots #15 · 1.2s</summary>

- reference images: source frames of shots #15 (subtitles erased)

Draft prompt (in MiniMax H3 / H3 Max's layout; check it and put the final into remake/prompts.json before generating):

```text
integrated_multimodal_description: Generate the shots below in order in one go, hard cuts between them; each shot takes composition, size and camera from its source frame image. Vertical 9:16; three-quarter key + fill, soft light, warm tones, background slightly soft.
[Shot 1] Top: dark smoky render of a chained armoured bust with glowing blue eye; bottom: Kallaway. (composition: <Picture 1>)
overall_soundscape: Only the natural sounds of the actions on screen.
non_diegetic_music: N/A
```

</details>

<details><summary>G2 · shots #41 · 1.7s</summary>

- reference images: source frames of shots #41 (subtitles erased)

Draft prompt (in MiniMax H3 / H3 Max's layout; check it and put the final into remake/prompts.json before generating):

```text
integrated_multimodal_description: Generate the shots below in order in one go, hard cuts between them; each shot takes composition, size and camera from its source frame image. Vertical 9:16; three-quarter key + fill, soft light, warm tones, background slightly soft.
[Shot 1] Top: "ALEX LAB" channel logo on a blueprint wall; bottom: Kallaway. (composition: <Picture 1>)
overall_soundscape: Only the natural sounds of the actions on screen.
non_diegetic_music: N/A
```

</details>

<details><summary>G3 · shots #43 · 0.9s</summary>

- reference images: source frames of shots #43 (subtitles erased)

Draft prompt (in MiniMax H3 / H3 Max's layout; check it and put the final into remake/prompts.json before generating):

```text
integrated_multimodal_description: Generate the shots below in order in one go, hard cuts between them; each shot takes composition, size and camera from its source frame image. Vertical 9:16; three-quarter key + fill, soft light, warm tones, background slightly soft.
[Shot 1] Top: purple-chrome helmet close-up; bottom: Kallaway. (composition: <Picture 1>)
overall_soundscape: Only the natural sounds of the actions on screen.
non_diegetic_music: N/A
```

</details>

<details><summary>G4 · shots #45–#47 · 2.4s</summary>

- reference images: source frames of shots #45, #46, #47 (subtitles erased)

Draft prompt (in MiniMax H3 / H3 Max's layout; check it and put the final into remake/prompts.json before generating):

```text
integrated_multimodal_description: Generate the shots below in order in one go, hard cuts between them; each shot takes composition, size and camera from its source frame image. Vertical 9:16; three-quarter key + fill, soft light, warm tones, background slightly soft.
[Shot 1] Top: dark glossy helmet, studio render look; bottom: Kallaway. (composition: <Picture 1>)
[Shot 2] At 00:01.001, the camera cuts to: Top: helmet with chains and rim light; bottom: Kallaway. (composition: <Picture 2>)
[Shot 3] At 00:01.710, the camera cuts to: Top: finished suit hanging on chains, dark smoke; bottom: Kallaway. (composition: <Picture 3>)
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

### Film / TV source

- These shots are cut from existing films or series: find the same clips in the source and cut them; rights belong to the studio and commercial use needs a licence. Without the source, shoot them yourself with the same shot size, camera setup and lighting, or approximate them with AI

- 0.0–3.8s 5 shots
- 4.4–8.3s 4 shots
- 8.9–11.3s 3 shots
- 12.5–13.7s 1 shot
- 15.4–18.1s 3 shots
- 19.6–22.4s 2 shots
- 23.0–25.1s 2 shots
- 26.0–30.8s 4 shots
- 31.6–34.5s 3 shots
- 35.3–37.3s 3 shots
- 39.0–39.5s 1 shot
- 44.7–46.5s 2 shots

### Acting and emotion

In a prompt, describe the visible expression and movement rather than words like “happy” or “sad”, and keep it smaller rather than bigger (strong emotion words tend to give mask faces and forced smiles); get the expression right in the first frame; for shots with lines, make the voice with its delivery first and let the picture act to it. For generated shots the Face and Movement below are already in the generation-unit prompts.

| Shot | Who | Emotion (strength) | Face | Movement / change | Delivery | How to get it |
|---|---|---|---|---|---|---|
| #6 | Kallaway | excited (medium) | eyes wide, raised brows, direct look to camera, mouth animated | head tilts, open-palm hand gestures at chest height | fast, upbeat explainer delivery | actor plays it |
| #11 | Kallaway | excited (medium) | eyes wide, raised brows, direct look to camera, mouth animated | head tilts, open-palm hand gestures at chest height | fast, upbeat explainer delivery | actor plays it |
| #17 | Kallaway | excited (medium) | eyes wide, raised brows, direct look to camera, mouth animated | head tilts, open-palm hand gestures at chest height | fast, upbeat explainer delivery | actor plays it |
| #21 | Kallaway | excited (medium) | eyes wide, raised brows, direct look to camera, mouth animated | head tilts, open-palm hand gestures at chest height | fast, upbeat explainer delivery | actor plays it |
| #22 | Kallaway | excited (medium) | eyes wide, raised brows, direct look to camera, mouth animated | head tilts, open-palm hand gestures at chest height | fast, upbeat explainer delivery | actor plays it |
| #25 | Kallaway | excited (medium) | eyes wide, raised brows, direct look to camera, mouth animated | head tilts, open-palm hand gestures at chest height | fast, upbeat explainer delivery | actor plays it |
| #28 | Kallaway | excited (medium) | eyes wide, raised brows, direct look to camera, mouth animated | head tilts, open-palm hand gestures at chest height | fast, upbeat explainer delivery | actor plays it |
| #33 | Kallaway | excited (medium) | eyes wide, raised brows, direct look to camera, mouth animated | head tilts, open-palm hand gestures at chest height | fast, upbeat explainer delivery | actor plays it |
| #37 | Kallaway | excited (medium) | eyes wide, raised brows, direct look to camera, mouth animated | head tilts, open-palm hand gestures at chest height | fast, upbeat explainer delivery | actor plays it |
| #44 | Kallaway | excited (medium) | eyes wide, raised brows, direct look to camera, mouth animated | head tilts, open-palm hand gestures at chest height | fast, upbeat explainer delivery | actor plays it |
| #48 | Kallaway | excited (medium) | eyes wide, raised brows, direct look to camera, mouth animated | head tilts, open-palm hand gestures at chest height | fast, upbeat explainer delivery | actor plays it |

- **actor plays it**: Filmed: hand the face, movement and delivery to the actor as direction, and rehearse the pauses and tone against the original once

### Edit

- Cut in the order and lengths of the shot list
- Approach: cuts every ~0.9 s, top-half b-roll, caption word-by-word in yellow, big white kinetic words on full-frame beats, click/whoosh SFX
- Rhythm: 63.2 cuts per minute, 0.84s average live-action shot; 6 camera set-up(s) / location(s); 0 jump cut(s) and 0 punch-in(s) within the same set-up; inserts (screenshots / screen recordings / cards / stock) take 80%; transitions cut×29, jump cut×19, whip pan×1

**Transitions**

| Time | Into shot | Transition |
|---|---|---|
| 25.1–25.3s | #28 | whip pan, leftwards, 0.2s |

## Appendix

### Shot by shot

Each shot has two parts: what is visible on screen, and how the tools infer it was made (with the basis); remake prompts last. Folded by default.

<details class="ref"><summary>#1 00:00.000–00:00.417 · film / TV footage + code / editor overlays (text labels, static graphics); brings in real material (clip from a film / series)</summary>

![shot_001](shots/shot_001.jpg)

**Visible on screen** (check against the frames)
- Picture: Top: man holding a purple-grey Iron Man style helmet with glowing blue eyes; bottom: Kallaway.
- Framing / light: medium close-up; centred; camera push-in; key light frontal (from the camera side; both sides of the subject about equally bright); soft light (wide lit-to-shadow ramp); cool tone
- Text track (text/bottom): REPRESFA
- Text track (text/middle): Check this out...
- [AI assistant review] Handheld YouTube-style workshop footage of a real build with natural noise, sparks and physical metal; sourced from the engineer's channel and press clips.

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: film / TV footage 55%, AI-generated video 17%, live action 17% (fused_agent)
- ⚠️ To confirm: film / TV footage rests on a single image reader (the tools cannot measure this class): film / TV footage is easily confused with AI dramas and self-shot footage, take another look
- Material: film / TV source (rights belong to the studio): clip from a film / series
- Basis (tool measurements, not necessarily visible to the eye):
  - Low-light shot: 45% of the frame is near-black but grainy (not a solid fill), flat blocks cover only 3% of the lit part, and there is a face: the flat blocks / small palette come from crushed shadows, not counted as rendered texture
  - Photographic texture: noise σ=0.23, 167 colours, 16% flat blocks
  - Platform transcode (Douyin/TikTok) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: Film / TV footage: the picture is cut from an existing film, series or short drama; a remake has to find the same clip in the source and cut it (rights belong to the studio, commercial use needs a licence); without the source, shoot it yourself with the same shot size, camera setup and lighting, or approximate it with AI; real material the user must supply: clip from a film / series (whole frame)

</details>

<details class="ref"><summary>#2 00:00.417–00:01.335 · film / TV footage + code / editor overlays (subtitles); brings in real material (clip from a film / series)</summary>

![shot_002](shots/shot_002.jpg)

**Visible on screen** (check against the frames)
- Picture: Top: workshop, half-built Iron Man suit on a stand with red arrow, lower-third "RUSSIAN ENGINEER BUILDS IRONMAN SUIT" (from the source news clip); bottom: Kallaway.
- Framing / light: medium close-up; centred; camera pan / track; key light frame left, three-quarter front; soft light (wide lit-to-shadow ramp); cool tone
- Text track (subtitle/bottom): REPRESEY / REPEEEN
- Text track (subtitle/middle): RUSSIAN / BUILDS IRO / RUSSIAN ENGINE / BUILDS IRONMAN 
- Text track (subtitle/middle): This guy is building / This guy is building.
- [AI assistant review] Handheld YouTube-style workshop footage of a real build with natural noise, sparks and physical metal; sourced from the engineer's channel and press clips.

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: film / TV footage 54%, AI-generated video 17%, live action 16% (fused_agent)
- ⚠️ To confirm: film / TV footage rests on a single image reader (the tools cannot measure this class): film / TV footage is easily confused with AI dramas and self-shot footage, take another look
- Material: film / TV source (rights belong to the studio): clip from a film / series
- Basis (tool measurements, not necessarily visible to the eye):
  - Low-light shot: 29% of the frame is near-black but grainy (not a solid fill), flat blocks cover only 3% of the lit part, and there is a face: the flat blocks / small palette come from crushed shadows, not counted as rendered texture
  - Photographic texture: noise σ=0.30, 180 colours, 11% flat blocks
  - Platform transcode (Douyin/TikTok) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: Film / TV footage: the picture is cut from an existing film, series or short drama; a remake has to find the same clip in the source and cut it (rights belong to the studio, commercial use needs a licence); without the source, shoot it yourself with the same shot size, camera setup and lighting, or approximate it with AI; real material the user must supply: clip from a film / series (whole frame)

</details>

<details class="ref"><summary>#3 00:01.335–00:02.044 · film / TV footage + code / editor overlays (subtitles, static graphics); brings in real material (clip from a film / series)</summary>

![shot_003](shots/shot_003.jpg)

**Visible on screen** (check against the frames)
- Picture: Top: armoured gauntlet and arm being assembled, same lower-third banner; bottom: Kallaway.
- Framing / light: medium close-up; centred; camera pan / track; key light frame left, three-quarter front; soft light (wide lit-to-shadow ramp); neutral tone
- Text track (text/bottom): REPRESENT
- Text track (subtitle/middle): RUSSIAN ENGINEER / BUILDS IRONMAN SUI / BUILDS IRONMAN SUIT
- Text track (subtitle/middle): a real / Iron Man suit
- [AI assistant review] Handheld YouTube-style workshop footage of a real build with natural noise, sparks and physical metal; sourced from the engineer's channel and press clips.

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: film / TV footage 55%, AI-generated video 17%, live action 16% (fused_agent)
- ⚠️ To confirm: film / TV footage rests on a single image reader (the tools cannot measure this class): film / TV footage is easily confused with AI dramas and self-shot footage, take another look
- Material: film / TV source (rights belong to the studio): clip from a film / series
- Basis (tool measurements, not necessarily visible to the eye):
  - Low-light shot: 44% of the frame is near-black but grainy (not a solid fill), flat blocks cover only 1% of the lit part, and there is a face: the flat blocks / small palette come from crushed shadows, not counted as rendered texture
  - Photographic texture: noise σ=0.28, 151 colours, 14% flat blocks
  - Platform transcode (Douyin/TikTok) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: Film / TV footage: the picture is cut from an existing film, series or short drama; a remake has to find the same clip in the source and cut it (rights belong to the studio, commercial use needs a licence); without the source, shoot it yourself with the same shot size, camera setup and lighting, or approximate it with AI; real material the user must supply: clip from a film / series (whole frame)

</details>

<details class="ref"><summary>#4 00:02.044–00:02.920 · film / TV footage + code / editor overlays (subtitles, text labels, static graphics); brings in real material (clip from a film / series)</summary>

![shot_004](shots/shot_004.jpg)

**Visible on screen** (check against the frames)
- Picture: Top: helmet and chest piece closeup, banner; bottom: Kallaway.
- Framing / light: medium close-up; centred; camera pull-out; key light frame left, three-quarter front; soft light (wide lit-to-shadow ramp); cool tone
- Text track (text/bottom): REPRESENT
- Text track (subtitle/middle): RUSSIAN ENGINEER / BUILDS IRONMAN SUIT
- Text track (text/middle): Iron Man suit
- [AI assistant review] Handheld YouTube-style workshop footage of a real build with natural noise, sparks and physical metal; sourced from the engineer's channel and press clips.

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: film / TV footage 54%, AI-generated video 17%, live action 16% (fused_agent)
- ⚠️ To confirm: film / TV footage rests on a single image reader (the tools cannot measure this class): film / TV footage is easily confused with AI dramas and self-shot footage, take another look
- Material: film / TV source (rights belong to the studio): clip from a film / series
- Basis (tool measurements, not necessarily visible to the eye):
  - Low-light shot: 37% of the frame is near-black but grainy (not a solid fill), flat blocks cover only 1% of the lit part, and there is a face: the flat blocks / small palette come from crushed shadows, not counted as rendered texture
  - Photographic texture: noise σ=0.34, 156 colours, 13% flat blocks
  - Platform transcode (Douyin/TikTok) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: Film / TV footage: the picture is cut from an existing film, series or short drama; a remake has to find the same clip in the source and cut it (rights belong to the studio, commercial use needs a licence); without the source, shoot it yourself with the same shot size, camera setup and lighting, or approximate it with AI; real material the user must supply: clip from a film / series (whole frame)

</details>

<details class="ref"><summary>#5 00:02.920–00:03.754 · film / TV footage + code / editor overlays (subtitles, static graphics); brings in real material (clip from a film / series)</summary>

![shot_005](shots/shot_005.jpg)

**Visible on screen** (check against the frames)
- Picture: Top: bearded man next to the suit in blue light, banner; bottom: Kallaway.
- Framing / light: medium close-up; centred; camera push-in; key light frame left, three-quarter front; hard light (sharp shadow edge); cool tone
- Text track (subtitle/bottom): REPRES / REPRESIT
- Text track (subtitle/middle): RUSSIAN ENGINEER / BUILDS IRONMAN SUIT
- Text track (subtitle/middle): in his garage.. / in his garage.
- [AI assistant review] Handheld YouTube-style workshop footage of a real build with natural noise, sparks and physical metal; sourced from the engineer's channel and press clips.

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: film / TV footage 54%, AI-generated video 17%, live action 16% (fused_agent)
- ⚠️ To confirm: film / TV footage rests on a single image reader (the tools cannot measure this class): film / TV footage is easily confused with AI dramas and self-shot footage, take another look
- Material: film / TV source (rights belong to the studio): clip from a film / series
- Basis (tool measurements, not necessarily visible to the eye):
  - Low-light shot: 28% of the frame is near-black but grainy (not a solid fill), flat blocks cover only 9% of the lit part, and there is a face: the flat blocks / small palette come from crushed shadows, not counted as rendered texture
  - Photographic texture: noise σ=0.24, 276 colours, 15% flat blocks
  - Platform transcode (Douyin/TikTok) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: Film / TV footage: the picture is cut from an existing film, series or short drama; a remake has to find the same clip in the source and cut it (rights belong to the studio, commercial use needs a licence); without the source, shoot it yourself with the same shot size, camera setup and lighting, or approximate it with AI; real material the user must supply: clip from a film / series (whole frame)

</details>

<details class="ref"><summary>#6 00:03.754–00:04.421 · live action + code / editor overlays (subtitles, text labels, title, styled text); brings in real material (live footage)</summary>

![shot_006](shots/shot_006.jpg)

**Visible on screen** (check against the frames)
- Picture: Full-frame talking head: Kallaway (black cap, black hoodie, dark bookshelf set with warm practicals) speaks to camera with hand gestures; word-by-word yellow caption lower third.
- Acting: excited (medium) · eyes wide, raised brows, direct look to camera, mouth animated; delivery: fast, upbeat explainer delivery
- Camera / lighting: close-up; eye level; tripod; low key (subject lit on its own, background held black); key light frame left (side light); lighting ratio about 3.2:1 (1.7 stops); medium-soft
- Text track (subtitle/bottom): REPRESENT / ASCLU
- Text track (text/middle): But to do it,
- Text track (title/top): S
- [AI assistant review] Single on-camera person fills the frame; large kinetic captions; no b-roll.

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: live action 70%, AI-generated video 12%, AI avatar (talking head) 8% (fused_agent)
- Material: the user's real material: live footage
- Basis (tool measurements, not necessarily visible to the eye):
  - Low-light shot: 56% of the frame is near-black but grainy (not a solid fill), flat blocks cover only 3% of the lit part, and there is a face: the flat blocks / small palette come from crushed shadows, not counted as rendered texture
  - Photographic texture: noise σ=0.10, 68 colours, 38% flat blocks
  - Platform transcode (Douyin/TikTok) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: Source is live action: reshoot per the shooting plan (shot size / camera setup / lighting); run rea-video plan --mode ai to remake with AI instead; real material the user must supply: live footage (whole frame)

</details>

<details class="ref"><summary>#7 00:04.421–00:05.422 · film / TV footage + code / editor overlays (subtitles); brings in real material (clip from a film / series)</summary>

![shot_007](shots/shot_007.jpg)

**Visible on screen** (check against the frames)
- Picture: Top: engineering blueprints and machined parts on a desk; bottom: Kallaway.
- Framing / light: medium close-up; centred; key light frame left, three-quarter front; soft light (wide lit-to-shadow ramp); warm tone
- Text track (subtitle/bottom): REPRES / REPRESENT
- Text track (subtitle/middle): he had to / invent
- [AI assistant review] Handheld YouTube-style workshop footage of a real build with natural noise, sparks and physical metal; sourced from the engineer's channel and press clips.

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: film / TV footage 55%, AI-generated video 17%, live action 17% (fused_agent)
- ⚠️ To confirm: film / TV footage rests on a single image reader (the tools cannot measure this class): film / TV footage is easily confused with AI dramas and self-shot footage, take another look
- Material: film / TV source (rights belong to the studio): clip from a film / series
- Basis (tool measurements, not necessarily visible to the eye):
  - Low-light shot: 32% of the frame is near-black but grainy (not a solid fill), flat blocks cover only 1% of the lit part, and there is a face: the flat blocks / small palette come from crushed shadows, not counted as rendered texture
  - Photographic texture: noise σ=0.37, 150 colours, 12% flat blocks
  - Platform transcode (Douyin/TikTok) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: Film / TV footage: the picture is cut from an existing film, series or short drama; a remake has to find the same clip in the source and cut it (rights belong to the studio, commercial use needs a licence); without the source, shoot it yourself with the same shot size, camera setup and lighting, or approximate it with AI; real material the user must supply: clip from a film / series (whole frame)

</details>

<details class="ref"><summary>#8 00:05.422–00:06.131 · film / TV footage + code / editor overlays (subtitles); brings in real material (clip from a film / series)</summary>

![shot_008](shots/shot_008.jpg)

**Visible on screen** (check against the frames)
- Picture: Top: man working with tools on the helmet in a garage; bottom: Kallaway.
- Framing / light: medium close-up; right of centre; key light frontal (from the camera side; both sides of the subject about equally bright); soft light (almost no lit / shadow edge); neutral tone
- Text track (subtitle/bottom): REP / REPRESENT
- Text track (text/middle): 4ST CLU
- Text track (subtitle/middle): the world's / first personal
- [AI assistant review] Handheld YouTube-style workshop footage of a real build with natural noise, sparks and physical metal; sourced from the engineer's channel and press clips.

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: film / TV footage 55%, AI-generated video 17%, live action 17% (fused_agent)
- ⚠️ To confirm: film / TV footage rests on a single image reader (the tools cannot measure this class): film / TV footage is easily confused with AI dramas and self-shot footage, take another look
- Material: film / TV source (rights belong to the studio): clip from a film / series
- Basis (tool measurements, not necessarily visible to the eye):
  - Low-light shot: 54% of the frame is near-black but grainy (not a solid fill), flat blocks cover only 2% of the lit part, and there is a face: the flat blocks / small palette come from crushed shadows, not counted as rendered texture
  - Photographic texture: noise σ=0.18, 138 colours, 23% flat blocks
  - Platform transcode (Douyin/TikTok) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: Film / TV footage: the picture is cut from an existing film, series or short drama; a remake has to find the same clip in the source and cut it (rights belong to the studio, commercial use needs a licence); without the source, shoot it yourself with the same shot size, camera setup and lighting, or approximate it with AI; real material the user must supply: clip from a film / series (whole frame)

</details>

<details class="ref"><summary>#9 00:06.131–00:07.049 · film / TV footage + code / editor overlays (subtitles); brings in real material (clip from a film / series)</summary>

![shot_009](shots/shot_009.jpg)

**Visible on screen** (check against the frames)
- Picture: Top: glowing blue arc reactor close up; bottom: Kallaway.
- Framing / light: medium close-up; centred; camera push-in; key light frame left, three-quarter front; soft light (wide lit-to-shadow ramp); cool tone
- Text track (text/bottom): REPRESENT
- Text track (subtitle/middle): first personal / hydrogen
- [AI assistant review] Handheld YouTube-style workshop footage of a real build with natural noise, sparks and physical metal; sourced from the engineer's channel and press clips.

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: film / TV footage 55%, AI-generated video 17%, live action 17% (fused_agent)
- ⚠️ To confirm: film / TV footage rests on a single image reader (the tools cannot measure this class): film / TV footage is easily confused with AI dramas and self-shot footage, take another look
- Material: film / TV source (rights belong to the studio): clip from a film / series
- Basis (tool measurements, not necessarily visible to the eye):
  - Low-light shot: 35% of the frame is near-black but grainy (not a solid fill), flat blocks cover only 1% of the lit part, and there is a face: the flat blocks / small palette come from crushed shadows, not counted as rendered texture
  - Photographic texture: noise σ=0.36, 625 colours, 13% flat blocks
  - Platform transcode (Douyin/TikTok) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: Film / TV footage: the picture is cut from an existing film, series or short drama; a remake has to find the same clip in the source and cut it (rights belong to the studio, commercial use needs a licence); without the source, shoot it yourself with the same shot size, camera setup and lighting, or approximate it with AI; real material the user must supply: clip from a film / series (whole frame)

</details>

<details class="ref"><summary>#10 00:07.049–00:08.342 · film / TV footage + code / editor overlays (text labels, static graphics); brings in real material (clip from a film / series)</summary>

![shot_010](shots/shot_010.jpg)

**Visible on screen** (check against the frames)
- Picture: Top: chest reactor lit on armoured torso, red arrow; bottom: Kallaway.
- Framing / light: medium close-up; centred; camera push-in; key light frame left, three-quarter front; soft light (wide lit-to-shadow ramp); neutral tone
- Text track (text/bottom): REPRESENT
- Text track (text/middle): reactor.
- [AI assistant review] Handheld YouTube-style workshop footage of a real build with natural noise, sparks and physical metal; sourced from the engineer's channel and press clips.

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: film / TV footage 55%, AI-generated video 17%, live action 17% (fused_agent)
- ⚠️ To confirm: film / TV footage rests on a single image reader (the tools cannot measure this class): film / TV footage is easily confused with AI dramas and self-shot footage, take another look
- Material: film / TV source (rights belong to the studio): clip from a film / series
- Basis (tool measurements, not necessarily visible to the eye):
  - Low-light shot: 37% of the frame is near-black but grainy (not a solid fill), flat blocks cover only 3% of the lit part, and there is a face: the flat blocks / small palette come from crushed shadows, not counted as rendered texture
  - Photographic texture: noise σ=0.39, 121 colours, 15% flat blocks
  - Platform transcode (Douyin/TikTok) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: Film / TV footage: the picture is cut from an existing film, series or short drama; a remake has to find the same clip in the source and cut it (rights belong to the studio, commercial use needs a licence); without the source, shoot it yourself with the same shot size, camera setup and lighting, or approximate it with AI; real material the user must supply: clip from a film / series (whole frame)

</details>

<details class="ref"><summary>#11 00:08.342–00:08.926 · live action + code / editor overlays (subtitles, text labels, styled text); brings in real material (live footage)</summary>

![shot_011](shots/shot_011.jpg)

**Visible on screen** (check against the frames)
- Picture: Full-frame talking head: Kallaway (black cap, black hoodie, dark bookshelf set with warm practicals) speaks to camera with hand gestures; word-by-word yellow caption lower third.
- Acting: excited (medium) · eyes wide, raised brows, direct look to camera, mouth animated; delivery: fast, upbeat explainer delivery
- Camera / lighting: close-up; eye level; tripod; low key (subject lit on its own, background held black); key light frame left, three-quarter front; lighting ratio about 2.4:1 (1.2 stops); medium-soft
- Text track (subtitle/bottom): REPRESENT / OWNERS CLUS
- Text track (text/middle): It's insane.
- [AI assistant review] Single on-camera person fills the frame; large kinetic captions; no b-roll.

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: live action 67%, AI-generated video 11%, AI avatar (talking head) 8% (fused_agent)
- Material: the user's real material: live footage
- Basis (tool measurements, not necessarily visible to the eye):
  - A face covers 13% of the frame and appears in 100% of sampled frames: a close-up of a person, flat colour blocks mostly come from walls / clothing, rendered-texture cues down-weighted
  - Photographic texture: noise σ=0.09, 77 colours, 41% flat blocks
  - Platform transcode (Douyin/TikTok) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: Source is live action: reshoot per the shooting plan (shot size / camera setup / lighting); run rea-video plan --mode ai to remake with AI instead; real material the user must supply: live footage (whole frame)

</details>

<details class="ref"><summary>#12 00:08.926–00:10.010 · film / TV footage + code / editor overlays (subtitles, title); brings in real material (clip from a film / series)</summary>

![shot_012](shots/shot_012.jpg)

**Visible on screen** (check against the frames)
- Picture: Top: portrait of Alex, a man in a tan t-shirt in a workshop; bottom: Kallaway.
- Framing / light: medium close-up; centred; key light frame left, three-quarter front; medium-soft; neutral tone
- Text track (subtitle/bottom): REPRESE / REPRES / REF
- Text track (subtitle/middle): 69-71 / LAS VEGAS.NEVA / ADA
- Text track (subtitle/middle): This is Alex. / He's a Russian
- Text track (title/top): DYouTube
- [AI assistant review] Handheld YouTube-style workshop footage of a real build with natural noise, sparks and physical metal; sourced from the engineer's channel and press clips.

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: film / TV footage 53%, AI-generated video 17%, live action 16% (fused_agent)
- ⚠️ To confirm: film / TV footage rests on a single image reader (the tools cannot measure this class): film / TV footage is easily confused with AI dramas and self-shot footage, take another look
- Material: film / TV source (rights belong to the studio): clip from a film / series
- Basis (tool measurements, not necessarily visible to the eye):
  - Low-light shot: 40% of the frame is near-black but grainy (not a solid fill), flat blocks cover only 2% of the lit part, and there is a face: the flat blocks / small palette come from crushed shadows, not counted as rendered texture
  - Photographic texture: noise σ=0.26, 136 colours, 14% flat blocks
  - Platform transcode (Douyin/TikTok) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content
  - 100% of sampled frames show a frontal face on a fixed camera, voice on the audio track

- Remake: Film / TV footage: the picture is cut from an existing film, series or short drama; a remake has to find the same clip in the source and cut it (rights belong to the studio, commercial use needs a licence); without the source, shoot it yourself with the same shot size, camera setup and lighting, or approximate it with AI; real material the user must supply: clip from a film / series (whole frame)

</details>

<details class="ref"><summary>#13 00:10.010–00:10.719 · film / TV footage + code / editor overlays (text labels); brings in real material (clip from a film / series)</summary>

![shot_013](shots/shot_013.jpg)

**Visible on screen** (check against the frames)
- Picture: Top: welding sparks in a dark workshop; bottom: Kallaway.
- Framing / light: medium close-up; centred; camera push-in; key light frame left, three-quarter front; soft light (wide lit-to-shadow ramp); cool tone
- Text track (text/bottom): REPRESE
- Text track (text/middle): engineer.
- [AI assistant review] Handheld YouTube-style workshop footage of a real build with natural noise, sparks and physical metal; sourced from the engineer's channel and press clips.

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: film / TV footage 55%, AI-generated video 17%, live action 17% (fused_agent)
- ⚠️ To confirm: film / TV footage rests on a single image reader (the tools cannot measure this class): film / TV footage is easily confused with AI dramas and self-shot footage, take another look
- Material: film / TV source (rights belong to the studio): clip from a film / series
- Basis (tool measurements, not necessarily visible to the eye):
  - Low-light shot: 45% of the frame is near-black but grainy (not a solid fill), flat blocks cover only 1% of the lit part, and there is a face: the flat blocks / small palette come from crushed shadows, not counted as rendered texture
  - Photographic texture: noise σ=0.30, 179 colours, 11% flat blocks
  - Platform transcode (Douyin/TikTok) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: Film / TV footage: the picture is cut from an existing film, series or short drama; a remake has to find the same clip in the source and cut it (rights belong to the studio, commercial use needs a licence); without the source, shoot it yourself with the same shot size, camera setup and lighting, or approximate it with AI; real material the user must supply: clip from a film / series (whole frame)

</details>

<details class="ref"><summary>#14 00:10.719–00:11.345 · film / TV footage + code / editor overlays (text labels, static graphics); brings in real material (clip from a film / series)</summary>

![shot_014](shots/shot_014.jpg)

**Visible on screen** (check against the frames)
- Picture: Top: welder working on a metal suit piece; bottom: Kallaway.
- Framing / light: medium close-up; centred; camera push-in; key light frame left, three-quarter front; soft light (wide lit-to-shadow ramp); cool tone
- Text track (text/bottom): REPI
- Text track (text/middle): engineer.
- [AI assistant review] Handheld YouTube-style workshop footage of a real build with natural noise, sparks and physical metal; sourced from the engineer's channel and press clips.

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: film / TV footage 55%, AI-generated video 17%, live action 17% (fused_agent)
- ⚠️ To confirm: film / TV footage rests on a single image reader (the tools cannot measure this class): film / TV footage is easily confused with AI dramas and self-shot footage, take another look
- Material: film / TV source (rights belong to the studio): clip from a film / series
- Basis (tool measurements, not necessarily visible to the eye):
  - Low-light shot: 51% of the frame is near-black but grainy (not a solid fill), flat blocks cover only 0% of the lit part, and there is a face: the flat blocks / small palette come from crushed shadows, not counted as rendered texture
  - Photographic texture: noise σ=0.25, 207 colours, 18% flat blocks
  - Platform transcode (Douyin/TikTok) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: Film / TV footage: the picture is cut from an existing film, series or short drama; a remake has to find the same clip in the source and cut it (rights belong to the studio, commercial use needs a licence); without the source, shoot it yourself with the same shot size, camera setup and lighting, or approximate it with AI; real material the user must supply: clip from a film / series (whole frame)

</details>

<details class="ref"><summary>#15 00:11.345–00:12.513 · 3D render + code / editor overlays (subtitles)</summary>

![shot_015](shots/shot_015.jpg)

**Visible on screen** (check against the frames)
- Picture: Top: dark smoky render of a chained armoured bust with glowing blue eye; bottom: Kallaway.
- Framing / light: medium close-up; centred; camera push-in; key light frame left, three-quarter front; soft light (wide lit-to-shadow ramp); cool tone
- Text track (subtitle/bottom): REPRESENT / REPRES
- Text track (subtitle/middle): And his fans / call him / The Real Tony Stark.
- [AI assistant review] Glossy dark helmet with rim light and chains: studio render or promo render, steady geometry, smoky background.

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: 3D render 48%, film / TV footage 22%, AI-generated video 19% (fused_agent)
- Material: rendered by the creator
- Basis (tool measurements, not necessarily visible to the eye):
  - Low-light shot: 40% of the frame is near-black but grainy (not a solid fill), flat blocks cover only 23% of the lit part, and there is a face: the flat blocks / small palette come from crushed shadows, not counted as rendered texture
  - Platform transcode (Douyin/TikTok) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: 3D render: a video model gives an approximation (see the generation units); for precise multiple angles, model in 3D and render in Blender

</details>

<details class="ref"><summary>#16 00:12.513–00:13.722 · film / TV footage + code / editor overlays (text labels); brings in real material (clip from a film / series)</summary>

![shot_016](shots/shot_016.jpg)

**Visible on screen** (check against the frames)
- Picture: Top: Alex standing by the finished suit with blue-lit eyes; bottom: Kallaway.
- Framing / light: medium close-up; centred; camera pan / track; key light frame left, three-quarter front; soft light (wide lit-to-shadow ramp); cool tone
- Text track (text/bottom): REPRESENT
- Text track (text/bottom): REPRESENT
- Text track (text/middle): The Real Tony Stark.
- Text track (text/middle): Now in order
- [AI assistant review] Handheld YouTube-style workshop footage of a real build with natural noise, sparks and physical metal; sourced from the engineer's channel and press clips.

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: film / TV footage 54%, AI-generated video 17%, live action 16% (fused_agent)
- ⚠️ To confirm: film / TV footage rests on a single image reader (the tools cannot measure this class): film / TV footage is easily confused with AI dramas and self-shot footage, take another look
- Material: film / TV source (rights belong to the studio): clip from a film / series
- Basis (tool measurements, not necessarily visible to the eye):
  - Low-light shot: 36% of the frame is near-black but grainy (not a solid fill), flat blocks cover only 11% of the lit part, and there is a face: the flat blocks / small palette come from crushed shadows, not counted as rendered texture
  - Photographic texture: noise σ=0.21, 224 colours, 19% flat blocks
  - Platform transcode (Douyin/TikTok) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: Film / TV footage: the picture is cut from an existing film, series or short drama; a remake has to find the same clip in the source and cut it (rights belong to the studio, commercial use needs a licence); without the source, shoot it yourself with the same shot size, camera setup and lighting, or approximate it with AI; real material the user must supply: clip from a film / series (whole frame)

</details>

<details class="ref"><summary>#17 00:13.722–00:15.432 · live action + code / editor overlays (subtitles); brings in real material (live footage)</summary>

![shot_017](shots/shot_017.jpg)

**Visible on screen** (check against the frames)
- Picture: Full-frame talking head: Kallaway (black cap, black hoodie, dark bookshelf set with warm practicals) speaks to camera with hand gestures; word-by-word yellow caption lower third.
- Acting: excited (medium) · eyes wide, raised brows, direct look to camera, mouth animated; delivery: fast, upbeat explainer delivery
- Camera / lighting: close-up; eye level; tripod; night / low-light ambient, no dedicated fill; key light frame left, three-quarter front; lighting ratio about 1.6:1 (0.6 stops); soft light (wide lit-to-shadow ramp)
- Text track (subtitle/middle): to make / the suit / functional,
- [AI assistant review] Single on-camera person fills the frame; large kinetic captions; no b-roll.

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: live action 69%, AI-generated video 12%, AI avatar (talking head) 8% (fused_agent)
- Material: the user's real material: live footage
- Basis (tool measurements, not necessarily visible to the eye):
  - Low-light shot: 41% of the frame is near-black but grainy (not a solid fill), flat blocks cover only 2% of the lit part, and there is a face: the flat blocks / small palette come from crushed shadows, not counted as rendered texture
  - Photographic texture: noise σ=0.25, 159 colours, 18% flat blocks
  - Platform transcode (Douyin/TikTok) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: Source is live action: reshoot per the shooting plan (shot size / camera setup / lighting); run rea-video plan --mode ai to remake with AI instead; real material the user must supply: live footage (whole frame)

</details>

<details class="ref"><summary>#18 00:15.432–00:16.058 · film / TV footage + code / editor overlays (subtitles, static graphics); brings in real material (clip from a film / series)</summary>

![shot_018](shots/shot_018.jpg)

**Visible on screen** (check against the frames)
- Picture: Top: man with hand on face lifting a helmet visor; bottom: Kallaway.
- Framing / light: medium close-up; centred; camera pull-out; key light frame left (side light); medium-soft; neutral tone
- Text track (text/bottom): REPRESENT
- Text track (subtitle/middle): he had to invent / a bunch of
- [AI assistant review] Handheld YouTube-style workshop footage of a real build with natural noise, sparks and physical metal; sourced from the engineer's channel and press clips.

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: film / TV footage 55%, AI-generated video 17%, live action 17% (fused_agent)
- ⚠️ To confirm: film / TV footage rests on a single image reader (the tools cannot measure this class): film / TV footage is easily confused with AI dramas and self-shot footage, take another look
- Material: film / TV source (rights belong to the studio): clip from a film / series
- Basis (tool measurements, not necessarily visible to the eye):
  - Low-light shot: 35% of the frame is near-black but grainy (not a solid fill), flat blocks cover only 3% of the lit part, and there is a face: the flat blocks / small palette come from crushed shadows, not counted as rendered texture
  - Photographic texture: noise σ=0.24, 121 colours, 12% flat blocks
  - Platform transcode (Douyin/TikTok) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: Film / TV footage: the picture is cut from an existing film, series or short drama; a remake has to find the same clip in the source and cut it (rights belong to the studio, commercial use needs a licence); without the source, shoot it yourself with the same shot size, camera setup and lighting, or approximate it with AI; real material the user must supply: clip from a film / series (whole frame)

</details>

<details class="ref"><summary>#19 00:16.058–00:17.059 · film / TV footage + code / editor overlays (subtitles, static graphics); brings in real material (clip from a film / series)</summary>

![shot_019](shots/shot_019.jpg)

**Visible on screen** (check against the frames)
- Picture: Top: hammer forging glowing metal, sparks; bottom: Kallaway.
- Framing / light: medium close-up; centred; camera push-in; key light frame left, three-quarter front; soft light (wide lit-to-shadow ramp); neutral tone
- Text track (text/bottom): REPRESENT
- Text track (subtitle/middle): new things. / The reactor is one..
- [AI assistant review] Handheld YouTube-style workshop footage of a real build with natural noise, sparks and physical metal; sourced from the engineer's channel and press clips.

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: film / TV footage 55%, AI-generated video 17%, live action 16% (fused_agent)
- ⚠️ To confirm: film / TV footage rests on a single image reader (the tools cannot measure this class): film / TV footage is easily confused with AI dramas and self-shot footage, take another look
- Material: film / TV source (rights belong to the studio): clip from a film / series
- Basis (tool measurements, not necessarily visible to the eye):
  - Low-light shot: 32% of the frame is near-black but grainy (not a solid fill), flat blocks cover only 4% of the lit part, and there is a face: the flat blocks / small palette come from crushed shadows, not counted as rendered texture
  - Photographic texture: noise σ=0.26, 182 colours, 13% flat blocks
  - Platform transcode (Douyin/TikTok) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: Film / TV footage: the picture is cut from an existing film, series or short drama; a remake has to find the same clip in the source and cut it (rights belong to the studio, commercial use needs a licence); without the source, shoot it yourself with the same shot size, camera setup and lighting, or approximate it with AI; real material the user must supply: clip from a film / series (whole frame)

</details>

<details class="ref"><summary>#20 00:17.059–00:18.143 · film / TV footage + code / editor overlays (subtitles, text labels, static graphics, styled text); brings in real material (clip from a film / series)</summary>

![shot_020](shots/shot_020.jpg)

**Visible on screen** (check against the frames)
- Picture: Top: suit reactor glowing on chest, workshop; bottom: Kallaway.
- Framing / light: medium close-up; centred; camera push-in; key light frame left, three-quarter front; soft light (wide lit-to-shadow ramp); neutral tone
- Text track (text/bottom): REPRESENT
- Text track (subtitle/bottom): REPRESENT / OWRIERS CLUO
- Text track (text/middle): The reactor is one..
- Text track (text/middle): but
- [AI assistant review] Handheld YouTube-style workshop footage of a real build with natural noise, sparks and physical metal; sourced from the engineer's channel and press clips.

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: film / TV footage 55%, AI-generated video 17%, live action 17% (fused_agent)
- ⚠️ To confirm: film / TV footage rests on a single image reader (the tools cannot measure this class): film / TV footage is easily confused with AI dramas and self-shot footage, take another look
- Material: film / TV source (rights belong to the studio): clip from a film / series
- Basis (tool measurements, not necessarily visible to the eye):
  - Low-light shot: 37% of the frame is near-black but grainy (not a solid fill), flat blocks cover only 2% of the lit part, and there is a face: the flat blocks / small palette come from crushed shadows, not counted as rendered texture
  - Photographic texture: noise σ=0.40, 123 colours, 12% flat blocks
  - Platform transcode (Douyin/TikTok) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: Film / TV footage: the picture is cut from an existing film, series or short drama; a remake has to find the same clip in the source and cut it (rights belong to the studio, commercial use needs a licence); without the source, shoot it yourself with the same shot size, camera setup and lighting, or approximate it with AI; real material the user must supply: clip from a film / series (whole frame)

</details>

<details class="ref"><summary>#21 00:18.143–00:19.102 · live action + code / editor overlays (subtitles, styled text); brings in real material (live footage)</summary>

![shot_021](shots/shot_021.jpg)

**Visible on screen** (check against the frames)
- Picture: Full-frame talking head: Kallaway (black cap, black hoodie, dark bookshelf set with warm practicals) speaks to camera with hand gestures; word-by-word yellow caption lower third.
- Acting: excited (medium) · eyes wide, raised brows, direct look to camera, mouth animated; delivery: fast, upbeat explainer delivery
- Camera / lighting: close-up; eye level; tripod; low key (subject lit on its own, background held black); key light frame left, three-quarter front; lighting ratio about 1.4:1 (0.5 stops); soft light (wide lit-to-shadow ramp)
- Text track (subtitle/bottom): REPRE / OW / REPRESNT / OWN
- Text track (subtitle/middle): built / this...
- [AI assistant review] Single on-camera person fills the frame; large kinetic captions; no b-roll.

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: live action 70%, AI-generated video 12%, AI avatar (talking head) 8% (fused_agent)
- Material: the user's real material: live footage
- Basis (tool measurements, not necessarily visible to the eye):
  - Low-light shot: 53% of the frame is near-black but grainy (not a solid fill), flat blocks cover only 1% of the lit part, and there is a face: the flat blocks / small palette come from crushed shadows, not counted as rendered texture
  - Photographic texture: noise σ=0.14, 79 colours, 32% flat blocks
  - Platform transcode (Douyin/TikTok) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: Source is live action: reshoot per the shooting plan (shot size / camera setup / lighting); run rea-video plan --mode ai to remake with AI instead; real material the user must supply: live footage (whole frame)

</details>

<details class="ref"><summary>#22 00:19.102–00:19.561 · live action + code / editor overlays (text labels, title); brings in real material (live footage)</summary>

![shot_022](shots/shot_022.jpg)

**Visible on screen** (check against the frames)
- Picture: Full-frame talking head: Kallaway (black cap, black hoodie, dark bookshelf set with warm practicals) speaks to camera with hand gestures; word-by-word yellow caption lower third.
- Acting: excited (medium) · eyes wide, raised brows, direct look to camera, mouth animated; delivery: fast, upbeat explainer delivery
- Camera / lighting: close-up; eye level; tripod; three-quarter key + fill (standard set-up); key light frame left, three-quarter front; lighting ratio about 1.4:1 (0.5 stops); soft light (wide lit-to-shadow ramp)
- Text track (text/bottom): REPRESE
- Text track (text/middle): A pneumatic
- Text track (title/top): 310 / OHEX / 3M3 / HEX
- Text track (title/top): HEX / M3-16-18 / yroncy / M320
- [AI assistant review] Single on-camera person fills the frame; large kinetic captions; no b-roll.

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: live action 70%, AI-generated video 12%, AI avatar (talking head) 8% (fused_agent)
- Material: the user's real material: live footage
- Basis (tool measurements, not necessarily visible to the eye):
  - Low-light shot: 49% of the frame is near-black but grainy (not a solid fill), flat blocks cover only 2% of the lit part, and there is a face: the flat blocks / small palette come from crushed shadows, not counted as rendered texture
  - Photographic texture: noise σ=0.16, 83 colours, 31% flat blocks
  - Platform transcode (Douyin/TikTok) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: Source is live action: reshoot per the shooting plan (shot size / camera setup / lighting); run rea-video plan --mode ai to remake with AI instead; real material the user must supply: live footage (whole frame)

</details>

<details class="ref"><summary>#23 00:19.561–00:20.854 · film / TV footage + code / editor overlays (text labels, title, static graphics); brings in real material (clip from a film / series)</summary>

![shot_023](shots/shot_023.jpg)

**Visible on screen** (check against the frames)
- Picture: Top: pneumatic arm assembly on a bench; bottom: Kallaway.
- Framing / light: medium close-up; centred; camera push-in; key light frontal (from the camera side; both sides of the subject about equally bright); soft light (wide lit-to-shadow ramp); neutral tone
- Text track (text/middle): sensor system
- Text track (title/top): OLE / H3-34-5 / OHEX / 3M3
- Text track (title/top): PHEX / M3-16-18 / OM3 / M3
- [AI assistant review] Handheld YouTube-style workshop footage of a real build with natural noise, sparks and physical metal; sourced from the engineer's channel and press clips.

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: film / TV footage 55%, AI-generated video 17%, live action 17% (fused_agent)
- ⚠️ To confirm: film / TV footage rests on a single image reader (the tools cannot measure this class): film / TV footage is easily confused with AI dramas and self-shot footage, take another look
- Material: film / TV source (rights belong to the studio): clip from a film / series
- Basis (tool measurements, not necessarily visible to the eye):
  - Low-light shot: 34% of the frame is near-black but grainy (not a solid fill), flat blocks cover only 1% of the lit part, and there is a face: the flat blocks / small palette come from crushed shadows, not counted as rendered texture
  - Photographic texture: noise σ=0.37, 192 colours, 12% flat blocks
  - Platform transcode (Douyin/TikTok) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: Film / TV footage: the picture is cut from an existing film, series or short drama; a remake has to find the same clip in the source and cut it (rights belong to the studio, commercial use needs a licence); without the source, shoot it yourself with the same shot size, camera setup and lighting, or approximate it with AI; real material the user must supply: clip from a film / series (whole frame)

</details>

<details class="ref"><summary>#24 00:20.854–00:22.439 · film / TV footage + code / editor overlays (subtitles); brings in real material (clip from a film / series)</summary>

![shot_024](shots/shot_024.jpg)

**Visible on screen** (check against the frames)
- Picture: Top: mechanical arm linkages, red tubing; bottom: Kallaway.
- Framing / light: medium close-up; centred; camera push-in; key light frame left, three-quarter front; soft light (wide lit-to-shadow ramp); neutral tone
- Text track (text/bottom): REPRESENT
- Text track (subtitle/middle): that links / the suit's / movement
- [AI assistant review] Handheld YouTube-style workshop footage of a real build with natural noise, sparks and physical metal; sourced from the engineer's channel and press clips.

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: film / TV footage 55%, AI-generated video 17%, live action 16% (fused_agent)
- ⚠️ To confirm: film / TV footage rests on a single image reader (the tools cannot measure this class): film / TV footage is easily confused with AI dramas and self-shot footage, take another look
- Material: film / TV source (rights belong to the studio): clip from a film / series
- Basis (tool measurements, not necessarily visible to the eye):
  - Low-light shot: 49% of the frame is near-black but grainy (not a solid fill), flat blocks cover only 3% of the lit part, and there is a face: the flat blocks / small palette come from crushed shadows, not counted as rendered texture
  - Photographic texture: noise σ=0.27, 126 colours, 18% flat blocks
  - Platform transcode (Douyin/TikTok) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: Film / TV footage: the picture is cut from an existing film, series or short drama; a remake has to find the same clip in the source and cut it (rights belong to the studio, commercial use needs a licence); without the source, shoot it yourself with the same shot size, camera setup and lighting, or approximate it with AI; real material the user must supply: clip from a film / series (whole frame)

</details>

<details class="ref"><summary>#25 00:22.439–00:23.023 · live action + code / editor overlays (text labels, styled text); brings in real material (live footage)</summary>

![shot_025](shots/shot_025.jpg)

**Visible on screen** (check against the frames)
- Picture: Full-frame talking head: Kallaway (black cap, black hoodie, dark bookshelf set with warm practicals) speaks to camera with hand gestures; word-by-word yellow caption lower third.
- Acting: excited (medium) · eyes wide, raised brows, direct look to camera, mouth animated; delivery: fast, upbeat explainer delivery
- Camera / lighting: close-up; eye level; tripod; low key (subject lit on its own, background held black); key light frame left, three-quarter front; lighting ratio about 1.5:1 (0.6 stops); soft light (wide lit-to-shadow ramp)
- Text track (text/bottom): REPRESENT
- Text track (text/bottom): REPRESENI
- Text track (text/middle): his
- Text track (text/middle): So when
- [AI assistant review] Single on-camera person fills the frame; large kinetic captions; no b-roll.

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: live action 70%, AI-generated video 12%, AI avatar (talking head) 8% (fused_agent)
- Material: the user's real material: live footage
- Basis (tool measurements, not necessarily visible to the eye):
  - Low-light shot: 56% of the frame is near-black but grainy (not a solid fill), flat blocks cover only 2% of the lit part, and there is a face: the flat blocks / small palette come from crushed shadows, not counted as rendered texture
  - Photographic texture: noise σ=0.11, 74 colours, 36% flat blocks
  - Platform transcode (Douyin/TikTok) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: Source is live action: reshoot per the shooting plan (shot size / camera setup / lighting); run rea-video plan --mode ai to remake with AI instead; real material the user must supply: live footage (whole frame)

</details>

<details class="ref"><summary>#26 00:23.023–00:24.274 · film / TV footage + code / editor overlays (text labels); brings in real material (clip from a film / series)</summary>

![shot_026](shots/shot_026.jpg)

**Visible on screen** (check against the frames)
- Picture: Top: red mechanical arm rig; bottom: Kallaway.
- Framing / light: medium close-up; centred; camera push-in; key light frontal (from the camera side; both sides of the subject about equally bright); soft light (wide lit-to-shadow ramp); neutral tone
- Text track (text/bottom): REPRES
- Text track (text/middle): he flexes,
- [AI assistant review] Handheld YouTube-style workshop footage of a real build with natural noise, sparks and physical metal; sourced from the engineer's channel and press clips.

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: film / TV footage 55%, AI-generated video 17%, live action 17% (fused_agent)
- ⚠️ To confirm: film / TV footage rests on a single image reader (the tools cannot measure this class): film / TV footage is easily confused with AI dramas and self-shot footage, take another look
- Material: film / TV source (rights belong to the studio): clip from a film / series
- Basis (tool measurements, not necessarily visible to the eye):
  - Low-light shot: 30% of the frame is near-black but grainy (not a solid fill), flat blocks cover only 1% of the lit part, and there is a face: the flat blocks / small palette come from crushed shadows, not counted as rendered texture
  - Photographic texture: noise σ=0.35, 193 colours, 11% flat blocks
  - Platform transcode (Douyin/TikTok) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: Film / TV footage: the picture is cut from an existing film, series or short drama; a remake has to find the same clip in the source and cut it (rights belong to the studio, commercial use needs a licence); without the source, shoot it yourself with the same shot size, camera setup and lighting, or approximate it with AI; real material the user must supply: clip from a film / series (whole frame)

</details>

<details class="ref"><summary>#27 00:24.274–00:25.067 · film / TV footage + code / editor overlays (text labels, title); brings in real material (clip from a film / series)</summary>

![shot_027](shots/shot_027.jpg)

**Visible on screen** (check against the frames)
- Picture: Top: man in AC/DC shirt demonstrating arm rig; bottom: Kallaway.
- Framing / light: medium close-up; centred; camera push-in; key light frontal (from the camera side; both sides of the subject about equally bright); soft light (wide lit-to-shadow ramp); neutral tone
- Text track (text/bottom): REPRES
- Text track (text/middle): it flexes...
- Text track (text/middle): just like
- Text track (title/top): ACYOC
- [AI assistant review] Handheld YouTube-style workshop footage of a real build with natural noise, sparks and physical metal; sourced from the engineer's channel and press clips.

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: film / TV footage 55%, AI-generated video 17%, live action 17% (fused_agent)
- ⚠️ To confirm: film / TV footage rests on a single image reader (the tools cannot measure this class): film / TV footage is easily confused with AI dramas and self-shot footage, take another look
- Material: film / TV source (rights belong to the studio): clip from a film / series
- Basis (tool measurements, not necessarily visible to the eye):
  - Low-light shot: 32% of the frame is near-black but grainy (not a solid fill), flat blocks cover only 1% of the lit part, and there is a face: the flat blocks / small palette come from crushed shadows, not counted as rendered texture
  - Photographic texture: noise σ=0.34, 196 colours, 12% flat blocks
  - Platform transcode (Douyin/TikTok) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: Film / TV footage: the picture is cut from an existing film, series or short drama; a remake has to find the same clip in the source and cut it (rights belong to the studio, commercial use needs a licence); without the source, shoot it yourself with the same shot size, camera setup and lighting, or approximate it with AI; real material the user must supply: clip from a film / series (whole frame)

</details>

<details class="ref"><summary>#28 00:25.067–00:25.984 · live action + code / editor overlays (text labels); brings in real material (live footage)</summary>

![shot_028](shots/shot_028.jpg)

**Visible on screen** (check against the frames)
- Picture: Full-frame talking head: Kallaway (black cap, black hoodie, dark bookshelf set with warm practicals) speaks to camera with hand gestures; word-by-word yellow caption lower third.
- Acting: excited (medium) · eyes wide, raised brows, direct look to camera, mouth animated; delivery: fast, upbeat explainer delivery
- Camera / lighting: close-up; eye level; tripod; low key (subject lit on its own, background held black); key light frame left, three-quarter front; lighting ratio about 1.8:1 (0.8 stops); soft light (wide lit-to-shadow ramp)
- Text track (text/middle): the movie.
- [AI assistant review] Single on-camera person fills the frame; large kinetic captions; no b-roll.

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: live action 70%, AI-generated video 12%, AI avatar (talking head) 8% (fused_agent)
- Material: the user's real material: live footage
- Basis (tool measurements, not necessarily visible to the eye):
  - Low-light shot: 42% of the frame is near-black but grainy (not a solid fill), flat blocks cover only 1% of the lit part, and there is a face: the flat blocks / small palette come from crushed shadows, not counted as rendered texture
  - Photographic texture: noise σ=0.24, 144 colours, 16% flat blocks
  - Platform transcode (Douyin/TikTok) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: Source is live action: reshoot per the shooting plan (shot size / camera setup / lighting); run rea-video plan --mode ai to remake with AI instead; real material the user must supply: live footage (whole frame)

</details>

<details class="ref"><summary>#29 00:25.984–00:27.236 · film / TV footage + code / editor overlays (subtitles, text labels); brings in real material (clip from a film / series)</summary>

![shot_029](shots/shot_029.jpg)

**Visible on screen** (check against the frames)
- Picture: Top: man with blue chest glow, wearing the harness; bottom: Kallaway.
- Framing / light: medium close-up; centred; camera push-in; key light frame left, three-quarter front; soft light (wide lit-to-shadow ramp); neutral tone
- Text track (subtitle/bottom): REPRESENT / REPRES
- Text track (subtitle/middle): He also designed / a plasma / propulsion
- Text track (text/middle): DELTA
- [AI assistant review] Handheld YouTube-style workshop footage of a real build with natural noise, sparks and physical metal; sourced from the engineer's channel and press clips.

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: film / TV footage 55%, AI-generated video 17%, live action 17% (fused_agent)
- ⚠️ To confirm: film / TV footage rests on a single image reader (the tools cannot measure this class): film / TV footage is easily confused with AI dramas and self-shot footage, take another look
- Material: film / TV source (rights belong to the studio): clip from a film / series
- Basis (tool measurements, not necessarily visible to the eye):
  - Low-light shot: 32% of the frame is near-black but grainy (not a solid fill), flat blocks cover only 3% of the lit part, and there is a face: the flat blocks / small palette come from crushed shadows, not counted as rendered texture
  - Photographic texture: noise σ=0.29, 182 colours, 12% flat blocks
  - Platform transcode (Douyin/TikTok) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: Film / TV footage: the picture is cut from an existing film, series or short drama; a remake has to find the same clip in the source and cut it (rights belong to the studio, commercial use needs a licence); without the source, shoot it yourself with the same shot size, camera setup and lighting, or approximate it with AI; real material the user must supply: clip from a film / series (whole frame)

</details>

<details class="ref"><summary>#30 00:27.236–00:29.571 · film / TV footage + code / editor overlays (subtitles); brings in real material (clip from a film / series)</summary>

![shot_030](shots/shot_030.jpg)

**Visible on screen** (check against the frames)
- Picture: Top: man in harness with propulsion rig, garage; bottom: Kallaway.
- Framing / light: medium close-up; centred; camera pull-out; key light frame left, three-quarter front; soft light (wide lit-to-shadow ramp); neutral tone
- Text track (subtitle/bottom): REPRESENT / REPRESEN
- Text track (subtitle/middle): propulsion / system / to make the jet / thrusters
- [AI assistant review] Handheld YouTube-style workshop footage of a real build with natural noise, sparks and physical metal; sourced from the engineer's channel and press clips.

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: film / TV footage 54%, AI-generated video 17%, live action 16% (fused_agent)
- ⚠️ To confirm: film / TV footage rests on a single image reader (the tools cannot measure this class): film / TV footage is easily confused with AI dramas and self-shot footage, take another look
- Material: film / TV source (rights belong to the studio): clip from a film / series
- Basis (tool measurements, not necessarily visible to the eye):
  - Low-light shot: 34% of the frame is near-black but grainy (not a solid fill), flat blocks cover only 6% of the lit part, and there is a face: the flat blocks / small palette come from crushed shadows, not counted as rendered texture
  - Photographic texture: noise σ=0.24, 155 colours, 16% flat blocks
  - Platform transcode (Douyin/TikTok) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: Film / TV footage: the picture is cut from an existing film, series or short drama; a remake has to find the same clip in the source and cut it (rights belong to the studio, commercial use needs a licence); without the source, shoot it yourself with the same shot size, camera setup and lighting, or approximate it with AI; real material the user must supply: clip from a film / series (whole frame)

</details>

<details class="ref"><summary>#31 00:29.571–00:30.197 · film / TV footage + code / editor overlays (text labels); brings in real material (clip from a film / series)</summary>

![shot_031](shots/shot_031.jpg)

**Visible on screen** (check against the frames)
- Picture: Top: bright plasma flame and sparks from cutter; bottom: Kallaway.
- Framing / light: medium close-up; centred; key light frame left, three-quarter front; soft light (wide lit-to-shadow ramp); neutral tone
- Text track (text/bottom): REPRESENT
- Text track (text/middle): actually work.
- [AI assistant review] Handheld YouTube-style workshop footage of a real build with natural noise, sparks and physical metal; sourced from the engineer's channel and press clips.

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: film / TV footage 54%, AI-generated video 17%, live action 16% (fused_agent)
- ⚠️ To confirm: film / TV footage rests on a single image reader (the tools cannot measure this class): film / TV footage is easily confused with AI dramas and self-shot footage, take another look
- Material: film / TV source (rights belong to the studio): clip from a film / series
- Basis (tool measurements, not necessarily visible to the eye):
  - Low-light shot: 25% of the frame is near-black but grainy (not a solid fill), flat blocks cover only 7% of the lit part, and there is a face: the flat blocks / small palette come from crushed shadows, not counted as rendered texture
  - Photographic texture: noise σ=0.26, 165 colours, 14% flat blocks
  - Platform transcode (Douyin/TikTok) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: Film / TV footage: the picture is cut from an existing film, series or short drama; a remake has to find the same clip in the source and cut it (rights belong to the studio, commercial use needs a licence); without the source, shoot it yourself with the same shot size, camera setup and lighting, or approximate it with AI; real material the user must supply: clip from a film / series (whole frame)

</details>

<details class="ref"><summary>#32 00:30.197–00:30.822 · film / TV footage + code / editor overlays (text labels, static graphics); brings in real material (clip from a film / series)</summary>

![shot_032](shots/shot_032.jpg)

**Visible on screen** (check against the frames)
- Picture: Top: workshop with tool walls and test rig; bottom: Kallaway.
- Framing / light: medium close-up; centred; camera pan / track; key light frame left, three-quarter front; soft light (wide lit-to-shadow ramp); neutral tone
- Text track (text/middle): actually work.
- [AI assistant review] Handheld YouTube-style workshop footage of a real build with natural noise, sparks and physical metal; sourced from the engineer's channel and press clips.

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: film / TV footage 54%, AI-generated video 17%, live action 16% (fused_agent)
- ⚠️ To confirm: film / TV footage rests on a single image reader (the tools cannot measure this class): film / TV footage is easily confused with AI dramas and self-shot footage, take another look
- Material: film / TV source (rights belong to the studio): clip from a film / series
- Basis (tool measurements, not necessarily visible to the eye):
  - Low-light shot: 35% of the frame is near-black but grainy (not a solid fill), flat blocks cover only 1% of the lit part, and there is a face: the flat blocks / small palette come from crushed shadows, not counted as rendered texture
  - Photographic texture: noise σ=0.38, 127 colours, 9% flat blocks
  - Platform transcode (Douyin/TikTok) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: Film / TV footage: the picture is cut from an existing film, series or short drama; a remake has to find the same clip in the source and cut it (rights belong to the studio, commercial use needs a licence); without the source, shoot it yourself with the same shot size, camera setup and lighting, or approximate it with AI; real material the user must supply: clip from a film / series (whole frame)

</details>

<details class="ref"><summary>#33 00:30.822–00:31.615 · live action + code / editor overlays (subtitles, text labels); brings in real material (live footage)</summary>

![shot_033](shots/shot_033.jpg)

**Visible on screen** (check against the frames)
- Picture: Full-frame talking head: Kallaway (black cap, black hoodie, dark bookshelf set with warm practicals) speaks to camera with hand gestures; word-by-word yellow caption lower third.
- Acting: excited (medium) · eyes wide, raised brows, direct look to camera, mouth animated; delivery: fast, upbeat explainer delivery
- Camera / lighting: close-up; eye level; tripod; low key (subject lit on its own, background held black); key light frame left, three-quarter front; lighting ratio about 2.1:1 (1.1 stops); hard light (sharp shadow edge)
- Text track (subtitle/bottom): REPRESENT / OWERS CLU
- Text track (text/bottom): REPRESI
- Text track (text/middle): nuts.
- Text track (text/middle): NEYER STOP
- [AI assistant review] Single on-camera person fills the frame; large kinetic captions; no b-roll.

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: live action 67%, AI-generated video 11%, AI avatar (talking head) 8% (fused_agent)
- Material: the user's real material: live footage
- Basis (tool measurements, not necessarily visible to the eye):
  - A face covers 13% of the frame and appears in 100% of sampled frames: a close-up of a person, flat colour blocks mostly come from walls / clothing, rendered-texture cues down-weighted
  - Photographic texture: noise σ=0.08, 78 colours, 40% flat blocks
  - Platform transcode (Douyin/TikTok) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: Source is live action: reshoot per the shooting plan (shot size / camera setup / lighting); run rea-video plan --mode ai to remake with AI instead; real material the user must supply: live footage (whole frame)

</details>

<details class="ref"><summary>#34 00:31.615–00:32.616 · film / TV footage + code / editor overlays (subtitles); brings in real material (clip from a film / series)</summary>

![shot_034](shots/shot_034.jpg)

**Visible on screen** (check against the frames)
- Picture: Top: man gesturing in garage with chest glow; bottom: Kallaway.
- Framing / light: medium close-up; centred; key light frame left, three-quarter front; medium-soft; neutral tone
- Text track (text/bottom): REPRESENT
- Text track (subtitle/middle): MOTORS / VINTAGE
- Text track (subtitle/middle): part of all / is that
- [AI assistant review] Handheld YouTube-style workshop footage of a real build with natural noise, sparks and physical metal; sourced from the engineer's channel and press clips.

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: film / TV footage 54%, AI-generated video 18%, live action 16% (fused_agent)
- ⚠️ To confirm: film / TV footage rests on a single image reader (the tools cannot measure this class): film / TV footage is easily confused with AI dramas and self-shot footage, take another look
- Material: film / TV source (rights belong to the studio): clip from a film / series
- Basis (tool measurements, not necessarily visible to the eye):
  - Low-light shot: 33% of the frame is near-black but grainy (not a solid fill), flat blocks cover only 2% of the lit part, and there is a face: the flat blocks / small palette come from crushed shadows, not counted as rendered texture
  - Photographic texture: noise σ=0.26, 210 colours, 14% flat blocks
  - Platform transcode (Douyin/TikTok) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content
  - 100% of sampled frames show a frontal face on a fixed camera, voice on the audio track

- Remake: Film / TV footage: the picture is cut from an existing film, series or short drama; a remake has to find the same clip in the source and cut it (rights belong to the studio, commercial use needs a licence); without the source, shoot it yourself with the same shot size, camera setup and lighting, or approximate it with AI; real material the user must supply: clip from a film / series (whole frame)

</details>

<details class="ref"><summary>#35 00:32.616–00:33.617 · film / TV footage + code / editor overlays (subtitles, static graphics); brings in real material (clip from a film / series)</summary>

![shot_035](shots/shot_035.jpg)

**Visible on screen** (check against the frames)
- Picture: Top: man arms raised, chest reactor glowing; bottom: Kallaway.
- Framing / light: medium close-up; centred; key light frame left, three-quarter front; soft light (wide lit-to-shadow ramp); neutral tone
- Text track (text/bottom): REPRESENT
- Text track (subtitle/middle): documenting / the whole
- Text track (subtitle/middle): MOTORS / VIRTAGE
- Text track (text/middle): NEVER STOP
- [AI assistant review] Handheld YouTube-style workshop footage of a real build with natural noise, sparks and physical metal; sourced from the engineer's channel and press clips.

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: film / TV footage 55%, AI-generated video 17%, live action 17% (fused_agent)
- ⚠️ To confirm: film / TV footage rests on a single image reader (the tools cannot measure this class): film / TV footage is easily confused with AI dramas and self-shot footage, take another look
- Material: film / TV source (rights belong to the studio): clip from a film / series
- Basis (tool measurements, not necessarily visible to the eye):
  - Low-light shot: 31% of the frame is near-black but grainy (not a solid fill), flat blocks cover only 3% of the lit part, and there is a face: the flat blocks / small palette come from crushed shadows, not counted as rendered texture
  - Photographic texture: noise σ=0.29, 187 colours, 12% flat blocks
  - Platform transcode (Douyin/TikTok) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: Film / TV footage: the picture is cut from an existing film, series or short drama; a remake has to find the same clip in the source and cut it (rights belong to the studio, commercial use needs a licence); without the source, shoot it yourself with the same shot size, camera setup and lighting, or approximate it with AI; real material the user must supply: clip from a film / series (whole frame)

</details>

<details class="ref"><summary>#36 00:33.617–00:34.493 · film / TV footage + code / editor overlays (subtitles, text labels, static graphics); brings in real material (clip from a film / series)</summary>

![shot_036](shots/shot_036.jpg)

**Visible on screen** (check against the frames)
- Picture: Top: man in work shirt in garage; bottom: Kallaway.
- Framing / light: medium close-up; centred; key light frame left, three-quarter front; soft light (wide lit-to-shadow ramp); neutral tone
- Text track (text/bottom): REPRESENT
- Text track (subtitle/middle): SOAST / MOTORS / VIRTAGE / A
- Text track (text/middle): NEVER STOP
- Text track (text/middle): journey
- [AI assistant review] Handheld YouTube-style workshop footage of a real build with natural noise, sparks and physical metal; sourced from the engineer's channel and press clips.

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: film / TV footage 54%, AI-generated video 18%, live action 16% (fused_agent)
- ⚠️ To confirm: film / TV footage rests on a single image reader (the tools cannot measure this class): film / TV footage is easily confused with AI dramas and self-shot footage, take another look
- Material: film / TV source (rights belong to the studio): clip from a film / series
- Basis (tool measurements, not necessarily visible to the eye):
  - Low-light shot: 48% of the frame is near-black but grainy (not a solid fill), flat blocks cover only 2% of the lit part, and there is a face: the flat blocks / small palette come from crushed shadows, not counted as rendered texture
  - Photographic texture: noise σ=0.28, 83 colours, 14% flat blocks
  - Platform transcode (Douyin/TikTok) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content
  - 100% of sampled frames show a frontal face on a fixed camera, voice on the audio track

- Remake: Film / TV footage: the picture is cut from an existing film, series or short drama; a remake has to find the same clip in the source and cut it (rights belong to the studio, commercial use needs a licence); without the source, shoot it yourself with the same shot size, camera setup and lighting, or approximate it with AI; real material the user must supply: clip from a film / series (whole frame)

</details>

<details class="ref"><summary>#37 00:34.493–00:35.285 · live action + code / editor overlays (subtitles, styled text); brings in real material (live footage)</summary>

![shot_037](shots/shot_037.jpg)

**Visible on screen** (check against the frames)
- Picture: Full-frame talking head: Kallaway (black cap, black hoodie, dark bookshelf set with warm practicals) speaks to camera with hand gestures; word-by-word yellow caption lower third.
- Acting: excited (medium) · eyes wide, raised brows, direct look to camera, mouth animated; delivery: fast, upbeat explainer delivery
- Camera / lighting: close-up; eye level; tripod; low key (subject lit on its own, background held black); key light frame left, three-quarter front; lighting ratio about 1.5:1 (0.6 stops); soft light (wide lit-to-shadow ramp)
- Text track (subtitle/bottom): REPRESENT / REPRES
- Text track (subtitle/middle): on / YouTube
- [AI assistant review] Single on-camera person fills the frame; large kinetic captions; no b-roll.

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: live action 67%, AI-generated video 11%, AI avatar (talking head) 8% (fused_agent)
- Material: the user's real material: live footage
- Basis (tool measurements, not necessarily visible to the eye):
  - A face covers 14% of the frame and appears in 100% of sampled frames: a close-up of a person, flat colour blocks mostly come from walls / clothing, rendered-texture cues down-weighted
  - Photographic texture: noise σ=0.09, 76 colours, 38% flat blocks
  - Platform transcode (Douyin/TikTok) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: Source is live action: reshoot per the shooting plan (shot size / camera setup / lighting); run rea-video plan --mode ai to remake with AI instead; real material the user must supply: live footage (whole frame)

</details>

<details class="ref"><summary>#38 00:35.285–00:36.328 · film / TV footage + code / editor overlays (subtitles, text labels); brings in real material (clip from a film / series)</summary>

![shot_038](shots/shot_038.jpg)

**Visible on screen** (check against the frames)
- Picture: Top: kinetic "SIX YEARS" title graphic over a man in a tank top putting on helmet; bottom: Kallaway.
- Framing / light: medium close-up; centred; camera push-in; key light frame left, three-quarter front; medium-soft; neutral tone
- Text track (subtitle/bottom): REPRESENT / REPRE
- Text track (text/middle): AFS
- Text track (text/middle): Six years.
- [AI assistant review] Handheld YouTube-style workshop footage of a real build with natural noise, sparks and physical metal; sourced from the engineer's channel and press clips.

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: film / TV footage 54%, AI-generated video 17%, live action 16% (fused_agent)
- ⚠️ To confirm: film / TV footage rests on a single image reader (the tools cannot measure this class): film / TV footage is easily confused with AI dramas and self-shot footage, take another look
- Material: film / TV source (rights belong to the studio): clip from a film / series
- Basis (tool measurements, not necessarily visible to the eye):
  - Low-light shot: 34% of the frame is near-black but grainy (not a solid fill), flat blocks cover only 1% of the lit part, and there is a face: the flat blocks / small palette come from crushed shadows, not counted as rendered texture
  - Photographic texture: noise σ=0.29, 199 colours, 11% flat blocks
  - Platform transcode (Douyin/TikTok) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: Film / TV footage: the picture is cut from an existing film, series or short drama; a remake has to find the same clip in the source and cut it (rights belong to the studio, commercial use needs a licence); without the source, shoot it yourself with the same shot size, camera setup and lighting, or approximate it with AI; real material the user must supply: clip from a film / series (whole frame)

</details>

<details class="ref"><summary>#39 00:36.328–00:36.870 · film / TV footage + code / editor overlays (text labels); brings in real material (clip from a film / series)</summary>

![shot_039](shots/shot_039.jpg)

**Visible on screen** (check against the frames)
- Picture: Top: welding arc glow close on suit; bottom: Kallaway.
- Framing / light: medium close-up; centred; camera push-in; key light frame left, three-quarter front; soft light (wide lit-to-shadow ramp); cool tone
- Text track (text/bottom): REPRESENT
- Text track (text/middle): Countless videos.
- [AI assistant review] Handheld YouTube-style workshop footage of a real build with natural noise, sparks and physical metal; sourced from the engineer's channel and press clips.

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: film / TV footage 55%, AI-generated video 17%, live action 16% (fused_agent)
- ⚠️ To confirm: film / TV footage rests on a single image reader (the tools cannot measure this class): film / TV footage is easily confused with AI dramas and self-shot footage, take another look
- Material: film / TV source (rights belong to the studio): clip from a film / series
- Basis (tool measurements, not necessarily visible to the eye):
  - Low-light shot: 28% of the frame is near-black but grainy (not a solid fill), flat blocks cover only 3% of the lit part, and there is a face: the flat blocks / small palette come from crushed shadows, not counted as rendered texture
  - Photographic texture: noise σ=0.27, 296 colours, 13% flat blocks
  - Platform transcode (Douyin/TikTok) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: Film / TV footage: the picture is cut from an existing film, series or short drama; a remake has to find the same clip in the source and cut it (rights belong to the studio, commercial use needs a licence); without the source, shoot it yourself with the same shot size, camera setup and lighting, or approximate it with AI; real material the user must supply: clip from a film / series (whole frame)

</details>

<details class="ref"><summary>#40 00:36.870–00:37.287 · film / TV footage + code / editor overlays (text labels); brings in real material (clip from a film / series)</summary>

![shot_040](shots/shot_040.jpg)

**Visible on screen** (check against the frames)
- Picture: Top: bearded man with glasses at desk with laptop; bottom: Kallaway.
- Framing / light: medium close-up; right of centre; camera push-in; key light frontal (from the camera side; both sides of the subject about equally bright); soft light (almost no lit / shadow edge); neutral tone
- Text track (text/bottom): REPREENT
- Text track (text/middle): CALIFORNIA
- Text track (text/middle): Countless videos.
- [AI assistant review] Handheld YouTube-style workshop footage of a real build with natural noise, sparks and physical metal; sourced from the engineer's channel and press clips.

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: film / TV footage 54%, AI-generated video 17%, live action 16% (fused_agent)
- ⚠️ To confirm: film / TV footage rests on a single image reader (the tools cannot measure this class): film / TV footage is easily confused with AI dramas and self-shot footage, take another look
- Material: film / TV source (rights belong to the studio): clip from a film / series
- Basis (tool measurements, not necessarily visible to the eye):
  - Low-light shot: 38% of the frame is near-black but grainy (not a solid fill), flat blocks cover only 0% of the lit part, and there is a face: the flat blocks / small palette come from crushed shadows, not counted as rendered texture
  - Photographic texture: noise σ=0.28, 123 colours, 12% flat blocks
  - Platform transcode (Douyin/TikTok) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: Film / TV footage: the picture is cut from an existing film, series or short drama; a remake has to find the same clip in the source and cut it (rights belong to the studio, commercial use needs a licence); without the source, shoot it yourself with the same shot size, camera setup and lighting, or approximate it with AI; real material the user must supply: clip from a film / series (whole frame)

</details>

<details class="ref"><summary>#41 00:37.287–00:38.997 · AI-generated video + code / editor overlays (subtitles, title)</summary>

![shot_041](shots/shot_041.jpg)

**Visible on screen** (check against the frames)
- Picture: Top: "ALEX LAB" channel logo on a blueprint wall; bottom: Kallaway.
- Framing / light: medium close-up; centred; camera pull-out; key light frame left, three-quarter front; medium-soft; warm tone
- Text track (subtitle/bottom): REPRESE / REPR / ENT
- Text track (subtitle/middle): AB / ALEX LAB / mt
- Text track (subtitle/middle): S / OVAROC.SEAR / Prin ESes / RESEAR
- Text track (subtitle/middle): is called / Alex Lab,
- [AI assistant review] Channel logo graphic on blueprint backdrop.

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: AI-generated video 44%, live action 36%, AI avatar (talking head) 6% (fused_agent)
- ⚠️ To confirm: Live action / stop motion or AI, to confirm: no AIGC label; 24fps-source marks appear in AI video, stop motion and cinema-camera footage alike
- ⚠️ Disputed: Tools say AI-generated video, the image review says film / TV footage; on the AI / live-action axis the fusion follows the tools (eval-calibrated): check the frames to see whether the review's evidence is really visible
- Material: AI-generated
- Basis (tool measurements, not necessarily visible to the eye):
  - Low-light shot: 26% of the frame is near-black but grainy (not a solid fill), flat blocks cover only 6% of the lit part, and there is a face: the flat blocks / small palette come from crushed shadows, not counted as rendered texture
  - Photographic texture: noise σ=0.23, 126 colours, 16% flat blocks
  - Platform transcode (Douyin/TikTok) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: Source is AI-generated: remake it with a video model; which shots share a call and what it is fed (the source clip, keyframes or first / last frames) depend on the chosen model, see the generation units in the remake plan

</details>

<details class="ref"><summary>#42 00:38.997–00:39.540 · film / TV footage + code / editor overlays (subtitles); brings in real material (clip from a film / series)</summary>

![shot_042](shots/shot_042.jpg)

**Visible on screen** (check against the frames)
- Picture: Top: man at lathe machining a part; bottom: Kallaway.
- Framing / light: medium close-up; centred; camera pan / track; key light frame left, three-quarter front; soft light (wide lit-to-shadow ramp); neutral tone
- Text track (text/bottom): REPRESENT
- Text track (subtitle/middle): and every video / has millions
- [AI assistant review] Handheld YouTube-style workshop footage of a real build with natural noise, sparks and physical metal; sourced from the engineer's channel and press clips.

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: film / TV footage 55%, AI-generated video 17%, live action 16% (fused_agent)
- ⚠️ To confirm: film / TV footage rests on a single image reader (the tools cannot measure this class): film / TV footage is easily confused with AI dramas and self-shot footage, take another look
- Material: film / TV source (rights belong to the studio): clip from a film / series
- Basis (tool measurements, not necessarily visible to the eye):
  - Low-light shot: 34% of the frame is near-black but grainy (not a solid fill), flat blocks cover only 2% of the lit part, and there is a face: the flat blocks / small palette come from crushed shadows, not counted as rendered texture
  - Photographic texture: noise σ=0.26, 143 colours, 14% flat blocks
  - Platform transcode (Douyin/TikTok) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: Film / TV footage: the picture is cut from an existing film, series or short drama; a remake has to find the same clip in the source and cut it (rights belong to the studio, commercial use needs a licence); without the source, shoot it yourself with the same shot size, camera setup and lighting, or approximate it with AI; real material the user must supply: clip from a film / series (whole frame)

</details>

<details class="ref"><summary>#43 00:39.540–00:40.457 · 3D render + code / editor overlays (text labels)</summary>

![shot_043](shots/shot_043.jpg)

**Visible on screen** (check against the frames)
- Picture: Top: purple-chrome helmet close-up; bottom: Kallaway.
- Framing / light: medium close-up; centred; camera pull-out; key light frame left, three-quarter front; soft light (wide lit-to-shadow ramp); cool tone
- Text track (text/bottom): REPRESENT
- Text track (text/middle): of views.
- [AI assistant review] Glossy dark helmet with rim light and chains: studio render or promo render, steady geometry, smoky background.

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: 3D render 35%, film / TV footage 28%, AI-generated video 25% (fused_agent)
- Material: rendered by the creator
- Basis (tool measurements, not necessarily visible to the eye):
  - Low-light shot: 35% of the frame is near-black but grainy (not a solid fill), flat blocks cover only 11% of the lit part, and there is a face: the flat blocks / small palette come from crushed shadows, not counted as rendered texture
  - Photographic texture: noise σ=0.18, 150 colours, 23% flat blocks
  - Platform transcode (Douyin/TikTok) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: 3D render: a video model gives an approximation (see the generation units); for precise multiple angles, model in 3D and render in Blender

</details>

<details class="ref"><summary>#44 00:40.457–00:41.458 · live action + code / editor overlays (subtitles, styled text); brings in real material (live footage)</summary>

![shot_044](shots/shot_044.jpg)

**Visible on screen** (check against the frames)
- Picture: Full-frame talking head: Kallaway (black cap, black hoodie, dark bookshelf set with warm practicals) speaks to camera with hand gestures; word-by-word yellow caption lower third.
- Acting: excited (medium) · eyes wide, raised brows, direct look to camera, mouth animated; delivery: fast, upbeat explainer delivery
- Camera / lighting: close-up; eye level; tripod; low key (subject lit on its own, background held black); key light frame left, three-quarter front; lighting ratio about 1.4:1 (0.5 stops); soft light (wide lit-to-shadow ramp)
- Text track (text/bottom): REPRESENT
- Text track (subtitle/middle): Now after / six years,
- [AI assistant review] Single on-camera person fills the frame; large kinetic captions; no b-roll.

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: live action 67%, AI-generated video 11%, AI avatar (talking head) 8% (fused_agent)
- Material: the user's real material: live footage
- Basis (tool measurements, not necessarily visible to the eye):
  - A face covers 13% of the frame and appears in 100% of sampled frames: a close-up of a person, flat colour blocks mostly come from walls / clothing, rendered-texture cues down-weighted
  - Photographic texture: noise σ=0.11, 78 colours, 37% flat blocks
  - Platform transcode (Douyin/TikTok) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: Source is live action: reshoot per the shooting plan (shot size / camera setup / lighting); run rea-video plan --mode ai to remake with AI instead; real material the user must supply: live footage (whole frame)

</details>

<details class="ref"><summary>#45 00:41.458–00:42.459 · AI-generated video + code / editor overlays (subtitles)</summary>

![shot_045](shots/shot_045.jpg)

**Visible on screen** (check against the frames)
- Picture: Top: dark glossy helmet, studio render look; bottom: Kallaway.
- Framing / light: medium close-up; centred; camera pan / track; key light frame left, three-quarter front; soft light (wide lit-to-shadow ramp); cool tone
- Text track (subtitle/bottom): REPRI / RE
- Text track (subtitle/middle): the fully / finished suit
- [AI assistant review] Glossy dark helmet with rim light and chains: studio render or promo render, steady geometry, smoky background.

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: AI-generated video 46%, live action 38%, AI avatar (talking head) 6% (fused_agent)
- ⚠️ To confirm: Live action / stop motion or AI, to confirm: no AIGC label; 24fps-source marks appear in AI video, stop motion and cinema-camera footage alike
- ⚠️ Disputed: Tools say AI-generated video, the image review says 3D render; on the AI / live-action axis the fusion follows the tools (eval-calibrated): check the frames to see whether the review's evidence is really visible
- Material: AI-generated
- Basis (tool measurements, not necessarily visible to the eye):
  - Low-light shot: 54% of the frame is near-black but grainy (not a solid fill), flat blocks cover only 1% of the lit part, and there is a face: the flat blocks / small palette come from crushed shadows, not counted as rendered texture
  - Photographic texture: noise σ=0.19, 121 colours, 20% flat blocks
  - Platform transcode (Douyin/TikTok) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: Source is AI-generated: remake it with a video model; which shots share a call and what it is fed (the source clip, keyframes or first / last frames) depend on the chosen model, see the generation units in the remake plan

</details>

<details class="ref"><summary>#46 00:42.459–00:43.168 · AI-generated video + code / editor overlays (text labels, subtitles)</summary>

![shot_046](shots/shot_046.jpg)

**Visible on screen** (check against the frames)
- Picture: Top: helmet with chains and rim light; bottom: Kallaway.
- Framing / light: medium close-up; centred; camera pan / track; key light frame left, three-quarter front; soft light (wide lit-to-shadow ramp); cool tone
- Text track (text/bottom): REPRES
- Text track (subtitle/middle): is about to / debut soon.
- [AI assistant review] Glossy dark helmet with rim light and chains: studio render or promo render, steady geometry, smoky background.

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: AI-generated video 45%, live action 37%, AI avatar (talking head) 6% (fused_agent)
- ⚠️ To confirm: Live action / stop motion or AI, to confirm: no AIGC label; 24fps-source marks appear in AI video, stop motion and cinema-camera footage alike
- ⚠️ Disputed: Tools say AI-generated video, the image review says 3D render; on the AI / live-action axis the fusion follows the tools (eval-calibrated): check the frames to see whether the review's evidence is really visible
- Material: AI-generated
- Basis (tool measurements, not necessarily visible to the eye):
  - Low-light shot: 45% of the frame is near-black but grainy (not a solid fill), flat blocks cover only 3% of the lit part, and there is a face: the flat blocks / small palette come from crushed shadows, not counted as rendered texture
  - Photographic texture: noise σ=0.24, 161 colours, 17% flat blocks
  - Platform transcode (Douyin/TikTok) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: Source is AI-generated: remake it with a video model; which shots share a call and what it is fed (the source clip, keyframes or first / last frames) depend on the chosen model, see the generation units in the remake plan

</details>

<details class="ref"><summary>#47 00:43.168–00:43.877 · 3D render + code / editor overlays (text labels)</summary>

![shot_047](shots/shot_047.jpg)

**Visible on screen** (check against the frames)
- Picture: Top: finished suit hanging on chains, dark smoke; bottom: Kallaway.
- Framing / light: medium close-up; centred; key light frame left, three-quarter front; soft light (wide lit-to-shadow ramp); cool tone
- Text track (text/bottom): "RESENT
- Text track (text/middle): debut soon.
- [AI assistant review] Glossy dark helmet with rim light and chains: studio render or promo render, steady geometry, smoky background.

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: 3D render 39%, film / TV footage 25%, AI-generated video 23% (fused_agent)
- Material: rendered by the creator
- Basis (tool measurements, not necessarily visible to the eye):
  - Low-light shot: 33% of the frame is near-black but grainy (not a solid fill), flat blocks cover only 15% of the lit part, and there is a face: the flat blocks / small palette come from crushed shadows, not counted as rendered texture
  - Photographic texture: noise σ=0.16, 97 colours, 22% flat blocks
  - Platform transcode (Douyin/TikTok) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content
  - 100% of sampled frames show a frontal face on a fixed camera, voice on the audio track

- Remake: 3D render: a video model gives an approximation (see the generation units); for precise multiple angles, model in 3D and render in Blender

</details>

<details class="ref"><summary>#48 00:43.877–00:44.670 · live action + code / editor overlays (text labels, styled text); brings in real material (live footage)</summary>

![shot_048](shots/shot_048.jpg)

**Visible on screen** (check against the frames)
- Picture: Full-frame talking head: Kallaway (black cap, black hoodie, dark bookshelf set with warm practicals) speaks to camera with hand gestures; word-by-word yellow caption lower third.
- Acting: excited (medium) · eyes wide, raised brows, direct look to camera, mouth animated; delivery: fast, upbeat explainer delivery
- Camera / lighting: close-up; eye level; tripod; low key (subject lit on its own, background held black); key light frame left, three-quarter front; lighting ratio about 1.7:1 (0.7 stops); soft light (wide lit-to-shadow ramp)
- Text track (text/bottom): REPRESENT
- Text track (text/middle): And he really
- Text track (text/middle): in a cave
- [AI assistant review] Single on-camera person fills the frame; large kinetic captions; no b-roll.

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: live action 67%, AI-generated video 11%, AI avatar (talking head) 8% (fused_agent)
- Material: the user's real material: live footage
- Basis (tool measurements, not necessarily visible to the eye):
  - A face covers 14% of the frame and appears in 100% of sampled frames: a close-up of a person, flat colour blocks mostly come from walls / clothing, rendered-texture cues down-weighted
  - Photographic texture: noise σ=0.09, 80 colours, 40% flat blocks
  - Platform transcode (Douyin/TikTok) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: Source is live action: reshoot per the shooting plan (shot size / camera setup / lighting); run rea-video plan --mode ai to remake with AI instead; real material the user must supply: live footage (whole frame)

</details>

<details class="ref"><summary>#49 00:44.670–00:45.420 · film / TV footage + code / editor overlays (text labels, static graphics); brings in real material (clip from a film / series)</summary>

![shot_049](shots/shot_049.jpg)

**Visible on screen** (check against the frames)
- Picture: Top: man in tank top lifting helmet; bottom: Robert Downey Jr. as Tony Stark in the Iron Man film (red/gold armour); bottom half film clip.
- Framing / light: medium close-up; centred; camera push-in; key light frame left, three-quarter front; medium-soft; neutral tone
- Text track (text/middle): in a cave
- [AI assistant review] Gold/red armour and a recognisable actor: film clip from Iron Man (2008).

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: film / TV footage 71%, 3D render 13%, AI-generated video 5% (fused_agent)
- ⚠️ To confirm: film / TV footage rests on a single image reader (the tools cannot measure this class): film / TV footage is easily confused with AI dramas and self-shot footage, take another look
- Material: film / TV source (rights belong to the studio): clip from a film / series
- Basis (tool measurements, not necessarily visible to the eye):
  - Low-light shot: 39% of the frame is near-black but grainy (not a solid fill), flat blocks cover only 2% of the lit part, and there is a face: the flat blocks / small palette come from crushed shadows, not counted as rendered texture
  - Photographic texture: noise σ=0.28, 181 colours, 10% flat blocks
  - Platform transcode (Douyin/TikTok) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: Film / TV footage: the picture is cut from an existing film, series or short drama; a remake has to find the same clip in the source and cut it (rights belong to the studio, commercial use needs a licence); without the source, shoot it yourself with the same shot size, camera setup and lighting, or approximate it with AI; real material the user must supply: clip from a film / series (whole frame)

</details>

<details class="ref"><summary>#50 00:45.420–00:46.547 · film / TV footage + code / editor overlays (subtitles); brings in real material (clip from a film / series)</summary>

![shot_050](shots/shot_050.jpg)

**Visible on screen** (check against the frames)
- Picture: Top: Iron Man helmet closing with glowing eyes (film clip, gold); bottom: Kallaway.
- Framing / light: medium shot; centred; camera push-in; key light frame left (side light); medium-soft; neutral tone
- Text track (subtitle/middle): witha / box of scraps
- [AI assistant review] Gold/red armour and a recognisable actor: film clip from Iron Man (2008).

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: film / TV footage 70%, 3D render 15%, AI-generated video 5% (fused_agent)
- ⚠️ To confirm: film / TV footage rests on a single image reader (the tools cannot measure this class): film / TV footage is easily confused with AI dramas and self-shot footage, take another look
- Material: film / TV source (rights belong to the studio): clip from a film / series
- Basis (tool measurements, not necessarily visible to the eye):
  - Photographic texture: noise σ=0.25, 173 colours, 11% flat blocks
  - Platform transcode (Douyin/TikTok) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: Film / TV footage: the picture is cut from an existing film, series or short drama; a remake has to find the same clip in the source and cut it (rights belong to the studio, commercial use needs a licence); without the source, shoot it yourself with the same shot size, camera setup and lighting, or approximate it with AI; real material the user must supply: clip from a film / series (whole frame)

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
