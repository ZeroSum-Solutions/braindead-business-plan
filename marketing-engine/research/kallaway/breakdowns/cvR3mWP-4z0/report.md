# How this video was made: cvR3mWP-4z0.mp4

**In one line**: Business-of-celebrity explainer: Neymar's Saudi deal is $300M but the perks (paid posts, jet, mansion, cars) are bigger; a thesis that the Saudis buy influence, then a running list of perks. Same temp
**How it was made**: Mixed production: live action or AI, to confirm 56% + live action 38% + screen recording / screenshot 5% + 3D render 2%

- 0:57 · vertical 9:16 · 52 shots, 1.1s each on average
- Confidence 70%, based on: tool measurements + AI assistant reviewed 52 shots
- ⚠️ 37 points are uncertain, see “Open questions”

![storyboard](storyboard.jpg)

# Part one · Breakdown: how this video is built

## What makes it work

- **The hook**: 0.0-6.6s: "Brazilian soccer star Neymar just signed the wildest sports contract you'll ever see, 300 million to play in Saudi Arabia"; Neymar photo appears at 1.5s and the $300M figure at 4.5s.
- 6.4s: "But the salary is a joke compared to all the perks" turns the hook's number into a setup
- 14.5s on: a running perk tally stays at the bottom of the frame and grows until 49s, so a late viewer sees the full list
- 26-33s: "here's what's crazy... 4D chess" gives a thesis (influence over play)
- No payoff reversal: ends on a hard stop line at 57 s with no CTA

## Production pipeline at a glance

| Stage | What this video uses | Remake approach |
|---|---|---|
| **Base picture** | film / TV footage 31 shots (54%), live action 17 shots (38%), screen recording / screenshot 1 shot (5%), AI-generated video 2 shots (2%), 3D render 1 shot (2%); includes real material in 50 shots (98%) | filmed in 1 scene; AI in 1 generation; screen recording / motion graphics in code; cut from the source film |
| **Packaging** | 32 subtitle lines (bottom/middle, up to 3 rows): yellow text, red outline, line height 3.4%; entrance: hard in×22, type-on×5, scale pop×1, fade in×1; styled text ×5 (blue fill, multi-colour / gradient, yellow fill, pop-in entrance, large size): "INSTAGRAM EVOL", "AUGUST 1ST TO ", "1. $300M salar", "1. $300M salar", "i m4"; text label ×177 (7 of them follow an object): "RESMECT", "just signed", "the wildest", "sports contrac", "6", "$300M" …; SFX hits on: subtitle in ×1, text label in ×1; Placed by spoken line ×4 (with new wording they follow the line, not the old second): text label "@neymarjr" → 0.5s after "Now Neymar's", on "neymar", text label "5.7 exotic car" → 0.0s after "exotic cars,", on "exoticcars", styled text "1. $300M salar" → 0.8s into "to the money," …; 1 persistent layers (unchanged across cuts: lay each on once for its span, not per shot): styled text "1. $300M salar" 46.0–53.8s (2 spans) | export `packaging/subtitles.srt` for timeline alignment |
| **Sound** | voice, music (138 BPM, to confirm), 2 sound effects | music: find a track with the same tempo and mood; effects: add from a library at the listed times |

## Content and structure

**Narrative line**

Keep this line in a remake: same order, same job at each step, with the point refilled from your own cases, numbers and material, so it is more than a change of subject.

| Time | Shots | Job | What it says |
|---|---|---|---|
| 0.0–5.5s | #1–#4 | grab attention | Name the celebrity and country up front → Bold claim: wildest contract → Superlative claim → Headline number |
| 5.5–6.4s | #5 | set the scene | Where: Saudi Arabia |
| 6.4–7.1s | #6 | turn | Twist: salary is the small part |
| 7.1–9.8s | #7–#10 | add information | Salary framed as a joke → Perks bigger |
| 9.8–10.9s | #11 | grab attention | Rehook: listen to how |
| 10.9–14.5s | #12, #13 | add information | Perk 1 begins → Perk number $540,000 |
| 14.5–16.5s | #14 | show evidence | Money per post |
| 16.5–17.5s | #15 | add information | Posts about the Saudis |
| 17.5–18.4s | #16 | show evidence | — |
| 18.4–19.2s | #17 | add information | No cap |
| 19.2–20.4s | #18 | show evidence | — |
| 20.4–21.6s | #19 | add information | Follower count context |
| 21.6–26.3s | #20–#23 | show evidence | Evidence: follower rank |
| 26.3–27.4s | #24 | turn | Twist: here is what's crazy |
| 27.4–29.4s | #25 | add information | — |
| 29.4–30.8s | #26 | show evidence | — |
| 30.8–31.6s | #27 | deliver the conclusion | Thesis: influence over play |
| 31.6–33.8s | #28–#30 | add information | 4D chess metaphor |
| 33.8–35.2s | #31 | turn | Viewer-as-Neymar frame |
| 35.2–39.0s | #32–#34 | add information | Calculation |
| 39.0–40.4s | #35–#37 | show evidence | Number $700M |
| 40.4–42.2s | #38 | turn | Not all: more perks |
| 42.2–44.1s | #39 | show evidence | Perk: jet |
| 44.1–46.2s | #40, #41 | add information | Perk: mansion |
| 46.2–48.7s | #42–#44 | show evidence | — |
| 48.7–50.4s | #45 | add information | Perk: cars |
| 50.4–53.8s | #46–#49 | show evidence | — |
| 53.8–57.1s | #50–#52 | deliver the conclusion | Summary of the haul → The exchange → Closing line, hard stop |

**Script** (local speech recognition, unchecked; trust on-screen subtitles for names and homophones)

| Time | Who | Line | Delivery |
|---|---|---|---|
| 0.1–6.6s | narration | Rezilian soccer star Namar just signed the wildest sports contract you'll ever see 300 mi to play in Saudi Arabia, | measured: rate normal (3.1 words/s), wide pitch movement |
| 6.6–13.5s | narration | but the salary is a joke compared to all the perks he's going get crazy this is First off Namar gets paid an extra $540, | measured: rate fast (3.6 words/s), wide pitch movement |
| 13.5–26.1s | narration | 000 every time he posts something positive about the Saudis on his socials and there's no cap to how many times he can post Now Namar is the 18th most follow person on Instagram in the world he has $2 | measured: rate normal (3.3 words/s), wide pitch movement |
| 26.2–27.9s | narration | But here's what's crazy in a way, | measured: rate fast (4.2 words/s), flatter than the other lines, higher than this speaker's other lines |
| 27.9–33.7s | narration | the Saudis are signing Nemar more for his influence than his play that's the 40 chess move they're playing at here, | measured: rate fast (3.6 words/s), wide pitch movement |
| 33.7–40.3s | narration | but if you're Namar who cares two pro Saudi post per day and you can make an extra 700 million during the length of your contract. | measured: rate fast (4.0 words/s), wide pitch movement |
| 40.4–46.2s | narration | And that's not all in addition to the money, Naymar was given a personal private jet with 247 access, | measured: rate normal (3.2 words/s), wide pitch movement |
| 46.2–51.9s | narration | he was also given a 25 bedroom mansion with a full staff and seven exotic cars, including Benley, | measured: rate normal (3.2 words/s) |
| 51.9–53.6s | narration | Aston Martin, Lamau and 4G Wg. | measured: rate fast (3.4 words/s), flatter than the other lines |
| 53.8–57.1s | narration | All that in exchange for playing in the Saudi League for two years. | measured: rate fast (4.0 words/s), wide pitch movement |

## Shot list

