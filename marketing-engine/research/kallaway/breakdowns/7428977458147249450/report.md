# How this video was made: 7428977458147249450.mp4

**In one line**: Kallaway explains how Icon 3D-prints affordable homes, ending with the $25 per square foot and $99,000 numbers and a NASA Mars twist; the top half shows archviz renders and press footage while he talk
**How it was made**: Mixed production: 3D render 59% + live action 22% + screen recording / screenshot 9% + code / template render 6% + AI-generated video 4%

- 1:00 · vertical 9:16 · 58 shots, 1.0s each on average
- Confidence 60%, based on: tool measurements + AI assistant reviewed 58 shots
- ⚠️ 37 points are uncertain, see “Open questions”

![storyboard](storyboard.jpg)

# Part one · Breakdown: how this video is built

## What makes it work

- **The hook**: 0.0-2.8 s: he opens on 'This company 3D printed an entire neighborhood' with a printed wall on screen at frame 1, a red 'FUTURE OF HOMEBUILDING' label by 0.5 s and 4 shots in 3 s.
- 0.0 s: physical object on screen with the claim spoken in plain words, so the topic is clear in under 3 s.
- 6.2 / 11.2 / 25.1 / 38.3 / 52.9 s: five full-frame 'But / wild / matters / one more thing' rehooks, each with a glowing keyword, restart attention every 8-14 s.
- 45-51 s: payoff numbers ($25/ft2, 8x lower than California, $99,000) held back to the last quarter.
- 55-60 s: Mars/NASA twist and a joke line end the video with no CTA.

## Production pipeline at a glance

| Stage | What this video uses | Remake approach |
|---|---|---|
| **Base picture** | 3D render 37 shots (59%), live action 13 shots (22%), screen recording / screenshot 3 shots (9%), code / template render 1 shot (6%), AI-generated video 4 shots (4%); includes real material in 16 shots (32%) | filmed in 1 scene; AI in 16 generations; screen recording / motion graphics in code |
| **Packaging** | styled text ×1 (tilted, pop-in entrance): "NASA"; text label ×79: "HO", "FUTUREOF", "All those hous", "were printed", "3D PRINTING", "AFFORDABLE HOM" …; SFX hits on: text label in ×1, cut ×1 | export `packaging/overlays.ass` for timeline alignment |
| **Sound** | voice（TTS voice-over）, music (81 BPM, to confirm), 5 sound effects | voice: TTS voice-over; music: find a track with the same tempo and mood; effects: add from a library at the listed times |

## Content and structure

**Narrative line**

Keep this line in a remake: same order, same job at each step, with the point refilled from your own cases, numbers and material, so it is more than a change of subject.

| Time | Shots | Job | What it says |
|---|---|---|---|
| 0.0–2.8s | #1–#3 | grab attention | Open on the physical object: a printed wall. → Show the machine doing the thing. → Scale: an entire neighbourhood. |
| 2.8–6.2s | #4, #5 | set the scene | Scale proof: rows of houses. → Name the technology and the benefit (affordable). |
| 6.2–6.8s | #6 | turn | Rehook: 'but get this'. |
| 6.8–8.7s | #7, #8 | add information | Show the printed walls on a real site. → Wild shapes only printing makes cheap. |
| 8.7–9.6s | #9 | show evidence | Hundreds of designs. |
| 9.6–11.2s | #10–#13 | add information | Design freedom example. → Beautiful interiors, affordable. → Same. → Lifestyle render ('to build'). |
| 11.2–13.8s | #14–#16 | set the scene | Setup for the company name. → Name the company: ICON. → Lead into the two robots. |
| 13.8–21.9s | #17–#24 | add information | Show the designers. → Design process. → Robot 1: Vulcan. → Robot 2: Phoenix. → Hand-off to the feature. → (… 8 points, each shot in the shot list) |
| 21.9–25.1s | #25–#27 | show evidence | Engineering detail. → Lays a foundation. → Concrete number: 24 hours. |
| 25.1–26.0s | #28 | turn | Rehook: 'but here's where it gets wild'. |
| 26.0–30.5s | #29, #30 | add information | Second product: Vitruvius AI architect. → How you use it: type a prompt. |
| 30.5–32.3s | #31–#33 | show evidence | Output of the prompt. → Output. |
| 32.3–32.8s | #34 | add information | Bridge to custom build. |
| 32.8–38.3s | #35–#37 | show evidence | Hundreds of unique designs. → Catalogue in the product. → Customisation nearly endless. |
| 38.3–40.2s | #38 | turn | Rehook: 'but here's why this all really matters'. |
| 40.2–44.4s | #39–#42 | add information | Companies like Icon at scale. → Housing crisis stake. → Bridge to the cost claim. |
| 44.4–49.0s | #43–#45 | show evidence | The number: $25 per square foot. → Same number held. → Compare to California: 8x lower. |
| 49.0–52.9s | #46–#51 | deliver the conclusion | Design concepts on screen. → Design concepts. → Price payoff: under $99,000. |
| 52.9–53.7s | #52 | turn | Rehook: 'and one more thing'. |
| 53.7–58.3s | #53–#56 | show evidence | Mars: NASA test structures. → Mars habitat interior. → Mars habitat. |
| 58.3–60.4s | #57, #58 | deliver the conclusion | 2 bed 2 bath looks sweet. → Closing image and joke line. |

**Script** (local speech recognition, unchecked; trust on-screen subtitles for names and homophones)

| Time | Who | Line | Delivery |
|---|---|---|---|
| 0.0–5.4s | narration | This company 3D printed an entire neighborhood, all those houses were printed with those giant machines, | measured: rate normal (3.0 words/s), wide pitch movement, higher than this speaker's other lines |
| 5.4–7.4s | narration | but get this because they're printed, | fast, upbeat explainer, pitch rises on the stress word; measured: rate normal (3.1 words/s) |
| 7.4–17.2s | narration | people can design wild looking homes that are actually affordable to build the company behind this is called I and to build their homes they designed two state of the art robots the Vulcan. | measured: rate fast (3.5 words/s), wide pitch movement, higher than this speaker's other lines |
| 17.2–20.9s | narration | And the Phoenix Now the Phoenix is an insane feat of engineering, | measured: rate normal (3.3 words/s), wide pitch movement |
| 20.9–25.3s | narration | it's a multistory crane that can lay an entire home foundation in just 24 hours, | measured: rate fast (3.4 words/s) |
| 25.3–29.3s | narration | but here's where it gets wild icon also built Viruvius, an AI architect. | measured: rate normal (3.2 words/s), wide pitch movement |
| 29.4–55.4s | narration | You just type in what kind of house you want bedrooms bathroom style and it helps you custom build your dream home they have hundreds of unique designs and the customization is nearly endless but here | measured: rate fast (3.5 words/s), wide pitch movement |
| 55.5–60.4s | narration | To build test structures for Mars and not going to lie that Mars2 bed2 bath is looking pretty sweet. | measured: rate fast (3.9 words/s) |

## Shot list

