# How this video was made: 7676104609177423134.mp4

**In one line**: A 84 s news explainer on Elon Musk's Terafab chip factory: split-screen b-roll over Kallaway on camera, scale numbers first, a "master plan" mechanism second, a hard opinion stop.
**How it was made**: Mixed production: 3D render 48% + live action 22% + film / TV footage 21% + code / template render 6% + still image + pan/zoom 3%

- 1:23 · vertical 9:16 · 65 shots, 1.3s each on average
- Confidence 65%, based on: tool measurements + AI assistant reviewed 65 shots
- ⚠️ 36 points are uncertain, see “Open questions”

![storyboard](storyboard.jpg)

# Part one · Breakdown: how this video is built

## What makes it work

- **The hook**: 0-4 s: Musk on stage, then Terafab renders under a persistent "THE TERAFAB IS INSANE" title (orange TERAFAB) while Kallaway says "Elon is now creating the biggest building in human history, the Terafa
- 0-4 s: superlative claim plus a named person plus a title card that names the object; topic clear by 2.5 s.
- 8-18 s: size made visual with a Manhattan map overlay (3x Central Park) and "1700 football fields long" text, the audience's own reference points.
- 17.7-21.7 s: "but the wildest part ... isn't even the size" re-hooks and promises the master plan, held until 66.8-82.7 s.
- 28-39 s: "only 2% of what he needs" shown with Tesla, SpaceX, Grok, Optimus b-roll, a number that makes the project feel necessary rather than showy.

## Production pipeline at a glance

| Stage | What this video uses | Remake approach |
|---|---|---|
| **Base picture** | 3D render 33 shots (48%), live action 13 shots (22%), film / TV footage 15 shots (21%), code / template render 2 shots (6%), still image + pan/zoom 2 shots (3%); includes real material in 28 shots (42%) | filmed in 1 scene; AI in 15 generations; screen recording / motion graphics in code; a single image held or moved; cut from the source film |
| **Packaging** | 4 subtitle lines (middle/top, up to 1 rows): blue text, black outline, keywords highlighted in grey, line height 2.0%; entrance: hard in×2; styled text ×8 (large size, tilted, yellow fill, brown fill, pop-in entrance): "I:", "35", "KITH", "KITH", "FA", "KITH" …; text label ×171 (4 of them follow an object): "HEIN", "Elon is", "THE", "now creating", "the biggest", "THE IS" …; SFX hits on: text label in ×4, styled text in ×1; 1 persistent layers (unchanged across cuts: lay each on once for its span, not per shot): text label "KITHE" 21.5–68.1s (5 spans) | export `packaging/subtitles.srt` for timeline alignment |
| **Sound** | voice（TTS voice-over）, 6 distinct effects (7 hits) | voice: TTS voice-over; effects: add from a library at the listed times |

## Content and structure

**Narrative line**

Keep this line in a remake: same order, same job at each step, with the point refilled from your own cases, numbers and material, so it is more than a change of subject.

| Time | Shots | Job | What it says |
|---|---|---|---|
| 0.0–5.3s | #1–#7 | grab attention | Opens on a superlative about a person-driven mega-project ("biggest building in human history") with the object on screen |
| 5.3–8.3s | #8–#13 | add information | Promises the scale will surprise the viewer ("just how insane this project actually is") |
| 8.3–17.7s | #14, #15 | show evidence | Makes the size concrete by overlaying the footprint on a map people know (Manhattan, 3x Central Park) |
| 17.7–22.9s | #16–#19 | turn | Re-hooks: the size is not the wildest part, the master plan is |
| 22.9–29.1s | #20–#23 | set the scene | Origin of the plan: Elon tried to buy chips from every major chip maker |
| 29.1–39.6s | #24–#32 | show evidence | The supply gap as a number: all chip supply is 2% of his need across Tesla, SpaceX, Grok, Optimus |
| 39.6–48.0s | #33–#37 | add information | Mechanism: Terafab is a survival move, not a play to disrupt chip makers |
| 48.0–57.5s | #38–#44 | deliver the conclusion | Implication: his own chip factory is the ultimate competitive advantage |
| 57.5–67.3s | #45–#54 | show evidence | Capacity number: 200 billion AI chips a year, mostly sent to space |
| 67.3–84.0s | #55–#65 | deliver the conclusion | Master plan summary: biggest building, 50x chip supply, floating data centres |

**Script** (local speech recognition, unchecked; trust on-screen subtitles for names and homophones)

<details class="ref"><summary>all 14 lines</summary>

| Time | Who | Line | Delivery |
|---|---|---|---|
| 0.0–4.0s | narration | Eon is now creating the biggest building in human history, the Terraab, | measured: rate normal (3.0 words/s), wide pitch movement |
| 4.0–13.2s | narration | and I don't think people realize just how insane this project actually is This is a map of Manhattan The Terraabab will be three times bigger than Central Park. | measured: rate normal (3.2 words/s), wide pitch movement |
| 13.3–17.0s | narration | 1700 football fields long in one single Texas building insane, | measured: rate normal (2.7 words/s), wide pitch movement |
| 17.0–29.1s | narration | but the wildest part of this project isn't even the size of the building it's the master plan for why Elon had to build it in the first place so Elon went to all the major chip companies and asked to  | measured: rate fast (3.5 words/s), wide pitch movement |
| 29.2–33.5s | narration | Everything they had and even if they would have let him, which they didn't, | fast, upbeat, emphatic on numbers; measured: rate normal (3.3 words/s), wide pitch movement |
| 33.5–39.3s | narration | the total chip supply today is only 2% of what he needs internally for Tesla, SpaceX, Gock and Opimus, | measured: rate normal (3.3 words/s), wide pitch movement |
| 39.3–42.9s | narration | so that Ter5 isn't really a play to disrupt the chip companies, | measured: rate normal (3.3 words/s), wide pitch movement |
| 42.9–48.0s | narration | it's simply the only way for him to make enough chips to keep his current projects alive. | measured: rate fast (3.4 words/s), wide pitch movement |
| 48.1–50.4s | narration | What this means is that when it's finished, | fast, upbeat, emphatic on numbers; measured: rate fast (3.4 words/s), wide pitch movement |
| 50.4–55.9s | narration | Elon will own the world's biggest factory that produces computer chips for all of his own companies, | measured: rate normal (3.1 words/s), wide pitch movement |
| 55.9–56.8s | narration | and if it works, | fast, upbeat, emphatic on numbers; measured: rate fast (4.6 words/s), wide pitch movement, higher than this speaker's other lines |
| 56.8–70.7s | narration | that will be the ultimate competitive advantage at full capacity this one building will be able to produce 200 billion AI chips per year and most of those will be sent directly to space to build orbit | measured: rate fast (3.4 words/s), wide pitch movement |
| 70.7–82.7s | narration | Build the biggest building ever created on Earth to produce 50 times the existing chip supply to send billions of AI chips into space to create floating data centers that power AI for the world. | measured: rate normal (2.9 words/s), wide pitch movement |
| 82.7–84.0s | narration | Never bet against Ellon. | fast, upbeat, emphatic on numbers; measured: rate normal (3.2 words/s), wide pitch movement, lower than this speaker's other lines |

</details>

## Shot list