| # | Frame | Time | What it says | Picture | Camera | Made with |
|---|---|---|---|---|---|---|
| 1 | ![#1](shots/shot_001_first.jpg) | 0:00.0 · 1.5s | grab attention: Name the celebrity and country up front | Host full frame, speaking to camera | smooth move | live action |
| 2 | ![#2](shots/shot_002_first.jpg) | 0:01.5 · 2.0s | grab attention: Bold claim: wildest contract | Neymar covering his face in PSG kit (news photo) above host | smooth move | film / TV footage |
| 3 | ![#3](shots/shot_003_first.jpg) | 0:03.5 · 1.0s | grab attention: Superlative claim | Host full frame | smooth move | live action |
| 4 | ![#4](shots/shot_004_first.jpg) | 0:04.5 · 1.0s | grab attention: Headline number | Neymar in PSG kit, stadium, above host | static (subject moves) | film / TV footage |
| 5 | ![#5](shots/shot_005_first.jpg) | 0:05.5 · 0.9s | set the scene: Where: Saudi Arabia | Neymar holding Al Hilal jersey beside Saudi official above h… | smooth move | film / TV footage |
| 6 | ![#6](shots/shot_006_first.jpg) | 0:06.4 · 0.8s | turn: Twist: salary is the small part | Host full frame | smooth move | live action |
| 7 | ![#7](shots/shot_007_first.jpg) | 0:07.1 · 0.5s | add information: Salary framed as a joke | Mansion with pool and Neymar badge above host | smooth move | film / TV footage |
| 8 | ![#8](shots/shot_008_first.jpg) | 0:07.7 · 0.5s | add information | Neymar PSG number-10 shirt and gold coins above host | smooth move | film / TV footage |
| 9 | ![#9](shots/shot_009_first.jpg) | 0:08.2 · 0.6s | add information: Perks bigger | Neymar with sports cars above host | smooth move | film / TV footage |
| 10 | ![#10](shots/shot_010_first.jpg) | 0:08.8 · 0.9s | add information | Neymar PSG stadium shot above host | smooth move | film / TV footage |
| 11 | ![#11](shots/shot_011_first.jpg) | 0:09.8 · 1.1s | grab attention: Rehook: listen to how | Host full frame, leaning in | smooth move | live action |
| 12 | ![#12](shots/shot_012_first.jpg) | 0:10.9 · 1.7s | add information: Perk 1 begins | Neymar PSG goal celebration above host | smooth move | film / TV footage |
| 13 | ![#13](shots/shot_013_first.jpg) | 0:12.6 · 2.0s | add information: Perk number $540,000 | Host full frame | smooth move | live action |
| 14 | ![#14](shots/shot_014_first.jpg) | 0:14.5 · 2.0s | show evidence: Money per post | Neymar on phone above host, counter list starts bottom ($300… | static (subject moves) | film / TV footage |
| 15 | ![#15](shots/shot_015_first.jpg) | 0:16.5 · 1.0s | add information: Posts about the Saudis | Host full frame, counter list bottom | smooth move | live action |
| 16 | ![#16](shots/shot_016_first.jpg) | 0:17.5 · 0.9s | show evidence | Neymar shaking hands with Saudi prince above host | smooth move | film / TV footage |
| 17 | ![#17](shots/shot_017_first.jpg) | 0:18.4 · 0.8s | add information: No cap | Host full frame | smooth move | live action |
| 18 | ![#18](shots/shot_018_first.jpg) | 0:19.2 · 1.2s | show evidence | Young Neymar selfie holding cash above host | smooth move | film / TV footage |
| 19 | ![#19](shots/shot_019_first.jpg) | 0:20.4 · 1.2s | add information: Follower count context | Host full frame | smooth move | live action |
| 20 | ![#20](shots/shot_020_first.jpg) | 0:21.6 · 2.6s | show evidence: Evidence: follower rank | Instagram most-followed ranking table above host | smooth move | screen recording / screenshot |
| 21 | ![#21](shots/shot_021_first.jpg) | 0:24.2 · 0.6s | show evidence | Collage of Neymar photos above host | smooth move | AI-generated video |
| 22 | ![#22](shots/shot_022_first.jpg) | 0:24.8 · 0.6s | show evidence | Collage above host | smooth move | AI-generated video |
| 23 | ![#23](shots/shot_023_first.jpg) | 0:25.4 · 0.9s | show evidence | Neymar Instagram profile screenshot above host | smooth move | 3D render |
| 24 | ![#24](shots/shot_024_first.jpg) | 0:26.3 · 1.0s | turn: Twist: here is what's crazy | Host full frame, big gesture | smooth move | live action |
| 25 | ![#25](shots/shot_025_first.jpg) | 0:27.4 · 2.0s | add information | Neymar in yellow Brazil kit, match footage above host | handheld shake | film / TV footage |
| 26 | ![#26](shots/shot_026_first.jpg) | 0:29.4 · 1.4s | show evidence | Infographic of Neymar transfer analysis above host | smooth move | film / TV footage |
| 27 | ![#27](shots/shot_027_first.jpg) | 0:30.8 · 0.8s | deliver the conclusion: Thesis: influence over play | Host full frame | smooth move | live action |
| 28 | ![#28](shots/shot_028_first.jpg) | 0:31.6 · 1.0s | add information: 4D chess metaphor | Chess film scene (hands, pieces) above host | static (subject moves) | film / TV footage |
| 29 | ![#29](shots/shot_029_first.jpg) | 0:32.6 · 0.6s | add information | Chess board above host | smooth move | film / TV footage |
| 30 | ![#30](shots/shot_030_first.jpg) | 0:33.2 · 0.6s | add information | Chess hands above host | handheld shake | film / TV footage |
| 31 | ![#31](shots/shot_031_first.jpg) | 0:33.8 · 1.5s | turn: Viewer-as-Neymar frame | Host full frame | smooth move | live action |
| 32 | ![#32](shots/shot_032_first.jpg) | 0:35.2 · 0.8s | add information | Neymar Al Hilal banner above host | smooth move | film / TV footage |
| 33 | ![#33](shots/shot_033_first.jpg) | 0:36.1 · 0.8s | add information | Bem Vindo welcome graphic with Neymar and plane above host | smooth move | film / TV footage |
| 34 | ![#34](shots/shot_034_first.jpg) | 0:36.9 · 2.1s | add information: Calculation | Host full frame | smooth move | live action |
| 35 | ![#35](shots/shot_035_first.jpg) | 0:39.0 · 0.5s | show evidence | Neymar PSG gesture above host | smooth move | film / TV footage |
| 36 | ![#36](shots/shot_036_first.jpg) | 0:39.5 · 0.4s | show evidence | Neymar faded graphic above host | smooth move | film / TV footage |
| 37 | ![#37](shots/shot_037_first.jpg) | 0:40.0 · 0.4s | show evidence: Number $700M | Neymar celebrating above host | static | film / TV footage |
| 38 | ![#38](shots/shot_038_first.jpg) | 0:40.4 · 1.8s | turn: Not all: more perks | Host full frame | smooth move | live action |
| 39 | ![#39](shots/shot_039_first.jpg) | 0:42.2 · 2.0s | show evidence: Perk: jet | Private jet interior above host | smooth move | film / TV footage |
| 40 | ![#40](shots/shot_040_first.jpg) | 0:44.1 · 1.4s | add information | Host full frame | smooth move | live action |
| 41 | ![#41](shots/shot_041_first.jpg) | 0:45.5 · 0.6s | add information: Perk: mansion | Host full frame | smooth move | live action |
| 42 | ![#42](shots/shot_042_first.jpg) | 0:46.2 · 0.9s | show evidence | Mansion exterior with pool above host | smooth move | film / TV footage |
| 43 | ![#43](shots/shot_043_first.jpg) | 0:47.0 · 0.8s | show evidence | Ornate gold interior above host | smooth move | film / TV footage |
| 44 | ![#44](shots/shot_044_first.jpg) | 0:47.9 · 0.8s | show evidence | Pool and sea view above host | static | film / TV footage |
| 45 | ![#45](shots/shot_045_first.jpg) | 0:48.7 · 1.7s | add information: Perk: cars | Host full frame | smooth move | live action |
| 46 | ![#46](shots/shot_046_first.jpg) | 0:50.4 · 0.8s | show evidence | Bentley above host | smooth move | film / TV footage |
| 47 | ![#47](shots/shot_047_first.jpg) | 0:51.3 · 0.7s | show evidence | Aston Martin above host | static | film / TV footage |
| 48 | ![#48](shots/shot_048_first.jpg) | 0:51.9 · 0.7s | show evidence | Lamborghini above host | static | film / TV footage |
| 49 | ![#49](shots/shot_049_first.jpg) | 0:52.6 · 1.2s | show evidence | Mercedes G-wagon above host | static | film / TV footage |
| 50 | ![#50](shots/shot_050_first.jpg) | 0:53.8 · 1.2s | deliver the conclusion: Summary of the haul | Host full frame, wide eyes | smooth move | live action |
| 51 | ![#51](shots/shot_051_first.jpg) | 0:55.0 · 0.8s | deliver the conclusion: The exchange | Neymar hands in prayer above host | smooth move | film / TV footage |
| 52 | ![#52](shots/shot_052_first.jpg) | 0:55.7 · 1.4s | deliver the conclusion: Closing line, hard stop | Neymar PSG match above host | static (subject moves) | film / TV footage |

## Cast, scenes and props

- **Visual style**: real-footage split-screen explainer: press photos, stock cars and mansions on top, host on bottom, warm studio light, yellow outlined captions plus a growing perk tally

| Id | Name | Kind | Look | Role | Voice | Shots |
|---|---|---|---|---|---|---|
| A | Kane Kallaway | person | man in black baseball cap and black hoodie with small chest logo, home-studio background with shelves and warm LED light | host / narrator on camera | fast, upbeat, conversational male voice | #1–#52 |

- Character consistency: Kane Kallaway appear across multiple shots; lock an anchor image first and feed it as reference in later shots

**Scenes**

| Scene | Where | When | Set / light | Shots |
|---|---|---|---|---|
| S1 | home studio | n/a | dark shelves, warm key light, shallow depth | #1–#52 |

## Camera and lighting

- Framing: shot size close-up 100%; subject is a face (shot size from face height)
- Camera: moving camera (gimbal / handheld pan) 100%; typical move push-in
- Lighting: soft warm front light with coloured practicals in the background (image reading; pixel measurements in the fold below)
- Grade: natural (close to the original colours); normal saturation, normal contrast, normal blacks, overall neutral
- Format: talking head (face as subject 100%, objects / hands as subject 0%, handheld 100%); image readers: b-roll news-story explainer with on-camera host (not AI video, not avatar)

<details class="ref"><summary>Per-item measurements and image readings (11)</summary>

| Aspect | Item | Verdict | Sources |
|---|---|---|---|
| Framing | shot size | close-up | measured |
| Camera | camera support | moving camera (gimbal / handheld pan) | measured |
| Camera | set-ups / locations | single locked front-on selfie-height setup, host centered; split-screen composite (b-roll top half, host bottom half) for most of the runtime | agent review |
| Camera | likely gear | phone or mirrorless on a stand | agent review |
| Lighting | soft / hard | soft light (wide lit-to-shadow ramp) | measured |
| Lighting | colour temperature | warm (about 3000–4000K) | measured |
| Lighting | overall lighting | soft warm front light with coloured practicals in the background | agent review |
| Grade | colour grade | natural (close to the original colours) | measured |
| Grade | overall grade | warm, slightly contrasty, saturated yellow captions | agent review |
| Editing | editing style | fast cuts between full host and split b-roll roughly every sentence; yellow captions with orange outline and highlighted keywords | agent review |
| Format | video format | b-roll news-story explainer with on-camera host (not AI video, not avatar) | measured: talking head; agent review |

- Note: lighting ratio, soft / hard, colour temperature and shot size are measured on the subject's pixels (the face when there is one, otherwise the in-focus region, which is an estimate); platform transcodes crush the shadows, so hardness and fill read conservative; camera angle, light source, catchlight and rim light follow the image readers. Where measurement and readers disagree, both are listed.

</details>

## Packaging layer (subtitles / styled text / stickers / sound-effect hits)

- 32 subtitle lines (bottom/middle, up to 3 rows): yellow text, red outline, line height 3.4%; entrance: hard in×22, type-on×5, scale pop×1, fade in×1
- styled text ×5 (blue fill, multi-colour / gradient, yellow fill, pop-in entrance, large size): "INSTAGRAM EVOL", "AUGUST 1ST TO ", "1. $300M salar", "1. $300M salar", "i m4"
- text label ×177 (7 of them follow an object): "RESMECT", "just signed", "the wildest", "sports contrac", "6", "$300M" …
- SFX hits on: subtitle in ×1, text label in ×1
- Placed by spoken line ×4 (with new wording they follow the line, not the old second): text label "@neymarjr" → 0.5s after "Now Neymar's", on "neymar", text label "5.7 exotic car" → 0.0s after "exotic cars,", on "exoticcars", styled text "1. $300M salar" → 0.8s into "to the money," …
- 1 persistent layers (unchanged across cuts: lay each on once for its span, not per shot): styled text "1. $300M salar" 46.0–53.8s (2 spans)

<details class="ref"><summary>text timeline (120 rows)</summary>

| Time | Kind | Text | Style | In / out | SFX |
|---|---|---|---|---|---|
| 0.00–0.50s | subtitle | Brazilian | yellow text, red outline, line height 3.3% (about 63px) | hard out | — |
| 0.50–0.90s | subtitle | soccer star | yellow text, red outline, line height 2.6% (about 50px) | hard in / hard out | — |
| 0.90–1.50s | subtitle | Neymar | yellow text, line height 4.0% (about 76px) | hard out | pop |
| 1.50–1.60s | text label | RESMECT | blue text, blue outline, line height 5.6% (about 108px) | hard in / hard out | — |
| 1.50–2.00s | text label | just signed | yellow text, orange outline, line height 3.5% (about 68px) | hard in / hard out | — |
| 2.00–2.10s | text label | the wildest | yellow text, orange outline, line height 3.0% (about 59px) | hard in / hard out | — |
| 2.50–3.50s | text label | sports contract | yellow text, orange outline, grey box, line height 3.4% (about 65px) | hard out | — |
| 3.50–4.50s | subtitle | you'll ever see. | yellow text, orange outline, line height 3.8% (about 72px) | hard in / hard out | — |
| 4.50–4.60s | text label | 6 | black text, line height 2.1% (about 41px) | hard in / hard out | — |
| 4.50–5.10s | text label | $300M | yellow text, red outline, line height 6.7% (about 129px) | hard in / fade out | — |
| 4.50–5.00s | text label | $300M | yellow text, orange outline, line height 2.9% (about 55px) | hard in / hard out | — |
| 4.90–5.10s | text label | to play in | yellow text, red outline, black box, line height 3.6% (about 69px) | hard in / hard out | whoosh |
| 5.50–6.10s | text label | ALHILAL | white text, blue outline, line height 2.6% (about 50px) | hard in / fade out | — |
| 5.50–6.40s | text label | SAVVY | blue text, keywords highlighted in blue, line height 4.8% (about 92px) | hard in / hard out | — |
| 5.50–6.40s | text label | Saudi Arabia. | yellow text, orange outline, line height 2.7% (about 52px) | hard in / hard out | — |
| 5.50–6.40s | text label | Jahez | red text, line height 1.9% (about 36px) | hard in / hard out | — |
| 6.40–7.10s | subtitle | But the salary | yellow text, red outline, line height 3.9% (about 75px) | hard in / hard out | — |
| 7.00–7.10s | text label | US | blue text, bold, line height 2.7% (about 51px) | hard in / hard out | — |
| 7.00–7.10s | text label | spor | white text, blue outline, keywords highlighted in grey, line height 2.9% (about 55px) | hard in / hard out | — |
| 7.00–7.70s | text label | is a joke | yellow text, orange outline, line height 3.6% (about 70px) | slide in / hard out | — |
| 7.20–7.70s | text label | NEYMAR JR | white text, pink outline, black box, line height 4.5% (about 85px) | fade in / hard out | — |
| 7.40–7.70s | text label | cocedoo | white text, line height 2.7% (about 52px) | fade in / hard out | — |
| 7.50–7.60s | text label | 10 | white text, red outline, line height 12.2% (about 234px) | hard in / hard out | — |
| 8.00–8.60s | text label | H145 | black text, line height 1.1% (about 22px) | fade in / hard out | — |
| 8.00–8.60s | text label | AIRBUS | grey text, line height 1.6% (about 31px) | fade in / hard out | — |
| 8.00–8.60s | text label | PP | white text, black outline, line height 2.1% (about 40px) | slide in / fade out | — |
| 8.00–8.10s | text label | compared to | yellow text, orange outline, line height 3.0% (about 57px) | hard in / hard out | — |
| 8.20–9.80s | text label | he's gonna get. | yellow text, orange outline, line height 3.6% (about 69px) | hard out | — |
| 9.00–9.10s | text label | Pro | blue text, blue outline, line height 5.4% (about 103px) | hard in / hard out | — |
| 9.00–9.10s | text label | Fly | white text, grey outline, line height 4.1% (about 78px) | hard in / hard out | — |
| 9.00–9.10s | text label | Emirates | white text, grey outline, line height 7.0% (about 133px) | hard in / hard out | — |
| 9.50–9.60s | text label | 0 | white text, blue outline, line height 5.0% (about 96px) | hard in / hard out | — |
| 9.50–9.60s | text label | uares | white text, grey outline, line height 4.3% (about 83px) | hard in / hard out | — |
| 9.80–10.90s | subtitle | crazy this is. | yellow text, red outline, line height 3.7% (about 70px) | hard in / hard out | — |
| 10.90–12.60s | text label | 1. $300M salary | yellow text, line height 3.7% (about 70px) | hard in / hard out | — |
| 11.00–11.90s | text label | Neymar gets paid | yellow text, orange outline, line height 3.6% (about 70px) | hard out | — |
| 11.90–12.60s | text label | an extra | yellow text, orange outline, line height 2.5% (about 48px) | hard in / hard out | — |
| 12.00–12.10s | text label | NE | blue text, cyan outline, line height 6.3% (about 122px) | hard in / hard out | — |
| 12.50–14.50s | subtitle | $540,000 | yellow text, red outline, line height 3.5% (about 67px) | type-on / hard out | — |
| 14.50–14.60s | text label | RadBull | white text, line height 1.9% (about 37px) | hard in / hard out | — |
| 14.50–15.00s | text label | every time | yellow text, red outline, line height 3.0% (about 57px) | hard in / hard out | — |
| 14.50–16.10s | text label · follows an object | 1. $300M salary | yellow text, brown outline, line height 3.0% (about 57px) | hard in / hard out | — |
| 14.50–16.50s | text label | 1N | grey text, bold, line height 1.4% (about 27px) | hard out | — |
| 14.60–15.20s | text label | he posts | yellow text, orange outline, black box, line height 3.4% (about 66px) | slide in / slide out | — |
| 15.00–16.20s | text label | RedBull ⏎ NEYMARE | white text, grey outline, keywords highlighted in grey, line height 1.8% (about 35px) | type-on / hard out | — |
| 15.00–16.20s | text label | NEYMARE | white text, grey outline, keywords highlighted in black, line height 2.7% (about 52px) | pop / hard out | — |
| 15.00–16.10s | subtitle | 2. $540K/Saudi-related social post | yellow text, brown outline, blue box, line height 2.9% (about 55px) | hard in / hard out | — |
| 15.50–15.80s | text label | something | yellow text, orange outline, black box, line height 3.6% (about 69px) | hard in / hard out | — |
| 15.80–16.50s | text label | positive | yellow text, orange outline, line height 3.9% (about 75px) | hard in / hard out | — |
| 16.50–17.50s | subtitle | about the Saudis | yellow text, red outline, line height 2.9% (about 55px) | hard in / hard out | — |
| 17.50–18.40s | text label | ALHILAL | white text, blue outline, line height 2.3% (about 45px) | hard in / hard out | — |
| 17.50–18.40s | text label | on his socials. | yellow text, orange outline, line height 3.0% (about 57px) | hard in / hard out | — |
| 18.40–18.60s | subtitle | no cap to | yellow text, red outline, line height 3.6% (about 69px) | hard in / hard out | — |
| 19.00–20.40s | text label | toSTV | white text, orange outline, keywords highlighted in yellow, line height 3.6% (about 69px) | pop / hard out | — |
| 19.00–19.10s | text label | how many times | yellow text, orange outline, grey box, line height 3.2% (about 61px) | hard in / hard out | — |
| 19.20–20.40s | text label | he can post. | yellow text, orange outline, line height 3.4% (about 65px) | hard in / hard out | — |
| 20.40–20.90s | subtitle | Now Neymar's | yellow text, red outline, line height 3.6% (about 69px) | hard in / hard out | — |
| 20.90–21.60s | subtitle | the 18th | yellow text, red outline, line height 3.1% (about 60px) | hard in / hard out | — |
| 21.30–21.60s | text label |  Musician | white text, line height 1.6% (about 30px) | type-on / hard out | — |
| 21.30–21.60s | text label | 21 ⏎ 22 | grey text, keywords highlighted in black, line height 1.2% (about 24px) | slide in / hard out | — |
| 21.40–21.60s | text label | Television personality and model ⏎ Music | white text, line height 1.6% (about 31px) | hard in / hard out | — |
| 21.40–21.60s | text label | 213 | grey text, line height 1.5% (about 28px) | type-on / hard out | — |
| 21.40–21.60s | text label | @neymarjr | blue text, keywords highlighted in blue, line height 1.7% (about 33px) | pop / hard out | — |
| 21.40–21.60s | text label | @katvnerry | white text, line height 1.6% (about 31px) | pop / hard out | — |
| 21.50–21.60s | text label | @selenagomez | white text, line height 1.8% (about 35px) | hard in / hard out | — |
| 21.50–21.60s | text label | Selena Gomez | white text, line height 1.7% (about 33px) | hard in / hard out | — |
| 21.50–21.60s | text label | 427 | grey text, keywords highlighted in grey, line height 1.5% (about 28px) | hard in / hard out | — |
| 21.50–21.60s | text label | 4 | white text, black outline, keywords highlighted in black, line height 1.1% (about 21px) | hard in / hard out | — |
| 21.50–21.60s | text label | @kyliejenner | blue text, keywords highlighted in blue, line height 1.8% (about 35px) | hard in / hard out | — |
| 21.50–21.60s | text label | 398 ⏎ 389 ⏎ 378 | white text, keywords highlighted in black, line height 1.6% (about 30px) | hard in / hard out | — |
| 21.50–21.60s | text label | 5 | grey text, keywords highlighted in black, line height 1.3% (about 26px) | hard in / hard out | — |
| 21.50–21.60s | text label | Kylie Jenner | blue text, line height 1.6% (about 30px) | hard in / hard out | — |
| 21.50–21.60s | text label | @therock ⏎ @arianagrande | white text, line height 1.8% (about 35px) | hard in / hard out | — |
| 21.50–21.60s | text label | 6 | white text, black outline, line height 1.2% (about 24px) | hard in / hard out | — |
| 21.50–21.60s | text label | Dwayne Johnson ⏎ Ariana Grande | white text, keywords highlighted in blue, line height 1.5% (about 29px) | hard in / hard out | — |
| 21.50–21.60s | text label | 7 | grey text, keywords highlighted in black, line height 1.2% (about 22px) | hard in / hard out | — |
| 21.50–21.60s | text label | @kimkardashian | blue text, white outline, keywords highlighted in white, line height 1.7% (about 33px) | hard in / hard out | — |
| 21.50–21.60s | text label | Kim Kardashian | blue text, keywords highlighted in blue, line height 1.7% (about 33px) | hard in / hard out | — |
| 21.50–21.60s | text label | 363 | white text, line height 1.5% (about 28px) | hard in / hard out | — |
| 21.50–21.60s | text label | 8 | white text, keywords highlighted in black, line height 1.2% (about 22px) | hard in / hard out | — |
| 21.50–21.60s | text label | @beyonce ⏎ @khloekardashian ⏎ @nike ⏎ @k | white text, keywords highlighted in blue, line height 1.6% (about 31px) | hard in / hard out | — |
| 21.50–21.60s | text label | Beyonce | blue text, keywords highlighted in white, line height 1.6% (about 31px) | hard in / hard out | — |
| 21.50–21.60s | text label | 315 | white text, keywords highlighted in grey, line height 1.5% (about 28px) | hard in / hard out | — |
| 21.50–21.60s | text label | 9 ⏎ 10 ⏎ 11 | white text, keywords highlighted in black, line height 1.2% (about 24px) | hard in / hard out | — |
| 21.50–21.60s | text label | 311 | black text, keywords highlighted in white, line height 1.5% (about 28px) | hard in / hard out | — |
| 21.50–21.60s | text label | Khloe Kardashian | white text, line height 1.3% (about 26px) | hard in / hard out | — |
| 21.50–21.60s | text label | 303 | white text, line height 1.4% (about 27px) | hard in / hard out | — |
| 21.50–21.60s | text label | Sportswear multinational | grey text, keywords highlighted in white, line height 1.5% (about 28px) | hard in / hard out | — |
| 21.50–21.60s | text label | Nike ⏎ Kendall Jenner | blue text, keywords highlighted in blue, line height 1.6% (about 30px) | hard in / hard out | — |
| 21.50–21.60s | text label | 12 ⏎ 13 ⏎ 14 ⏎ 15 | grey text, keywords highlighted in black, line height 1.6% (about 30px) | hard in / hard out | — |
| 21.50–21.60s | text label | Model and television personality ⏎ Music | white text, keywords highlighted in grey, line height 1.5% (about 29px) | hard in / hard out | — |
| 21.50–21.60s | text label | 293 | black text, line height 1.5% (about 28px) | hard in / hard out | — |
| 21.50–21.60s | text label | Justin Bieber ⏎ National Geographic ⏎ Ta | white text, keywords highlighted in blue, line height 1.6% (about 30px) | hard in / hard out | — |
| 21.50–21.60s | text label | 293 | grey text, keywords highlighted in white, line height 1.5% (about 28px) | hard in / hard out | — |
| 21.50–21.60s | text label | Magazine | black text, line height 1.5% (about 28px) | hard in / hard out | — |
| 21.50–21.60s | text label |  Musician | white text, line height 1.6% (about 30px) | hard in / hard out | — |
| 21.50–21.60s | text label | @virat.kohli | white text, line height 1.3% (about 26px) | hard in / hard out | — |
| 21.50–21.60s | text label | Virat Kohli | blue text, keywords highlighted in blue, line height 1.3% (about 26px) | hard in / hard out | — |
| 21.50–21.60s | text label | Cricketer | grey text, line height 1.3% (about 26px) | hard in / hard out | — |
| 21.50–21.60s | text label | Jennifer Lopez | white text, line height 1.7% (about 33px) | hard in / hard out | — |
| 21.50–21.60s | text label | Musician and actress | white text, line height 1.6% (about 31px) | hard in / hard out | — |
| 21.50–21.60s | text label | 17 | black text, white outline, line height 1.5% (about 28px) | hard in / hard out | — |
| 21.50–21.60s | text label | @nickiminaj | white text, keywords highlighted in blue, line height 1.7% (about 33px) | hard in / hard out | — |
| 21.50–21.60s | text label | Nicki Minaj | blue text, keywords highlighted in blue, line height 1.7% (about 33px) | hard in / hard out | — |
| 21.50–21.60s | text label | 225 | white text, line height 1.5% (about 28px) | hard in / hard out | — |
| 21.50–21.60s | text label | 18 | white text, keywords highlighted in black, line height 1.3% (about 26px) | hard in / hard out | — |
| 21.50–21.60s | text label | 19 ⏎ @mileycyrus | white text, black outline, keywords highlighted in blue, line height 1.7% (about 33px) | hard in / hard out | — |
| 21.50–21.60s | text label | Kourtney Kardashian ⏎ Miley Cyrus ⏎  Ney | blue text, keywords highlighted in blue, line height 1.8% (about 35px) | hard in / hard out | — |
| 21.50–21.60s | text label | 224 | white text, keywords highlighted in grey, line height 1.5% (about 28px) | hard in / hard out | — |
| 21.50–21.60s | text label | 20 | white text, keywords highlighted in black, line height 1.6% (about 30px) | hard in / hard out | — |
| 21.50–21.60s | text label | Footballer | black text, keywords highlighted in white, line height 1.5% (about 28px) | hard in / hard out | — |
| 21.50–21.60s | text label | 212 | black text, line height 1.4% (about 27px) | hard in / hard out | — |
| 21.50–21.60s | text label | 204 | white text, line height 1.4% (about 27px) | hard in / hard out | — |
| 21.50–21.60s | text label | Katv Perry | white text, line height 1.3% (about 26px) | hard in / hard out | — |
| 24.00–24.60s | text label · follows an object | 270 ⏎ 256 ⏎ 250 | white text, black outline, keywords highlighted in grey, line height 1.8% (about 35px) | pop / hard out | — |
| 24.50–24.60s | text label | SUBS | grey text, line height 0.9% (about 17px) | hard in / hard out | — |
| 24.50–24.70s | text label | 4.2M | white text, line height 1.6% (about 31px) | hard in / fade out | — |
| 24.50–24.60s | text label | 14.5K | white text, line height 1.6% (about 30px) | hard in / hard out | — |
| 24.90–25.20s | text label | million | yellow text, orange outline, line height 3.4% (about 66px) | hard in / hard out | — |
| 25.20–26.30s | text label | followers. | yellow text, orange outline, line height 3.1% (about 60px) | hard out | — |

</details>

| Time | Layer | Spoken line |
|---|---|---|
| 21.40s | text label "@neymarjr" | 0.5s after "Now Neymar's", on "neymar" |
| 42.00s | styled text "1. $300M salar" | 0.8s into "to the money," |
| 46.00s | styled text "1. $300M salar" | 0.5s into "He was also given" |
| 50.40s | text label "5.7 exotic car" | 0.0s after "exotic cars,", on "exoticcars" |

- Remake: import `packaging/subtitles.srt` into your editor and replace the words; styled version in `packaging/overlays.ass`

## Sound

**Voice**

- Source: to confirm
- Remake: capsule-cinema DoubaoTTSTool / UniversalTTSTool (or a MiniMax cloned voice); use duration-controlled TTS when it must fit the original time window; follow each line's delivery in the script, add tone tags only on the lines where the emotion turns, and write lines the way they are spoken (pauses, fillers), not as written copy

**Music**

- Tempo: 138 BPM; F major; ending: ends before the video
- Source: to confirm
- Remake: The original track leans stock library music: search a library by BPM / mood / key for a similar track, or generate a royalty-free track in a similar style with AI

**Sound effects** (2)

| Sound | Listen | Type | Times used | At | On screen |
|---|---|---|---|---|---|
| F1 | [listen](sfx/sfx_01.wav) | pop | 1 | 1.0s | subtitle "Neymar" appears |
| F2 | [listen](sfx/sfx_02.wav) | whoosh | 1 | 4.8s | text label "to play in" appears |

- Remake: play each sound, find a similar one in your editor's library and place it at the times under “At”

**Listen to the tracks**

- voice: [stems/vocals.wav](stems/vocals.wav)
- music: [stems/music.wav](stems/music.wav)

<details class="ref"><summary>Sound measurements and evidence</summary>

![audio](audio.png)

- Loudness -17.5 dBFS, peak -0.8 dBFS
- sound runs across cuts, laid in post as one bed (background changes 6.9dB at cuts vs 6.1dB within shots)
- Voice on 89% of the duration, pitch about 193.4Hz
- Voice source: to confirm (TTS voice-over 43%, human recording 43%, native dialogue from the AI video model 14%)
- tempo may also be 68.9/275.6 BPM; music on 51% of the duration (12.0–53.5s); section changes at 6.0s, 10.0s, 14.5s, 18.5s, 30.0s, 34.0s; 18% of cuts land on a beat (chance: about 16%)
- Music source: to confirm (stock library music 60%, AI-generated music 20%, well-known song 20%)
  - The music is a bed under the picture: in a regular video the bed usually comes from a stock library (prior)
  - The voice is speech / narration, not singing (sustained-pitch ratio 0.09): a regular "voice-over + music bed" video
  - Nothing about this track beyond the format prior and weak cues like the ending (no source heard, no platform music tag): source to confirm; an AI-generated bed cannot be told from a library bed here
  - How to confirm: Check the music tag on the original Douyin / Xiaohongshu / TikTok post: a song title → existing track; "original sound - @creator" → uploaded by the creator (for music videos, usually an AI song)
  - How to confirm: Run it through Shazam / ACRCloud or another song-ID service: a hit means an existing song

</details>

## Open questions

- Shot #2 (1.5–3.5s): film / TV footage rests on a single image reader (the tools cannot measure this class): film / TV footage is easily confused with AI dramas and self-shot footage, take another look
- Shot #4 (4.5–5.5s): film / TV footage rests on a single image reader (the tools cannot measure this class): film / TV footage is easily confused with AI dramas and self-shot footage, take another look
- Shot #5 (5.5–6.4s): film / TV footage rests on a single image reader (the tools cannot measure this class): film / TV footage is easily confused with AI dramas and self-shot footage, take another look
- Shot #7 (7.1–7.7s): film / TV footage rests on a single image reader (the tools cannot measure this class): film / TV footage is easily confused with AI dramas and self-shot footage, take another look
- Shot #8 (7.7–8.2s): film / TV footage rests on a single image reader (the tools cannot measure this class): film / TV footage is easily confused with AI dramas and self-shot footage, take another look
- Shot #9 (8.2–8.8s): film / TV footage rests on a single image reader (the tools cannot measure this class): film / TV footage is easily confused with AI dramas and self-shot footage, take another look
- Shot #10 (8.8–9.8s): film / TV footage rests on a single image reader (the tools cannot measure this class): film / TV footage is easily confused with AI dramas and self-shot footage, take another look
- Shot #12 (10.9–12.6s): film / TV footage rests on a single image reader (the tools cannot measure this class): film / TV footage is easily confused with AI dramas and self-shot footage, take another look
- Shot #14 (14.5–16.5s): film / TV footage rests on a single image reader (the tools cannot measure this class): film / TV footage is easily confused with AI dramas and self-shot footage, take another look
- Shot #16 (17.5–18.4s): film / TV footage rests on a single image reader (the tools cannot measure this class): film / TV footage is easily confused with AI dramas and self-shot footage, take another look
- Shot #18 (19.2–20.4s): film / TV footage rests on a single image reader (the tools cannot measure this class): film / TV footage is easily confused with AI dramas and self-shot footage, take another look
- Shot #21 (24.2–24.8s): Tools say AI-generated video, the image review says screen recording / screenshot; on the AI / live-action axis the fusion follows the tools (eval-calibrated): check the frames to see whether the review's evidence is really visible
- Shot #22 (24.8–25.4s): Tools say AI-generated video, the image review says screen recording / screenshot; on the AI / live-action axis the fusion follows the tools (eval-calibrated): check the frames to see whether the review's evidence is really visible
- Shot #23 (25.4–26.3s): 3D render at only 49% confidence, runner-up AI-generated video
- Shot #25 (27.4–29.4s): film / TV footage rests on a single image reader (the tools cannot measure this class): film / TV footage is easily confused with AI dramas and self-shot footage, take another look
- Shot #26 (29.4–30.8s): film / TV footage rests on a single image reader (the tools cannot measure this class): film / TV footage is easily confused with AI dramas and self-shot footage, take another look
- Shot #28 (31.6–32.6s): film / TV footage rests on a single image reader (the tools cannot measure this class): film / TV footage is easily confused with AI dramas and self-shot footage, take another look
- Shot #29 (32.6–33.2s): film / TV footage rests on a single image reader (the tools cannot measure this class): film / TV footage is easily confused with AI dramas and self-shot footage, take another look
- Shot #30 (33.2–33.8s): film / TV footage rests on a single image reader (the tools cannot measure this class): film / TV footage is easily confused with AI dramas and self-shot footage, take another look
- Shot #32 (35.2–36.1s): film / TV footage rests on a single image reader (the tools cannot measure this class): film / TV footage is easily confused with AI dramas and self-shot footage, take another look
- Shot #33 (36.1–36.9s): film / TV footage rests on a single image reader (the tools cannot measure this class): film / TV footage is easily confused with AI dramas and self-shot footage, take another look
- Shot #35 (39.0–39.5s): film / TV footage rests on a single image reader (the tools cannot measure this class): film / TV footage is easily confused with AI dramas and self-shot footage, take another look
- Shot #36 (39.5–40.0s): film / TV footage rests on a single image reader (the tools cannot measure this class): film / TV footage is easily confused with AI dramas and self-shot footage, take another look
- Shot #37 (40.0–40.4s): film / TV footage rests on a single image reader (the tools cannot measure this class): film / TV footage is easily confused with AI dramas and self-shot footage, take another look
- Shot #39 (42.2–44.1s): film / TV footage rests on a single image reader (the tools cannot measure this class): film / TV footage is easily confused with AI dramas and self-shot footage, take another look
- Shot #42 (46.2–47.0s): film / TV footage rests on a single image reader (the tools cannot measure this class): film / TV footage is easily confused with AI dramas and self-shot footage, take another look
- Shot #43 (47.0–47.9s): film / TV footage rests on a single image reader (the tools cannot measure this class): film / TV footage is easily confused with AI dramas and self-shot footage, take another look
- Shot #44 (47.9–48.7s): film / TV footage rests on a single image reader (the tools cannot measure this class): film / TV footage is easily confused with AI dramas and self-shot footage, take another look
- Shot #46 (50.4–51.3s): film / TV footage rests on a single image reader (the tools cannot measure this class): film / TV footage is easily confused with AI dramas and self-shot footage, take another look
- Shot #47 (51.3–51.9s): film / TV footage rests on a single image reader (the tools cannot measure this class): film / TV footage is easily confused with AI dramas and self-shot footage, take another look
- Shot #48 (51.9–52.6s): film / TV footage rests on a single image reader (the tools cannot measure this class): film / TV footage is easily confused with AI dramas and self-shot footage, take another look
- Shot #49 (52.6–53.8s): film / TV footage rests on a single image reader (the tools cannot measure this class): film / TV footage is easily confused with AI dramas and self-shot footage, take another look
- Shot #51 (55.0–55.7s): film / TV footage rests on a single image reader (the tools cannot measure this class): film / TV footage is easily confused with AI dramas and self-shot footage, take another look
- Shot #52 (55.7–57.1s): film / TV footage rests on a single image reader (the tools cannot measure this class): film / TV footage is easily confused with AI dramas and self-shot footage, take another look
- No AI listened to the soundtrack (the review covered the picture only): real voice versus TTS is inferred from the waveform; the effects were found on the separated effects track and their types are estimated from the sound. Play the stems and each effect under “Sound” to check
- music source to confirm: most likely stock library music (60%); how to check is under “Sound”
- voice source to confirm: most likely TTS voice-over (43%); how to check is under “Sound”

# Part two · Remake plan

Planned for **MiniMax H3 / H3 Max**: ≤15 s per call, several shots per call, takes reference video (3 clips, ≤15 s in all), ≤9 reference images, first / last frame, native sound. Name another model and the split, lengths and prompts are redone for it.

## Remake it yourself: do it in this order

Copy the method and the rhythm, not the pictures: keep what each part does and fill it with your own content and material.

This is a film commentary / film-clip montage. Do the steps in this order; the detail for each is in the matching subsection below. 38% of the time is a talking head; its steps are included.

1. **Write the content**: write yours in the same 28 steps as the original (narrative line under “Content and structure”)
2. **Collect material**: the real material in the picture (live footage, clip from a film / series, UI screenshot, screen recording) needs the original files, listed under “What to prepare”; one reference image per recurring character to lock appearance across shots: Kane Kallaway
3. **Generate**: 1 call (2 s), several shots each. Each shot gets one source frame for composition (subtitles erased, in `remake/refs/`), the swapped-in people, animals and products get reference images, and the prompt lists the shots in order
4. **Adapt the prompts to your model**: each unit's draft is already laid out in MiniMax H3 / H3 Max's shot, tag and audio format; refine it against the model's prompt guide before generating (or run `rea-video plan <folder> --rewrite-prompts`)
5. **Shoot**: phone held vertical, mostly close-up; light: three-quarter key + fill (standard set-up) — key from the front-side of the subject, fill light or bounce board on the other side lifting the shadows, key: LED + softbox / umbrella, 45° to the front-side, a little above eye level; grade: natural (close to the original colours) (setups under “Shoot”)
6. **Motion graphics**: have the agent make an editable first version and change the text and pictures on top of it rather than starting from scratch; the first version is only a start, where it differs from the original is under “Code build”
7. **Voice**: where the original voice comes from is to confirm; record it yourself or use TTS; 10 lines with their pace in the script table under “Sound”; delivery per “Acting and emotion”
8. **Edit**: follow the order and lengths in the shot list; the original has 52 shots at 1.1s each; 7 transitions under “Edit”
9. **Subtitles and styled text**: import `packaging/subtitles.srt` and replace the words; timing and style under “Packaging layer”
10. **Music**: find a track at the same tempo and mood (source: to confirm, about 138 BPM, F major)
11. **Sound effects**: 2; place similar ones from a library at the times under “Sound”
12. **Put it together and compare**: hand the shots you made to the agent; it places them on the original timeline, keeps the original where yours are missing, and renders a side-by-side comparison with the original

### What to prepare

- Real files shown in the picture (screenshots, photos, recordings; get the originals):
  - **clip from a film / series** (whole frame): shots #2, #4, #5, #7–#10, #12, #14, #16, #18, #25, #26, #28–#30, #32, #33, #35–#37, #39, #42–#44, #46–#49, #51, #52, 30.9s in all
  - **UI screenshot** (whole frame): shots #20, 2.6s in all
  - **screen recording** (part of the frame x0% y0% w100% h67%): shots #20, 2.6s in all
  - **screen recording** (part of the frame x0% y4% w100% h44%): shots #23, 0.9s in all

### Shoot

Shoot every shot of one scene before moving to the next; within a scene, shoot the wider sizes first and the close-ups last so the lighting is set only once. Leave about 1s of handle at both ends of every take.

**S1**: shots #1, #3, #6, #11, #13, #15, #17, #19, #24, #27, #31, #34, #38, #40, #41, #45, #50 (21.52s on screen); home studio, dark shelves, warm key light, shallow depth
- Lighting: three-quarter key + fill (standard set-up), key light frame right, three-quarter front, warm (about 3000–4000K)
- Setup close-up · moving camera (gimbal / handheld pan) · pan / track/pull-out/push-in: shots #1, #3, #6, #11, #13, #15, #17, #19, #24, #27, #31, #34, #38, #40, #41, #45, #50, 21.52s on screen, shoot about 55.5s

### AI generation

**1 generation, 2 s in total**

> ⚠️ G1: the prompts are the tool's drafts, already in MiniMax H3 / H3 Max's layout. Check them against the model's conventions and good prompts for similar shots, then put the finals into `remake/prompts.json`; `rea-video plan` then checks the format.

- **How it is generated**: multi-shot from key frames

| Part | Shots | Time | Length | Prepare |
|---|---|---|---|---|
| G1 | #21–#23 | 24.2–26.3s | generate 4s, trim to 2.1s | reference images |

<details class="ref"><summary>Why it is split this way</summary>

- Grouping: consecutive shots share a call where they fit, ≤10s per call, ≤4 shots; a long stretch is cut at a scene change first
- Inputs: the model also takes reference video, but key frames are used here: one key frame per shot fixes composition and look, swapped-in things get their own images
- Audio: the model can generate action sound effects and ambience along with the picture; the voice was recorded by a person: record it separately and mix it in rather than having the video model speak, so copy and timing stay editable
- Packaging: the text label, subtitle on the generated shots is post-production packaging: keep it out of the prompts (erased from source references) and lay it back on from the packaging timeline after generation

</details>

<details><summary>Frames to make first (3)</summary>

When swapping people or products, or switching to shot-by-shot image-to-video, prepare each shot's first frame as below:

| Shot | Role | How | Reference images | Save as |
|---|---|---|---|---|
| #21 | first frame | text-to-image (also serves as character anchor image) | `shots/shot_021_first.jpg` (source first frame: composition and style reference) | `remake/redrawn/shot021.png` |
| #22 | first frame | image-to-image / reference edit (lock character look) | anchor frame from shot #21 (locks Kane Kallaway look and outfit); `shots/shot_022_first.jpg` (source first frame: shot framing and pose reference) | `remake/redrawn/shot022.png` |
| #23 | first frame | image-to-image / reference edit (lock character look) | anchor frame from shot #21 (locks Kane Kallaway look and outfit); `shots/shot_023_first.jpg` (source first frame: shot framing and pose reference) | `remake/redrawn/shot023.png` |

- **#21 first frame (text-to-image (also serves as character anchor image))**
  - Image prompt: Vertical 9:16. medium close-up, subject in the lower middle of the frame, camera push-in. Collage of Neymar photos above host
- **#22 first frame (image-to-image / reference edit (lock character look))**
  - Image prompt: Keep the exact facial features and outfit from shot #21's anchor image: Vertical 9:16. medium close-up, subject in the lower middle of the frame, camera push-in. Collage above host
- **#23 first frame (image-to-image / reference edit (lock character look))**
  - Image prompt: Keep the exact facial features and outfit from shot #21's anchor image: Vertical 9:16. medium close-up, subject in the lower middle of the frame, camera push-in. Neymar Instagram profile screenshot above host

</details>

<details><summary>G1 · shots #21–#23 · 2.1s</summary>

- reference images: source frames of shots #21, #22, #23 (subtitles erased)
- Acting #21: animated, conversati (medium) · eyes to camera, raised eyebrows, open-mouth emphasis (expression in the first frame, see “Acting and emotion”)
- Acting #22: animated, conversati (medium) · eyes to camera, raised eyebrows, open-mouth emphasis (expression in the first frame, see “Acting and emotion”)
- Acting #23: animated, conversati (medium) · eyes to camera, raised eyebrows, open-mouth emphasis (expression in the first frame, see “Acting and emotion”)

Draft prompt (in MiniMax H3 / H3 Max's layout; check it and put the final into remake/prompts.json before generating):

```text
integrated_multimodal_description: Generate the shots below in order in one go, hard cuts between them; each shot takes composition, size and camera from its source frame image. Vertical 9:16; three-quarter key + fill, soft light, warm tones, background sharp.
[Shot 1] Collage of Neymar photos above host. Acting (moderate, not exaggerated): eyes to camera, raised eyebrows, open-mouth emphasis; hand gestures, slight lean in (composition: <Picture 1>)
[Shot 2] At 00:00.626, the camera cuts to: Collage above host. Acting (moderate, not exaggerated): eyes to camera, raised eyebrows, open-mouth emphasis; hand gestures, slight lean in (composition: <Picture 2>)
[Shot 3] At 00:01.252, the camera cuts to: Neymar Instagram profile screenshot above host. Acting (moderate, not exaggerated): eyes to camera, raised eyebrows, open-mouth emphasis; hand gestures, slight lean in (composition: <Picture 3>)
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

- Part 1: shots #20 (21.6–24.2s); #20 use real screen recordings

Remake assets (all in the report folder; hand them over together with the data below to whoever writes the code, or to an LLM):
- `shots/shot_XXX_first.jpg` / `_last.jpg`: first / last frame of each shot at full size, for layout, type size and margins
- `shots/shot_XXX_strip.jpg`: key frames about every 0.5 s, to follow the animation
- `shots/shot_XXX_elements.jpg` and `_el_NN.jpg` / `_st_NN.jpg` / `_ly_NN.jpg`: full-size crop of every element once settled, numbered as in the motion timeline; redraw shapes from them, cut out icons, logos and illustrations that cannot be redrawn
- `packaging/overlays.ass`, `packaging/timeline.json`: timing, position and colour of the text

How to build the pictures (by the measured picture type):
- data chart: SVG / D3 scales for axes and marks, numbers counted up with interpolate(), bars / lines grown with spring()

| Shot | Time | Build | Picture | Camera | Colours | On-screen text |
|---|---|---|---|---|---|---|
| #20 | 21.6–24.2s | data chart | Instagram most-followed ranking table above host | picture drifts up | ground #eaeff2 · #0d0a0d #594940 #8e6b58 #becbdc · drawn #160f0e #564139 #8c95aa #f2f4ee | 7 / @arianagrande / Ariana Grande / 378 / Musician, actress and businesswon / Television personality, model and |

Per-shot motion timeline (measured: positions in % of frame width / height, colours sampled once the element settles; read together with the key-frame strip)

<details class="ref"><summary>Motion #20 21.6–24.2s · 11 events</summary>

![#20 21.6–24.2s](shots/shot_020_strip.jpg)

- Ground #eaeff2; other main colours #0d0a0d #594940 #8e6b58 #becbdc; drawn layer #160f0e #564139 #8c95aa #f2f4ee
Element crops (numbers match the motion list below; L = the continuously moving layer mid-shot and at the end, S = elements that never move), full-size files in `shots/`:

![#20 21.6–24.2s](shots/shot_020_elements.jpg)

- [crop L1](shots/shot_020_ly_01.jpg) [crop L2](shots/shot_020_ly_02.jpg) · Continuous layer: 44% of the frame moves through the whole shot (x 0%–100%, y 0%–100%), e.g. drifting gradients, particle flow, breathing glow
1. 21.67–23.54s · top (x 36%–69%, y 6%–20%) · changes, moves rightward, linear · #dfebf7 · text “315 / Khloe Kardashian / 311” · [crop](shots/shot_020_el_01.jpg)
2. 21.67–23.54s · top (x 38%–69%, y 26%–32%) · appears, linear · #d7dadd · text “250 / 225 / 224” · [crop](shots/shot_020_el_02.jpg)
3. 21.67–23.54s · middle (x 40%–62%, y 36%–42%) · appears, linear · #a1827d · text “212 / 204” · [crop](shots/shot_020_el_03.jpg)
4. 22.00–23.54s · middle (x 42%–69%, y 34%–35%) · appears, ease-in-out · #be9999 · text “224 / 213 / 212” · [crop](shots/shot_020_el_04.jpg)
5. 22.34–23.54s · top (x 38%–62%, y 28%–30%) · appears, slides rightward, linear · #d8dadd · text “225” · [crop](shots/shot_020_el_05.jpg)
6. 22.40–23.54s · middle (x 38%–69%, y 38%–39%) · appears, linear · #b7abb7 · text “212 / 204” · [crop](shots/shot_020_el_06.jpg)
7. 22.67–23.54s · top (x 38%–69%, y 11%–24%) · appears, slides downward, linear · #d9dadf · text “303 / 293 / 282” · [crop](shots/shot_020_el_07.jpg)
8. 23.07–23.54s · top right (x 82%–100%, y 11%–17%) · appears, ease-in · #a69999 · text “Sportswear multinational /  Model and television personality” · [crop](shots/shot_020_el_08.jpg)
9. 23.14–23.54s · middle (x 40%–69%, y 35%–45%) · appears, linear · #afadc9 · text “213 / 212 / 204” · [crop](shots/shot_020_el_09.jpg)
10. 23.34–23.54s · top (x 40%–62%, y 25%–32%) · appears, linear · #d7dadd · text “250 / 225 / 224” · [crop](shots/shot_020_el_10.jpg)
11. 23.34–24.14s · bottom right (x 62%–100%, y 78%–96%) · changes, moves downward, ease-in · #7b5b49 · [crop](shots/shot_020_el_11.jpg)

</details>

### Film / TV source

- These shots are cut from existing films or series: find the same clips in the source and cut them; rights belong to the studio and commercial use needs a licence. Without the source, shoot them yourself with the same shot size, camera setup and lighting, or approximate them with AI

- 1.5–3.5s 1 shot
- 4.5–6.4s 2 shots
- 7.1–9.8s 4 shots
- 10.9–12.6s 1 shot
- 14.5–16.5s 1 shot
- 17.5–18.4s 1 shot
- 19.2–20.4s 1 shot
- 27.4–30.8s 2 shots
- 31.6–33.8s 3 shots
- 35.2–36.9s 2 shots
- 39.0–40.4s 3 shots
- 42.2–44.1s 1 shot
- 46.2–48.7s 3 shots
- 50.4–53.8s 4 shots
- 55.0–57.1s 2 shots

### Acting and emotion

In a prompt, describe the visible expression and movement rather than words like “happy” or “sad”, and keep it smaller rather than bigger (strong emotion words tend to give mask faces and forced smiles); get the expression right in the first frame; for shots with lines, make the voice with its delivery first and let the picture act to it. For generated shots the Face and Movement below are already in the generation-unit prompts.

<details class="ref"><summary>all 52 shots</summary>

| Shot | Who | Emotion (strength) | Face | Movement / change | Delivery | How to get it |
|---|---|---|---|---|---|---|
| #1 | Kane Kallaway (host) | animated, conversati (medium) | eyes to camera, raised eyebrows, open-mouth emphasis | hand gestures, slight lean in | — | actor plays it |
| #2 | Kane Kallaway (host) | animated, conversati (medium) | eyes to camera, raised eyebrows, open-mouth emphasis | hand gestures, slight lean in | — | actor plays it |
| #3 | Kane Kallaway (host) | animated, conversati (medium) | eyes to camera, raised eyebrows, open-mouth emphasis | hand gestures, slight lean in | — | actor plays it |
| #4 | Kane Kallaway (host) | animated, conversati (medium) | eyes to camera, raised eyebrows, open-mouth emphasis | hand gestures, slight lean in | — | actor plays it |
| #5 | Kane Kallaway (host) | animated, conversati (medium) | eyes to camera, raised eyebrows, open-mouth emphasis | hand gestures, slight lean in | — | actor plays it |
| #6 | Kane Kallaway (host) | animated, conversati (medium) | eyes to camera, raised eyebrows, open-mouth emphasis | hand gestures, slight lean in | — | actor plays it |
| #7 | Kane Kallaway (host) | animated, conversati (medium) | eyes to camera, raised eyebrows, open-mouth emphasis | hand gestures, slight lean in | — | actor plays it |
| #8 | Kane Kallaway (host) | animated, conversati (medium) | eyes to camera, raised eyebrows, open-mouth emphasis | hand gestures, slight lean in | — | actor plays it |
| #9 | Kane Kallaway (host) | animated, conversati (medium) | eyes to camera, raised eyebrows, open-mouth emphasis | hand gestures, slight lean in | — | actor plays it |
| #10 | Kane Kallaway (host) | animated, conversati (medium) | eyes to camera, raised eyebrows, open-mouth emphasis | hand gestures, slight lean in | — | actor plays it |
| #11 | Kane Kallaway (host) | animated, conversati (medium) | eyes to camera, raised eyebrows, open-mouth emphasis | hand gestures, slight lean in | — | actor plays it |
| #12 | Kane Kallaway (host) | animated, conversati (medium) | eyes to camera, raised eyebrows, open-mouth emphasis | hand gestures, slight lean in | — | actor plays it |
| #13 | Kane Kallaway (host) | animated, conversati (medium) | eyes to camera, raised eyebrows, open-mouth emphasis | hand gestures, slight lean in | — | actor plays it |
| #14 | Kane Kallaway (host) | animated, conversati (medium) | eyes to camera, raised eyebrows, open-mouth emphasis | hand gestures, slight lean in | — | actor plays it |
| #15 | Kane Kallaway (host) | animated, conversati (medium) | eyes to camera, raised eyebrows, open-mouth emphasis | hand gestures, slight lean in | — | actor plays it |
| #16 | Kane Kallaway (host) | animated, conversati (medium) | eyes to camera, raised eyebrows, open-mouth emphasis | hand gestures, slight lean in | — | actor plays it |
| #17 | Kane Kallaway (host) | animated, conversati (medium) | eyes to camera, raised eyebrows, open-mouth emphasis | hand gestures, slight lean in | — | actor plays it |
| #18 | Kane Kallaway (host) | animated, conversati (medium) | eyes to camera, raised eyebrows, open-mouth emphasis | hand gestures, slight lean in | — | actor plays it |
| #19 | Kane Kallaway (host) | animated, conversati (medium) | eyes to camera, raised eyebrows, open-mouth emphasis | hand gestures, slight lean in | — | actor plays it |
| #20 | Kane Kallaway (host) | animated, conversati (medium) | eyes to camera, raised eyebrows, open-mouth emphasis | hand gestures, slight lean in | — | expression in the first frame |
| #21 | Kane Kallaway (host) | animated, conversati (medium) | eyes to camera, raised eyebrows, open-mouth emphasis | hand gestures, slight lean in | — | expression in the first frame |
| #22 | Kane Kallaway (host) | animated, conversati (medium) | eyes to camera, raised eyebrows, open-mouth emphasis | hand gestures, slight lean in | — | expression in the first frame |
| #23 | Kane Kallaway (host) | animated, conversati (medium) | eyes to camera, raised eyebrows, open-mouth emphasis | hand gestures, slight lean in | — | expression in the first frame |
| #24 | Kane Kallaway (host) | animated, conversati (medium) | eyes to camera, raised eyebrows, open-mouth emphasis | hand gestures, slight lean in | — | actor plays it |
| #25 | Kane Kallaway (host) | animated, conversati (medium) | eyes to camera, raised eyebrows, open-mouth emphasis | hand gestures, slight lean in | — | actor plays it |
| #26 | Kane Kallaway (host) | animated, conversati (medium) | eyes to camera, raised eyebrows, open-mouth emphasis | hand gestures, slight lean in | — | actor plays it |
| #27 | Kane Kallaway (host) | animated, conversati (medium) | eyes to camera, raised eyebrows, open-mouth emphasis | hand gestures, slight lean in | — | actor plays it |
| #28 | Kane Kallaway (host) | animated, conversati (medium) | eyes to camera, raised eyebrows, open-mouth emphasis | hand gestures, slight lean in | — | actor plays it |
| #29 | Kane Kallaway (host) | animated, conversati (medium) | eyes to camera, raised eyebrows, open-mouth emphasis | hand gestures, slight lean in | — | actor plays it |
| #30 | Kane Kallaway (host) | animated, conversati (medium) | eyes to camera, raised eyebrows, open-mouth emphasis | hand gestures, slight lean in | — | actor plays it |
| #31 | Kane Kallaway (host) | animated, conversati (medium) | eyes to camera, raised eyebrows, open-mouth emphasis | hand gestures, slight lean in | — | actor plays it |
| #32 | Kane Kallaway (host) | animated, conversati (medium) | eyes to camera, raised eyebrows, open-mouth emphasis | hand gestures, slight lean in | — | actor plays it |
| #33 | Kane Kallaway (host) | animated, conversati (medium) | eyes to camera, raised eyebrows, open-mouth emphasis | hand gestures, slight lean in | — | actor plays it |
| #34 | Kane Kallaway (host) | animated, conversati (medium) | eyes to camera, raised eyebrows, open-mouth emphasis | hand gestures, slight lean in | — | actor plays it |
| #35 | Kane Kallaway (host) | animated, conversati (medium) | eyes to camera, raised eyebrows, open-mouth emphasis | hand gestures, slight lean in | — | actor plays it |
| #36 | Kane Kallaway (host) | animated, conversati (medium) | eyes to camera, raised eyebrows, open-mouth emphasis | hand gestures, slight lean in | — | actor plays it |
| #37 | Kane Kallaway (host) | animated, conversati (medium) | eyes to camera, raised eyebrows, open-mouth emphasis | hand gestures, slight lean in | — | actor plays it |
| #38 | Kane Kallaway (host) | animated, conversati (medium) | eyes to camera, raised eyebrows, open-mouth emphasis | hand gestures, slight lean in | — | actor plays it |
| #39 | Kane Kallaway (host) | animated, conversati (medium) | eyes to camera, raised eyebrows, open-mouth emphasis | hand gestures, slight lean in | — | actor plays it |
| #40 | Kane Kallaway (host) | animated, conversati (medium) | eyes to camera, raised eyebrows, open-mouth emphasis | hand gestures, slight lean in | — | actor plays it |
| #41 | Kane Kallaway (host) | animated, conversati (medium) | eyes to camera, raised eyebrows, open-mouth emphasis | hand gestures, slight lean in | — | actor plays it |
| #42 | Kane Kallaway (host) | animated, conversati (medium) | eyes to camera, raised eyebrows, open-mouth emphasis | hand gestures, slight lean in | — | actor plays it |
| #43 | Kane Kallaway (host) | animated, conversati (medium) | eyes to camera, raised eyebrows, open-mouth emphasis | hand gestures, slight lean in | — | actor plays it |
| #44 | Kane Kallaway (host) | animated, conversati (medium) | eyes to camera, raised eyebrows, open-mouth emphasis | hand gestures, slight lean in | — | actor plays it |
| #45 | Kane Kallaway (host) | animated, conversati (medium) | eyes to camera, raised eyebrows, open-mouth emphasis | hand gestures, slight lean in | — | actor plays it |
| #46 | Kane Kallaway (host) | animated, conversati (medium) | eyes to camera, raised eyebrows, open-mouth emphasis | hand gestures, slight lean in | — | actor plays it |
| #47 | Kane Kallaway (host) | animated, conversati (medium) | eyes to camera, raised eyebrows, open-mouth emphasis | hand gestures, slight lean in | — | actor plays it |
| #48 | Kane Kallaway (host) | animated, conversati (medium) | eyes to camera, raised eyebrows, open-mouth emphasis | hand gestures, slight lean in | — | actor plays it |
| #49 | Kane Kallaway (host) | animated, conversati (medium) | eyes to camera, raised eyebrows, open-mouth emphasis | hand gestures, slight lean in | — | actor plays it |
| #50 | Kane Kallaway (host) | animated, conversati (medium) | eyes to camera, raised eyebrows, open-mouth emphasis | hand gestures, slight lean in | — | actor plays it |
| #51 | Kane Kallaway (host) | animated, conversati (medium) | eyes to camera, raised eyebrows, open-mouth emphasis | hand gestures, slight lean in | — | actor plays it |
| #52 | Kane Kallaway (host) | animated, conversati (medium) | eyes to camera, raised eyebrows, open-mouth emphasis | hand gestures, slight lean in | — | actor plays it |

</details>

- **actor plays it**: Filmed: hand the face, movement and delivery to the actor as direction, and rehearse the pauses and tone against the original once
- **expression in the first frame**: Get the expression right in the first frame; the prompt only describes the motion and the change

### Edit

- Cut in the order and lengths of the shot list
- Approach: fast cuts between full host and split b-roll roughly every sentence; yellow captions with orange outline and highlighted keywords
- Rhythm: 53.6 cuts per minute, 1.27s average live-action shot; 3 camera set-up(s) / location(s); 0 jump cut(s) and 0 punch-in(s) within the same set-up; inserts (screenshots / screen recordings / cards / stock) take 62%; transitions cut×44, jump cut×7

## Appendix

### Shot by shot

Each shot has two parts: what is visible on screen, and how the tools infer it was made (with the basis); remake prompts last. Folded by default.

<details class="ref"><summary>#1 00:00.000–00:01.501 · live action + code / editor overlays (subtitles, text labels); brings in real material (live footage)</summary>

![shot_001](shots/shot_001.jpg)

**Visible on screen** (check against the frames)
- Picture: Host full frame, speaking to camera
- Acting: animated, conversati (medium) · eyes to camera, raised eyebrows, open-mouth emphasis
- Camera / lighting: close-up; moving camera (gimbal / handheld pan); three-quarter key + fill (standard set-up); key light frame right, three-quarter front; lighting ratio about 1.6:1 (0.7 stops); soft light (wide lit-to-shadow ramp)
- Text track (subtitle/middle): Brazilian / soccer star / Neymar
- Text track (text/middle): RESMECT
- Text track (text/middle): just signed
- [AI assistant review] Full-frame real person on camera in a home-studio setup (black cap and hoodie, shelves and warm lights behind), natural micro-movement and hand gestures; not an AI avatar or generated clip

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: live action 72%, AI-generated video 11%, AI avatar (talking head) 6% (fused_agent)
- Material: the user's real material: live footage
- Basis (tool measurements, not necessarily visible to the eye):
  - Low-light shot: 56% of the frame is near-black but grainy (not a solid fill), flat blocks cover only 9% of the lit part, and there is a face: the flat blocks / small palette come from crushed shadows, not counted as rendered texture
  - Photographic texture: noise σ=0.08, 58 colours, 37% flat blocks
  - Platform transcode (YouTube) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: Source is live action: reshoot per the shooting plan (shot size / camera setup / lighting); run rea-video plan --mode ai to remake with AI instead; real material the user must supply: live footage (whole frame)

</details>

<details class="ref"><summary>#2 00:01.501–00:03.462 · film / TV footage + code / editor overlays (subtitles); brings in real material (clip from a film / series)</summary>

![shot_002](shots/shot_002.jpg)

**Visible on screen** (check against the frames)
- Picture: Neymar covering his face in PSG kit (news photo) above host
- Acting: animated, conversati (medium) · eyes to camera, raised eyebrows, open-mouth emphasis
- Framing / light: close-up; centred; key light frame left, three-quarter front; soft light (wide lit-to-shadow ramp); neutral tone
- Text track (subtitle/middle): the wildest / sports contract
- [AI assistant review] Top half is borrowed film, news or stock footage (recognizable movie scenes, press photos, production stills) stacked over the host on camera in the bottom half; no AI artifacts (stable faces, real texts and objects)

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: film / TV footage 49%, live action 23%, AI-generated video 12% (fused_agent)
- ⚠️ To confirm: film / TV footage rests on a single image reader (the tools cannot measure this class): film / TV footage is easily confused with AI dramas and self-shot footage, take another look
- Material: film / TV source (rights belong to the studio): clip from a film / series
- Basis (tool measurements, not necessarily visible to the eye):
  - Low-light shot: 29% of the frame is near-black but grainy (not a solid fill), flat blocks cover only 13% of the lit part, and there is a face: the flat blocks / small palette come from crushed shadows, not counted as rendered texture
  - Photographic texture: noise σ=0.16, 129 colours, 23% flat blocks
  - Platform transcode (YouTube) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: Film / TV footage: the picture is cut from an existing film, series or short drama; a remake has to find the same clip in the source and cut it (rights belong to the studio, commercial use needs a licence); without the source, shoot it yourself with the same shot size, camera setup and lighting, or approximate it with AI; real material the user must supply: clip from a film / series (whole frame)

</details>

<details class="ref"><summary>#3 00:03.462–00:04.463 · live action + code / editor overlays (text labels); brings in real material (live footage)</summary>

![shot_003](shots/shot_003.jpg)

**Visible on screen** (check against the frames)
- Picture: Host full frame
- Acting: animated, conversati (medium) · eyes to camera, raised eyebrows, open-mouth emphasis
- Camera / lighting: close-up; moving camera (gimbal / handheld pan); three-quarter key + fill (standard set-up); key light frame right, three-quarter front; lighting ratio about 1.9:1 (0.9 stops); soft light (wide lit-to-shadow ramp)
- Text track (text/middle): you'll ever see.
- [AI assistant review] Full-frame real person on camera in a home-studio setup (black cap and hoodie, shelves and warm lights behind), natural micro-movement and hand gestures; not an AI avatar or generated clip

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: live action 72%, AI-generated video 11%, AI avatar (talking head) 6% (fused_agent)
- Material: the user's real material: live footage
- Basis (tool measurements, not necessarily visible to the eye):
  - Low-light shot: 58% of the frame is near-black but grainy (not a solid fill), flat blocks cover only 8% of the lit part, and there is a face: the flat blocks / small palette come from crushed shadows, not counted as rendered texture
  - Photographic texture: noise σ=0.08, 60 colours, 39% flat blocks
  - Platform transcode (YouTube) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: Source is live action: reshoot per the shooting plan (shot size / camera setup / lighting); run rea-video plan --mode ai to remake with AI instead; real material the user must supply: live footage (whole frame)

</details>

<details class="ref"><summary>#4 00:04.463–00:05.464 · film / TV footage + code / editor overlays (text labels, subtitles); brings in real material (clip from a film / series)</summary>

![shot_004](shots/shot_004.jpg)

**Visible on screen** (check against the frames)
- Picture: Neymar in PSG kit, stadium, above host
- Acting: animated, conversati (medium) · eyes to camera, raised eyebrows, open-mouth emphasis
- Framing / light: medium close-up; centred; key light frame right, three-quarter front; soft light (wide lit-to-shadow ramp); neutral tone
- Text track (text/middle): 6
- Text track (text/middle): $300M
- Text track (subtitle/middle): $300M / to play in
- [AI assistant review] Top half is borrowed film, news or stock footage (recognizable movie scenes, press photos, production stills) stacked over the host on camera in the bottom half; no AI artifacts (stable faces, real texts and objects)

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: film / TV footage 50%, live action 23%, AI-generated video 12% (fused_agent)
- ⚠️ To confirm: film / TV footage rests on a single image reader (the tools cannot measure this class): film / TV footage is easily confused with AI dramas and self-shot footage, take another look
- Material: film / TV source (rights belong to the studio): clip from a film / series
- Basis (tool measurements, not necessarily visible to the eye):
  - Low-light shot: 26% of the frame is near-black but grainy (not a solid fill), flat blocks cover only 4% of the lit part, and there is a face: the flat blocks / small palette come from crushed shadows, not counted as rendered texture
  - Photographic texture: noise σ=0.28, 295 colours, 14% flat blocks
  - Platform transcode (YouTube) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content
  - 100% of sampled frames show a frontal face on a fixed camera, voice on the audio track

- Remake: Film / TV footage: the picture is cut from an existing film, series or short drama; a remake has to find the same clip in the source and cut it (rights belong to the studio, commercial use needs a licence); without the source, shoot it yourself with the same shot size, camera setup and lighting, or approximate it with AI; real material the user must supply: clip from a film / series (whole frame)

</details>

<details class="ref"><summary>#5 00:05.464–00:06.381 · film / TV footage + code / editor overlays (text labels, subtitles, title, static graphics); brings in real material (clip from a film / series)</summary>

![shot_005](shots/shot_005.jpg)

**Visible on screen** (check against the frames)
- Picture: Neymar holding Al Hilal jersey beside Saudi official above host
- Acting: animated, conversati (medium) · eyes to camera, raised eyebrows, open-mouth emphasis
- Framing / light: medium close-up; centred; camera push-in; key light frontal (from the camera side; both sides of the subject about equally bright); soft light (almost no lit / shadow edge); cool tone
- Text track (text/middle): SAVVY
- Text track (subtitle/middle): Saudi Arabia. / Saudi'Arabia.
- Text track (title/top): ALHILAL
- Text track (title/top): Jahez
- [AI assistant review] Top half is borrowed film, news or stock footage (recognizable movie scenes, press photos, production stills) stacked over the host on camera in the bottom half; no AI artifacts (stable faces, real texts and objects)

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: film / TV footage 50%, live action 24%, AI-generated video 12% (fused_agent)
- ⚠️ To confirm: film / TV footage rests on a single image reader (the tools cannot measure this class): film / TV footage is easily confused with AI dramas and self-shot footage, take another look
- Material: film / TV source (rights belong to the studio): clip from a film / series
- Basis (tool measurements, not necessarily visible to the eye):
  - Low-light shot: 31% of the frame is near-black but grainy (not a solid fill), flat blocks cover only 3% of the lit part, and there is a face: the flat blocks / small palette come from crushed shadows, not counted as rendered texture
  - Photographic texture: noise σ=0.78, 363 colours, 16% flat blocks
  - Platform transcode (YouTube) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: Film / TV footage: the picture is cut from an existing film, series or short drama; a remake has to find the same clip in the source and cut it (rights belong to the studio, commercial use needs a licence); without the source, shoot it yourself with the same shot size, camera setup and lighting, or approximate it with AI; real material the user must supply: clip from a film / series (whole frame)

</details>

<details class="ref"><summary>#6 00:06.381–00:07.132 · live action + code / editor overlays (text labels); brings in real material (live footage)</summary>

![shot_006](shots/shot_006.jpg)

**Visible on screen** (check against the frames)
- Picture: Host full frame
- Acting: animated, conversati (medium) · eyes to camera, raised eyebrows, open-mouth emphasis
- Camera / lighting: close-up; moving camera (gimbal / handheld pan); three-quarter key + fill (standard set-up); key light frame right, three-quarter front; lighting ratio about 1.5:1 (0.6 stops); soft light (wide lit-to-shadow ramp)
- Text track (text/middle): But the salary
- Text track (text/middle): is a joke
- Text track (title/top): US / spor
- [AI assistant review] Full-frame real person on camera in a home-studio setup (black cap and hoodie, shelves and warm lights behind), natural micro-movement and hand gestures; not an AI avatar or generated clip

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: live action 72%, AI-generated video 11%, AI avatar (talking head) 6% (fused_agent)
- Material: the user's real material: live footage
- Basis (tool measurements, not necessarily visible to the eye):
  - Low-light shot: 63% of the frame is near-black but grainy (not a solid fill), flat blocks cover only 10% of the lit part, and there is a face: the flat blocks / small palette come from crushed shadows, not counted as rendered texture
  - Photographic texture: noise σ=0.06, 51 colours, 41% flat blocks
  - Platform transcode (YouTube) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: Source is live action: reshoot per the shooting plan (shot size / camera setup / lighting); run rea-video plan --mode ai to remake with AI instead; real material the user must supply: live footage (whole frame)

</details>

<details class="ref"><summary>#7 00:07.132–00:07.674 · film / TV footage + code / editor overlays (text labels, subtitles, static graphics); brings in real material (clip from a film / series)</summary>

![shot_007](shots/shot_007.jpg)

**Visible on screen** (check against the frames)
- Picture: Mansion with pool and Neymar badge above host
- Acting: animated, conversati (medium) · eyes to camera, raised eyebrows, open-mouth emphasis
- Framing / light: medium close-up; centred; camera push-in; key light frame right (side light); medium-soft; neutral tone
- Text track (text/middle): NEYMAR JR
- Text track (text/middle): 10
- Text track (subtitle/middle): cocedoo / is a joke
- [AI assistant review] Top half is borrowed film, news or stock footage (recognizable movie scenes, press photos, production stills) stacked over the host on camera in the bottom half; no AI artifacts (stable faces, real texts and objects)

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: film / TV footage 48%, live action 22%, AI-generated video 11% (fused_agent)
- ⚠️ To confirm: film / TV footage rests on a single image reader (the tools cannot measure this class): film / TV footage is easily confused with AI dramas and self-shot footage, take another look
- Material: film / TV source (rights belong to the studio): clip from a film / series
- Basis (tool measurements, not necessarily visible to the eye):
  - Low-light shot: 28% of the frame is near-black but grainy (not a solid fill), flat blocks cover only 8% of the lit part, and there is a face: the flat blocks / small palette come from crushed shadows, not counted as rendered texture
  - Photographic texture: noise σ=0.22, 302 colours, 19% flat blocks
  - Platform transcode (YouTube) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: Film / TV footage: the picture is cut from an existing film, series or short drama; a remake has to find the same clip in the source and cut it (rights belong to the studio, commercial use needs a licence); without the source, shoot it yourself with the same shot size, camera setup and lighting, or approximate it with AI; real material the user must supply: clip from a film / series (whole frame)

</details>

<details class="ref"><summary>#8 00:07.674–00:08.216 · film / TV footage + code / editor overlays (subtitles, text labels, static graphics); brings in real material (clip from a film / series)</summary>

![shot_008](shots/shot_008.jpg)

**Visible on screen** (check against the frames)
- Picture: Neymar PSG number-10 shirt and gold coins above host
- Acting: animated, conversati (medium) · eyes to camera, raised eyebrows, open-mouth emphasis
- Framing / light: medium close-up; centred; camera push-in; key light frame right (side light); medium-soft; neutral tone
- Text track (subtitle/middle): H145 / AIRBUS / PP
- Text track (text/middle): compared to
- [AI assistant review] Top half is borrowed film, news or stock footage (recognizable movie scenes, press photos, production stills) stacked over the host on camera in the bottom half; no AI artifacts (stable faces, real texts and objects)

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: film / TV footage 50%, live action 23%, AI-generated video 12% (fused_agent)
- ⚠️ To confirm: film / TV footage rests on a single image reader (the tools cannot measure this class): film / TV footage is easily confused with AI dramas and self-shot footage, take another look
- Material: film / TV source (rights belong to the studio): clip from a film / series
- Basis (tool measurements, not necessarily visible to the eye):
  - Low-light shot: 32% of the frame is near-black but grainy (not a solid fill), flat blocks cover only 4% of the lit part, and there is a face: the flat blocks / small palette come from crushed shadows, not counted as rendered texture
  - Photographic texture: noise σ=0.55, 502 colours, 16% flat blocks
  - Platform transcode (YouTube) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: Film / TV footage: the picture is cut from an existing film, series or short drama; a remake has to find the same clip in the source and cut it (rights belong to the studio, commercial use needs a licence); without the source, shoot it yourself with the same shot size, camera setup and lighting, or approximate it with AI; real material the user must supply: clip from a film / series (whole frame)

</details>

<details class="ref"><summary>#9 00:08.216–00:08.842 · film / TV footage + code / editor overlays (subtitles, text labels, static graphics); brings in real material (clip from a film / series)</summary>

![shot_009](shots/shot_009.jpg)

**Visible on screen** (check against the frames)
- Picture: Neymar with sports cars above host
- Acting: animated, conversati (medium) · eyes to camera, raised eyebrows, open-mouth emphasis
- Framing / light: medium close-up; centred; camera push-in; key light frame right, three-quarter front; soft light (wide lit-to-shadow ramp); neutral tone
- Text track (subtitle/middle): AIRBUS / H145 / PP
- Text track (text/middle): all the perks
- [AI assistant review] Top half is borrowed film, news or stock footage (recognizable movie scenes, press photos, production stills) stacked over the host on camera in the bottom half; no AI artifacts (stable faces, real texts and objects)

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: film / TV footage 50%, live action 23%, AI-generated video 12% (fused_agent)
- ⚠️ To confirm: film / TV footage rests on a single image reader (the tools cannot measure this class): film / TV footage is easily confused with AI dramas and self-shot footage, take another look
- Material: film / TV source (rights belong to the studio): clip from a film / series
- Basis (tool measurements, not necessarily visible to the eye):
  - Low-light shot: 31% of the frame is near-black but grainy (not a solid fill), flat blocks cover only 3% of the lit part, and there is a face: the flat blocks / small palette come from crushed shadows, not counted as rendered texture
  - Photographic texture: noise σ=0.32, 261 colours, 16% flat blocks
  - Platform transcode (YouTube) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: Film / TV footage: the picture is cut from an existing film, series or short drama; a remake has to find the same clip in the source and cut it (rights belong to the studio, commercial use needs a licence); without the source, shoot it yourself with the same shot size, camera setup and lighting, or approximate it with AI; real material the user must supply: clip from a film / series (whole frame)

</details>

<details class="ref"><summary>#10 00:08.842–00:09.760 · film / TV footage + code / editor overlays (subtitles, text labels); brings in real material (clip from a film / series)</summary>

![shot_010](shots/shot_010.jpg)

**Visible on screen** (check against the frames)
- Picture: Neymar PSG stadium shot above host
- Acting: animated, conversati (medium) · eyes to camera, raised eyebrows, open-mouth emphasis
- Framing / light: medium close-up; centred; key light frame right, three-quarter front; soft light (wide lit-to-shadow ramp); neutral tone
- Text track (subtitle/middle): Pro / Fly / Emirates / 0
- Text track (text/middle): he's gonna get.
- [AI assistant review] Top half is borrowed film, news or stock footage (recognizable movie scenes, press photos, production stills) stacked over the host on camera in the bottom half; no AI artifacts (stable faces, real texts and objects)

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: film / TV footage 50%, live action 23%, AI-generated video 12% (fused_agent)
- ⚠️ To confirm: film / TV footage rests on a single image reader (the tools cannot measure this class): film / TV footage is easily confused with AI dramas and self-shot footage, take another look
- Material: film / TV source (rights belong to the studio): clip from a film / series
- Basis (tool measurements, not necessarily visible to the eye):
  - Low-light shot: 43% of the frame is near-black but grainy (not a solid fill), flat blocks cover only 8% of the lit part, and there is a face: the flat blocks / small palette come from crushed shadows, not counted as rendered texture
  - Photographic texture: noise σ=0.23, 226 colours, 19% flat blocks
  - Platform transcode (YouTube) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: Film / TV footage: the picture is cut from an existing film, series or short drama; a remake has to find the same clip in the source and cut it (rights belong to the studio, commercial use needs a licence); without the source, shoot it yourself with the same shot size, camera setup and lighting, or approximate it with AI; real material the user must supply: clip from a film / series (whole frame)

</details>

<details class="ref"><summary>#11 00:09.760–00:10.886 · live action + code / editor overlays (text labels); brings in real material (live footage)</summary>

![shot_011](shots/shot_011.jpg)

**Visible on screen** (check against the frames)
- Picture: Host full frame, leaning in
- Acting: animated, conversati (medium) · eyes to camera, raised eyebrows, open-mouth emphasis
- Camera / lighting: close-up; moving camera (gimbal / handheld pan); three-quarter key + fill (standard set-up); key light frame right, three-quarter front; lighting ratio about 1.8:1 (0.9 stops); soft light (wide lit-to-shadow ramp)
- Text track (text/middle): crazy this is.
- [AI assistant review] Full-frame real person on camera in a home-studio setup (black cap and hoodie, shelves and warm lights behind), natural micro-movement and hand gestures; not an AI avatar or generated clip

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: live action 72%, AI-generated video 11%, AI avatar (talking head) 6% (fused_agent)
- Material: the user's real material: live footage
- Basis (tool measurements, not necessarily visible to the eye):
  - Low-light shot: 59% of the frame is near-black but grainy (not a solid fill), flat blocks cover only 9% of the lit part, and there is a face: the flat blocks / small palette come from crushed shadows, not counted as rendered texture
  - Photographic texture: noise σ=0.07, 57 colours, 40% flat blocks
  - Platform transcode (YouTube) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: Source is live action: reshoot per the shooting plan (shot size / camera setup / lighting); run rea-video plan --mode ai to remake with AI instead; real material the user must supply: live footage (whole frame)

</details>

<details class="ref"><summary>#12 00:10.886–00:12.554 · film / TV footage + code / editor overlays (text labels, subtitles); brings in real material (clip from a film / series)</summary>

![shot_012](shots/shot_012.jpg)

**Visible on screen** (check against the frames)
- Picture: Neymar PSG goal celebration above host
- Acting: animated, conversati (medium) · eyes to camera, raised eyebrows, open-mouth emphasis
- Framing / light: medium close-up; centred; camera pan / track; key light frame right, three-quarter front; soft light (wide lit-to-shadow ramp); neutral tone
- Text track (text/bottom): 1. $300M salary
- Text track (subtitle/middle): Neymar gets paid / an extra
- Text track (text/middle): NE
- Text track (text/middle): $540,000
- [AI assistant review] Top half is borrowed film, news or stock footage (recognizable movie scenes, press photos, production stills) stacked over the host on camera in the bottom half; no AI artifacts (stable faces, real texts and objects)

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: film / TV footage 50%, live action 23%, AI-generated video 12% (fused_agent)
- ⚠️ To confirm: film / TV footage rests on a single image reader (the tools cannot measure this class): film / TV footage is easily confused with AI dramas and self-shot footage, take another look
- Material: film / TV source (rights belong to the studio): clip from a film / series
- Basis (tool measurements, not necessarily visible to the eye):
  - Low-light shot: 24% of the frame is near-black but grainy (not a solid fill), flat blocks cover only 6% of the lit part, and there is a face: the flat blocks / small palette come from crushed shadows, not counted as rendered texture
  - Photographic texture: noise σ=0.26, 246 colours, 15% flat blocks
  - Platform transcode (YouTube) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: Film / TV footage: the picture is cut from an existing film, series or short drama; a remake has to find the same clip in the source and cut it (rights belong to the studio, commercial use needs a licence); without the source, shoot it yourself with the same shot size, camera setup and lighting, or approximate it with AI; real material the user must supply: clip from a film / series (whole frame)

</details>

<details class="ref"><summary>#13 00:12.554–00:14.514 · live action + code / editor overlays (subtitles, text labels); brings in real material (live footage)</summary>

![shot_013](shots/shot_013.jpg)

**Visible on screen** (check against the frames)
- Picture: Host full frame
- Acting: animated, conversati (medium) · eyes to camera, raised eyebrows, open-mouth emphasis
- Camera / lighting: close-up; moving camera (gimbal / handheld pan); three-quarter key + fill (standard set-up); key light frame right, three-quarter front; lighting ratio about 1.6:1 (0.7 stops); soft light (wide lit-to-shadow ramp)
- Text track (subtitle/bottom): 1. $300M salary / 40K/Saudi-related social post
- Text track (text/middle): $540,000
- Text track (subtitle/middle): RadBull / every time
- [AI assistant review] Full-frame real person on camera in a home-studio setup (black cap and hoodie, shelves and warm lights behind), natural micro-movement and hand gestures; not an AI avatar or generated clip

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: live action 72%, AI-generated video 11%, AI avatar (talking head) 6% (fused_agent)
- Material: the user's real material: live footage
- Basis (tool measurements, not necessarily visible to the eye):
  - Low-light shot: 58% of the frame is near-black but grainy (not a solid fill), flat blocks cover only 9% of the lit part, and there is a face: the flat blocks / small palette come from crushed shadows, not counted as rendered texture
  - Photographic texture: noise σ=0.07, 55 colours, 39% flat blocks
  - Platform transcode (YouTube) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: Source is live action: reshoot per the shooting plan (shot size / camera setup / lighting); run rea-video plan --mode ai to remake with AI instead; real material the user must supply: live footage (whole frame)

</details>

<details class="ref"><summary>#14 00:14.514–00:16.475 · film / TV footage + code / editor overlays (subtitles, title); brings in real material (clip from a film / series)</summary>

![shot_014](shots/shot_014.jpg)

**Visible on screen** (check against the frames)
- Picture: Neymar on phone above host, counter list starts bottom ($300M salary, $540K per post)
- Acting: animated, conversati (medium) · eyes to camera, raised eyebrows, open-mouth emphasis
- Framing / light: medium close-up; centred; key light frame left, three-quarter front; soft light (wide lit-to-shadow ramp); neutral tone
- Text track (subtitle/bottom): 1. $300M salary / 2. $540K/Saudi-related social post
- Text track (subtitle/middle): RedBull / NEYMARE
- Text track (subtitle/middle): he posts / something / positive
- Text track (title/top): 1N
- [AI assistant review] Top half is borrowed film, news or stock footage (recognizable movie scenes, press photos, production stills) stacked over the host on camera in the bottom half; no AI artifacts (stable faces, real texts and objects)

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: film / TV footage 49%, live action 23%, AI-generated video 12% (fused_agent)
- ⚠️ To confirm: film / TV footage rests on a single image reader (the tools cannot measure this class): film / TV footage is easily confused with AI dramas and self-shot footage, take another look
- Material: film / TV source (rights belong to the studio): clip from a film / series
- Basis (tool measurements, not necessarily visible to the eye):
  - Low-light shot: 30% of the frame is near-black but grainy (not a solid fill), flat blocks cover only 6% of the lit part, and there is a face: the flat blocks / small palette come from crushed shadows, not counted as rendered texture
  - Photographic texture: noise σ=0.27, 184 colours, 15% flat blocks
  - Platform transcode (YouTube) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content
  - 100% of sampled frames show a frontal face on a fixed camera, voice on the audio track

- Remake: Film / TV footage: the picture is cut from an existing film, series or short drama; a remake has to find the same clip in the source and cut it (rights belong to the studio, commercial use needs a licence); without the source, shoot it yourself with the same shot size, camera setup and lighting, or approximate it with AI; real material the user must supply: clip from a film / series (whole frame)

</details>

<details class="ref"><summary>#15 00:16.475–00:17.517 · live action + code / editor overlays (text labels, title); brings in real material (live footage)</summary>

![shot_015](shots/shot_015.jpg)

**Visible on screen** (check against the frames)
- Picture: Host full frame, counter list bottom
- Acting: animated, conversati (medium) · eyes to camera, raised eyebrows, open-mouth emphasis
- Camera / lighting: close-up; moving camera (gimbal / handheld pan); three-quarter key + fill (standard set-up); key light frame right, three-quarter front; lighting ratio about 2.0:1 (1.0 stops); soft light (wide lit-to-shadow ramp)
- Text track (text/middle): about the Saudis
- Text track (text/middle): on his socials.
- Text track (title/top): ALHILAL
- [AI assistant review] Full-frame real person on camera in a home-studio setup (black cap and hoodie, shelves and warm lights behind), natural micro-movement and hand gestures; not an AI avatar or generated clip

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: live action 72%, AI-generated video 11%, AI avatar (talking head) 6% (fused_agent)
- Material: the user's real material: live footage
- Basis (tool measurements, not necessarily visible to the eye):
  - Low-light shot: 59% of the frame is near-black but grainy (not a solid fill), flat blocks cover only 9% of the lit part, and there is a face: the flat blocks / small palette come from crushed shadows, not counted as rendered texture
  - Photographic texture: noise σ=0.07, 58 colours, 40% flat blocks
  - Platform transcode (YouTube) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: Source is live action: reshoot per the shooting plan (shot size / camera setup / lighting); run rea-video plan --mode ai to remake with AI instead; real material the user must supply: live footage (whole frame)

</details>

<details class="ref"><summary>#16 00:17.517–00:18.435 · film / TV footage + code / editor overlays (text labels, title, static graphics); brings in real material (clip from a film / series)</summary>

![shot_016](shots/shot_016.jpg)

**Visible on screen** (check against the frames)
- Picture: Neymar shaking hands with Saudi prince above host
- Acting: animated, conversati (medium) · eyes to camera, raised eyebrows, open-mouth emphasis
- Framing / light: medium close-up; centred; camera push-in; key light frame right, three-quarter front; soft light (wide lit-to-shadow ramp); neutral tone
- Text track (text/middle): on his socials.
- Text track (title/top): ALHILALS
- [AI assistant review] Top half is borrowed film, news or stock footage (recognizable movie scenes, press photos, production stills) stacked over the host on camera in the bottom half; no AI artifacts (stable faces, real texts and objects)

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: film / TV footage 49%, live action 23%, AI-generated video 12% (fused_agent)
- ⚠️ To confirm: film / TV footage rests on a single image reader (the tools cannot measure this class): film / TV footage is easily confused with AI dramas and self-shot footage, take another look
- Material: film / TV source (rights belong to the studio): clip from a film / series
- Basis (tool measurements, not necessarily visible to the eye):
  - Low-light shot: 30% of the frame is near-black but grainy (not a solid fill), flat blocks cover only 14% of the lit part, and there is a face: the flat blocks / small palette come from crushed shadows, not counted as rendered texture
  - Photographic texture: noise σ=0.21, 289 colours, 24% flat blocks
  - Platform transcode (YouTube) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: Film / TV footage: the picture is cut from an existing film, series or short drama; a remake has to find the same clip in the source and cut it (rights belong to the studio, commercial use needs a licence); without the source, shoot it yourself with the same shot size, camera setup and lighting, or approximate it with AI; real material the user must supply: clip from a film / series (whole frame)

</details>

<details class="ref"><summary>#17 00:18.435–00:19.227 · live action + code / editor overlays (text labels, title); brings in real material (live footage)</summary>

![shot_017](shots/shot_017.jpg)

**Visible on screen** (check against the frames)
- Picture: Host full frame
- Acting: animated, conversati (medium) · eyes to camera, raised eyebrows, open-mouth emphasis
- Camera / lighting: close-up; moving camera (gimbal / handheld pan); soft frontal light (flat light); key light frontal (from the camera side; both sides of the subject about equally bright); lighting ratio about 1.1:1 (0.1 stops); soft light (almost no lit / shadow edge)
- Text track (text/middle): no cap to
- Text track (text/middle): how many times
- Text track (title/top): toSTV
- [AI assistant review] Full-frame real person on camera in a home-studio setup (black cap and hoodie, shelves and warm lights behind), natural micro-movement and hand gestures; not an AI avatar or generated clip

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: live action 72%, AI-generated video 11%, AI avatar (talking head) 6% (fused_agent)
- Material: the user's real material: live footage
- Basis (tool measurements, not necessarily visible to the eye):
  - Low-light shot: 61% of the frame is near-black but grainy (not a solid fill), flat blocks cover only 10% of the lit part, and there is a face: the flat blocks / small palette come from crushed shadows, not counted as rendered texture
  - Photographic texture: noise σ=0.06, 48 colours, 41% flat blocks
  - Platform transcode (YouTube) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: Source is live action: reshoot per the shooting plan (shot size / camera setup / lighting); run rea-video plan --mode ai to remake with AI instead; real material the user must supply: live footage (whole frame)

</details>

<details class="ref"><summary>#18 00:19.227–00:20.395 · film / TV footage + code / editor overlays (text labels, title, static graphics); brings in real material (clip from a film / series)</summary>

![shot_018](shots/shot_018.jpg)

**Visible on screen** (check against the frames)
- Picture: Young Neymar selfie holding cash above host
- Acting: animated, conversati (medium) · eyes to camera, raised eyebrows, open-mouth emphasis
- Framing / light: medium close-up; right of centre; key light frontal (from the camera side; both sides of the subject about equally bright); soft light (almost no lit / shadow edge); neutral tone
- Text track (text/middle): he can post.
- Text track (title/top): toSTV
- [AI assistant review] Top half is borrowed film, news or stock footage (recognizable movie scenes, press photos, production stills) stacked over the host on camera in the bottom half; no AI artifacts (stable faces, real texts and objects)

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: film / TV footage 50%, live action 23%, AI-generated video 12% (fused_agent)
- ⚠️ To confirm: film / TV footage rests on a single image reader (the tools cannot measure this class): film / TV footage is easily confused with AI dramas and self-shot footage, take another look
- Material: film / TV source (rights belong to the studio): clip from a film / series
- Basis (tool measurements, not necessarily visible to the eye):
  - Low-light shot: 36% of the frame is near-black but grainy (not a solid fill), flat blocks cover only 4% of the lit part, and there is a face: the flat blocks / small palette come from crushed shadows, not counted as rendered texture
  - Photographic texture: noise σ=0.24, 171 colours, 17% flat blocks
  - Platform transcode (YouTube) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: Film / TV footage: the picture is cut from an existing film, series or short drama; a remake has to find the same clip in the source and cut it (rights belong to the studio, commercial use needs a licence); without the source, shoot it yourself with the same shot size, camera setup and lighting, or approximate it with AI; real material the user must supply: clip from a film / series (whole frame)

</details>

<details class="ref"><summary>#19 00:20.395–00:21.605 · live action + code / editor overlays (subtitles, text labels, title); brings in real material (live footage)</summary>

![shot_019](shots/shot_019.jpg)

**Visible on screen** (check against the frames)
- Picture: Host full frame
- Acting: animated, conversati (medium) · eyes to camera, raised eyebrows, open-mouth emphasis
- Camera / lighting: close-up; moving camera (gimbal / handheld pan); three-quarter key + fill (standard set-up); key light frame right, three-quarter front; lighting ratio about 1.4:1 (0.5 stops); hard light (sharp shadow edge)
- Text track (subtitle/middle): Now Neymar's / the 18th
- Text track (subtitle/middle): 12 / @kendalljenner / Kendall Jenner / 293
- Text track (subtitle/middle): 15 / @taylorswift / Taylor Swift / 270
- Text track (subtitle/middle): 18 / @nickiminaj / Nicki Minaj / 225
- [AI assistant review] Full-frame real person on camera in a home-studio setup (black cap and hoodie, shelves and warm lights behind), natural micro-movement and hand gestures; not an AI avatar or generated clip

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: live action 74%, AI-generated video 11%, AI avatar (talking head) 7% (fused_agent)
- Material: the user's real material: live footage
- Basis (tool measurements, not necessarily visible to the eye):
  - Low-light shot: 57% of the frame is near-black but grainy (not a solid fill), flat blocks cover only 9% of the lit part, and there is a face: the flat blocks / small palette come from crushed shadows, not counted as rendered texture
  - OCR reads 7 lines of small text: the frame holds a UI / document screenshot
  - Photographic texture: noise σ=0.08, 58 colours, 39% flat blocks
  - Platform transcode (YouTube) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: Source is live action: reshoot per the shooting plan (shot size / camera setup / lighting); run rea-video plan --mode ai to remake with AI instead; real material the user must supply: live footage (whole frame)

</details>

<details class="ref"><summary>#20 00:21.605–00:24.191 · screen recording / screenshot; brings in real material (UI screenshot, screen recording)</summary>

![shot_020](shots/shot_020.jpg)

**Visible on screen** (check against the frames)
- Picture: Instagram most-followed ranking table above host
- Acting: animated, conversati (medium) · eyes to camera, raised eyebrows, open-mouth emphasis
- Text track (text in the picture/middle): 16 / @virat.kohli / Virat Kohli / 256
- Text track (text in the picture/middle): 18 / Nicki Minaj / 225 /  Musician
- Text track (text in the picture/middle): 20 / @mileycyrus / Musician and actress / 21
- Text track (text in the picture/middle): 23 / @zendaya / Zendaya / 184
- [AI assistant review] Screenshot or web page (ranking table, profile page, infographic) over the host bottom half

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: screen recording / screenshot 65%, film / TV footage 12%, code / template render 8% (fused_agent)
- Material: the user's real material: UI screenshot, screen recording
  - screen recording: a light UI panel holding 80 text items (80 of them small type)
- Basis (tool measurements, not necessarily visible to the eye):
  - Low-light shot: 27% of the frame is near-black but grainy (not a solid fill), flat blocks cover only 18% of the lit part, and there is a face: the flat blocks / small palette come from crushed shadows, not counted as rendered texture
  - OCR reads 9 lines of small text: the frame holds a UI / document screenshot
  - Platform transcode (YouTube) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: Screen recording / screenshot: rebuild from a real screen recording or web screenshot; real material the user must supply: UI screenshot (whole frame), screen recording (part of the frame x0% y0% w100% h67%)

</details>

<details class="ref"><summary>#21 00:24.191–00:24.816 · AI-generated video + code / editor overlays (subtitles, text labels)</summary>

![shot_021](shots/shot_021.jpg)

**Visible on screen** (check against the frames)
- Picture: Collage of Neymar photos above host
- Acting: animated, conversati (medium) · eyes to camera, raised eyebrows, open-mouth emphasis
- Framing / light: medium close-up; centred; camera push-in; key light frame right, three-quarter front; soft light (wide lit-to-shadow ramp); neutral tone
- Text track (subtitle/middle): SUBS / NEOS / 4.2M / 14.5K
- Text track (text/middle): He has 212*
- Text track (title/top): SERGIO Ri
- [AI assistant review] Screenshot or web page (ranking table, profile page, infographic) over the host bottom half

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: AI-generated video 45%, live action 37%, AI avatar (talking head) 6% (fused_agent)
- ⚠️ To confirm: Live action / stop motion or AI, to confirm: no AIGC label; 24fps-source marks appear in AI video, stop motion and cinema-camera footage alike
- ⚠️ Disputed: Tools say AI-generated video, the image review says screen recording / screenshot; on the AI / live-action axis the fusion follows the tools (eval-calibrated): check the frames to see whether the review's evidence is really visible
- Material: AI-generated
- Basis (tool measurements, not necessarily visible to the eye):
  - Low-light shot: 27% of the frame is near-black but grainy (not a solid fill), flat blocks cover only 3% of the lit part, and there is a face: the flat blocks / small palette come from crushed shadows, not counted as rendered texture
  - Photographic texture: noise σ=0.39, 296 colours, 13% flat blocks
  - Platform transcode (YouTube) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: Source is AI-generated: remake it with a video model; which shots share a call and what it is fed (the source clip, keyframes or first / last frames) depend on the chosen model, see the generation units in the remake plan

</details>

<details class="ref"><summary>#22 00:24.816–00:25.442 · AI-generated video + code / editor overlays (text labels, static graphics)</summary>

![shot_022](shots/shot_022.jpg)

**Visible on screen** (check against the frames)
- Picture: Collage above host
- Acting: animated, conversati (medium) · eyes to camera, raised eyebrows, open-mouth emphasis
- Framing / light: medium close-up; centred; camera push-in; key light frame right, three-quarter front; hard light (sharp shadow edge); neutral tone
- Text track (text/middle): million
- [AI assistant review] Screenshot or web page (ranking table, profile page, infographic) over the host bottom half

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: AI-generated video 43%, live action 36%, 3D render 7% (fused_agent)
- ⚠️ To confirm: Live action / stop motion or AI, to confirm: no AIGC label; 24fps-source marks appear in AI video, stop motion and cinema-camera footage alike
- ⚠️ Disputed: Tools say AI-generated video, the image review says screen recording / screenshot; on the AI / live-action axis the fusion follows the tools (eval-calibrated): check the frames to see whether the review's evidence is really visible
- Material: AI-generated
- Basis (tool measurements, not necessarily visible to the eye):
  - Low-light shot: 27% of the frame is near-black but grainy (not a solid fill), flat blocks cover only 3% of the lit part, and there is a face: the flat blocks / small palette come from crushed shadows, not counted as rendered texture
  - Photographic texture: noise σ=0.39, 403 colours, 16% flat blocks
  - Platform transcode (YouTube) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: Source is AI-generated: remake it with a video model; which shots share a call and what it is fed (the source clip, keyframes or first / last frames) depend on the chosen model, see the generation units in the remake plan

</details>

<details class="ref"><summary>#23 00:25.442–00:26.318 · 3D render + code / editor overlays (subtitles, text labels, title, static graphics); brings in real material (screen recording)</summary>

![shot_023](shots/shot_023.jpg)

**Visible on screen** (check against the frames)
- Picture: Neymar Instagram profile screenshot above host
- Acting: animated, conversati (medium) · eyes to camera, raised eyebrows, open-mouth emphasis
- Framing / light: medium close-up; centred; camera push-in; key light frame right, three-quarter front; soft light (wide lit-to-shadow ramp); neutral tone
- Text on objects in the scene (not subtitles): Isaias 54:17 A, @ linktr.ee/neymarjr, Followed by brentlflores, max_siegelman, kostasg95 + 4 more, neymarjr, Follow, Message
- Text track (subtitle/middle): Isaias 54:17 A / @ linktr.ee/neymarjr / Followed by brentlflores, max_siegelman, / Athlete
- Text track (subtitle/middle): INJr / followers.
- Text track (text/middle): Followed by brentlflores, max_siegelman,
- Text track (title/top): neymarjr / Follow / Message / +0
- [AI assistant review] Screenshot or web page (ranking table, profile page, infographic) over the host bottom half

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: 3D render 49%, AI-generated video 17%, live action 14% (fused_agent)
- Material: mixed (includes real material): screen recording
  - screen recording: a light UI panel holding 13 text items (13 of them small type)
- Basis (tool measurements, not necessarily visible to the eye):
  - Rendered texture: 53% flat colour blocks, 95% of pixels use only 96 colours, 33% axis-aligned edges
  - Platform transcode (YouTube) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: 3D render: a video model gives an approximation (see the generation units); for precise multiple angles, model in 3D and render in Blender; real material the user must supply: screen recording (part of the frame x0% y4% w100% h44%)

</details>

<details class="ref"><summary>#24 00:26.318–00:27.360 · live action + code / editor overlays (subtitles); brings in real material (live footage)</summary>

![shot_024](shots/shot_024.jpg)

**Visible on screen** (check against the frames)
- Picture: Host full frame, big gesture
- Acting: animated, conversati (medium) · eyes to camera, raised eyebrows, open-mouth emphasis
- Camera / lighting: close-up; moving camera (gimbal / handheld pan); three-quarter key + fill (standard set-up); key light frame right, three-quarter front; lighting ratio about 1.4:1 (0.5 stops); soft light (wide lit-to-shadow ramp)
- Text track (subtitle/middle): But here's what's crazy.. / But here's what's crazy...
- [AI assistant review] Full-frame real person on camera in a home-studio setup (black cap and hoodie, shelves and warm lights behind), natural micro-movement and hand gestures; not an AI avatar or generated clip

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: live action 72%, AI-generated video 11%, AI avatar (talking head) 6% (fused_agent)
- Material: the user's real material: live footage
- Basis (tool measurements, not necessarily visible to the eye):
  - Low-light shot: 60% of the frame is near-black but grainy (not a solid fill), flat blocks cover only 9% of the lit part, and there is a face: the flat blocks / small palette come from crushed shadows, not counted as rendered texture
  - Photographic texture: noise σ=0.07, 54 colours, 39% flat blocks
  - Platform transcode (YouTube) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: Source is live action: reshoot per the shooting plan (shot size / camera setup / lighting); run rea-video plan --mode ai to remake with AI instead; real material the user must supply: live footage (whole frame)

</details>

<details class="ref"><summary>#25 00:27.360–00:29.362 · film / TV footage + code / editor overlays (subtitles); brings in real material (clip from a film / series)</summary>

![shot_025](shots/shot_025.jpg)

**Visible on screen** (check against the frames)
- Picture: Neymar in yellow Brazil kit, match footage above host
- Acting: animated, conversati (medium) · eyes to camera, raised eyebrows, open-mouth emphasis
- Framing / light: medium close-up; right of centre; key light frame left, three-quarter front; soft light (wide lit-to-shadow ramp); neutral tone
- Text track (subtitle/middle): In a way, / the Saudis / are signing / Neymar
- [AI assistant review] Top half is borrowed film, news or stock footage (recognizable movie scenes, press photos, production stills) stacked over the host on camera in the bottom half; no AI artifacts (stable faces, real texts and objects)

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: film / TV footage 51%, live action 24%, AI-generated video 11% (fused_agent)
- ⚠️ To confirm: film / TV footage rests on a single image reader (the tools cannot measure this class): film / TV footage is easily confused with AI dramas and self-shot footage, take another look
- Material: film / TV source (rights belong to the studio): clip from a film / series
- Basis (tool measurements, not necessarily visible to the eye):
  - Low-light shot: 31% of the frame is near-black but grainy (not a solid fill), flat blocks cover only 4% of the lit part, and there is a face: the flat blocks / small palette come from crushed shadows, not counted as rendered texture
  - Photographic texture: noise σ=0.24, 188 colours, 16% flat blocks

- Remake: Film / TV footage: the picture is cut from an existing film, series or short drama; a remake has to find the same clip in the source and cut it (rights belong to the studio, commercial use needs a licence); without the source, shoot it yourself with the same shot size, camera setup and lighting, or approximate it with AI; real material the user must supply: clip from a film / series (whole frame)

</details>

<details class="ref"><summary>#26 00:29.362–00:30.780 · film / TV footage + code / editor overlays (subtitles, title, styled text); brings in real material (clip from a film / series)</summary>

![shot_026](shots/shot_026.jpg)

**Visible on screen** (check against the frames)
- Picture: Infographic of Neymar transfer analysis above host
- Acting: animated, conversati (medium) · eyes to camera, raised eyebrows, open-mouth emphasis
- Framing / light: medium close-up; centred; camera push-in; key light frame right, three-quarter front; soft light (wide lit-to-shadow ramp); cool tone
- Text track (subtitle/middle): INSTAGRAM EVOLUTION / INSTAGRAM EVOLUT / UGUST 1ST TO AUGUST 7TH / AUGUST 1ST TO AUGUST 7TH
- Text track (subtitle/middle): TWITTER EVOLUTION / TWITTER EVOLUTIC / UGUST 1ST TO AUGUST 7TH / AUGUST 1ST TO AUGUST 7TH
- Text track (subtitle/middle): more for his. / influence
- Text track (title/top): THE (DIGITAL) NEYMAR JR / RESULTS / TRANSFER ANALYSIS / THE (DIGITAL) NEYMAR JR.
- [AI assistant review] Graphic or still card over the host bottom half

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: film / TV footage 42%, 3D render 29%, screen recording / screenshot 15% (fused_agent)
- ⚠️ To confirm: film / TV footage rests on a single image reader (the tools cannot measure this class): film / TV footage is easily confused with AI dramas and self-shot footage, take another look
- Material: film / TV source (rights belong to the studio): clip from a film / series
- Basis (tool measurements, not necessarily visible to the eye):
  - Low-light shot: 27% of the frame is near-black but grainy (not a solid fill), flat blocks cover only 13% of the lit part, and there is a face: the flat blocks / small palette come from crushed shadows, not counted as rendered texture
  - Platform transcode (YouTube) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: Film / TV footage: the picture is cut from an existing film, series or short drama; a remake has to find the same clip in the source and cut it (rights belong to the studio, commercial use needs a licence); without the source, shoot it yourself with the same shot size, camera setup and lighting, or approximate it with AI; real material the user must supply: clip from a film / series (whole frame)

</details>

<details class="ref"><summary>#27 00:30.780–00:31.573 · live action + code / editor overlays (text labels); brings in real material (live footage)</summary>

![shot_027](shots/shot_027.jpg)

**Visible on screen** (check against the frames)
- Picture: Host full frame
- Acting: animated, conversati (medium) · eyes to camera, raised eyebrows, open-mouth emphasis
- Camera / lighting: close-up; moving camera (gimbal / handheld pan); three-quarter key + fill (standard set-up); key light frame right, three-quarter front; lighting ratio about 1.5:1 (0.6 stops); soft light (wide lit-to-shadow ramp)
- Text track (text/middle): than his play.
- Text track (text/middle): That's the
- [AI assistant review] Full-frame real person on camera in a home-studio setup (black cap and hoodie, shelves and warm lights behind), natural micro-movement and hand gestures; not an AI avatar or generated clip

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: live action 72%, AI-generated video 11%, AI avatar (talking head) 6% (fused_agent)
- Material: the user's real material: live footage
- Basis (tool measurements, not necessarily visible to the eye):
  - Low-light shot: 59% of the frame is near-black but grainy (not a solid fill), flat blocks cover only 9% of the lit part, and there is a face: the flat blocks / small palette come from crushed shadows, not counted as rendered texture
  - Photographic texture: noise σ=0.07, 56 colours, 39% flat blocks
  - Platform transcode (YouTube) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: Source is live action: reshoot per the shooting plan (shot size / camera setup / lighting); run rea-video plan --mode ai to remake with AI instead; real material the user must supply: live footage (whole frame)

</details>

<details class="ref"><summary>#28 00:31.573–00:32.574 · film / TV footage + code / editor overlays (text labels); brings in real material (clip from a film / series)</summary>

![shot_028](shots/shot_028.jpg)

**Visible on screen** (check against the frames)
- Picture: Chess film scene (hands, pieces) above host
- Acting: animated, conversati (medium) · eyes to camera, raised eyebrows, open-mouth emphasis
- Framing / light: medium close-up; centred; key light frame right, three-quarter front; soft light (wide lit-to-shadow ramp); neutral tone
- Text track (text/middle): 4D chess move
- [AI assistant review] Top half is borrowed film, news or stock footage (recognizable movie scenes, press photos, production stills) stacked over the host on camera in the bottom half; no AI artifacts (stable faces, real texts and objects)

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: film / TV footage 50%, live action 23%, AI-generated video 12% (fused_agent)
- ⚠️ To confirm: film / TV footage rests on a single image reader (the tools cannot measure this class): film / TV footage is easily confused with AI dramas and self-shot footage, take another look
- Material: film / TV source (rights belong to the studio): clip from a film / series
- Basis (tool measurements, not necessarily visible to the eye):
  - Low-light shot: 51% of the frame is near-black but grainy (not a solid fill), flat blocks cover only 4% of the lit part, and there is a face: the flat blocks / small palette come from crushed shadows, not counted as rendered texture
  - Photographic texture: noise σ=0.17, 91 colours, 25% flat blocks
  - Platform transcode (YouTube) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content
  - 100% of sampled frames show a frontal face on a fixed camera, voice on the audio track

- Remake: Film / TV footage: the picture is cut from an existing film, series or short drama; a remake has to find the same clip in the source and cut it (rights belong to the studio, commercial use needs a licence); without the source, shoot it yourself with the same shot size, camera setup and lighting, or approximate it with AI; real material the user must supply: clip from a film / series (whole frame)

</details>

<details class="ref"><summary>#29 00:32.574–00:33.158 · film / TV footage + code / editor overlays (text labels, static graphics); brings in real material (clip from a film / series)</summary>

![shot_029](shots/shot_029.jpg)

**Visible on screen** (check against the frames)
- Picture: Chess board above host
- Acting: animated, conversati (medium) · eyes to camera, raised eyebrows, open-mouth emphasis
- Framing / light: medium close-up; centred; key light frame right, three-quarter front; soft light (wide lit-to-shadow ramp); neutral tone
- Text track (text/middle): they're playing at here.
- [AI assistant review] Top half is borrowed film, news or stock footage (recognizable movie scenes, press photos, production stills) stacked over the host on camera in the bottom half; no AI artifacts (stable faces, real texts and objects)

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: film / TV footage 50%, live action 23%, AI-generated video 12% (fused_agent)
- ⚠️ To confirm: film / TV footage rests on a single image reader (the tools cannot measure this class): film / TV footage is easily confused with AI dramas and self-shot footage, take another look
- Material: film / TV source (rights belong to the studio): clip from a film / series
- Basis (tool measurements, not necessarily visible to the eye):
  - Low-light shot: 51% of the frame is near-black but grainy (not a solid fill), flat blocks cover only 6% of the lit part, and there is a face: the flat blocks / small palette come from crushed shadows, not counted as rendered texture
  - Photographic texture: noise σ=0.16, 95 colours, 25% flat blocks
  - Platform transcode (YouTube) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: Film / TV footage: the picture is cut from an existing film, series or short drama; a remake has to find the same clip in the source and cut it (rights belong to the studio, commercial use needs a licence); without the source, shoot it yourself with the same shot size, camera setup and lighting, or approximate it with AI; real material the user must supply: clip from a film / series (whole frame)

</details>

<details class="ref"><summary>#30 00:33.158–00:33.783 · film / TV footage + code / editor overlays (text labels, static graphics); brings in real material (clip from a film / series)</summary>

![shot_030](shots/shot_030.jpg)

**Visible on screen** (check against the frames)
- Picture: Chess hands above host
- Acting: animated, conversati (medium) · eyes to camera, raised eyebrows, open-mouth emphasis
- Framing / light: medium close-up; centred; key light frame right, three-quarter front; hard light (sharp shadow edge); neutral tone
- Text track (text/middle): they're playing at here.
- [AI assistant review] Top half is borrowed film, news or stock footage (recognizable movie scenes, press photos, production stills) stacked over the host on camera in the bottom half; no AI artifacts (stable faces, real texts and objects)

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: film / TV footage 50%, live action 23%, AI-generated video 12% (fused_agent)
- ⚠️ To confirm: film / TV footage rests on a single image reader (the tools cannot measure this class): film / TV footage is easily confused with AI dramas and self-shot footage, take another look
- Material: film / TV source (rights belong to the studio): clip from a film / series
- Basis (tool measurements, not necessarily visible to the eye):
  - Low-light shot: 51% of the frame is near-black but grainy (not a solid fill), flat blocks cover only 5% of the lit part, and there is a face: the flat blocks / small palette come from crushed shadows, not counted as rendered texture
  - Photographic texture: noise σ=0.14, 95 colours, 27% flat blocks
  - Platform transcode (YouTube) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: Film / TV footage: the picture is cut from an existing film, series or short drama; a remake has to find the same clip in the source and cut it (rights belong to the studio, commercial use needs a licence); without the source, shoot it yourself with the same shot size, camera setup and lighting, or approximate it with AI; real material the user must supply: clip from a film / series (whole frame)

</details>

<details class="ref"><summary>#31 00:33.783–00:35.243 · live action + code / editor overlays (subtitles, text labels); brings in real material (live footage)</summary>

![shot_031](shots/shot_031.jpg)

**Visible on screen** (check against the frames)
- Picture: Host full frame
- Acting: animated, conversati (medium) · eyes to camera, raised eyebrows, open-mouth emphasis
- Camera / lighting: close-up; moving camera (gimbal / handheld pan); three-quarter key + fill (standard set-up); key light frame right, three-quarter front; lighting ratio about 1.6:1 (0.7 stops); soft light (wide lit-to-shadow ramp)
- Text track (subtitle/middle): But if you're Neymar / who cares?!
- Text track (text/middle): ALHILAL
- Text track (text/middle): 2 pro-Saudi
- [AI assistant review] Full-frame real person on camera in a home-studio setup (black cap and hoodie, shelves and warm lights behind), natural micro-movement and hand gestures; not an AI avatar or generated clip

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: live action 72%, AI-generated video 11%, AI avatar (talking head) 6% (fused_agent)
- Material: the user's real material: live footage
- Basis (tool measurements, not necessarily visible to the eye):
  - Low-light shot: 60% of the frame is near-black but grainy (not a solid fill), flat blocks cover only 9% of the lit part, and there is a face: the flat blocks / small palette come from crushed shadows, not counted as rendered texture
  - Photographic texture: noise σ=0.06, 55 colours, 40% flat blocks
  - Platform transcode (YouTube) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: Source is live action: reshoot per the shooting plan (shot size / camera setup / lighting); run rea-video plan --mode ai to remake with AI instead; real material the user must supply: live footage (whole frame)

</details>

<details class="ref"><summary>#32 00:35.243–00:36.077 · film / TV footage + code / editor overlays (text labels, subtitles, static graphics); brings in real material (clip from a film / series)</summary>

![shot_032](shots/shot_032.jpg)

**Visible on screen** (check against the frames)
- Picture: Neymar Al Hilal banner above host
- Acting: animated, conversati (medium) · eyes to camera, raised eyebrows, open-mouth emphasis
- Framing / light: medium close-up; centred; camera push-in; key light frontal (from the camera side; both sides of the subject about equally bright); soft light (almost no lit / shadow edge); cool tone
- Text track (text/middle): ALHILAL
- Text track (subtitle/middle): 2 pro-Saudi / post per day
- Text track (title/top): JR / NEYMAR / VINDO / BEM
- [AI assistant review] Top half is borrowed film, news or stock footage (recognizable movie scenes, press photos, production stills) stacked over the host on camera in the bottom half; no AI artifacts (stable faces, real texts and objects)

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: film / TV footage 48%, live action 23%, AI-generated video 11% (fused_agent)
- ⚠️ To confirm: film / TV footage rests on a single image reader (the tools cannot measure this class): film / TV footage is easily confused with AI dramas and self-shot footage, take another look
- Material: film / TV source (rights belong to the studio): clip from a film / series
- Basis (tool measurements, not necessarily visible to the eye):
  - Low-light shot: 27% of the frame is near-black but grainy (not a solid fill), flat blocks cover only 3% of the lit part, and there is a face: the flat blocks / small palette come from crushed shadows, not counted as rendered texture
  - Photographic texture: noise σ=0.24, 216 colours, 16% flat blocks
  - Platform transcode (YouTube) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: Film / TV footage: the picture is cut from an existing film, series or short drama; a remake has to find the same clip in the source and cut it (rights belong to the studio, commercial use needs a licence); without the source, shoot it yourself with the same shot size, camera setup and lighting, or approximate it with AI; real material the user must supply: clip from a film / series (whole frame)

</details>

<details class="ref"><summary>#33 00:36.077–00:36.911 · film / TV footage + code / editor overlays (text labels, static graphics); brings in real material (clip from a film / series)</summary>

![shot_033](shots/shot_033.jpg)

**Visible on screen** (check against the frames)
- Picture: Bem Vindo welcome graphic with Neymar and plane above host
- Acting: animated, conversati (medium) · eyes to camera, raised eyebrows, open-mouth emphasis
- Framing / light: medium close-up; centred; camera push-in; key light frame right, three-quarter front; soft light (wide lit-to-shadow ramp); cool tone
- Text track (text/middle): post per day
- Text track (title/top): NEYMARJR / BEM VINDO
- [AI assistant review] Top half is borrowed film, news or stock footage (recognizable movie scenes, press photos, production stills) stacked over the host on camera in the bottom half; no AI artifacts (stable faces, real texts and objects)

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: film / TV footage 50%, live action 23%, AI-generated video 12% (fused_agent)
- ⚠️ To confirm: film / TV footage rests on a single image reader (the tools cannot measure this class): film / TV footage is easily confused with AI dramas and self-shot footage, take another look
- Material: film / TV source (rights belong to the studio): clip from a film / series
- Basis (tool measurements, not necessarily visible to the eye):
  - Low-light shot: 36% of the frame is near-black but grainy (not a solid fill), flat blocks cover only 3% of the lit part, and there is a face: the flat blocks / small palette come from crushed shadows, not counted as rendered texture
  - Photographic texture: noise σ=0.30, 233 colours, 15% flat blocks
  - Platform transcode (YouTube) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: Film / TV footage: the picture is cut from an existing film, series or short drama; a remake has to find the same clip in the source and cut it (rights belong to the studio, commercial use needs a licence); without the source, shoot it yourself with the same shot size, camera setup and lighting, or approximate it with AI; real material the user must supply: clip from a film / series (whole frame)

</details>

<details class="ref"><summary>#34 00:36.911–00:39.039 · live action + code / editor overlays (subtitles, text labels); brings in real material (live footage)</summary>

![shot_034](shots/shot_034.jpg)

**Visible on screen** (check against the frames)
- Picture: Host full frame
- Acting: animated, conversati (medium) · eyes to camera, raised eyebrows, open-mouth emphasis
- Camera / lighting: close-up; moving camera (gimbal / handheld pan); three-quarter key + fill (standard set-up); key light frame right, three-quarter front; lighting ratio about 1.6:1 (0.7 stops); soft light (wide lit-to-shadow ramp)
- Text track (subtitle/middle): and you can / make an extra / $700M
- Text track (text/middle): during the length
- [AI assistant review] Full-frame real person on camera in a home-studio setup (black cap and hoodie, shelves and warm lights behind), natural micro-movement and hand gestures; not an AI avatar or generated clip

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: live action 72%, AI-generated video 11%, AI avatar (talking head) 6% (fused_agent)
- Material: the user's real material: live footage
- Basis (tool measurements, not necessarily visible to the eye):
  - Low-light shot: 57% of the frame is near-black but grainy (not a solid fill), flat blocks cover only 9% of the lit part, and there is a face: the flat blocks / small palette come from crushed shadows, not counted as rendered texture
  - Photographic texture: noise σ=0.09, 57 colours, 37% flat blocks
  - Platform transcode (YouTube) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: Source is live action: reshoot per the shooting plan (shot size / camera setup / lighting); run rea-video plan --mode ai to remake with AI instead; real material the user must supply: live footage (whole frame)

</details>

<details class="ref"><summary>#35 00:39.039–00:39.539 · film / TV footage + code / editor overlays (text labels, static graphics); brings in real material (clip from a film / series)</summary>

![shot_035](shots/shot_035.jpg)

**Visible on screen** (check against the frames)
- Picture: Neymar PSG gesture above host
- Acting: animated, conversati (medium) · eyes to camera, raised eyebrows, open-mouth emphasis
- Framing / light: medium close-up; centred; key light frame right, three-quarter front; soft light (wide lit-to-shadow ramp); neutral tone
- Text track (text/middle): Of your contract.
- [AI assistant review] Top half is borrowed film, news or stock footage (recognizable movie scenes, press photos, production stills) stacked over the host on camera in the bottom half; no AI artifacts (stable faces, real texts and objects)

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: film / TV footage 50%, live action 23%, AI-generated video 12% (fused_agent)
- ⚠️ To confirm: film / TV footage rests on a single image reader (the tools cannot measure this class): film / TV footage is easily confused with AI dramas and self-shot footage, take another look
- Material: film / TV source (rights belong to the studio): clip from a film / series
- Basis (tool measurements, not necessarily visible to the eye):
  - Low-light shot: 50% of the frame is near-black but grainy (not a solid fill), flat blocks cover only 4% of the lit part, and there is a face: the flat blocks / small palette come from crushed shadows, not counted as rendered texture
  - Photographic texture: noise σ=0.22, 127 colours, 20% flat blocks
  - Platform transcode (YouTube) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: Film / TV footage: the picture is cut from an existing film, series or short drama; a remake has to find the same clip in the source and cut it (rights belong to the studio, commercial use needs a licence); without the source, shoot it yourself with the same shot size, camera setup and lighting, or approximate it with AI; real material the user must supply: clip from a film / series (whole frame)

</details>

<details class="ref"><summary>#36 00:39.539–00:39.956 · film / TV footage + code / editor overlays (text labels, static graphics); brings in real material (clip from a film / series)</summary>

![shot_036](shots/shot_036.jpg)

**Visible on screen** (check against the frames)
- Picture: Neymar faded graphic above host
- Acting: animated, conversati (medium) · eyes to camera, raised eyebrows, open-mouth emphasis
- Framing / light: medium close-up; centred; camera pan / track; key light frame right, three-quarter front; hard light (sharp shadow edge); neutral tone
- Text track (text/middle): during the length
- [AI assistant review] Top half is borrowed film, news or stock footage (recognizable movie scenes, press photos, production stills) stacked over the host on camera in the bottom half; no AI artifacts (stable faces, real texts and objects)

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: film / TV footage 46%, live action 22%, AI-generated video 11% (fused_agent)
- ⚠️ To confirm: film / TV footage rests on a single image reader (the tools cannot measure this class): film / TV footage is easily confused with AI dramas and self-shot footage, take another look
- Material: film / TV source (rights belong to the studio): clip from a film / series
- Basis (tool measurements, not necessarily visible to the eye):
  - Low-light shot: 27% of the frame is near-black but grainy (not a solid fill), flat blocks cover only 20% of the lit part, and there is a face: the flat blocks / small palette come from crushed shadows, not counted as rendered texture
  - Platform transcode (YouTube) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: Film / TV footage: the picture is cut from an existing film, series or short drama; a remake has to find the same clip in the source and cut it (rights belong to the studio, commercial use needs a licence); without the source, shoot it yourself with the same shot size, camera setup and lighting, or approximate it with AI; real material the user must supply: clip from a film / series (whole frame)

</details>

<details class="ref"><summary>#37 00:39.956–00:40.373 · film / TV footage + code / editor overlays (text labels, static graphics); brings in real material (clip from a film / series)</summary>

![shot_037](shots/shot_037.jpg)

**Visible on screen** (check against the frames)
- Picture: Neymar celebrating above host
- Acting: animated, conversati (medium) · eyes to camera, raised eyebrows, open-mouth emphasis
- Framing / light: medium close-up; left of centre; key light frame right, three-quarter front; soft light (wide lit-to-shadow ramp); neutral tone
- Text track (text/middle): Of your contract.
- [AI assistant review] Top half is borrowed film, news or stock footage (recognizable movie scenes, press photos, production stills) stacked over the host on camera in the bottom half; no AI artifacts (stable faces, real texts and objects)

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: film / TV footage 50%, live action 23%, AI-generated video 12% (fused_agent)
- ⚠️ To confirm: film / TV footage rests on a single image reader (the tools cannot measure this class): film / TV footage is easily confused with AI dramas and self-shot footage, take another look
- Material: film / TV source (rights belong to the studio): clip from a film / series
- Basis (tool measurements, not necessarily visible to the eye):
  - Low-light shot: 50% of the frame is near-black but grainy (not a solid fill), flat blocks cover only 3% of the lit part, and there is a face: the flat blocks / small palette come from crushed shadows, not counted as rendered texture
  - Photographic texture: noise σ=0.20, 117 colours, 21% flat blocks
  - Platform transcode (YouTube) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content
  - 100% of sampled frames show a frontal face on a fixed camera, voice on the audio track

- Remake: Film / TV footage: the picture is cut from an existing film, series or short drama; a remake has to find the same clip in the source and cut it (rights belong to the studio, commercial use needs a licence); without the source, shoot it yourself with the same shot size, camera setup and lighting, or approximate it with AI; real material the user must supply: clip from a film / series (whole frame)

</details>

<details class="ref"><summary>#38 00:40.373–00:42.167 · live action + code / editor overlays (subtitles, text labels, styled text); brings in real material (live footage)</summary>

![shot_038](shots/shot_038.jpg)

**Visible on screen** (check against the frames)
- Picture: Host full frame
- Acting: animated, conversati (medium) · eyes to camera, raised eyebrows, open-mouth emphasis
- Camera / lighting: close-up; moving camera (gimbal / handheld pan); three-quarter key + fill (standard set-up); key light frame right, three-quarter front; lighting ratio about 1.5:1 (0.6 stops); soft light (wide lit-to-shadow ramp)
- Text track (subtitle/bottom): 1. $300M salary / 2. $540K/Saudi-related social post / jet
- Text track (subtitle/middle): not all. / In addition / to the money,
- Text track (text/middle): Neymar was given.
- [AI assistant review] Full-frame real person on camera in a home-studio setup (black cap and hoodie, shelves and warm lights behind), natural micro-movement and hand gestures; not an AI avatar or generated clip

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: live action 72%, AI-generated video 11%, AI avatar (talking head) 6% (fused_agent)
- Material: the user's real material: live footage
- Basis (tool measurements, not necessarily visible to the eye):
  - Low-light shot: 58% of the frame is near-black but grainy (not a solid fill), flat blocks cover only 9% of the lit part, and there is a face: the flat blocks / small palette come from crushed shadows, not counted as rendered texture
  - Photographic texture: noise σ=0.07, 57 colours, 39% flat blocks
  - Platform transcode (YouTube) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: Source is live action: reshoot per the shooting plan (shot size / camera setup / lighting); run rea-video plan --mode ai to remake with AI instead; real material the user must supply: live footage (whole frame)

</details>

<details class="ref"><summary>#39 00:42.167–00:44.127 · film / TV footage + code / editor overlays (subtitles, text labels, styled text); brings in real material (clip from a film / series)</summary>

![shot_039](shots/shot_039.jpg)

**Visible on screen** (check against the frames)
- Picture: Private jet interior above host
- Acting: animated, conversati (medium) · eyes to camera, raised eyebrows, open-mouth emphasis
- Framing / light: medium close-up; centred; key light frame right, three-quarter front; soft light (wide lit-to-shadow ramp); warm tone
- Text track (subtitle/bottom): 1. $300M salary / 2. $540K/Saudi-related social post / 3. 24/7 personal private jet / 3. 24/7 personal privatejet
- Text track (subtitle/middle): Neymar was given. / a personal / private jet
- Text track (text/middle): with 24/7 access.
- [AI assistant review] Top half is borrowed film, news or stock footage (recognizable movie scenes, press photos, production stills) stacked over the host on camera in the bottom half; no AI artifacts (stable faces, real texts and objects)

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: film / TV footage 50%, live action 23%, AI-generated video 12% (fused_agent)
- ⚠️ To confirm: film / TV footage rests on a single image reader (the tools cannot measure this class): film / TV footage is easily confused with AI dramas and self-shot footage, take another look
- Material: film / TV source (rights belong to the studio): clip from a film / series
- Basis (tool measurements, not necessarily visible to the eye):
  - Low-light shot: 21% of the frame is near-black but grainy (not a solid fill), flat blocks cover only 3% of the lit part, and there is a face: the flat blocks / small palette come from crushed shadows, not counted as rendered texture
  - Photographic texture: noise σ=0.36, 323 colours, 11% flat blocks
  - Platform transcode (YouTube) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: Film / TV footage: the picture is cut from an existing film, series or short drama; a remake has to find the same clip in the source and cut it (rights belong to the studio, commercial use needs a licence); without the source, shoot it yourself with the same shot size, camera setup and lighting, or approximate it with AI; real material the user must supply: clip from a film / series (whole frame)

</details>

<details class="ref"><summary>#40 00:44.127–00:45.545 · live action + code / editor overlays (subtitles); brings in real material (live footage)</summary>

![shot_040](shots/shot_040.jpg)

**Visible on screen** (check against the frames)
- Picture: Host full frame
- Acting: animated, conversati (medium) · eyes to camera, raised eyebrows, open-mouth emphasis
- Camera / lighting: close-up; moving camera (gimbal / handheld pan); three-quarter key + fill (standard set-up); key light frame right, three-quarter front; lighting ratio about 1.4:1 (0.4 stops); soft light (wide lit-to-shadow ramp)
- Text track (subtitle/middle): with 24/7 access. / He was also given
- [AI assistant review] Full-frame real person on camera in a home-studio setup (black cap and hoodie, shelves and warm lights behind), natural micro-movement and hand gestures; not an AI avatar or generated clip

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: live action 72%, AI-generated video 11%, AI avatar (talking head) 6% (fused_agent)
- Material: the user's real material: live footage
- Basis (tool measurements, not necessarily visible to the eye):
  - Low-light shot: 57% of the frame is near-black but grainy (not a solid fill), flat blocks cover only 9% of the lit part, and there is a face: the flat blocks / small palette come from crushed shadows, not counted as rendered texture
  - Photographic texture: noise σ=0.07, 57 colours, 39% flat blocks
  - Platform transcode (YouTube) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: Source is live action: reshoot per the shooting plan (shot size / camera setup / lighting); run rea-video plan --mode ai to remake with AI instead; real material the user must supply: live footage (whole frame)

</details>

<details class="ref"><summary>#41 00:45.545–00:46.171 · live action + code / editor overlays (subtitles, text labels, styled text); brings in real material (live footage)</summary>

![shot_041](shots/shot_041.jpg)

**Visible on screen** (check against the frames)
- Picture: Host full frame
- Acting: animated, conversati (medium) · eyes to camera, raised eyebrows, open-mouth emphasis
- Camera / lighting: close-up; moving camera (gimbal / handheld pan); soft frontal light (flat light); key light frontal (from the camera side; both sides of the subject about equally bright); lighting ratio about 1.3:1 (0.3 stops); soft light (almost no lit / shadow edge)
- Text track (subtitle/bottom): 1.$300M salary / 2. $540K/Saudi-related social post / 3. 24/7 personal private jet
- Text track (text/bottom): 7/staff
- Text track (text/middle): a 25 bedroom
- [AI assistant review] Full-frame real person on camera in a home-studio setup (black cap and hoodie, shelves and warm lights behind), natural micro-movement and hand gestures; not an AI avatar or generated clip

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: live action 72%, AI-generated video 11%, AI avatar (talking head) 6% (fused_agent)
- Material: the user's real material: live footage
- Basis (tool measurements, not necessarily visible to the eye):
  - Low-light shot: 57% of the frame is near-black but grainy (not a solid fill), flat blocks cover only 9% of the lit part, and there is a face: the flat blocks / small palette come from crushed shadows, not counted as rendered texture
  - Photographic texture: noise σ=0.07, 56 colours, 39% flat blocks
  - Platform transcode (YouTube) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: Source is live action: reshoot per the shooting plan (shot size / camera setup / lighting); run rea-video plan --mode ai to remake with AI instead; real material the user must supply: live footage (whole frame)

</details>

<details class="ref"><summary>#42 00:46.171–00:47.046 · film / TV footage + code / editor overlays (subtitles, text labels, styled text); brings in real material (clip from a film / series)</summary>

![shot_042](shots/shot_042.jpg)

**Visible on screen** (check against the frames)
- Picture: Mansion exterior with pool above host
- Acting: animated, conversati (medium) · eyes to camera, raised eyebrows, open-mouth emphasis
- Framing / light: medium close-up; centred; key light frame right, three-quarter front; soft light (wide lit-to-shadow ramp); neutral tone
- Text track (subtitle/bottom): 1. $300M salary / 2. $540K/Saudi-related social post / 3 / 24/7 personal private jet
- Text track (text/bottom): 25 bedroom mansion w/ staff
- Text track (text/middle): a 25 bedroom
- [AI assistant review] Top half is borrowed film, news or stock footage (recognizable movie scenes, press photos, production stills) stacked over the host on camera in the bottom half; no AI artifacts (stable faces, real texts and objects)

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: film / TV footage 50%, live action 23%, AI-generated video 12% (fused_agent)
- ⚠️ To confirm: film / TV footage rests on a single image reader (the tools cannot measure this class): film / TV footage is easily confused with AI dramas and self-shot footage, take another look
- Material: film / TV source (rights belong to the studio): clip from a film / series
- Basis (tool measurements, not necessarily visible to the eye):
  - Low-light shot: 19% of the frame is near-black but grainy (not a solid fill), flat blocks cover only 3% of the lit part, and there is a face: the flat blocks / small palette come from crushed shadows, not counted as rendered texture
  - Photographic texture: noise σ=0.49, 387 colours, 9% flat blocks
  - Platform transcode (YouTube) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: Film / TV footage: the picture is cut from an existing film, series or short drama; a remake has to find the same clip in the source and cut it (rights belong to the studio, commercial use needs a licence); without the source, shoot it yourself with the same shot size, camera setup and lighting, or approximate it with AI; real material the user must supply: clip from a film / series (whole frame)

</details>

<details class="ref"><summary>#43 00:47.046–00:47.881 · film / TV footage + code / editor overlays (subtitles, text labels, styled text); brings in real material (clip from a film / series)</summary>

![shot_043](shots/shot_043.jpg)

**Visible on screen** (check against the frames)
- Picture: Ornate gold interior above host
- Acting: animated, conversati (medium) · eyes to camera, raised eyebrows, open-mouth emphasis
- Framing / light: medium close-up; centred; camera push-in; key light frame right, three-quarter front; soft light (wide lit-to-shadow ramp); warm tone
- Text track (subtitle/bottom): 1. $300M salary / $540K/Saudi-related social post / 24/7 personal private jet
- Text track (text/bottom): 25 bedroom mansion w/ staff
- Text track (text/middle): mansion
- [AI assistant review] Top half is borrowed film, news or stock footage (recognizable movie scenes, press photos, production stills) stacked over the host on camera in the bottom half; no AI artifacts (stable faces, real texts and objects)

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: film / TV footage 50%, live action 25%, AI-generated video 11% (fused_agent)
- ⚠️ To confirm: film / TV footage rests on a single image reader (the tools cannot measure this class): film / TV footage is easily confused with AI dramas and self-shot footage, take another look
- Material: film / TV source (rights belong to the studio): clip from a film / series
- Basis (tool measurements, not necessarily visible to the eye):
  - Low-light shot: 22% of the frame is near-black but grainy (not a solid fill), flat blocks cover only 2% of the lit part, and there is a face: the flat blocks / small palette come from crushed shadows, not counted as rendered texture
  - Photographic texture: noise σ=1.07, 342 colours, 11% flat blocks

- Remake: Film / TV footage: the picture is cut from an existing film, series or short drama; a remake has to find the same clip in the source and cut it (rights belong to the studio, commercial use needs a licence); without the source, shoot it yourself with the same shot size, camera setup and lighting, or approximate it with AI; real material the user must supply: clip from a film / series (whole frame)

</details>

<details class="ref"><summary>#44 00:47.881–00:48.715 · film / TV footage + code / editor overlays (subtitles, text labels, styled text); brings in real material (clip from a film / series)</summary>

![shot_044](shots/shot_044.jpg)

**Visible on screen** (check against the frames)
- Picture: Pool and sea view above host
- Acting: animated, conversati (medium) · eyes to camera, raised eyebrows, open-mouth emphasis
- Framing / light: medium close-up; centred; key light frame right, three-quarter front; soft light (wide lit-to-shadow ramp); neutral tone
- Text track (subtitle/bottom): l. $300M salary / $540K/Saudi-related social post / 24/7 personal private jet
- Text track (text/bottom): 25 bedroom mansion w/ staff
- Text track (text/middle): with a full staff
- Text track (text/middle): and seven
- [AI assistant review] Top half is borrowed film, news or stock footage (recognizable movie scenes, press photos, production stills) stacked over the host on camera in the bottom half; no AI artifacts (stable faces, real texts and objects)

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: film / TV footage 49%, live action 23%, AI-generated video 12% (fused_agent)
- ⚠️ To confirm: film / TV footage rests on a single image reader (the tools cannot measure this class): film / TV footage is easily confused with AI dramas and self-shot footage, take another look
- Material: film / TV source (rights belong to the studio): clip from a film / series
- Basis (tool measurements, not necessarily visible to the eye):
  - Low-light shot: 22% of the frame is near-black but grainy (not a solid fill), flat blocks cover only 5% of the lit part, and there is a face: the flat blocks / small palette come from crushed shadows, not counted as rendered texture
  - Photographic texture: noise σ=0.29, 374 colours, 14% flat blocks
  - Platform transcode (YouTube) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content
  - 100% of sampled frames show a frontal face on a fixed camera, voice on the audio track

- Remake: Film / TV footage: the picture is cut from an existing film, series or short drama; a remake has to find the same clip in the source and cut it (rights belong to the studio, commercial use needs a licence); without the source, shoot it yourself with the same shot size, camera setup and lighting, or approximate it with AI; real material the user must supply: clip from a film / series (whole frame)

</details>

<details class="ref"><summary>#45 00:48.715–00:50.425 · live action + code / editor overlays (subtitles); brings in real material (live footage)</summary>

![shot_045](shots/shot_045.jpg)

**Visible on screen** (check against the frames)
- Picture: Host full frame
- Acting: animated, conversati (medium) · eyes to camera, raised eyebrows, open-mouth emphasis
- Camera / lighting: close-up; moving camera (gimbal / handheld pan); three-quarter key + fill (standard set-up); key light frame right, three-quarter front; lighting ratio about 1.8:1 (0.8 stops); soft light (wide lit-to-shadow ramp)
- Text track (subtitle/middle): and seven / exotic cars,
- [AI assistant review] Full-frame real person on camera in a home-studio setup (black cap and hoodie, shelves and warm lights behind), natural micro-movement and hand gestures; not an AI avatar or generated clip

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: live action 72%, AI-generated video 11%, AI avatar (talking head) 6% (fused_agent)
- Material: the user's real material: live footage
- Basis (tool measurements, not necessarily visible to the eye):
  - Low-light shot: 59% of the frame is near-black but grainy (not a solid fill), flat blocks cover only 9% of the lit part, and there is a face: the flat blocks / small palette come from crushed shadows, not counted as rendered texture
  - Photographic texture: noise σ=0.07, 55 colours, 38% flat blocks
  - Platform transcode (YouTube) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: Source is live action: reshoot per the shooting plan (shot size / camera setup / lighting); run rea-video plan --mode ai to remake with AI instead; real material the user must supply: live footage (whole frame)

</details>

<details class="ref"><summary>#46 00:50.425–00:51.259 · film / TV footage + code / editor overlays (subtitles, static graphics); brings in real material (clip from a film / series)</summary>

![shot_046](shots/shot_046.jpg)

**Visible on screen** (check against the frames)
- Picture: Bentley above host
- Acting: animated, conversati (medium) · eyes to camera, raised eyebrows, open-mouth emphasis
- Framing / light: medium close-up; centred; key light frame right, three-quarter front; soft light (wide lit-to-shadow ramp); neutral tone
- Text track (subtitle/bottom): 1. $300M salary / 2. $540K/Saudi-related social post / 3. / 24/7 personal private jet
- Text track (subtitle/bottom): 4. / 25 bedroom mansion w/ staff. / 7 exotic cars / 25 bedroom mansion w/ staff
- Text track (subtitle/middle): 1800 TU / 1800TU
- Text track (subtitle/middle): including / a Bentley,
- [AI assistant review] Top half is borrowed film, news or stock footage (recognizable movie scenes, press photos, production stills) stacked over the host on camera in the bottom half; no AI artifacts (stable faces, real texts and objects)

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: film / TV footage 50%, live action 23%, AI-generated video 12% (fused_agent)
- ⚠️ To confirm: film / TV footage rests on a single image reader (the tools cannot measure this class): film / TV footage is easily confused with AI dramas and self-shot footage, take another look
- Material: film / TV source (rights belong to the studio): clip from a film / series
- Basis (tool measurements, not necessarily visible to the eye):
  - Low-light shot: 34% of the frame is near-black but grainy (not a solid fill), flat blocks cover only 6% of the lit part, and there is a face: the flat blocks / small palette come from crushed shadows, not counted as rendered texture
  - Photographic texture: noise σ=0.45, 151 colours, 13% flat blocks
  - Platform transcode (YouTube) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: Film / TV footage: the picture is cut from an existing film, series or short drama; a remake has to find the same clip in the source and cut it (rights belong to the studio, commercial use needs a licence); without the source, shoot it yourself with the same shot size, camera setup and lighting, or approximate it with AI; real material the user must supply: clip from a film / series (whole frame)

</details>

<details class="ref"><summary>#47 00:51.259–00:51.926 · film / TV footage + code / editor overlays (subtitles, text labels); brings in real material (clip from a film / series)</summary>

![shot_047](shots/shot_047.jpg)

**Visible on screen** (check against the frames)
- Picture: Aston Martin above host
- Acting: animated, conversati (medium) · eyes to camera, raised eyebrows, open-mouth emphasis
- Framing / light: medium close-up; centred; key light frame right, three-quarter front; soft light (wide lit-to-shadow ramp); neutral tone
- Text track (subtitle/bottom): 1. $300M salary / 2. $540K/Saudi-related social post / 24/7 personal private jet
- Text track (subtitle/bottom): 25 bedroom mansion w/ staff / 5.7 exotic cars
- Text track (text/middle): K29DBX
- Text track (text/middle): Aston Martin,
- [AI assistant review] Top half is borrowed film, news or stock footage (recognizable movie scenes, press photos, production stills) stacked over the host on camera in the bottom half; no AI artifacts (stable faces, real texts and objects)

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: film / TV footage 49%, live action 23%, AI-generated video 12% (fused_agent)
- ⚠️ To confirm: film / TV footage rests on a single image reader (the tools cannot measure this class): film / TV footage is easily confused with AI dramas and self-shot footage, take another look
- Material: film / TV source (rights belong to the studio): clip from a film / series
- Basis (tool measurements, not necessarily visible to the eye):
  - Low-light shot: 27% of the frame is near-black but grainy (not a solid fill), flat blocks cover only 9% of the lit part, and there is a face: the flat blocks / small palette come from crushed shadows, not counted as rendered texture
  - Photographic texture: noise σ=0.29, 183 colours, 13% flat blocks
  - Platform transcode (YouTube) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content
  - 100% of sampled frames show a frontal face on a fixed camera, voice on the audio track

- Remake: Film / TV footage: the picture is cut from an existing film, series or short drama; a remake has to find the same clip in the source and cut it (rights belong to the studio, commercial use needs a licence); without the source, shoot it yourself with the same shot size, camera setup and lighting, or approximate it with AI; real material the user must supply: clip from a film / series (whole frame)

</details>

<details class="ref"><summary>#48 00:51.926–00:52.635 · film / TV footage + code / editor overlays (subtitles, styled text); brings in real material (clip from a film / series)</summary>

![shot_048](shots/shot_048.jpg)

**Visible on screen** (check against the frames)
- Picture: Lamborghini above host
- Acting: animated, conversati (medium) · eyes to camera, raised eyebrows, open-mouth emphasis
- Framing / light: medium close-up; centred; key light frame right, three-quarter front; soft light (wide lit-to-shadow ramp); warm tone
- Text track (subtitle/bottom): 1. $300M salary / 2. $540K/Saudi-related social post / 24/7 personal private jet
- Text track (subtitle/bottom): 25 bedroom mansion w/ staff / 5.7 exotic cars / i m4
- Text track (subtitle/middle): Lambo, / and four G-wagons.
- Text track (text/middle): CR53TLS
- [AI assistant review] Top half is borrowed film, news or stock footage (recognizable movie scenes, press photos, production stills) stacked over the host on camera in the bottom half; no AI artifacts (stable faces, real texts and objects)

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: film / TV footage 49%, live action 23%, AI-generated video 12% (fused_agent)
- ⚠️ To confirm: film / TV footage rests on a single image reader (the tools cannot measure this class): film / TV footage is easily confused with AI dramas and self-shot footage, take another look
- Material: film / TV source (rights belong to the studio): clip from a film / series
- Basis (tool measurements, not necessarily visible to the eye):
  - Low-light shot: 24% of the frame is near-black but grainy (not a solid fill), flat blocks cover only 9% of the lit part, and there is a face: the flat blocks / small palette come from crushed shadows, not counted as rendered texture
  - Photographic texture: noise σ=0.30, 173 colours, 13% flat blocks
  - Platform transcode (YouTube) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content
  - 100% of sampled frames show a frontal face on a fixed camera, voice on the audio track

- Remake: Film / TV footage: the picture is cut from an existing film, series or short drama; a remake has to find the same clip in the source and cut it (rights belong to the studio, commercial use needs a licence); without the source, shoot it yourself with the same shot size, camera setup and lighting, or approximate it with AI; real material the user must supply: clip from a film / series (whole frame)

</details>

<details class="ref"><summary>#49 00:52.635–00:53.803 · film / TV footage + code / editor overlays (subtitles, text labels, styled text); brings in real material (clip from a film / series)</summary>

![shot_049](shots/shot_049.jpg)

**Visible on screen** (check against the frames)
- Picture: Mercedes G-wagon above host
- Acting: animated, conversati (medium) · eyes to camera, raised eyebrows, open-mouth emphasis
- Framing / light: medium close-up; centred; key light frame right, three-quarter front; soft light (wide lit-to-shadow ramp); neutral tone
- Text track (subtitle/bottom): 1. $300M salary / 2. $540K/Saudi-related social post / 24/7 personal private jet
- Text track (subtitle/bottom): i m 4 / 25 bedroom mansion w/ staff / 5.7 exotic cars / i m4
- Text track (text/middle): CR53TLS
- Text track (text/middle): and four G-wagons.
- [AI assistant review] Top half is borrowed film, news or stock footage (recognizable movie scenes, press photos, production stills) stacked over the host on camera in the bottom half; no AI artifacts (stable faces, real texts and objects)

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: film / TV footage 50%, live action 23%, AI-generated video 12% (fused_agent)
- ⚠️ To confirm: film / TV footage rests on a single image reader (the tools cannot measure this class): film / TV footage is easily confused with AI dramas and self-shot footage, take another look
- Material: film / TV source (rights belong to the studio): clip from a film / series
- Basis (tool measurements, not necessarily visible to the eye):
  - Low-light shot: 26% of the frame is near-black but grainy (not a solid fill), flat blocks cover only 4% of the lit part, and there is a face: the flat blocks / small palette come from crushed shadows, not counted as rendered texture
  - Photographic texture: noise σ=0.59, 213 colours, 9% flat blocks
  - Platform transcode (YouTube) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content
  - 100% of sampled frames show a frontal face on a fixed camera, voice on the audio track

- Remake: Film / TV footage: the picture is cut from an existing film, series or short drama; a remake has to find the same clip in the source and cut it (rights belong to the studio, commercial use needs a licence); without the source, shoot it yourself with the same shot size, camera setup and lighting, or approximate it with AI; real material the user must supply: clip from a film / series (whole frame)

</details>

<details class="ref"><summary>#50 00:53.803–00:54.971 · live action + code / editor overlays (subtitles); brings in real material (live footage)</summary>

![shot_050](shots/shot_050.jpg)

**Visible on screen** (check against the frames)
- Picture: Host full frame, wide eyes
- Acting: animated, conversati (medium) · eyes to camera, raised eyebrows, open-mouth emphasis
- Camera / lighting: close-up; moving camera (gimbal / handheld pan); soft frontal light (flat light); key light frontal (from the camera side; both sides of the subject about equally bright); lighting ratio about 1.3:1 (0.3 stops); hard light (sharp shadow edge)
- Text track (subtitle/middle): All that / in exchange for
- [AI assistant review] Full-frame real person on camera in a home-studio setup (black cap and hoodie, shelves and warm lights behind), natural micro-movement and hand gestures; not an AI avatar or generated clip

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: live action 72%, AI-generated video 11%, AI avatar (talking head) 6% (fused_agent)
- Material: the user's real material: live footage
- Basis (tool measurements, not necessarily visible to the eye):
  - Low-light shot: 56% of the frame is near-black but grainy (not a solid fill), flat blocks cover only 9% of the lit part, and there is a face: the flat blocks / small palette come from crushed shadows, not counted as rendered texture
  - Photographic texture: noise σ=0.08, 59 colours, 38% flat blocks
  - Platform transcode (YouTube) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: Source is live action: reshoot per the shooting plan (shot size / camera setup / lighting); run rea-video plan --mode ai to remake with AI instead; real material the user must supply: live footage (whole frame)

</details>

<details class="ref"><summary>#51 00:54.971–00:55.722 · film / TV footage + code / editor overlays (subtitles, static graphics); brings in real material (clip from a film / series)</summary>

![shot_051](shots/shot_051.jpg)

**Visible on screen** (check against the frames)
- Picture: Neymar hands in prayer above host
- Acting: animated, conversati (medium) · eyes to camera, raised eyebrows, open-mouth emphasis
- Framing / light: medium close-up; centred; camera pan / track; key light frame left, three-quarter front; soft light (wide lit-to-shadow ramp); neutral tone
- Text track (subtitle/middle): playing in the / Saudi League
- [AI assistant review] Top half is borrowed film, news or stock footage (recognizable movie scenes, press photos, production stills) stacked over the host on camera in the bottom half; no AI artifacts (stable faces, real texts and objects)

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: film / TV footage 49%, live action 23%, AI-generated video 12% (fused_agent)
- ⚠️ To confirm: film / TV footage rests on a single image reader (the tools cannot measure this class): film / TV footage is easily confused with AI dramas and self-shot footage, take another look
- Material: film / TV source (rights belong to the studio): clip from a film / series
- Basis (tool measurements, not necessarily visible to the eye):
  - Low-light shot: 28% of the frame is near-black but grainy (not a solid fill), flat blocks cover only 11% of the lit part, and there is a face: the flat blocks / small palette come from crushed shadows, not counted as rendered texture
  - Photographic texture: noise σ=0.17, 170 colours, 19% flat blocks
  - Platform transcode (YouTube) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: Film / TV footage: the picture is cut from an existing film, series or short drama; a remake has to find the same clip in the source and cut it (rights belong to the studio, commercial use needs a licence); without the source, shoot it yourself with the same shot size, camera setup and lighting, or approximate it with AI; real material the user must supply: clip from a film / series (whole frame)

</details>

<details class="ref"><summary>#52 00:55.722–00:57.098 · film / TV footage + code / editor overlays (text labels, static graphics); brings in real material (clip from a film / series)</summary>

![shot_052](shots/shot_052.jpg)

**Visible on screen** (check against the frames)
- Picture: Neymar PSG match above host
- Acting: animated, conversati (medium) · eyes to camera, raised eyebrows, open-mouth emphasis
- Framing / light: medium close-up; centred; key light frame right, three-quarter front; soft light (wide lit-to-shadow ramp); neutral tone
- Text track (text/middle): for two years.
- Text track (text/middle): QNB
- [AI assistant review] Top half is borrowed film, news or stock footage (recognizable movie scenes, press photos, production stills) stacked over the host on camera in the bottom half; no AI artifacts (stable faces, real texts and objects)

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: film / TV footage 49%, live action 23%, AI-generated video 12% (fused_agent)
- ⚠️ To confirm: film / TV footage rests on a single image reader (the tools cannot measure this class): film / TV footage is easily confused with AI dramas and self-shot footage, take another look
- Material: film / TV source (rights belong to the studio): clip from a film / series
- Basis (tool measurements, not necessarily visible to the eye):
  - Low-light shot: 24% of the frame is near-black but grainy (not a solid fill), flat blocks cover only 7% of the lit part, and there is a face: the flat blocks / small palette come from crushed shadows, not counted as rendered texture
  - Photographic texture: noise σ=0.24, 234 colours, 14% flat blocks
  - Platform transcode (YouTube) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content
  - 100% of sampled frames show a frontal face on a fixed camera, voice on the audio track

- Remake: Film / TV footage: the picture is cut from an existing film, series or short drama; a remake has to find the same clip in the source and cut it (rights belong to the studio, commercial use needs a licence); without the source, shoot it yourself with the same shot size, camera setup and lighting, or approximate it with AI; real material the user must supply: clip from a film / series (whole frame)

</details>

### Metadata clues

- Encoder: `Lavf63.16.100`
- platform: YouTube

### Notes

- Deterministic forensics is reliable on motion, whole-frame pan/zoom, rendered texture and 24→30 fps conversion; telling live action from AI from 3D needs image reading (a VLM or an AI assistant's review), and a look at the frames yourself.
- Platform transcoding usually strips metadata; missing metadata proves nothing.
- The full data is in `breakdown.json`; the package for models starts at `VIDEO.md`.

---

Made with [REA-VIDEO](https://github.com/JuneYaooo/rea-video) · https://github.com/JuneYaooo/rea-video