| # | Frame | Time | What it says | Picture | Camera | Made with |
|---|---|---|---|---|---|---|
| 1 | ![#1](shots/shot_001_first.jpg) | 0:00.0 · 0.5s | grab attention: Open on the physical object: a printed wall. | Close-up of layered concrete wall being extruded under a pri… | smooth move | 3D render |
| 2 | ![#2](shots/shot_002_first.jpg) | 0:00.5 · 1.1s | grab attention: Show the machine doing the thing. | Printer head over a grey layered wall, trees and sky; push i… | smooth move | 3D render |
| 3 | ![#3](shots/shot_003_first.jpg) | 0:01.6 · 1.2s | grab attention: Scale: an entire neighbourhood. | Aerial render of a neighbourhood of white and tan roofs. | smooth move | 3D render |
| 4 | ![#4](shots/shot_004_first.jpg) | 0:02.8 · 0.8s | set the scene: Scale proof: rows of houses. | Aerial render of a dense suburb; circular face inset of Kall… | smooth move | 3D render |
| 5 | ![#5](shots/shot_005_first.jpg) | 0:03.6 · 2.5s | set the scene: Name the technology and the benefit (affordab… | Concrete boom pump printing a rounded beige house; label '3D… | smooth move | 3D render |
| 6 | ![#6](shots/shot_006_first.jpg) | 0:06.2 · 0.6s | turn: Rehook: 'but get this'. | Full-frame talking head, big white glow word 'But' then 'thi… | smooth move | live action |
| 7 | ![#7](shots/shot_007_first.jpg) | 0:06.8 · 0.8s | add information: Show the printed walls on a real site. | Aerial of printed grey walls with tiny workers. | smooth move | AI-generated video |
| 8 | ![#8](shots/shot_008_first.jpg) | 0:07.6 · 1.1s | add information: Wild shapes only printing makes cheap. | White clay-like dome house models rotating. | static (subject moves) | 3D render |
| 9 | ![#9](shots/shot_009_first.jpg) | 0:08.7 · 0.9s | show evidence: Hundreds of designs. | Grid of many house models on white ground, camera pans. | handheld shake | 3D render |
| 10 | ![#10](shots/shot_010_first.jpg) | 0:09.6 · 0.8s | add information: Design freedom example. | White dome homes cluster, slow push. | smooth move | 3D render |
| 11 | ![#11](shots/shot_011_first.jpg) | 0:10.3 · 0.2s | add information: Beautiful interiors, affordable. | Wood-ceiling open-plan interior render. | smooth move | 3D render |
| 12 | ![#12](shots/shot_012_first.jpg) | 0:10.6 · 0.2s | add information: Same. | Warm kitchen interior render, two people at an island. | static (subject moves) | 3D render |
| 13 | ![#13](shots/shot_013_first.jpg) | 0:10.8 · 0.4s | add information: Lifestyle render ('to build'). | Porch with two people at a table, garden. | smooth move | 3D render |
| 14 | ![#14](shots/shot_014_first.jpg) | 0:11.2 · 0.8s | set the scene: Setup for the company name. | Full-frame talking head; white words 'The... behind... this'… | smooth move | live action |
| 15 | ![#15](shots/shot_015_first.jpg) | 0:12.0 · 1.1s | set the scene: Name the company: ICON. | Wide render of a printer building a grey house on a lawn; IC… | smooth move | 3D render |
| 16 | ![#16](shots/shot_016_first.jpg) | 0:13.1 · 0.7s | set the scene: Lead into the two robots. | Full-frame talking head, gold caption 'And to build their ho… | smooth move | live action |
| 17 | ![#17](shots/shot_017_first.jpg) | 0:13.8 · 1.2s | add information: Show the designers. | Man in dark hoodie sketching on a tablet in front of a white… | smooth move | live action |
| 18 | ![#18](shots/shot_018_first.jpg) | 0:15.0 · 1.4s | add information: Design process. | Grid of technical robot concept sketches, slow zoom. | smooth move | 3D render |
| 19 | ![#19](shots/shot_019_first.jpg) | 0:16.4 · 0.8s | add information: Robot 1: Vulcan. | White Vulcan printer on a slab, ICON mark; huge white 'VULCA… | smooth move | 3D render |
| 20 | ![#20](shots/shot_020_first.jpg) | 0:17.2 · 0.8s | add information: Robot 2: Phoenix. | Phoenix robot arm over a round concrete base, sky; huge whit… | smooth move | 3D render |
| 21 | ![#21](shots/shot_021_first.jpg) | 0:18.1 · 0.7s | add information: Hand-off to the feature. | Full-frame talking head, gold caption 'Now the Phoenix'. | smooth move | live action |
| 22 | ![#22](shots/shot_022_first.jpg) | 0:18.7 · 1.3s | add information: Mobility of the machine. | Truck carrying the printer along a road past hills; rounded … | smooth move | 3D render |
| 23 | ![#23](shots/shot_023_first.jpg) | 0:20.0 · 1.0s | add information: Foundation work. | Printer on a freshly graded lot, house walls behind. | smooth move | 3D render |
| 24 | ![#24](shots/shot_024_first.jpg) | 0:21.0 · 0.9s | add information: Multi-story crane. | Multi-storey crane boom against clouds, push in. | smooth move | 3D render |
| 25 | ![#25](shots/shot_025_first.jpg) | 0:21.9 · 1.2s | show evidence: Engineering detail. | Close-up of robot arm joint and printed layers, sky. | smooth move | 3D render |
| 26 | ![#26](shots/shot_026_first.jpg) | 0:23.1 · 0.9s | show evidence: Lays a foundation. | Phoenix arm laying a round foundation. | smooth move | 3D render |
| 27 | ![#27](shots/shot_027_first.jpg) | 0:24.0 · 1.1s | show evidence: Concrete number: 24 hours. | Site shot of foundation with huge '24 HOURS' title. | smooth move | 3D render |
| 28 | ![#28](shots/shot_028_first.jpg) | 0:25.1 · 0.9s | turn: Rehook: 'but here's where it gets wild'. | Full-frame talking head; white words 'But' then 'wild...'. | smooth move | live action |
| 29 | ![#29](shots/shot_029_first.jpg) | 0:26.0 · 3.3s | add information: Second product: Vitruvius AI architect. | Black screen, ICON logo, then glowing ring animation resolvi… | static (subject moves) | code / template render |
| 30 | ![#30](shots/shot_030_first.jpg) | 0:29.3 · 1.2s | add information: How you use it: type a prompt. | Dark UI with a search box typing 'mid century modern home'; … | static (subject moves) | screen recording / screenshot |
| 31 | ![#31](shots/shot_031_first.jpg) | 0:30.5 · 0.5s | show evidence: Output of the prompt. | AI-generated mid-century house exterior in forest, ICON / VI… | static (subject moves) | AI-generated video |
| 32 | ![#32](shots/shot_032_first.jpg) | 0:30.9 · 0.8s | show evidence: Output. | AI-generated wood-and-glass living room, watermark. | smooth move | AI-generated video |
| 33 | ![#33](shots/shot_033_first.jpg) | 0:31.8 · 0.5s | show evidence: Output. | AI-generated interior with wood cabinets and glass door, pus… | static (subject moves) | AI-generated video |
| 34 | ![#34](shots/shot_034_first.jpg) | 0:32.3 · 0.5s | add information: Bridge to custom build. | Full-frame talking head, gold caption 'and it helps you'. | smooth move | live action |
| 35 | ![#35](shots/shot_035_first.jpg) | 0:32.8 · 3.5s | show evidence: Hundreds of unique designs. | Curved modern house renders zooming out into a mosaic of hun… | smooth move | screen recording / screenshot |
| 36 | ![#36](shots/shot_036_first.jpg) | 0:36.2 · 1.0s | show evidence: Catalogue in the product. | Vitruvius UI grid of design cards, scrolling. | smooth move | screen recording / screenshot |
| 37 | ![#37](shots/shot_037_first.jpg) | 0:37.2 · 1.1s | show evidence: Customisation nearly endless. | Library of models on white morphing into a coloured floor pl… | static (subject moves) | 3D render |
| 38 | ![#38](shots/shot_038_first.jpg) | 0:38.3 · 1.9s | turn: Rehook: 'but here's why this all really matters'. | Full-frame talking head; white words 'But why all matters...… | smooth move | live action |
| 39 | ![#39](shots/shot_039_first.jpg) | 0:40.2 · 1.0s | add information: Companies like Icon at scale. | Aerial render of a planned community with roads and greenery… | smooth move | 3D render |
| 40 | ![#40](shots/shot_040_first.jpg) | 0:41.2 · 0.8s | add information: Housing crisis stake. | Row of tents under a utility pole in an encampment (real pho… | smooth move | live action |
| 41 | ![#41](shots/shot_041_first.jpg) | 0:42.0 · 1.0s | add information: Housing crisis stake. | Dense informal settlement along a river, sunny. | smooth move | live action |
| 42 | ![#42](shots/shot_042_first.jpg) | 0:43.0 · 1.4s | add information: Bridge to the cost claim. | Full-frame talking head; white words 'construction costs'. | smooth move | live action |
| 43 | ![#43](shots/shot_043_first.jpg) | 0:44.4 · 1.0s | show evidence: The number: $25 per square foot. | Printer nozzle against sky; huge '$25' wipes in. | smooth move | 3D render |
| 44 | ![#44](shots/shot_044_first.jpg) | 0:45.4 · 1.4s | show evidence: Same number held. | Nozzle extruding a wall; '$25/FT2' label. | static (subject moves) | 3D render |
| 45 | ![#45](shots/shot_045_first.jpg) | 0:46.8 · 2.2s | show evidence: Compare to California: 8x lower. | Full-frame talking head; big '8X LOWER' then white script 'C… | smooth move | live action |
| 46 | ![#46](shots/shot_046_first.jpg) | 0:49.0 · 0.7s | deliver the conclusion: Design concepts on screen. | Brown curved house with wooden roof on a lawn, push. | smooth move | 3D render |
| 47 | ![#47](shots/shot_047_first.jpg) | 0:49.6 · 0.7s | deliver the conclusion: Design concepts. | Aerial villa with pool and solar roof. | smooth move | 3D render |
| 48 | ![#48](shots/shot_048_first.jpg) | 0:50.3 · 0.7s | deliver the conclusion: Design concepts. | White interior with shelves and wall cavity. | smooth move | 3D render |
| 49 | ![#49](shots/shot_049_first.jpg) | 0:51.0 · 0.7s | deliver the conclusion: Price payoff: under $99,000. | Modern flat-roof house with louvres and garden; caption '$99… | smooth move | 3D render |
| 50 | ![#50](shots/shot_050_first.jpg) | 0:51.6 · 0.7s | deliver the conclusion: Design concepts. | White ribbed-wall house with child and dog (designer credit … | smooth move | 3D render |
| 51 | ![#51](shots/shot_051_first.jpg) | 0:52.3 · 0.6s | deliver the conclusion: Design concepts. | Desert village render with pools and terracotta houses. | smooth move | 3D render |
| 52 | ![#52](shots/shot_052_first.jpg) | 0:52.9 · 0.8s | turn: Rehook: 'and one more thing'. | Full-frame talking head; white words 'and ... thing', finger… | smooth move | live action |
| 53 | ![#53](shots/shot_053_first.jpg) | 0:53.7 · 1.7s | show evidence: Mars: NASA test structures. | Green-lit NASA lab with US flag and a gantry over a print be… | smooth move | 3D render |
| 54 | ![#54](shots/shot_054_first.jpg) | 0:55.4 · 1.3s | show evidence: Mars habitat interior. | Futuristic interior with glass blocks and glowing screens. | smooth move | 3D render |
| 55 | ![#55](shots/shot_055_first.jpg) | 0:56.6 · 0.7s | show evidence: Mars habitat. | Mars habitat living area, blue strip lights; watermark 'Conc… | smooth move | 3D render |
| 56 | ![#56](shots/shot_056_first.jpg) | 0:57.3 · 1.0s | show evidence: Mars habitat. | Open-plan habitat with white units and light panels. | smooth move | 3D render |
| 57 | ![#57](shots/shot_057_first.jpg) | 0:58.3 · 1.3s | deliver the conclusion: 2 bed 2 bath looks sweet. | Habitat work area with glowing rings, desks and screens. | smooth move | 3D render |
| 58 | ![#58](shots/shot_058_first.jpg) | 0:59.6 · 0.8s | deliver the conclusion: Closing image and joke line. | NASA logo on a lab wall behind glass panels; holds to the en… | smooth move | 3D render |

## Cast, scenes and props

- **Visual style**: Vertical split screen: archviz CG and press footage over a 3-point-lit talking head; gold serif captions, red keyword boxes; render medium for b-roll, optical for A-roll.

| Id | Name | Kind | Look | Role | Voice | Shots |
|---|---|---|---|---|---|---|
| A | Kane Kallaway | person | Dark baseball cap, black hoodie, short dark hair, stubble; sits centred in a dim studio with shelves and a vertical LED tube. | Presenter | Own voice, fast energetic male explainer (not TTS: the tool's 'female-leaning TT | #1–#58 |

- Character consistency: Kane Kallaway appear across multiple shots; lock an anchor image first and feed it as reference in later shots

**Scenes**

| Scene | Where | When | Set / light | Shots |
|---|---|---|---|---|
| S1 | Home studio | night | Dark wall with window blinds, shelves with lamps, blue floor glow, vertical white LED tube | #1–#58 |

**Props / products / logos**

- ICON Vulcan and Phoenix printers (shots #1, #2, #5, #15, #19, #20, #22–#26, #43, #44): company renders
- Vitruvius AI UI (shots #29, #30, #35, #36): screen recording

## Camera and lighting

- Framing: shot size close-up 78%, medium close-up 22%; camera angle eye level; subject is a face (shot size from face height)
- Camera: moving camera (gimbal / handheld pan) 100%; typical move push-in
- Lighting: Single soft key from the front, low fill, practical LED tube and lamps behind; teal-blue shadows. (image reading; pixel measurements in the fold below)
- Grade: natural (close to the original colours); normal saturation, normal contrast, normal blacks, overall neutral
- Format: talking head (face as subject 100%, objects / hands as subject 0%, handheld 100%); image readers: Talking-head explainer with a b-roll news story, not a voice-over: the voice is Kallaway's own, on camera.

<details class="ref"><summary>Per-item measurements and image readings (22)</summary>

| Aspect | Item | Verdict | Sources |
|---|---|---|---|
| Framing | shot size | close-up | measured; agent review: close-up (head and chest) |
| Framing | camera angle | eye level | agent review |
| Framing | composition | centred, head at top third of the cropped half; lower half of the frame is the subtitle zone; vertical 9:16 | agent review |
| Camera | camera support | tripod or fixed mount | measured: moving camera (gimbal / handheld pan); agent review |
| Camera | lens | mirrorless camera, portrait-length lens (shallow depth of field, mild compression) | agent review |
| Camera | speed | normal | agent review |
| Camera | set-ups / locations | One locked-off set, vertical 9:16, Kallaway centred in a dark home-studio set; no camera movement; punch-in crop for the full-frame rehook shots. | agent review |
| Camera | likely gear | Mirrorless camera with portrait lens on a tripod; wireless lav mic. | agent review |
| Lighting | location | indoor, night/dim, home studio set (shelves with lamps, window blinds, blue LED glow at desk level) | agent review |
| Lighting | key light | front, slightly above eye level, softbox-style | agent review |
| Lighting | soft / hard | soft light (wide lit-to-shadow ramp) | measured; agent review: soft |
| Lighting | fill | low; shadows fall off to near black | agent review |
| Lighting | rim / backlight | warm orange edge from the set's practicals plus a vertical white LED tube behind right shoulder | agent review |
| Lighting | catchlight | window-style soft catchlight in both eyes | agent review |
| Lighting | practicals | vertical LED tube (right), small lamps on shelves, blue under-desk glow | agent review |
| Lighting | colour temperature | warm (about 3000–4000K) | measured; agent review: mixed: warm skin, cool blue background |
| Lighting | lighting set-up | single soft key from front plus background practicals | agent review |
| Lighting | overall lighting | Single soft key from the front, low fill, practical LED tube and lamps behind; teal-blue shadows. | agent review |
| Grade | colour grade | natural (close to the original colours) | measured; agent review: dark, teal-blue shadows, warm skin, lifted contrast |
| Grade | overall grade | Dark teal-blue shadows, warm skin, moderate contrast. | agent review |
| Editing | editing style | Split screen (b-roll top ~45%, speaker bottom ~55%) for 77% of the time; 10 full-frame punch-in cuts on rehook lines carry large white glow keywords; gold serif word-by-word captions on the split; red-box keyword labels and oversized white labels on the b-roll; b-roll changes about every 0.9 s. | agent review |
| Format | video format | Talking-head explainer with a b-roll news story, not a voice-over: the voice is Kallaway's own, on camera. | measured: talking head; agent review |

- Note: lighting ratio, soft / hard, colour temperature and shot size are measured on the subject's pixels (the face when there is one, otherwise the in-focus region, which is an estimate); platform transcodes crush the shadows, so hardness and fill read conservative; camera angle, light source, catchlight and rim light follow the image readers. Where measurement and readers disagree, both are listed.

</details>

## Packaging layer (subtitles / styled text / stickers / sound-effect hits)

- styled text ×1 (tilted, pop-in entrance): "NASA"
- text label ×79: "HO", "FUTUREOF", "All those hous", "were printed", "3D PRINTING", "AFFORDABLE HOM" …
- SFX hits on: text label in ×1, cut ×1

<details class="ref"><summary>text timeline (80 rows)</summary>

| Time | Kind | Text | Style | In / out | SFX |
|---|---|---|---|---|---|
| 0.00–0.10s | text label | HO | yellow text, keywords highlighted in red, bold, line height 4.1% (about 78px) | hard out | — |
| 2.30–2.80s | text label | FUTUREOF | white text, bold, line height 4.0% (about 76px) | hard out | — |
| 3.00–3.20s | text label | All those houses | yellow text, orange outline, red box, line height 2.8% (about 54px) | hard in / hard out | — |
| 3.50–4.40s | text label | were printed | yellow text, orange outline, red box, line height 2.8% (about 53px) | hard out | — |
| 3.50–6.20s | text label | 3D PRINTING | white text, red box, bold, line height 3.8% (about 72px) | fade in / hard out | — |
| 3.50–6.20s | text label | AFFORDABLE HOMES | yellow text, red box, bold, line height 2.5% (about 48px) | fade in / hard out | — |
| 4.40–5.00s | text label | with those | yellow text, orange outline, red box, line height 2.9% (about 55px) | hard in / slide out | — |
| 5.00–6.20s | text label | giant machines. | yellow text, orange outline, red box, line height 3.1% (about 59px) | hard out | — |
| 6.50–6.80s | text label | this... | grey text, grey outline, keywords highlighted in white, line height 7.3% (about 141px) | hard in / hard out | — |
| 6.80–7.20s | text label | printed, | yellow text, orange outline, line height 2.9% (about 55px) | hard in / hard out | — |
| 7.50–8.40s | text label | people can design | yellow text, brown outline, keywords highlighted in black, line height 3.2% (about 61px) | hard out | — |
| 8.40–8.80s | text label | wild | yellow text, orange outline, line height 3.0% (about 59px) | — | — |
| 8.90–9.10s | text label | looking homes | yellow text, brown outline, line height 3.0% (about 59px) | fade in / hard out | — |
| 9.50–10.30s | text label | actually | yellow text, orange outline, line height 3.0% (about 57px) | hard out | — |
| 10.30–10.80s | text label | affordable | yellow text, orange outline, line height 3.0% (about 59px) | hard in | — |
| 11.00–11.10s | text label | The | grey text, black outline, keywords highlighted in white, line height 7.1% (about 137px) | hard in / hard out | — |
| 11.50–11.80s | text label | behind | white text, grey outline, line height 6.0% (about 116px) | hard in / hard out | — |
| 12.10–12.60s | text label | Icon. | yellow text, orange outline, line height 3.1% (about 60px) | hard out | — |
| 13.10–13.80s | text label | their homes, | yellow text, orange outline, line height 3.3% (about 63px) | hard out | — |
| 13.80–14.50s | text label | they designed | yellow text, orange outline, line height 3.2% (about 61px) | hard in / hard out | — |
| 14.50–15.00s | text label | two | yellow text, line height 2.7% (about 52px) | hard in | — |
| 15.00–15.80s | text label | state-of-the-art | yellow text, orange outline, line height 2.5% (about 49px) | hard in / hard out | — |
| 15.80–16.40s | text label | robots. | yellow text, orange outline, line height 2.9% (about 55px) | hard out | — |
| 16.40–16.70s | text label | VULCAN | white text, keywords highlighted in grey, bold, line height 7.0% (about 135px) | hard in / slide out | — |
| 16.50–16.70s | text label | The Vulcan | yellow text, orange outline, line height 3.0% (about 59px) | hard in / shrink out | — |
| 17.00–18.10s | text label | PHOENIX | white text, black outline, bold, line height 6.0% (about 116px) | hard out | — |
| 17.00–18.10s | text label | and the Phoenix. | yellow text, orange outline, line height 2.5% (about 48px) | hard out | — |
| 17.90–18.10s | text label | Now the Phoenix | yellow text, orange outline, line height 2.8% (about 54px) | hard in / hard out | — |
| 18.50–20.00s | text label | is an insane feat | yellow text, orange outline, line height 2.5% (about 48px) | slide in / hard out | — |
| 20.00–20.10s | text label | of engineering. | yellow text, orange outline, line height 3.4% (about 66px) | hard in / hard out | — |
| 20.40–20.70s | text label | It's a | yellow text, orange outline, line height 3.0% (about 57px) | hard in / hard out | — |
| 20.90–21.90s | text label | multi-story crane | yellow text, orange outline, line height 3.1% (about 60px) | hard in / hard out | pop |
| 21.90–22.40s | text label | that can lay | yellow text, brown outline, line height 3.3% (about 63px) | hard in / hard out | — |
| 22.40–23.00s | text label | an entire | yellow text, orange outline, line height 2.6% (about 50px) | hard in / shrink out | — |
| 22.50–22.60s | text label | O | black text, line height 1.6% (about 31px) | hard in / hard out | — |
| 23.00–24.00s | text label | home foundation | yellow text, orange outline, line height 2.7% (about 52px) | hard out | — |
| 24.00–25.10s | text label | in just 24 hours. | yellow text, orange outline, line height 2.7% (about 52px) | hard in / hard out | — |
| 24.50–24.70s | text label | HOURS | grey text, line height 7.6% (about 146px) | hard in / hard out | — |
| 25.50–25.70s | text label | wild... | grey text, black outline, keywords highlighted in white, line height 7.0% (about 135px) | hard in / slide out | — |
| 30.30–30.90s | text label | house you want | yellow text, orange outline, line height 3.1% (about 60px) | hard in | — |
| 30.50–32.30s | text label | VITRUVIUS | orange text, grey outline, line height 2.2% (about 42px) | pop / hard out (bounces / changes colour midway) | — |
| 31.00–31.30s | text label | bedrooms, | yellow text, orange outline, line height 3.0% (about 57px) | hard in / hard out | — |
| 31.10–31.60s | text label | Kon | white text, line height 3.0% (about 57px) | hard in / hard out | — |
| 31.20–31.60s | text label | VITRUVIUS.AI | grey text, keywords highlighted in black, line height 2.0% (about 39px) | hard in / hard out | — |
| 31.30–31.90s | text label | bathrooms, | yellow text, brown outline, line height 3.0% (about 59px) | hard in / hard out | — |
| 31.90–32.30s | text label | style, | yellow text, orange outline, line height 3.3% (about 63px) | hard out | — |
| 32.30–32.80s | text label | and it helps you | yellow text, orange outline, line height 3.3% (about 63px) | hard in / hard out | — |
| 37.40–37.90s | text label | is nearly | yellow text, orange outline, line height 3.2% (about 61px) | hard in | — |
| 37.90–38.30s | text label | endless. | yellow text, orange outline, line height 2.9% (about 55px) | hard in / hard out | — |
| 38.40–38.60s | text label | why | grey text, black outline, keywords highlighted in white, line height 8.8% (about 168px) | hard in / hard out | — |
| 39.00–39.20s | text label | all | grey text, black outline, keywords highlighted in white, line height 7.3% (about 141px) | hard in / hard out | — |
| 39.50–39.70s | text label | matters... | white text, grey outline, line height 6.0% (about 116px) | hard in / hard out | — |
| 40.50–40.60s | text label | like Icon | yellow text, orange outline, line height 3.1% (about 60px) | hard in / hard out | — |
| 41.00–41.10s | text label | could help | yellow text, line height 3.5% (about 68px) | hard in / hard out | — |
| 41.20–41.60s | text label | solve | yellow text, orange outline, line height 3.0% (about 57px) | hard in / hard out | — |
| 42.00–43.00s | text label | the housing crisis. | yellow text, orange outline, line height 3.0% (about 58px) | hard in / hard out | — |
| 43.30–43.60s | text label | construction | white text, grey outline, line height 5.8% (about 111px) | fade in / hard out | — |
| 43.60–44.20s | text label | costs | white text, grey outline, line height 6.1% (about 117px) | hard in / hard out | — |
| 47.00–48.10s | text label | 8x | white text, grey outline, bold, line height 10.1% (about 194px) | type-on / slide out (bounces / changes colour midway) | — |
| 47.50–48.30s | text label | LOWER | white text, grey outline, bold, line height 7.5% (about 144px) | fade in / hard out | — |
| 48.50–48.60s | text label | Califormia | white text, grey outline, line height 18.4% (about 353px) | hard in / hard out | — |
| 49.00–49.40s | text label | All these | yellow text, orange outline, line height 3.0% (about 59px) | hard in / hard out | — |
| 49.40–49.60s | text label | design concepts | yellow text, orange outline, line height 3.5% (about 68px) | hard in / hard out | — |
| 49.90–50.10s | text label | you're seeing | yellow text, orange outline, line height 3.2% (about 61px) | hard in / hard out | — |
| 50.10–50.60s | text label | cost less | yellow text, orange outline, line height 2.6% (about 50px) | hard in / hard out | — |
| 51.00–52.50s | text label | than $99,000 | yellow text, orange outline, line height 2.8% (about 54px) | hard in / hard out | — |
| 51.50–52.20s | text label | riaRoznowski | grey text, white outline, keywords highlighted in white, line height 2.5% (about 47px) | fade in / fade out | — |
| 52.50–52.90s | text label | to build. | yellow text, orange outline, line height 2.6% (about 50px) | hard in / hard out | — |
| 53.50–55.10s | styled text | NASA | white text, blue outline, line height 2.6% (about 50px) | pop / fade out (bounces / changes colour midway) | — |
| 55.40–55.80s | text label | to build | yellow text, orange outline, line height 2.8% (about 54px) | hard in / hard out | — |
| 55.80–56.30s | text label | test structures | yellow text, orange outline, line height 2.6% (about 50px) | hard in / shrink out | — |
| 56.50–57.30s | text label | for Mars. | yellow text, line height 2.8% (about 54px) | hard out | — |
| 57.30–57.80s | text label | And not gonna lie, | yellow text, orange outline, line height 3.4% (about 65px) | hard in / hard out | — |
| 57.80–58.30s | text label | that Mars | yellow text, orange outline, line height 2.6% (about 50px) | hard in / hard out | — |
| 58.30–58.90s | text label | two bath | yellow text, orange outline, line height 2.6% (about 50px) | hard out | — |
| 58.90–59.50s | text label | is looking. | yellow text, orange outline, line height 3.4% (about 66px) | hard in / hard out | — |
| 59.40–59.60s | text label | Parachute ⏎ Up-Look | grey text, line height 1.4% (about 28px) | fade in / hard out | — |
| 59.40–59.60s | text label | Cameras | grey text, line height 1.7% (about 33px) | fade in / hard out | — |
| 59.40–59.60s | text label | Cameras | black text, keywords highlighted in grey, line height 1.2% (about 24px) | hard in / hard out | — |
| 59.50–60.10s | text label | NASA | white text, blue outline, grey box, bold, line height 3.8% (about 73px) | type-on / hard out | — |

</details>

- Remake: styled version in `packaging/overlays.ass`

## Sound

**Voice**

- female-leaning
- Source: TTS voice-over
- Remake: TTS voice-over: CapCut text-to-speech or another TTS tool, with a similar voice and pace

**Music**

- Tempo: 81 BPM; C major; ending: ends before the video
- Source: to confirm
- Remake: The original track leans stock library music: search a library by BPM / mood / key for a similar track, or generate a royalty-free track in a similar style with AI

**Sound effects** (5)

| Sound | Listen | Type | Times used | At | On screen |
|---|---|---|---|---|---|
| F1 | [listen](sfx/sfx_01.wav) | whoosh | 1 | 5.9s | — |
| F2 | [listen](sfx/sfx_02.wav) | pop | 1 | 17.5s | — |
| F3 | [listen](sfx/sfx_03.wav) | pop | 1 | 20.9s | text label "multi-story cran" appears |
| F4 | [listen](sfx/sfx_04.wav) | pop | 1 | 27.0s | — |
| F5 | [listen](sfx/sfx_05.wav) | whoosh | 1 | 45.3s | cut |

- Remake: play each sound, find a similar one in your editor's library and place it at the times under “At”

**Listen to the tracks**

- voice: [stems/vocals.wav](stems/vocals.wav)
- music: [stems/music.wav](stems/music.wav)

<details class="ref"><summary>Sound measurements and evidence</summary>

![audio](audio.png)

- Loudness -23.2 dBFS, peak -6.9 dBFS
- sound runs across cuts, laid in post as one bed (background changes 8.7dB at cuts vs 9.9dB within shots)
- Voice on 72% of the duration, pitch about 225.0Hz
- Voice source: TTS voice-over (TTS voice-over 64%, human recording 27%, native dialogue from the AI video model 9%)
  - Voice and background sound run across cuts: the voice-over was laid on separately in post (TTS or a human voice-over)
- tempo may also be 40.4/161.5 BPM; music on 67% of the duration (13.0–58.5s); section changes at 11.5s, 25.5s, 29.5s; 18% of cuts land on a beat (chance: about 13%)
- Music source: to confirm (stock library music 60%, AI-generated music 20%, well-known song 20%)
  - The music is a bed under the picture: in a regular video the bed usually comes from a stock library (prior)
  - The voice is speech / narration, not singing (sustained-pitch ratio 0.06): a regular "voice-over + music bed" video
  - Nothing about this track beyond the format prior and weak cues like the ending (no source heard, no platform music tag): source to confirm; an AI-generated bed cannot be told from a library bed here
  - How to confirm: Check the music tag on the original Douyin / Xiaohongshu / TikTok post: a song title → existing track; "original sound - @creator" → uploaded by the creator (for music videos, usually an AI song)
  - How to confirm: Run it through Shazam / ACRCloud or another song-ID service: a hit means an existing song

</details>

## Open questions

- Shot #1 (0.0–0.5s): 3D render at only 44% confidence, runner-up live action
- Shot #2 (0.5–1.6s): 3D render at only 51% confidence, runner-up live action
- Shot #3 (1.6–2.8s): 3D render at only 54% confidence, runner-up AI-generated video
- Shot #4 (2.8–3.6s): 3D render at only 52% confidence, runner-up AI-generated video
- Shot #5 (3.6–6.2s): 3D render at only 51% confidence, runner-up live action
- Shot #7 (6.8–7.6s): Tools say AI-generated video, the image review says 3D render; on the AI / live-action axis the fusion follows the tools (eval-calibrated): check the frames to see whether the review's evidence is really visible
- Shot #11 (10.3–10.6s): 3D render at only 56% confidence, runner-up AI-generated video
- Shot #13 (10.8–11.2s): 3D render at only 56% confidence, runner-up AI-generated video
- Shot #15 (12.0–13.1s): 3D render at only 39% confidence, runner-up live action
- Shot #17 (13.8–15.0s): Live action or AI, to confirm: the platform transcode erased the noise cues; this shot carries no 24fps-source duplicate frames, but the file is not native 30fps throughout, needs an image reader
- Shot #18 (15.0–16.4s): 3D render at only 42% confidence, runner-up AI-generated video
- Shot #19 (16.4–17.2s): 3D render at only 53% confidence, runner-up live action
- Shot #22 (18.7–20.0s): 3D render at only 56% confidence, runner-up AI-generated video
- Shot #23 (20.0–21.0s): 3D render at only 59% confidence, runner-up AI-generated video
- Shot #24 (21.0–21.9s): 3D render at only 59% confidence, runner-up AI-generated video
- Shot #25 (21.9–23.1s): 3D render at only 54% confidence, runner-up AI-generated video
- Shot #27 (24.0–25.1s): 3D render at only 39% confidence, runner-up live action
- Shot #30 (29.3–30.5s): screen recording / screenshot at only 42% confidence, runner-up 3D render
- Shot #31 (30.5–30.9s): Tools say AI-generated video, the image review says still image + pan/zoom; on the AI / live-action axis the fusion follows the tools (eval-calibrated): check the frames to see whether the review's evidence is really visible
- Shot #32 (30.9–31.8s): Tools say AI-generated video, the image review says still image + pan/zoom; on the AI / live-action axis the fusion follows the tools (eval-calibrated): check the frames to see whether the review's evidence is really visible
- Shot #33 (31.8–32.3s): Tools say AI-generated video, the image review says still image + pan/zoom; on the AI / live-action axis the fusion follows the tools (eval-calibrated): check the frames to see whether the review's evidence is really visible
- Shot #35 (32.8–36.2s): screen recording / screenshot at only 48% confidence, runner-up AI-generated video
- Shot #35 (32.8–36.2s): photo / image: real material or generated, to confirm
- Shot #36 (36.2–37.2s): screen recording / screenshot at only 55% confidence, runner-up 3D render
- Shot #40 (41.2–42.0s): Live action or AI, to confirm: the platform transcode erased the noise cues; this shot carries no 24fps-source duplicate frames, but the file is not native 30fps throughout, needs an image reader
- Shot #41 (42.0–43.0s): Live action or AI, to confirm: the platform transcode erased the noise cues; this shot carries no 24fps-source duplicate frames, but the file is not native 30fps throughout, needs an image reader
- Shot #44 (45.4–46.8s): 3D render at only 49% confidence, runner-up live action
- Shot #47 (49.6–50.3s): 3D render at only 52% confidence, runner-up AI-generated video
- Shot #49 (51.0–51.6s): 3D render at only 55% confidence, runner-up AI-generated video
- Shot #50 (51.6–52.3s): 3D render at only 58% confidence, runner-up AI-generated video
- Shot #51 (52.3–52.9s): 3D render at only 56% confidence, runner-up AI-generated video
- Shot #53 (53.7–55.4s): 3D render at only 54% confidence, runner-up AI-generated video
- Shot #56 (57.3–58.3s): 3D render at only 60% confidence, runner-up AI-generated video
- Shot #57 (58.3–59.6s): 3D render at only 58% confidence, runner-up AI-generated video
- Shot #58 (59.6–60.4s): 3D render at only 57% confidence, runner-up AI-generated video
- No AI listened to the soundtrack (the review covered the picture only): real voice versus TTS is inferred from the waveform; the effects were found on the separated effects track and their types are estimated from the sound. Play the stems and each effect under “Sound” to check
- music source to confirm: most likely stock library music (60%); how to check is under “Sound”

# Part two · Remake plan

Planned for **MiniMax H3 / H3 Max**: ≤15 s per call, several shots per call, takes reference video (3 clips, ≤15 s in all), ≤9 reference images, first / last frame, native sound. Name another model and the split, lengths and prompts are redone for it.

## Remake it yourself: do it in this order

Copy the method and the rhythm, not the pictures: keep what each part does and fill it with your own content and material.

This is a 3D / animation. Do the steps in this order; the detail for each is in the matching subsection below.

1. **Write the content**: write yours in the same 21 steps as the original (narrative line under “Content and structure”)
2. **Collect material**: the real material in the picture (live footage, UI screenshot) needs the original files, listed under “What to prepare”; one reference image per recurring character to lock appearance across shots: Kane Kallaway
3. **Generate**: 16 calls (38 s), several shots each. Each shot gets one source frame for composition (subtitles erased, in `remake/refs/`), the swapped-in people, animals and products get reference images, and the prompt lists the shots in order
4. **Adapt the prompts to your model**: each unit's draft is already laid out in MiniMax H3 / H3 Max's shot, tag and audio format; refine it against the model's prompt guide before generating (or run `rea-video plan <folder> --rewrite-prompts`)
5. **Live shots**: 13 shots to film yourself; camera and light under “Shoot” below
6. **Motion graphics**: have the agent make an editable first version and change the text and pictures on top of it rather than starting from scratch; the first version is only a start, where it differs from the original is under “Code build”
7. **Voice**: the original is TTS voice-over; record it yourself or use TTS; 8 lines with their pace in the script table under “Sound”; delivery per “Acting and emotion”
8. **Edit**: follow the order and lengths in the shot list; the original has 58 shots at 1.0s each; 14 transitions under “Edit”
9. **Subtitles and styled text**: timing and style under “Packaging layer”
10. **Music**: find a track at the same tempo and mood (source: to confirm, about 81 BPM, C major)
11. **Sound effects**: 5; place similar ones from a library at the times under “Sound”
12. **Put it together and compare**: hand the shots you made to the agent; it places them on the original timeline, keeps the original where yours are missing, and renders a side-by-side comparison with the original

### What to prepare

- Real files shown in the picture (screenshots, photos, recordings; get the originals):
  - **UI screenshot** (whole frame): shots #30, #35, #36, 5.6s in all

### Shoot

Shoot every shot of one scene before moving to the next; within a scene, shoot the wider sizes first and the close-ups last so the lighting is set only once. Leave about 1s of handle at both ends of every take.

**S1**: shots #6, #14, #16, #17, #21, #28, #34, #38, #40–#42, #45, #52 (13.39s on screen); Home studio, Dark wall with window blinds, shelves with lamps, blue floor glow, vertical white LED tube
- Lighting: single soft key from front plus background practicals
- Setup medium close-up · moving camera (gimbal / handheld pan) · pan / track/static: shots #17, #40, #41, 2.96s on screen, shoot about 9.0s
- Setup close-up · moving camera (gimbal / handheld pan) · pan / track/push-in: shots #6, #14, #16, #21, #28, #34, #38, #42, #45, #52, 10.43s on screen, shoot about 30.4s

### AI generation

**16 generations, 38 s in total**

> ⚠️ G1, G2, G3, G4, G5, G6, G7, G8, G9, G10, G11, G12, G13, G14, G15, G16: the prompts are the tool's drafts, already in MiniMax H3 / H3 Max's layout. Check them against the model's conventions and good prompts for similar shots, then put the finals into `remake/prompts.json`; `rea-video plan` then checks the format.

- **How it is generated**: multi-shot from key frames

| Part | Shots | Time | Length | Prepare |
|---|---|---|---|---|
| G1 | #1–#4 | 0.0–3.6s | 3.6s | reference images |
| G2 | #5 | 3.6–6.2s | generate 4s, trim to 2.5s | reference images |
| G3 | #7–#10 | 6.8–10.3s | 3.5s | reference images |
| G4 | #11–#13 | 10.3–11.2s | generate 4s, trim to 0.9s | reference images |
| G5 | #15 | 12.0–13.1s | generate 4s, trim to 1.1s | reference images |
| G6 | #18–#20 | 15.0–18.1s | generate 4s, trim to 3.0s | reference images |
| G7 | #22–#24 | 18.7–21.9s | generate 4s, trim to 3.2s | reference images |
| G8 | #25–#27 | 21.9–25.1s | generate 4s, trim to 3.2s | reference images |
| G9 | #31–#33 | 30.5–32.3s | generate 4s, trim to 1.8s | reference images |
| G10 | #37 | 37.2–38.3s | generate 4s, trim to 1.1s | reference images |
| G11 | #39 | 40.2–41.2s | generate 4s, trim to 1.0s | reference images |
| G12 | #43, #44 | 44.4–46.8s | generate 4s, trim to 2.4s | reference images |
| G13 | #46–#49 | 49.0–51.6s | generate 4s, trim to 2.7s | reference images |
| G14 | #50, #51 | 51.6–52.9s | generate 4s, trim to 1.3s | reference images |
| G15 | #53–#55 | 53.7–57.3s | 3.6s | reference images |
| G16 | #56–#58 | 57.3–60.4s | generate 4s, trim to 3.1s | reference images |

<details class="ref"><summary>Why it is split this way</summary>

- Grouping: consecutive shots share a call where they fit, ≤10s per call, ≤4 shots; a long stretch is cut at a scene change first
- Inputs: the model also takes reference video, but key frames are used here: one key frame per shot fixes composition and look, swapped-in things get their own images
- Audio: the model can generate action sound effects and ambience along with the picture; voice-over is better done as separate TTS and mixed in, so copy and timing stay editable
- Packaging: the text label, styled text on the generated shots is post-production packaging: keep it out of the prompts (erased from source references) and lay it back on from the packaging timeline after generation

</details>

<details><summary>Frames to make first (41)</summary>

When swapping people or products, or switching to shot-by-shot image-to-video, prepare each shot's first frame as below:

| Shot | Role | How | Reference images | Save as |
|---|---|---|---|---|
| #1 | first frame | text-to-image (also serves as character anchor image) | `shots/shot_001_first.jpg` (source first frame: composition and style reference) | `remake/redrawn/shot001.png` |
| #2 | first frame | image-to-image / reference edit (lock character look) | anchor frame from shot #1 (locks Kane Kallaway look and outfit); `shots/shot_002_first.jpg` (source first frame: shot framing and pose reference) | `remake/redrawn/shot002.png` |
| #3 | first frame | image-to-image / reference edit (lock character look) | anchor frame from shot #1 (locks Kane Kallaway look and outfit); `shots/shot_003_first.jpg` (source first frame: shot framing and pose reference) | `remake/redrawn/shot003.png` |
| #4 | first frame | image-to-image / reference edit (lock character look) | anchor frame from shot #1 (locks Kane Kallaway look and outfit); `shots/shot_004_first.jpg` (source first frame: shot framing and pose reference) | `remake/redrawn/shot004.png` |
| #5 | first frame | image-to-image / reference edit (lock character look) | anchor frame from shot #1 (locks Kane Kallaway look and outfit); `shots/shot_005_first.jpg` (source first frame: shot framing and pose reference) | `remake/redrawn/shot005.png` |
| #7 | first frame | image-to-image / reference edit (lock character look) | anchor frame from shot #1 (locks Kane Kallaway look and outfit); `shots/shot_007_first.jpg` (source first frame: shot framing and pose reference) | `remake/redrawn/shot007.png` |
| #8 | first frame | image-to-image / reference edit (lock character look) | anchor frame from shot #1 (locks Kane Kallaway look and outfit); `shots/shot_008_first.jpg` (source first frame: shot framing and pose reference) | `remake/redrawn/shot008.png` |
| #9 | first frame | image-to-image / reference edit (lock character look) | anchor frame from shot #1 (locks Kane Kallaway look and outfit); `shots/shot_009_first.jpg` (source first frame: shot framing and pose reference) | `remake/redrawn/shot009.png` |
| #10 | first frame | image-to-image / reference edit (lock character look) | anchor frame from shot #1 (locks Kane Kallaway look and outfit); `shots/shot_010_first.jpg` (source first frame: shot framing and pose reference) | `remake/redrawn/shot010.png` |
| #11 | first frame | image-to-image / reference edit (lock character look) | anchor frame from shot #1 (locks Kane Kallaway look and outfit); `shots/shot_011_first.jpg` (source first frame: shot framing and pose reference) | `remake/redrawn/shot011.png` |
| #12 | first frame | image-to-image / reference edit (lock character look) | anchor frame from shot #1 (locks Kane Kallaway look and outfit); `shots/shot_012_first.jpg` (source first frame: shot framing and pose reference) | `remake/redrawn/shot012.png` |
| #13 | first frame | image-to-image / reference edit (lock character look) | anchor frame from shot #1 (locks Kane Kallaway look and outfit); `shots/shot_013_first.jpg` (source first frame: shot framing and pose reference) | `remake/redrawn/shot013.png` |
| #15 | first frame | image-to-image / reference edit (lock character look) | anchor frame from shot #1 (locks Kane Kallaway look and outfit); `shots/shot_015_first.jpg` (source first frame: shot framing and pose reference) | `remake/redrawn/shot015.png` |
| #18 | first frame | image-to-image / reference edit (lock character look) | anchor frame from shot #1 (locks Kane Kallaway look and outfit); `shots/shot_018_first.jpg` (source first frame: shot framing and pose reference) | `remake/redrawn/shot018.png` |
| #19 | first frame | image-to-image / reference edit (lock character look) | anchor frame from shot #1 (locks Kane Kallaway look and outfit); `shots/shot_019_first.jpg` (source first frame: shot framing and pose reference) | `remake/redrawn/shot019.png` |
| #20 | first frame | image-to-image / reference edit (lock character look) | anchor frame from shot #1 (locks Kane Kallaway look and outfit); `shots/shot_020_first.jpg` (source first frame: shot framing and pose reference) | `remake/redrawn/shot020.png` |
| #22 | first frame | image-to-image / reference edit (lock character look) | anchor frame from shot #1 (locks Kane Kallaway look and outfit); `shots/shot_022_first.jpg` (source first frame: shot framing and pose reference) | `remake/redrawn/shot022.png` |
| #23 | first frame | image-to-image / reference edit (lock character look) | anchor frame from shot #1 (locks Kane Kallaway look and outfit); `shots/shot_023_first.jpg` (source first frame: shot framing and pose reference) | `remake/redrawn/shot023.png` |
| #24 | first frame | image-to-image / reference edit (lock character look) | anchor frame from shot #1 (locks Kane Kallaway look and outfit); `shots/shot_024_first.jpg` (source first frame: shot framing and pose reference) | `remake/redrawn/shot024.png` |
| #25 | first frame | image-to-image / reference edit (lock character look) | anchor frame from shot #1 (locks Kane Kallaway look and outfit); `shots/shot_025_first.jpg` (source first frame: shot framing and pose reference) | `remake/redrawn/shot025.png` |
| #26 | first frame | image-to-image / reference edit (lock character look) | anchor frame from shot #1 (locks Kane Kallaway look and outfit); `shots/shot_026_first.jpg` (source first frame: shot framing and pose reference) | `remake/redrawn/shot026.png` |
| #27 | first frame | image-to-image / reference edit (lock character look) | anchor frame from shot #1 (locks Kane Kallaway look and outfit); `shots/shot_027_first.jpg` (source first frame: shot framing and pose reference) | `remake/redrawn/shot027.png` |
| #31 | first frame | image-to-image / reference edit (lock character look) | anchor frame from shot #1 (locks Kane Kallaway look and outfit); `shots/shot_031_first.jpg` (source first frame: shot framing and pose reference) | `remake/redrawn/shot031.png` |
| #32 | first frame | image-to-image / reference edit (lock character look) | anchor frame from shot #1 (locks Kane Kallaway look and outfit); `shots/shot_032_first.jpg` (source first frame: shot framing and pose reference) | `remake/redrawn/shot032.png` |
| #33 | first frame | image-to-image / reference edit (lock character look) | anchor frame from shot #1 (locks Kane Kallaway look and outfit); `shots/shot_033_first.jpg` (source first frame: shot framing and pose reference) | `remake/redrawn/shot033.png` |
| #37 | first frame | image-to-image / reference edit (lock character look) | anchor frame from shot #1 (locks Kane Kallaway look and outfit); `shots/shot_037_first.jpg` (source first frame: shot framing and pose reference) | `remake/redrawn/shot037.png` |
| #39 | first frame | image-to-image / reference edit (lock character look) | anchor frame from shot #1 (locks Kane Kallaway look and outfit); `shots/shot_039_first.jpg` (source first frame: shot framing and pose reference) | `remake/redrawn/shot039.png` |
| #43 | first frame | image-to-image / reference edit (lock character look) | anchor frame from shot #1 (locks Kane Kallaway look and outfit); `shots/shot_043_first.jpg` (source first frame: shot framing and pose reference) | `remake/redrawn/shot043.png` |
| #44 | first frame | image-to-image / reference edit (lock character look) | anchor frame from shot #1 (locks Kane Kallaway look and outfit); `shots/shot_044_first.jpg` (source first frame: shot framing and pose reference) | `remake/redrawn/shot044.png` |
| #46 | first frame | image-to-image / reference edit (lock character look) | anchor frame from shot #1 (locks Kane Kallaway look and outfit); `shots/shot_046_first.jpg` (source first frame: shot framing and pose reference) | `remake/redrawn/shot046.png` |
| #47 | first frame | image-to-image / reference edit (lock character look) | anchor frame from shot #1 (locks Kane Kallaway look and outfit); `shots/shot_047_first.jpg` (source first frame: shot framing and pose reference) | `remake/redrawn/shot047.png` |
| #48 | first frame | image-to-image / reference edit (lock character look) | anchor frame from shot #1 (locks Kane Kallaway look and outfit); `shots/shot_048_first.jpg` (source first frame: shot framing and pose reference) | `remake/redrawn/shot048.png` |
| #49 | first frame | image-to-image / reference edit (lock character look) | anchor frame from shot #1 (locks Kane Kallaway look and outfit); `shots/shot_049_first.jpg` (source first frame: shot framing and pose reference) | `remake/redrawn/shot049.png` |
| #50 | first frame | image-to-image / reference edit (lock character look) | anchor frame from shot #1 (locks Kane Kallaway look and outfit); `shots/shot_050_first.jpg` (source first frame: shot framing and pose reference) | `remake/redrawn/shot050.png` |
| #51 | first frame | image-to-image / reference edit (lock character look) | anchor frame from shot #1 (locks Kane Kallaway look and outfit); `shots/shot_051_first.jpg` (source first frame: shot framing and pose reference) | `remake/redrawn/shot051.png` |
| #53 | first frame | image-to-image / reference edit (lock character look) | anchor frame from shot #1 (locks Kane Kallaway look and outfit); `shots/shot_053_first.jpg` (source first frame: shot framing and pose reference) | `remake/redrawn/shot053.png` |
| #54 | first frame | image-to-image / reference edit (lock character look) | anchor frame from shot #1 (locks Kane Kallaway look and outfit); `shots/shot_054_first.jpg` (source first frame: shot framing and pose reference) | `remake/redrawn/shot054.png` |
| #55 | first frame | image-to-image / reference edit (lock character look) | anchor frame from shot #1 (locks Kane Kallaway look and outfit); `shots/shot_055_first.jpg` (source first frame: shot framing and pose reference) | `remake/redrawn/shot055.png` |
| #56 | first frame | image-to-image / reference edit (lock character look) | anchor frame from shot #1 (locks Kane Kallaway look and outfit); `shots/shot_056_first.jpg` (source first frame: shot framing and pose reference) | `remake/redrawn/shot056.png` |
| #57 | first frame | image-to-image / reference edit (lock character look) | anchor frame from shot #1 (locks Kane Kallaway look and outfit); `shots/shot_057_first.jpg` (source first frame: shot framing and pose reference) | `remake/redrawn/shot057.png` |
| #58 | first frame | image-to-image / reference edit (lock character look) | anchor frame from shot #1 (locks Kane Kallaway look and outfit); `shots/shot_058_first.jpg` (source first frame: shot framing and pose reference) | `remake/redrawn/shot058.png` |

- **#1 first frame (text-to-image (also serves as character anchor image))**
  - Image prompt: Vertical 9:16. medium close-up, subject in the lower middle of the frame, camera push-in. Slow push-in on: Close-up of layered concrete wall being extruded under a printer gantry, sky behind; red arrow + 'FUTURE OF HOMEBUILDING' box fades in
- **#2 first frame (image-to-image / reference edit (lock character look))**
  - Image prompt: Keep the exact facial features and outfit from shot #1's anchor image: Vertical 9:16. medium close-up, subject in the lower middle of the frame, camera pan / track. Slow push-in on: Printer head over a grey layered wall, trees and sky; push in
- **#3 first frame (image-to-image / reference edit (lock character look))**
  - Image prompt: Keep the exact facial features and outfit from shot #1's anchor image: Vertical 9:16. medium close-up, subject in the lower middle of the frame, camera pull-out. Slow push-in on: Aerial render of a neighbourhood of white and tan roofs
- **#4 first frame (image-to-image / reference edit (lock character look))**
  - Image prompt: Keep the exact facial features and outfit from shot #1's anchor image: Vertical 9:16. medium close-up, subject in the upper left of the frame, camera pull-out. Slow push-in on: Aerial render of a dense suburb; circular face inset of Kallaway top-left; small red label 'All those houses'
- **#5 first frame (image-to-image / reference edit (lock character look))**
  - Image prompt: Keep the exact facial features and outfit from shot #1's anchor image: Vertical 9:16. medium shot, subject in the upper left of the frame, camera pull-out. Slow push-in on: Concrete boom pump printing a rounded beige house; label '3D PRINTING / AFFORDABLE HOMES' with red arrow; face inset
- **#7 first frame (image-to-image / reference edit (lock character look))**
  - Image prompt: Keep the exact facial features and outfit from shot #1's anchor image: Vertical 9:16. medium close-up, subject in the lower middle of the frame. Slow push-in on: Aerial of printed grey walls with tiny workers
- **#8 first frame (image-to-image / reference edit (lock character look))**
  - Image prompt: Keep the exact facial features and outfit from shot #1's anchor image: Vertical 9:16. medium close-up, subject in the lower middle of the frame. Slow push-in on: White clay-like dome house models rotating
- **#9 first frame (image-to-image / reference edit (lock character look))**
  - Image prompt: Keep the exact facial features and outfit from shot #1's anchor image: Vertical 9:16. medium close-up, subject in the lower middle of the frame, camera pan / track. Slow push-in on: Grid of many house models on white ground, camera pans
- **#10 first frame (image-to-image / reference edit (lock character look))**
  - Image prompt: Keep the exact facial features and outfit from shot #1's anchor image: Vertical 9:16. medium close-up, subject in the lower middle of the frame. Slow push-in on: White dome homes cluster, slow push
- **#11 first frame (image-to-image / reference edit (lock character look))**
  - Image prompt: Keep the exact facial features and outfit from shot #1's anchor image: Vertical 9:16. medium close-up, subject in the lower middle of the frame, camera push-in. Slow push-in on: Wood-ceiling open-plan interior render
- **#12 first frame (image-to-image / reference edit (lock character look))**
  - Image prompt: Keep the exact facial features and outfit from shot #1's anchor image: Vertical 9:16. medium close-up, subject in the lower middle of the frame. Slow push-in on: Warm kitchen interior render, two people at an island
- **#13 first frame (image-to-image / reference edit (lock character look))**
  - Image prompt: Keep the exact facial features and outfit from shot #1's anchor image: Vertical 9:16. medium close-up, subject in the lower middle of the frame, camera push-in. Slow push-in on: Porch with two people at a table, garden
- **#15 first frame (image-to-image / reference edit (lock character look))**
  - Image prompt: Keep the exact facial features and outfit from shot #1's anchor image: Vertical 9:16. medium close-up, subject in the lower middle of the frame, camera pan / track. Slow push-in on: Wide render of a printer building a grey house on a lawn; ICON logo pops in on 'Icon'
- **#18 first frame (image-to-image / reference edit (lock character look))**
  - Image prompt: Keep the exact facial features and outfit from shot #1's anchor image: Vertical 9:16. medium close-up, subject in the lower middle of the frame, camera push-in. Grid of technical robot concept sketches, slow zoom
- **#19 first frame (image-to-image / reference edit (lock character look))**
  - Image prompt: Keep the exact facial features and outfit from shot #1's anchor image: Vertical 9:16. medium close-up, subject in the lower middle of the frame, camera push-in. Slow push-in on: White Vulcan printer on a slab, ICON mark; huge white 'VULCAN' label
- **#20 first frame (image-to-image / reference edit (lock character look))**
  - Image prompt: Keep the exact facial features and outfit from shot #1's anchor image: Vertical 9:16. medium close-up, subject in the lower middle of the frame, camera pan / track. Slow push-in on: Phoenix robot arm over a round concrete base, sky; huge white 'PHOENIX' label
- **#22 first frame (image-to-image / reference edit (lock character look))**
  - Image prompt: Keep the exact facial features and outfit from shot #1's anchor image: Vertical 9:16. medium close-up, subject in the lower middle of the frame, camera pull-out. Slow push-in on: Truck carrying the printer along a road past hills; rounded 'o' logo plate
- **#23 first frame (image-to-image / reference edit (lock character look))**
  - Image prompt: Keep the exact facial features and outfit from shot #1's anchor image: Vertical 9:16. medium close-up, subject in the lower middle of the frame, camera pull-out. Slow push-in on: Printer on a freshly graded lot, house walls behind
- **#24 first frame (image-to-image / reference edit (lock character look))**
  - Image prompt: Keep the exact facial features and outfit from shot #1's anchor image: Vertical 9:16. medium close-up, subject in the lower middle of the frame. Slow push-in on: Multi-storey crane boom against clouds, push in
- **#25 first frame (image-to-image / reference edit (lock character look))**
  - Image prompt: Keep the exact facial features and outfit from shot #1's anchor image: Vertical 9:16. medium close-up, subject in the lower middle of the frame, camera push-in. Slow push-in on: Close-up of robot arm joint and printed layers, sky
- **#26 first frame (image-to-image / reference edit (lock character look))**
  - Image prompt: Keep the exact facial features and outfit from shot #1's anchor image: Vertical 9:16. medium close-up, subject in the lower middle of the frame, camera push-in. Slow push-in on: Phoenix arm laying a round foundation
- **#27 first frame (image-to-image / reference edit (lock character look))**
  - Image prompt: Keep the exact facial features and outfit from shot #1's anchor image: Vertical 9:16. medium close-up, subject in the lower middle of the frame. Slow push-in on: Site shot of foundation with huge '24 HOURS' title
- **#31 first frame (image-to-image / reference edit (lock character look))**
  - Image prompt: Keep the exact facial features and outfit from shot #1's anchor image: Vertical 9:16. medium close-up, subject in the lower middle of the frame, camera pull-out. Slow push-in on: AI-generated mid-century house exterior in forest, ICON / VITRUVIUS.AI watermark
- **#32 first frame (image-to-image / reference edit (lock character look))**
  - Image prompt: Keep the exact facial features and outfit from shot #1's anchor image: Vertical 9:16. medium close-up, subject in the lower middle of the frame. Slow push-in on: AI-generated wood-and-glass living room, watermark
- **#33 first frame (image-to-image / reference edit (lock character look))**
  - Image prompt: Keep the exact facial features and outfit from shot #1's anchor image: Vertical 9:16. medium close-up, subject in the lower middle of the frame. Slow push-in on: AI-generated interior with wood cabinets and glass door, push
- **#37 first frame (image-to-image / reference edit (lock character look))**
  - Image prompt: Keep the exact facial features and outfit from shot #1's anchor image: Vertical 9:16. medium close-up, subject in the lower middle of the frame. Slow push-in on: Library of models on white morphing into a coloured floor plan
- **#39 first frame (image-to-image / reference edit (lock character look))**
  - Image prompt: Keep the exact facial features and outfit from shot #1's anchor image: Vertical 9:16. medium close-up, subject in the lower middle of the frame, camera push-in. Slow push-in on: Aerial render of a planned community with roads and greenery
- **#43 first frame (image-to-image / reference edit (lock character look))**
  - Image prompt: Keep the exact facial features and outfit from shot #1's anchor image: Vertical 9:16. medium close-up, subject in the lower middle of the frame, camera pull-out. Slow push-in on: Printer nozzle against sky; huge '$25' wipes in
- **#44 first frame (image-to-image / reference edit (lock character look))**
  - Image prompt: Keep the exact facial features and outfit from shot #1's anchor image: Vertical 9:16. medium close-up, subject in the lower middle of the frame. Slow push-in on: Nozzle extruding a wall; '$25/FT2' label
- **#46 first frame (image-to-image / reference edit (lock character look))**
  - Image prompt: Keep the exact facial features and outfit from shot #1's anchor image: Vertical 9:16. medium close-up, subject in the lower middle of the frame, camera push-in. Slow push-in on: Brown curved house with wooden roof on a lawn, push
- **#47 first frame (image-to-image / reference edit (lock character look))**
  - Image prompt: Keep the exact facial features and outfit from shot #1's anchor image: Vertical 9:16. medium close-up, subject in the lower middle of the frame, camera pull-out. Slow push-in on: Aerial villa with pool and solar roof
- **#48 first frame (image-to-image / reference edit (lock character look))**
  - Image prompt: Keep the exact facial features and outfit from shot #1's anchor image: Vertical 9:16. medium close-up, subject in the lower middle of the frame, camera push-in. Slow push-in on: White interior with shelves and wall cavity
- **#49 first frame (image-to-image / reference edit (lock character look))**
  - Image prompt: Keep the exact facial features and outfit from shot #1's anchor image: Vertical 9:16. medium close-up, subject in the lower middle of the frame, camera pull-out. Slow push-in on: Modern flat-roof house with louvres and garden; caption '$99,000'
- **#50 first frame (image-to-image / reference edit (lock character look))**
  - Image prompt: Keep the exact facial features and outfit from shot #1's anchor image: Vertical 9:16. medium close-up, subject in the lower middle of the frame, camera push-in. Slow push-in on: White ribbed-wall house with child and dog (designer credit visible)
- **#51 first frame (image-to-image / reference edit (lock character look))**
  - Image prompt: Keep the exact facial features and outfit from shot #1's anchor image: Vertical 9:16. medium close-up, subject in the lower middle of the frame, camera pan / track. Slow push-in on: Desert village render with pools and terracotta houses
- **#53 first frame (image-to-image / reference edit (lock character look))**
  - Image prompt: Keep the exact facial features and outfit from shot #1's anchor image: Vertical 9:16. medium close-up, subject in the lower middle of the frame, camera push-in. Slow push-in on: Green-lit NASA lab with US flag and a gantry over a print bed
- **#54 first frame (image-to-image / reference edit (lock character look))**
  - Image prompt: Keep the exact facial features and outfit from shot #1's anchor image: Vertical 9:16. medium close-up, subject in the lower middle of the frame, camera pan / track. Slow push-in on: Futuristic interior with glass blocks and glowing screens
- **#55 first frame (image-to-image / reference edit (lock character look))**
  - Image prompt: Keep the exact facial features and outfit from shot #1's anchor image: Vertical 9:16. medium close-up, subject in the lower middle of the frame. Slow push-in on: Mars habitat living area, blue strip lights; watermark 'Concept renders. Furniture is notional'
- **#56 first frame (image-to-image / reference edit (lock character look))**
  - Image prompt: Keep the exact facial features and outfit from shot #1's anchor image: Vertical 9:16. medium close-up, subject in the lower middle of the frame, camera pan / track. Slow push-in on: Open-plan habitat with white units and light panels
- **#57 first frame (image-to-image / reference edit (lock character look))**
  - Image prompt: Keep the exact facial features and outfit from shot #1's anchor image: Vertical 9:16. medium close-up, subject in the lower middle of the frame, camera pan / track. Slow push-in on: Habitat work area with glowing rings, desks and screens
- **#58 first frame (image-to-image / reference edit (lock character look))**
  - Image prompt: Keep the exact facial features and outfit from shot #1's anchor image: Vertical 9:16. medium close-up, subject in the lower middle of the frame, camera pan / track. Slow push-in on: NASA logo on a lab wall behind glass panels; holds to the end

</details>

<details><summary>G1 · shots #1–#4 · 3.6s</summary>

- reference images: source frames of shots #1, #2, #3, #4 (subtitles erased)

Draft prompt (in MiniMax H3 / H3 Max's layout; check it and put the final into remake/prompts.json before generating):

```text
integrated_multimodal_description: Generate the shots below in order in one go, hard cuts between them; each shot takes composition, size and camera from its source frame image. Vertical 9:16; three-quarter key + fill, soft light, warm tones, background sharp.
[Shot 1] Slow push-in on: Close-up of layered concrete wall being extruded under a printer gantry, sky behind; red arrow + 'FUTURE OF HOMEBUILDING' box fades in. (composition: <Picture 1>)
[Shot 2] At 00:00.501, the camera cuts to: Slow push-in on: Printer head over a grey layered wall, trees and sky; push in. (composition: <Picture 2>)
[Shot 3] At 00:01.585, the camera cuts to: Slow push-in on: Aerial render of a neighbourhood of white and tan roofs. (composition: <Picture 3>)
[Shot 4] At 00:02.795, the camera cuts to: Slow push-in on: Aerial render of a dense suburb; circular face inset of Kallaway top-left; small red label 'All those houses'. (composition: <Picture 4>)
overall_soundscape: Only the natural sounds of the actions on screen.
non_diegetic_music: N/A
```

</details>

<details><summary>G2 · shots #5 · 2.5s</summary>

- reference images: source frames of shots #5 (subtitles erased)

Draft prompt (in MiniMax H3 / H3 Max's layout; check it and put the final into remake/prompts.json before generating):

```text
integrated_multimodal_description: Generate the shots below in order in one go, hard cuts between them; each shot takes composition, size and camera from its source frame image. Vertical 9:16; three-quarter key + fill, soft light, warm tones, background sharp.
[Shot 1] Slow push-in on: Concrete boom pump printing a rounded beige house; label '3D PRINTING / AFFORDABLE HOMES' with red arrow; face inset. (composition: <Picture 1>)
overall_soundscape: Only the natural sounds of the actions on screen.
non_diegetic_music: N/A
```

</details>

<details><summary>G3 · shots #7–#10 · 3.5s</summary>

- reference images: source frames of shots #7, #8, #9, #10 (subtitles erased)

Draft prompt (in MiniMax H3 / H3 Max's layout; check it and put the final into remake/prompts.json before generating):

```text
integrated_multimodal_description: Generate the shots below in order in one go, hard cuts between them; each shot takes composition, size and camera from its source frame image. Vertical 9:16; three-quarter key + fill, soft light, warm tones, background sharp.
[Shot 1] Slow push-in on: Aerial of printed grey walls with tiny workers. (composition: <Picture 1>)
[Shot 2] At 00:00.834, the camera cuts to: Slow push-in on: White clay-like dome house models rotating. (composition: <Picture 2>)
[Shot 3] At 00:01.918, the camera cuts to: Slow push-in on: Grid of many house models on white ground, camera pans. (composition: <Picture 3>)
[Shot 4] At 00:02.794, the camera cuts to: Slow push-in on: White dome homes cluster, slow push. (composition: <Picture 4>)
overall_soundscape: Only the natural sounds of the actions on screen.
non_diegetic_music: N/A
```

</details>

<details><summary>G4 · shots #11–#13 · 0.9s</summary>

- reference images: source frames of shots #11, #12, #13 (subtitles erased)

Draft prompt (in MiniMax H3 / H3 Max's layout; check it and put the final into remake/prompts.json before generating):

```text
integrated_multimodal_description: Generate the shots below in order in one go, hard cuts between them; each shot takes composition, size and camera from its source frame image. Vertical 9:16; three-quarter key + fill, soft light, warm tones, background sharp.
[Shot 1] Slow push-in on: Wood-ceiling open-plan interior render. (composition: <Picture 1>)
[Shot 2] At 00:00.250, the camera cuts to: Slow push-in on: Warm kitchen interior render, two people at an island. (composition: <Picture 2>)
[Shot 3] At 00:00.500, the camera cuts to: Slow push-in on: Porch with two people at a table, garden. (composition: <Picture 3>)
overall_soundscape: Only the natural sounds of the actions on screen.
non_diegetic_music: N/A
```

</details>

<details><summary>G5 · shots #15 · 1.1s</summary>

- reference images: source frames of shots #15 (subtitles erased)

Draft prompt (in MiniMax H3 / H3 Max's layout; check it and put the final into remake/prompts.json before generating):

```text
integrated_multimodal_description: Generate the shots below in order in one go, hard cuts between them; each shot takes composition, size and camera from its source frame image. Vertical 9:16; three-quarter key + fill, soft light, warm tones, background sharp.
[Shot 1] Slow push-in on: Wide render of a printer building a grey house on a lawn; ICON logo pops in on 'Icon'. (composition: <Picture 1>)
overall_soundscape: Only the natural sounds of the actions on screen.
non_diegetic_music: N/A
```

</details>

<details><summary>G6 · shots #18–#20 · 3.0s</summary>

- reference images: source frames of shots #18, #19, #20 (subtitles erased)

Draft prompt (in MiniMax H3 / H3 Max's layout; check it and put the final into remake/prompts.json before generating):

```text
integrated_multimodal_description: Generate the shots below in order in one go, hard cuts between them; each shot takes composition, size and camera from its source frame image. Vertical 9:16; three-quarter key + fill, soft light, warm tones, background sharp.
[Shot 1] Grid of technical robot concept sketches, slow zoom. (composition: <Picture 1>)
[Shot 2] At 00:01.376, the camera cuts to: Slow push-in on: White Vulcan printer on a slab, ICON mark; huge white 'VULCAN' label. (composition: <Picture 2>)
[Shot 3] At 00:02.210, the camera cuts to: Slow push-in on: Phoenix robot arm over a round concrete base, sky; huge white 'PHOENIX' label. (composition: <Picture 3>)
overall_soundscape: Only the natural sounds of the actions on screen.
non_diegetic_music: N/A
```

</details>

<details><summary>G7 · shots #22–#24 · 3.2s</summary>

- reference images: source frames of shots #22, #23, #24 (subtitles erased)

Draft prompt (in MiniMax H3 / H3 Max's layout; check it and put the final into remake/prompts.json before generating):

```text
integrated_multimodal_description: Generate the shots below in order in one go, hard cuts between them; each shot takes composition, size and camera from its source frame image. Vertical 9:16; three-quarter key + fill, soft light, warm tones, background sharp.
[Shot 1] Slow push-in on: Truck carrying the printer along a road past hills; rounded 'o' logo plate. (composition: <Picture 1>)
[Shot 2] At 00:01.293, the camera cuts to: Slow push-in on: Printer on a freshly graded lot, house walls behind. (composition: <Picture 2>)
[Shot 3] At 00:02.252, the camera cuts to: Slow push-in on: Multi-storey crane boom against clouds, push in. (composition: <Picture 3>)
overall_soundscape: Only the natural sounds of the actions on screen.
non_diegetic_music: N/A
```

</details>

<details><summary>G8 · shots #25–#27 · 3.2s</summary>

- reference images: source frames of shots #25, #26, #27 (subtitles erased)

Draft prompt (in MiniMax H3 / H3 Max's layout; check it and put the final into remake/prompts.json before generating):

```text
integrated_multimodal_description: Generate the shots below in order in one go, hard cuts between them; each shot takes composition, size and camera from its source frame image. Vertical 9:16; three-quarter key + fill, soft light, warm tones, background sharp.
[Shot 1] Slow push-in on: Close-up of robot arm joint and printed layers, sky. (composition: <Picture 1>)
[Shot 2] At 00:01.168, the camera cuts to: Slow push-in on: Phoenix arm laying a round foundation. (composition: <Picture 2>)
[Shot 3] At 00:02.086, the camera cuts to: Slow push-in on: Site shot of foundation with huge '24 HOURS' title. (composition: <Picture 3>)
overall_soundscape: Only the natural sounds of the actions on screen.
non_diegetic_music: N/A
```

</details>

<details><summary>G9 · shots #31–#33 · 1.8s</summary>

- reference images: source frames of shots #31, #32, #33 (subtitles erased)

Draft prompt (in MiniMax H3 / H3 Max's layout; check it and put the final into remake/prompts.json before generating):

```text
integrated_multimodal_description: Generate the shots below in order in one go, hard cuts between them; each shot takes composition, size and camera from its source frame image. Vertical 9:16; three-quarter key + fill, soft light, warm tones, background sharp.
[Shot 1] Slow push-in on: AI-generated mid-century house exterior in forest, ICON / VITRUVIUS.AI watermark. (composition: <Picture 1>)
[Shot 2] At 00:00.459, the camera cuts to: Slow push-in on: AI-generated wood-and-glass living room, watermark. (composition: <Picture 2>)
[Shot 3] At 00:01.293, the camera cuts to: Slow push-in on: AI-generated interior with wood cabinets and glass door, push. (composition: <Picture 3>)
overall_soundscape: Only the natural sounds of the actions on screen.
non_diegetic_music: N/A
```

</details>

<details><summary>G10 · shots #37 · 1.1s</summary>

- reference images: source frames of shots #37 (subtitles erased)

Draft prompt (in MiniMax H3 / H3 Max's layout; check it and put the final into remake/prompts.json before generating):

```text
integrated_multimodal_description: Generate the shots below in order in one go, hard cuts between them; each shot takes composition, size and camera from its source frame image. Vertical 9:16; three-quarter key + fill, soft light, warm tones, background sharp.
[Shot 1] Slow push-in on: Library of models on white morphing into a coloured floor plan. (composition: <Picture 1>)
overall_soundscape: Only the natural sounds of the actions on screen.
non_diegetic_music: N/A
```

</details>

<details><summary>G11 · shots #39 · 1.0s</summary>

- reference images: source frames of shots #39 (subtitles erased)

Draft prompt (in MiniMax H3 / H3 Max's layout; check it and put the final into remake/prompts.json before generating):

```text
integrated_multimodal_description: Generate the shots below in order in one go, hard cuts between them; each shot takes composition, size and camera from its source frame image. Vertical 9:16; three-quarter key + fill, soft light, warm tones, background sharp.
[Shot 1] Slow push-in on: Aerial render of a planned community with roads and greenery. (composition: <Picture 1>)
overall_soundscape: Only the natural sounds of the actions on screen.
non_diegetic_music: N/A
```

</details>

<details><summary>G12 · shots #43, #44 · 2.4s</summary>

- reference images: source frames of shots #43, #44 (subtitles erased)

Draft prompt (in MiniMax H3 / H3 Max's layout; check it and put the final into remake/prompts.json before generating):

```text
integrated_multimodal_description: Generate the shots below in order in one go, hard cuts between them; each shot takes composition, size and camera from its source frame image. Vertical 9:16; three-quarter key + fill, soft light, warm tones, background sharp.
[Shot 1] Slow push-in on: Printer nozzle against sky; huge '$25' wipes in. (composition: <Picture 1>)
[Shot 2] At 00:01.001, the camera cuts to: Slow push-in on: Nozzle extruding a wall; '$25/FT2' label. (composition: <Picture 2>)
overall_soundscape: Only the natural sounds of the actions on screen.
non_diegetic_music: N/A
```

</details>

<details><summary>G13 · shots #46–#49 · 2.7s</summary>

- reference images: source frames of shots #46, #47, #48, #49 (subtitles erased)

Draft prompt (in MiniMax H3 / H3 Max's layout; check it and put the final into remake/prompts.json before generating):

```text
integrated_multimodal_description: Generate the shots below in order in one go, hard cuts between them; each shot takes composition, size and camera from its source frame image. Vertical 9:16; three-quarter key + fill, soft light, warm tones, background sharp.
[Shot 1] Slow push-in on: Brown curved house with wooden roof on a lawn, push. (composition: <Picture 1>)
[Shot 2] At 00:00.667, the camera cuts to: Slow push-in on: Aerial villa with pool and solar roof. (composition: <Picture 2>)
[Shot 3] At 00:01.334, the camera cuts to: Slow push-in on: White interior with shelves and wall cavity. (composition: <Picture 3>)
[Shot 4] At 00:02.001, the camera cuts to: Slow push-in on: Modern flat-roof house with louvres and garden; caption '$99,000'. (composition: <Picture 4>)
overall_soundscape: Only the natural sounds of the actions on screen.
non_diegetic_music: N/A
```

</details>

<details><summary>G14 · shots #50, #51 · 1.3s</summary>

- reference images: source frames of shots #50, #51 (subtitles erased)

Draft prompt (in MiniMax H3 / H3 Max's layout; check it and put the final into remake/prompts.json before generating):

```text
integrated_multimodal_description: Generate the shots below in order in one go, hard cuts between them; each shot takes composition, size and camera from its source frame image. Vertical 9:16; three-quarter key + fill, soft light, warm tones, background sharp.
[Shot 1] Slow push-in on: White ribbed-wall house with child and dog (designer credit visible). (composition: <Picture 1>)
[Shot 2] At 00:00.667, the camera cuts to: Slow push-in on: Desert village render with pools and terracotta houses. (composition: <Picture 2>)
overall_soundscape: Only the natural sounds of the actions on screen.
non_diegetic_music: N/A
```

</details>

<details><summary>G15 · shots #53–#55 · 3.6s</summary>

- reference images: source frames of shots #53, #54, #55 (subtitles erased)

Draft prompt (in MiniMax H3 / H3 Max's layout; check it and put the final into remake/prompts.json before generating):

```text
integrated_multimodal_description: Generate the shots below in order in one go, hard cuts between them; each shot takes composition, size and camera from its source frame image. Vertical 9:16; three-quarter key + fill, soft light, warm tones, background sharp.
[Shot 1] Slow push-in on: Green-lit NASA lab with US flag and a gantry over a print bed. (composition: <Picture 1>)
[Shot 2] At 00:01.668, the camera cuts to: Slow push-in on: Futuristic interior with glass blocks and glowing screens. (composition: <Picture 2>)
[Shot 3] At 00:02.919, the camera cuts to: Slow push-in on: Mars habitat living area, blue strip lights; watermark 'Concept renders. Furniture is notional'. (composition: <Picture 3>)
overall_soundscape: Only the natural sounds of the actions on screen.
non_diegetic_music: N/A
```

</details>

<details><summary>G16 · shots #56–#58 · 3.1s</summary>

- reference images: source frames of shots #56, #57, #58 (subtitles erased)

Draft prompt (in MiniMax H3 / H3 Max's layout; check it and put the final into remake/prompts.json before generating):

```text
integrated_multimodal_description: Generate the shots below in order in one go, hard cuts between them; each shot takes composition, size and camera from its source frame image. Vertical 9:16; three-quarter key + fill, soft light, warm tones, background sharp.
[Shot 1] Slow push-in on: Open-plan habitat with white units and light panels. (composition: <Picture 1>)
[Shot 2] At 00:00.959, the camera cuts to: Slow push-in on: Habitat work area with glowing rings, desks and screens. (composition: <Picture 2>)
[Shot 3] At 00:02.252, the camera cuts to: Slow push-in on: NASA logo on a lab wall behind glass panels; holds to the end. (composition: <Picture 3>)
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

- Part 1: shots #29, #30 (26.0–30.5s); #30 use real screen recordings
- Part 2: shots #35, #36 (32.8–37.2s); #35, #36 use real screen recordings

Remake assets (all in the report folder; hand them over together with the data below to whoever writes the code, or to an LLM):
- `shots/shot_XXX_first.jpg` / `_last.jpg`: first / last frame of each shot at full size, for layout, type size and margins
- `shots/shot_XXX_strip.jpg`: key frames about every 0.5 s, to follow the animation
- `shots/shot_XXX_elements.jpg` and `_el_NN.jpg` / `_st_NN.jpg` / `_ly_NN.jpg`: full-size crop of every element once settled, numbered as in the motion timeline; redraw shapes from them, cut out icons, logos and illustrations that cannot be redrawn
- `packaging/overlays.ass`, `packaging/timeline.json`: timing, position and colour of the text

How to build the pictures (by the measured picture type):
- data chart: SVG / D3 scales for axes and marks, numbers counted up with interpolate(), bars / lines grown with spring()
- vector shapes: SVG shapes + interpolate() / spring() keyframes, positions and timing measured from the frame

| Shot | Time | Build | Picture | Camera | Colours | On-screen text |
|---|---|---|---|---|---|---|
| #29 | 26.0–29.3s | data chart | Black screen, ICON logo, then glowing ring animation resolving into the word 'Vitruvius'. | static frame, elements move inside it | white, orange | — |
| #30 | 29.3–30.5s | vector shapes | Dark UI with a search box typing 'mid century modern home'; result thumbnail loads. | static frame, elements move inside it | ground #000002 · #110f12 #232021 #807975 #6a5345 · drawn #827a76 #5e4b3f #ab7444 | — |
| #35 | 32.8–36.2s | data chart | Curved modern house renders zooming out into a mosaic of hundreds of thumbnails. | pull out 2%/s, picture drifts down | white, orange | fHom / 3D Printed Modern Hobbit Hole in / 3D Printed Mystical Beachfront / Natural Landscape / Theme Park Home / SIZE |
| #36 | 36.2–37.2s | data chart | Vitruvius UI grid of design cards, scrolling. | picture drifts up | white, orange | the customization / ef Home / 3D Printed Modern Hobbit Hole in / 3D Printed Mystical Beachfront / Hyper Modern G / Natural Landscape |

Per-shot motion timeline (measured: positions in % of frame width / height, colours sampled once the element settles; read together with the key-frame strip)

<details class="ref"><summary>Motion #29 26.0–29.3s · 0 events</summary>

- No element motion measured (still picture or only slight changes)

</details>

<details class="ref"><summary>Motion #30 29.3–30.5s · 1 events</summary>

![#30 29.3–30.5s](shots/shot_030_strip.jpg)

- Ground #000002; other main colours #110f12 #232021 #807975 #6a5345; drawn layer #827a76 #5e4b3f #ab7444
Element crops (numbers match the motion list below; L = the continuously moving layer mid-shot and at the end, S = elements that never move), full-size files in `shots/`:

![#30 29.3–30.5s](shots/shot_030_elements.jpg)

- S1. never moves: shape / text block · x 47%–53%, y 96%–100% · #0b090c · [crop](shots/shot_030_st_01.jpg)
- S2. never moves: shape / text block · x 40%–44%, y 99%–100% · #0b090c · [crop](shots/shot_030_st_02.jpg)
- [crop L1](shots/shot_030_ly_01.jpg) [crop L2](shots/shot_030_ly_02.jpg) · Continuous layer: 19% of the frame moves through the whole shot (x 0%–100%, y 0%–100%), e.g. drifting gradients, particle flow, breathing glow
1. 30.39–30.45s · top (x 0%–100%, y 4%–34%) · appears, instant · #6d624d · text “Mid-century modern home / SEND” · [crop](shots/shot_030_el_01.jpg)

</details>

<details class="ref"><summary>Motion #35 32.8–36.2s · 0 events</summary>

- No element motion measured (still picture or only slight changes)

</details>

<details class="ref"><summary>Motion #36 36.2–37.2s · 0 events</summary>

- No element motion measured (still picture or only slight changes)

</details>

### Acting and emotion

In a prompt, describe the visible expression and movement rather than words like “happy” or “sad”, and keep it smaller rather than bigger (strong emotion words tend to give mask faces and forced smiles); get the expression right in the first frame; for shots with lines, make the voice with its delivery first and let the picture act to it. For generated shots the Face and Movement below are already in the generation-unit prompts.

| Shot | Who | Emotion (strength) | Face | Movement / change | Delivery | How to get it |
|---|---|---|---|---|---|---|
| #6 | Kane Kallaway | excited (medium) ★key | eyes to lens, brows raised on stress words, mouth wide on emphasis | head tilts and small nods, one or both hands gesturing at chest height, leans toward camera on the rehook word | fast, upbeat explainer, pitch rises on the stress word | actor plays it |
| #14 | Kane Kallaway | excited (medium) ★key | eyes to lens, brows raised on stress words, mouth wide on emphasis | head tilts and small nods, one or both hands gesturing at chest height, leans toward camera on the rehook word | fast, upbeat explainer, pitch rises on the stress word | actor plays it |
| #16 | Kane Kallaway | excited (medium) ★key | eyes to lens, brows raised on stress words, mouth wide on emphasis | head tilts and small nods, one or both hands gesturing at chest height, leans toward camera on the rehook word | fast, upbeat explainer, pitch rises on the stress word | actor plays it |
| #21 | Kane Kallaway | excited (medium) ★key | eyes to lens, brows raised on stress words, mouth wide on emphasis | head tilts and small nods, one or both hands gesturing at chest height, leans toward camera on the rehook word | fast, upbeat explainer, pitch rises on the stress word | actor plays it |
| #28 | Kane Kallaway | excited (medium) ★key | eyes to lens, brows raised on stress words, mouth wide on emphasis | head tilts and small nods, one or both hands gesturing at chest height, leans toward camera on the rehook word | fast, upbeat explainer, pitch rises on the stress word | actor plays it |
| #34 | Kane Kallaway | excited (medium) ★key | eyes to lens, brows raised on stress words, mouth wide on emphasis | head tilts and small nods, one or both hands gesturing at chest height, leans toward camera on the rehook word | fast, upbeat explainer, pitch rises on the stress word | actor plays it |
| #38 | Kane Kallaway | excited (medium) ★key | eyes to lens, brows raised on stress words, mouth wide on emphasis | head tilts and small nods, one or both hands gesturing at chest height, leans toward camera on the rehook word | fast, upbeat explainer, pitch rises on the stress word | actor plays it |
| #42 | Kane Kallaway | excited (medium) ★key | eyes to lens, brows raised on stress words, mouth wide on emphasis | head tilts and small nods, one or both hands gesturing at chest height, leans toward camera on the rehook word | fast, upbeat explainer, pitch rises on the stress word | actor plays it |
| #45 | Kane Kallaway | excited (medium) ★key | eyes to lens, brows raised on stress words, mouth wide on emphasis | head tilts and small nods, one or both hands gesturing at chest height, leans toward camera on the rehook word | fast, upbeat explainer, pitch rises on the stress word | actor plays it |
| #52 | Kane Kallaway | excited (medium) ★key | eyes to lens, brows raised on stress words, mouth wide on emphasis | head tilts and small nods, one or both hands gesturing at chest height, leans toward camera on the rehook word | fast, upbeat explainer, pitch rises on the stress word | actor plays it |

- **actor plays it**: Filmed: hand the face, movement and delivery to the actor as direction, and rehearse the pauses and tone against the original once

### Edit

- Cut in the order and lengths of the shot list
- Approach: Split screen (b-roll top ~45%, speaker bottom ~55%) for 77% of the time; 10 full-frame punch-in cuts on rehook lines carry large white glow keywords; gold serif word-by-word captions on the split; red-box keyword labels and oversized white labels on the b-roll; b-roll changes about every 0.9 s.
- Rhythm: 56.6 cuts per minute, 1.03s average live-action shot; 5 camera set-up(s) / location(s); 0 jump cut(s) and 0 punch-in(s) within the same set-up; inserts (screenshots / screen recordings / cards / stock) take 78%; 100% of cuts land in pauses of the speech (cutting on breaths); transitions cut×43, jump cut×14

## Appendix

### Shot by shot

Each shot has two parts: what is visible on screen, and how the tools infer it was made (with the basis); remake prompts last. Folded by default.

<details class="ref"><summary>#1 00:00.000–00:00.501 · 3D render + code / editor overlays (subtitles, static graphics)</summary>

![shot_001](shots/shot_001.jpg)

**Visible on screen** (check against the frames)
- Picture: Close-up of layered concrete wall being extruded under a printer gantry, sky behind; red arrow + 'FUTURE OF HOMEBUILDING' box fades in.
- Framing / light: medium close-up; centred; camera push-in; key light frontal (from the camera side; both sides of the subject about equally bright); soft light (almost no lit / shadow edge); neutral tone
- Text on objects in the scene (not subtitles): 3D printed, This company
- Text track (subtitle/middle): HO / FUTURE / HOMEBUIL
- [AI assistant review] Split screen: top half is b-roll, bottom half Kallaway on camera with gold subtitle. The tool's 'AI video / live action' guess reflects transcode noise loss, not generation: clean geometry and promo-style lighting, stable perspective (3D render, possibly real promo footage).

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: 3D render 42%, live action 28%, AI-generated video 17% (fused_agent)
- Material: rendered by the creator
- Basis (tool measurements, not necessarily visible to the eye):
  - Low-light shot: 32% of the frame is near-black but grainy (not a solid fill), flat blocks cover only 3% of the lit part, and there is a face: the flat blocks / small palette come from crushed shadows, not counted as rendered texture
  - Photographic texture: noise σ=0.27, 97 colours, 10% flat blocks
  - Platform transcode (Douyin/TikTok) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: 3D render: a video model gives an approximation (see the generation units); for precise multiple angles, model in 3D and render in Blender
  - First-frame image prompt: Top-half 9:16 crop: Close-up of layered concrete wall being extruded under a printer gantry, sky behind; red arrow + 'FUTURE OF HOMEBUILDING' box fades in.

</details>

<details class="ref"><summary>#2 00:00.501–00:01.585 · 3D render + code / editor overlays (subtitles)</summary>

![shot_002](shots/shot_002.jpg)

**Visible on screen** (check against the frames)
- Picture: Printer head over a grey layered wall, trees and sky; push in.
- Framing / light: medium close-up; centred; camera pan / track; key light frame left, three-quarter front; soft light (wide lit-to-shadow ramp); cool tone
- Text on objects in the scene (not subtitles): 3D printed, an entire
- Text track (subtitle/middle): FUTUREOF / HOMEBUILDIN / HOMEBUILDING
- [AI assistant review] Split screen: top half is b-roll, bottom half Kallaway on camera with gold subtitle. The tool's 'AI video / live action' guess reflects transcode noise loss, not generation: clean geometry and promo-style lighting, stable perspective (3D render, possibly real promo footage).

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: 3D render 49%, live action 24%, AI-generated video 14% (fused_agent)
- Material: rendered by the creator
- Basis (tool measurements, not necessarily visible to the eye):
  - Photographic texture: noise σ=0.29, 180 colours, 9% flat blocks
  - Platform transcode (Douyin/TikTok) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: 3D render: a video model gives an approximation (see the generation units); for precise multiple angles, model in 3D and render in Blender
  - First-frame image prompt: Top-half 9:16 crop: Printer head over a grey layered wall, trees and sky; push in.

</details>

<details class="ref"><summary>#3 00:01.585–00:02.794 · 3D render + code / editor overlays (subtitles)</summary>

![shot_003](shots/shot_003.jpg)

**Visible on screen** (check against the frames)
- Picture: Aerial render of a neighbourhood of white and tan roofs.
- Framing / light: medium close-up; centred; camera pull-out; key light frame left, three-quarter front; soft light (wide lit-to-shadow ramp); neutral tone
- Text on objects in the scene (not subtitles): neighborhood.
- Text track (subtitle/middle): FUTUREOF / HOMEBUILDING
- [AI assistant review] Split screen: top half is b-roll, bottom half Kallaway on camera with gold subtitle. The tool's 'AI video / live action' guess reflects transcode noise loss, not generation: clean geometry, archviz materials and lighting, stable perspective (3D render).

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: 3D render 52%, AI-generated video 22%, live action 11% (fused_agent)
- Material: rendered by the creator
- Basis (tool measurements, not necessarily visible to the eye):
  - Low-light shot: 27% of the frame is near-black but grainy (not a solid fill), flat blocks cover only 3% of the lit part, and there is a face: the flat blocks / small palette come from crushed shadows, not counted as rendered texture
  - Photographic texture: noise σ=0.41, 257 colours, 11% flat blocks
  - Platform transcode (Douyin/TikTok) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: 3D render: a video model gives an approximation (see the generation units); for precise multiple angles, model in 3D and render in Blender
  - First-frame image prompt: Top-half 9:16 crop: Aerial render of a neighbourhood of white and tan roofs.

</details>

<details class="ref"><summary>#4 00:02.794–00:03.629 · 3D render + code / editor overlays (subtitles, static graphics)</summary>

![shot_004](shots/shot_004.jpg)

**Visible on screen** (check against the frames)
- Picture: Aerial render of a dense suburb; circular face inset of Kallaway top-left; small red label 'All those houses'.
- Framing / light: medium close-up; left of centre; camera pull-out; key light frame left (side light); medium-soft; neutral tone
- Text on objects in the scene (not subtitles): 3D PRINTING, AFFORDABLE HOMES, were printed
- Text track (subtitle/middle): All those houses
- [AI assistant review] Split screen: top half is b-roll, bottom half Kallaway on camera with gold subtitle. The tool's 'AI video / live action' guess reflects transcode noise loss, not generation: clean geometry, archviz materials and lighting, stable perspective (3D render).

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: 3D render 50%, AI-generated video 22%, live action 12% (fused_agent)
- Material: rendered by the creator
- Basis (tool measurements, not necessarily visible to the eye):
  - Photographic texture: noise σ=0.78, 275 colours, 2% flat blocks

- Remake: 3D render: a video model gives an approximation (see the generation units); for precise multiple angles, model in 3D and render in Blender
  - First-frame image prompt: Top-half 9:16 crop: Aerial render of a dense suburb; circular face inset of Kallaway top-left; small red label 'All those houses'.

</details>

<details class="ref"><summary>#5 00:03.629–00:06.173 · 3D render + code / editor overlays (subtitles)</summary>

![shot_005](shots/shot_005.jpg)

**Visible on screen** (check against the frames)
- Picture: Concrete boom pump printing a rounded beige house; label '3D PRINTING / AFFORDABLE HOMES' with red arrow; face inset.
- Framing / light: medium shot; left of centre; camera pull-out; key light frame left, three-quarter front; soft light (wide lit-to-shadow ramp); cool tone
- Text on objects in the scene (not subtitles): But
- Text track (subtitle/bottom): 3D PRINTING / AFFORDABLE HOMES
- Text track (subtitle/middle): were printed / with those / giant machines.
- [AI assistant review] Split screen: top half is b-roll, bottom half Kallaway on camera with gold subtitle. The tool's 'AI video / live action' guess reflects transcode noise loss, not generation: clean geometry and promo-style lighting, stable perspective (3D render, possibly real promo footage).

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: 3D render 48%, live action 25%, AI-generated video 15% (fused_agent)
- Material: rendered by the creator
- Basis (tool measurements, not necessarily visible to the eye):
  - Photographic texture: noise σ=0.23, 184 colours, 17% flat blocks
  - Platform transcode (Douyin/TikTok) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: 3D render: a video model gives an approximation (see the generation units); for precise multiple angles, model in 3D and render in Blender
  - First-frame image prompt: Top-half 9:16 crop: Concrete boom pump printing a rounded beige house; label '3D PRINTING / AFFORDABLE HOMES' with red arrow; face inset.

</details>

<details class="ref"><summary>#6 00:06.173–00:06.798 · live action; brings in real material (live footage)</summary>

![shot_006](shots/shot_006.jpg)

**Visible on screen** (check against the frames)
- Picture: Full-frame talking head, big white glow word 'But' then 'this...'.
- Acting: excited (medium) · eyes to lens, brows raised on stress words, mouth wide on emphasis; delivery: fast, upbeat explainer, pitch rises on the stress word
- Camera / lighting: close-up; eye level; tripod or fixed mount; night / low-light ambient, no dedicated fill; key light frame left, three-quarter front; lighting ratio about 2.0:1 (1.0 stops); hard light (sharp shadow edge)
- Text track (text/middle): this...
- [AI assistant review] Full-frame talking head: Kallaway on camera, real optical depth of field, natural skin and hand motion; no generative artefacts. Fabricated 'AI video' label from the tool is wrong.

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: live action 75%, AI-generated video 8%, AI avatar (talking head) 6% (fused_agent)
- Material: the user's real material: live footage
- Basis (tool measurements, not necessarily visible to the eye):
  - Low-light shot: 44% of the frame is near-black but grainy (not a solid fill), flat blocks cover only 5% of the lit part, and there is a face: the flat blocks / small palette come from crushed shadows, not counted as rendered texture
  - Photographic texture: noise σ=0.16, 78 colours, 25% flat blocks
  - Platform transcode (Douyin/TikTok) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: Source is live action: reshoot per the shooting plan (shot size / camera setup / lighting); run rea-video plan --mode ai to remake with AI instead; real material the user must supply: live footage (whole frame)

</details>

<details class="ref"><summary>#7 00:06.798–00:07.633 · AI-generated video + code / editor overlays (subtitles, static graphics)</summary>

![shot_007](shots/shot_007.jpg)

**Visible on screen** (check against the frames)
- Picture: Aerial of printed grey walls with tiny workers.
- Framing / light: medium close-up; centred; key light frame left, three-quarter front; hard light (sharp shadow edge); neutral tone
- Text track (subtitle/middle): printed, / people can design
- [AI assistant review] Split screen: top half is b-roll, bottom half Kallaway on camera with gold subtitle. The tool's 'AI video / live action' guess reflects transcode noise loss, not generation: clean geometry and promo-style lighting, stable perspective (3D render, possibly real promo footage).

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: AI-generated video 45%, live action 37%, AI avatar (talking head) 6% (fused_agent)
- ⚠️ To confirm: Live action / stop motion or AI, to confirm: no AIGC label; 24fps-source marks appear in AI video, stop motion and cinema-camera footage alike
- ⚠️ Disputed: Tools say AI-generated video, the image review says 3D render; on the AI / live-action axis the fusion follows the tools (eval-calibrated): check the frames to see whether the review's evidence is really visible
- Material: AI-generated
- Basis (tool measurements, not necessarily visible to the eye):
  - Low-light shot: 25% of the frame is near-black but grainy (not a solid fill), flat blocks cover only 1% of the lit part, and there is a face: the flat blocks / small palette come from crushed shadows, not counted as rendered texture
  - Photographic texture: noise σ=0.33, 93 colours, 9% flat blocks
  - Platform transcode (Douyin/TikTok) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: Source is AI-generated: remake it with a video model; which shots share a call and what it is fed (the source clip, keyframes or first / last frames) depend on the chosen model, see the generation units in the remake plan
  - First-frame image prompt: Top-half 9:16 crop: Aerial of printed grey walls with tiny workers.

</details>

<details class="ref"><summary>#8 00:07.633–00:08.717 · 3D render + code / editor overlays (subtitles)</summary>

![shot_008](shots/shot_008.jpg)

**Visible on screen** (check against the frames)
- Picture: White clay-like dome house models rotating.
- Framing / light: medium close-up; centred; key light frame left, three-quarter front; soft light (wide lit-to-shadow ramp); neutral tone
- Text track (subtitle/middle): people can design / wild
- [AI assistant review] Split screen: top half is b-roll, bottom half Kallaway on camera with gold subtitle. The tool's 'AI video / live action' guess reflects transcode noise loss, not generation: clean geometry, archviz materials and lighting, stable perspective (3D render).

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: 3D render 69%, AI-generated video 12%, live action 6% (fused_agent)
- Material: rendered by the creator
- Basis (tool measurements, not necessarily visible to the eye):
  - Platform transcode (Douyin/TikTok) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content
  - 100% of sampled frames show a frontal face on a fixed camera, voice on the audio track

- Remake: 3D render: a video model gives an approximation (see the generation units); for precise multiple angles, model in 3D and render in Blender
  - First-frame image prompt: Top-half 9:16 crop: White clay-like dome house models rotating.

</details>

<details class="ref"><summary>#9 00:08.717–00:09.593 · 3D render + code / editor overlays (subtitles)</summary>

![shot_009](shots/shot_009.jpg)

**Visible on screen** (check against the frames)
- Picture: Grid of many house models on white ground, camera pans.
- Framing / light: medium close-up; centred; camera pan / track; key light frame left, three-quarter front; soft light (wide lit-to-shadow ramp); neutral tone
- Text track (subtitle/middle): looking homes / actually
- [AI assistant review] Split screen: top half is b-roll, bottom half Kallaway on camera with gold subtitle. The tool's 'AI video / live action' guess reflects transcode noise loss, not generation: clean geometry, archviz materials and lighting, stable perspective (3D render).

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: 3D render 70%, AI-generated video 12%, live action 6% (fused_agent)
- Material: rendered by the creator
- Basis (tool measurements, not necessarily visible to the eye):
  - Platform transcode (Douyin/TikTok) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: 3D render: a video model gives an approximation (see the generation units); for precise multiple angles, model in 3D and render in Blender
  - First-frame image prompt: Top-half 9:16 crop: Grid of many house models on white ground, camera pans.

</details>

<details class="ref"><summary>#10 00:09.593–00:10.344 · 3D render + code / editor overlays (text labels)</summary>

![shot_010](shots/shot_010.jpg)

**Visible on screen** (check against the frames)
- Picture: White dome homes cluster, slow push.
- Framing / light: medium close-up; centred; key light frame left, three-quarter front; soft light (wide lit-to-shadow ramp); neutral tone
- Text track (text/middle): actually
- [AI assistant review] Split screen: top half is b-roll, bottom half Kallaway on camera with gold subtitle. The tool's 'AI video / live action' guess reflects transcode noise loss, not generation: clean geometry, archviz materials and lighting, stable perspective (3D render).

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: 3D render 71%, AI-generated video 12%, live action 6% (fused_agent)
- Material: rendered by the creator
- Basis (tool measurements, not necessarily visible to the eye):
  - Platform transcode (Douyin/TikTok) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: 3D render: a video model gives an approximation (see the generation units); for precise multiple angles, model in 3D and render in Blender
  - First-frame image prompt: Top-half 9:16 crop: White dome homes cluster, slow push.

</details>

<details class="ref"><summary>#11 00:10.344–00:10.594 · 3D render + code / editor overlays (text labels)</summary>

![shot_011](shots/shot_011.jpg)

**Visible on screen** (check against the frames)
- Picture: Wood-ceiling open-plan interior render.
- Framing / light: medium close-up; centred; camera push-in; key light frontal (from the camera side; both sides of the subject about equally bright); soft light (wide lit-to-shadow ramp); neutral tone
- Text track (text/middle): affordable
- [AI assistant review] Split screen: top half is b-roll, bottom half Kallaway on camera with gold subtitle. The tool's 'AI video / live action' guess reflects transcode noise loss, not generation: clean geometry, archviz materials and lighting, stable perspective (3D render).

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: 3D render 54%, AI-generated video 21%, live action 11% (fused_agent)
- Material: rendered by the creator
- Basis (tool measurements, not necessarily visible to the eye):
  - Low-light shot: 26% of the frame is near-black but grainy (not a solid fill), flat blocks cover only 1% of the lit part, and there is a face: the flat blocks / small palette come from crushed shadows, not counted as rendered texture
  - Photographic texture: noise σ=0.39, 196 colours, 8% flat blocks
  - Platform transcode (Douyin/TikTok) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: 3D render: a video model gives an approximation (see the generation units); for precise multiple angles, model in 3D and render in Blender
  - First-frame image prompt: Top-half 9:16 crop: Wood-ceiling open-plan interior render.

</details>

<details class="ref"><summary>#12 00:10.594–00:10.844 · 3D render + code / editor overlays (text labels)</summary>

![shot_012](shots/shot_012.jpg)

**Visible on screen** (check against the frames)
- Picture: Warm kitchen interior render, two people at an island.
- Framing / light: medium close-up; centred; key light frame left, three-quarter front; soft light (wide lit-to-shadow ramp); warm tone
- Text track (text/middle): affordable
- [AI assistant review] Split screen: top half is b-roll, bottom half Kallaway on camera with gold subtitle. The tool's 'AI video / live action' guess reflects transcode noise loss, not generation: clean geometry, archviz materials and lighting, stable perspective (3D render).

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: 3D render 61%, AI-generated video 17%, live action 8% (fused_agent)
- Material: rendered by the creator
- Basis (tool measurements, not necessarily visible to the eye):
  - Low-light shot: 26% of the frame is near-black but grainy (not a solid fill), flat blocks cover only 6% of the lit part, and there is a face: the flat blocks / small palette come from crushed shadows, not counted as rendered texture
  - Photographic texture: noise σ=0.24, 155 colours, 12% flat blocks
  - Platform transcode (Douyin/TikTok) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content
  - 100% of sampled frames show a frontal face on a fixed camera, voice on the audio track

- Remake: 3D render: a video model gives an approximation (see the generation units); for precise multiple angles, model in 3D and render in Blender
  - First-frame image prompt: Top-half 9:16 crop: Warm kitchen interior render, two people at an island.

</details>

<details class="ref"><summary>#13 00:10.844–00:11.220 · 3D render + code / editor overlays (text labels)</summary>

![shot_013](shots/shot_013.jpg)

**Visible on screen** (check against the frames)
- Picture: Porch with two people at a table, garden.
- Framing / light: medium close-up; centred; camera push-in; key light frame left, three-quarter front; soft light (wide lit-to-shadow ramp); neutral tone
- Text track (text/middle): The
- [AI assistant review] Split screen: top half is b-roll, bottom half Kallaway on camera with gold subtitle. The tool's 'AI video / live action' guess reflects transcode noise loss, not generation: clean geometry, archviz materials and lighting, stable perspective (3D render).

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: 3D render 54%, AI-generated video 21%, live action 10% (fused_agent)
- Material: rendered by the creator
- Basis (tool measurements, not necessarily visible to the eye):
  - Low-light shot: 26% of the frame is near-black but grainy (not a solid fill), flat blocks cover only 6% of the lit part, and there is a face: the flat blocks / small palette come from crushed shadows, not counted as rendered texture
  - Photographic texture: noise σ=0.41, 252 colours, 11% flat blocks
  - Platform transcode (Douyin/TikTok) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: 3D render: a video model gives an approximation (see the generation units); for precise multiple angles, model in 3D and render in Blender
  - First-frame image prompt: Top-half 9:16 crop: Porch with two people at a table, garden.

</details>

<details class="ref"><summary>#14 00:11.220–00:12.012 · live action + code / editor overlays (text labels); brings in real material (live footage)</summary>

![shot_014](shots/shot_014.jpg)

**Visible on screen** (check against the frames)
- Picture: Full-frame talking head; white words 'The... behind... this'.
- Acting: excited (medium) · eyes to lens, brows raised on stress words, mouth wide on emphasis; delivery: fast, upbeat explainer, pitch rises on the stress word
- Camera / lighting: close-up; eye level; tripod or fixed mount; night / low-light ambient, no dedicated fill; key light frontal (from the camera side; both sides of the subject about equally bright); lighting ratio about 1.0:1 (0.0 stops); soft light (almost no lit / shadow edge)
- Text on objects in the scene (not subtitles): is called
- Text track (text/middle): behind
- [AI assistant review] Full-frame talking head: Kallaway on camera, real optical depth of field, natural skin and hand motion; no generative artefacts. Fabricated 'AI video' label from the tool is wrong.

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: live action 75%, AI-generated video 8%, AI avatar (talking head) 6% (fused_agent)
- Material: the user's real material: live footage
- Basis (tool measurements, not necessarily visible to the eye):
  - Low-light shot: 46% of the frame is near-black but grainy (not a solid fill), flat blocks cover only 4% of the lit part, and there is a face: the flat blocks / small palette come from crushed shadows, not counted as rendered texture
  - Photographic texture: noise σ=0.14, 79 colours, 28% flat blocks
  - Platform transcode (Douyin/TikTok) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: Source is live action: reshoot per the shooting plan (shot size / camera setup / lighting); run rea-video plan --mode ai to remake with AI instead; real material the user must supply: live footage (whole frame)

</details>

<details class="ref"><summary>#15 00:12.012–00:13.138 · 3D render + code / editor overlays (static graphics)</summary>

![shot_015](shots/shot_015.jpg)

**Visible on screen** (check against the frames)
- Picture: Wide render of a printer building a grey house on a lawn; ICON logo pops in on 'Icon'.
- Framing / light: medium close-up; centred; camera pan / track; key light frame left, three-quarter front; soft light (wide lit-to-shadow ramp); neutral tone
- Text on objects in the scene (not subtitles): And to build
- Text track (text/middle): Icon.
- [AI assistant review] Split screen: top half is b-roll, bottom half Kallaway on camera with gold subtitle. The tool's 'AI video / live action' guess reflects transcode noise loss, not generation: clean geometry and promo-style lighting, stable perspective (3D render, possibly real promo footage).

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: 3D render 37%, live action 31%, AI-generated video 18% (fused_agent)
- Material: rendered by the creator
- Basis (tool measurements, not necessarily visible to the eye):
  - Low-light shot: 25% of the frame is near-black but grainy (not a solid fill), flat blocks cover only 4% of the lit part, and there is a face: the flat blocks / small palette come from crushed shadows, not counted as rendered texture
  - Photographic texture: noise σ=0.27, 145 colours, 11% flat blocks
  - Platform transcode (Douyin/TikTok) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: 3D render: a video model gives an approximation (see the generation units); for precise multiple angles, model in 3D and render in Blender
  - First-frame image prompt: Top-half 9:16 crop: Wide render of a printer building a grey house on a lawn; ICON logo pops in on 'Icon'.

</details>

<details class="ref"><summary>#16 00:13.138–00:13.847 · live action + code / editor overlays (text labels); brings in real material (live footage)</summary>

![shot_016](shots/shot_016.jpg)

**Visible on screen** (check against the frames)
- Picture: Full-frame talking head, gold caption 'And to build their homes,'.
- Acting: excited (medium) · eyes to lens, brows raised on stress words, mouth wide on emphasis; delivery: fast, upbeat explainer, pitch rises on the stress word
- Camera / lighting: close-up; eye level; tripod or fixed mount; low key (subject lit on its own, background held black); key light frame left (side light); lighting ratio about 2.9:1 (1.6 stops); hard light (sharp shadow edge)
- Text track (text/middle): their homes,
- [AI assistant review] Full-frame talking head: Kallaway on camera, real optical depth of field, natural skin and hand motion; no generative artefacts. Fabricated 'AI video' label from the tool is wrong.

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: live action 76%, AI-generated video 8%, AI avatar (talking head) 6% (fused_agent)
- Material: the user's real material: live footage
- Basis (tool measurements, not necessarily visible to the eye):
  - Low-light shot: 54% of the frame is near-black but grainy (not a solid fill), flat blocks cover only 4% of the lit part, and there is a face: the flat blocks / small palette come from crushed shadows, not counted as rendered texture
  - Photographic texture: noise σ=0.12, 70 colours, 31% flat blocks
  - Platform transcode (Douyin/TikTok) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: Source is live action: reshoot per the shooting plan (shot size / camera setup / lighting); run rea-video plan --mode ai to remake with AI instead; real material the user must supply: live footage (whole frame)

</details>

<details class="ref"><summary>#17 00:13.847–00:15.015 · live action + code / editor overlays (subtitles, static graphics); brings in real material (live footage)</summary>

![shot_017](shots/shot_017.jpg)

**Visible on screen** (check against the frames)
- Picture: Man in dark hoodie sketching on a tablet in front of a whiteboard of robot concepts (company footage).
- Camera / lighting: medium close-up; moving camera (gimbal / handheld pan); soft frontal light (flat light); key light frontal (from the camera side; both sides of the subject about equally bright); lighting ratio about 1.3:1 (0.4 stops); soft light (wide lit-to-shadow ramp)
- Text track (subtitle/middle): they designed / two / state-of-the-art
- [AI assistant review] Split screen: top half is b-roll, bottom half Kallaway on camera with gold subtitle. The tool's 'AI video / live action' guess reflects transcode noise loss, not generation: real camera footage (not the creator's own: licensed or press clip).

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: live action 59%, film / TV footage 12%, AI-generated video 11% (fused_agent)
- ⚠️ To confirm: Live action or AI, to confirm: the platform transcode erased the noise cues; this shot carries no 24fps-source duplicate frames, but the file is not native 30fps throughout, needs an image reader
- Material: the user's real material: live footage
- Basis (tool measurements, not necessarily visible to the eye):
  - Platform transcode (Douyin/TikTok) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: Source is live action: reshoot per the shooting plan (shot size / camera setup / lighting); run rea-video plan --mode ai to remake with AI instead; real material the user must supply: live footage (whole frame)
  - First-frame image prompt: Top-half 9:16 crop: Man in dark hoodie sketching on a tablet in front of a whiteboard of robot concepts (company footage).

</details>

<details class="ref"><summary>#18 00:15.015–00:16.391 · 3D render + code / editor overlays (subtitles)</summary>

![shot_018](shots/shot_018.jpg)

**Visible on screen** (check against the frames)
- Picture: Grid of technical robot concept sketches, slow zoom.
- Framing / light: medium close-up; centred; camera push-in; key light frame left, three-quarter front; soft light (wide lit-to-shadow ramp); neutral tone
- Text track (subtitle/middle): state-of-the-art / robots.
- [AI assistant review] Split screen: top half is b-roll, bottom half Kallaway on camera with gold subtitle. The tool's 'AI video / live action' guess reflects transcode noise loss, not generation: static photo with slow push or pan, no independent motion inside the frame.

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: 3D render 42%, AI-generated video 21%, live action 18% (fused_agent)
- Material: rendered by the creator
- Basis (tool measurements, not necessarily visible to the eye):
  - Platform transcode (Douyin/TikTok) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: 3D render: a video model gives an approximation (see the generation units); for precise multiple angles, model in 3D and render in Blender

</details>

<details class="ref"><summary>#19 00:16.391–00:17.226 · 3D render + code / editor overlays (subtitles, static graphics)</summary>

![shot_019](shots/shot_019.jpg)

**Visible on screen** (check against the frames)
- Picture: White Vulcan printer on a slab, ICON mark; huge white 'VULCAN' label.
- Framing / light: medium close-up; centred; camera push-in; key light frame left (side light); medium-soft; cool tone
- Text on objects in the scene (not subtitles): PHOENIX, and the Phoenix., kon
- Text track (subtitle/middle): VULCAN
- Text track (subtitle/middle): The Vulcan
- [AI assistant review] Split screen: top half is b-roll, bottom half Kallaway on camera with gold subtitle. The tool's 'AI video / live action' guess reflects transcode noise loss, not generation: clean geometry and promo-style lighting, stable perspective (3D render, possibly real promo footage).

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: 3D render 49%, live action 23%, AI-generated video 14% (fused_agent)
- Material: rendered by the creator
- Basis (tool measurements, not necessarily visible to the eye):
  - Low-light shot: 28% of the frame is near-black but grainy (not a solid fill), flat blocks cover only 7% of the lit part, and there is a face: the flat blocks / small palette come from crushed shadows, not counted as rendered texture
  - Photographic texture: noise σ=0.26, 122 colours, 14% flat blocks
  - Platform transcode (Douyin/TikTok) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: 3D render: a video model gives an approximation (see the generation units); for precise multiple angles, model in 3D and render in Blender
  - First-frame image prompt: Top-half 9:16 crop: White Vulcan printer on a slab, ICON mark; huge white 'VULCAN' label.

</details>

<details class="ref"><summary>#20 00:17.226–00:18.060 · 3D render + code / editor overlays (text labels, static graphics)</summary>

![shot_020](shots/shot_020.jpg)

**Visible on screen** (check against the frames)
- Picture: Phoenix robot arm over a round concrete base, sky; huge white 'PHOENIX' label.
- Framing / light: medium close-up; centred; camera pan / track; key light frontal (from the camera side; both sides of the subject about equally bright); soft light (almost no lit / shadow edge); cool tone
- Text track (text/middle): PHOENIX
- Text track (text/middle): and the Phoenix.
- Text track (text/middle): Now the Phoenix
- [AI assistant review] Split screen: top half is b-roll, bottom half Kallaway on camera with gold subtitle. The tool's 'AI video / live action' guess reflects transcode noise loss, not generation: clean geometry, archviz materials and lighting, stable perspective (3D render).

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: 3D render 64%, AI-generated video 16%, live action 8% (fused_agent)
- Material: rendered by the creator
- Basis (tool measurements, not necessarily visible to the eye):
  - Photographic texture: noise σ=0.20, 159 colours, 18% flat blocks
  - Platform transcode (Douyin/TikTok) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: 3D render: a video model gives an approximation (see the generation units); for precise multiple angles, model in 3D and render in Blender
  - First-frame image prompt: Top-half 9:16 crop: Phoenix robot arm over a round concrete base, sky; huge white 'PHOENIX' label.

</details>

<details class="ref"><summary>#21 00:18.060–00:18.727 · live action + code / editor overlays (text labels); brings in real material (live footage)</summary>

![shot_021](shots/shot_021.jpg)

**Visible on screen** (check against the frames)
- Picture: Full-frame talking head, gold caption 'Now the Phoenix'.
- Acting: excited (medium) · eyes to lens, brows raised on stress words, mouth wide on emphasis; delivery: fast, upbeat explainer, pitch rises on the stress word
- Camera / lighting: close-up; eye level; tripod or fixed mount; low key (subject lit on its own, background held black); key light frame left, three-quarter front; lighting ratio about 2.1:1 (1.1 stops); medium-soft
- Text track (text/middle): is an insane feat
- [AI assistant review] Full-frame talking head: Kallaway on camera, real optical depth of field, natural skin and hand motion; no generative artefacts. Fabricated 'AI video' label from the tool is wrong.

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: live action 75%, AI-generated video 8%, AI avatar (talking head) 6% (fused_agent)
- Material: the user's real material: live footage
- Basis (tool measurements, not necessarily visible to the eye):
  - Low-light shot: 48% of the frame is near-black but grainy (not a solid fill), flat blocks cover only 4% of the lit part, and there is a face: the flat blocks / small palette come from crushed shadows, not counted as rendered texture
  - Photographic texture: noise σ=0.13, 83 colours, 29% flat blocks
  - Platform transcode (Douyin/TikTok) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: Source is live action: reshoot per the shooting plan (shot size / camera setup / lighting); run rea-video plan --mode ai to remake with AI instead; real material the user must supply: live footage (whole frame)

</details>

<details class="ref"><summary>#22 00:18.727–00:20.020 · 3D render + code / editor overlays (subtitles)</summary>

![shot_022](shots/shot_022.jpg)

**Visible on screen** (check against the frames)
- Picture: Truck carrying the printer along a road past hills; rounded 'o' logo plate.
- Framing / light: medium close-up; centred; camera pull-out; key light frame left, three-quarter front; soft light (wide lit-to-shadow ramp); neutral tone
- Text track (subtitle/middle): is an insane feat / of engineering.
- [AI assistant review] Split screen: top half is b-roll, bottom half Kallaway on camera with gold subtitle. The tool's 'AI video / live action' guess reflects transcode noise loss, not generation: clean geometry, archviz materials and lighting, stable perspective (3D render).

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: 3D render 54%, AI-generated video 21%, live action 10% (fused_agent)
- Material: rendered by the creator
- Basis (tool measurements, not necessarily visible to the eye):
  - Low-light shot: 29% of the frame is near-black but grainy (not a solid fill), flat blocks cover only 6% of the lit part, and there is a face: the flat blocks / small palette come from crushed shadows, not counted as rendered texture
  - Photographic texture: noise σ=0.26, 168 colours, 13% flat blocks
  - Platform transcode (Douyin/TikTok) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: 3D render: a video model gives an approximation (see the generation units); for precise multiple angles, model in 3D and render in Blender
  - First-frame image prompt: Top-half 9:16 crop: Truck carrying the printer along a road past hills; rounded 'o' logo plate.

</details>

<details class="ref"><summary>#23 00:20.020–00:20.979 · 3D render + code / editor overlays (text labels, static graphics)</summary>

![shot_023](shots/shot_023.jpg)

**Visible on screen** (check against the frames)
- Picture: Printer on a freshly graded lot, house walls behind.
- Framing / light: medium close-up; centred; camera pull-out; key light frame left, three-quarter front; soft light (wide lit-to-shadow ramp); neutral tone
- Text track (text/middle): It's a
- [AI assistant review] Split screen: top half is b-roll, bottom half Kallaway on camera with gold subtitle. The tool's 'AI video / live action' guess reflects transcode noise loss, not generation: clean geometry, archviz materials and lighting, stable perspective (3D render).

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: 3D render 57%, AI-generated video 19%, live action 10% (fused_agent)
- Material: rendered by the creator
- Basis (tool measurements, not necessarily visible to the eye):
  - Low-light shot: 24% of the frame is near-black but grainy (not a solid fill), flat blocks cover only 8% of the lit part, and there is a face: the flat blocks / small palette come from crushed shadows, not counted as rendered texture
  - Photographic texture: noise σ=0.31, 148 colours, 13% flat blocks
  - Platform transcode (Douyin/TikTok) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: 3D render: a video model gives an approximation (see the generation units); for precise multiple angles, model in 3D and render in Blender
  - First-frame image prompt: Top-half 9:16 crop: Printer on a freshly graded lot, house walls behind.

</details>

<details class="ref"><summary>#24 00:20.979–00:21.897 · 3D render + code / editor overlays (text labels, static graphics)</summary>

![shot_024](shots/shot_024.jpg)

**Visible on screen** (check against the frames)
- Picture: Multi-storey crane boom against clouds, push in.
- Framing / light: medium close-up; centred; key light frame left, three-quarter front; soft light (wide lit-to-shadow ramp); cool tone
- Text track (text/middle): multi-story crane
- [AI assistant review] Split screen: top half is b-roll, bottom half Kallaway on camera with gold subtitle. The tool's 'AI video / live action' guess reflects transcode noise loss, not generation: clean geometry, archviz materials and lighting, stable perspective (3D render).

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: 3D render 57%, AI-generated video 19%, live action 10% (fused_agent)
- Material: rendered by the creator
- Basis (tool measurements, not necessarily visible to the eye):
  - Low-light shot: 25% of the frame is near-black but grainy (not a solid fill), flat blocks cover only 7% of the lit part, and there is a face: the flat blocks / small palette come from crushed shadows, not counted as rendered texture
  - Photographic texture: noise σ=0.21, 137 colours, 13% flat blocks
  - Platform transcode (Douyin/TikTok) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: 3D render: a video model gives an approximation (see the generation units); for precise multiple angles, model in 3D and render in Blender
  - First-frame image prompt: Top-half 9:16 crop: Multi-storey crane boom against clouds, push in.

</details>

<details class="ref"><summary>#25 00:21.897–00:23.065 · 3D render + code / editor overlays (subtitles, title, static graphics)</summary>

![shot_025](shots/shot_025.jpg)

**Visible on screen** (check against the frames)
- Picture: Close-up of robot arm joint and printed layers, sky.
- Framing / light: medium close-up; centred; camera push-in; key light frontal (from the camera side; both sides of the subject about equally bright); soft light (wide lit-to-shadow ramp); cool tone
- Text track (subtitle/middle): that can lay / an entire / home foundation
- Text track (title/top): O
- [AI assistant review] Split screen: top half is b-roll, bottom half Kallaway on camera with gold subtitle. The tool's 'AI video / live action' guess reflects transcode noise loss, not generation: clean geometry, archviz materials and lighting, stable perspective (3D render).

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: 3D render 52%, AI-generated video 22%, live action 11% (fused_agent)
- Material: rendered by the creator
- Basis (tool measurements, not necessarily visible to the eye):
  - Low-light shot: 26% of the frame is near-black but grainy (not a solid fill), flat blocks cover only 3% of the lit part, and there is a face: the flat blocks / small palette come from crushed shadows, not counted as rendered texture
  - Photographic texture: noise σ=0.30, 124 colours, 11% flat blocks
  - Platform transcode (Douyin/TikTok) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: 3D render: a video model gives an approximation (see the generation units); for precise multiple angles, model in 3D and render in Blender
  - First-frame image prompt: Top-half 9:16 crop: Close-up of robot arm joint and printed layers, sky.

</details>

<details class="ref"><summary>#26 00:23.065–00:23.982 · 3D render + code / editor overlays (text labels, static graphics)</summary>

![shot_026](shots/shot_026.jpg)

**Visible on screen** (check against the frames)
- Picture: Phoenix arm laying a round foundation.
- Framing / light: medium close-up; centred; camera push-in; key light frame left, three-quarter front; soft light (wide lit-to-shadow ramp); cool tone
- Text track (text/middle): home foundation
- [AI assistant review] Split screen: top half is b-roll, bottom half Kallaway on camera with gold subtitle. The tool's 'AI video / live action' guess reflects transcode noise loss, not generation: clean geometry, archviz materials and lighting, stable perspective (3D render).

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: 3D render 67%, AI-generated video 13%, live action 6% (fused_agent)
- Material: rendered by the creator
- Basis (tool measurements, not necessarily visible to the eye):
  - Platform transcode (Douyin/TikTok) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: 3D render: a video model gives an approximation (see the generation units); for precise multiple angles, model in 3D and render in Blender
  - First-frame image prompt: Top-half 9:16 crop: Phoenix arm laying a round foundation.

</details>

<details class="ref"><summary>#27 00:23.982–00:25.108 · 3D render + code / editor overlays (text labels, static graphics)</summary>

![shot_027](shots/shot_027.jpg)

**Visible on screen** (check against the frames)
- Picture: Site shot of foundation with huge '24 HOURS' title.
- Framing / light: medium close-up; centred; key light frame left, three-quarter front; soft light (wide lit-to-shadow ramp); neutral tone
- Text on objects in the scene (not subtitles): here's
- Text track (text/middle): in just 24 hours.
- Text track (text/middle): HOURS
- [AI assistant review] Split screen: top half is b-roll, bottom half Kallaway on camera with gold subtitle. The tool's 'AI video / live action' guess reflects transcode noise loss, not generation: clean geometry and promo-style lighting, stable perspective (3D render, possibly real promo footage).

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: 3D render 37%, live action 31%, AI-generated video 18% (fused_agent)
- Material: rendered by the creator
- Basis (tool measurements, not necessarily visible to the eye):
  - Low-light shot: 30% of the frame is near-black but grainy (not a solid fill), flat blocks cover only 3% of the lit part, and there is a face: the flat blocks / small palette come from crushed shadows, not counted as rendered texture
  - Photographic texture: noise σ=0.31, 98 colours, 10% flat blocks
  - Platform transcode (Douyin/TikTok) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: 3D render: a video model gives an approximation (see the generation units); for precise multiple angles, model in 3D and render in Blender
  - First-frame image prompt: Top-half 9:16 crop: Site shot of foundation with huge '24 HOURS' title.

</details>

<details class="ref"><summary>#28 00:25.108–00:25.984 · live action + code / editor overlays (text labels); brings in real material (live footage)</summary>

![shot_028](shots/shot_028.jpg)

**Visible on screen** (check against the frames)
- Picture: Full-frame talking head; white words 'But' then 'wild...'.
- Acting: excited (medium) · eyes to lens, brows raised on stress words, mouth wide on emphasis; delivery: fast, upbeat explainer, pitch rises on the stress word
- Camera / lighting: close-up; eye level; tripod or fixed mount; low key (subject lit on its own, background held black); key light frame left (side light); lighting ratio about 3.3:1 (1.7 stops); soft light (wide lit-to-shadow ramp)
- Text track (text/middle): wild...
- [AI assistant review] Full-frame talking head: Kallaway on camera, real optical depth of field, natural skin and hand motion; no generative artefacts. Fabricated 'AI video' label from the tool is wrong.

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: live action 75%, AI-generated video 8%, AI avatar (talking head) 6% (fused_agent)
- Material: the user's real material: live footage
- Basis (tool measurements, not necessarily visible to the eye):
  - Low-light shot: 46% of the frame is near-black but grainy (not a solid fill), flat blocks cover only 5% of the lit part, and there is a face: the flat blocks / small palette come from crushed shadows, not counted as rendered texture
  - Photographic texture: noise σ=0.14, 77 colours, 26% flat blocks
  - Platform transcode (Douyin/TikTok) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: Source is live action: reshoot per the shooting plan (shot size / camera setup / lighting); run rea-video plan --mode ai to remake with AI instead; real material the user must supply: live footage (whole frame)

</details>

<details class="ref"><summary>#29 00:25.984–00:29.321 · code / template render</summary>

![shot_029](shots/shot_029.jpg)

**Visible on screen** (check against the frames)
- Picture: Black screen, ICON logo, then glowing ring animation resolving into the word 'Vitruvius'.
- Text track (text in the picture/middle): KOn / itruvius / Vitruvius / 3.3.24
- Text track (text in the picture/middle): Icon also built.. / Icon also built... / Vitruvius / an AI architect.
- Text track (text in the picture/middle): 3DPrinted Enchanted Farest / Bold and Whimsical Tree House / 038 / BATH
- Text track (text in the picture/middle): SIZE / ARCHITECT / CREATED / 3.3.24
- [AI assistant review] Split screen: top half is b-roll, bottom half Kallaway on camera with gold subtitle. The tool's 'AI video / live action' guess reflects transcode noise loss, not generation: motion-graphic card composited in an editor.

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: code / template render 66%, AI-generated video 7%, AI avatar (talking head) 6% (fused_agent)
- Material: rendered by the creator
- Basis (tool measurements, not necessarily visible to the eye):
  - Low-light shot: 68% of the frame is near-black but grainy (not a solid fill), flat blocks cover only 0% of the lit part, and there is a face: the flat blocks / small palette come from crushed shadows, not counted as rendered texture
  - Photographic texture: noise σ=0.10, 100 colours, 36% flat blocks
  - Platform transcode (Douyin/TikTok) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content
  - 100% of sampled frames show a frontal face on a fixed camera, voice on the audio track

- Remake: Code render: have a strong coding model (such as Claude Opus 5.5 or later, or the Gemini 4 series) rebuild it in code from the rhythm, key frames and layout, optionally on an HTML video framework such as HyperFrames or Remotion; 100% controllable, no video model needed

</details>

<details class="ref"><summary>#30 00:29.321–00:30.489 · screen recording / screenshot; brings in real material (UI screenshot)</summary>

![shot_030](shots/shot_030.jpg)

**Visible on screen** (check against the frames)
- Picture: Dark UI with a search box typing 'mid century modern home'; result thumbnail loads.
- Text track (text in the picture/middle): Mid-century modern home / SEND
- Text track (text in the picture/middle): You just type in / what kind of
- [AI assistant review] Split screen: top half is b-roll, bottom half Kallaway on camera with gold subtitle. The tool's 'AI video / live action' guess reflects transcode noise loss, not generation: flat UI / tweet / ticket page with real interface elements.

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: screen recording / screenshot 42%, 3D render 15%, code / template render 15% (fused_agent)
- Material: the user's real material: UI screenshot
- Basis (tool measurements, not necessarily visible to the eye):
  - Rendered texture: 54% flat colour blocks, 95% of pixels use only 60 colours, 34% axis-aligned edges
  - Platform transcode (Douyin/TikTok) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content
  - 100% of sampled frames show a frontal face on a fixed camera, voice on the audio track

- Remake: Screen recording / screenshot: rebuild from a real screen recording or web screenshot; real material the user must supply: UI screenshot (whole frame)

</details>

<details class="ref"><summary>#31 00:30.489–00:30.948 · AI-generated video + code / editor overlays (subtitles, static graphics)</summary>

![shot_031](shots/shot_031.jpg)

**Visible on screen** (check against the frames)
- Picture: AI-generated mid-century house exterior in forest, ICON / VITRUVIUS.AI watermark.
- Framing / light: medium close-up; centred; camera pull-out; key light frame left, three-quarter front; hard light (sharp shadow edge); neutral tone
- Text track (subtitle/middle): VITRUVIUS / house you want
- [AI assistant review] Split screen: top half is b-roll, bottom half Kallaway on camera with gold subtitle. The tool's 'AI video / live action' guess reflects transcode noise loss, not generation: AI-generated archviz still (Vitruvius output) with slow push; vendor watermark visible.

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: AI-generated video 39%, live action 32%, AI avatar (talking head) 16% (fused_agent)
- ⚠️ To confirm: Live action / stop motion or AI, to confirm: no AIGC label; 24fps-source marks appear in AI video, stop motion and cinema-camera footage alike
- ⚠️ Disputed: Tools say AI-generated video, the image review says still image + pan/zoom; on the AI / live-action axis the fusion follows the tools (eval-calibrated): check the frames to see whether the review's evidence is really visible
- Material: AI-generated
- Basis (tool measurements, not necessarily visible to the eye):
  - Low-light shot: 26% of the frame is near-black but grainy (not a solid fill), flat blocks cover only 1% of the lit part, and there is a face: the flat blocks / small palette come from crushed shadows, not counted as rendered texture
  - Photographic texture: noise σ=0.33, 159 colours, 7% flat blocks
  - Platform transcode (Douyin/TikTok) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content
  - 100% of sampled frames show a frontal face on a fixed camera, voice on the audio track

- Remake: Source is AI-generated: remake it with a video model; which shots share a call and what it is fed (the source clip, keyframes or first / last frames) depend on the chosen model, see the generation units in the remake plan
  - First-frame image prompt: Top-half 9:16 crop: AI-generated mid-century house exterior in forest, ICON / VITRUVIUS.AI watermark.

</details>

<details class="ref"><summary>#32 00:30.948–00:31.782 · AI-generated video + code / editor overlays (subtitles)</summary>

![shot_032](shots/shot_032.jpg)

**Visible on screen** (check against the frames)
- Picture: AI-generated wood-and-glass living room, watermark.
- Framing / light: medium close-up; centred; key light frame left, three-quarter front; soft light (wide lit-to-shadow ramp); neutral tone
- Text track (subtitle/middle): VITRUVIUS / bedrooms, / Kon / VITRUVIUS.AI
- [AI assistant review] Split screen: top half is b-roll, bottom half Kallaway on camera with gold subtitle. The tool's 'AI video / live action' guess reflects transcode noise loss, not generation: AI-generated archviz still (Vitruvius output) with slow push; vendor watermark visible.

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: AI-generated video 38%, live action 31%, 3D render 16% (fused_agent)
- ⚠️ To confirm: Live action / stop motion or AI, to confirm: no AIGC label; 24fps-source marks appear in AI video, stop motion and cinema-camera footage alike
- ⚠️ Disputed: Tools say AI-generated video, the image review says still image + pan/zoom; on the AI / live-action axis the fusion follows the tools (eval-calibrated): check the frames to see whether the review's evidence is really visible
- Material: AI-generated
- Basis (tool measurements, not necessarily visible to the eye):
  - Low-light shot: 27% of the frame is near-black but grainy (not a solid fill), flat blocks cover only 5% of the lit part, and there is a face: the flat blocks / small palette come from crushed shadows, not counted as rendered texture
  - Photographic texture: noise σ=0.28, 178 colours, 12% flat blocks
  - Platform transcode (Douyin/TikTok) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: Source is AI-generated: remake it with a video model; which shots share a call and what it is fed (the source clip, keyframes or first / last frames) depend on the chosen model, see the generation units in the remake plan
  - First-frame image prompt: Top-half 9:16 crop: AI-generated wood-and-glass living room, watermark.

</details>

<details class="ref"><summary>#33 00:31.782–00:32.282 · AI-generated video + code / editor overlays (subtitles)</summary>

![shot_033](shots/shot_033.jpg)

**Visible on screen** (check against the frames)
- Picture: AI-generated interior with wood cabinets and glass door, push.
- Framing / light: medium close-up; centred; key light frame left, three-quarter front; soft light (wide lit-to-shadow ramp); neutral tone
- Text track (subtitle/middle): VITRUVIUS / style,
- [AI assistant review] Split screen: top half is b-roll, bottom half Kallaway on camera with gold subtitle. The tool's 'AI video / live action' guess reflects transcode noise loss, not generation: AI-generated archviz still (Vitruvius output) with slow push; vendor watermark visible.

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: AI-generated video 30%, live action 25%, 3D render 21% (fused_agent)
- ⚠️ To confirm: Live action / stop motion or AI, to confirm: no AIGC label; 24fps-source marks appear in AI video, stop motion and cinema-camera footage alike
- ⚠️ Disputed: Tools say AI-generated video, the image review says still image + pan/zoom; on the AI / live-action axis the fusion follows the tools (eval-calibrated): check the frames to see whether the review's evidence is really visible
- Material: AI-generated
- Basis (tool measurements, not necessarily visible to the eye):
  - Photographic texture: noise σ=0.26, 141 colours, 11% flat blocks
  - Platform transcode (Douyin/TikTok) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content
  - 100% of sampled frames show a frontal face on a fixed camera, voice on the audio track

- Remake: Source is AI-generated: remake it with a video model; which shots share a call and what it is fed (the source clip, keyframes or first / last frames) depend on the chosen model, see the generation units in the remake plan
  - First-frame image prompt: Top-half 9:16 crop: AI-generated interior with wood cabinets and glass door, push.

</details>

<details class="ref"><summary>#34 00:32.282–00:32.783 · live action + code / editor overlays (text labels); brings in real material (live footage)</summary>

![shot_034](shots/shot_034.jpg)

**Visible on screen** (check against the frames)
- Picture: Full-frame talking head, gold caption 'and it helps you'.
- Acting: excited (medium) · eyes to lens, brows raised on stress words, mouth wide on emphasis; delivery: fast, upbeat explainer, pitch rises on the stress word
- Camera / lighting: close-up; eye level; tripod or fixed mount; low key (subject lit on its own, background held black); key light frame left, three-quarter front; lighting ratio about 2.3:1 (1.2 stops); medium-soft
- Text track (text/middle): and it helps you
- [AI assistant review] Full-frame talking head: Kallaway on camera, real optical depth of field, natural skin and hand motion; no generative artefacts. Fabricated 'AI video' label from the tool is wrong.

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: live action 76%, AI-generated video 8%, AI avatar (talking head) 6% (fused_agent)
- Material: the user's real material: live footage
- Basis (tool measurements, not necessarily visible to the eye):
  - Low-light shot: 54% of the frame is near-black but grainy (not a solid fill), flat blocks cover only 3% of the lit part, and there is a face: the flat blocks / small palette come from crushed shadows, not counted as rendered texture
  - Photographic texture: noise σ=0.12, 77 colours, 30% flat blocks
  - Platform transcode (Douyin/TikTok) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: Source is live action: reshoot per the shooting plan (shot size / camera setup / lighting); run rea-video plan --mode ai to remake with AI instead; real material the user must supply: live footage (whole frame)

</details>

<details class="ref"><summary>#35 00:32.783–00:36.245 · screen recording / screenshot; brings in real material (UI screenshot)</summary>

![shot_035](shots/shot_035.jpg)

**Visible on screen** (check against the frames)
- Picture: Curved modern house renders zooming out into a mosaic of hundreds of thumbnails.
- Text track (text in the picture/middle): custom build / your dream home. / hundreds of / unique designs
- Text track (text in the picture/middle): Wakanda 3D Printed Movie Essence / California Cliffside Villad / SI2E / SIZ1
- Text track (text in the picture/middle): 33.24
- Text track (text in the picture/top): fHom / 3D Printed Modern Hobbit Hole in / 3D Printed Mystical Beachfront / Natural Landscape
- [AI assistant review] Split screen: top half is b-roll, bottom half Kallaway on camera with gold subtitle. The tool's 'AI video / live action' guess reflects transcode noise loss, not generation: flat UI / tweet / ticket page with real interface elements.

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: screen recording / screenshot 48%, AI-generated video 9%, 2D animation 8% (fused_agent)
- Material: the user's real material: UI screenshot; real or not, to confirm: photo / image
- Basis (tool measurements, not necessarily visible to the eye):
  - Low-light shot: 28% of the frame is near-black but grainy (not a solid fill), flat blocks cover only 0% of the lit part, and there is a face: the flat blocks / small palette come from crushed shadows, not counted as rendered texture
  - Photographic texture: noise σ=0.31, 188 colours, 8% flat blocks
  - Platform transcode (Douyin/TikTok) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: Screen recording / screenshot: rebuild from a real screen recording or web screenshot; real material the user must supply: UI screenshot (whole frame)

</details>

<details class="ref"><summary>#36 00:36.245–00:37.246 · screen recording / screenshot; brings in real material (UI screenshot)</summary>

![shot_036](shots/shot_036.jpg)

**Visible on screen** (check against the frames)
- Picture: Vitruvius UI grid of design cards, scrolling.
- Text track (text in the picture/middle): Wakanda 3D Printed Movie Essence / California Cliffside Villa / Wakanda Meets / African Architec
- Text track (text in the picture/middle): Chales D / CREATED / 33.24
- Text track (text in the picture/middle): the customization
- Text track (text in the picture/top): ef Home / 3D Printed Modern Hobbit Hole in / 3D Printed Mystical Beachfront / Hyper Modern G
- [AI assistant review] Split screen: top half is b-roll, bottom half Kallaway on camera with gold subtitle. The tool's 'AI video / live action' guess reflects transcode noise loss, not generation: flat UI / tweet / ticket page with real interface elements.

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: screen recording / screenshot 55%, 3D render 8%, code / template render 7% (fused_agent)
- Material: the user's real material: UI screenshot
- Basis (tool measurements, not necessarily visible to the eye):
  - Low-light shot: 42% of the frame is near-black but grainy (not a solid fill), flat blocks cover only 6% of the lit part, and there is a face: the flat blocks / small palette come from crushed shadows, not counted as rendered texture
  - Photographic texture: noise σ=0.17, 158 colours, 23% flat blocks
  - Platform transcode (Douyin/TikTok) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: Screen recording / screenshot: rebuild from a real screen recording or web screenshot; real material the user must supply: UI screenshot (whole frame)

</details>

<details class="ref"><summary>#37 00:37.246–00:38.330 · 3D render + code / editor overlays (subtitles)</summary>

![shot_037](shots/shot_037.jpg)

**Visible on screen** (check against the frames)
- Picture: Library of models on white morphing into a coloured floor plan.
- Framing / light: medium close-up; centred; key light frame left, three-quarter front; soft light (wide lit-to-shadow ramp); neutral tone
- Text track (subtitle/middle): is nearly / endless.
- [AI assistant review] Split screen: top half is b-roll, bottom half Kallaway on camera with gold subtitle. The tool's 'AI video / live action' guess reflects transcode noise loss, not generation: clean geometry, archviz materials and lighting, stable perspective (3D render).

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: 3D render 69%, AI-generated video 12%, live action 6% (fused_agent)
- Material: rendered by the creator
- Basis (tool measurements, not necessarily visible to the eye):
  - Platform transcode (Douyin/TikTok) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content
  - 100% of sampled frames show a frontal face on a fixed camera, voice on the audio track

- Remake: 3D render: a video model gives an approximation (see the generation units); for precise multiple angles, model in 3D and render in Blender
  - First-frame image prompt: Top-half 9:16 crop: Library of models on white morphing into a coloured floor plan.

</details>

<details class="ref"><summary>#38 00:38.330–00:40.207 · live action + code / editor overlays (subtitles); brings in real material (live footage)</summary>

![shot_038](shots/shot_038.jpg)

**Visible on screen** (check against the frames)
- Picture: Full-frame talking head; white words 'But why all matters...'.
- Acting: excited (medium) · eyes to lens, brows raised on stress words, mouth wide on emphasis; delivery: fast, upbeat explainer, pitch rises on the stress word
- Camera / lighting: close-up; eye level; tripod or fixed mount; three-quarter key + fill (standard set-up); key light frame left, three-quarter front; lighting ratio about 1.7:1 (0.8 stops); soft light (wide lit-to-shadow ramp)
- Text on objects in the scene (not subtitles): Companies
- Text track (subtitle/middle): why / all / matters...
- [AI assistant review] Full-frame talking head: Kallaway on camera, real optical depth of field, natural skin and hand motion; no generative artefacts. Fabricated 'AI video' label from the tool is wrong.

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: live action 75%, AI-generated video 8%, AI avatar (talking head) 6% (fused_agent)
- Material: the user's real material: live footage
- Basis (tool measurements, not necessarily visible to the eye):
  - Low-light shot: 50% of the frame is near-black but grainy (not a solid fill), flat blocks cover only 3% of the lit part, and there is a face: the flat blocks / small palette come from crushed shadows, not counted as rendered texture
  - Photographic texture: noise σ=0.15, 83 colours, 28% flat blocks
  - Platform transcode (Douyin/TikTok) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: Source is live action: reshoot per the shooting plan (shot size / camera setup / lighting); run rea-video plan --mode ai to remake with AI instead; real material the user must supply: live footage (whole frame)

</details>

<details class="ref"><summary>#39 00:40.207–00:41.208 · 3D render + code / editor overlays (subtitles, static graphics)</summary>

![shot_039](shots/shot_039.jpg)

**Visible on screen** (check against the frames)
- Picture: Aerial render of a planned community with roads and greenery.
- Framing / light: medium close-up; centred; camera push-in; key light frame left (side light); medium-soft; neutral tone
- Text track (subtitle/middle): like Icon / could help
- [AI assistant review] Split screen: top half is b-roll, bottom half Kallaway on camera with gold subtitle. The tool's 'AI video / live action' guess reflects transcode noise loss, not generation: clean geometry, archviz materials and lighting, stable perspective (3D render).

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: 3D render 58%, AI-generated video 19%, live action 9% (fused_agent)
- Material: rendered by the creator
- Basis (tool measurements, not necessarily visible to the eye):
  - Low-light shot: 25% of the frame is near-black but grainy (not a solid fill), flat blocks cover only 10% of the lit part, and there is a face: the flat blocks / small palette come from crushed shadows, not counted as rendered texture
  - Photographic texture: noise σ=0.38, 151 colours, 15% flat blocks
  - Platform transcode (Douyin/TikTok) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: 3D render: a video model gives an approximation (see the generation units); for precise multiple angles, model in 3D and render in Blender
  - First-frame image prompt: Top-half 9:16 crop: Aerial render of a planned community with roads and greenery.

</details>

<details class="ref"><summary>#40 00:41.208–00:42.000 · live action + code / editor overlays (subtitles); brings in real material (live footage)</summary>

![shot_040](shots/shot_040.jpg)

**Visible on screen** (check against the frames)
- Picture: Row of tents under a utility pole in an encampment (real photo / footage).
- Camera / lighting: medium close-up; moving camera (gimbal / handheld pan); three-quarter key + fill (standard set-up); key light frame left, three-quarter front; lighting ratio about 2.3:1 (1.2 stops); medium-soft
- Text track (subtitle/middle): solve / the housing crisis.
- [AI assistant review] Split screen: top half is b-roll, bottom half Kallaway on camera with gold subtitle. The tool's 'AI video / live action' guess reflects transcode noise loss, not generation: real camera footage (not the creator's own: licensed or press clip).

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: live action 62%, film / TV footage 13%, AI-generated video 12% (fused_agent)
- ⚠️ To confirm: Live action or AI, to confirm: the platform transcode erased the noise cues; this shot carries no 24fps-source duplicate frames, but the file is not native 30fps throughout, needs an image reader
- Material: the user's real material: live footage
- Basis (tool measurements, not necessarily visible to the eye):
  - Low-light shot: 30% of the frame is near-black but grainy (not a solid fill), flat blocks cover only 4% of the lit part, and there is a face: the flat blocks / small palette come from crushed shadows, not counted as rendered texture
  - Photographic texture: noise σ=0.21, 138 colours, 11% flat blocks
  - Platform transcode (Douyin/TikTok) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: Source is live action: reshoot per the shooting plan (shot size / camera setup / lighting); run rea-video plan --mode ai to remake with AI instead; real material the user must supply: live footage (whole frame)
  - First-frame image prompt: Top-half 9:16 crop: Row of tents under a utility pole in an encampment (real photo / footage).

</details>

<details class="ref"><summary>#41 00:42.000–00:43.001 · live action + code / editor overlays (text labels); brings in real material (live footage)</summary>

![shot_041](shots/shot_041.jpg)

**Visible on screen** (check against the frames)
- Picture: Dense informal settlement along a river, sunny.
- Camera / lighting: medium close-up; moving camera (gimbal / handheld pan); three-quarter key + fill (standard set-up); key light frame left, three-quarter front; lighting ratio about 1.6:1 (0.7 stops); soft light (wide lit-to-shadow ramp)
- Text track (text/middle): the housing crisis.
- Text track (text/middle): They think
- [AI assistant review] Split screen: top half is b-roll, bottom half Kallaway on camera with gold subtitle. The tool's 'AI video / live action' guess reflects transcode noise loss, not generation: real camera footage (not the creator's own: licensed or press clip).

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: live action 63%, film / TV footage 13%, AI-generated video 12% (fused_agent)
- ⚠️ To confirm: Live action or AI, to confirm: the platform transcode erased the noise cues; this shot carries no 24fps-source duplicate frames, but the file is not native 30fps throughout, needs an image reader
- Material: the user's real material: live footage
- Basis (tool measurements, not necessarily visible to the eye):
  - Low-light shot: 25% of the frame is near-black but grainy (not a solid fill), flat blocks cover only 2% of the lit part, and there is a face: the flat blocks / small palette come from crushed shadows, not counted as rendered texture
  - Photographic texture: noise σ=0.49, 185 colours, 8% flat blocks
  - Platform transcode (Douyin/TikTok) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: Source is live action: reshoot per the shooting plan (shot size / camera setup / lighting); run rea-video plan --mode ai to remake with AI instead; real material the user must supply: live footage (whole frame)
  - First-frame image prompt: Top-half 9:16 crop: Dense informal settlement along a river, sunny.

</details>

<details class="ref"><summary>#42 00:43.001–00:44.419 · live action + code / editor overlays (subtitles); brings in real material (live footage)</summary>

![shot_042](shots/shot_042.jpg)

**Visible on screen** (check against the frames)
- Picture: Full-frame talking head; white words 'construction costs'.
- Acting: excited (medium) · eyes to lens, brows raised on stress words, mouth wide on emphasis; delivery: fast, upbeat explainer, pitch rises on the stress word
- Camera / lighting: close-up; eye level; tripod or fixed mount; low key (subject lit on its own, background held black); key light frame left, three-quarter front; lighting ratio about 1.5:1 (0.6 stops); soft light (wide lit-to-shadow ramp)
- Text track (subtitle/middle): construction / costs
- [AI assistant review] Full-frame talking head: Kallaway on camera, real optical depth of field, natural skin and hand motion; no generative artefacts. Fabricated 'AI video' label from the tool is wrong.

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: live action 76%, AI-generated video 8%, AI avatar (talking head) 6% (fused_agent)
- Material: the user's real material: live footage
- Basis (tool measurements, not necessarily visible to the eye):
  - Low-light shot: 49% of the frame is near-black but grainy (not a solid fill), flat blocks cover only 2% of the lit part, and there is a face: the flat blocks / small palette come from crushed shadows, not counted as rendered texture
  - Photographic texture: noise σ=0.15, 87 colours, 27% flat blocks
  - Platform transcode (Douyin/TikTok) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: Source is live action: reshoot per the shooting plan (shot size / camera setup / lighting); run rea-video plan --mode ai to remake with AI instead; real material the user must supply: live footage (whole frame)

</details>

<details class="ref"><summary>#43 00:44.419–00:45.420 · 3D render + code / editor overlays (subtitles)</summary>

![shot_043](shots/shot_043.jpg)

**Visible on screen** (check against the frames)
- Picture: Printer nozzle against sky; huge '$25' wipes in.
- Framing / light: medium close-up; centred; camera pull-out; key light frame left, three-quarter front; soft light (wide lit-to-shadow ramp); cool tone
- Text on objects in the scene (not subtitles): down below
- Text track (subtitle/middle): $25/F / $25/FT
- [AI assistant review] Split screen: top half is b-roll, bottom half Kallaway on camera with gold subtitle. The tool's 'AI video / live action' guess reflects transcode noise loss, not generation: clean geometry and promo-style lighting, stable perspective (3D render, possibly real promo footage).

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: 3D render 59%, live action 17%, AI-generated video 11% (fused_agent)
- Material: rendered by the creator
- Basis (tool measurements, not necessarily visible to the eye):
  - Rendered texture: 30% flat colour blocks, 95% of pixels use only 86 colours, 37% axis-aligned edges
  - Platform transcode (Douyin/TikTok) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: 3D render: a video model gives an approximation (see the generation units); for precise multiple angles, model in 3D and render in Blender
  - First-frame image prompt: Top-half 9:16 crop: Printer nozzle against sky; huge '$25' wipes in.

</details>

<details class="ref"><summary>#44 00:45.420–00:46.797 · 3D render + code / editor overlays (text labels)</summary>

![shot_044](shots/shot_044.jpg)

**Visible on screen** (check against the frames)
- Picture: Nozzle extruding a wall; '$25/FT2' label.
- Framing / light: medium close-up; centred; key light frame left, three-quarter front; soft light (wide lit-to-shadow ramp); cool tone
- Text on objects in the scene (not subtitles): $25 per square foot.
- Text track (text/middle): $25/FT
- [AI assistant review] Split screen: top half is b-roll, bottom half Kallaway on camera with gold subtitle. The tool's 'AI video / live action' guess reflects transcode noise loss, not generation: clean geometry and promo-style lighting, stable perspective (3D render, possibly real promo footage).

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: 3D render 47%, live action 24%, AI-generated video 15% (fused_agent)
- Material: rendered by the creator
- Basis (tool measurements, not necessarily visible to the eye):
  - Photographic texture: noise σ=0.23, 133 colours, 10% flat blocks
  - Platform transcode (Douyin/TikTok) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content
  - 100% of sampled frames show a frontal face on a fixed camera, voice on the audio track

- Remake: 3D render: a video model gives an approximation (see the generation units); for precise multiple angles, model in 3D and render in Blender
  - First-frame image prompt: Top-half 9:16 crop: Nozzle extruding a wall; '$25/FT2' label.

</details>

<details class="ref"><summary>#45 00:46.797–00:48.966 · live action + code / editor overlays (subtitles); brings in real material (live footage)</summary>

![shot_045](shots/shot_045.jpg)

**Visible on screen** (check against the frames)
- Picture: Full-frame talking head; big '8X LOWER' then white script 'California'.
- Acting: excited (medium) · eyes to lens, brows raised on stress words, mouth wide on emphasis; delivery: fast, upbeat explainer, pitch rises on the stress word
- Camera / lighting: close-up; eye level; tripod or fixed mount; low key (subject lit on its own, background held black); key light frame left, three-quarter front; lighting ratio about 2.0:1 (1.0 stops); soft light (wide lit-to-shadow ramp)
- Text on objects in the scene (not subtitles): 8
- Text track (subtitle/bottom): LOWER / Califormia
- Text track (subtitle/middle): 8x
- [AI assistant review] Full-frame talking head: Kallaway on camera, real optical depth of field, natural skin and hand motion; no generative artefacts. Fabricated 'AI video' label from the tool is wrong.

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: live action 76%, AI-generated video 8%, AI avatar (talking head) 6% (fused_agent)
- Material: the user's real material: live footage
- Basis (tool measurements, not necessarily visible to the eye):
  - Low-light shot: 45% of the frame is near-black but grainy (not a solid fill), flat blocks cover only 4% of the lit part, and there is a face: the flat blocks / small palette come from crushed shadows, not counted as rendered texture
  - Photographic texture: noise σ=0.17, 85 colours, 25% flat blocks
  - Platform transcode (Douyin/TikTok) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: Source is live action: reshoot per the shooting plan (shot size / camera setup / lighting); run rea-video plan --mode ai to remake with AI instead; real material the user must supply: live footage (whole frame)

</details>

<details class="ref"><summary>#46 00:48.966–00:49.633 · 3D render + code / editor overlays (subtitles, static graphics)</summary>

![shot_046](shots/shot_046.jpg)

**Visible on screen** (check against the frames)
- Picture: Brown curved house with wooden roof on a lawn, push.
- Framing / light: medium close-up; centred; camera push-in; key light frontal (from the camera side; both sides of the subject about equally bright); soft light (almost no lit / shadow edge); neutral tone
- Text track (subtitle/middle): All these / design concepts
- [AI assistant review] Split screen: top half is b-roll, bottom half Kallaway on camera with gold subtitle. The tool's 'AI video / live action' guess reflects transcode noise loss, not generation: clean geometry, archviz materials and lighting, stable perspective (3D render).

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: 3D render 60%, AI-generated video 18%, live action 9% (fused_agent)
- Material: rendered by the creator
- Basis (tool measurements, not necessarily visible to the eye):
  - Low-light shot: 33% of the frame is near-black but grainy (not a solid fill), flat blocks cover only 1% of the lit part, and there is a face: the flat blocks / small palette come from crushed shadows, not counted as rendered texture
  - Photographic texture: noise σ=0.33, 135 colours, 9% flat blocks
  - Platform transcode (Douyin/TikTok) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: 3D render: a video model gives an approximation (see the generation units); for precise multiple angles, model in 3D and render in Blender
  - First-frame image prompt: Top-half 9:16 crop: Brown curved house with wooden roof on a lawn, push.

</details>

<details class="ref"><summary>#47 00:49.633–00:50.300 · 3D render + code / editor overlays (text labels, static graphics)</summary>

![shot_047](shots/shot_047.jpg)

**Visible on screen** (check against the frames)
- Picture: Aerial villa with pool and solar roof.
- Framing / light: medium close-up; centred; camera pull-out; key light frontal (from the camera side; both sides of the subject about equally bright); soft light (almost no lit / shadow edge); neutral tone
- Text track (text/middle): you're seeing
- [AI assistant review] Split screen: top half is b-roll, bottom half Kallaway on camera with gold subtitle. The tool's 'AI video / live action' guess reflects transcode noise loss, not generation: clean geometry, archviz materials and lighting, stable perspective (3D render).

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: 3D render 50%, AI-generated video 23%, live action 11% (fused_agent)
- Material: rendered by the creator
- Basis (tool measurements, not necessarily visible to the eye):
  - Low-light shot: 29% of the frame is near-black but grainy (not a solid fill), flat blocks cover only 0% of the lit part, and there is a face: the flat blocks / small palette come from crushed shadows, not counted as rendered texture
  - Photographic texture: noise σ=0.55, 317 colours, 7% flat blocks
  - Platform transcode (Douyin/TikTok) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: 3D render: a video model gives an approximation (see the generation units); for precise multiple angles, model in 3D and render in Blender
  - First-frame image prompt: Top-half 9:16 crop: Aerial villa with pool and solar roof.

</details>

<details class="ref"><summary>#48 00:50.300–00:50.968 · 3D render + code / editor overlays (text labels, static graphics)</summary>

![shot_048](shots/shot_048.jpg)

**Visible on screen** (check against the frames)
- Picture: White interior with shelves and wall cavity.
- Framing / light: medium close-up; centred; camera push-in; key light frame left, three-quarter front; soft light (wide lit-to-shadow ramp); neutral tone
- Text track (text/middle): cost less
- [AI assistant review] Split screen: top half is b-roll, bottom half Kallaway on camera with gold subtitle. The tool's 'AI video / live action' guess reflects transcode noise loss, not generation: clean geometry, archviz materials and lighting, stable perspective (3D render).

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: 3D render 65%, AI-generated video 15%, live action 8% (fused_agent)
- Material: rendered by the creator
- Basis (tool measurements, not necessarily visible to the eye):
  - Photographic texture: noise σ=0.32, 128 colours, 9% flat blocks
  - Platform transcode (Douyin/TikTok) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: 3D render: a video model gives an approximation (see the generation units); for precise multiple angles, model in 3D and render in Blender
  - First-frame image prompt: Top-half 9:16 crop: White interior with shelves and wall cavity.

</details>

<details class="ref"><summary>#49 00:50.968–00:51.635 · 3D render + code / editor overlays (subtitles, static graphics)</summary>

![shot_049](shots/shot_049.jpg)

**Visible on screen** (check against the frames)
- Picture: Modern flat-roof house with louvres and garden; caption '$99,000'.
- Framing / light: medium close-up; centred; camera pull-out; key light frame left, three-quarter front; soft light (wide lit-to-shadow ramp); neutral tone
- Text on objects in the scene (not subtitles): riaRoznowski
- Text track (subtitle/middle): than $99,000
- [AI assistant review] Split screen: top half is b-roll, bottom half Kallaway on camera with gold subtitle. The tool's 'AI video / live action' guess reflects transcode noise loss, not generation: clean geometry, archviz materials and lighting, stable perspective (3D render).

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: 3D render 53%, AI-generated video 21%, live action 11% (fused_agent)
- Material: rendered by the creator
- Basis (tool measurements, not necessarily visible to the eye):
  - Low-light shot: 27% of the frame is near-black but grainy (not a solid fill), flat blocks cover only 3% of the lit part, and there is a face: the flat blocks / small palette come from crushed shadows, not counted as rendered texture
  - Photographic texture: noise σ=0.39, 201 colours, 8% flat blocks
  - Platform transcode (Douyin/TikTok) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: 3D render: a video model gives an approximation (see the generation units); for precise multiple angles, model in 3D and render in Blender
  - First-frame image prompt: Top-half 9:16 crop: Modern flat-roof house with louvres and garden; caption '$99,000'.

</details>

<details class="ref"><summary>#50 00:51.635–00:52.302 · 3D render + code / editor overlays (subtitles, static graphics)</summary>

![shot_050](shots/shot_050.jpg)

**Visible on screen** (check against the frames)
- Picture: White ribbed-wall house with child and dog (designer credit visible).
- Framing / light: medium close-up; centred; camera push-in; key light frame left, three-quarter front; soft light (wide lit-to-shadow ramp); neutral tone
- Text track (subtitle/middle): niaRoznowski / than $99,000
- [AI assistant review] Split screen: top half is b-roll, bottom half Kallaway on camera with gold subtitle. The tool's 'AI video / live action' guess reflects transcode noise loss, not generation: clean geometry, archviz materials and lighting, stable perspective (3D render).

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: 3D render 56%, AI-generated video 20%, live action 10% (fused_agent)
- Material: rendered by the creator
- Basis (tool measurements, not necessarily visible to the eye):
  - Low-light shot: 24% of the frame is near-black but grainy (not a solid fill), flat blocks cover only 6% of the lit part, and there is a face: the flat blocks / small palette come from crushed shadows, not counted as rendered texture
  - Photographic texture: noise σ=0.28, 186 colours, 11% flat blocks
  - Platform transcode (Douyin/TikTok) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: 3D render: a video model gives an approximation (see the generation units); for precise multiple angles, model in 3D and render in Blender
  - First-frame image prompt: Top-half 9:16 crop: White ribbed-wall house with child and dog (designer credit visible).

</details>

<details class="ref"><summary>#51 00:52.302–00:52.928 · 3D render + code / editor overlays (text labels)</summary>

![shot_051](shots/shot_051.jpg)

**Visible on screen** (check against the frames)
- Picture: Desert village render with pools and terracotta houses.
- Framing / light: medium close-up; centred; camera pan / track; key light frame left, three-quarter front; soft light (wide lit-to-shadow ramp); cool tone
- Text track (text/middle): to build.
- [AI assistant review] Split screen: top half is b-roll, bottom half Kallaway on camera with gold subtitle. The tool's 'AI video / live action' guess reflects transcode noise loss, not generation: clean geometry, archviz materials and lighting, stable perspective (3D render).

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: 3D render 54%, AI-generated video 21%, live action 11% (fused_agent)
- Material: rendered by the creator
- Basis (tool measurements, not necessarily visible to the eye):
  - Low-light shot: 25% of the frame is near-black but grainy (not a solid fill), flat blocks cover only 5% of the lit part, and there is a face: the flat blocks / small palette come from crushed shadows, not counted as rendered texture
  - Photographic texture: noise σ=0.20, 189 colours, 11% flat blocks
  - Platform transcode (Douyin/TikTok) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: 3D render: a video model gives an approximation (see the generation units); for precise multiple angles, model in 3D and render in Blender
  - First-frame image prompt: Top-half 9:16 crop: Desert village render with pools and terracotta houses.

</details>

<details class="ref"><summary>#52 00:52.928–00:53.720 · live action; brings in real material (live footage)</summary>

![shot_052](shots/shot_052.jpg)

**Visible on screen** (check against the frames)
- Picture: Full-frame talking head; white words 'and ... thing', finger raised.
- Acting: excited (medium) · eyes to lens, brows raised on stress words, mouth wide on emphasis; delivery: fast, upbeat explainer, pitch rises on the stress word
- Camera / lighting: close-up; eye level; tripod or fixed mount; soft frontal light (flat light); key light frontal (from the camera side; both sides of the subject about equally bright); lighting ratio about 1.2:1 (0.3 stops); soft light (wide lit-to-shadow ramp)
- Text on objects in the scene (not subtitles): more, Icon's using, NASA
- [AI assistant review] Full-frame talking head: Kallaway on camera, real optical depth of field, natural skin and hand motion; no generative artefacts. Fabricated 'AI video' label from the tool is wrong.

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: live action 76%, AI-generated video 8%, AI avatar (talking head) 6% (fused_agent)
- Material: the user's real material: live footage
- Basis (tool measurements, not necessarily visible to the eye):
  - Low-light shot: 45% of the frame is near-black but grainy (not a solid fill), flat blocks cover only 2% of the lit part, and there is a face: the flat blocks / small palette come from crushed shadows, not counted as rendered texture
  - Photographic texture: noise σ=0.18, 82 colours, 24% flat blocks
  - Platform transcode (Douyin/TikTok) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: Source is live action: reshoot per the shooting plan (shot size / camera setup / lighting); run rea-video plan --mode ai to remake with AI instead; real material the user must supply: live footage (whole frame)

</details>

<details class="ref"><summary>#53 00:53.720–00:55.389 · 3D render + code / editor overlays (static graphics)</summary>

![shot_053](shots/shot_053.jpg)

**Visible on screen** (check against the frames)
- Picture: Green-lit NASA lab with US flag and a gantry over a print bed.
- Framing / light: medium close-up; centred; camera push-in; key light frame left, three-quarter front; soft light (wide lit-to-shadow ramp); neutral tone
- Text on objects in the scene (not subtitles): that same 3D tech, NASA
- Text track (title/top): NASA
- [AI assistant review] Split screen: top half is b-roll, bottom half Kallaway on camera with gold subtitle. The tool's 'AI video / live action' guess reflects transcode noise loss, not generation: clean geometry, archviz materials and lighting, stable perspective (3D render).

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: 3D render 52%, AI-generated video 22%, live action 11% (fused_agent)
- Material: rendered by the creator
- Basis (tool measurements, not necessarily visible to the eye):
  - Low-light shot: 25% of the frame is near-black but grainy (not a solid fill), flat blocks cover only 1% of the lit part, and there is a face: the flat blocks / small palette come from crushed shadows, not counted as rendered texture
  - Photographic texture: noise σ=0.45, 179 colours, 9% flat blocks
  - Platform transcode (Douyin/TikTok) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: 3D render: a video model gives an approximation (see the generation units); for precise multiple angles, model in 3D and render in Blender
  - First-frame image prompt: Top-half 9:16 crop: Green-lit NASA lab with US flag and a gantry over a print bed.

</details>

<details class="ref"><summary>#54 00:55.389–00:56.640 · 3D render + code / editor overlays (subtitles)</summary>

![shot_054](shots/shot_054.jpg)

**Visible on screen** (check against the frames)
- Picture: Futuristic interior with glass blocks and glowing screens.
- Framing / light: medium close-up; centred; camera pan / track; key light frame left, three-quarter front; soft light (wide lit-to-shadow ramp); neutral tone
- Text track (subtitle/middle): to build / test structures / Concept renders.Furniture is notional. / for Mars.
- [AI assistant review] Split screen: top half is b-roll, bottom half Kallaway on camera with gold subtitle. The tool's 'AI video / live action' guess reflects transcode noise loss, not generation: clean geometry, archviz materials and lighting, stable perspective (3D render).

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: 3D render 60%, AI-generated video 18%, live action 9% (fused_agent)
- Material: rendered by the creator
- Basis (tool measurements, not necessarily visible to the eye):
  - Low-light shot: 26% of the frame is near-black but grainy (not a solid fill), flat blocks cover only 1% of the lit part, and there is a face: the flat blocks / small palette come from crushed shadows, not counted as rendered texture
  - Photographic texture: noise σ=0.31, 132 colours, 9% flat blocks
  - Platform transcode (Douyin/TikTok) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: 3D render: a video model gives an approximation (see the generation units); for precise multiple angles, model in 3D and render in Blender
  - First-frame image prompt: Top-half 9:16 crop: Futuristic interior with glass blocks and glowing screens.

</details>

<details class="ref"><summary>#55 00:56.640–00:57.307 · 3D render + code / editor overlays (subtitles, static graphics)</summary>

![shot_055](shots/shot_055.jpg)

**Visible on screen** (check against the frames)
- Picture: Mars habitat living area, blue strip lights; watermark 'Concept renders. Furniture is notional'.
- Framing / light: medium close-up; centred; key light frame left, three-quarter front; soft light (wide lit-to-shadow ramp); neutral tone
- Text track (subtitle/middle): Concept renders.Furniture is notional. / for Mars.
- [AI assistant review] Split screen: top half is b-roll, bottom half Kallaway on camera with gold subtitle. The tool's 'AI video / live action' guess reflects transcode noise loss, not generation: clean geometry, archviz materials and lighting, stable perspective (3D render).

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: 3D render 65%, AI-generated video 15%, live action 8% (fused_agent)
- Material: rendered by the creator
- Basis (tool measurements, not necessarily visible to the eye):
  - Photographic texture: noise σ=0.33, 119 colours, 7% flat blocks
  - Platform transcode (Douyin/TikTok) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: 3D render: a video model gives an approximation (see the generation units); for precise multiple angles, model in 3D and render in Blender
  - First-frame image prompt: Top-half 9:16 crop: Mars habitat living area, blue strip lights; watermark 'Concept renders. Furniture is notional'.

</details>

<details class="ref"><summary>#56 00:57.307–00:58.267 · 3D render + code / editor overlays (subtitles)</summary>

![shot_056](shots/shot_056.jpg)

**Visible on screen** (check against the frames)
- Picture: Open-plan habitat with white units and light panels.
- Framing / light: medium close-up; centred; camera pan / track; key light frame left, three-quarter front; medium-soft; cool tone
- Text track (subtitle/middle): Concept renders.Furniture is notional. / And not gonna lie, / that Mars
- [AI assistant review] Split screen: top half is b-roll, bottom half Kallaway on camera with gold subtitle. The tool's 'AI video / live action' guess reflects transcode noise loss, not generation: clean geometry, archviz materials and lighting, stable perspective (3D render).

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: 3D render 58%, AI-generated video 19%, live action 9% (fused_agent)
- Material: rendered by the creator
- Basis (tool measurements, not necessarily visible to the eye):
  - Low-light shot: 25% of the frame is near-black but grainy (not a solid fill), flat blocks cover only 8% of the lit part, and there is a face: the flat blocks / small palette come from crushed shadows, not counted as rendered texture
  - Photographic texture: noise σ=0.27, 118 colours, 13% flat blocks
  - Platform transcode (Douyin/TikTok) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: 3D render: a video model gives an approximation (see the generation units); for precise multiple angles, model in 3D and render in Blender
  - First-frame image prompt: Top-half 9:16 crop: Open-plan habitat with white units and light panels.

</details>

<details class="ref"><summary>#57 00:58.267–00:59.560 · 3D render + code / editor overlays (subtitles, static graphics)</summary>

![shot_057](shots/shot_057.jpg)

**Visible on screen** (check against the frames)
- Picture: Habitat work area with glowing rings, desks and screens.
- Framing / light: medium close-up; centred; camera pan / track; key light frame left, three-quarter front; hard light (sharp shadow edge); cool tone
- Text on objects in the scene (not subtitles): Concept renders.Furniture is notional., two bath, Concept renders. Furniture is notional.
- Text track (subtitle/middle): Concept renders.Furniture is notional. / two bath / Concept renders. Furniture is notional. / is looking.
- Text track (subtitle/middle): NAS / Down-Look / Cameras
- Text track (title/top): Parachute / Up-Look / Cameras
- Text track (title/top): Descent Stage
- [AI assistant review] Split screen: top half is b-roll, bottom half Kallaway on camera with gold subtitle. The tool's 'AI video / live action' guess reflects transcode noise loss, not generation: clean geometry, archviz materials and lighting, stable perspective (3D render).

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: 3D render 56%, AI-generated video 20%, live action 10% (fused_agent)
- Material: rendered by the creator
- Basis (tool measurements, not necessarily visible to the eye):
  - Low-light shot: 25% of the frame is near-black but grainy (not a solid fill), flat blocks cover only 5% of the lit part, and there is a face: the flat blocks / small palette come from crushed shadows, not counted as rendered texture
  - Photographic texture: noise σ=0.30, 140 colours, 11% flat blocks
  - Platform transcode (Douyin/TikTok) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: 3D render: a video model gives an approximation (see the generation units); for precise multiple angles, model in 3D and render in Blender
  - First-frame image prompt: Top-half 9:16 crop: Habitat work area with glowing rings, desks and screens.

</details>

<details class="ref"><summary>#58 00:59.560–01:00.394 · 3D render + code / editor overlays (subtitles, static graphics)</summary>

![shot_058](shots/shot_058.jpg)

**Visible on screen** (check against the frames)
- Picture: NASA logo on a lab wall behind glass panels; holds to the end.
- Framing / light: medium close-up; centred; camera pan / track; key light frame left, three-quarter front; hard light (sharp shadow edge); cool tone
- Text on objects in the scene (not subtitles): Down-Look, Concept renders.Furniture is notional., pretty sweet.
- Text track (subtitle/middle): NASA
- [AI assistant review] Split screen: top half is b-roll, bottom half Kallaway on camera with gold subtitle. The tool's 'AI video / live action' guess reflects transcode noise loss, not generation: clean geometry, archviz materials and lighting, stable perspective (3D render).

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: 3D render 55%, AI-generated video 20%, live action 10% (fused_agent)
- Material: rendered by the creator
- Basis (tool measurements, not necessarily visible to the eye):
  - Low-light shot: 29% of the frame is near-black but grainy (not a solid fill), flat blocks cover only 3% of the lit part, and there is a face: the flat blocks / small palette come from crushed shadows, not counted as rendered texture
  - Photographic texture: noise σ=0.31, 144 colours, 10% flat blocks
  - Platform transcode (Douyin/TikTok) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: 3D render: a video model gives an approximation (see the generation units); for precise multiple angles, model in 3D and render in Blender
  - First-frame image prompt: Top-half 9:16 crop: NASA logo on a lab wall behind glass panels; holds to the end.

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