| # | Frame | Time | What it says | Picture | Camera | Made with |
|---|---|---|---|---|---|---|
| 1 | ![#1](shots/shot_001_first.jpg) | 0:00.0 · 0.5s | grab attention: Opens on a superlative about a person-driven… | Full-frame b-roll with no host on screen: Elon Musk on stage… | smooth move | film / TV footage |
| 2 | ![#2](shots/shot_002_first.jpg) | 0:00.5 · 0.6s | grab attention: Opens on a superlative about a person-driven… | Split screen. Top half: White 3D slabs (Terafab building mod… | smooth move | 3D render |
| 3 | ![#3](shots/shot_003_first.jpg) | 0:01.1 · 0.7s | grab attention: Opens on a superlative about a person-driven… | Split screen. Top half: Aerial render of the Terafab campus:… | smooth move | 3D render |
| 4 | ![#4](shots/shot_004_first.jpg) | 0:01.8 · 0.7s | grab attention: Opens on a superlative about a person-driven… | Split screen. Top half: Dark cloudy render of a long space-s… | static | 3D render |
| 5 | ![#5](shots/shot_005_first.jpg) | 0:02.5 · 1.0s | grab attention: Opens on a superlative about a person-driven… | Full-frame talking head: Kallaway in a black cap and black K… | handheld shake | live action |
| 6 | ![#6](shots/shot_006_first.jpg) | 0:03.5 · 0.8s | grab attention: Opens on a superlative about a person-driven… | Full-frame b-roll: Low driving shot along a road to a glowin… | smooth move | 3D render |
| 7 | ![#7](shots/shot_007_first.jpg) | 0:04.3 · 1.0s | grab attention: Opens on a superlative about a person-driven… | Full-frame talking head: Kallaway in a black cap and black K… | smooth move | live action |
| 8 | ![#8](shots/shot_008_first.jpg) | 0:05.3 · 0.3s | add information: Promises the scale will surprise the viewer… | Full-frame b-roll: Planet limb and a gantry in black space (… | smooth move | 3D render |
| 9 | ![#9](shots/shot_009_first.jpg) | 0:05.6 · 0.4s | add information: Promises the scale will surprise the viewer… | Full-frame b-roll: Grey lunar surface with a long rail struc… | whole-frame zoom / pan | still image + pan/zoom |
| 10 | ![#10](shots/shot_010_first.jpg) | 0:06.0 · 0.3s | add information: Promises the scale will surprise the viewer… | Full-frame b-roll: Angular white structure on the moon horiz… | static | 3D render |
| 11 | ![#11](shots/shot_011_first.jpg) | 0:06.3 · 0.4s | add information: Promises the scale will surprise the viewer… | Full-frame b-roll: Red and black abstract machine detail, mo… | smooth move | 3D render |
| 12 | ![#12](shots/shot_012_first.jpg) | 0:06.7 · 0.7s | add information: Promises the scale will surprise the viewer… | Full-frame b-roll: Close render of a chip package on black, … | smooth move | 3D render |
| 13 | ![#13](shots/shot_013_first.jpg) | 0:07.4 · 0.9s | add information: Promises the scale will surprise the viewer… | Full-frame b-roll: Moon over star-field particles, caption "… | smooth move | 3D render |
| 14 | ![#14](shots/shot_014_first.jpg) | 0:08.3 · 5.0s | show evidence: Makes the size concrete by overlaying the foo… | Split screen. Top half: Dark Manhattan map with a red Terafa… | smooth move | code / template render |
| 15 | ![#15](shots/shot_015_first.jpg) | 0:13.3 · 4.5s | show evidence: Makes the size concrete by overlaying the foo… | Full-frame b-roll: Long glossy fab corridor in perspective w… | handheld shake | 3D render |
| 16 | ![#16](shots/shot_016_first.jpg) | 0:17.7 · 0.7s | turn: Re-hooks: the size is not the wildest part, the master… | Full-frame talking head: Kallaway in a black cap and black K… | handheld shake | live action |
| 17 | ![#17](shots/shot_017_first.jpg) | 0:18.4 · 1.5s | turn: Re-hooks: the size is not the wildest part, the master… | Split screen. Top half: Terafab render from road level at du… | smooth move | 3D render |
| 18 | ![#18](shots/shot_018_first.jpg) | 0:19.9 · 1.8s | turn: Re-hooks: the size is not the wildest part, the master… | Split screen. Top half: Aerial Terafab campus render. Bottom… | smooth move | 3D render |
| 19 | ![#19](shots/shot_019_first.jpg) | 0:21.7 · 1.2s | turn: Re-hooks: the size is not the wildest part, the master… | Split screen. Top half: Chrome 3D letters "MASTER" (title ca… | smooth move | 3D render |
| 20 | ![#20](shots/shot_020_first.jpg) | 0:22.9 · 0.7s | set the scene: Origin of the plan: Elon tried to buy chips f… | Split screen. Top half: Black glossy plate, abstract chip. B… | smooth move | 3D render |
| 21 | ![#21](shots/shot_021_first.jpg) | 0:23.6 · 2.2s | set the scene: Origin of the plan: Elon tried to buy chips f… | Split screen. Top half: Wireframe-lit aerial of the Terafab … | smooth move | 3D render |
| 22 | ![#22](shots/shot_022_first.jpg) | 0:25.8 · 2.2s | set the scene: Origin of the plan: Elon tried to buy chips f… | Full-frame talking head: Kallaway in a black cap and black K… | smooth move | live action |
| 23 | ![#23](shots/shot_023_first.jpg) | 0:28.0 · 1.1s | set the scene: Origin of the plan: Elon tried to buy chips f… | Split screen. Top half: AMD chip package close-up product sh… | smooth move | film / TV footage |
| 24 | ![#24](shots/shot_024_first.jpg) | 0:29.1 · 1.0s | show evidence: The supply gap as a number: all chip supply i… | Split screen. Top half: Nvidia CEO Jensen Huang gesturing on… | smooth move | film / TV footage |
| 25 | ![#25](shots/shot_025_first.jpg) | 0:30.0 · 2.1s | show evidence: The supply gap as a number: all chip supply i… | Full-frame talking head: Kallaway in a black cap and black K… | handheld shake | live action |
| 26 | ![#26](shots/shot_026_first.jpg) | 0:32.2 · 1.5s | show evidence: The supply gap as a number: all chip supply i… | Split screen. Top half: Stock footage of chip-fab tooling an… | static (subject moves) | film / TV footage |
| 27 | ![#27](shots/shot_027_first.jpg) | 0:33.7 · 1.4s | show evidence: The supply gap as a number: all chip supply i… | Split screen. Top half: Rows of AMD chips, product render/st… | smooth move | film / TV footage |
| 28 | ![#28](shots/shot_028_first.jpg) | 0:35.0 · 1.8s | show evidence: The supply gap as a number: all chip supply i… | Split screen. Top half: Elon Musk speaking into a microphone… | smooth move | film / TV footage |
| 29 | ![#29](shots/shot_029_first.jpg) | 0:36.8 · 0.8s | show evidence: The supply gap as a number: all chip supply i… | Full-frame b-roll with no host on screen: Red Tesla driving … | smooth move | film / TV footage |
| 30 | ![#30](shots/shot_030_first.jpg) | 0:37.7 · 0.8s | show evidence: The supply gap as a number: all chip supply i… | Full-frame b-roll with no host on screen: Astronaut in a Spa… | smooth move | 3D render |
| 31 | ![#31](shots/shot_031_first.jpg) | 0:38.4 · 0.4s | show evidence: The supply gap as a number: all chip supply i… | Full-frame b-roll with no host on screen: White card with a … | smooth move | code / template render |
| 32 | ![#32](shots/shot_032_first.jpg) | 0:38.8 · 0.8s | show evidence: The supply gap as a number: all chip supply i… | Full-frame b-roll with no host on screen: Tesla Optimus huma… | smooth move | 3D render |
| 33 | ![#33](shots/shot_033_first.jpg) | 0:39.6 · 1.4s | add information: Mechanism: Terafab is a survival move, not … | Full-frame talking head: Kallaway in a black cap and black K… | smooth move | live action |
| 34 | ![#34](shots/shot_034_first.jpg) | 0:41.0 · 2.0s | add information: Mechanism: Terafab is a survival move, not … | Split screen. Top half: TERAFAB launch event stage with a cr… | smooth move | film / TV footage |
| 35 | ![#35](shots/shot_035_first.jpg) | 0:43.0 · 0.8s | add information: Mechanism: Terafab is a survival move, not … | Full-frame talking head: Kallaway in a black cap and black K… | smooth move | live action |
| 36 | ![#36](shots/shot_036_first.jpg) | 0:43.8 · 2.1s | add information: Mechanism: Terafab is a survival move, not … | Split screen. Top half: Macro of lithography tooling in warm… | static (subject moves) | film / TV footage |
| 37 | ![#37](shots/shot_037_first.jpg) | 0:45.9 · 2.1s | add information: Mechanism: Terafab is a survival move, not … | Split screen. Top half: Dark scene with a faint Tesla wordma… | smooth move | 3D render |
| 38 | ![#38](shots/shot_038_first.jpg) | 0:48.0 · 1.5s | deliver the conclusion: Implication: his own chip factory is… | Full-frame talking head: Kallaway in a black cap and black K… | smooth move | live action |
| 39 | ![#39](shots/shot_039_first.jpg) | 0:49.6 · 2.5s | deliver the conclusion: Implication: his own chip factory is… | Split screen. Top half: Aerial Terafab campus render. Bottom… | smooth move | 3D render |
| 40 | ![#40](shots/shot_040_first.jpg) | 0:52.1 · 1.5s | deliver the conclusion: Implication: his own chip factory is… | Split screen. Top half: Macro of a chip package on a board. … | smooth move | film / TV footage |
| 41 | ![#41](shots/shot_041_first.jpg) | 0:53.6 · 0.7s | deliver the conclusion: Implication: his own chip factory is… | Split screen. Top half: Dark car at golden hour with gull-wi… | smooth move | film / TV footage |
| 42 | ![#42](shots/shot_042_first.jpg) | 0:54.3 · 0.7s | deliver the conclusion: Implication: his own chip factory is… | Split screen. Top half: Rocket launch exhaust glowing orange… | smooth move | film / TV footage |
| 43 | ![#43](shots/shot_043_first.jpg) | 0:55.0 · 0.7s | deliver the conclusion: Implication: his own chip factory is… | Split screen. Top half: Black humanoid robot hand render. Bo… | smooth move | 3D render |
| 44 | ![#44](shots/shot_044_first.jpg) | 0:55.7 · 1.8s | deliver the conclusion: Implication: his own chip factory is… | Full-frame talking head: Kallaway in a black cap and black K… | handheld shake | live action |
| 45 | ![#45](shots/shot_045_first.jpg) | 0:57.5 · 0.6s | show evidence: Capacity number: 200 billion AI chips a year,… | Split screen. Top half: Road to the TERAFAB sign, render. Bo… | smooth move | 3D render |
| 46 | ![#46](shots/shot_046_first.jpg) | 0:58.1 · 1.1s | show evidence: Capacity number: 200 billion AI chips a year,… | Split screen. Top half: Terafab at night with city lights, r… | smooth move | 3D render |
| 47 | ![#47](shots/shot_047_first.jpg) | 0:59.1 · 0.8s | show evidence: Capacity number: 200 billion AI chips a year,… | Full-frame talking head: Kallaway in a black cap and black K… | smooth move | live action |
| 48 | ![#48](shots/shot_048_first.jpg) | 0:60.0 · 1.9s | show evidence: Capacity number: 200 billion AI chips a year,… | Split screen. Top half: Wide schematic aerial of the Terafab… | smooth move | 3D render |
| 49 | ![#49](shots/shot_049_first.jpg) | 1:01.9 · 1.3s | show evidence: Capacity number: 200 billion AI chips a year,… | Split screen. Top half: Macro of a green circuit board, text… | smooth move | film / TV footage |
| 50 | ![#50](shots/shot_050_first.jpg) | 1:03.2 · 0.4s | show evidence: Capacity number: 200 billion AI chips a year,… | Split screen. Top half: Macro of a circuit board with big te… | smooth move | film / TV footage |
| 51 | ![#51](shots/shot_051_first.jpg) | 1:03.6 · 0.8s | show evidence: Capacity number: 200 billion AI chips a year,… | Split screen. Top half: Same circuit-board macro with "200 b… | smooth move | film / TV footage |
| 52 | ![#52](shots/shot_052_first.jpg) | 1:04.4 · 1.1s | show evidence: Capacity number: 200 billion AI chips a year,… | Full-frame talking head: Kallaway in a black cap and black K… | smooth move | live action |
| 53 | ![#53](shots/shot_053_first.jpg) | 1:05.5 · 1.3s | show evidence: Capacity number: 200 billion AI chips a year,… | Split screen. Top half: Glossy black server tray opening, re… | smooth move | 3D render |
| 54 | ![#54](shots/shot_054_first.jpg) | 1:06.8 · 0.5s | show evidence: Capacity number: 200 billion AI chips a year,… | Split screen. Top half: Stacked white server modules, render… | smooth move | 3D render |
| 55 | ![#55](shots/shot_055_first.jpg) | 1:07.3 · 1.0s | deliver the conclusion: Master plan summary: biggest buildin… | Split screen. Top half: Dark abstract orbital-data logo mark… | smooth move | 3D render |
| 56 | ![#56](shots/shot_056_first.jpg) | 1:08.3 · 2.3s | deliver the conclusion: Master plan summary: biggest buildin… | Full-frame talking head: Kallaway in a black cap and black K… | smooth move | live action |
| 57 | ![#57](shots/shot_057_first.jpg) | 1:10.6 · 2.5s | deliver the conclusion: Master plan summary: biggest buildin… | Full-frame b-roll with no host on screen: Dark aerial schema… | whole-frame zoom / pan | still image + pan/zoom |
| 58 | ![#58](shots/shot_058_first.jpg) | 1:13.1 · 3.3s | deliver the conclusion: Master plan summary: biggest buildin… | Full-frame b-roll with no host on screen: Gold-cream chip fl… | smooth move | 3D render |
| 59 | ![#59](shots/shot_059_first.jpg) | 1:16.4 · 0.5s | deliver the conclusion: Master plan summary: biggest buildin… | Full-frame b-roll with no host on screen: Dense rows of serv… | smooth move | 3D render |
| 60 | ![#60](shots/shot_060_first.jpg) | 1:17.0 · 0.8s | deliver the conclusion: Master plan summary: biggest buildin… | Full-frame b-roll with no host on screen: Dark stacked serve… | whole-frame zoom / pan | 3D render |
| 61 | ![#61](shots/shot_061_first.jpg) | 1:17.8 · 1.6s | deliver the conclusion: Master plan summary: biggest buildin… | Full-frame b-roll with no host on screen: Rack equipment clo… | smooth move | 3D render |
| 62 | ![#62](shots/shot_062_first.jpg) | 1:19.4 · 1.6s | deliver the conclusion: Master plan summary: biggest buildin… | Full-frame b-roll with no host on screen: White floating sla… | smooth move | 3D render |
| 63 | ![#63](shots/shot_063_first.jpg) | 1:21.0 · 0.7s | deliver the conclusion: Master plan summary: biggest buildin… | Full-frame b-roll with no host on screen: Server modules in … | smooth move | 3D render |
| 64 | ![#64](shots/shot_064_first.jpg) | 1:21.7 · 1.0s | deliver the conclusion: Master plan summary: biggest buildin… | Full-frame b-roll with no host on screen: A single satellite… | smooth move | 3D render |
| 65 | ![#65](shots/shot_065_first.jpg) | 1:22.7 · 1.3s | deliver the conclusion: Master plan summary: biggest buildin… | Full-frame talking head: Kallaway in a black cap and black K… | smooth move | live action |

## Cast, scenes and props

- **Visual style**: Live-action creator cam in a dark room (warm lamps, cyan accent) mixed with near-black b-roll: Terafab concept renders, press footage of Musk and Jensen Huang, chip and server product shots; white san

| Id | Name | Kind | Look | Role | Voice | Shots |
|---|---|---|---|---|---|---|
| A | Kane Kallaway | person | dark baseball cap, black Kith tee, short dark stubble, expressive hands | host | fast, enthusiastic male voice (the tool guessed TTS; it is his own voice) | #2–#28, #33–#56, #65 |
| B | Elon Musk | person | dark clothes, microphone, event stage | subject | — | #1, #28 |
| C | Jensen Huang | person | black jacket, on stage | proof (chip supply) | — | #24 |

- Character consistency: Kane Kallaway, Elon Musk appear across multiple shots; lock an anchor image first and feed it as reference in later shots

**Scenes**

| Scene | Where | When | Set / light | Shots |
|---|---|---|---|---|
| S1 | home studio | night | dark, lamps, cyan strip | #5, #7, #16, #22, #25, #33, #35, #38, #44, #47, #52, #56, #65 |
| S2 | Terafab concept space | dusk and black void | renders | #2–#4, #6, #17, #18, #21, #39, #45, #46, #48 |

**Props / products / logos**

- Kith tee (shots #5): brand on chest
- Manhattan map overlay (shots #14): Terafab footprint box

## Camera and lighting

- Framing: shot size close-up 100%; camera angle eye level; subject is a face (shot size from face height)
- Camera: moving camera (gimbal / handheld pan) 69%, handheld 31%; typical move push-in
- Lighting: dark room, soft key with warm and cyan practicals (image reading; pixel measurements in the fold below)
- Grade: vivid, high saturation; high saturation, normal contrast, normal blacks, overall neutral
- Format: talking head (face as subject 100%, objects / hands as subject 0%, handheld 100%); image readers: 9:16 news explainer, host plus b-roll

<details class="ref"><summary>Per-item measurements and image readings (22)</summary>

| Aspect | Item | Verdict | Sources |
|---|---|---|---|
| Framing | shot size | close-up | measured; agent review: close-up (head and shoulders, tightly cropped) |
| Framing | camera angle | eye level | agent review |
| Framing | composition | subject centred, vertical 9:16, wall lamp left | agent review |
| Camera | camera support | tripod or fixed | measured: mixed: moving camera (gimbal / handheld pan) 69%, handheld 31%; agent review |
| Camera | lens | phone or camera main lens, shallow depth of field | agent review |
| Camera | speed | normal | agent review |
| Camera | set-ups / locations | Single fixed creator cam, tight crop; b-roll layer on top in split shots | agent review |
| Camera | likely gear | mirrorless or phone on tripod | agent review |
| Lighting | location | indoor, night, home studio | agent review |
| Lighting | key light | front-left soft key | agent review |
| Lighting | soft / hard | soft light (wide lit-to-shadow ramp) | measured; agent review: soft |
| Lighting | fill | low, shadows deep | agent review |
| Lighting | rim / backlight | warm practical lamps and cyan accent behind | agent review |
| Lighting | catchlight | small soft catchlights | agent review |
| Lighting | practicals | wall lamps, cyan strip light | agent review |
| Lighting | colour temperature | warm (about 3000–4000K) | measured; agent review: mixed warm and cyan |
| Lighting | lighting set-up | soft key plus coloured practicals in a dark room | agent review |
| Lighting | overall lighting | dark room, soft key with warm and cyan practicals | agent review |
| Grade | colour grade | vivid, high saturation | measured; agent review: dark, teal and warm accents, lifted blacks |
| Grade | overall grade | dark, teal-warm accents; b-roll mostly black/white with blue | agent review |
| Editing | editing style | Hard cuts every ~1 s, three layouts (split, full host, full b-roll with PIP), one- or two-word caption per beat, 7 SFX over 84 s | agent review |
| Format | video format | 9:16 news explainer, host plus b-roll | measured: talking head; agent review |

- Note: lighting ratio, soft / hard, colour temperature and shot size are measured on the subject's pixels (the face when there is one, otherwise the in-focus region, which is an estimate); platform transcodes crush the shadows, so hardness and fill read conservative; camera angle, light source, catchlight and rim light follow the image readers. Where measurement and readers disagree, both are listed.

</details>

## Packaging layer (subtitles / styled text / stickers / sound-effect hits)

- 4 subtitle lines (middle/top, up to 1 rows): blue text, black outline, keywords highlighted in grey, line height 2.0%; entrance: hard in×2
- styled text ×8 (large size, tilted, yellow fill, brown fill, pop-in entrance): "I:", "35", "KITH", "KITH", "FA", "KITH" …
- text label ×171 (4 of them follow an object): "HEIN", "Elon is", "THE", "now creating", "the biggest", "THE IS" …
- SFX hits on: text label in ×4, styled text in ×1
- 1 persistent layers (unchanged across cuts: lay each on once for its span, not per shot): text label "KITHE" 21.5–68.1s (5 spans)

<details class="ref"><summary>text timeline (120 rows)</summary>

| Time | Kind | Text | Style | In / out | SFX |
|---|---|---|---|---|---|
| 0.00–0.10s | text label | HEIN | white text, blue outline, keywords highlighted in orange, line height 9.5% (about 183px) | hard out | — |
| 0.00–0.50s | text label | Elon is | white text, line height 2.9% (about 55px) | hard out | — |
| 0.50–1.10s | text label · follows an object | THE | white text, black outline, blue box, line height 8.0% (about 154px) | hard in | — |
| 0.50–0.60s | text label | now creating | white text, line height 3.1% (about 60px) | hard in | — |
| 1.00–1.90s | text label | the biggest | white text, line height 2.8% (about 54px) | pop / hard out | — |
| 1.10–2.10s | text label | THE ⏎ IS | white text, bold, line height 5.4% (about 103px) | hard in / fade out | — |
| 1.40–2.50s | text label | KITHE | yellow text, line height 1.6% (about 31px) | type-on / hard out | ding |
| 1.50–1.60s | text label | IS | black text, line height 4.1% (about 79px) | hard in / hard out | — |
| 1.90–2.50s | text label | building | white text, line height 3.3% (about 63px) | hard in / hard out | — |
| 2.50–2.60s | text label | human | white text, grey outline, line height 8.5% (about 164px) | hard in / hard out | — |
| 2.50–2.60s | text label | KITH | yellow text, line height 3.8% (about 72px) | hard in / hard out | — |
| 2.70–3.10s | text label | history | white text, grey outline, line height 10.5% (about 203px) | hard in / hard out | — |
| 3.00–3.10s | text label | KITH | black text, yellow outline, line height 2.7% (about 52px) | hard in / hard out | — |
| 3.50–4.10s | text label | TERAFAB | blue text, blue outline, black box, keywords highlighted in grey, line height 8.8% (about 169px) | hard in / fade out | — |
| 4.50–4.70s | text label | think | white text, grey outline, line height 8.8% (about 168px) | hard in / fade out | — |
| 5.00–5.30s | text label | realize | white text, grey outline, line height 8.3% (about 159px) | hard in / hard out | — |
| 5.50–6.10s | text label |  just how insane | white text, line height 3.0% (about 57px) | fade in / shrink out | — |
| 6.50–7.40s | text label | this project | white text, grey outline, grey box, keywords highlighted in grey, line height 3.3% (about 63px) | hard out | — |
| 7.40–8.30s | text label | actually is | white text, line height 3.1% (about 59px) | hard in / hard out | — |
| 8.90–9.80s | subtitle | INWOOD | blue text, black outline, line height 1.5% (about 28px) | hard in / fade out | — |
| 8.90–10.00s | subtitle | CHELSEA EAST RIVER | blue text, black outline, line height 3.1% (about 59px) | hard in / hard out | — |
| 10.00–10.70s | subtitle | HARLEM | black text, keywords highlighted in grey, line height 1.9% (about 37px) | fade out | — |
| 10.00–10.60s | subtitle | MIDTOWN | black text, line height 2.0% (about 39px) | hard out | — |
| 14.00–14.10s | styled text | I: | grey text, grey outline, line height 5.6% (about 108px) | hard in / hard out | whoosh |
| 14.00–14.10s | text label | I | grey text, grey outline, line height 3.4% (about 66px) | hard in / hard out | — |
| 14.50–15.60s | text label · follows an object | footballfields | white text, black outline, black box, line height 8.9% (about 171px) | type-on / hard out | — |
| 14.90–15.10s | text label | long | grey text, keywords highlighted in white, line height 7.8% (about 150px) | hard in / hard out | — |
| 15.90–16.10s | text label | MILEC | white text, line height 41.8% (about 803px) | fade in / hard out | click |
| 16.50–16.60s | styled text | 35 | white text, line height 12.0% (about 231px) | hard in / hard out | — |
| 16.50–17.10s | text label | MILES | black text, keywords highlighted in white, line height 44.1% (about 846px) | hard in / hard out | — |
| 16.50–17.10s | text label | single | black text, white outline, line height 8.4% (about 161px) | hard in / hard out | — |
| 16.80–17.70s | text label | Texas | black text, white outline, line height 7.0% (about 135px) | hard in / hard out | — |
| 16.80–17.20s | text label | building | white text, line height 8.2% (about 157px) | hard in / hard out | — |
| 17.20–17.70s | text label | it's | grey text, white outline, line height 9.3% (about 179px) | fade in / hard out | — |
| 17.50–18.10s | text label | KITH | yellow text, line height 3.2% (about 61px) | pop / fade out | — |
| 17.90–18.40s | text label | nsane | white text, grey outline, line height 5.5% (about 107px) | hard in / hard out | — |
| 18.40–18.60s | text label | wildest part | white text, line height 3.0% (about 57px) | hard in / hard out | — |
| 18.50–20.10s | styled text | KITH | yellow text, line height 1.9% (about 36px) | slide in / shrink out (bounces / changes colour midway) | — |
| 18.60–19.20s | text label | of this | white text, line height 2.9% (about 55px) | hard in / hard out | — |
| 19.20–19.90s | text label | project | white text, line height 3.4% (about 65px) | hard out | — |
| 19.90–20.50s | text label | isn't even | white text, line height 2.9% (about 55px) | hard in / hard out | — |
| 20.00–22.60s | text label | .i | white text, grey outline, line height 7.7% (about 148px) | — | — |
| 20.50–21.00s | text label | the size | white text, line height 2.8% (about 54px) | hard in / hard out | whoosh |
| 21.00–21.20s | text label | building | white text, line height 3.4% (about 65px) | hard in / hard out | — |
| 21.20–21.70s | text label | It's the | white text, line height 3.1% (about 60px) | hard in / hard out | — |
| 21.50–25.60s | text label | KITHE | yellow text, line height 1.6% (about 30px) | type-on / slide out (bounces / changes colour midway) | — |
| 22.00–22.90s | text label | master plan | white text, line height 2.8% (about 54px) | hard in / hard out | — |
| 22.90–23.50s | text label | for why | white text, line height 3.6% (about 69px) | hard in / shrink out | — |
| 23.10–23.60s | text label | LHHHHHH | grey text, line height 2.7% (about 52px) | hard in / hard out | — |
| 23.50–23.60s | text label | Elon | white text, line height 3.2% (about 61px) | hard out | — |
| 24.00–24.40s | text label | had to | white text, line height 2.9% (about 55px) | hard in / hard out | — |
| 24.40–24.80s | text label | build it | white text, line height 2.9% (about 55px) | hard in / hard out | — |
| 25.00–25.80s | text label | the first place | white text, line height 2.9% (about 56px) | hard out | — |
| 26.00–26.20s | text label | went | white text, grey outline, line height 8.2% (about 157px) | hard in | — |
| 26.00–27.60s | styled text | KITH | yellow text, line height 4.1% (about 78px) | hard in / shrink out (bounces / changes colour midway) | — |
| 26.40–26.60s | text label | all | grey text, keywords highlighted in white, line height 8.8% (about 170px) | hard in / hard out | — |
| 26.90–27.20s | text label | chip | white text, grey outline, keywords highlighted in orange, line height 10.5% (about 201px) | hard in / hard out | — |
| 27.20–28.00s | text label | compames | white text, grey outline, keywords highlighted in orange, line height 9.1% (about 175px) | hard out | — |
| 28.00–28.10s | text label | AMDO | grey text, blue box, keywords highlighted in black, line height 7.1% (about 137px) | hard in / hard out | — |
| 28.00–29.60s | text label | KITH | yellow text, line height 1.6% (about 30px) | pop / shrink out (bounces / changes colour midway) | — |
| 28.00–29.10s | text label | buy everything | white text, line height 3.3% (about 63px) | hard in / hard out | — |
| 28.50–28.60s | text label | AMD | grey text, line height 6.0% (about 116px) | hard in / hard out | — |
| 28.70–29.10s | text label | QC | white text, grey outline, line height 7.0% (about 135px) | hard in / hard out | — |
| 28.70–29.10s | text label | ORATOI | white text, grey outline, line height 3.3% (about 63px) | hard in / hard out | — |
| 29.00–29.10s | text label | SUTING | grey text, line height 1.6% (about 30px) | hard in / hard out | — |
| 29.00–29.90s | text label | ECHNOLOGY | white text, grey outline, line height 2.1% (about 41px) | type-on / hard out | — |
| 29.50–29.70s | text label | RC | white text, grey outline, line height 7.4% (about 142px) | hard in / hard out | — |
| 29.50–29.60s | text label | P | black text, grey outline, bold, line height 3.5% (about 68px) | hard in / hard out | — |
| 29.50–29.60s | text label | ATORY | white text, grey outline, line height 3.1% (about 60px) | hard in / hard out | — |
| 29.50–29.60s | text label | they had, | white text, line height 3.2% (about 61px) | hard in | — |
| 30.00–30.20s | text label | even | white text, grey outline, bold, line height 5.9% (about 113px) | hard in / hard out | — |
| 30.30–31.10s | text label | KITH | yellow text, line height 4.2% (about 81px) | hard in / hard out | — |
| 30.40–30.70s | text label | would've | white text, grey outline, line height 8.0% (about 153px) | hard in / hard out | — |
| 31.00–32.10s | text label · follows an object | The total | white text, grey outline, line height 8.9% (about 171px) | type-on / slide out | — |
| 32.00–36.60s | text label | KITH | yellow text, line height 1.9% (about 37px) | pop / fade out (bounces / changes colour midway) | — |
| 32.20–33.30s | text label | chip supply | white text, line height 3.3% (about 63px) | hard in / hard out | — |
| 33.50–35.00s | text label | is only 2% | white text, line height 3.0% (about 59px) | pop / hard out | — |
| 33.90–35.00s | text label | AMDi7 | white text, grey outline, white box, line height 6.6% (about 127px) | fade in / hard out | — |
| 34.00–35.00s | text label | AMDi7 | grey text, line height 7.6% (about 146px) | hard in / hard out | — |
| 34.00–35.00s | text label | AMDT | grey text, keywords highlighted in white, line height 8.0% (about 154px) | type-on / hard out | — |
| 34.00–35.00s | text label | AMD7 | grey text, white outline, line height 9.3% (about 178px) | hard in / hard out | — |
| 34.20–35.00s | text label | AMD7 | grey text, line height 5.5% (about 105px) | hard in / hard out | — |
| 35.00–36.00s | text label | of what he needs | white text, line height 2.7% (about 52px) | hard in / hard out | — |
| 36.00–36.80s | text label | internally for | white text, line height 3.0% (about 59px) | hard in / hard out | — |
| 37.00–37.10s | text label | for Tesla | white text, black outline, line height 3.1% (about 60px) | hard in / hard out | — |
| 37.50–38.20s | text label | SpaceX | white text, black outline, black box, line height 2.9% (about 55px) | fade out | — |
| 37.50–38.10s | text label | S.GILLIS | grey text, line height 3.1% (about 60px) | fade in / hard out | — |
| 38.80–39.50s | text label | and Optimus. | white text, grey box, line height 2.8% (about 54px) | hard in / fade out | — |
| 39.50–40.40s | text label | So the TeraFab | white text, line height 2.9% (about 55px) | hard out | — |
| 39.50–41.00s | text label | KITH | yellow text, line height 4.1% (about 79px) | fade in / hard out (bounces / changes colour midway) | — |
| 40.40–41.00s | text label | isn't really a | white text, line height 3.0% (about 59px) | hard in / hard out | — |
| 41.00–42.60s | text label | TERAFAB | white text, keywords highlighted in blue, line height 2.5% (about 48px) | hard in | — |
| 41.00–41.80s | text label | TSSLAXSPACEX | blue text, line height 2.0% (about 38px) | hard in / hard out | — |
| 41.00–41.40s | text label | play | white text, line height 3.4% (about 66px) | hard in / hard out | — |
| 41.00–42.60s | text label | KITH | yellow text, line height 1.6% (about 30px) | hard in / shrink out (bounces / changes colour midway) | — |
| 41.50–41.60s | text label | to disrupt | white text, line height 2.8% (about 54px) | hard in / hard out | — |
| 42.00–42.10s | text label | the chip | white text, line height 3.4% (about 65px) | hard in / hard out | — |
| 42.50–42.60s | text label | 33ds／X1 | blue text, line height 1.8% (about 35px) | hard in / hard out | — |
| 42.50–43.00s | text label | companies. | white text, line height 2.6% (about 50px) | hard in / hard out | — |
| 43.00–43.80s | text label | It's simply the | white text, line height 2.9% (about 55px) | hard in / hard out | — |
| 43.00–43.60s | text label | KITH | yellow text, line height 4.1% (about 79px) | hard in / hard out | — |
| 43.80–44.50s | text label | only way | white text, line height 3.4% (about 66px) | hard in / hard out | — |
| 44.50–44.80s | text label | for him | white text, line height 3.0% (about 59px) | hard in / hard out | — |
| 45.00–45.90s | text label | enough chips | white text, line height 3.0% (about 58px) | hard out | — |
| 45.00–45.20s | styled text | FA | brown text, orange outline, line height 18.3% (about 351px) | hard in / hard out | — |
| 45.90–46.30s | text label | to keep | white text, line height 3.3% (about 63px) | hard in / hard out | — |
| 46.00–46.10s | text label | KITH | yellow text, line height 2.0% (about 39px) | hard in / hard out | — |
| 46.30–46.80s | text label | his current | white text, line height 3.0% (about 57px) | hard in / hard out | — |
| 46.80–48.00s | text label | projects alive. | white text, line height 3.0% (about 57px) | hard in / hard out | — |
| 47.50–47.60s | styled text | KITH | yellow text, line height 1.6% (about 30px) | hard in / hard out | — |
| 48.00–48.10s | text label | What this means | white text, line height 2.8% (about 54px) | hard in / hard out | — |
| 48.00–49.10s | text label | KITH | yellow text, line height 3.4% (about 66px) | hard in / shrink out | — |
| 48.10–48.60s | text label | is that | white text, line height 2.9% (about 55px) | hard in / hard out | — |
| 48.80–49.60s | text label | finished, | white text, line height 3.1% (about 60px) | hard in / hard out | — |
| 49.50–49.60s | text label | Elon | white text, line height 3.4% (about 65px) | hard in / hard out | — |
| 49.50–49.60s | text label | KITH | yellow text, line height 1.9% (about 36px) | hard in / hard out | — |
| 49.60–50.40s | text label | will own | white text, line height 3.1% (about 60px) | hard out | — |
| 50.40–51.60s | text label | biggest factory | white text, line height 3.3% (about 63px) | hard in / hard out | — |
| 52.00–52.80s | text label | that produces | white text, line height 2.9% (about 55px) | hard out | — |
| 52.00–55.10s | text label | KITHE | yellow text, line height 2.0% (about 38px) | type-on / hard out (bounces / changes colour midway) | — |

</details>

- Remake: import `packaging/subtitles.srt` into your editor and replace the words; styled version in `packaging/overlays.ass`

## Sound

**Voice**

- female-leaning
- Source: TTS voice-over
- Remake: TTS voice-over: CapCut text-to-speech or another TTS tool, with a similar voice and pace

**Sound effects** (7 hits, 6 distinct sounds)

| Sound | Listen | Type | Times used | At | On screen |
|---|---|---|---|---|---|
| F1 | [listen](sfx/sfx_01.wav) | ding | 1 | 1.4s | text label "KITHE" appears |
| F2 | [listen](sfx/sfx_02.wav) | whoosh | 2 | 12.9s, 20.7s | text label "the size" appears |
| F3 | [listen](sfx/sfx_03.wav) | whoosh | 1 | 14.0s | styled text "I:" appears |
| F4 | [listen](sfx/sfx_04.wav) | click | 1 | 16.0s | text label "MILEC" appears |
| F5 | [listen](sfx/sfx_05.wav) | click | 1 | 39.3s | — |
| F6 | [listen](sfx/sfx_06.wav) | click | 1 | 82.6s | text label "against Elon." appears |

- Remake: play each sound, find a similar one in your editor's library and place it at the times under “At”

**Listen to the tracks**

- voice: [stems/vocals.wav](stems/vocals.wav)

<details class="ref"><summary>Sound measurements and evidence</summary>

![audio](audio.png)

- Loudness -17.4 dBFS, peak -1.1 dBFS
- sound runs across cuts, laid in post as one bed (background changes 5.7dB at cuts vs 4.3dB within shots)
- Voice on 72% of the duration, pitch about 200.5Hz
- Voice source: TTS voice-over (TTS voice-over 64%, human recording 27%, native dialogue from the AI video model 9%)
  - Voice and background sound run across cuts: the voice-over was laid on separately in post (TTS or a human voice-over)

</details>

## Open questions

- Shot #1 (0.0–0.5s): film / TV footage rests on a single image reader (the tools cannot measure this class): film / TV footage is easily confused with AI dramas and self-shot footage, take another look
- Shot #3 (1.1–1.8s): 3D render at only 46% confidence, runner-up AI-generated video
- Shot #4 (1.8–2.5s): 3D render at only 44% confidence, runner-up AI-generated video
- Shot #6 (3.5–4.3s): 3D render at only 58% confidence, runner-up AI-generated video
- Shot #14 (8.3–13.3s): code / template render at only 51% confidence, runner-up screen recording / screenshot
- Shot #17 (18.4–19.9s): 3D render at only 48% confidence, runner-up AI-generated video
- Shot #18 (19.9–21.7s): 3D render at only 54% confidence, runner-up AI-generated video
- Shot #20 (22.9–23.6s): 3D render at only 42% confidence, runner-up AI-generated video
- Shot #21 (23.6–25.8s): 3D render at only 50% confidence, runner-up AI-generated video
- Shot #23 (28.0–29.1s): film / TV footage rests on a single image reader (the tools cannot measure this class): film / TV footage is easily confused with AI dramas and self-shot footage, take another look
- Shot #24 (29.1–30.0s): film / TV footage rests on a single image reader (the tools cannot measure this class): film / TV footage is easily confused with AI dramas and self-shot footage, take another look
- Shot #26 (32.2–33.7s): film / TV footage rests on a single image reader (the tools cannot measure this class): film / TV footage is easily confused with AI dramas and self-shot footage, take another look
- Shot #27 (33.7–35.0s): film / TV footage rests on a single image reader (the tools cannot measure this class): film / TV footage is easily confused with AI dramas and self-shot footage, take another look
- Shot #28 (35.0–36.8s): film / TV footage rests on a single image reader (the tools cannot measure this class): film / TV footage is easily confused with AI dramas and self-shot footage, take another look
- Shot #29 (36.8–37.7s): film / TV footage rests on a single image reader (the tools cannot measure this class): film / TV footage is easily confused with AI dramas and self-shot footage, take another look
- Shot #30 (37.7–38.4s): 3D render at only 45% confidence, runner-up film / TV footage
- Shot #32 (38.8–39.6s): 3D render at only 57% confidence, runner-up film / TV footage
- Shot #34 (41.0–43.0s): film / TV footage rests on a single image reader (the tools cannot measure this class): film / TV footage is easily confused with AI dramas and self-shot footage, take another look
- Shot #36 (43.8–45.9s): film / TV footage rests on a single image reader (the tools cannot measure this class): film / TV footage is easily confused with AI dramas and self-shot footage, take another look
- Shot #39 (49.6–52.1s): 3D render at only 46% confidence, runner-up AI-generated video
- Shot #40 (52.1–53.6s): film / TV footage rests on a single image reader (the tools cannot measure this class): film / TV footage is easily confused with AI dramas and self-shot footage, take another look
- Shot #41 (53.6–54.3s): film / TV footage rests on a single image reader (the tools cannot measure this class): film / TV footage is easily confused with AI dramas and self-shot footage, take another look
- Shot #42 (54.3–55.0s): film / TV footage rests on a single image reader (the tools cannot measure this class): film / TV footage is easily confused with AI dramas and self-shot footage, take another look
- Shot #43 (55.0–55.7s): 3D render at only 44% confidence, runner-up AI-generated video
- Shot #45 (57.5–58.1s): 3D render at only 44% confidence, runner-up AI-generated video
- Shot #46 (58.1–59.1s): 3D render at only 52% confidence, runner-up AI-generated video
- Shot #48 (60.0–61.9s): 3D render at only 42% confidence, runner-up AI-generated video
- Shot #49 (61.9–63.2s): film / TV footage rests on a single image reader (the tools cannot measure this class): film / TV footage is easily confused with AI dramas and self-shot footage, take another look
- Shot #50 (63.2–63.6s): film / TV footage rests on a single image reader (the tools cannot measure this class): film / TV footage is easily confused with AI dramas and self-shot footage, take another look
- Shot #51 (63.6–64.4s): film / TV footage rests on a single image reader (the tools cannot measure this class): film / TV footage is easily confused with AI dramas and self-shot footage, take another look
- Shot #54 (66.8–67.3s): 3D render at only 48% confidence, runner-up AI-generated video
- Shot #57 (70.6–73.1s): still image + pan/zoom at only 56% confidence, runner-up AI-generated video
- Shot #57 (70.6–73.1s): embedded video clip: real material or generated, to confirm
- Shot #58 (73.1–76.4s): 3D render at only 59% confidence, runner-up code / template render
- Shot #60 (77.0–77.8s): 3D render at only 51% confidence, runner-up AI-generated video
- No AI listened to the soundtrack (the review covered the picture only): real voice versus TTS is inferred from the waveform; the effects were found on the separated effects track and their types are estimated from the sound. Play the stems and each effect under “Sound” to check

# Part two · Remake plan

Planned for **MiniMax H3 / H3 Max**: ≤15 s per call, several shots per call, takes reference video (3 clips, ≤15 s in all), ≤9 reference images, first / last frame, native sound. Name another model and the split, lengths and prompts are redone for it.

## Remake it yourself: do it in this order

Copy the method and the rhythm, not the pictures: keep what each part does and fill it with your own content and material.

This is a 3D / animation. Do the steps in this order; the detail for each is in the matching subsection below.

1. **Write the content**: write yours in the same 10 steps as the original (narrative line under “Content and structure”)
2. **Collect material**: the real material in the picture (clip from a film / series, live footage) needs the original files, listed under “What to prepare”; one reference image per recurring character to lock appearance across shots: Kane Kallaway, Elon Musk
3. **Generate**: 15 calls (40 s), several shots each. Each shot gets one source frame for composition (subtitles erased, in `remake/refs/`), the swapped-in people, animals and products get reference images, and the prompt lists the shots in order
4. **Adapt the prompts to your model**: each unit's draft is already laid out in MiniMax H3 / H3 Max's shot, tag and audio format; refine it against the model's prompt guide before generating (or run `rea-video plan <folder> --rewrite-prompts`)
5. **Live shots**: 13 shots to film yourself; camera and light under “Shoot” below
6. **Motion graphics**: have the agent make an editable first version and change the text and pictures on top of it rather than starting from scratch; the first version is only a start, where it differs from the original is under “Code build”
7. **Stills with moves**: swap in your images; the agent moves them the way the original does
8. **Voice**: the original is TTS voice-over; record it yourself or use TTS; 14 lines with their pace in the script table under “Sound”; delivery per “Acting and emotion”
9. **Edit**: follow the order and lengths in the shot list; the original has 65 shots at 1.3s each; 10 transitions under “Edit”
10. **Subtitles and styled text**: import `packaging/subtitles.srt` and replace the words; timing and style under “Packaging layer”
11. **Sound effects**: 7; place similar ones from a library at the times under “Sound”
12. **Put it together and compare**: hand the shots you made to the agent; it places them on the original timeline, keeps the original where yours are missing, and renders a side-by-side comparison with the original

### What to prepare

- Real files shown in the picture (screenshots, photos, recordings; get the originals):
  - **clip from a film / series** (whole frame): shots #1, #23, #24, #26–#29, #34, #36, #40–#42, #49–#51, 17.6s in all

### Shoot

Shoot every shot of one scene before moving to the next; within a scene, shoot the wider sizes first and the close-ups last so the lighting is set only once. Leave about 1s of handle at both ends of every take.

**S1**: shots #5, #7, #16, #22, #25, #33, #35, #38, #44, #47, #52, #56, #65 (18.06s on screen); home studio, dark, lamps, cyan strip
- Lighting: soft key plus coloured practicals in a dark room
- Setup close-up · handheld · pan / track/push-in/static: shots #5, #16, #25, #44, 5.55s on screen, shoot about 13.5s
- Setup close-up · moving camera (gimbal / handheld pan) · pan / track/pull-out/push-in: shots #7, #22, #33, #35, #38, #47, #52, #56, #65, 12.51s on screen, shoot about 30.5s

### AI generation

**15 generations, 40 s in total**

> ⚠️ G1, G2, G3, G4, G5, G6, G7, G8, G9, G10, G11, G12, G13, G14, G15: the prompts are the tool's drafts, already in MiniMax H3 / H3 Max's layout. Check them against the model's conventions and good prompts for similar shots, then put the finals into `remake/prompts.json`; `rea-video plan` then checks the format.

- **How it is generated**: multi-shot from key frames

| Part | Shots | Time | Length | Prepare |
|---|---|---|---|---|
| G1 | #2–#4 | 0.5–2.5s | generate 4s, trim to 2.0s | reference images |
| G2 | #6 | 3.5–4.3s | generate 4s, trim to 0.8s | reference images |
| G3 | #8, #10–#12 | 5.3–5.6s, 6.0–7.4s | generate 4s, trim to 1.7s | reference images |
| G4 | #13, #15 | 7.4–8.3s, 13.3–17.7s | generate 6s, trim to 5.3s | reference images |
| G5 | #17, #18 | 18.4–21.7s | generate 4s, trim to 3.3s | reference images |
| G6 | #19–#21 | 21.7–25.8s | generate 5s, trim to 4.1s | reference images |
| G7 | #30, #32 | 37.7–38.4s, 38.8–39.6s | generate 4s, trim to 1.5s | reference images |
| G8 | #37 | 45.9–48.0s | generate 4s, trim to 2.1s | reference images |
| G9 | #39 | 49.6–52.1s | generate 4s, trim to 2.5s | reference images |
| G10 | #43 | 55.0–55.7s | generate 4s, trim to 0.7s | reference images |
| G11 | #45, #46 | 57.5–59.1s | generate 4s, trim to 1.7s | reference images |
| G12 | #48 | 60.0–61.9s | generate 4s, trim to 1.9s | reference images |
| G13 | #53–#55 | 65.5–68.3s | generate 4s, trim to 2.8s | reference images |
| G14 | #58–#61 | 73.1–79.4s | generate 7s, trim to 6.3s | reference images |
| G15 | #62–#64 | 79.4–82.7s | generate 4s, trim to 3.3s | reference images |

<details class="ref"><summary>Why it is split this way</summary>

- Grouping: consecutive shots share a call where they fit, ≤10s per call, ≤4 shots; a long stretch is cut at a scene change first
- Inputs: the model also takes reference video, but key frames are used here: one key frame per shot fixes composition and look, swapped-in things get their own images
- Audio: the model can generate action sound effects and ambience along with the picture; voice-over is better done as separate TTS and mixed in, so copy and timing stay editable
- Packaging: the text label, styled text on the generated shots is post-production packaging: keep it out of the prompts (erased from source references) and lay it back on from the packaging timeline after generation

</details>

<details><summary>Frames to make first (33)</summary>

When swapping people or products, or switching to shot-by-shot image-to-video, prepare each shot's first frame as below:

| Shot | Role | How | Reference images | Save as |
|---|---|---|---|---|
| #2 | first frame | text-to-image (also serves as character anchor image) | `shots/shot_002_first.jpg` (source first frame: composition and style reference) | `remake/redrawn/shot002.png` |
| #3 | first frame | image-to-image / reference edit (lock character look) | anchor frame from shot #2 (locks Kane Kallaway look and outfit); `shots/shot_003_first.jpg` (source first frame: shot framing and pose reference) | `remake/redrawn/shot003.png` |
| #4 | first frame | image-to-image / reference edit (lock character look) | anchor frame from shot #2 (locks Kane Kallaway look and outfit); `shots/shot_004_first.jpg` (source first frame: shot framing and pose reference) | `remake/redrawn/shot004.png` |
| #6 | first frame | image-to-image / reference edit (lock character look) | anchor frame from shot #2 (locks Kane Kallaway look and outfit); `shots/shot_006_first.jpg` (source first frame: shot framing and pose reference) | `remake/redrawn/shot006.png` |
| #8 | first frame | image-to-image / reference edit (lock character look) | anchor frame from shot #2 (locks Kane Kallaway look and outfit); `shots/shot_008_first.jpg` (source first frame: shot framing and pose reference) | `remake/redrawn/shot008.png` |
| #10 | first frame | image-to-image / reference edit (lock character look) | anchor frame from shot #2 (locks Kane Kallaway look and outfit); `shots/shot_010_first.jpg` (source first frame: shot framing and pose reference) | `remake/redrawn/shot010.png` |
| #11 | first frame | image-to-image / reference edit (lock character look) | anchor frame from shot #2 (locks Kane Kallaway look and outfit); `shots/shot_011_first.jpg` (source first frame: shot framing and pose reference) | `remake/redrawn/shot011.png` |
| #12 | first frame | image-to-image / reference edit (lock character look) | anchor frame from shot #2 (locks Kane Kallaway look and outfit); `shots/shot_012_first.jpg` (source first frame: shot framing and pose reference) | `remake/redrawn/shot012.png` |
| #13 | first frame | image-to-image / reference edit (lock character look) | anchor frame from shot #2 (locks Kane Kallaway look and outfit); `shots/shot_013_first.jpg` (source first frame: shot framing and pose reference) | `remake/redrawn/shot013.png` |
| #15 | first frame | image-to-image / reference edit (lock character look) | anchor frame from shot #2 (locks Kane Kallaway look and outfit); `shots/shot_015_first.jpg` (source first frame: shot framing and pose reference) | `remake/redrawn/shot015.png` |
| #17 | first frame | image-to-image / reference edit (lock character look) | anchor frame from shot #2 (locks Kane Kallaway look and outfit); `shots/shot_017_first.jpg` (source first frame: shot framing and pose reference) | `remake/redrawn/shot017.png` |
| #18 | first frame | image-to-image / reference edit (lock character look) | anchor frame from shot #2 (locks Kane Kallaway look and outfit); `shots/shot_018_first.jpg` (source first frame: shot framing and pose reference) | `remake/redrawn/shot018.png` |
| #19 | first frame | image-to-image / reference edit (lock character look) | anchor frame from shot #2 (locks Kane Kallaway look and outfit); `shots/shot_019_first.jpg` (source first frame: shot framing and pose reference) | `remake/redrawn/shot019.png` |
| #20 | first frame | image-to-image / reference edit (lock character look) | anchor frame from shot #2 (locks Kane Kallaway look and outfit); `shots/shot_020_first.jpg` (source first frame: shot framing and pose reference) | `remake/redrawn/shot020.png` |
| #21 | first frame | image-to-image / reference edit (lock character look) | anchor frame from shot #2 (locks Kane Kallaway look and outfit); `shots/shot_021_first.jpg` (source first frame: shot framing and pose reference) | `remake/redrawn/shot021.png` |
| #30 | first frame | text-to-image (or low-denoise I2I from source frame) | `shots/shot_030_first.jpg` (source first frame: composition and style reference) | `remake/redrawn/shot030.png` |
| #32 | first frame | text-to-image (or low-denoise I2I from source frame) | `shots/shot_032_first.jpg` (source first frame: composition and style reference) | `remake/redrawn/shot032.png` |
| #37 | first frame | image-to-image / reference edit (lock character look) | anchor frame from shot #2 (locks Kane Kallaway look and outfit); `shots/shot_037_first.jpg` (source first frame: shot framing and pose reference) | `remake/redrawn/shot037.png` |
| #39 | first frame | image-to-image / reference edit (lock character look) | anchor frame from shot #2 (locks Kane Kallaway look and outfit); `shots/shot_039_first.jpg` (source first frame: shot framing and pose reference) | `remake/redrawn/shot039.png` |
| #43 | first frame | image-to-image / reference edit (lock character look) | anchor frame from shot #2 (locks Kane Kallaway look and outfit); `shots/shot_043_first.jpg` (source first frame: shot framing and pose reference) | `remake/redrawn/shot043.png` |
| #45 | first frame | image-to-image / reference edit (lock character look) | anchor frame from shot #2 (locks Kane Kallaway look and outfit); `shots/shot_045_first.jpg` (source first frame: shot framing and pose reference) | `remake/redrawn/shot045.png` |
| #46 | first frame | image-to-image / reference edit (lock character look) | anchor frame from shot #2 (locks Kane Kallaway look and outfit); `shots/shot_046_first.jpg` (source first frame: shot framing and pose reference) | `remake/redrawn/shot046.png` |
| #48 | first frame | image-to-image / reference edit (lock character look) | anchor frame from shot #2 (locks Kane Kallaway look and outfit); `shots/shot_048_first.jpg` (source first frame: shot framing and pose reference) | `remake/redrawn/shot048.png` |
| #53 | first frame | image-to-image / reference edit (lock character look) | anchor frame from shot #2 (locks Kane Kallaway look and outfit); `shots/shot_053_first.jpg` (source first frame: shot framing and pose reference) | `remake/redrawn/shot053.png` |
| #54 | first frame | image-to-image / reference edit (lock character look) | anchor frame from shot #2 (locks Kane Kallaway look and outfit); `shots/shot_054_first.jpg` (source first frame: shot framing and pose reference) | `remake/redrawn/shot054.png` |
| #55 | first frame | image-to-image / reference edit (lock character look) | anchor frame from shot #2 (locks Kane Kallaway look and outfit); `shots/shot_055_first.jpg` (source first frame: shot framing and pose reference) | `remake/redrawn/shot055.png` |
| #58 | first frame | text-to-image (or low-denoise I2I from source frame) | `shots/shot_058_first.jpg` (source first frame: composition and style reference) | `remake/redrawn/shot058.png` |
| #59 | first frame | text-to-image (or low-denoise I2I from source frame) | `shots/shot_059_first.jpg` (source first frame: composition and style reference) | `remake/redrawn/shot059.png` |
| #60 | first frame | text-to-image (or low-denoise I2I from source frame) | `shots/shot_060_first.jpg` (source first frame: composition and style reference) | `remake/redrawn/shot060.png` |
| #61 | first frame | text-to-image (or low-denoise I2I from source frame) | `shots/shot_061_first.jpg` (source first frame: composition and style reference) | `remake/redrawn/shot061.png` |
| #62 | first frame | text-to-image (or low-denoise I2I from source frame) | `shots/shot_062_first.jpg` (source first frame: composition and style reference) | `remake/redrawn/shot062.png` |
| #63 | first frame | text-to-image (or low-denoise I2I from source frame) | `shots/shot_063_first.jpg` (source first frame: composition and style reference) | `remake/redrawn/shot063.png` |
| #64 | first frame | text-to-image (or low-denoise I2I from source frame) | `shots/shot_064_first.jpg` (source first frame: composition and style reference) | `remake/redrawn/shot064.png` |

- **#2 first frame (text-to-image (also serves as character anchor image))**
  - Image prompt: Vertical 9:16. medium shot, subject in the lower middle of the frame, camera pan / track. Split screen. Top half: White 3D slabs (Terafab building modules) on a black grid floor, slow push. Bottom half: Kallaway on camera (same studio), small white caption centred between the halves
- **#3 first frame (image-to-image / reference edit (lock character look))**
  - Image prompt: Keep the exact facial features and outfit from shot #2's anchor image: Vertical 9:16. medium close-up, subject in the lower middle of the frame, camera pull-out. Split screen. Top half: Aerial render of the Terafab campus: long blue roofed halls beside a lake at dusk. Bottom half: Kallaway on camera (same studio), small white caption centred between the halves
- **#4 first frame (image-to-image / reference edit (lock character look))**
  - Image prompt: Keep the exact facial features and outfit from shot #2's anchor image: Vertical 9:16. medium close-up, subject in the lower middle of the frame. Split screen. Top half: Dark cloudy render of a long space-station-like Terafab structure seen from above. Bottom half: Kallaway on camera (same studio), small white caption centred between the halves
- **#6 first frame (image-to-image / reference edit (lock character look))**
  - Image prompt: Keep the exact facial features and outfit from shot #2's anchor image: Vertical 9:16. medium shot, subject in the upper left of the frame, camera push-in. Full-frame b-roll: Low driving shot along a road to a glowing TERAFAB sign under an arch (concept render); small circular Kallaway cam in the top-left corner; small white caption
- **#8 first frame (image-to-image / reference edit (lock character look))**
  - Image prompt: Keep the exact facial features and outfit from shot #2's anchor image: Vertical 9:16. medium shot, subject in the upper left of the frame. Full-frame b-roll: Planet limb and a gantry in black space (render); small circular Kallaway cam in the top-left corner; small white caption
- **#10 first frame (image-to-image / reference edit (lock character look))**
  - Image prompt: Keep the exact facial features and outfit from shot #2's anchor image: Vertical 9:16. medium shot, subject in the upper left of the frame. Full-frame b-roll: Angular white structure on the moon horizon, pan; small circular Kallaway cam in the top-left corner; small white caption
- **#11 first frame (image-to-image / reference edit (lock character look))**
  - Image prompt: Keep the exact facial features and outfit from shot #2's anchor image: Vertical 9:16. medium shot, subject in the upper left of the frame, camera push-in. Full-frame b-roll: Red and black abstract machine detail, motion blur; small circular Kallaway cam in the top-left corner; small white caption
- **#12 first frame (image-to-image / reference edit (lock character look))**
  - Image prompt: Keep the exact facial features and outfit from shot #2's anchor image: Vertical 9:16. medium shot, subject in the upper left of the frame, camera pan / track. Full-frame b-roll: Close render of a chip package on black, title "this project"; small circular Kallaway cam in the top-left corner; small white caption
- **#13 first frame (image-to-image / reference edit (lock character look))**
  - Image prompt: Keep the exact facial features and outfit from shot #2's anchor image: Vertical 9:16. medium shot, subject in the upper left of the frame, camera pull-out. Full-frame b-roll: Moon over star-field particles, caption "actually is"; small circular Kallaway cam in the top-left corner; small white caption
- **#15 first frame (image-to-image / reference edit (lock character look))**
  - Image prompt: Keep the exact facial features and outfit from shot #2's anchor image: Vertical 9:16. medium shot, subject in the upper left of the frame, camera pull-out. Full-frame b-roll: Long glossy fab corridor in perspective with big text "700 / 1700 football fields long" in a sans plus italic serif; small circular Kallaway cam in the top-left corner; small white caption
- **#17 first frame (image-to-image / reference edit (lock character look))**
  - Image prompt: Keep the exact facial features and outfit from shot #2's anchor image: Vertical 9:16. medium close-up, subject in the lower middle of the frame, camera pan / track. Split screen. Top half: Terafab render from road level at dusk. Bottom half: Kallaway on camera (same studio), small white caption centred between the halves
- **#18 first frame (image-to-image / reference edit (lock character look))**
  - Image prompt: Keep the exact facial features and outfit from shot #2's anchor image: Vertical 9:16. medium close-up, subject in the lower middle of the frame, camera push-in. Split screen. Top half: Aerial Terafab campus render. Bottom half: Kallaway on camera (same studio), small white caption centred between the halves
- **#19 first frame (image-to-image / reference edit (lock character look))**
  - Image prompt: Keep the exact facial features and outfit from shot #2's anchor image: Vertical 9:16. medium close-up, subject in the lower middle of the frame, camera pull-out. Split screen. Top half: Chrome 3D letters "MASTER" (title card). Bottom half: Kallaway on camera (same studio), small white caption centred between the halves
- **#20 first frame (image-to-image / reference edit (lock character look))**
  - Image prompt: Keep the exact facial features and outfit from shot #2's anchor image: Vertical 9:16. medium close-up, subject in the lower middle of the frame, camera push-in. Split screen. Top half: Black glossy plate, abstract chip. Bottom half: Kallaway on camera (same studio), small white caption centred between the halves
- **#21 first frame (image-to-image / reference edit (lock character look))**
  - Image prompt: Keep the exact facial features and outfit from shot #2's anchor image: Vertical 9:16. medium close-up, subject in the lower middle of the frame, camera pan / track. Split screen. Top half: Wireframe-lit aerial of the Terafab complex. Bottom half: Kallaway on camera (same studio), small white caption centred between the halves
- **#30 first frame (text-to-image (or low-denoise I2I from source frame))**
  - Image prompt: Vertical 9:16. medium close-up, subject in the right of the frame, camera push-in. Full-frame b-roll with no host on screen: Astronaut in a SpaceX suit (promo footage), caption "SpaceX"
- **#32 first frame (text-to-image (or low-denoise I2I from source frame))**
  - Image prompt: Vertical 9:16. medium close-up, subject in the lower middle of the frame, camera push-in. Full-frame b-roll with no host on screen: Tesla Optimus humanoid robot against a dark workshop
- **#37 first frame (image-to-image / reference edit (lock character look))**
  - Image prompt: Keep the exact facial features and outfit from shot #2's anchor image: Vertical 9:16. medium close-up, subject in the lower middle of the frame. Split screen. Top half: Dark scene with a faint Tesla wordmark. Bottom half: Kallaway on camera (same studio), small white caption centred between the halves
- **#39 first frame (image-to-image / reference edit (lock character look))**
  - Image prompt: Keep the exact facial features and outfit from shot #2's anchor image: Vertical 9:16. medium close-up, subject in the lower middle of the frame, camera pan / track. Split screen. Top half: Aerial Terafab campus render. Bottom half: Kallaway on camera (same studio), small white caption centred between the halves
- **#43 first frame (image-to-image / reference edit (lock character look))**
  - Image prompt: Keep the exact facial features and outfit from shot #2's anchor image: Vertical 9:16. medium close-up, subject in the lower middle of the frame, camera pan / track. Split screen. Top half: Black humanoid robot hand render. Bottom half: Kallaway on camera (same studio), small white caption centred between the halves
- **#45 first frame (image-to-image / reference edit (lock character look))**
  - Image prompt: Keep the exact facial features and outfit from shot #2's anchor image: Vertical 9:16. medium close-up, subject in the lower middle of the frame. Split screen. Top half: Road to the TERAFAB sign, render. Bottom half: Kallaway on camera (same studio), small white caption centred between the halves
- **#46 first frame (image-to-image / reference edit (lock character look))**
  - Image prompt: Keep the exact facial features and outfit from shot #2's anchor image: Vertical 9:16. medium close-up, subject in the lower middle of the frame, camera pan / track. Split screen. Top half: Terafab at night with city lights, render. Bottom half: Kallaway on camera (same studio), small white caption centred between the halves
- **#48 first frame (image-to-image / reference edit (lock character look))**
  - Image prompt: Keep the exact facial features and outfit from shot #2's anchor image: Vertical 9:16. medium close-up, subject in the lower middle of the frame. Split screen. Top half: Wide schematic aerial of the Terafab, render. Bottom half: Kallaway on camera (same studio), small white caption centred between the halves
- **#53 first frame (image-to-image / reference edit (lock character look))**
  - Image prompt: Keep the exact facial features and outfit from shot #2's anchor image: Vertical 9:16. medium shot, subject in the lower middle of the frame, camera pan / track. Split screen. Top half: Glossy black server tray opening, render. Bottom half: Kallaway on camera (same studio), small white caption centred between the halves
- **#54 first frame (image-to-image / reference edit (lock character look))**
  - Image prompt: Keep the exact facial features and outfit from shot #2's anchor image: Vertical 9:16. medium close-up, subject in the lower middle of the frame, camera pull-out. Split screen. Top half: Stacked white server modules, render. Bottom half: Kallaway on camera (same studio), small white caption centred between the halves
- **#55 first frame (image-to-image / reference edit (lock character look))**
  - Image prompt: Keep the exact facial features and outfit from shot #2's anchor image: Vertical 9:16. medium close-up, subject in the lower middle of the frame, camera pan / track. Split screen. Top half: Dark abstract orbital-data logo mark. Bottom half: Kallaway on camera (same studio), small white caption centred between the halves
- **#58 first frame (text-to-image (or low-denoise I2I from source frame))**
  - Image prompt: Vertical 9:16. medium close-up, subject in the lower middle of the frame, camera pan / track. Full-frame b-roll with no host on screen: Gold-cream chip floorplan in a rounded panel, slow move
- **#59 first frame (text-to-image (or low-denoise I2I from source frame))**
  - Image prompt: Vertical 9:16. medium close-up, subject centred in frame, camera pan / track. Full-frame b-roll with no host on screen: Dense rows of server racks in a rounded panel
- **#60 first frame (text-to-image (or low-denoise I2I from source frame))**
  - Image prompt: Vertical 9:16. medium close-up, subject centred in frame, camera pan / track. Full-frame b-roll with no host on screen: Dark stacked server tray, rounded panel
- **#61 first frame (text-to-image (or low-denoise I2I from source frame))**
  - Image prompt: Vertical 9:16. medium close-up, subject in the upper right of the frame, camera push-in. Full-frame b-roll with no host on screen: Rack equipment close-up, rounded panel
- **#62 first frame (text-to-image (or low-denoise I2I from source frame))**
  - Image prompt: Vertical 9:16. medium close-up, subject centred in frame, camera push-in. Full-frame b-roll with no host on screen: White floating slabs (data-centre modules) on black
- **#63 first frame (text-to-image (or low-denoise I2I from source frame))**
  - Image prompt: Vertical 9:16. medium shot, subject in the upper middle of the frame, camera pull-out. Full-frame b-roll with no host on screen: Server modules in a dark frame, push
- **#64 first frame (text-to-image (or low-denoise I2I from source frame))**
  - Image prompt: Vertical 9:16. medium close-up, subject centred in frame, camera pan / track. Full-frame b-roll with no host on screen: A single satellite-like pole/panel in black space

</details>

<details><summary>G1 · shots #2–#4 · 2.0s</summary>

- reference images: source frames of shots #2, #3, #4 (subtitles erased)

Draft prompt (in MiniMax H3 / H3 Max's layout; check it and put the final into remake/prompts.json before generating):

```text
integrated_multimodal_description: Generate the shots below in order in one go, hard cuts between them; each shot takes composition, size and camera from its source frame image. Vertical 9:16; night / low-light ambient, no dedicated fill, soft light, warm tones, background clearly blurred.
[Shot 1] Split screen. Top half: White 3D slabs (Terafab building modules) on a black grid floor, slow push. Bottom half: Kallaway on camera (same studio), small white caption centred between the halves. (composition: <Picture 1>)
[Shot 2] At 00:00.626, the camera cuts to: Split screen. Top half: Aerial render of the Terafab campus: long blue roofed halls beside a lake at dusk. Bottom half: Kallaway on camera (same studio), small white caption centred between the halves. (composition: <Picture 2>)
[Shot 3] At 00:01.293, the camera cuts to: Split screen. Top half: Dark cloudy render of a long space-station-like Terafab structure seen from above. Bottom half: Kallaway on camera (same studio), small white caption centred between the halves. (composition: <Picture 3>)
overall_soundscape: Only the natural sounds of the actions on screen.
non_diegetic_music: N/A
```

</details>

<details><summary>G2 · shots #6 · 0.8s</summary>

- reference images: source frames of shots #6 (subtitles erased)

Draft prompt (in MiniMax H3 / H3 Max's layout; check it and put the final into remake/prompts.json before generating):

```text
integrated_multimodal_description: Generate the shots below in order in one go, hard cuts between them; each shot takes composition, size and camera from its source frame image. Vertical 9:16; night / low-light ambient, no dedicated fill, soft light, warm tones, background clearly blurred.
[Shot 1] Full-frame b-roll: Low driving shot along a road to a glowing TERAFAB sign under an arch (concept render); small circular Kallaway cam in the top-left corner; small white caption. (composition: <Picture 1>)
overall_soundscape: Only the natural sounds of the actions on screen.
non_diegetic_music: N/A
```

</details>

<details><summary>G3 · shots #8, #10–#12 · 1.7s</summary>

- reference images: source frames of shots #8, #10, #11, #12 (subtitles erased)

- these shots are separated by inserts in the cut: generate them together and put the inserts back in the edit

Draft prompt (in MiniMax H3 / H3 Max's layout; check it and put the final into remake/prompts.json before generating):

```text
integrated_multimodal_description: Generate the shots below in order in one go, hard cuts between them; each shot takes composition, size and camera from its source frame image. Vertical 9:16; night / low-light ambient, no dedicated fill, soft light, warm tones, background clearly blurred.
[Shot 1] Full-frame b-roll: Planet limb and a gantry in black space (render); small circular Kallaway cam in the top-left corner; small white caption. (composition: <Picture 1>)
[Shot 2] At 00:00.292, the camera cuts to: Full-frame b-roll: Angular white structure on the moon horizon, pan; small circular Kallaway cam in the top-left corner; small white caption. (composition: <Picture 2>)
[Shot 3] At 00:00.626, the camera cuts to: Full-frame b-roll: Red and black abstract machine detail, motion blur; small circular Kallaway cam in the top-left corner; small white caption. (composition: <Picture 3>)
[Shot 4] At 00:01.001, the camera cuts to: Full-frame b-roll: Close render of a chip package on black, title "this project"; small circular Kallaway cam in the top-left corner; small white caption. (composition: <Picture 4>)
overall_soundscape: Only the natural sounds of the actions on screen.
non_diegetic_music: N/A
```

</details>

<details><summary>G4 · shots #13, #15 · 5.3s</summary>

- reference images: source frames of shots #13, #15 (subtitles erased)

- these shots are separated by inserts in the cut: generate them together and put the inserts back in the edit

Draft prompt (in MiniMax H3 / H3 Max's layout; check it and put the final into remake/prompts.json before generating):

```text
integrated_multimodal_description: Generate the shots below in order in one go, hard cuts between them; each shot takes composition, size and camera from its source frame image. Vertical 9:16; night / low-light ambient, no dedicated fill, soft light, warm tones, background clearly blurred.
[Shot 1] Full-frame b-roll: Moon over star-field particles, caption "actually is"; small circular Kallaway cam in the top-left corner; small white caption. (composition: <Picture 1>)
[Shot 2] At 00:00.876, the camera cuts to: Full-frame b-roll: Long glossy fab corridor in perspective with big text "700 / 1700 football fields long" in a sans plus italic serif; small circular Kallaway cam in the top-left corner; small white caption. (composition: <Picture 2>)
overall_soundscape: Only the natural sounds of the actions on screen.
non_diegetic_music: N/A
```

</details>

<details><summary>G5 · shots #17, #18 · 3.3s</summary>

- reference images: source frames of shots #17, #18 (subtitles erased)

Draft prompt (in MiniMax H3 / H3 Max's layout; check it and put the final into remake/prompts.json before generating):

```text
integrated_multimodal_description: Generate the shots below in order in one go, hard cuts between them; each shot takes composition, size and camera from its source frame image. Vertical 9:16; night / low-light ambient, no dedicated fill, soft light, warm tones, background clearly blurred.
[Shot 1] Split screen. Top half: Terafab render from road level at dusk. Bottom half: Kallaway on camera (same studio), small white caption centred between the halves. (composition: <Picture 1>)
[Shot 2] At 00:01.543, the camera cuts to: Split screen. Top half: Aerial Terafab campus render. Bottom half: Kallaway on camera (same studio), small white caption centred between the halves. (composition: <Picture 2>)
overall_soundscape: Only the natural sounds of the actions on screen.
non_diegetic_music: N/A
```

</details>

<details><summary>G6 · shots #19–#21 · 4.1s</summary>

- reference images: source frames of shots #19, #20, #21 (subtitles erased)

Draft prompt (in MiniMax H3 / H3 Max's layout; check it and put the final into remake/prompts.json before generating):

```text
integrated_multimodal_description: Generate the shots below in order in one go, hard cuts between them; each shot takes composition, size and camera from its source frame image. Vertical 9:16; night / low-light ambient, no dedicated fill, soft light, warm tones, background clearly blurred.
[Shot 1] Split screen. Top half: Chrome 3D letters "MASTER" (title card). Bottom half: Kallaway on camera (same studio), small white caption centred between the halves. (composition: <Picture 1>)
[Shot 2] At 00:01.210, the camera cuts to: Split screen. Top half: Black glossy plate, abstract chip. Bottom half: Kallaway on camera (same studio), small white caption centred between the halves. (composition: <Picture 2>)
[Shot 3] At 00:01.919, the camera cuts to: Split screen. Top half: Wireframe-lit aerial of the Terafab complex. Bottom half: Kallaway on camera (same studio), small white caption centred between the halves. (composition: <Picture 3>)
overall_soundscape: Only the natural sounds of the actions on screen.
non_diegetic_music: N/A
```

</details>

<details><summary>G7 · shots #30, #32 · 1.5s</summary>

- reference images: source frames of shots #30, #32 (subtitles erased)

- these shots are separated by inserts in the cut: generate them together and put the inserts back in the edit

Draft prompt (in MiniMax H3 / H3 Max's layout; check it and put the final into remake/prompts.json before generating):

```text
integrated_multimodal_description: Generate the shots below in order in one go, hard cuts between them; each shot takes composition, size and camera from its source frame image. Vertical 9:16; night / low-light ambient, no dedicated fill, soft light, warm tones, background clearly blurred.
[Shot 1] Full-frame b-roll with no host on screen: Astronaut in a SpaceX suit (promo footage), caption "SpaceX". (composition: <Picture 1>)
[Shot 2] At 00:00.751, the camera cuts to: Full-frame b-roll with no host on screen: Tesla Optimus humanoid robot against a dark workshop. (composition: <Picture 2>)
overall_soundscape: Only the natural sounds of the actions on screen.
non_diegetic_music: N/A
```

</details>

<details><summary>G8 · shots #37 · 2.1s</summary>

- reference images: source frames of shots #37 (subtitles erased)

Draft prompt (in MiniMax H3 / H3 Max's layout; check it and put the final into remake/prompts.json before generating):

```text
integrated_multimodal_description: Generate the shots below in order in one go, hard cuts between them; each shot takes composition, size and camera from its source frame image. Vertical 9:16; night / low-light ambient, no dedicated fill, soft light, warm tones, background clearly blurred.
[Shot 1] Split screen. Top half: Dark scene with a faint Tesla wordmark. Bottom half: Kallaway on camera (same studio), small white caption centred between the halves. (composition: <Picture 1>)
overall_soundscape: Only the natural sounds of the actions on screen.
non_diegetic_music: N/A
```

</details>

<details><summary>G9 · shots #39 · 2.5s</summary>

- reference images: source frames of shots #39 (subtitles erased)

Draft prompt (in MiniMax H3 / H3 Max's layout; check it and put the final into remake/prompts.json before generating):

```text
integrated_multimodal_description: Generate the shots below in order in one go, hard cuts between them; each shot takes composition, size and camera from its source frame image. Vertical 9:16; night / low-light ambient, no dedicated fill, soft light, warm tones, background clearly blurred.
[Shot 1] Split screen. Top half: Aerial Terafab campus render. Bottom half: Kallaway on camera (same studio), small white caption centred between the halves. (composition: <Picture 1>)
overall_soundscape: Only the natural sounds of the actions on screen.
non_diegetic_music: N/A
```

</details>

<details><summary>G10 · shots #43 · 0.7s</summary>

- reference images: source frames of shots #43 (subtitles erased)

Draft prompt (in MiniMax H3 / H3 Max's layout; check it and put the final into remake/prompts.json before generating):

```text
integrated_multimodal_description: Generate the shots below in order in one go, hard cuts between them; each shot takes composition, size and camera from its source frame image. Vertical 9:16; night / low-light ambient, no dedicated fill, soft light, warm tones, background clearly blurred.
[Shot 1] Split screen. Top half: Black humanoid robot hand render. Bottom half: Kallaway on camera (same studio), small white caption centred between the halves. (composition: <Picture 1>)
overall_soundscape: Only the natural sounds of the actions on screen.
non_diegetic_music: N/A
```

</details>

<details><summary>G11 · shots #45, #46 · 1.7s</summary>

- reference images: source frames of shots #45, #46 (subtitles erased)

Draft prompt (in MiniMax H3 / H3 Max's layout; check it and put the final into remake/prompts.json before generating):

```text
integrated_multimodal_description: Generate the shots below in order in one go, hard cuts between them; each shot takes composition, size and camera from its source frame image. Vertical 9:16; night / low-light ambient, no dedicated fill, soft light, warm tones, background clearly blurred.
[Shot 1] Split screen. Top half: Road to the TERAFAB sign, render. Bottom half: Kallaway on camera (same studio), small white caption centred between the halves. (composition: <Picture 1>)
[Shot 2] At 00:00.584, the camera cuts to: Split screen. Top half: Terafab at night with city lights, render. Bottom half: Kallaway on camera (same studio), small white caption centred between the halves. (composition: <Picture 2>)
overall_soundscape: Only the natural sounds of the actions on screen.
non_diegetic_music: N/A
```

</details>

<details><summary>G12 · shots #48 · 1.9s</summary>

- reference images: source frames of shots #48 (subtitles erased)

Draft prompt (in MiniMax H3 / H3 Max's layout; check it and put the final into remake/prompts.json before generating):

```text
integrated_multimodal_description: Generate the shots below in order in one go, hard cuts between them; each shot takes composition, size and camera from its source frame image. Vertical 9:16; night / low-light ambient, no dedicated fill, soft light, warm tones, background clearly blurred.
[Shot 1] Split screen. Top half: Wide schematic aerial of the Terafab, render. Bottom half: Kallaway on camera (same studio), small white caption centred between the halves. (composition: <Picture 1>)
overall_soundscape: Only the natural sounds of the actions on screen.
non_diegetic_music: N/A
```

</details>

<details><summary>G13 · shots #53–#55 · 2.8s</summary>

- reference images: source frames of shots #53, #54, #55 (subtitles erased)

Draft prompt (in MiniMax H3 / H3 Max's layout; check it and put the final into remake/prompts.json before generating):

```text
integrated_multimodal_description: Generate the shots below in order in one go, hard cuts between them; each shot takes composition, size and camera from its source frame image. Vertical 9:16; night / low-light ambient, no dedicated fill, soft light, warm tones, background clearly blurred.
[Shot 1] Split screen. Top half: Glossy black server tray opening, render. Bottom half: Kallaway on camera (same studio), small white caption centred between the halves. (composition: <Picture 1>)
[Shot 2] At 00:01.251, the camera cuts to: Split screen. Top half: Stacked white server modules, render. Bottom half: Kallaway on camera (same studio), small white caption centred between the halves. (composition: <Picture 2>)
[Shot 3] At 00:01.752, the camera cuts to: Split screen. Top half: Dark abstract orbital-data logo mark. Bottom half: Kallaway on camera (same studio), small white caption centred between the halves. (composition: <Picture 3>)
overall_soundscape: Only the natural sounds of the actions on screen.
non_diegetic_music: N/A
```

</details>

<details><summary>G14 · shots #58–#61 · 6.3s</summary>

- reference images: source frames of shots #58, #59, #60, #61 (subtitles erased)

Draft prompt (in MiniMax H3 / H3 Max's layout; check it and put the final into remake/prompts.json before generating):

```text
integrated_multimodal_description: Generate the shots below in order in one go, hard cuts between them; each shot takes composition, size and camera from its source frame image. Vertical 9:16; night / low-light ambient, no dedicated fill, soft light, warm tones, background clearly blurred.
[Shot 1] Full-frame b-roll with no host on screen: Gold-cream chip floorplan in a rounded panel, slow move. (composition: <Picture 1>)
[Shot 2] At 00:03.337, the camera cuts to: Full-frame b-roll with no host on screen: Dense rows of server racks in a rounded panel. (composition: <Picture 2>)
[Shot 3] At 00:03.879, the camera cuts to: Full-frame b-roll with no host on screen: Dark stacked server tray, rounded panel. (composition: <Picture 3>)
[Shot 4] At 00:04.713, the camera cuts to: Full-frame b-roll with no host on screen: Rack equipment close-up, rounded panel. (composition: <Picture 4>)
overall_soundscape: Only the natural sounds of the actions on screen.
non_diegetic_music: N/A
```

</details>

<details><summary>G15 · shots #62–#64 · 3.3s</summary>

- reference images: source frames of shots #62, #63, #64 (subtitles erased)

Draft prompt (in MiniMax H3 / H3 Max's layout; check it and put the final into remake/prompts.json before generating):

```text
integrated_multimodal_description: Generate the shots below in order in one go, hard cuts between them; each shot takes composition, size and camera from its source frame image. Vertical 9:16; night / low-light ambient, no dedicated fill, soft light, warm tones, background clearly blurred.
[Shot 1] Full-frame b-roll with no host on screen: White floating slabs (data-centre modules) on black. (composition: <Picture 1>)
[Shot 2] At 00:01.627, the camera cuts to: Full-frame b-roll with no host on screen: Server modules in a dark frame, push. (composition: <Picture 2>)
[Shot 3] At 00:02.294, the camera cuts to: Full-frame b-roll with no host on screen: A single satellite-like pole/panel in black space. (composition: <Picture 3>)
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

- Part 1: shots #14 (8.3–13.3s)
- Part 2: shots #31 (38.4–38.8s)

Remake assets (all in the report folder; hand them over together with the data below to whoever writes the code, or to an LLM):
- `shots/shot_XXX_first.jpg` / `_last.jpg`: first / last frame of each shot at full size, for layout, type size and margins
- `shots/shot_XXX_strip.jpg`: key frames about every 0.5 s, to follow the animation
- `shots/shot_XXX_elements.jpg` and `_el_NN.jpg` / `_st_NN.jpg` / `_ly_NN.jpg`: full-size crop of every element once settled, numbered as in the motion timeline; redraw shapes from them, cut out icons, logos and illustrations that cannot be redrawn
- `packaging/overlays.ass`, `packaging/timeline.json`: timing, position and colour of the text

How to build the pictures (by the measured picture type):
- UI / document: HTML / CSS cards and layout matched to the frame (radius, shadow, type sizes), elements enter with spring(); a real UI can be screen-recorded

| Shot | Time | Build | Picture | Camera | Colours | On-screen text |
|---|---|---|---|---|---|---|
| #14 | 8.3–13.3s | UI / document | Split screen. Top half: Dark Manhattan map with a red Terafab footprint box dragged over Midtown by a cursor, labelled boroughs (Upper West Side, Harlem, Midtown, Central Park). Bottom half: Kallaway on camera (same studio), small white caption centred between the halves. | push in 1%/s | blue, white, green | KITH / HARLEM / MORNINGSIDE/HEIGHTS / INWOOD / THE / WASHINGTON HEIGHTS |
| #31 | 38.4–38.8s | UI / document | Full-frame b-roll with no host on screen: White card with a typing cursor spelling "Grok" and a grey pill label. | picture drifts left | ground #fcfcfc · #000204 #b7b7b7 · drawn #010101 #605f5f #383838 #a09f9f | Grok/ / Grok |

**Picture scenes** (a new scene whenever what is drawn moves or changes shape as a whole inside a shot. `frames/` holds first / middle / last full-size frames per scene, `scene_XX_layer.png` the drawn layer of the middle frame (background and text removed, alpha by how strongly it stands out), `frames/points/scene_XX.json` samples of that layer, one `x y r g b a` per row with x, y in 0–1. Place particles, trace lines or redraw shapes from these instead of guessing from a description. `track` in `frames/scenes.json` follows the layer's centre and spread over time)

| Scene | Shot | Time | Ground | Background glow | Drawn colours | Pieces | Area (x0 y0 x1 y1) | Motion |
|---|---|---|---|---|---|---|---|---|
| scene_03 | #31 | 38.4–38.8s | #fefefe | #b8b8b8, centre (0.45, 0.50), radius 0.22 | #a4a4a3 #090909 | 2 | 0.02 1.00 0.90 1.00 | — |

When built, score it with `rea-video compare original remake --scenes frames/scenes.json -o dir` (each side's drawn layer is taken against its own ground, so a new ground colour still compares) and fix the lowest-scoring scenes first, from `compare_worst.jpg`.

Per-shot motion timeline (measured: positions in % of frame width / height, colours sampled once the element settles; read together with the key-frame strip)

<details class="ref"><summary>Motion #14 8.3–13.3s · 0 events</summary>

- No element motion measured (still picture or only slight changes)

</details>

<details class="ref"><summary>Motion #31 38.4–38.8s · 3 events</summary>

![#31 38.4–38.8s](shots/shot_031_strip.jpg)

- Ground #fcfcfc; other main colours #000204 #b7b7b7; drawn layer #010101 #605f5f #383838 #a09f9f
Element crops (numbers match the motion list below; L = the continuously moving layer mid-shot and at the end, S = elements that never move), full-size files in `shots/`:

![#31 38.4–38.8s](shots/shot_031_elements.jpg)

- S1. never moves: shape / text block · x 43%–57%, y 60%–64% · #5d5d5d · text “Grok” · [crop](shots/shot_031_st_01.jpg)
- S2. never moves: horizontal line · x 0%–91%, y 99%–100% · #7d7d7d · [crop](shots/shot_031_st_02.jpg)
- [crop L1](shots/shot_031_ly_01.jpg) [crop L2](shots/shot_031_ly_02.jpg) · Continuous layer: 3% of the frame moves through the whole shot (x 20%–62%, y 41%–56%), e.g. drifting gradients, particle flow, breathing glow
1. 38.48–38.75s · middle (x 42%–87%, y 40%–57%) · changes, moves rightward, ease-in · #262626 · text “Grok|” · [crop](shots/shot_031_el_01.jpg)
2. 38.48–38.61s · middle (x 36%–60%, y 40%–45%) · disappears, moves rightward, instant · #000000 · [crop](shots/shot_031_el_02.jpg)
3. 38.61–38.75s · middle left (x 11%–27%, y 41%–56%) · changes, moves leftward, instant · #434343 · [crop](shots/shot_031_el_03.jpg)

</details>

### Local rebuild

- #9 still image + pan/zoom 0.4s; #57 still image + pan/zoom 2.5s: one image + the measured zoom / pan parameters, rendered straight from ffmpeg

### Film / TV source

- These shots are cut from existing films or series: find the same clips in the source and cut them; rights belong to the studio and commercial use needs a licence. Without the source, shoot them yourself with the same shot size, camera setup and lighting, or approximate them with AI

- 0.0–0.5s 1 shot
- 28.0–30.0s 2 shots
- 32.2–37.7s 4 shots
- 41.0–43.0s 1 shot
- 43.8–45.9s 1 shot
- 52.1–55.0s 3 shots
- 61.9–64.4s 3 shots

### Acting and emotion

In a prompt, describe the visible expression and movement rather than words like “happy” or “sad”, and keep it smaller rather than bigger (strong emotion words tend to give mask faces and forced smiles); get the expression right in the first frame; for shots with lines, make the voice with its delivery first and let the picture act to it. For generated shots the Face and Movement below are already in the generation-unit prompts.

<details class="ref"><summary>all 13 shots</summary>

| Shot | Who | Emotion (strength) | Face | Movement / change | Delivery | How to get it |
|---|---|---|---|---|---|---|
| #5 | Kane Kallaway | excited (medium) | eyes to camera, brows raised, mouth open mid-speech | right hand gestures, left hand held at chest | fast, upbeat, emphatic on numbers | actor plays it |
| #7 | Kane Kallaway | excited (medium) | eyes to camera, brows raised, mouth open mid-speech | right hand gestures, left hand held at chest | fast, upbeat, emphatic on numbers | actor plays it |
| #16 | Kane Kallaway | excited (medium) | eyes to camera, brows raised, mouth open mid-speech | right hand gestures, left hand held at chest | fast, upbeat, emphatic on numbers | actor plays it |
| #22 | Kane Kallaway | excited (medium) | eyes to camera, brows raised, mouth open mid-speech | right hand gestures, left hand held at chest | fast, upbeat, emphatic on numbers | actor plays it |
| #25 | Kane Kallaway | excited (medium) | eyes to camera, brows raised, mouth open mid-speech | right hand gestures, left hand held at chest | fast, upbeat, emphatic on numbers | actor plays it |
| #33 | Kane Kallaway | excited (medium) | eyes to camera, brows raised, mouth open mid-speech | right hand gestures, left hand held at chest | fast, upbeat, emphatic on numbers | actor plays it |
| #35 | Kane Kallaway | excited (medium) | eyes to camera, brows raised, mouth open mid-speech | right hand gestures, left hand held at chest | fast, upbeat, emphatic on numbers | actor plays it |
| #38 | Kane Kallaway | excited (medium) | eyes to camera, brows raised, mouth open mid-speech | right hand gestures, left hand held at chest | fast, upbeat, emphatic on numbers | actor plays it |
| #44 | Kane Kallaway | excited (medium) | eyes to camera, brows raised, mouth open mid-speech | right hand gestures, left hand held at chest | fast, upbeat, emphatic on numbers | actor plays it |
| #47 | Kane Kallaway | excited (medium) | eyes to camera, brows raised, mouth open mid-speech | right hand gestures, left hand held at chest | fast, upbeat, emphatic on numbers | actor plays it |
| #52 | Kane Kallaway | excited (medium) | eyes to camera, brows raised, mouth open mid-speech | right hand gestures, left hand held at chest | fast, upbeat, emphatic on numbers | actor plays it |
| #56 | Kane Kallaway | excited (medium) | eyes to camera, brows raised, mouth open mid-speech | right hand gestures, left hand held at chest | fast, upbeat, emphatic on numbers | actor plays it |
| #65 | Kane Kallaway | excited (medium) | eyes to camera, brows raised, mouth open mid-speech | right hand gestures, left hand held at chest | fast, upbeat, emphatic on numbers | actor plays it |

</details>

- **actor plays it**: Filmed: hand the face, movement and delivery to the actor as direction, and rehearse the pauses and tone against the original once

### Edit

- Cut in the order and lengths of the shot list
- Approach: Hard cuts every ~1 s, three layouts (split, full host, full b-roll with PIP), one- or two-word caption per beat, 7 SFX over 84 s
- Rhythm: 45.7 cuts per minute, 1.39s average live-action shot; 4 camera set-up(s) / location(s); 0 jump cut(s) and 0 punch-in(s) within the same set-up; inserts (screenshots / screen recordings / cards / stock) take 78%; transitions blur transition×1, cut×54, jump cut×8, wipe×1

**Transitions**

| Time | Into shot | Transition |
|---|---|---|
| 7.4–7.7s | #13 | blur transition, 0.3s |
| 67.3–67.5s | #55 | wipe, downwards, 0.2s |

## Appendix

### Shot by shot

Each shot has two parts: what is visible on screen, and how the tools infer it was made (with the basis); remake prompts last. Folded by default.

<details class="ref"><summary>#1 00:00.000–00:00.501 · film / TV footage + code / editor overlays (subtitles); brings in real material (clip from a film / series)</summary>

![shot_001](shots/shot_001.jpg)

**Visible on screen** (check against the frames)
- Picture: Full-frame b-roll with no host on screen: Elon Musk on stage with a microphone, blue-lit event hall (press/event footage).
- Framing / light: medium close-up; centred; camera pan / track; key light frontal (from the camera side; both sides of the subject about equally bright); soft light (almost no lit / shadow edge); cool tone
- Text track (subtitle/middle): THE / HEIN / TERAF / IS INSAN
- Text track (subtitle/middle): Elon is / now creating
- [AI assistant review] B-roll layer reads as film_footage (0.8): press/event or stock/promo footage with real-world lighting and brand marks
- [AI assistant review] Bottom/host layer (when present) is live action of the creator
- [AI assistant review] Tool label disagrees because the platform transcode removed noise cues; judged from picture content

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: film / TV footage 58%, 3D render 18%, AI-generated video 10% (fused_agent)
- ⚠️ To confirm: film / TV footage rests on a single image reader (the tools cannot measure this class): film / TV footage is easily confused with AI dramas and self-shot footage, take another look
- Material: film / TV source (rights belong to the studio): clip from a film / series
- Basis (tool measurements, not necessarily visible to the eye):
  - Low-light shot: 36% of the frame is near-black but grainy (not a solid fill), flat blocks cover only 5% of the lit part, and there is a face: the flat blocks / small palette come from crushed shadows, not counted as rendered texture
  - Photographic texture: noise σ=0.19, 229 colours, 19% flat blocks
  - Platform transcode (Douyin/TikTok) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: Film / TV footage: the picture is cut from an existing film, series or short drama; a remake has to find the same clip in the source and cut it (rights belong to the studio, commercial use needs a licence); without the source, shoot it yourself with the same shot size, camera setup and lighting, or approximate it with AI; real material the user must supply: clip from a film / series (whole frame)

</details>

<details class="ref"><summary>#2 00:00.501–00:01.126 · 3D render + code / editor overlays (subtitles, text labels, static graphics)</summary>

![shot_002](shots/shot_002.jpg)

**Visible on screen** (check against the frames)
- Picture: Split screen. Top half: White 3D slabs (Terafab building modules) on a black grid floor, slow push. Bottom half: Kallaway on camera (same studio), small white caption centred between the halves.
- Framing / light: medium shot; centred; camera pan / track; key light frontal (from the camera side; both sides of the subject about equally bright); soft light (almost no lit / shadow edge); neutral tone
- Text track (subtitle/middle): THE / TERAFAE / IINSANE
- Text track (text/middle): the biggest
- [AI assistant review] B-roll layer reads as cg_3d (0.65): clean rendered geometry and materials, near-black palette, but a generative origin cannot be excluded after TikTok re-encode
- [AI assistant review] Bottom/host layer (when present) is live action of the creator
- [AI assistant review] Tool label disagrees because the platform transcode removed noise cues; judged from picture content

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: 3D render 59%, AI-generated video 17%, film / TV footage 10% (fused_agent)
- Material: rendered by the creator
- Basis (tool measurements, not necessarily visible to the eye):
  - Low-light shot: 54% of the frame is near-black but grainy (not a solid fill), flat blocks cover only 19% of the lit part, and there is a face: the flat blocks / small palette come from crushed shadows, not counted as rendered texture
  - Platform transcode (Douyin/TikTok) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: 3D render: a video model gives an approximation (see the generation units); for precise multiple angles, model in 3D and render in Blender

</details>

<details class="ref"><summary>#3 00:01.126–00:01.793 · 3D render + code / editor overlays (subtitles, text labels)</summary>

![shot_003](shots/shot_003.jpg)

**Visible on screen** (check against the frames)
- Picture: Split screen. Top half: Aerial render of the Terafab campus: long blue roofed halls beside a lake at dusk. Bottom half: Kallaway on camera (same studio), small white caption centred between the halves.
- Framing / light: medium close-up; centred; camera pull-out; key light frontal (from the camera side; both sides of the subject about equally bright); soft light (almost no lit / shadow edge); cool tone
- Text track (text/bottom): KITH
- Text track (subtitle/middle): THE / TERAFAB / IS / INSANE
- Text track (text/middle): the biggest
- [AI assistant review] B-roll layer reads as cg_3d (0.65): clean rendered geometry and materials, near-black palette, but a generative origin cannot be excluded after TikTok re-encode
- [AI assistant review] Bottom/host layer (when present) is live action of the creator
- [AI assistant review] Tool label disagrees because the platform transcode removed noise cues; judged from picture content

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: 3D render 41%, AI-generated video 28%, film / TV footage 15% (fused_agent)
- Material: rendered by the creator
- Basis (tool measurements, not necessarily visible to the eye):
  - Low-light shot: 33% of the frame is near-black but grainy (not a solid fill), flat blocks cover only 2% of the lit part, and there is a face: the flat blocks / small palette come from crushed shadows, not counted as rendered texture
  - Photographic texture: noise σ=0.27, 143 colours, 14% flat blocks
  - Platform transcode (Douyin/TikTok) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: 3D render: a video model gives an approximation (see the generation units); for precise multiple angles, model in 3D and render in Blender

</details>

<details class="ref"><summary>#4 00:01.793–00:02.503 · 3D render + code / editor overlays (text labels, subtitles, static graphics)</summary>

![shot_004](shots/shot_004.jpg)

**Visible on screen** (check against the frames)
- Picture: Split screen. Top half: Dark cloudy render of a long space-station-like Terafab structure seen from above. Bottom half: Kallaway on camera (same studio), small white caption centred between the halves.
- Framing / light: medium close-up; centred; key light frame left, three-quarter front; soft light (wide lit-to-shadow ramp); cool tone
- Text track (text/bottom): KITHE
- Text track (text/bottom): KITH
- Text track (subtitle/middle): THE / TERAFAB / IS / INSANE
- Text track (text/middle): building
- [AI assistant review] B-roll layer reads as cg_3d (0.65): clean rendered geometry and materials, near-black palette, but a generative origin cannot be excluded after TikTok re-encode
- [AI assistant review] Bottom/host layer (when present) is live action of the creator
- [AI assistant review] Tool label disagrees because the platform transcode removed noise cues; judged from picture content

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: 3D render 39%, AI-generated video 29%, film / TV footage 15% (fused_agent)
- Material: rendered by the creator
- Basis (tool measurements, not necessarily visible to the eye):
  - Low-light shot: 47% of the frame is near-black but grainy (not a solid fill), flat blocks cover only 1% of the lit part, and there is a face: the flat blocks / small palette come from crushed shadows, not counted as rendered texture
  - Photographic texture: noise σ=0.32, 106 colours, 14% flat blocks
  - Platform transcode (Douyin/TikTok) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content
  - 100% of sampled frames show a frontal face on a fixed camera, voice on the audio track

- Remake: 3D render: a video model gives an approximation (see the generation units); for precise multiple angles, model in 3D and render in Blender

</details>

<details class="ref"><summary>#5 00:02.503–00:03.504 · live action + code / editor overlays (text labels); brings in real material (live footage)</summary>

![shot_005](shots/shot_005.jpg)

**Visible on screen** (check against the frames)
- Picture: Full-frame talking head: Kallaway in a black cap and black Kith tee, dark room with warm lamps, speaking to camera with hand gestures; big one-word caption at chest level.
- Acting: excited (medium) · eyes to camera, brows raised, mouth open mid-speech; delivery: fast, upbeat, emphatic on numbers
- Camera / lighting: close-up; eye level; tripod or fixed; three-quarter key + fill (standard set-up); key light frame left, three-quarter front; lighting ratio about 1.8:1 (0.9 stops); soft light (wide lit-to-shadow ramp)
- Text track (text/bottom): KITH
- Text track (text/middle): history
- Text track (text/middle): TERAFAB
- [AI assistant review] Kallaway himself on camera: real skin, hand and cap detail, natural lip sync and gestures, same room and lamp as every host shot; one-word styled caption (bold or italic serif) over the chest
- [AI assistant review] Platform re-encode only; no sign of generation artefacts

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: live action 74%, AI-generated video 6%, AI avatar (talking head) 6% (fused_agent)
- Material: the user's real material: live footage
- Basis (tool measurements, not necessarily visible to the eye):
  - A face covers 17% of the frame and appears in 100% of sampled frames: a close-up of a person, flat colour blocks mostly come from walls / clothing, rendered-texture cues down-weighted
  - Photographic texture: noise σ=0.07, 76 colours, 42% flat blocks
  - Platform transcode (Douyin/TikTok) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: Source is live action: reshoot per the shooting plan (shot size / camera setup / lighting); run rea-video plan --mode ai to remake with AI instead; real material the user must supply: live footage (whole frame)

</details>

<details class="ref"><summary>#6 00:03.504–00:04.296 · 3D render + code / editor overlays (static graphics)</summary>

![shot_006](shots/shot_006.jpg)

**Visible on screen** (check against the frames)
- Picture: Full-frame b-roll: Low driving shot along a road to a glowing TERAFAB sign under an arch (concept render); small circular Kallaway cam in the top-left corner; small white caption.
- Framing / light: medium shot; left of centre; camera push-in; key light frame left, three-quarter front; soft light (wide lit-to-shadow ramp); cool tone
- Text track (text/middle): TERAFAB
- [AI assistant review] B-roll layer reads as cg_3d (0.65): clean rendered geometry and materials, near-black palette, but a generative origin cannot be excluded after TikTok re-encode
- [AI assistant review] Bottom/host layer (when present) is live action of the creator
- [AI assistant review] Tool label disagrees because the platform transcode removed noise cues; judged from picture content

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: 3D render 52%, AI-generated video 22%, film / TV footage 12% (fused_agent)
- Material: rendered by the creator
- Basis (tool measurements, not necessarily visible to the eye):
  - Photographic texture: noise σ=0.15, 80 colours, 17% flat blocks
  - Platform transcode (Douyin/TikTok) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: 3D render: a video model gives an approximation (see the generation units); for precise multiple angles, model in 3D and render in Blender

</details>

<details class="ref"><summary>#7 00:04.296–00:05.339 · live action + code / editor overlays (subtitles); brings in real material (live footage)</summary>

![shot_007](shots/shot_007.jpg)

**Visible on screen** (check against the frames)
- Picture: Full-frame talking head: Kallaway in a black cap and black Kith tee, dark room with warm lamps, speaking to camera with hand gestures; big one-word caption at chest level.
- Acting: excited (medium) · eyes to camera, brows raised, mouth open mid-speech; delivery: fast, upbeat, emphatic on numbers
- Camera / lighting: close-up; eye level; tripod or fixed; night / low-light ambient, no dedicated fill; key light frame left, three-quarter front; lighting ratio about 2.3:1 (1.2 stops); medium-soft
- Text track (text/bottom): KITH
- Text track (subtitle/middle): think / realize
- [AI assistant review] Kallaway himself on camera: real skin, hand and cap detail, natural lip sync and gestures, same room and lamp as every host shot; one-word styled caption (bold or italic serif) over the chest
- [AI assistant review] Platform re-encode only; no sign of generation artefacts

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: live action 77%, AI-generated video 7%, AI avatar (talking head) 6% (fused_agent)
- Material: the user's real material: live footage
- Basis (tool measurements, not necessarily visible to the eye):
  - Low-light shot: 65% of the frame is near-black but grainy (not a solid fill), flat blocks cover only 5% of the lit part, and there is a face: the flat blocks / small palette come from crushed shadows, not counted as rendered texture
  - Photographic texture: noise σ=0.06, 70 colours, 43% flat blocks
  - Platform transcode (Douyin/TikTok) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: Source is live action: reshoot per the shooting plan (shot size / camera setup / lighting); run rea-video plan --mode ai to remake with AI instead; real material the user must supply: live footage (whole frame)

</details>

<details class="ref"><summary>#8 00:05.339–00:05.631 · 3D render + code / editor overlays (text labels)</summary>

![shot_008](shots/shot_008.jpg)

**Visible on screen** (check against the frames)
- Picture: Full-frame b-roll: Planet limb and a gantry in black space (render); small circular Kallaway cam in the top-left corner; small white caption.
- Framing / light: medium shot; left of centre; key light frame left, three-quarter front; soft light (wide lit-to-shadow ramp); cool tone
- Text track (text/middle):  just how insane
- [AI assistant review] B-roll layer reads as cg_3d (0.65): clean rendered geometry and materials, near-black palette, but a generative origin cannot be excluded after TikTok re-encode
- [AI assistant review] Bottom/host layer (when present) is live action of the creator
- [AI assistant review] Tool label disagrees because the platform transcode removed noise cues; judged from picture content

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: 3D render 62%, AI-generated video 15%, film / TV footage 9% (fused_agent)
- Material: rendered by the creator
- Basis (tool measurements, not necessarily visible to the eye):
  - Rendered texture: 46% flat colour blocks, 95% of pixels use only 108 colours, 60% axis-aligned edges
  - Platform transcode (Douyin/TikTok) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: 3D render: a video model gives an approximation (see the generation units); for precise multiple angles, model in 3D and render in Blender

</details>

<details class="ref"><summary>#9 00:05.631–00:06.006 · still image + pan/zoom (designed / rendered graphic) + code / editor overlays (text labels, static graphics)</summary>

![shot_009](shots/shot_009.jpg)

**Visible on screen** (check against the frames)
- Picture: Full-frame b-roll: Grey lunar surface with a long rail structure, slow pan; small circular Kallaway cam in the top-left corner; small white caption.
- Text track (text/middle): just how insane
- [AI assistant review] B-roll layer reads as cg_3d (0.5): clean rendered geometry and materials, near-black palette, but a generative origin cannot be excluded after TikTok re-encode
- [AI assistant review] Bottom/host layer (when present) is live action of the creator
- [AI assistant review] Tool label disagrees because the platform transcode removed noise cues; judged from picture content

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: still image + pan/zoom 81%, AI-generated video 11%, screen recording / screenshot 3% (fused_agent)
- Still source: graphic
- Material: rendered by the creator
- Basis (tool measurements, not necessarily visible to the eye):
  - Whole frame moves as one rigid transform (98% inliers, 0.04px residual, no local motion) → pan/zoom on a still image: zoom +2.0%/s, pan 9px/s
  - Rendered texture: 26% flat colour blocks, 95% of pixels use only 19 colours, 15% axis-aligned edges
  - Platform transcode (Douyin/TikTok) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: Still-image move: one image + the measured zoom / pan parameters, reproduced exactly with local ffmpeg

</details>

<details class="ref"><summary>#10 00:06.006–00:06.340 · 3D render + code / editor overlays (text labels, static graphics)</summary>

![shot_010](shots/shot_010.jpg)

**Visible on screen** (check against the frames)
- Picture: Full-frame b-roll: Angular white structure on the moon horizon, pan; small circular Kallaway cam in the top-left corner; small white caption.
- Framing / light: medium shot; left of centre; key light frame left, three-quarter front; soft light (wide lit-to-shadow ramp); cool tone
- Text track (text/middle): just how insane
- [AI assistant review] B-roll layer reads as cg_3d (0.65): clean rendered geometry and materials, near-black palette, but a generative origin cannot be excluded after TikTok re-encode
- [AI assistant review] Bottom/host layer (when present) is live action of the creator
- [AI assistant review] Tool label disagrees because the platform transcode removed noise cues; judged from picture content

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: 3D render 53%, code / template render 16%, AI-generated video 13% (fused_agent)
- Material: rendered by the creator
- Basis (tool measurements, not necessarily visible to the eye):
  - Rendered texture: 53% flat colour blocks, 95% of pixels use only 18 colours, 9% axis-aligned edges
  - 96% of background pixels never change frame to frame while local elements move: 2D compositing / code-driven motion graphics
  - Platform transcode (Douyin/TikTok) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: 3D render: a video model gives an approximation (see the generation units); for precise multiple angles, model in 3D and render in Blender

</details>

<details class="ref"><summary>#11 00:06.340–00:06.715 · 3D render + code / editor overlays (text labels, static graphics)</summary>

![shot_011](shots/shot_011.jpg)

**Visible on screen** (check against the frames)
- Picture: Full-frame b-roll: Red and black abstract machine detail, motion blur; small circular Kallaway cam in the top-left corner; small white caption.
- Framing / light: medium shot; left of centre; camera push-in; key light frame left, three-quarter front; soft light (wide lit-to-shadow ramp); neutral tone
- Text track (text/middle): this project
- [AI assistant review] B-roll layer reads as cg_3d (0.65): clean rendered geometry and materials, near-black palette, but a generative origin cannot be excluded after TikTok re-encode
- [AI assistant review] Bottom/host layer (when present) is live action of the creator
- [AI assistant review] Tool label disagrees because the platform transcode removed noise cues; judged from picture content

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: 3D render 65%, AI-generated video 13%, film / TV footage 8% (fused_agent)
- Material: rendered by the creator
- Basis (tool measurements, not necessarily visible to the eye):
  - Rendered texture: 52% flat colour blocks, 95% of pixels use only 33 colours, 26% axis-aligned edges
  - Platform transcode (Douyin/TikTok) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: 3D render: a video model gives an approximation (see the generation units); for precise multiple angles, model in 3D and render in Blender

</details>

<details class="ref"><summary>#12 00:06.715–00:07.424 · 3D render + code / editor overlays (text labels, static graphics)</summary>

![shot_012](shots/shot_012.jpg)

**Visible on screen** (check against the frames)
- Picture: Full-frame b-roll: Close render of a chip package on black, title "this project"; small circular Kallaway cam in the top-left corner; small white caption.
- Framing / light: medium shot; left of centre; camera pan / track; key light frame left, three-quarter front; soft light (wide lit-to-shadow ramp); cool tone
- Text track (text/middle): this project
- [AI assistant review] B-roll layer reads as cg_3d (0.65): clean rendered geometry and materials, near-black palette, but a generative origin cannot be excluded after TikTok re-encode
- [AI assistant review] Bottom/host layer (when present) is live action of the creator
- [AI assistant review] Tool label disagrees because the platform transcode removed noise cues; judged from picture content

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: 3D render 60%, AI-generated video 14%, code / template render 8% (fused_agent)
- Material: rendered by the creator
- Basis (tool measurements, not necessarily visible to the eye):
  - Rendered texture: 35% flat colour blocks, 95% of pixels use only 15 colours, 7% axis-aligned edges
  - Platform transcode (Douyin/TikTok) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content
  - Nearly colourless frame (saturation 0.04) with only 15 colours: a flat UI / document picture, not a shaded 3D render

- Remake: 3D render: a video model gives an approximation (see the generation units); for precise multiple angles, model in 3D and render in Blender

</details>

<details class="ref"><summary>#13 00:07.424–00:08.300 · 3D render + code / editor overlays (text labels, static graphics)</summary>

![shot_013](shots/shot_013.jpg)

**Visible on screen** (check against the frames)
- Picture: Full-frame b-roll: Moon over star-field particles, caption "actually is"; small circular Kallaway cam in the top-left corner; small white caption.
- Framing / light: medium shot; left of centre; camera pull-out; key light frame left, three-quarter front; soft light (wide lit-to-shadow ramp); cool tone
- Text track (text/middle): actually is
- [AI assistant review] B-roll layer reads as cg_3d (0.4): clean rendered geometry and materials, near-black palette, but a generative origin cannot be excluded after TikTok re-encode
- [AI assistant review] Bottom/host layer (when present) is live action of the creator
- [AI assistant review] Tool label disagrees because the platform transcode removed noise cues; judged from picture content

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: 3D render 41%, code / template render 33%, AI-generated video 14% (fused_agent)
- Material: rendered by the creator
- Basis (tool measurements, not necessarily visible to the eye):
  - Rendered texture: 70% flat colour blocks, 95% of pixels use only 12 colours, 17% axis-aligned edges
  - Platform transcode (Douyin/TikTok) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content
  - Nearly colourless frame (saturation 0.04) with only 12 colours: a flat UI / document picture, not a shaded 3D render

- Remake: 3D render: a video model gives an approximation (see the generation units); for precise multiple angles, model in 3D and render in Blender

</details>

<details class="ref"><summary>#14 00:08.300–00:13.263 · code / template render</summary>

![shot_014](shots/shot_014.jpg)

**Visible on screen** (check against the frames)
- Picture: Split screen. Top half: Dark Manhattan map with a red Terafab footprint box dragged over Midtown by a cursor, labelled boroughs (Upper West Side, Harlem, Midtown, Central Park). Bottom half: Kallaway on camera (same studio), small white caption centred between the halves.
- Text track (text in the picture/bottom): KITH
- Text track (text in the picture/middle): UPPER WEST/SIDE / HUDSON RIVER / CENTRAL PARK / EAST HARLEM
- Text track (text in the picture/middle): UPPER/EAST SIDE / UPPER EAST SIDE / HELLS KITCHEN / NEW JERSEY
- Text track (text in the picture/middle): S KITCHEN / MIDTOWN / CHELSEA EAST RIVER / QUE
- [AI assistant review] B-roll layer reads as code_render (0.55): template-style graphics with typed text and cursor
- [AI assistant review] Bottom/host layer (when present) is live action of the creator
- [AI assistant review] Tool label disagrees because the platform transcode removed noise cues; judged from picture content

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: code / template render 41%, screen recording / screenshot 25%, 3D render 8% (fused_agent)
- Material: rendered by the creator
- Basis (tool measurements, not necessarily visible to the eye):
  - Low-light shot: 48% of the frame is near-black but grainy (not a solid fill), flat blocks cover only 8% of the lit part, and there is a face: the flat blocks / small palette come from crushed shadows, not counted as rendered texture
  - OCR reads 6 lines of small text: the frame holds a UI / document screenshot
  - Photographic texture: noise σ=0.16, 113 colours, 31% flat blocks
  - Platform transcode (Douyin/TikTok) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: Code render: have a strong coding model (such as Claude Opus 5.5 or later, or the Gemini 4 series) rebuild it in code from the rhythm, key frames and layout, optionally on an HTML video framework such as HyperFrames or Remotion; 100% controllable, no video model needed

</details>

<details class="ref"><summary>#15 00:13.263–00:17.726 · 3D render + code / editor overlays (subtitles, text labels, static graphics, styled text)</summary>

![shot_015](shots/shot_015.jpg)

**Visible on screen** (check against the frames)
- Picture: Full-frame b-roll: Long glossy fab corridor in perspective with big text "700 / 1700 football fields long" in a sans plus italic serif; small circular Kallaway cam in the top-left corner; small white caption.
- Framing / light: medium shot; left of centre; camera pull-out; key light frame left, three-quarter front; soft light (wide lit-to-shadow ramp); cool tone
- Text on objects in the scene (not subtitles): 1700, MILEC, 35
- Text track (subtitle/bottom): I: / I
- Text track (subtitle/bottom): building / KITH
- Text track (subtitle/middle): 1700 / MILEC / 35 / single
- Text track (subtitle/middle): football / footballfields
- [AI assistant review] B-roll layer reads as cg_3d (0.5): clean rendered geometry and materials, near-black palette, but a generative origin cannot be excluded after TikTok re-encode
- [AI assistant review] Bottom/host layer (when present) is live action of the creator
- [AI assistant review] Tool label disagrees because the platform transcode removed noise cues; judged from picture content

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: 3D render 60%, code / template render 20%, AI-generated video 8% (fused_agent)
- Material: rendered by the creator
- Basis (tool measurements, not necessarily visible to the eye):
  - Rendered texture: 36% flat colour blocks, 95% of pixels use only 39 colours, 25% axis-aligned edges

- Remake: 3D render: a video model gives an approximation (see the generation units); for precise multiple angles, model in 3D and render in Blender

</details>

<details class="ref"><summary>#16 00:17.726–00:18.393 · live action + code / editor overlays (text labels); brings in real material (live footage)</summary>

![shot_016](shots/shot_016.jpg)

**Visible on screen** (check against the frames)
- Picture: Full-frame talking head: Kallaway in a black cap and black Kith tee, dark room with warm lamps, speaking to camera with hand gestures; big one-word caption at chest level.
- Acting: excited (medium) · eyes to camera, brows raised, mouth open mid-speech; delivery: fast, upbeat, emphatic on numbers
- Camera / lighting: close-up; eye level; tripod or fixed; night / low-light ambient, no dedicated fill; key light frame left, three-quarter front; lighting ratio about 2.2:1 (1.1 stops); soft light (wide lit-to-shadow ramp)
- Text track (text/bottom): KITH
- Text track (text/middle): nsane
- [AI assistant review] Kallaway himself on camera: real skin, hand and cap detail, natural lip sync and gestures, same room and lamp as every host shot; one-word styled caption (bold or italic serif) over the chest
- [AI assistant review] Platform re-encode only; no sign of generation artefacts

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: live action 77%, AI-generated video 7%, AI avatar (talking head) 6% (fused_agent)
- Material: the user's real material: live footage
- Basis (tool measurements, not necessarily visible to the eye):
  - Low-light shot: 65% of the frame is near-black but grainy (not a solid fill), flat blocks cover only 4% of the lit part, and there is a face: the flat blocks / small palette come from crushed shadows, not counted as rendered texture
  - Photographic texture: noise σ=0.04, 75 colours, 44% flat blocks
  - Platform transcode (Douyin/TikTok) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: Source is live action: reshoot per the shooting plan (shot size / camera setup / lighting); run rea-video plan --mode ai to remake with AI instead; real material the user must supply: live footage (whole frame)

</details>

<details class="ref"><summary>#17 00:18.393–00:19.937 · 3D render + code / editor overlays (subtitles, styled text)</summary>

![shot_017](shots/shot_017.jpg)

**Visible on screen** (check against the frames)
- Picture: Split screen. Top half: Terafab render from road level at dusk. Bottom half: Kallaway on camera (same studio), small white caption centred between the halves.
- Framing / light: medium close-up; centred; camera pan / track; key light frame left, three-quarter front; medium-soft; cool tone
- Text track (text/bottom): KITH
- Text track (subtitle/middle): wildest part / of this / project
- [AI assistant review] B-roll layer reads as cg_3d (0.65): clean rendered geometry and materials, near-black palette, but a generative origin cannot be excluded after TikTok re-encode
- [AI assistant review] Bottom/host layer (when present) is live action of the creator
- [AI assistant review] Tool label disagrees because the platform transcode removed noise cues; judged from picture content

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: 3D render 42%, AI-generated video 27%, film / TV footage 15% (fused_agent)
- Material: rendered by the creator
- Basis (tool measurements, not necessarily visible to the eye):
  - Low-light shot: 61% of the frame is near-black but grainy (not a solid fill), flat blocks cover only 5% of the lit part, and there is a face: the flat blocks / small palette come from crushed shadows, not counted as rendered texture
  - Photographic texture: noise σ=0.19, 88 colours, 22% flat blocks
  - Platform transcode (Douyin/TikTok) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: 3D render: a video model gives an approximation (see the generation units); for precise multiple angles, model in 3D and render in Blender

</details>

<details class="ref"><summary>#18 00:19.937–00:21.688 · 3D render + code / editor overlays (subtitles, styled text)</summary>

![shot_018](shots/shot_018.jpg)

**Visible on screen** (check against the frames)
- Picture: Split screen. Top half: Aerial Terafab campus render. Bottom half: Kallaway on camera (same studio), small white caption centred between the halves.
- Framing / light: medium close-up; centred; camera push-in; key light frame left, three-quarter front; soft light (wide lit-to-shadow ramp); cool tone
- Text on objects in the scene (not subtitles): KITH
- Text track (text/bottom): KITH
- Text track (text/bottom): .i
- Text track (subtitle/middle): isn't even / the size / building / It's the
- [AI assistant review] B-roll layer reads as cg_3d (0.65): clean rendered geometry and materials, near-black palette, but a generative origin cannot be excluded after TikTok re-encode
- [AI assistant review] Bottom/host layer (when present) is live action of the creator
- [AI assistant review] Tool label disagrees because the platform transcode removed noise cues; judged from picture content

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: 3D render 48%, AI-generated video 24%, film / TV footage 13% (fused_agent)
- Material: rendered by the creator
- Basis (tool measurements, not necessarily visible to the eye):
  - Low-light shot: 38% of the frame is near-black but grainy (not a solid fill), flat blocks cover only 6% of the lit part, and there is a face: the flat blocks / small palette come from crushed shadows, not counted as rendered texture
  - Photographic texture: noise σ=0.26, 137 colours, 16% flat blocks
  - Platform transcode (Douyin/TikTok) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: 3D render: a video model gives an approximation (see the generation units); for precise multiple angles, model in 3D and render in Blender

</details>

<details class="ref"><summary>#19 00:21.688–00:22.898 · 3D render + code / editor overlays (text labels, static graphics)</summary>

![shot_019](shots/shot_019.jpg)

**Visible on screen** (check against the frames)
- Picture: Split screen. Top half: Chrome 3D letters "MASTER" (title card). Bottom half: Kallaway on camera (same studio), small white caption centred between the halves.
- Framing / light: medium close-up; centred; camera pull-out; key light frontal (from the camera side; both sides of the subject about equally bright); soft light (almost no lit / shadow edge); cool tone
- Text track (text/bottom): KITH
- Text track (text/middle): master plan
- [AI assistant review] B-roll layer reads as cg_3d (0.5): clean rendered geometry and materials, near-black palette, but a generative origin cannot be excluded after TikTok re-encode
- [AI assistant review] Bottom/host layer (when present) is live action of the creator
- [AI assistant review] Tool label disagrees because the platform transcode removed noise cues; judged from picture content

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: 3D render 40%, code / template render 36%, AI-generated video 10% (fused_agent)
- Material: rendered by the creator
- Basis (tool measurements, not necessarily visible to the eye):
  - Low-light shot: 55% of the frame is near-black but grainy (not a solid fill), flat blocks cover only 0% of the lit part, and there is a face: the flat blocks / small palette come from crushed shadows, not counted as rendered texture
  - Photographic texture: noise σ=0.20, 68 colours, 22% flat blocks
  - Platform transcode (Douyin/TikTok) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: 3D render: a video model gives an approximation (see the generation units); for precise multiple angles, model in 3D and render in Blender

</details>

<details class="ref"><summary>#20 00:22.898–00:23.607 · 3D render + code / editor overlays (subtitles, static graphics)</summary>

![shot_020](shots/shot_020.jpg)

**Visible on screen** (check against the frames)
- Picture: Split screen. Top half: Black glossy plate, abstract chip. Bottom half: Kallaway on camera (same studio), small white caption centred between the halves.
- Framing / light: medium close-up; centred; camera push-in; key light frontal (from the camera side; both sides of the subject about equally bright); soft light (almost no lit / shadow edge); neutral tone
- Text track (text/bottom): KITHE
- Text track (subtitle/middle): for why / Elon
- Text track (text/middle): LHHHHHH
- [AI assistant review] B-roll layer reads as cg_3d (0.65): clean rendered geometry and materials, near-black palette, but a generative origin cannot be excluded after TikTok re-encode
- [AI assistant review] Bottom/host layer (when present) is live action of the creator
- [AI assistant review] Tool label disagrees because the platform transcode removed noise cues; judged from picture content

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: 3D render 38%, AI-generated video 30%, film / TV footage 16% (fused_agent)
- Material: rendered by the creator
- Basis (tool measurements, not necessarily visible to the eye):
  - Low-light shot: 71% of the frame is near-black but grainy (not a solid fill), flat blocks cover only 3% of the lit part, and there is a face: the flat blocks / small palette come from crushed shadows, not counted as rendered texture
  - Photographic texture: noise σ=0.05, 59 colours, 42% flat blocks
  - Platform transcode (Douyin/TikTok) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: 3D render: a video model gives an approximation (see the generation units); for precise multiple angles, model in 3D and render in Blender

</details>

<details class="ref"><summary>#21 00:23.607–00:25.817 · 3D render + code / editor overlays (subtitles)</summary>

![shot_021](shots/shot_021.jpg)

**Visible on screen** (check against the frames)
- Picture: Split screen. Top half: Wireframe-lit aerial of the Terafab complex. Bottom half: Kallaway on camera (same studio), small white caption centred between the halves.
- Framing / light: medium close-up; centred; camera pan / track; key light frame left, three-quarter front; soft light (wide lit-to-shadow ramp); cool tone
- Text track (text/bottom): KITH
- Text track (subtitle/middle): had to / build it / the first place
- [AI assistant review] B-roll layer reads as cg_3d (0.65): clean rendered geometry and materials, near-black palette, but a generative origin cannot be excluded after TikTok re-encode
- [AI assistant review] Bottom/host layer (when present) is live action of the creator
- [AI assistant review] Tool label disagrees because the platform transcode removed noise cues; judged from picture content

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: 3D render 45%, AI-generated video 26%, film / TV footage 14% (fused_agent)
- Material: rendered by the creator
- Basis (tool measurements, not necessarily visible to the eye):
  - Low-light shot: 57% of the frame is near-black but grainy (not a solid fill), flat blocks cover only 1% of the lit part, and there is a face: the flat blocks / small palette come from crushed shadows, not counted as rendered texture
  - Photographic texture: noise σ=0.33, 100 colours, 12% flat blocks
  - Platform transcode (Douyin/TikTok) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: 3D render: a video model gives an approximation (see the generation units); for precise multiple angles, model in 3D and render in Blender

</details>

<details class="ref"><summary>#22 00:25.817–00:27.986 · live action + code / editor overlays (subtitles, styled text); brings in real material (live footage)</summary>

![shot_022](shots/shot_022.jpg)

**Visible on screen** (check against the frames)
- Picture: Full-frame talking head: Kallaway in a black cap and black Kith tee, dark room with warm lamps, speaking to camera with hand gestures; big one-word caption at chest level.
- Acting: excited (medium) · eyes to camera, brows raised, mouth open mid-speech; delivery: fast, upbeat, emphatic on numbers
- Camera / lighting: close-up; eye level; tripod or fixed; low key (subject lit on its own, background held black); key light frontal (from the camera side; both sides of the subject about equally bright); lighting ratio about 1.2:1 (0.3 stops); soft light (wide lit-to-shadow ramp)
- Text track (text/bottom): KITH
- Text track (subtitle/middle): went / all / chip / compames
- [AI assistant review] Kallaway himself on camera: real skin, hand and cap detail, natural lip sync and gestures, same room and lamp as every host shot; one-word styled caption (bold or italic serif) over the chest
- [AI assistant review] Platform re-encode only; no sign of generation artefacts

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: live action 77%, AI-generated video 7%, AI avatar (talking head) 6% (fused_agent)
- Material: the user's real material: live footage
- Basis (tool measurements, not necessarily visible to the eye):
  - Low-light shot: 65% of the frame is near-black but grainy (not a solid fill), flat blocks cover only 2% of the lit part, and there is a face: the flat blocks / small palette come from crushed shadows, not counted as rendered texture
  - Photographic texture: noise σ=0.07, 70 colours, 42% flat blocks
  - Platform transcode (Douyin/TikTok) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: Source is live action: reshoot per the shooting plan (shot size / camera setup / lighting); run rea-video plan --mode ai to remake with AI instead; real material the user must supply: live footage (whole frame)

</details>

<details class="ref"><summary>#23 00:27.986–00:29.071 · film / TV footage + code / editor overlays (text labels, subtitles, title, static graphics); brings in real material (clip from a film / series)</summary>

![shot_023](shots/shot_023.jpg)

**Visible on screen** (check against the frames)
- Picture: Split screen. Top half: AMD chip package close-up product shot. Bottom half: Kallaway on camera (same studio), small white caption centred between the halves.
- Framing / light: medium close-up; centred; key light frontal (from the camera side; both sides of the subject about equally bright); soft light (wide lit-to-shadow ramp); cool tone
- Text track (text/bottom): KITH
- Text track (text/middle): AMDO
- Text track (subtitle/middle): and asked to / buy everything
- Text track (subtitle/middle): AMD / ORATOI
- [AI assistant review] B-roll layer reads as film_footage (0.8): press/event or stock/promo footage with real-world lighting and brand marks
- [AI assistant review] Bottom/host layer (when present) is live action of the creator
- [AI assistant review] Tool label disagrees because the platform transcode removed noise cues; judged from picture content

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: film / TV footage 56%, 3D render 20%, AI-generated video 10% (fused_agent)
- ⚠️ To confirm: film / TV footage rests on a single image reader (the tools cannot measure this class): film / TV footage is easily confused with AI dramas and self-shot footage, take another look
- Material: film / TV source (rights belong to the studio): clip from a film / series
- Basis (tool measurements, not necessarily visible to the eye):
  - Low-light shot: 28% of the frame is near-black but grainy (not a solid fill), flat blocks cover only 13% of the lit part, and there is a face: the flat blocks / small palette come from crushed shadows, not counted as rendered texture
  - Platform transcode (Douyin/TikTok) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: Film / TV footage: the picture is cut from an existing film, series or short drama; a remake has to find the same clip in the source and cut it (rights belong to the studio, commercial use needs a licence); without the source, shoot it yourself with the same shot size, camera setup and lighting, or approximate it with AI; real material the user must supply: clip from a film / series (whole frame)

</details>

<details class="ref"><summary>#24 00:29.071–00:30.030 · film / TV footage + code / editor overlays (subtitles, text labels, title); brings in real material (clip from a film / series)</summary>

![shot_024](shots/shot_024.jpg)

**Visible on screen** (check against the frames)
- Picture: Split screen. Top half: Nvidia CEO Jensen Huang gesturing on stage at a lab event (press footage). Bottom half: Kallaway on camera (same studio), small white caption centred between the halves.
- Framing / light: medium close-up; centred; camera pan / track; key light frame left, three-quarter front; soft light (wide lit-to-shadow ramp); cool tone
- Text track (text/bottom): KITH
- Text track (subtitle/middle): ATORY / Los / ECHNOLOGY / NATION
- Text track (text/middle): they had,
- Text track (text/middle): even
- [AI assistant review] B-roll layer reads as film_footage (0.8): press/event or stock/promo footage with real-world lighting and brand marks
- [AI assistant review] Bottom/host layer (when present) is live action of the creator
- [AI assistant review] Tool label disagrees because the platform transcode removed noise cues; judged from picture content

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: film / TV footage 66%, AI-generated video 12%, 3D render 10% (fused_agent)
- ⚠️ To confirm: film / TV footage rests on a single image reader (the tools cannot measure this class): film / TV footage is easily confused with AI dramas and self-shot footage, take another look
- Material: film / TV source (rights belong to the studio): clip from a film / series
- Basis (tool measurements, not necessarily visible to the eye):
  - Low-light shot: 68% of the frame is near-black but grainy (not a solid fill), flat blocks cover only 1% of the lit part, and there is a face: the flat blocks / small palette come from crushed shadows, not counted as rendered texture
  - Photographic texture: noise σ=0.09, 99 colours, 40% flat blocks
  - Platform transcode (Douyin/TikTok) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: Film / TV footage: the picture is cut from an existing film, series or short drama; a remake has to find the same clip in the source and cut it (rights belong to the studio, commercial use needs a licence); without the source, shoot it yourself with the same shot size, camera setup and lighting, or approximate it with AI; real material the user must supply: clip from a film / series (whole frame)

</details>

<details class="ref"><summary>#25 00:30.030–00:32.157 · live action + code / editor overlays (subtitles, text labels); brings in real material (live footage)</summary>

![shot_025](shots/shot_025.jpg)

**Visible on screen** (check against the frames)
- Picture: Full-frame talking head: Kallaway in a black cap and black Kith tee, dark room with warm lamps, speaking to camera with hand gestures; big one-word caption at chest level.
- Acting: excited (medium) · eyes to camera, brows raised, mouth open mid-speech; delivery: fast, upbeat, emphatic on numbers
- Camera / lighting: close-up; eye level; tripod or fixed; low key (subject lit on its own, background held black); key light frontal (from the camera side; both sides of the subject about equally bright); lighting ratio about 1.2:1 (0.2 stops); soft light (almost no lit / shadow edge)
- Text track (text/bottom): KITH
- Text track (text/bottom): KITH
- Text track (subtitle/middle): would've / him... / they
- Text track (text/middle): The total
- [AI assistant review] Kallaway himself on camera: real skin, hand and cap detail, natural lip sync and gestures, same room and lamp as every host shot; one-word styled caption (bold or italic serif) over the chest
- [AI assistant review] Platform re-encode only; no sign of generation artefacts

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: live action 77%, AI-generated video 7%, AI avatar (talking head) 6% (fused_agent)
- Material: the user's real material: live footage
- Basis (tool measurements, not necessarily visible to the eye):
  - Low-light shot: 64% of the frame is near-black but grainy (not a solid fill), flat blocks cover only 4% of the lit part, and there is a face: the flat blocks / small palette come from crushed shadows, not counted as rendered texture
  - Photographic texture: noise σ=0.07, 71 colours, 42% flat blocks
  - Platform transcode (Douyin/TikTok) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: Source is live action: reshoot per the shooting plan (shot size / camera setup / lighting); run rea-video plan --mode ai to remake with AI instead; real material the user must supply: live footage (whole frame)

</details>

<details class="ref"><summary>#26 00:32.157–00:33.659 · film / TV footage + code / editor overlays (subtitles, static graphics); brings in real material (clip from a film / series)</summary>

![shot_026](shots/shot_026.jpg)

**Visible on screen** (check against the frames)
- Picture: Split screen. Top half: Stock footage of chip-fab tooling and robot arms. Bottom half: Kallaway on camera (same studio), small white caption centred between the halves.
- Framing / light: medium shot; centred; key light frame left, three-quarter front; soft light (wide lit-to-shadow ramp); cool tone
- Text track (text/bottom): KITH
- Text track (subtitle/middle): chip supply / is only 2%
- [AI assistant review] B-roll layer reads as film_footage (0.8): press/event or stock/promo footage with real-world lighting and brand marks
- [AI assistant review] Bottom/host layer (when present) is live action of the creator
- [AI assistant review] Tool label disagrees because the platform transcode removed noise cues; judged from picture content

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: film / TV footage 60%, 3D render 15%, AI-generated video 11% (fused_agent)
- ⚠️ To confirm: film / TV footage rests on a single image reader (the tools cannot measure this class): film / TV footage is easily confused with AI dramas and self-shot footage, take another look
- Material: film / TV source (rights belong to the studio): clip from a film / series
- Basis (tool measurements, not necessarily visible to the eye):
  - Low-light shot: 41% of the frame is near-black but grainy (not a solid fill), flat blocks cover only 5% of the lit part, and there is a face: the flat blocks / small palette come from crushed shadows, not counted as rendered texture
  - Photographic texture: noise σ=0.28, 135 colours, 16% flat blocks
  - Platform transcode (Douyin/TikTok) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content
  - 100% of sampled frames show a frontal face on a fixed camera, voice on the audio track

- Remake: Film / TV footage: the picture is cut from an existing film, series or short drama; a remake has to find the same clip in the source and cut it (rights belong to the studio, commercial use needs a licence); without the source, shoot it yourself with the same shot size, camera setup and lighting, or approximate it with AI; real material the user must supply: clip from a film / series (whole frame)

</details>

<details class="ref"><summary>#27 00:33.659–00:35.035 · film / TV footage + code / editor overlays (subtitles, static graphics); brings in real material (clip from a film / series)</summary>

![shot_027](shots/shot_027.jpg)

**Visible on screen** (check against the frames)
- Picture: Split screen. Top half: Rows of AMD chips, product render/stock. Bottom half: Kallaway on camera (same studio), small white caption centred between the halves.
- Framing / light: medium shot; centred; key light frame left, three-quarter front; soft light (wide lit-to-shadow ramp); cool tone
- Text track (text/bottom): KITH
- Text track (subtitle/middle): AMDi7 / AMD / AMDT
- Text track (subtitle/middle): AMDi7 / AMD7
- Text track (subtitle/middle): is only 2% / of what he needs
- [AI assistant review] B-roll layer reads as film_footage (0.8): press/event or stock/promo footage with real-world lighting and brand marks
- [AI assistant review] Bottom/host layer (when present) is live action of the creator
- [AI assistant review] Tool label disagrees because the platform transcode removed noise cues; judged from picture content

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: film / TV footage 66%, AI-generated video 12%, 3D render 10% (fused_agent)
- ⚠️ To confirm: film / TV footage rests on a single image reader (the tools cannot measure this class): film / TV footage is easily confused with AI dramas and self-shot footage, take another look
- Material: film / TV source (rights belong to the studio): clip from a film / series
- Basis (tool measurements, not necessarily visible to the eye):
  - Low-light shot: 29% of the frame is near-black but grainy (not a solid fill), flat blocks cover only 2% of the lit part, and there is a face: the flat blocks / small palette come from crushed shadows, not counted as rendered texture
  - Photographic texture: noise σ=0.26, 104 colours, 13% flat blocks
  - Platform transcode (Douyin/TikTok) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: Film / TV footage: the picture is cut from an existing film, series or short drama; a remake has to find the same clip in the source and cut it (rights belong to the studio, commercial use needs a licence); without the source, shoot it yourself with the same shot size, camera setup and lighting, or approximate it with AI; real material the user must supply: clip from a film / series (whole frame)

</details>

<details class="ref"><summary>#28 00:35.035–00:36.828 · film / TV footage + code / editor overlays (subtitles); brings in real material (clip from a film / series)</summary>

![shot_028](shots/shot_028.jpg)

**Visible on screen** (check against the frames)
- Picture: Split screen. Top half: Elon Musk speaking into a microphone, blue backdrop (press footage). Bottom half: Kallaway on camera (same studio), small white caption centred between the halves.
- Framing / light: medium close-up; centred; camera pan / track; key light frame right, three-quarter front; soft light (wide lit-to-shadow ramp); cool tone
- Text track (text/bottom): KITH
- Text track (subtitle/middle): of what he needs / internally for
- [AI assistant review] B-roll layer reads as film_footage (0.8): press/event or stock/promo footage with real-world lighting and brand marks
- [AI assistant review] Bottom/host layer (when present) is live action of the creator
- [AI assistant review] Tool label disagrees because the platform transcode removed noise cues; judged from picture content

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: film / TV footage 57%, 3D render 19%, AI-generated video 10% (fused_agent)
- ⚠️ To confirm: film / TV footage rests on a single image reader (the tools cannot measure this class): film / TV footage is easily confused with AI dramas and self-shot footage, take another look
- Material: film / TV source (rights belong to the studio): clip from a film / series
- Basis (tool measurements, not necessarily visible to the eye):
  - Low-light shot: 49% of the frame is near-black but grainy (not a solid fill), flat blocks cover only 19% of the lit part, and there is a face: the flat blocks / small palette come from crushed shadows, not counted as rendered texture
  - Photographic texture: noise σ=0.12, 105 colours, 31% flat blocks
  - Platform transcode (Douyin/TikTok) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: Film / TV footage: the picture is cut from an existing film, series or short drama; a remake has to find the same clip in the source and cut it (rights belong to the studio, commercial use needs a licence); without the source, shoot it yourself with the same shot size, camera setup and lighting, or approximate it with AI; real material the user must supply: clip from a film / series (whole frame)

</details>

<details class="ref"><summary>#29 00:36.828–00:37.663 · film / TV footage + code / editor overlays (text labels, subtitles); brings in real material (clip from a film / series)</summary>

![shot_029](shots/shot_029.jpg)

**Visible on screen** (check against the frames)
- Picture: Full-frame b-roll with no host on screen: Red Tesla driving by a lake (promo footage), caption "for Tesla".
- Framing / light: medium close-up; centred; camera push-in; key light frame left, three-quarter front; soft light (wide lit-to-shadow ramp); warm tone
- Text track (text/bottom): S.GILLIS
- Text track (subtitle/middle): for Tesla / SpaceX
- [AI assistant review] B-roll layer reads as film_footage (0.8): press/event or stock/promo footage with real-world lighting and brand marks
- [AI assistant review] Bottom/host layer (when present) is live action of the creator
- [AI assistant review] Tool label disagrees because the platform transcode removed noise cues; judged from picture content

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: film / TV footage 52%, 3D render 24%, AI-generated video 9% (fused_agent)
- ⚠️ To confirm: film / TV footage rests on a single image reader (the tools cannot measure this class): film / TV footage is easily confused with AI dramas and self-shot footage, take another look
- Material: film / TV source (rights belong to the studio): clip from a film / series
- Basis (tool measurements, not necessarily visible to the eye):
  - Rendered texture: 18% flat colour blocks, 95% of pixels use only 55 colours, 37% axis-aligned edges
  - Platform transcode (Douyin/TikTok) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: Film / TV footage: the picture is cut from an existing film, series or short drama; a remake has to find the same clip in the source and cut it (rights belong to the studio, commercial use needs a licence); without the source, shoot it yourself with the same shot size, camera setup and lighting, or approximate it with AI; real material the user must supply: clip from a film / series (whole frame)

</details>

<details class="ref"><summary>#30 00:37.663–00:38.413 · 3D render + code / editor overlays (text labels)</summary>

![shot_030](shots/shot_030.jpg)

**Visible on screen** (check against the frames)
- Picture: Full-frame b-roll with no host on screen: Astronaut in a SpaceX suit (promo footage), caption "SpaceX".
- Framing / light: medium close-up; right of centre; camera push-in; key light frame right, three-quarter front; soft light (wide lit-to-shadow ramp); cool tone
- Text track (text/bottom): S.GILLIS
- Text track (text/middle): SpaceX
- [AI assistant review] B-roll layer reads as film_footage (0.8): press/event or stock/promo footage with real-world lighting and brand marks
- [AI assistant review] Bottom/host layer (when present) is live action of the creator
- [AI assistant review] Tool label disagrees because the platform transcode removed noise cues; judged from picture content

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: 3D render 34%, film / TV footage 32%, AI-generated video 16% (fused_agent)
- Material: rendered by the creator
- Basis (tool measurements, not necessarily visible to the eye):
  - Rendered texture: 24% flat colour blocks, 95% of pixels use only 44 colours, 21% axis-aligned edges
  - Duplicate frames follow a 24→30 pattern (23%, period 5): a 24/25fps source transcoded up, typical of AI-generated video, 3D / animation renders or cinema footage

- Remake: 3D render: a video model gives an approximation (see the generation units); for precise multiple angles, model in 3D and render in Blender

</details>

<details class="ref"><summary>#31 00:38.413–00:38.830 · code / template render</summary>

![shot_031](shots/shot_031.jpg)

**Visible on screen** (check against the frames)
- Picture: Full-frame b-roll with no host on screen: White card with a typing cursor spelling "Grok" and a grey pill label.
- Text track (text in the picture/middle): Grok|
- Text track (text in the picture/middle): Grok
- [AI assistant review] B-roll layer reads as code_render (0.9): template-style graphics with typed text and cursor
- [AI assistant review] Bottom/host layer (when present) is live action of the creator
- [AI assistant review] Tool label disagrees because the platform transcode removed noise cues; judged from picture content

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: code / template render 84%, 3D render 6%, screen recording / screenshot 4% (fused_agent)
- Material: rendered by the creator
- Basis (tool measurements, not necessarily visible to the eye):
  - Rendered texture: 94% flat colour blocks, 95% of pixels use only 1 colours, 49% axis-aligned edges
  - Platform transcode (Douyin/TikTok) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content
  - Nearly colourless frame (saturation 0.00) with only 1 colours: a flat UI / document picture, not a shaded 3D render

- Remake: Code render: have a strong coding model (such as Claude Opus 5.5 or later, or the Gemini 4 series) rebuild it in code from the rhythm, key frames and layout, optionally on an HTML video framework such as HyperFrames or Remotion; 100% controllable, no video model needed

</details>

<details class="ref"><summary>#32 00:38.830–00:39.581 · 3D render + code / editor overlays (subtitles)</summary>

![shot_032](shots/shot_032.jpg)

**Visible on screen** (check against the frames)
- Picture: Full-frame b-roll with no host on screen: Tesla Optimus humanoid robot against a dark workshop.
- Framing / light: medium close-up; centred; camera push-in; key light frame left, three-quarter front; soft light (wide lit-to-shadow ramp); neutral tone
- Text track (text/bottom): KITH
- Text track (subtitle/middle): and Optimus. / So the TeraFab
- [AI assistant review] B-roll layer reads as cg_3d (0.45): clean rendered geometry and materials, near-black palette, but a generative origin cannot be excluded after TikTok re-encode
- [AI assistant review] Bottom/host layer (when present) is live action of the creator
- [AI assistant review] Tool label disagrees because the platform transcode removed noise cues; judged from picture content

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: 3D render 53%, film / TV footage 27%, AI-generated video 10% (fused_agent)
- Material: rendered by the creator
- Basis (tool measurements, not necessarily visible to the eye):
  - Rendered texture: 31% flat colour blocks, 95% of pixels use only 44 colours, 23% axis-aligned edges
  - Platform transcode (Douyin/TikTok) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: 3D render: a video model gives an approximation (see the generation units); for precise multiple angles, model in 3D and render in Blender

</details>

<details class="ref"><summary>#33 00:39.581–00:40.958 · live action + code / editor overlays (subtitles); brings in real material (live footage)</summary>

![shot_033](shots/shot_033.jpg)

**Visible on screen** (check against the frames)
- Picture: Full-frame talking head: Kallaway in a black cap and black Kith tee, dark room with warm lamps, speaking to camera with hand gestures; big one-word caption at chest level.
- Acting: excited (medium) · eyes to camera, brows raised, mouth open mid-speech; delivery: fast, upbeat, emphatic on numbers
- Camera / lighting: close-up; eye level; tripod or fixed; low key (subject lit on its own, background held black); key light frontal (from the camera side; both sides of the subject about equally bright); lighting ratio about 1.1:1 (0.1 stops); soft light (almost no lit / shadow edge)
- Text track (text/bottom): KITH
- Text track (subtitle/middle): So the TeraFab / isn't really a
- [AI assistant review] Kallaway himself on camera: real skin, hand and cap detail, natural lip sync and gestures, same room and lamp as every host shot; one-word styled caption (bold or italic serif) over the chest
- [AI assistant review] Platform re-encode only; no sign of generation artefacts

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: live action 74%, AI-generated video 6%, AI avatar (talking head) 6% (fused_agent)
- Material: the user's real material: live footage
- Basis (tool measurements, not necessarily visible to the eye):
  - A face covers 13% of the frame and appears in 100% of sampled frames: a close-up of a person, flat colour blocks mostly come from walls / clothing, rendered-texture cues down-weighted
  - Photographic texture: noise σ=0.05, 70 colours, 45% flat blocks
  - Platform transcode (Douyin/TikTok) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: Source is live action: reshoot per the shooting plan (shot size / camera setup / lighting); run rea-video plan --mode ai to remake with AI instead; real material the user must supply: live footage (whole frame)

</details>

<details class="ref"><summary>#34 00:40.958–00:43.001 · film / TV footage + code / editor overlays (subtitles, text labels, title); brings in real material (clip from a film / series)</summary>

![shot_034](shots/shot_034.jpg)

**Visible on screen** (check against the frames)
- Picture: Split screen. Top half: TERAFAB launch event stage with a crowd (event footage). Bottom half: Kallaway on camera (same studio), small white caption centred between the halves.
- Framing / light: medium close-up; centred; camera pull-out; key light frontal (from the camera side; both sides of the subject about equally bright); soft light (almost no lit / shadow edge); cool tone
- Text track (subtitle/bottom): KITHE / KITH
- Text track (text/bottom): KITH
- Text track (subtitle/middle): play / to disrupt / the chip / companies.
- Text track (text/middle): It's simply the
- [AI assistant review] B-roll layer reads as film_footage (0.8): press/event or stock/promo footage with real-world lighting and brand marks
- [AI assistant review] Bottom/host layer (when present) is live action of the creator
- [AI assistant review] Tool label disagrees because the platform transcode removed noise cues; judged from picture content

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: film / TV footage 57%, 3D render 19%, AI-generated video 10% (fused_agent)
- ⚠️ To confirm: film / TV footage rests on a single image reader (the tools cannot measure this class): film / TV footage is easily confused with AI dramas and self-shot footage, take another look
- Material: film / TV source (rights belong to the studio): clip from a film / series
- Basis (tool measurements, not necessarily visible to the eye):
  - Low-light shot: 46% of the frame is near-black but grainy (not a solid fill), flat blocks cover only 13% of the lit part, and there is a face: the flat blocks / small palette come from crushed shadows, not counted as rendered texture
  - Platform transcode (Douyin/TikTok) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: Film / TV footage: the picture is cut from an existing film, series or short drama; a remake has to find the same clip in the source and cut it (rights belong to the studio, commercial use needs a licence); without the source, shoot it yourself with the same shot size, camera setup and lighting, or approximate it with AI; real material the user must supply: clip from a film / series (whole frame)

</details>

<details class="ref"><summary>#35 00:43.001–00:43.836 · live action + code / editor overlays (text labels); brings in real material (live footage)</summary>

![shot_035](shots/shot_035.jpg)

**Visible on screen** (check against the frames)
- Picture: Full-frame talking head: Kallaway in a black cap and black Kith tee, dark room with warm lamps, speaking to camera with hand gestures; big one-word caption at chest level.
- Acting: excited (medium) · eyes to camera, brows raised, mouth open mid-speech; delivery: fast, upbeat, emphatic on numbers
- Camera / lighting: close-up; eye level; tripod or fixed; low key (subject lit on its own, background held black); key light frame left (side light); lighting ratio about 2.6:1 (1.4 stops); soft light (wide lit-to-shadow ramp)
- Text track (text/bottom): KITH
- Text track (text/middle): It's simply the
- [AI assistant review] Kallaway himself on camera: real skin, hand and cap detail, natural lip sync and gestures, same room and lamp as every host shot; one-word styled caption (bold or italic serif) over the chest
- [AI assistant review] Platform re-encode only; no sign of generation artefacts

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: live action 77%, AI-generated video 7%, AI avatar (talking head) 6% (fused_agent)
- Material: the user's real material: live footage
- Basis (tool measurements, not necessarily visible to the eye):
  - Low-light shot: 65% of the frame is near-black but grainy (not a solid fill), flat blocks cover only 3% of the lit part, and there is a face: the flat blocks / small palette come from crushed shadows, not counted as rendered texture
  - Photographic texture: noise σ=0.07, 69 colours, 40% flat blocks
  - Platform transcode (Douyin/TikTok) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: Source is live action: reshoot per the shooting plan (shot size / camera setup / lighting); run rea-video plan --mode ai to remake with AI instead; real material the user must supply: live footage (whole frame)

</details>

<details class="ref"><summary>#36 00:43.836–00:45.921 · film / TV footage + code / editor overlays (subtitles, static graphics, styled text); brings in real material (clip from a film / series)</summary>

![shot_036](shots/shot_036.jpg)

**Visible on screen** (check against the frames)
- Picture: Split screen. Top half: Macro of lithography tooling in warm light. Bottom half: Kallaway on camera (same studio), small white caption centred between the halves.
- Framing / light: medium close-up; centred; key light frame left, three-quarter front; soft light (wide lit-to-shadow ramp); neutral tone
- Text track (text/bottom): FA
- Text track (subtitle/middle): only way / for him / enough chips
- [AI assistant review] B-roll layer reads as film_footage (0.8): press/event or stock/promo footage with real-world lighting and brand marks
- [AI assistant review] Bottom/host layer (when present) is live action of the creator
- [AI assistant review] Tool label disagrees because the platform transcode removed noise cues; judged from picture content

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: film / TV footage 63%, 3D render 13%, AI-generated video 11% (fused_agent)
- ⚠️ To confirm: film / TV footage rests on a single image reader (the tools cannot measure this class): film / TV footage is easily confused with AI dramas and self-shot footage, take another look
- Material: film / TV source (rights belong to the studio): clip from a film / series
- Basis (tool measurements, not necessarily visible to the eye):
  - Low-light shot: 58% of the frame is near-black but grainy (not a solid fill), flat blocks cover only 0% of the lit part, and there is a face: the flat blocks / small palette come from crushed shadows, not counted as rendered texture
  - Photographic texture: noise σ=0.22, 99 colours, 19% flat blocks
  - Platform transcode (Douyin/TikTok) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content
  - 100% of sampled frames show a frontal face on a fixed camera, voice on the audio track

- Remake: Film / TV footage: the picture is cut from an existing film, series or short drama; a remake has to find the same clip in the source and cut it (rights belong to the studio, commercial use needs a licence); without the source, shoot it yourself with the same shot size, camera setup and lighting, or approximate it with AI; real material the user must supply: clip from a film / series (whole frame)

</details>

<details class="ref"><summary>#37 00:45.921–00:48.048 · 3D render + code / editor overlays (subtitles, text labels, styled text)</summary>

![shot_037](shots/shot_037.jpg)

**Visible on screen** (check against the frames)
- Picture: Split screen. Top half: Dark scene with a faint Tesla wordmark. Bottom half: Kallaway on camera (same studio), small white caption centred between the halves.
- Framing / light: medium close-up; centred; key light frame left, three-quarter front; soft light (wide lit-to-shadow ramp); cool tone
- Text track (text/bottom): KITH
- Text track (text/bottom): KITH
- Text track (subtitle/middle): to keep / his current / projects alive.
- Text track (text/middle): What this means
- [AI assistant review] B-roll layer reads as cg_3d (0.65): clean rendered geometry and materials, near-black palette, but a generative origin cannot be excluded after TikTok re-encode
- [AI assistant review] Bottom/host layer (when present) is live action of the creator
- [AI assistant review] Tool label disagrees because the platform transcode removed noise cues; judged from picture content

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: 3D render 63%, AI-generated video 15%, film / TV footage 8% (fused_agent)
- Material: rendered by the creator
- Basis (tool measurements, not necessarily visible to the eye):
  - Rendered texture: 59% flat colour blocks, 95% of pixels use only 57 colours, 28% axis-aligned edges
  - Platform transcode (Douyin/TikTok) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: 3D render: a video model gives an approximation (see the generation units); for precise multiple angles, model in 3D and render in Blender

</details>

<details class="ref"><summary>#38 00:48.048–00:49.591 · live action + code / editor overlays (subtitles, text labels); brings in real material (live footage)</summary>

![shot_038](shots/shot_038.jpg)

**Visible on screen** (check against the frames)
- Picture: Full-frame talking head: Kallaway in a black cap and black Kith tee, dark room with warm lamps, speaking to camera with hand gestures; big one-word caption at chest level.
- Acting: excited (medium) · eyes to camera, brows raised, mouth open mid-speech; delivery: fast, upbeat, emphatic on numbers
- Camera / lighting: close-up; eye level; tripod or fixed; low key (subject lit on its own, background held black); key light frontal (from the camera side; both sides of the subject about equally bright); lighting ratio about 1.2:1 (0.2 stops); soft light (almost no lit / shadow edge)
- Text track (text/bottom): KITH
- Text track (text/bottom): KITH
- Text track (subtitle/middle): is that / finished,
- Text track (text/middle): Elon
- [AI assistant review] Kallaway himself on camera: real skin, hand and cap detail, natural lip sync and gestures, same room and lamp as every host shot; one-word styled caption (bold or italic serif) over the chest
- [AI assistant review] Platform re-encode only; no sign of generation artefacts

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: live action 74%, AI-generated video 6%, AI avatar (talking head) 6% (fused_agent)
- Material: the user's real material: live footage
- Basis (tool measurements, not necessarily visible to the eye):
  - A face covers 13% of the frame and appears in 100% of sampled frames: a close-up of a person, flat colour blocks mostly come from walls / clothing, rendered-texture cues down-weighted
  - Photographic texture: noise σ=0.06, 68 colours, 44% flat blocks
  - Platform transcode (Douyin/TikTok) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: Source is live action: reshoot per the shooting plan (shot size / camera setup / lighting); run rea-video plan --mode ai to remake with AI instead; real material the user must supply: live footage (whole frame)

</details>

<details class="ref"><summary>#39 00:49.591–00:52.135 · 3D render + code / editor overlays (subtitles, static graphics)</summary>

![shot_039](shots/shot_039.jpg)

**Visible on screen** (check against the frames)
- Picture: Split screen. Top half: Aerial Terafab campus render. Bottom half: Kallaway on camera (same studio), small white caption centred between the halves.
- Framing / light: medium close-up; centred; camera pan / track; key light frontal (from the camera side; both sides of the subject about equally bright); soft light (wide lit-to-shadow ramp); cool tone
- Text track (text/bottom): KITH
- Text track (subtitle/middle): will own / the world's / biggest factory / that produces
- [AI assistant review] B-roll layer reads as cg_3d (0.65): clean rendered geometry and materials, near-black palette, but a generative origin cannot be excluded after TikTok re-encode
- [AI assistant review] Bottom/host layer (when present) is live action of the creator
- [AI assistant review] Tool label disagrees because the platform transcode removed noise cues; judged from picture content

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: 3D render 41%, AI-generated video 28%, film / TV footage 15% (fused_agent)
- Material: rendered by the creator
- Basis (tool measurements, not necessarily visible to the eye):
  - Low-light shot: 43% of the frame is near-black but grainy (not a solid fill), flat blocks cover only 4% of the lit part, and there is a face: the flat blocks / small palette come from crushed shadows, not counted as rendered texture
  - Photographic texture: noise σ=0.31, 128 colours, 14% flat blocks
  - Platform transcode (Douyin/TikTok) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: 3D render: a video model gives an approximation (see the generation units); for precise multiple angles, model in 3D and render in Blender

</details>

<details class="ref"><summary>#40 00:52.135–00:53.637 · film / TV footage + code / editor overlays (subtitles); brings in real material (clip from a film / series)</summary>

![shot_040](shots/shot_040.jpg)

**Visible on screen** (check against the frames)
- Picture: Split screen. Top half: Macro of a chip package on a board. Bottom half: Kallaway on camera (same studio), small white caption centred between the halves.
- Framing / light: medium close-up; centred; camera pan / track; key light frame left, three-quarter front; soft light (wide lit-to-shadow ramp); cool tone
- Text track (subtitle/bottom): KITH / KITHE
- Text track (subtitle/middle): that produces / computer chips / for all
- [AI assistant review] B-roll layer reads as film_footage (0.8): press/event or stock/promo footage with real-world lighting and brand marks
- [AI assistant review] Bottom/host layer (when present) is live action of the creator
- [AI assistant review] Tool label disagrees because the platform transcode removed noise cues; judged from picture content

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: film / TV footage 65%, AI-generated video 12%, 3D render 11% (fused_agent)
- ⚠️ To confirm: film / TV footage rests on a single image reader (the tools cannot measure this class): film / TV footage is easily confused with AI dramas and self-shot footage, take another look
- Material: film / TV source (rights belong to the studio): clip from a film / series
- Basis (tool measurements, not necessarily visible to the eye):
  - Low-light shot: 57% of the frame is near-black but grainy (not a solid fill), flat blocks cover only 6% of the lit part, and there is a face: the flat blocks / small palette come from crushed shadows, not counted as rendered texture
  - Photographic texture: noise σ=0.19, 106 colours, 21% flat blocks
  - Platform transcode (Douyin/TikTok) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: Film / TV footage: the picture is cut from an existing film, series or short drama; a remake has to find the same clip in the source and cut it (rights belong to the studio, commercial use needs a licence); without the source, shoot it yourself with the same shot size, camera setup and lighting, or approximate it with AI; real material the user must supply: clip from a film / series (whole frame)

</details>

<details class="ref"><summary>#41 00:53.637–00:54.304 · film / TV footage + code / editor overlays (text labels); brings in real material (clip from a film / series)</summary>

![shot_041](shots/shot_041.jpg)

**Visible on screen** (check against the frames)
- Picture: Split screen. Top half: Dark car at golden hour with gull-wing doors (promo footage). Bottom half: Kallaway on camera (same studio), small white caption centred between the halves.
- Framing / light: medium close-up; centred; camera push-in; key light frame left, three-quarter front; soft light (wide lit-to-shadow ramp); neutral tone
- Text track (text/bottom): KITH
- Text track (text/middle): for all
- [AI assistant review] B-roll layer reads as film_footage (0.8): press/event or stock/promo footage with real-world lighting and brand marks
- [AI assistant review] Bottom/host layer (when present) is live action of the creator
- [AI assistant review] Tool label disagrees because the platform transcode removed noise cues; judged from picture content

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: film / TV footage 65%, AI-generated video 12%, 3D render 12% (fused_agent)
- ⚠️ To confirm: film / TV footage rests on a single image reader (the tools cannot measure this class): film / TV footage is easily confused with AI dramas and self-shot footage, take another look
- Material: film / TV source (rights belong to the studio): clip from a film / series
- Basis (tool measurements, not necessarily visible to the eye):
  - Low-light shot: 71% of the frame is near-black but grainy (not a solid fill), flat blocks cover only 4% of the lit part, and there is a face: the flat blocks / small palette come from crushed shadows, not counted as rendered texture
  - Photographic texture: noise σ=0.06, 84 colours, 38% flat blocks
  - Platform transcode (Douyin/TikTok) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: Film / TV footage: the picture is cut from an existing film, series or short drama; a remake has to find the same clip in the source and cut it (rights belong to the studio, commercial use needs a licence); without the source, shoot it yourself with the same shot size, camera setup and lighting, or approximate it with AI; real material the user must supply: clip from a film / series (whole frame)

</details>

<details class="ref"><summary>#42 00:54.304–00:55.013 · film / TV footage + code / editor overlays (text labels, subtitles); brings in real material (clip from a film / series)</summary>

![shot_042](shots/shot_042.jpg)

**Visible on screen** (check against the frames)
- Picture: Split screen. Top half: Rocket launch exhaust glowing orange/pink. Bottom half: Kallaway on camera (same studio), small white caption centred between the halves.
- Framing / light: medium close-up; centred; camera push-in; key light frame left, three-quarter front; soft light (wide lit-to-shadow ramp); neutral tone
- Text track (text/bottom): KITH
- Text track (subtitle/middle): 371 / 388
- Text track (subtitle/middle): his own / companies.
- [AI assistant review] B-roll layer reads as film_footage (0.8): press/event or stock/promo footage with real-world lighting and brand marks
- [AI assistant review] Bottom/host layer (when present) is live action of the creator
- [AI assistant review] Tool label disagrees because the platform transcode removed noise cues; judged from picture content

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: film / TV footage 63%, 3D render 13%, AI-generated video 11% (fused_agent)
- ⚠️ To confirm: film / TV footage rests on a single image reader (the tools cannot measure this class): film / TV footage is easily confused with AI dramas and self-shot footage, take another look
- Material: film / TV source (rights belong to the studio): clip from a film / series
- Basis (tool measurements, not necessarily visible to the eye):
  - Low-light shot: 37% of the frame is near-black but grainy (not a solid fill), flat blocks cover only 3% of the lit part, and there is a face: the flat blocks / small palette come from crushed shadows, not counted as rendered texture
  - Photographic texture: noise σ=0.24, 193 colours, 17% flat blocks
  - Platform transcode (Douyin/TikTok) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: Film / TV footage: the picture is cut from an existing film, series or short drama; a remake has to find the same clip in the source and cut it (rights belong to the studio, commercial use needs a licence); without the source, shoot it yourself with the same shot size, camera setup and lighting, or approximate it with AI; real material the user must supply: clip from a film / series (whole frame)

</details>

<details class="ref"><summary>#43 00:55.013–00:55.722 · 3D render + code / editor overlays (text labels, static graphics)</summary>

![shot_043](shots/shot_043.jpg)

**Visible on screen** (check against the frames)
- Picture: Split screen. Top half: Black humanoid robot hand render. Bottom half: Kallaway on camera (same studio), small white caption centred between the halves.
- Framing / light: medium close-up; centred; camera pan / track; key light frame left, three-quarter front; soft light (wide lit-to-shadow ramp); cool tone
- Text track (text/bottom): KITH
- Text track (text/middle): And if it works,
- [AI assistant review] B-roll layer reads as cg_3d (0.65): clean rendered geometry and materials, near-black palette, but a generative origin cannot be excluded after TikTok re-encode
- [AI assistant review] Bottom/host layer (when present) is live action of the creator
- [AI assistant review] Tool label disagrees because the platform transcode removed noise cues; judged from picture content

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: 3D render 39%, AI-generated video 30%, film / TV footage 16% (fused_agent)
- Material: rendered by the creator
- Basis (tool measurements, not necessarily visible to the eye):
  - Low-light shot: 73% of the frame is near-black but grainy (not a solid fill), flat blocks cover only 5% of the lit part, and there is a face: the flat blocks / small palette come from crushed shadows, not counted as rendered texture
  - Photographic texture: noise σ=0.07, 55 colours, 41% flat blocks
  - Platform transcode (Douyin/TikTok) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: 3D render: a video model gives an approximation (see the generation units); for precise multiple angles, model in 3D and render in Blender

</details>

<details class="ref"><summary>#44 00:55.722–00:57.474 · live action + code / editor overlays (subtitles); brings in real material (live footage)</summary>

![shot_044](shots/shot_044.jpg)

**Visible on screen** (check against the frames)
- Picture: Full-frame talking head: Kallaway in a black cap and black Kith tee, dark room with warm lamps, speaking to camera with hand gestures; big one-word caption at chest level.
- Acting: excited (medium) · eyes to camera, brows raised, mouth open mid-speech; delivery: fast, upbeat, emphatic on numbers
- Camera / lighting: close-up; eye level; tripod or fixed; low key (subject lit on its own, background held black); key light frontal (from the camera side; both sides of the subject about equally bright); lighting ratio about 1.2:1 (0.2 stops); soft light (almost no lit / shadow edge)
- Text track (text/bottom): KITH
- Text track (subtitle/middle): And if it works, / that will be the
- [AI assistant review] Kallaway himself on camera: real skin, hand and cap detail, natural lip sync and gestures, same room and lamp as every host shot; one-word styled caption (bold or italic serif) over the chest
- [AI assistant review] Platform re-encode only; no sign of generation artefacts

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: live action 78%, AI-generated video 7%, AI avatar (talking head) 6% (fused_agent)
- Material: the user's real material: live footage
- Basis (tool measurements, not necessarily visible to the eye):
  - Low-light shot: 66% of the frame is near-black but grainy (not a solid fill), flat blocks cover only 0% of the lit part, and there is a face: the flat blocks / small palette come from crushed shadows, not counted as rendered texture
  - Photographic texture: noise σ=0.07, 72 colours, 42% flat blocks
  - Platform transcode (Douyin/TikTok) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: Source is live action: reshoot per the shooting plan (shot size / camera setup / lighting); run rea-video plan --mode ai to remake with AI instead; real material the user must supply: live footage (whole frame)

</details>

<details class="ref"><summary>#45 00:57.474–00:58.058 · 3D render + code / editor overlays (subtitles, static graphics)</summary>

![shot_045](shots/shot_045.jpg)

**Visible on screen** (check against the frames)
- Picture: Split screen. Top half: Road to the TERAFAB sign, render. Bottom half: Kallaway on camera (same studio), small white caption centred between the halves.
- Framing / light: medium close-up; centred; key light frontal (from the camera side; both sides of the subject about equally bright); soft light (almost no lit / shadow edge); cool tone
- Text track (subtitle/bottom): KITHE / KITH
- Text track (text/middle): TERAFAB
- Text track (subtitle/middle): ultimate / competitive
- [AI assistant review] B-roll layer reads as cg_3d (0.65): clean rendered geometry and materials, near-black palette, but a generative origin cannot be excluded after TikTok re-encode
- [AI assistant review] Bottom/host layer (when present) is live action of the creator
- [AI assistant review] Tool label disagrees because the platform transcode removed noise cues; judged from picture content

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: 3D render 39%, AI-generated video 29%, film / TV footage 16% (fused_agent)
- Material: rendered by the creator
- Basis (tool measurements, not necessarily visible to the eye):
  - Low-light shot: 39% of the frame is near-black but grainy (not a solid fill), flat blocks cover only 5% of the lit part, and there is a face: the flat blocks / small palette come from crushed shadows, not counted as rendered texture
  - Photographic texture: noise σ=0.20, 120 colours, 17% flat blocks
  - Platform transcode (Douyin/TikTok) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: 3D render: a video model gives an approximation (see the generation units); for precise multiple angles, model in 3D and render in Blender

</details>

<details class="ref"><summary>#46 00:58.058–00:59.142 · 3D render + code / editor overlays (text labels, static graphics)</summary>

![shot_046](shots/shot_046.jpg)

**Visible on screen** (check against the frames)
- Picture: Split screen. Top half: Terafab at night with city lights, render. Bottom half: Kallaway on camera (same studio), small white caption centred between the halves.
- Framing / light: medium close-up; centred; camera pan / track; key light frame left, three-quarter front; soft light (wide lit-to-shadow ramp); cool tone
- Text track (text/bottom): KITH
- Text track (text/bottom): KITH
- Text track (text/middle): advantage.
- Text track (text/middle): At full
- [AI assistant review] B-roll layer reads as cg_3d (0.65): clean rendered geometry and materials, near-black palette, but a generative origin cannot be excluded after TikTok re-encode
- [AI assistant review] Bottom/host layer (when present) is live action of the creator
- [AI assistant review] Tool label disagrees because the platform transcode removed noise cues; judged from picture content

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: 3D render 46%, AI-generated video 25%, film / TV footage 14% (fused_agent)
- Material: rendered by the creator
- Basis (tool measurements, not necessarily visible to the eye):
  - Low-light shot: 57% of the frame is near-black but grainy (not a solid fill), flat blocks cover only 4% of the lit part, and there is a face: the flat blocks / small palette come from crushed shadows, not counted as rendered texture
  - Photographic texture: noise σ=0.23, 97 colours, 17% flat blocks
  - Platform transcode (Douyin/TikTok) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: 3D render: a video model gives an approximation (see the generation units); for precise multiple angles, model in 3D and render in Blender

</details>

<details class="ref"><summary>#47 00:59.142–00:59.977 · live action + code / editor overlays (text labels); brings in real material (live footage)</summary>

![shot_047](shots/shot_047.jpg)

**Visible on screen** (check against the frames)
- Picture: Full-frame talking head: Kallaway in a black cap and black Kith tee, dark room with warm lamps, speaking to camera with hand gestures; big one-word caption at chest level.
- Acting: excited (medium) · eyes to camera, brows raised, mouth open mid-speech; delivery: fast, upbeat, emphatic on numbers
- Camera / lighting: close-up; eye level; tripod or fixed; low key (subject lit on its own, background held black); key light frontal (from the camera side; both sides of the subject about equally bright); lighting ratio about 1.1:1 (0.1 stops); soft light (almost no lit / shadow edge)
- Text track (text/bottom): KITH
- Text track (text/middle): capacity,
- [AI assistant review] Kallaway himself on camera: real skin, hand and cap detail, natural lip sync and gestures, same room and lamp as every host shot; one-word styled caption (bold or italic serif) over the chest
- [AI assistant review] Platform re-encode only; no sign of generation artefacts

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: live action 77%, AI-generated video 7%, AI avatar (talking head) 6% (fused_agent)
- Material: the user's real material: live footage
- Basis (tool measurements, not necessarily visible to the eye):
  - Low-light shot: 66% of the frame is near-black but grainy (not a solid fill), flat blocks cover only 1% of the lit part, and there is a face: the flat blocks / small palette come from crushed shadows, not counted as rendered texture
  - Photographic texture: noise σ=0.06, 78 colours, 44% flat blocks
  - Platform transcode (Douyin/TikTok) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: Source is live action: reshoot per the shooting plan (shot size / camera setup / lighting); run rea-video plan --mode ai to remake with AI instead; real material the user must supply: live footage (whole frame)

</details>

<details class="ref"><summary>#48 00:59.977–01:01.854 · 3D render + code / editor overlays (subtitles, static graphics)</summary>

![shot_048](shots/shot_048.jpg)

**Visible on screen** (check against the frames)
- Picture: Split screen. Top half: Wide schematic aerial of the Terafab, render. Bottom half: Kallaway on camera (same studio), small white caption centred between the halves.
- Framing / light: medium close-up; centred; key light frontal (from the camera side; both sides of the subject about equally bright); soft light (wide lit-to-shadow ramp); cool tone
- Text track (subtitle/bottom): KITHE / KITH
- Text track (subtitle/middle): this one building / will be able / to produce
- [AI assistant review] B-roll layer reads as cg_3d (0.65): clean rendered geometry and materials, near-black palette, but a generative origin cannot be excluded after TikTok re-encode
- [AI assistant review] Bottom/host layer (when present) is live action of the creator
- [AI assistant review] Tool label disagrees because the platform transcode removed noise cues; judged from picture content

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: 3D render 37%, AI-generated video 31%, film / TV footage 17% (fused_agent)
- Material: rendered by the creator
- Basis (tool measurements, not necessarily visible to the eye):
  - Low-light shot: 55% of the frame is near-black but grainy (not a solid fill), flat blocks cover only 0% of the lit part, and there is a face: the flat blocks / small palette come from crushed shadows, not counted as rendered texture
  - Photographic texture: noise σ=0.41, 101 colours, 13% flat blocks
  - Platform transcode (Douyin/TikTok) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: 3D render: a video model gives an approximation (see the generation units); for precise multiple angles, model in 3D and render in Blender

</details>

<details class="ref"><summary>#49 01:01.854–01:03.188 · film / TV footage + code / editor overlays (subtitles, text labels, title); brings in real material (clip from a film / series)</summary>

![shot_049](shots/shot_049.jpg)

**Visible on screen** (check against the frames)
- Picture: Split screen. Top half: Macro of a green circuit board, text "200 billion chips per year". Bottom half: Kallaway on camera (same studio), small white caption centred between the halves.
- Framing / light: medium close-up; centred; key light frame left, three-quarter front; soft light (wide lit-to-shadow ramp); neutral tone
- Text track (text/bottom): KITH
- Text track (subtitle/middle): 200bi / 200 billio / 200billion
- Text track (subtitle/middle): ps-per-year / I chips per year / Al chips per year
- Text track (text/middle): 200 billion
- [AI assistant review] B-roll layer reads as film_footage (0.8): press/event or stock/promo footage with real-world lighting and brand marks
- [AI assistant review] Bottom/host layer (when present) is live action of the creator
- [AI assistant review] Tool label disagrees because the platform transcode removed noise cues; judged from picture content

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: film / TV footage 59%, 3D render 17%, AI-generated video 10% (fused_agent)
- ⚠️ To confirm: film / TV footage rests on a single image reader (the tools cannot measure this class): film / TV footage is easily confused with AI dramas and self-shot footage, take another look
- Material: film / TV source (rights belong to the studio): clip from a film / series
- Basis (tool measurements, not necessarily visible to the eye):
  - Low-light shot: 36% of the frame is near-black but grainy (not a solid fill), flat blocks cover only 2% of the lit part, and there is a face: the flat blocks / small palette come from crushed shadows, not counted as rendered texture
  - Photographic texture: noise σ=0.26, 178 colours, 14% flat blocks
  - Platform transcode (Douyin/TikTok) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: Film / TV footage: the picture is cut from an existing film, series or short drama; a remake has to find the same clip in the source and cut it (rights belong to the studio, commercial use needs a licence); without the source, shoot it yourself with the same shot size, camera setup and lighting, or approximate it with AI; real material the user must supply: clip from a film / series (whole frame)

</details>

<details class="ref"><summary>#50 01:03.188–01:03.605 · film / TV footage + code / editor overlays (text labels); brings in real material (clip from a film / series)</summary>

![shot_050](shots/shot_050.jpg)

**Visible on screen** (check against the frames)
- Picture: Split screen. Top half: Macro of a circuit board with big text "200 billion AI chips per year" (sans + italic serif). Bottom half: Kallaway on camera (same studio), small white caption centred between the halves.
- Framing / light: medium close-up; centred; camera pull-out; key light frame left, three-quarter front; soft light (wide lit-to-shadow ramp); cool tone
- Text track (text/bottom): KITHE
- Text track (text/middle): 200-billion
- Text track (text/middle): Al chips per year
- Text track (text/middle): Al chips.
- [AI assistant review] B-roll layer reads as film_footage (0.8): press/event or stock/promo footage with real-world lighting and brand marks
- [AI assistant review] Bottom/host layer (when present) is live action of the creator
- [AI assistant review] Tool label disagrees because the platform transcode removed noise cues; judged from picture content

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: film / TV footage 65%, AI-generated video 12%, 3D render 11% (fused_agent)
- ⚠️ To confirm: film / TV footage rests on a single image reader (the tools cannot measure this class): film / TV footage is easily confused with AI dramas and self-shot footage, take another look
- Material: film / TV source (rights belong to the studio): clip from a film / series
- Basis (tool measurements, not necessarily visible to the eye):
  - Low-light shot: 44% of the frame is near-black but grainy (not a solid fill), flat blocks cover only 0% of the lit part, and there is a face: the flat blocks / small palette come from crushed shadows, not counted as rendered texture
  - Photographic texture: noise σ=0.26, 148 colours, 18% flat blocks
  - Platform transcode (Douyin/TikTok) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: Film / TV footage: the picture is cut from an existing film, series or short drama; a remake has to find the same clip in the source and cut it (rights belong to the studio, commercial use needs a licence); without the source, shoot it yourself with the same shot size, camera setup and lighting, or approximate it with AI; real material the user must supply: clip from a film / series (whole frame)

</details>

<details class="ref"><summary>#51 01:03.605–01:04.398 · film / TV footage + code / editor overlays (text labels); brings in real material (clip from a film / series)</summary>

![shot_051](shots/shot_051.jpg)

**Visible on screen** (check against the frames)
- Picture: Split screen. Top half: Same circuit-board macro with "200 billion AI chips per year" text. Bottom half: Kallaway on camera (same studio), small white caption centred between the halves.
- Framing / light: medium close-up; centred; camera pan / track; key light frame left, three-quarter front; soft light (wide lit-to-shadow ramp); cool tone
- Text track (text/bottom): KITH
- Text track (text/middle): 200billion
- Text track (text/middle): Al chips per year
- Text track (text/middle): per year,.
- [AI assistant review] B-roll layer reads as film_footage (0.8): press/event or stock/promo footage with real-world lighting and brand marks
- [AI assistant review] Bottom/host layer (when present) is live action of the creator
- [AI assistant review] Tool label disagrees because the platform transcode removed noise cues; judged from picture content

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: film / TV footage 59%, 3D render 17%, AI-generated video 10% (fused_agent)
- ⚠️ To confirm: film / TV footage rests on a single image reader (the tools cannot measure this class): film / TV footage is easily confused with AI dramas and self-shot footage, take another look
- Material: film / TV source (rights belong to the studio): clip from a film / series
- Basis (tool measurements, not necessarily visible to the eye):
  - Low-light shot: 41% of the frame is near-black but grainy (not a solid fill), flat blocks cover only 4% of the lit part, and there is a face: the flat blocks / small palette come from crushed shadows, not counted as rendered texture
  - Photographic texture: noise σ=0.24, 100 colours, 17% flat blocks
  - Platform transcode (Douyin/TikTok) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: Film / TV footage: the picture is cut from an existing film, series or short drama; a remake has to find the same clip in the source and cut it (rights belong to the studio, commercial use needs a licence); without the source, shoot it yourself with the same shot size, camera setup and lighting, or approximate it with AI; real material the user must supply: clip from a film / series (whole frame)

</details>

<details class="ref"><summary>#52 01:04.398–01:05.524 · live action + code / editor overlays (subtitles, text labels); brings in real material (live footage)</summary>

![shot_052](shots/shot_052.jpg)

**Visible on screen** (check against the frames)
- Picture: Full-frame talking head: Kallaway in a black cap and black Kith tee, dark room with warm lamps, speaking to camera with hand gestures; big one-word caption at chest level.
- Acting: excited (medium) · eyes to camera, brows raised, mouth open mid-speech; delivery: fast, upbeat, emphatic on numbers
- Camera / lighting: close-up; eye level; tripod or fixed; night / low-light ambient, no dedicated fill; key light frame left, three-quarter front; lighting ratio about 1.4:1 (0.5 stops); soft light (wide lit-to-shadow ramp)
- Text track (text/bottom): KITH
- Text track (text/bottom): KITH
- Text track (subtitle/middle): and most of / be sent
- Text track (text/middle): directly
- [AI assistant review] Kallaway himself on camera: real skin, hand and cap detail, natural lip sync and gestures, same room and lamp as every host shot; one-word styled caption (bold or italic serif) over the chest
- [AI assistant review] Platform re-encode only; no sign of generation artefacts

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: live action 74%, AI-generated video 6%, AI avatar (talking head) 6% (fused_agent)
- Material: the user's real material: live footage
- Basis (tool measurements, not necessarily visible to the eye):
  - A face covers 13% of the frame and appears in 100% of sampled frames: a close-up of a person, flat colour blocks mostly come from walls / clothing, rendered-texture cues down-weighted
  - Photographic texture: noise σ=0.05, 70 colours, 45% flat blocks
  - Platform transcode (Douyin/TikTok) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: Source is live action: reshoot per the shooting plan (shot size / camera setup / lighting); run rea-video plan --mode ai to remake with AI instead; real material the user must supply: live footage (whole frame)

</details>

<details class="ref"><summary>#53 01:05.524–01:06.775 · 3D render + code / editor overlays (text labels, styled text)</summary>

![shot_053](shots/shot_053.jpg)

**Visible on screen** (check against the frames)
- Picture: Split screen. Top half: Glossy black server tray opening, render. Bottom half: Kallaway on camera (same studio), small white caption centred between the halves.
- Framing / light: medium shot; centred; camera pan / track; key light frontal (from the camera side; both sides of the subject about equally bright); soft light (almost no lit / shadow edge); cool tone
- Text track (text/bottom): KITH
- Text track (text/middle): to space
- [AI assistant review] B-roll layer reads as cg_3d (0.65): clean rendered geometry and materials, near-black palette, but a generative origin cannot be excluded after TikTok re-encode
- [AI assistant review] Bottom/host layer (when present) is live action of the creator
- [AI assistant review] Tool label disagrees because the platform transcode removed noise cues; judged from picture content

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: 3D render 62%, AI-generated video 16%, film / TV footage 9% (fused_agent)
- Material: rendered by the creator
- Basis (tool measurements, not necessarily visible to the eye):
  - Rendered texture: 52% flat colour blocks, 95% of pixels use only 61 colours, 17% axis-aligned edges
  - Platform transcode (Douyin/TikTok) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: 3D render: a video model gives an approximation (see the generation units); for precise multiple angles, model in 3D and render in Blender

</details>

<details class="ref"><summary>#54 01:06.775–01:07.276 · 3D render + code / editor overlays (text labels, styled text)</summary>

![shot_054](shots/shot_054.jpg)

**Visible on screen** (check against the frames)
- Picture: Split screen. Top half: Stacked white server modules, render. Bottom half: Kallaway on camera (same studio), small white caption centred between the halves.
- Framing / light: medium close-up; centred; camera pull-out; key light frontal (from the camera side; both sides of the subject about equally bright); soft light (almost no lit / shadow edge); cool tone
- Text track (text/bottom): KITH
- Text track (text/middle): to build
- [AI assistant review] B-roll layer reads as cg_3d (0.65): clean rendered geometry and materials, near-black palette, but a generative origin cannot be excluded after TikTok re-encode
- [AI assistant review] Bottom/host layer (when present) is live action of the creator
- [AI assistant review] Tool label disagrees because the platform transcode removed noise cues; judged from picture content

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: 3D render 43%, AI-generated video 27%, film / TV footage 15% (fused_agent)
- Material: rendered by the creator
- Basis (tool measurements, not necessarily visible to the eye):
  - Low-light shot: 61% of the frame is near-black but grainy (not a solid fill), flat blocks cover only 9% of the lit part, and there is a face: the flat blocks / small palette come from crushed shadows, not counted as rendered texture
  - Photographic texture: noise σ=0.10, 59 colours, 36% flat blocks
  - Platform transcode (Douyin/TikTok) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: 3D render: a video model gives an approximation (see the generation units); for precise multiple angles, model in 3D and render in Blender

</details>

<details class="ref"><summary>#55 01:07.276–01:08.318 · 3D render + code / editor overlays (subtitles, styled text)</summary>

![shot_055](shots/shot_055.jpg)

**Visible on screen** (check against the frames)
- Picture: Split screen. Top half: Dark abstract orbital-data logo mark. Bottom half: Kallaway on camera (same studio), small white caption centred between the halves.
- Framing / light: medium close-up; centred; camera pan / track; key light frame left, three-quarter front; soft light (wide lit-to-shadow ramp); cool tone
- Text track (text/bottom): KITH
- Text track (subtitle/middle): orbital data / centers.
- [AI assistant review] B-roll layer reads as cg_3d (0.65): clean rendered geometry and materials, near-black palette, but a generative origin cannot be excluded after TikTok re-encode
- [AI assistant review] Bottom/host layer (when present) is live action of the creator
- [AI assistant review] Tool label disagrees because the platform transcode removed noise cues; judged from picture content

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: 3D render 61%, AI-generated video 16%, film / TV footage 9% (fused_agent)
- Material: rendered by the creator
- Basis (tool measurements, not necessarily visible to the eye):
  - Rendered texture: 56% flat colour blocks, 95% of pixels use only 69 colours, 26% axis-aligned edges
  - Platform transcode (Douyin/TikTok) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: 3D render: a video model gives an approximation (see the generation units); for precise multiple angles, model in 3D and render in Blender

</details>

<details class="ref"><summary>#56 01:08.318–01:10.612 · live action + code / editor overlays (subtitles, text labels); brings in real material (live footage)</summary>

![shot_056](shots/shot_056.jpg)

**Visible on screen** (check against the frames)
- Picture: Full-frame talking head: Kallaway in a black cap and black Kith tee, dark room with warm lamps, speaking to camera with hand gestures; big one-word caption at chest level.
- Acting: excited (medium) · eyes to camera, brows raised, mouth open mid-speech; delivery: fast, upbeat, emphatic on numbers
- Camera / lighting: close-up; eye level; tripod or fixed; low key (subject lit on its own, background held black); key light frontal (from the camera side; both sides of the subject about equally bright); lighting ratio about 1.1:1 (0.2 stops); soft light (wide lit-to-shadow ramp)
- Text track (text/bottom): KITH
- Text track (subtitle/middle): master / plan / summary... / is
- Text track (text/middle): is this build
- [AI assistant review] Kallaway himself on camera: real skin, hand and cap detail, natural lip sync and gestures, same room and lamp as every host shot; one-word styled caption (bold or italic serif) over the chest
- [AI assistant review] Platform re-encode only; no sign of generation artefacts

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: live action 77%, AI-generated video 7%, AI avatar (talking head) 6% (fused_agent)
- Material: the user's real material: live footage
- Basis (tool measurements, not necessarily visible to the eye):
  - Low-light shot: 65% of the frame is near-black but grainy (not a solid fill), flat blocks cover only 2% of the lit part, and there is a face: the flat blocks / small palette come from crushed shadows, not counted as rendered texture
  - Photographic texture: noise σ=0.07, 72 colours, 41% flat blocks
  - Platform transcode (Douyin/TikTok) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: Source is live action: reshoot per the shooting plan (shot size / camera setup / lighting); run rea-video plan --mode ai to remake with AI instead; real material the user must supply: live footage (whole frame)

</details>

<details class="ref"><summary>#57 01:10.612–01:13.073 · still image + pan/zoom (designed / rendered graphic) + code / editor overlays (subtitles)</summary>

![shot_057](shots/shot_057.jpg)

**Visible on screen** (check against the frames)
- Picture: Full-frame b-roll with no host on screen: Dark aerial schematic in a rounded panel, slow pan.
- Text track (subtitle/middle): the biggest / building / ever created / on Earth
- [AI assistant review] B-roll layer reads as still_motion (0.4): clean rendered geometry and materials, near-black palette, but a generative origin cannot be excluded after TikTok re-encode
- [AI assistant review] Bottom/host layer (when present) is live action of the creator
- [AI assistant review] Tool label disagrees because the platform transcode removed noise cues; judged from picture content

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: still image + pan/zoom 56%, AI-generated video 20%, 3D render 15% (fused_agent)
- Still source: graphic
- Material: rendered by the creator; real or not, to confirm: embedded video clip
- Basis (tool measurements, not necessarily visible to the eye):
  - Whole frame moves as one rigid transform (100% inliers, 0.08px residual, no local motion) → pan/zoom on a still image: zoom +0.1%/s, pan 13px/s
  - Platform transcode (Douyin/TikTok) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: Still-image move: one image + the measured zoom / pan parameters, reproduced exactly with local ffmpeg

</details>

<details class="ref"><summary>#58 01:13.073–01:16.410 · 3D render + code / editor overlays (subtitles)</summary>

![shot_058](shots/shot_058.jpg)

**Visible on screen** (check against the frames)
- Picture: Full-frame b-roll with no host on screen: Gold-cream chip floorplan in a rounded panel, slow move.
- Framing / light: medium close-up; centred; camera pan / track; key light frontal (from the camera side; both sides of the subject about equally bright); soft light (wide lit-to-shadow ramp); neutral tone
- Text track (subtitle/middle):  50 times / 50 times / the existing / chip supply
- [AI assistant review] B-roll layer reads as still_motion (0.4): clean rendered geometry and materials, near-black palette, but a generative origin cannot be excluded after TikTok re-encode
- [AI assistant review] Bottom/host layer (when present) is live action of the creator
- [AI assistant review] Tool label disagrees because the platform transcode removed noise cues; judged from picture content

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: 3D render 59%, code / template render 15%, AI-generated video 11% (fused_agent)
- Material: rendered by the creator
- Basis (tool measurements, not necessarily visible to the eye):
  - Rendered texture: 35% flat colour blocks, 95% of pixels use only 36 colours, 14% axis-aligned edges
  - Platform transcode (Douyin/TikTok) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: 3D render: a video model gives an approximation (see the generation units); for precise multiple angles, model in 3D and render in Blender

</details>

<details class="ref"><summary>#59 01:16.410–01:16.952 · 3D render + code / editor overlays (text labels)</summary>

![shot_059](shots/shot_059.jpg)

**Visible on screen** (check against the frames)
- Picture: Full-frame b-roll with no host on screen: Dense rows of server racks in a rounded panel.
- Framing / light: medium close-up; centred; camera pan / track; key light frontal (from the camera side; both sides of the subject about equally bright); soft light (almost no lit / shadow edge); cool tone
- Text track (text/middle): to send
- [AI assistant review] B-roll layer reads as cg_3d (0.65): clean rendered geometry and materials, near-black palette, but a generative origin cannot be excluded after TikTok re-encode
- [AI assistant review] Bottom/host layer (when present) is live action of the creator
- [AI assistant review] Tool label disagrees because the platform transcode removed noise cues; judged from picture content

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: 3D render 63%, AI-generated video 15%, film / TV footage 9% (fused_agent)
- Material: rendered by the creator
- Basis (tool measurements, not necessarily visible to the eye):
  - Rendered texture: 27% flat colour blocks, 95% of pixels use only 14 colours, 11% axis-aligned edges
  - Platform transcode (Douyin/TikTok) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: 3D render: a video model gives an approximation (see the generation units); for precise multiple angles, model in 3D and render in Blender

</details>

<details class="ref"><summary>#60 01:16.952–01:17.786 · 3D render + code / editor overlays (text labels)</summary>

![shot_060](shots/shot_060.jpg)

**Visible on screen** (check against the frames)
- Picture: Full-frame b-roll with no host on screen: Dark stacked server tray, rounded panel.
- Framing / light: medium close-up; centred; camera pan / track; key light frontal (from the camera side; both sides of the subject about equally bright); soft light (almost no lit / shadow edge); cool tone
- Text track (text/middle): billions of
- [AI assistant review] B-roll layer reads as cg_3d (0.65): clean rendered geometry and materials, near-black palette, but a generative origin cannot be excluded after TikTok re-encode
- [AI assistant review] Bottom/host layer (when present) is live action of the creator
- [AI assistant review] Tool label disagrees because the platform transcode removed noise cues; judged from picture content

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: 3D render 45%, AI-generated video 29%, still image + pan/zoom 10% (fused_agent)
- Material: rendered by the creator
- Basis (tool measurements, not necessarily visible to the eye):
  - Whole frame moves as one rigid transform (97% inliers, 0.09px residual, no local motion) → pan/zoom on a still image: zoom -0.1%/s, pan 10px/s
  - Rendered texture: 51% flat colour blocks, 95% of pixels use only 10 colours, 8% axis-aligned edges
  - Platform transcode (Douyin/TikTok) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: 3D render: a video model gives an approximation (see the generation units); for precise multiple angles, model in 3D and render in Blender

</details>

<details class="ref"><summary>#61 01:17.786–01:19.413 · 3D render + code / editor overlays (subtitles)</summary>

![shot_061](shots/shot_061.jpg)

**Visible on screen** (check against the frames)
- Picture: Full-frame b-roll with no host on screen: Rack equipment close-up, rounded panel.
- Framing / light: medium close-up; right of centre; camera push-in; key light frame right, three-quarter front; medium-soft; cool tone
- Text track (subtitle/middle): Al chips / into space
- [AI assistant review] B-roll layer reads as cg_3d (0.65): clean rendered geometry and materials, near-black palette, but a generative origin cannot be excluded after TikTok re-encode
- [AI assistant review] Bottom/host layer (when present) is live action of the creator
- [AI assistant review] Tool label disagrees because the platform transcode removed noise cues; judged from picture content

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: 3D render 65%, AI-generated video 14%, film / TV footage 8% (fused_agent)
- Material: rendered by the creator
- Basis (tool measurements, not necessarily visible to the eye):
  - Rendered texture: 39% flat colour blocks, 95% of pixels use only 15 colours, 10% axis-aligned edges
  - Platform transcode (Douyin/TikTok) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: 3D render: a video model gives an approximation (see the generation units); for precise multiple angles, model in 3D and render in Blender

</details>

<details class="ref"><summary>#62 01:19.413–01:21.039 · 3D render + code / editor overlays (subtitles)</summary>

![shot_062](shots/shot_062.jpg)

**Visible on screen** (check against the frames)
- Picture: Full-frame b-roll with no host on screen: White floating slabs (data-centre modules) on black.
- Framing / light: medium close-up; centred; camera push-in; key light frontal (from the camera side; both sides of the subject about equally bright); soft light (almost no lit / shadow edge); cool tone
- Text track (subtitle/middle): to create / floating data / centers / that power
- [AI assistant review] B-roll layer reads as cg_3d (0.65): clean rendered geometry and materials, near-black palette, but a generative origin cannot be excluded after TikTok re-encode
- [AI assistant review] Bottom/host layer (when present) is live action of the creator
- [AI assistant review] Tool label disagrees because the platform transcode removed noise cues; judged from picture content

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: 3D render 56%, code / template render 18%, AI-generated video 11% (fused_agent)
- Material: rendered by the creator
- Basis (tool measurements, not necessarily visible to the eye):
  - The picture is saturated glow on a dark ground with almost no material texture (6% fine-texture pixels; footage, AI and 3D renders keep fabric / skin / noise texture): vector / gradient graphics drawn by code
  - Rendered texture: 87% flat colour blocks, 95% of pixels use only 4 colours, 12% axis-aligned edges
  - Platform transcode (Douyin/TikTok) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: 3D render: a video model gives an approximation (see the generation units); for precise multiple angles, model in 3D and render in Blender

</details>

<details class="ref"><summary>#63 01:21.039–01:21.707 · 3D render + code / editor overlays (text labels)</summary>

![shot_063](shots/shot_063.jpg)

**Visible on screen** (check against the frames)
- Picture: Full-frame b-roll with no host on screen: Server modules in a dark frame, push.
- Framing / light: medium shot; centred; camera pull-out; key light frame left (side light); soft light (wide lit-to-shadow ramp); cool tone
- Text track (text/middle): Al for
- [AI assistant review] B-roll layer reads as cg_3d (0.65): clean rendered geometry and materials, near-black palette, but a generative origin cannot be excluded after TikTok re-encode
- [AI assistant review] Bottom/host layer (when present) is live action of the creator
- [AI assistant review] Tool label disagrees because the platform transcode removed noise cues; judged from picture content

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: 3D render 65%, AI-generated video 13%, film / TV footage 8% (fused_agent)
- Material: rendered by the creator
- Basis (tool measurements, not necessarily visible to the eye):
  - Rendered texture: 55% flat colour blocks, 95% of pixels use only 14 colours, 14% axis-aligned edges
  - Platform transcode (Douyin/TikTok) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: 3D render: a video model gives an approximation (see the generation units); for precise multiple angles, model in 3D and render in Blender

</details>

<details class="ref"><summary>#64 01:21.707–01:22.666 · 3D render + code / editor overlays (text labels, styled text)</summary>

![shot_064](shots/shot_064.jpg)

**Visible on screen** (check against the frames)
- Picture: Full-frame b-roll with no host on screen: A single satellite-like pole/panel in black space.
- Framing / light: medium close-up; centred; camera pan / track; key light frontal (from the camera side; both sides of the subject about equally bright); hard light (sharp shadow edge); cool tone
- Text track (text/bottom): KITH
- Text track (text/middle): the world.
- Text track (text/middle): Never bet
- [AI assistant review] B-roll layer reads as cg_3d (0.65): clean rendered geometry and materials, near-black palette, but a generative origin cannot be excluded after TikTok re-encode
- [AI assistant review] Bottom/host layer (when present) is live action of the creator
- [AI assistant review] Tool label disagrees because the platform transcode removed noise cues; judged from picture content

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: 3D render 62%, code / template render 19%, AI-generated video 6% (fused_agent)
- Material: rendered by the creator
- Basis (tool measurements, not necessarily visible to the eye):
  - The picture is saturated glow on a dark ground with almost no material texture (6% fine-texture pixels; footage, AI and 3D renders keep fabric / skin / noise texture): vector / gradient graphics drawn by code
  - Rendered texture: 86% flat colour blocks, 95% of pixels use only 7 colours, 56% axis-aligned edges
  - Platform transcode (Douyin/TikTok) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: 3D render: a video model gives an approximation (see the generation units); for precise multiple angles, model in 3D and render in Blender

</details>

<details class="ref"><summary>#65 01:22.666–01:23.959 · live action + code / editor overlays (text labels, styled text); brings in real material (live footage)</summary>

![shot_065](shots/shot_065.jpg)

**Visible on screen** (check against the frames)
- Picture: Full-frame talking head: Kallaway in a black cap and black Kith tee, dark room with warm lamps, speaking to camera with hand gestures; big one-word caption at chest level.
- Acting: excited (medium) · eyes to camera, brows raised, mouth open mid-speech; delivery: fast, upbeat, emphatic on numbers
- Camera / lighting: close-up; eye level; tripod or fixed; low key (subject lit on its own, background held black); key light frontal (from the camera side; both sides of the subject about equally bright); lighting ratio about 1.1:1 (0.1 stops); soft light (almost no lit / shadow edge)
- Text track (text/bottom): KITH
- Text track (text/middle): against Elon.
- [AI assistant review] Kallaway himself on camera: real skin, hand and cap detail, natural lip sync and gestures, same room and lamp as every host shot; one-word styled caption (bold or italic serif) over the chest
- [AI assistant review] Platform re-encode only; no sign of generation artefacts

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: live action 74%, AI-generated video 6%, AI avatar (talking head) 6% (fused_agent)
- Material: the user's real material: live footage
- Basis (tool measurements, not necessarily visible to the eye):
  - A face covers 14% of the frame and appears in 100% of sampled frames: a close-up of a person, flat colour blocks mostly come from walls / clothing, rendered-texture cues down-weighted
  - Photographic texture: noise σ=0.06, 76 colours, 44% flat blocks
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
