# How this video was made: R1bn__sNAaM.mp4

**In one line**: On-camera b-roll explainer: Nolan refuses CGI, so he really blew things up; five stunts in a countdown ending on a hospital explosion. Hooks on a famous film scene plus a surprising director fact.
**How it was made**: Mixed production: live action or AI, to confirm 76% + live action 24%

- 0:59 · vertical 9:16 · 52 shots, 1.1s each on average
- Confidence 71%, based on: tool measurements + AI assistant reviewed 52 shots
- ⚠️ 41 points are uncertain, see “Open questions”

![storyboard](storyboard.jpg)

# Part one · Breakdown: how this video is built

## What makes it work

- **The hook**: 0.0-3.0s: host says "You know this epic scene from Oppenheimer," over yellow caption, cut at 0.3s to Trinity test footage and at 0.9s to the fireball, then Nolan photo at 1.8s; promise is "a real bomb
- 0.3-3.8s: three film images in 3 s (test site, fireball, Nolan) so a new viewer knows the subject by 2 s
- 9-16s and 48s: "but here's what's crazy / spookiest part" rehooks promising a ranked list and a final reason
- Every sentence gets a new film clip on the top half, so the picture changes ~every 1.2 s
- 54-60s: ends with 6 s of full-frame hospital explosion and an on-screen fact card, no CTA

## Production pipeline at a glance

| Stage | What this video uses | Remake approach |
|---|---|---|
| **Base picture** | film / TV footage 38 shots (73%), live action 14 shots (27%); includes real material in 52 shots (100%) | filmed in 1 scene; cut from the source film |
| **Packaging** | 25 subtitle lines (middle/top, up to 3 rows): yellow text, red outline, line height 3.5%; entrance: hard in×17, fade in×2; keywords change colour as they are spoken; text label ×52: "epic scene", "from Oppenheim", "a real bomb", "to film it.", "at all.", "This explosion" …; counter ×3: "229-1779+13", "229-1785+04", "229-1777+05"; SFX hits on: cut ×1, subtitle in ×1; Placed by spoken line ×3 (with new wording they follow the line, not the old second): counter "229-1779+13" → 0.6s after "You know this", counter "229-1785+04" → 0.8s after "wanted to drop", counter "229-1777+05" → 0.8s into "what's crazy." | export `packaging/subtitles.srt` for timeline alignment |
| **Sound** | voice（TTS voice-over）, music (118 BPM, to confirm), 2 sound effects | voice: TTS voice-over; music: find a track with the same tempo and mood; effects: add from a library at the listed times |

## Content and structure

**Narrative line**

Keep this line in a remake: same order, same job at each step, with the point refilled from your own cases, numbers and material, so it is more than a change of subject.

| Time | Shots | Job | What it says |
|---|---|---|---|
| 0.0–1.8s | #1–#3 | grab attention | Open on a familiar film scene with a direct address → Name the scene → Show the payoff image immediately |
| 1.8–3.0s | #4 | set the scene | Name the director |
| 3.0–4.8s | #5, #6 | grab attention | Claim: he wanted a real bomb → Repeat claim over proof |
| 4.8–7.2s | #7–#9 | add information | Give the reason (no CGI belief) → Visual for CGI → CGI example |
| 7.2–8.1s | #10 | turn | Re-hook: here is what is crazy |
| 8.1–9.1s | #11 | add information | Frame the explosion as only 4th wildest |
| 9.1–11.9s | #12–#15 | show evidence | Ranked list begins → Next stunt |
| 11.9–12.9s | #16 | grab attention | Rehook into Interstellar stunt as a question |
| 12.9–16.1s | #17–#19 | show evidence | Stunt example 1: real corn |
| 16.1–17.3s | #20 | turn | Joke beat: fake corn does not sell |
| 17.3–25.8s | #21–#27 | add information | Money detail → Cost number $100,000 → Scale number 500 acres → Payoff of corn story → He sold the corn for profit |
| 25.8–26.7s | #28 | grab attention | Rehook into Inception |
| 26.7–31.8s | #29–#33 | show evidence | Stunt example 2 |
| 31.8–32.6s | #34 | turn | Viewer-voice assumption: camera on a spindle |
| 32.6–34.0s | #35 | add information | What viewers assume |
| 34.0–35.2s | #36 | turn | Turns out reveal |
| 35.2–41.0s | #37–#40 | show evidence | Real set built → Mechanism |
| 41.0–41.6s | #41 | add information | List more stunts |
| 41.6–45.0s | #42, #43 | show evidence | Stunt 3 → Stunt 4 |
| 45.0–46.1s | #44 | add information | Summarize |
| 46.1–47.2s | #45–#47 | show evidence | — |
| 47.2–48.8s | #48 | turn | Final rehook: spookiest part |
| 48.8–51.3s | #49 | add information | Nolan quote reason |
| 51.3–59.9s | #50–#52 | deliver the conclusion | Nolan says CGI does not feel threatening → Visual proof ending beat → Closing fact card |

**Script** (local speech recognition, unchecked; trust on-screen subtitles for names and homophones)

| Time | Who | Line | Delivery |
|---|---|---|---|
| 0.0–2.0s | narration | You know this epic scene from Oppenheimer, | measured: rate fast (3.6 words/s), wide pitch movement |
| 2.0–6.5s | narration | Christopher Nolan wanted to drop a real bomb to film it because he doesn't believe in CGI at all, | measured: rate fast (4.2 words/s) |
| 6.5–16.1s | narration | but here's what's crazy This explosion is like fourth on the list of the wildest stunts he's ever pulled you remember an interstellar when Matthew McConahy drives through the cornfield chasing that dr | measured: rate fast (3.5 words/s), wide pitch movement |
| 16.1–22.0s | narration | Well fake corn don't sell Nolan spent $100,000 planning real corn in Canada 500 acres worth it when the film was finished, | measured: rate fast (3.9 words/s), wide pitch movement |
| 22.0–29.3s | narration | he harvested the remaining corn and sold it for profit for how about inception when Joseph Gordon Levis battling the bad guys in that spinning hallway, | measured: rate fast (3.6 words/s) |
| 29.3–31.7s | narration | it's one of the most epic scenes in movie history. | measured: rate fast (4.1 words/s), flatter than the other lines, lower than this speaker's other lines |
| 31.8–42.7s | narration | I thought they just had a camera on a rotating spindle turns out Nolan built the entire hallway in one giant rotating centrifuge and sent the real actors tumbling around he actually crashed the truck  | measured: rate fast (3.5 words/s), wide pitch movement |
| 42.7–46.2s | narration | he actually blew up the plane antenna tenant every one of his stunts, | measured: rate fast (3.7 words/s) |
| 46.2–50.7s | narration | Absolutely real, but here's the spookiest part, the real reason Nolan doesn't believe in CGI, | measured: rate fast (3.4 words/s), wide pitch movement, lower than this speaker's other lines |
| 50.7–53.9s | narration | he says it doesn't feel threatening enough when you watch it back. | measured: rate fast (3.8 words/s), wide pitch movement, lower than this speaker's other lines |

## Shot list

| # | Frame | Time | What it says | Picture | Camera | Made with |
|---|---|---|---|---|---|---|
| 1 | ![#1](shots/shot_001_first.jpg) | 0:00.0 · 0.3s | grab attention: Open on a familiar film scene with a direct … | Host full frame, leaning in, pointing at viewer | handheld shake | live action |
| 2 | ![#2](shots/shot_002_first.jpg) | 0:00.3 · 0.6s | grab attention: Name the scene | Oppenheimer Trinity test desert wide shot (film footage with… | smooth move | film / TV footage |
| 3 | ![#3](shots/shot_003_first.jpg) | 0:00.9 · 0.8s | grab attention: Show the payoff image immediately | Oppenheimer fireball explosion above host | smooth move | film / TV footage |
| 4 | ![#4](shots/shot_004_first.jpg) | 0:01.8 · 1.3s | set the scene: Name the director | Host with Christopher Nolan press photo inserted | smooth move | live action |
| 5 | ![#5](shots/shot_005_first.jpg) | 0:03.0 · 0.8s | grab attention: Claim: he wanted a real bomb | Behind-the-scenes shot of Nolan and crew on set, orange ligh… | smooth move | film / TV footage |
| 6 | ![#6](shots/shot_006_first.jpg) | 0:03.8 · 1.0s | grab attention: Repeat claim over proof | Desert test footage above host | smooth move | film / TV footage |
| 7 | ![#7](shots/shot_007_first.jpg) | 0:04.8 · 1.0s | add information: Give the reason (no CGI belief) | Host full frame | smooth move | live action |
| 8 | ![#8](shots/shot_008_first.jpg) | 0:05.8 · 0.7s | add information: Visual for CGI | Two CGI creature stills (Davy Jones, zombie-like face) above… | static | film / TV footage |
| 9 | ![#9](shots/shot_009_first.jpg) | 0:06.5 · 0.7s | add information: CGI example | Dwayne Johnson as Scorpion King CGI above host | smooth move | film / TV footage |
| 10 | ![#10](shots/shot_010_first.jpg) | 0:07.2 · 0.9s | turn: Re-hook: here is what is crazy | Host full frame, big gesture | smooth move | live action |
| 11 | ![#11](shots/shot_011_first.jpg) | 0:08.1 · 1.0s | add information: Frame the explosion as only 4th wildest | Orange explosion fireball above host | smooth move | film / TV footage |
| 12 | ![#12](shots/shot_012_first.jpg) | 0:09.1 · 0.7s | show evidence: Ranked list begins | Interstellar astronaut above host | smooth move | film / TV footage |
| 13 | ![#13](shots/shot_013_first.jpg) | 0:09.8 · 0.4s | show evidence: Next stunt | Dark Knight Batpod chase above host | smooth move | film / TV footage |
| 14 | ![#14](shots/shot_014_first.jpg) | 0:10.1 · 1.3s | show evidence | Batpod in tunnel above host | smooth move | film / TV footage |
| 15 | ![#15](shots/shot_015_first.jpg) | 0:11.4 · 0.5s | show evidence | Joker leaning from truck above host | smooth move | film / TV footage |
| 16 | ![#16](shots/shot_016_first.jpg) | 0:11.9 · 1.0s | grab attention: Rehook into Interstellar stunt as a question | Host full frame, question to viewer | handheld shake | live action |
| 17 | ![#17](shots/shot_017_first.jpg) | 0:12.9 · 0.7s | show evidence: Stunt example 1: real corn | Interstellar cornfield and drone above host | smooth move | film / TV footage |
| 18 | ![#18](shots/shot_018_first.jpg) | 0:13.6 · 0.7s | show evidence | McConaughey driving in car above host | handheld shake | film / TV footage |
| 19 | ![#19](shots/shot_019_first.jpg) | 0:14.3 · 1.8s | show evidence | Truck kicking up dust in cornfield above host | smooth move | film / TV footage |
| 20 | ![#20](shots/shot_020_first.jpg) | 0:16.1 · 1.2s | turn: Joke beat: fake corn does not sell | Host full frame | smooth move | live action |
| 21 | ![#21](shots/shot_021_first.jpg) | 0:17.3 · 0.7s | add information: Money detail | Green cornfield above host | smooth move | film / TV footage |
| 22 | ![#22](shots/shot_022_first.jpg) | 0:17.9 · 1.7s | add information: Cost number $100,000 | Aerial of field with people planting above host | smooth move | film / TV footage |
| 23 | ![#23](shots/shot_023_first.jpg) | 0:19.6 · 1.1s | add information | Close planting footage above host | smooth move | film / TV footage |
| 24 | ![#24](shots/shot_024_first.jpg) | 0:20.8 · 1.3s | add information: Scale number 500 acres | Host full frame | smooth move | live action |
| 25 | ![#25](shots/shot_025_first.jpg) | 0:22.0 · 1.0s | add information: Payoff of corn story | Dirt road with helicopter above host | smooth move | film / TV footage |
| 26 | ![#26](shots/shot_026_first.jpg) | 0:23.0 · 1.4s | add information: He sold the corn for profit | Harvester loading corn above host | smooth move | film / TV footage |
| 27 | ![#27](shots/shot_027_first.jpg) | 0:24.4 · 1.4s | add information | Corn field POV above host | smooth move | film / TV footage |
| 28 | ![#28](shots/shot_028_first.jpg) | 0:25.8 · 0.9s | grab attention: Rehook into Inception | Host full frame | smooth move | live action |
| 29 | ![#29](shots/shot_029_first.jpg) | 0:26.7 · 1.6s | show evidence: Stunt example 2 | Inception rotating hallway fight above host | smooth move | film / TV footage |
| 30 | ![#30](shots/shot_030_first.jpg) | 0:28.3 · 1.5s | show evidence | Inception hallway fight above host | smooth move | film / TV footage |
| 31 | ![#31](shots/shot_031_first.jpg) | 0:29.9 · 0.7s | show evidence | Inception hallway fight above host | smooth move | film / TV footage |
| 32 | ![#32](shots/shot_032_first.jpg) | 0:30.5 · 0.9s | show evidence | Inception hallway fight above host | static (subject moves) | film / TV footage |
| 33 | ![#33](shots/shot_033_first.jpg) | 0:31.4 · 0.4s | show evidence | Inception fight above host | smooth move | film / TV footage |
| 34 | ![#34](shots/shot_034_first.jpg) | 0:31.8 · 0.8s | turn: Viewer-voice assumption: camera on a spindle | Host full frame | smooth move | live action |
| 35 | ![#35](shots/shot_035_first.jpg) | 0:32.6 · 1.4s | add information: What viewers assume | Crew with camera on a rig above host | smooth move | film / TV footage |
| 36 | ![#36](shots/shot_036_first.jpg) | 0:34.0 · 1.2s | turn: Turns out reveal | Host full frame, eyes up | smooth move | live action |
| 37 | ![#37](shots/shot_037_first.jpg) | 0:35.2 · 0.6s | show evidence: Real set built | White architectural model of the hallway above host | smooth move | film / TV footage |
| 38 | ![#38](shots/shot_038_first.jpg) | 0:35.7 · 1.5s | show evidence | Scaffolding construction of the hallway above host | smooth move | film / TV footage |
| 39 | ![#39](shots/shot_039_first.jpg) | 0:37.2 · 1.8s | show evidence: Mechanism | Giant rotating centrifuge frame above host | smooth move | film / TV footage |
| 40 | ![#40](shots/shot_040_first.jpg) | 0:39.0 · 2.0s | show evidence | Inception hotel hallway actors above host | smooth move | film / TV footage |
| 41 | ![#41](shots/shot_041_first.jpg) | 0:41.0 · 0.7s | add information: List more stunts | Host full frame | smooth move | live action |
| 42 | ![#42](shots/shot_042_first.jpg) | 0:41.6 · 1.6s | show evidence: Stunt 3 | Dark Knight truck crash street above host | smooth move | film / TV footage |
| 43 | ![#43](shots/shot_043_first.jpg) | 0:43.3 · 1.8s | show evidence: Stunt 4 | Tenet 747 plane explosion at airport above host | smooth move | film / TV footage |
| 44 | ![#44](shots/shot_044_first.jpg) | 0:45.0 · 1.1s | add information: Summarize | Host full frame | smooth move | live action |
| 45 | ![#45](shots/shot_045_first.jpg) | 0:46.1 · 0.4s | show evidence | Joker as nurse in hospital above host | smooth move | film / TV footage |
| 46 | ![#46](shots/shot_046_first.jpg) | 0:46.5 · 0.3s | show evidence | Large explosion above host | smooth move | film / TV footage |
| 47 | ![#47](shots/shot_047_first.jpg) | 0:46.8 · 0.4s | show evidence | Dunkirk-style war scene above host | smooth move | film / TV footage |
| 48 | ![#48](shots/shot_048_first.jpg) | 0:47.2 · 1.5s | turn: Final rehook: spookiest part | Host full frame | smooth move | live action |
| 49 | ![#49](shots/shot_049_first.jpg) | 0:48.8 · 2.5s | add information: Nolan quote reason | Nolan in dark interview above host | handheld shake | film / TV footage |
| 50 | ![#50](shots/shot_050_first.jpg) | 0:51.3 · 2.7s | deliver the conclusion: Nolan says CGI does not feel threate… | Host full frame smiling | handheld shake | live action |
| 51 | ![#51](shots/shot_051_first.jpg) | 0:54.0 · 3.8s | deliver the conclusion: Visual proof ending beat | Full-frame Dark Knight hospital demolition, Joker in nurse c… | static (subject moves) | film / TV footage |
| 52 | ![#52](shots/shot_052_first.jpg) | 0:57.8 · 2.1s | deliver the conclusion: Closing fact card | Full-frame hospital explosion news-style still with caption … | static | film / TV footage |

## Cast, scenes and props

- **Visual style**: real-footage split-screen explainer: movie/news clips on top, host on bottom, warm studio light, yellow outlined captions

| Id | Name | Kind | Look | Role | Voice | Shots |
|---|---|---|---|---|---|---|
| A | Kane Kallaway | person | man in black baseball cap and black hoodie with small chest logo, home-studio background with shelves and warm LED light | host / narrator on camera | fast, upbeat, conversational male voice | #1–#50 |

- Character consistency: Kane Kallaway appear across multiple shots; lock an anchor image first and feed it as reference in later shots

**Scenes**

| Scene | Where | When | Set / light | Shots |
|---|---|---|---|---|
| S1 | home studio | n/a | dark shelves, warm key light, shallow depth | #1–#50 |

## Camera and lighting

- Framing: shot size close-up 100%; subject is a face (shot size from face height)
- Camera: moving camera (gimbal / handheld pan) 74%, handheld 26%; typical move push-in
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

- 25 subtitle lines (middle/top, up to 3 rows): yellow text, red outline, line height 3.5%; entrance: hard in×17, fade in×2; keywords change colour as they are spoken
- text label ×52: "epic scene", "from Oppenheim", "a real bomb", "to film it.", "at all.", "This explosion" …
- counter ×3: "229-1779+13", "229-1785+04", "229-1777+05"
- SFX hits on: cut ×1, subtitle in ×1
- Placed by spoken line ×3 (with new wording they follow the line, not the old second): counter "229-1779+13" → 0.6s after "You know this", counter "229-1785+04" → 0.8s after "wanted to drop", counter "229-1777+05" → 0.8s into "what's crazy."

<details class="ref"><summary>text timeline (80 rows)</summary>

| Time | Kind | Text | Style | In / out | SFX |
|---|---|---|---|---|---|
| 0.00–0.30s | subtitle | You know this | yellow text, red outline, line height 3.0% (about 59px) | hard out | — |
| 0.30–0.90s | text label | epic scene | yellow text, orange outline, line height 3.1% (about 60px) | hard in / hard out | — |
| 0.90–1.80s | counter | 229-1779+13 | black text, white outline, line height 1.7% (about 33px) | hard in / hard out | — |
| 0.90–1.80s | text label | from Oppenheimer? | yellow text, orange outline, line height 3.5% (about 68px) | hard in / hard out | — |
| 2.00–2.40s | subtitle | Christopher Nolan | yellow text, red outline, line height 3.5% (about 68px) | hard in | — |
| 2.50–3.00s | subtitle | wanted to drop | yellow text, red outline, line height 3.7% (about 70px) | hard in / hard out | — |
| 3.00–4.30s | text label | a real bomb | yellow text, red outline, line height 3.0% (about 57px) | hard in / hard out | — |
| 3.80–4.80s | counter | 229-1785+04 | black text, white outline, line height 1.7% (about 33px) | hard in / hard out | — |
| 4.30–4.80s | text label | to film it. | yellow text, orange outline, line height 3.0% (about 59px) | hard in / hard out | — |
| 4.80–6.10s | subtitle | in CGI | yellow text, red outline, keywords highlighted in black, line height 3.7% (about 70px) | shrink out (bounces / changes colour midway) | — |
| 6.50–6.70s | text label | at all. | yellow text, orange outline, line height 3.4% (about 66px) | hard in / hard out | — |
| 6.70–7.10s | subtitle | But here's | yellow text, red outline, line height 3.1% (about 60px) | fade in / hard out | — |
| 7.20–8.10s | subtitle | what's crazy. | yellow text, red outline, line height 3.8% (about 72px) | hard out | — |
| 8.00–9.10s | counter | 229-1777+05 | black text, white outline, line height 1.7% (about 33px) | pop / hard out | — |
| 8.00–9.00s | text label | This explosion is like | yellow text, orange outline, keywords highlighted in brown, line height 3.5% (about 68px) | type-on / fade out | — |
| 9.00–9.90s | text label | 4th on the list | yellow text, red outline, line height 2.8% (about 54px) | hard out | — |
| 9.50–9.60s | text label | VASA | grey text, line height 0.8% (about 15px) | hard in / hard out | — |
| 9.90–10.10s | text label | of the wildest | yellow text, orange outline, line height 2.7% (about 52px) | hard in / hard out | — |
| 10.50–11.90s | text label | he's ever pulled. | yellow text, red outline, grey box, line height 3.2% (about 61px) | hard in / hard out | — |
| 11.90–12.90s | subtitle | in Interstellar, | yellow text, red outline, line height 3.5% (about 68px) | hard in / hard out | — |
| 12.90–13.90s | text label | when Matthew McConaughey | yellow text, red outline, line height 3.8% (about 74px) | hard in | — |
| 13.90–14.40s | text label | drives through | yellow text, red outline, grey box, line height 3.6% (about 69px) | hard in / hard out | — |
| 14.40–14.90s | text label | the cornfields | yellow text, orange outline, line height 2.8% (about 54px) | hard in / fade out | — |
| 15.00–15.10s | text label | chasing | yellow text, orange outline, line height 4.1% (about 78px) | hard in / hard out | — |
| 15.30–16.10s | subtitle | Well fake corn | yellow text, red outline, line height 3.4% (about 66px) | hard in / hard out | — |
| 15.50–16.10s | text label | that drone? | yellow text, orange outline, line height 2.8% (about 54px) | hard in / hard out | — |
| 16.10–17.30s | subtitle | don't sell. | yellow text, red outline, line height 3.4% (about 65px) | hard out | — |
| 17.30–17.90s | text label | Nolan spent | yellow text, orange outline, line height 3.6% (about 69px) | hard in | — |
| 17.90–19.00s | text label | $100,000 | yellow text, orange outline, line height 3.0% (about 59px) | hard in / fade out | — |
| 19.00–19.60s | text label | planting real corn | yellow text, red outline, grey box, line height 3.0% (about 59px) | hard out | — |
| 20.00–20.80s | text label | in Canada. | yellow text, orange outline, line height 3.1% (about 59px) | hard out | — |
| 20.00–20.10s | text label | E | black text, line height 3.2% (about 61px) | hard in / hard out | — |
| 20.80–22.00s | subtitle | 500 acres worth. | yellow text, red outline, line height 3.6% (about 69px) | hard in / hard out | — |
| 22.00–22.40s | text label | When the film | yellow text, orange outline, line height 3.2% (about 61px) | hard in / hard out | — |
| 22.40–23.00s | text label | was finished, | yellow text, orange outline, keywords highlighted in black, line height 2.8% (about 54px) | hard in / hard out | — |
| 23.00–24.80s | text label | the remaining corn | yellow text, red outline, keywords highlighted in black, line height 3.4% (about 65px) | hard in / hard out | — |
| 24.80–25.80s | text label | for profit. | yellow text, orange outline, line height 3.5% (about 67px) | hard out | — |
| 25.80–26.10s | subtitle | Inception, | yellow text, red outline, line height 3.8% (about 72px) | hard in / hard out | — |
| 26.50–26.60s | text label | when Joseph | yellow text, orange outline, line height 3.4% (about 65px) | hard in / hard out | — |
| 26.70–27.20s | text label | Gordon-Levitt | yellow text, red outline, line height 3.2% (about 61px) | hard in / hard out | — |
| 27.20–27.60s | text label | is battling | yellow text, orange outline, line height 4.0% (about 76px) | hard out | — |
| 27.60–28.10s | text label | the bad guys | yellow text, orange outline, line height 3.7% (about 70px) | hard in / hard out | — |
| 28.30–29.40s | text label | in that spinning | yellow text, red outline, grey box, line height 3.8% (about 72px) | hard in / hard out | — |
| 29.40–29.90s | text label | hallway? | yellow text, orange outline, line height 3.6% (about 69px) | — | — |
| 30.00–30.90s | text label | most epic scenes | yellow text, orange outline, grey box, line height 2.8% (about 54px) | hard out | — |
| 30.90–31.80s | text label | in movie history. | yellow text, orange outline, grey box, line height 3.8% (about 74px) | hard in / hard out | — |
| 31.80–32.20s | subtitle | they just had a | yellow text, red outline, line height 3.2% (about 61px) | hard in / hard out | — |
| 32.50–32.60s | text label | camera | yellow text, orange outline, line height 2.3% (about 44px) | hard in / hard out | — |
| 33.00–33.20s | text label | on a rotating | yellow text, red outline, line height 3.7% (about 70px) | hard in / hard out | — |
| 33.20–33.60s | text label | spindle. | yellow text, red outline, line height 3.8% (about 74px) | hard in / hard out | — |
| 34.00–34.50s | subtitle | Turns out, | yellow text, red outline, line height 3.4% (about 66px) | hard in | — |
| 34.10–35.20s | subtitle | Nolan built | yellow text, red outline, line height 3.1% (about 60px) | hard out | — |
| 35.00–35.70s | text label | the entire hallway | yellow text, orange outline, keywords highlighted in brown, line height 3.5% (about 68px) | fade in / hard out | — |
| 36.00–36.60s | text label | in one giant | yellow text, red outline, line height 3.3% (about 64px) | fade out | — |
| 37.00–38.00s | text label | rotating | yellow text, orange outline, line height 3.8% (about 72px) | hard out | — |
| 38.00–38.10s | text label | centrifuge | yellow text, red outline, line height 3.9% (about 75px) | hard in / hard out | — |
| 38.40–38.70s | text label | and sent | yellow text, orange outline, line height 2.8% (about 54px) | pop / hard out | — |
| 39.00–40.00s | text label | the real actors | yellow text, orange outline, line height 2.9% (about 55px) | hard out | — |
| 40.00–41.00s | text label | tumbling around. | yellow text, orange outline, grey box, line height 3.2% (about 61px) | hard in / hard out | — |
| 41.00–41.60s | subtitle | He actually | yellow text, red outline, line height 3.8% (about 72px) | hard in / hard out | — |
| 41.50–42.50s | text label | crashed the truck | yellow text, orange outline, grey box, line height 2.7% (about 52px) | type-on / hard out | — |
| 42.50–43.30s | text label | in Dark Night. | yellow text, red outline, line height 3.6% (about 69px) | hard in / hard out | — |
| 43.30–44.00s | text label | He actually blew up | yellow text, red outline, line height 3.5% (about 68px) | hard in / hard out | — |
| 44.00–44.50s | text label | the plane | yellow text, orange outline, line height 3.6% (about 69px) | hard in | — |
| 44.50–45.00s | text label | in Tenet. | yellow text, red outline, line height 3.2% (about 61px) | hard in / hard out | — |
| 45.00–45.30s | subtitle | Every one | yellow text, red outline, line height 3.7% (about 70px) | hard in / hard out | — |
| 45.30–46.10s | subtitle | of his stunts are | yellow text, red outline, line height 3.1% (about 60px) | hard in / hard out | — |
| 46.00–46.10s | text label | DEHT | grey text, keywords highlighted in brown, line height 2.7% (about 52px) | hard in / hard out | — |
| 46.00–47.20s | text label | absolutely real. | yellow text, orange outline, grey box, line height 3.4% (about 65px) | slide in / hard out | — |
| 47.00–47.80s | subtitle | But here's | yellow text, red outline, line height 3.7% (about 70px) | fade in / hard out | — |
| 47.80–48.80s | subtitle | the spookiest part. | yellow text, red outline, line height 3.6% (about 69px) | hard in / hard out | — |
| 49.00–49.10s | text label | The real reason | yellow text, orange outline, grey box, line height 3.0% (about 57px) | hard in | — |
| 49.50–51.30s | text label | believe in CGI... | yellow text, orange outline, grey box, line height 3.7% (about 70px) | hard out | — |
| 51.50–51.60s | subtitle | He says it doesn't feel | yellow text, red outline, line height 3.5% (about 68px) | hard out | — |
| 52.00–53.00s | subtitle | threatening enough | yellow text, red outline, line height 3.5% (about 67px) | hard in / hard out | — |
| 53.00–54.00s | subtitle | when you watch it back. | yellow text, red outline, line height 3.1% (about 60px) | hard in / hard out | — |
| 54.00–55.30s | subtitle | And if you were wondering... | white text, line height 4.1% (about 78px) | hard in / hard out | — |
| 55.80–57.80s | subtitle | Yes. | white text, line height 4.3% (about 82px) | hard in / hard out | pop |
| 57.80–59.90s | subtitle | up a hospital for this scene ⏎ in The Da | white text, line height 3.9% (about 74px) | hard in | — |
| 57.80–59.90s | text label | Christopher Nolan really blew | white text, line height 3.0% (about 59px) | hard in | — |

</details>

| Time | Layer | Spoken line |
|---|---|---|
| 0.90s | counter "229-1779+13" | 0.6s after "You know this" |
| 3.80s | counter "229-1785+04" | 0.8s after "wanted to drop" |
| 8.00s | counter "229-1777+05" | 0.8s into "what's crazy." |

- Remake: import `packaging/subtitles.srt` into your editor and replace the words; styled version in `packaging/overlays.ass`

## Sound

**Voice**

- female-leaning
- Source: TTS voice-over
- Remake: TTS voice-over: CapCut text-to-speech or another TTS tool, with a similar voice and pace

**Music**

- Tempo: 118 BPM; F major; ending: cut off hard
- Source: to confirm
- Remake: The original track leans stock library music: search a library by BPM / mood / key for a similar track, or generate a royalty-free track in a similar style with AI

**Sound effects** (2)

| Sound | Listen | Type | Times used | At | On screen |
|---|---|---|---|---|---|
| F1 | [listen](sfx/sfx_01.wav) | pop | 1 | 5.8s | cut |
| F2 | [listen](sfx/sfx_02.wav) | pop | 1 | 55.8s | subtitle "Yes." appears |

- Remake: play each sound, find a similar one in your editor's library and place it at the times under “At”

**Listen to the tracks**

- voice: [stems/vocals.wav](stems/vocals.wav)
- music: [stems/music.wav](stems/music.wav)

<details class="ref"><summary>Sound measurements and evidence</summary>

![audio](audio.png)

- Loudness -16.6 dBFS, peak -0.8 dBFS
- sound runs across cuts, laid in post as one bed (background changes 7.8dB at cuts vs 5.7dB within shots)
- Voice on 72% of the duration, pitch about 206.1Hz
- Voice source: TTS voice-over (TTS voice-over 64%, human recording 27%, native dialogue from the AI video model 9%)
  - Voice and background sound run across cuts: the voice-over was laid on separately in post (TTS or a human voice-over)
- tempo may also be 58.7/234.9 BPM; music on 57% of the duration (1.5–59.0s); section changes at 4.0s, 12.0s, 19.5s, 52.0s; 20% of cuts land on a beat (chance: about 16%)
- Music source: to confirm (stock library music 63%, well-known song 23%, AI-generated music 13%)
  - The music is a bed under the picture: in a regular video the bed usually comes from a stock library (prior)
  - The voice is speech / narration, not singing (sustained-pitch ratio 0.10): a regular "voice-over + music bed" video
  - The music is hard-cut at the end (still at full level when the video stops): typical of a trimmed existing track
  - Nothing about this track beyond the format prior and weak cues like the ending (no source heard, no platform music tag): source to confirm; an AI-generated bed cannot be told from a library bed here
  - How to confirm: Check the music tag on the original Douyin / Xiaohongshu / TikTok post: a song title → existing track; "original sound - @creator" → uploaded by the creator (for music videos, usually an AI song)
  - How to confirm: Run it through Shazam / ACRCloud or another song-ID service: a hit means an existing song

</details>

## Open questions

- Shot #2 (0.3–0.9s): film / TV footage rests on a single image reader (the tools cannot measure this class): film / TV footage is easily confused with AI dramas and self-shot footage, take another look
- Shot #3 (0.9–1.8s): film / TV footage rests on a single image reader (the tools cannot measure this class): film / TV footage is easily confused with AI dramas and self-shot footage, take another look
- Shot #4 (1.8–3.0s): Live action or AI, to confirm: the platform transcode erased the noise cues; this shot carries no 24fps-source duplicate frames, but the file is not native 30fps throughout, needs an image reader
- Shot #5 (3.0–3.8s): film / TV footage rests on a single image reader (the tools cannot measure this class): film / TV footage is easily confused with AI dramas and self-shot footage, take another look
- Shot #6 (3.8–4.8s): film / TV footage rests on a single image reader (the tools cannot measure this class): film / TV footage is easily confused with AI dramas and self-shot footage, take another look
- Shot #8 (5.8–6.5s): film / TV footage rests on a single image reader (the tools cannot measure this class): film / TV footage is easily confused with AI dramas and self-shot footage, take another look
- Shot #9 (6.5–7.2s): film / TV footage rests on a single image reader (the tools cannot measure this class): film / TV footage is easily confused with AI dramas and self-shot footage, take another look
- Shot #11 (8.1–9.1s): film / TV footage rests on a single image reader (the tools cannot measure this class): film / TV footage is easily confused with AI dramas and self-shot footage, take another look
- Shot #12 (9.1–9.8s): film / TV footage rests on a single image reader (the tools cannot measure this class): film / TV footage is easily confused with AI dramas and self-shot footage, take another look
- Shot #13 (9.8–10.1s): film / TV footage rests on a single image reader (the tools cannot measure this class): film / TV footage is easily confused with AI dramas and self-shot footage, take another look
- Shot #14 (10.1–11.4s): film / TV footage rests on a single image reader (the tools cannot measure this class): film / TV footage is easily confused with AI dramas and self-shot footage, take another look
- Shot #15 (11.4–11.9s): film / TV footage rests on a single image reader (the tools cannot measure this class): film / TV footage is easily confused with AI dramas and self-shot footage, take another look
- Shot #17 (12.9–13.6s): film / TV footage rests on a single image reader (the tools cannot measure this class): film / TV footage is easily confused with AI dramas and self-shot footage, take another look
- Shot #18 (13.6–14.3s): film / TV footage rests on a single image reader (the tools cannot measure this class): film / TV footage is easily confused with AI dramas and self-shot footage, take another look
- Shot #19 (14.3–16.1s): film / TV footage rests on a single image reader (the tools cannot measure this class): film / TV footage is easily confused with AI dramas and self-shot footage, take another look
- Shot #21 (17.3–17.9s): film / TV footage rests on a single image reader (the tools cannot measure this class): film / TV footage is easily confused with AI dramas and self-shot footage, take another look
- Shot #22 (17.9–19.6s): film / TV footage rests on a single image reader (the tools cannot measure this class): film / TV footage is easily confused with AI dramas and self-shot footage, take another look
- Shot #23 (19.6–20.8s): film / TV footage rests on a single image reader (the tools cannot measure this class): film / TV footage is easily confused with AI dramas and self-shot footage, take another look
- Shot #25 (22.0–23.0s): film / TV footage rests on a single image reader (the tools cannot measure this class): film / TV footage is easily confused with AI dramas and self-shot footage, take another look
- Shot #26 (23.0–24.4s): film / TV footage rests on a single image reader (the tools cannot measure this class): film / TV footage is easily confused with AI dramas and self-shot footage, take another look
- Shot #27 (24.4–25.8s): film / TV footage rests on a single image reader (the tools cannot measure this class): film / TV footage is easily confused with AI dramas and self-shot footage, take another look
- Shot #29 (26.7–28.3s): film / TV footage rests on a single image reader (the tools cannot measure this class): film / TV footage is easily confused with AI dramas and self-shot footage, take another look
- Shot #30 (28.3–29.9s): film / TV footage rests on a single image reader (the tools cannot measure this class): film / TV footage is easily confused with AI dramas and self-shot footage, take another look
- Shot #31 (29.9–30.5s): film / TV footage rests on a single image reader (the tools cannot measure this class): film / TV footage is easily confused with AI dramas and self-shot footage, take another look
- Shot #32 (30.5–31.4s): film / TV footage rests on a single image reader (the tools cannot measure this class): film / TV footage is easily confused with AI dramas and self-shot footage, take another look
- Shot #33 (31.4–31.8s): film / TV footage rests on a single image reader (the tools cannot measure this class): film / TV footage is easily confused with AI dramas and self-shot footage, take another look
- Shot #35 (32.6–34.0s): film / TV footage rests on a single image reader (the tools cannot measure this class): film / TV footage is easily confused with AI dramas and self-shot footage, take another look
- Shot #37 (35.2–35.7s): film / TV footage rests on a single image reader (the tools cannot measure this class): film / TV footage is easily confused with AI dramas and self-shot footage, take another look
- Shot #38 (35.7–37.2s): film / TV footage rests on a single image reader (the tools cannot measure this class): film / TV footage is easily confused with AI dramas and self-shot footage, take another look
- Shot #39 (37.2–39.0s): film / TV footage rests on a single image reader (the tools cannot measure this class): film / TV footage is easily confused with AI dramas and self-shot footage, take another look
- Shot #40 (39.0–41.0s): film / TV footage rests on a single image reader (the tools cannot measure this class): film / TV footage is easily confused with AI dramas and self-shot footage, take another look
- Shot #42 (41.6–43.3s): film / TV footage rests on a single image reader (the tools cannot measure this class): film / TV footage is easily confused with AI dramas and self-shot footage, take another look
- Shot #43 (43.3–45.0s): film / TV footage rests on a single image reader (the tools cannot measure this class): film / TV footage is easily confused with AI dramas and self-shot footage, take another look
- Shot #45 (46.1–46.5s): film / TV footage rests on a single image reader (the tools cannot measure this class): film / TV footage is easily confused with AI dramas and self-shot footage, take another look
- Shot #46 (46.5–46.8s): film / TV footage rests on a single image reader (the tools cannot measure this class): film / TV footage is easily confused with AI dramas and self-shot footage, take another look
- Shot #47 (46.8–47.2s): film / TV footage rests on a single image reader (the tools cannot measure this class): film / TV footage is easily confused with AI dramas and self-shot footage, take another look
- Shot #49 (48.8–51.3s): film / TV footage rests on a single image reader (the tools cannot measure this class): film / TV footage is easily confused with AI dramas and self-shot footage, take another look
- Shot #51 (54.0–57.8s): film / TV footage rests on a single image reader (the tools cannot measure this class): film / TV footage is easily confused with AI dramas and self-shot footage, take another look
- Shot #52 (57.8–59.9s): film / TV footage rests on a single image reader (the tools cannot measure this class): film / TV footage is easily confused with AI dramas and self-shot footage, take another look
- No AI listened to the soundtrack (the review covered the picture only): real voice versus TTS is inferred from the waveform; the effects were found on the separated effects track and their types are estimated from the sound. Play the stems and each effect under “Sound” to check
- music source to confirm: most likely stock library music (63%); how to check is under “Sound”

# Part two · Remake plan

## Remake it yourself: do it in this order

Copy the method and the rhythm, not the pictures: keep what each part does and fill it with your own content and material.

This is a film commentary / film-clip montage. Do the steps in this order; the detail for each is in the matching subsection below. 27% of the time is a talking head; its steps are included.

1. **Write the content**: write yours in the same 24 steps as the original (narrative line under “Content and structure”)
2. **Collect material**: the real material in the picture (live footage, clip from a film / series) needs the original files, listed under “What to prepare”; one reference image per recurring character to lock appearance across shots: Kane Kallaway
3. **Shoot**: phone held vertical, mostly close-up; light: three-quarter key + fill (standard set-up) — key from the front-side of the subject, fill light or bounce board on the other side lifting the shadows, key: LED + softbox / umbrella, 45° to the front-side, a little above eye level; grade: natural (close to the original colours) (setups under “Shoot”)
4. **Voice**: the original is TTS voice-over; record it yourself or use TTS; 10 lines with their pace in the script table under “Sound”; delivery per “Acting and emotion”
5. **Edit**: follow the order and lengths in the shot list; the original has 52 shots at 1.1s each; 6 transitions under “Edit”
6. **Subtitles and styled text**: import `packaging/subtitles.srt` and replace the words; timing and style under “Packaging layer”
7. **Music**: find a track at the same tempo and mood (source: to confirm, about 118 BPM, F major)
8. **Sound effects**: 2; place similar ones from a library at the times under “Sound”
9. **Put it together and compare**: hand the shots you made to the agent; it places them on the original timeline, keeps the original where yours are missing, and renders a side-by-side comparison with the original

### What to prepare

- Real files shown in the picture (screenshots, photos, recordings; get the originals):
  - **clip from a film / series** (whole frame): shots #2, #3, #5, #6, #8, #9, #11–#15, #17–#19, #21–#23, #25–#27, #29–#33, #35, #37–#40, #42, #43, #45–#47, #49, #51, #52, 44.0s in all

### Shoot

Shoot every shot of one scene before moving to the next; within a scene, shoot the wider sizes first and the close-ups last so the lighting is set only once. Leave about 1s of handle at both ends of every take.

**S1**: shots #1, #4, #7, #10, #16, #20, #24, #28, #34, #36, #41, #44, #48, #50 (15.89s on screen); home studio, dark shelves, warm key light, shallow depth
- Lighting: single side key, very little fill (high contrast), key light frame right, warm (about 3000–4000K)
- Setup close-up · handheld · pan / track/push-in: shots #1, #16, #50, 4.05s on screen, shoot about 10.0s
- Setup close-up · moving camera (gimbal / handheld pan) · pan / track/pull-out/push-in/static: shots #4, #7, #10, #20, #24, #28, #34, #36, #41, #44, #48, 11.84s on screen, shoot about 33.8s

### Film / TV source

- These shots are cut from existing films or series: find the same clips in the source and cut them; rights belong to the studio and commercial use needs a licence. Without the source, shoot them yourself with the same shot size, camera setup and lighting, or approximate them with AI

- 0.3–1.8s 2 shots
- 3.0–4.8s 2 shots
- 5.8–7.2s 2 shots
- 8.1–11.9s 5 shots
- 12.9–16.1s 3 shots
- 17.3–20.8s 3 shots
- 22.0–25.8s 3 shots
- 26.7–31.8s 5 shots
- 32.6–34.0s 1 shot
- 35.2–41.0s 4 shots
- 41.6–45.0s 2 shots
- 46.1–47.2s 3 shots
- 48.8–51.3s 1 shot
- 54.0–59.9s 2 shots

### Acting and emotion

In a prompt, describe the visible expression and movement rather than words like “happy” or “sad”, and keep it smaller rather than bigger (strong emotion words tend to give mask faces and forced smiles); get the expression right in the first frame; for shots with lines, make the voice with its delivery first and let the picture act to it. For generated shots the Face and Movement below are already in the generation-unit prompts.

<details class="ref"><summary>all 50 shots</summary>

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
| #20 | Kane Kallaway (host) | animated, conversati (medium) | eyes to camera, raised eyebrows, open-mouth emphasis | hand gestures, slight lean in | — | actor plays it |
| #21 | Kane Kallaway (host) | animated, conversati (medium) | eyes to camera, raised eyebrows, open-mouth emphasis | hand gestures, slight lean in | — | actor plays it |
| #22 | Kane Kallaway (host) | animated, conversati (medium) | eyes to camera, raised eyebrows, open-mouth emphasis | hand gestures, slight lean in | — | actor plays it |
| #23 | Kane Kallaway (host) | animated, conversati (medium) | eyes to camera, raised eyebrows, open-mouth emphasis | hand gestures, slight lean in | — | actor plays it |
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

</details>

- **actor plays it**: Filmed: hand the face, movement and delivery to the actor as direction, and rehearse the pauses and tone against the original once

### Edit

- Cut in the order and lengths of the shot list
- Approach: fast cuts between full host and split b-roll roughly every sentence; yellow captions with orange outline and highlighted keywords
- Rhythm: 51.1 cuts per minute, 1.14s average live-action shot; 3 camera set-up(s) / location(s); 0 jump cut(s) and 0 punch-in(s) within the same set-up; inserts (screenshots / screen recordings / cards / stock) take 74%; transitions cut×45, jump cut×6

## Appendix

### Shot by shot

Each shot has two parts: what is visible on screen, and how the tools infer it was made (with the basis); remake prompts last. Folded by default.

<details class="ref"><summary>#1 00:00.000–00:00.334 · live action + code / editor overlays (text labels); brings in real material (live footage)</summary>

![shot_001](shots/shot_001.jpg)

**Visible on screen** (check against the frames)
- Picture: Host full frame, leaning in, pointing at viewer
- Acting: animated, conversati (medium) · eyes to camera, raised eyebrows, open-mouth emphasis
- Camera / lighting: close-up; handheld; single side key, very little fill (high contrast); key light frame right (side light); lighting ratio about 2.9:1 (1.5 stops); soft light (wide lit-to-shadow ramp)
- Text track (text/middle): You know this
- [AI assistant review] Full-frame real person on camera in a home-studio setup (black cap and hoodie, shelves and warm lights behind), natural micro-movement and hand gestures; not an AI avatar or generated clip

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: live action 72%, AI-generated video 10%, AI avatar (talking head) 6% (fused_agent)
- Material: the user's real material: live footage
- Basis (tool measurements, not necessarily visible to the eye):
  - Low-light shot: 59% of the frame is near-black but grainy (not a solid fill), flat blocks cover only 9% of the lit part, and there is a face: the flat blocks / small palette come from crushed shadows, not counted as rendered texture
  - Photographic texture: noise σ=0.07, 52 colours, 38% flat blocks

- Remake: Source is live action: reshoot per the shooting plan (shot size / camera setup / lighting); run rea-video plan --mode ai to remake with AI instead; real material the user must supply: live footage (whole frame)

</details>

<details class="ref"><summary>#2 00:00.334–00:00.918 · film / TV footage + code / editor overlays (text labels); brings in real material (clip from a film / series)</summary>

![shot_002](shots/shot_002.jpg)

**Visible on screen** (check against the frames)
- Picture: Oppenheimer Trinity test desert wide shot (film footage with edge-code stamp) above host
- Acting: animated, conversati (medium) · eyes to camera, raised eyebrows, open-mouth emphasis
- Framing / light: medium close-up; centred; camera pan / track; key light frame right (side light); soft light (wide lit-to-shadow ramp); neutral tone
- Text track (text/middle): epic scene
- [AI assistant review] Top half is borrowed film, news or stock footage (recognizable movie scenes, press photos, production stills) stacked over the host on camera in the bottom half; no AI artifacts (stable faces, real texts and objects)

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: film / TV footage 49%, live action 23%, AI-generated video 12% (fused_agent)
- ⚠️ To confirm: film / TV footage rests on a single image reader (the tools cannot measure this class): film / TV footage is easily confused with AI dramas and self-shot footage, take another look
- Material: film / TV source (rights belong to the studio): clip from a film / series
- Basis (tool measurements, not necessarily visible to the eye):
  - Low-light shot: 25% of the frame is near-black but grainy (not a solid fill), flat blocks cover only 7% of the lit part, and there is a face: the flat blocks / small palette come from crushed shadows, not counted as rendered texture
  - Photographic texture: noise σ=0.21, 107 colours, 15% flat blocks
  - Platform transcode (YouTube) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: Film / TV footage: the picture is cut from an existing film, series or short drama; a remake has to find the same clip in the source and cut it (rights belong to the studio, commercial use needs a licence); without the source, shoot it yourself with the same shot size, camera setup and lighting, or approximate it with AI; real material the user must supply: clip from a film / series (whole frame)

</details>

<details class="ref"><summary>#3 00:00.918–00:01.752 · film / TV footage + code / editor overlays (text labels, title); brings in real material (clip from a film / series)</summary>

![shot_003](shots/shot_003.jpg)

**Visible on screen** (check against the frames)
- Picture: Oppenheimer fireball explosion above host
- Acting: animated, conversati (medium) · eyes to camera, raised eyebrows, open-mouth emphasis
- Framing / light: medium close-up; centred; key light frame right (side light); soft light (wide lit-to-shadow ramp); warm tone
- Text track (text/middle): from Oppenheimer?
- Text track (title/top): 229-1779+13 / 229-1780+09
- [AI assistant review] Top half is borrowed film, news or stock footage (recognizable movie scenes, press photos, production stills) stacked over the host on camera in the bottom half; no AI artifacts (stable faces, real texts and objects)

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: film / TV footage 49%, live action 23%, AI-generated video 12% (fused_agent)
- ⚠️ To confirm: film / TV footage rests on a single image reader (the tools cannot measure this class): film / TV footage is easily confused with AI dramas and self-shot footage, take another look
- Material: film / TV source (rights belong to the studio): clip from a film / series
- Basis (tool measurements, not necessarily visible to the eye):
  - Low-light shot: 24% of the frame is near-black but grainy (not a solid fill), flat blocks cover only 6% of the lit part, and there is a face: the flat blocks / small palette come from crushed shadows, not counted as rendered texture
  - Photographic texture: noise σ=0.19, 176 colours, 14% flat blocks
  - Platform transcode (YouTube) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: Film / TV footage: the picture is cut from an existing film, series or short drama; a remake has to find the same clip in the source and cut it (rights belong to the studio, commercial use needs a licence); without the source, shoot it yourself with the same shot size, camera setup and lighting, or approximate it with AI; real material the user must supply: clip from a film / series (whole frame)

</details>

<details class="ref"><summary>#4 00:01.752–00:03.045 · live action + code / editor overlays (subtitles, text labels); brings in real material (live footage)</summary>

![shot_004](shots/shot_004.jpg)

**Visible on screen** (check against the frames)
- Picture: Host with Christopher Nolan press photo inserted
- Acting: animated, conversati (medium) · eyes to camera, raised eyebrows, open-mouth emphasis
- Camera / lighting: close-up; moving camera (gimbal / handheld pan); three-quarter key + fill (standard set-up); key light frame right, three-quarter front; lighting ratio about 1.4:1 (0.5 stops); soft light (wide lit-to-shadow ramp)
- Text track (subtitle/middle): Christopher Nolan / wanted to drop
- Text track (text/middle): a real bomb
- [AI assistant review] Host on camera, with a press photo inserted bottom-left; real footage plus a still

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: live action 66%, film / TV footage 13%, AI-generated video 5% (fused_agent)
- ⚠️ To confirm: Live action or AI, to confirm: the platform transcode erased the noise cues; this shot carries no 24fps-source duplicate frames, but the file is not native 30fps throughout, needs an image reader
- Material: the user's real material: live footage
- Basis (tool measurements, not necessarily visible to the eye):
  - Low-light shot: 58% of the frame is near-black but grainy (not a solid fill), flat blocks cover only 8% of the lit part, and there is a face: the flat blocks / small palette come from crushed shadows, not counted as rendered texture
  - Photographic texture: noise σ=0.08, 58 colours, 39% flat blocks
  - Platform transcode (YouTube) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: Source is live action: reshoot per the shooting plan (shot size / camera setup / lighting); run rea-video plan --mode ai to remake with AI instead; real material the user must supply: live footage (whole frame)

</details>

<details class="ref"><summary>#5 00:03.045–00:03.795 · film / TV footage + code / editor overlays (text labels); brings in real material (clip from a film / series)</summary>

![shot_005](shots/shot_005.jpg)

**Visible on screen** (check against the frames)
- Picture: Behind-the-scenes shot of Nolan and crew on set, orange light, above host
- Acting: animated, conversati (medium) · eyes to camera, raised eyebrows, open-mouth emphasis
- Framing / light: medium close-up; centred; camera push-in; key light frontal (from the camera side; both sides of the subject about equally bright); hard light (sharp shadow edge); neutral tone
- Text track (text/middle): a real bomb
- [AI assistant review] Top half is borrowed film, news or stock footage (recognizable movie scenes, press photos, production stills) stacked over the host on camera in the bottom half; no AI artifacts (stable faces, real texts and objects)

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: film / TV footage 49%, live action 23%, AI-generated video 12% (fused_agent)
- ⚠️ To confirm: film / TV footage rests on a single image reader (the tools cannot measure this class): film / TV footage is easily confused with AI dramas and self-shot footage, take another look
- Material: film / TV source (rights belong to the studio): clip from a film / series
- Basis (tool measurements, not necessarily visible to the eye):
  - Low-light shot: 57% of the frame is near-black but grainy (not a solid fill), flat blocks cover only 17% of the lit part, and there is a face: the flat blocks / small palette come from crushed shadows, not counted as rendered texture
  - A face covers 8% of the frame and appears in 100% of sampled frames: a close-up of a person, flat colour blocks mostly come from walls / clothing, rendered-texture cues down-weighted
  - Photographic texture: noise σ=0.10, 120 colours, 33% flat blocks
  - Platform transcode (YouTube) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: Film / TV footage: the picture is cut from an existing film, series or short drama; a remake has to find the same clip in the source and cut it (rights belong to the studio, commercial use needs a licence); without the source, shoot it yourself with the same shot size, camera setup and lighting, or approximate it with AI; real material the user must supply: clip from a film / series (whole frame)

</details>

<details class="ref"><summary>#6 00:03.795–00:04.796 · film / TV footage + code / editor overlays (subtitles, title); brings in real material (clip from a film / series)</summary>

![shot_006](shots/shot_006.jpg)

**Visible on screen** (check against the frames)
- Picture: Desert test footage above host
- Acting: animated, conversati (medium) · eyes to camera, raised eyebrows, open-mouth emphasis
- Framing / light: medium close-up; centred; camera pan / track; key light frontal (from the camera side; both sides of the subject about equally bright); soft light (almost no lit / shadow edge); neutral tone
- Text track (subtitle/middle): a real bomb / to film it.
- Text track (title/top): 229-1784+08 / 229-1785+04
- [AI assistant review] Top half is borrowed film, news or stock footage (recognizable movie scenes, press photos, production stills) stacked over the host on camera in the bottom half; no AI artifacts (stable faces, real texts and objects)

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: film / TV footage 48%, live action 22%, AI-generated video 11% (fused_agent)
- ⚠️ To confirm: film / TV footage rests on a single image reader (the tools cannot measure this class): film / TV footage is easily confused with AI dramas and self-shot footage, take another look
- Material: film / TV source (rights belong to the studio): clip from a film / series
- Basis (tool measurements, not necessarily visible to the eye):
  - Low-light shot: 25% of the frame is near-black but grainy (not a solid fill), flat blocks cover only 13% of the lit part, and there is a face: the flat blocks / small palette come from crushed shadows, not counted as rendered texture
  - Photographic texture: noise σ=0.13, 92 colours, 21% flat blocks
  - Platform transcode (YouTube) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: Film / TV footage: the picture is cut from an existing film, series or short drama; a remake has to find the same clip in the source and cut it (rights belong to the studio, commercial use needs a licence); without the source, shoot it yourself with the same shot size, camera setup and lighting, or approximate it with AI; real material the user must supply: clip from a film / series (whole frame)

</details>

<details class="ref"><summary>#7 00:04.796–00:05.756 · live action + code / editor overlays (subtitles); brings in real material (live footage)</summary>

![shot_007](shots/shot_007.jpg)

**Visible on screen** (check against the frames)
- Picture: Host full frame
- Acting: animated, conversati (medium) · eyes to camera, raised eyebrows, open-mouth emphasis
- Camera / lighting: close-up; moving camera (gimbal / handheld pan); three-quarter key + fill (standard set-up); key light frame right, three-quarter front; lighting ratio about 1.6:1 (0.7 stops); soft light (wide lit-to-shadow ramp)
- Text track (subtitle/middle): doesn't believe / in CGI
- [AI assistant review] Full-frame real person on camera in a home-studio setup (black cap and hoodie, shelves and warm lights behind), natural micro-movement and hand gestures; not an AI avatar or generated clip

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: live action 72%, AI-generated video 11%, AI avatar (talking head) 6% (fused_agent)
- Material: the user's real material: live footage
- Basis (tool measurements, not necessarily visible to the eye):
  - Low-light shot: 61% of the frame is near-black but grainy (not a solid fill), flat blocks cover only 9% of the lit part, and there is a face: the flat blocks / small palette come from crushed shadows, not counted as rendered texture
  - Photographic texture: noise σ=0.05, 50 colours, 42% flat blocks
  - Platform transcode (YouTube) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: Source is live action: reshoot per the shooting plan (shot size / camera setup / lighting); run rea-video plan --mode ai to remake with AI instead; real material the user must supply: live footage (whole frame)

</details>

<details class="ref"><summary>#8 00:05.756–00:06.465 · film / TV footage + code / editor overlays (text labels, static graphics); brings in real material (clip from a film / series)</summary>

![shot_008](shots/shot_008.jpg)

**Visible on screen** (check against the frames)
- Picture: Two CGI creature stills (Davy Jones, zombie-like face) above host
- Acting: animated, conversati (medium) · eyes to camera, raised eyebrows, open-mouth emphasis
- Framing / light: close-up; centred; key light frame right, three-quarter front; soft light (wide lit-to-shadow ramp); neutral tone
- Text track (text/middle): in CGI
- [AI assistant review] Top half is borrowed film, news or stock footage (recognizable movie scenes, press photos, production stills) stacked over the host on camera in the bottom half; no AI artifacts (stable faces, real texts and objects)

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: film / TV footage 50%, live action 23%, AI-generated video 12% (fused_agent)
- ⚠️ To confirm: film / TV footage rests on a single image reader (the tools cannot measure this class): film / TV footage is easily confused with AI dramas and self-shot footage, take another look
- Material: film / TV source (rights belong to the studio): clip from a film / series
- Basis (tool measurements, not necessarily visible to the eye):
  - Low-light shot: 35% of the frame is near-black but grainy (not a solid fill), flat blocks cover only 7% of the lit part, and there is a face: the flat blocks / small palette come from crushed shadows, not counted as rendered texture
  - Photographic texture: noise σ=0.23, 169 colours, 18% flat blocks
  - Platform transcode (YouTube) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content
  - 100% of sampled frames show a frontal face on a fixed camera, voice on the audio track

- Remake: Film / TV footage: the picture is cut from an existing film, series or short drama; a remake has to find the same clip in the source and cut it (rights belong to the studio, commercial use needs a licence); without the source, shoot it yourself with the same shot size, camera setup and lighting, or approximate it with AI; real material the user must supply: clip from a film / series (whole frame)

</details>

<details class="ref"><summary>#9 00:06.465–00:07.174 · film / TV footage + code / editor overlays (text labels); brings in real material (clip from a film / series)</summary>

![shot_009](shots/shot_009.jpg)

**Visible on screen** (check against the frames)
- Picture: Dwayne Johnson as Scorpion King CGI above host
- Acting: animated, conversati (medium) · eyes to camera, raised eyebrows, open-mouth emphasis
- Framing / light: medium close-up; centred; key light frame right, three-quarter front; soft light (wide lit-to-shadow ramp); neutral tone
- Text track (text/middle): at all.
- Text track (text/middle): But here's
- [AI assistant review] Top half is borrowed film, news or stock footage (recognizable movie scenes, press photos, production stills) stacked over the host on camera in the bottom half; no AI artifacts (stable faces, real texts and objects)

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: film / TV footage 50%, live action 23%, AI-generated video 12% (fused_agent)
- ⚠️ To confirm: film / TV footage rests on a single image reader (the tools cannot measure this class): film / TV footage is easily confused with AI dramas and self-shot footage, take another look
- Material: film / TV source (rights belong to the studio): clip from a film / series
- Basis (tool measurements, not necessarily visible to the eye):
  - Low-light shot: 36% of the frame is near-black but grainy (not a solid fill), flat blocks cover only 2% of the lit part, and there is a face: the flat blocks / small palette come from crushed shadows, not counted as rendered texture
  - Photographic texture: noise σ=0.20, 102 colours, 18% flat blocks
  - Platform transcode (YouTube) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: Film / TV footage: the picture is cut from an existing film, series or short drama; a remake has to find the same clip in the source and cut it (rights belong to the studio, commercial use needs a licence); without the source, shoot it yourself with the same shot size, camera setup and lighting, or approximate it with AI; real material the user must supply: clip from a film / series (whole frame)

</details>

<details class="ref"><summary>#10 00:07.174–00:08.091 · live action + code / editor overlays (text labels, title); brings in real material (live footage)</summary>

![shot_010](shots/shot_010.jpg)

**Visible on screen** (check against the frames)
- Picture: Host full frame, big gesture
- Acting: animated, conversati (medium) · eyes to camera, raised eyebrows, open-mouth emphasis
- Camera / lighting: close-up; moving camera (gimbal / handheld pan); three-quarter key + fill (standard set-up); key light frame right, three-quarter front; lighting ratio about 1.7:1 (0.7 stops); soft light (wide lit-to-shadow ramp)
- Text track (text/middle): what's crazy.
- Text track (text/middle): This explosion is like
- Text track (title/top): 229-1777+05
- [AI assistant review] Full-frame real person on camera in a home-studio setup (black cap and hoodie, shelves and warm lights behind), natural micro-movement and hand gestures; not an AI avatar or generated clip

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: live action 72%, AI-generated video 11%, AI avatar (talking head) 6% (fused_agent)
- Material: the user's real material: live footage
- Basis (tool measurements, not necessarily visible to the eye):
  - Low-light shot: 64% of the frame is near-black but grainy (not a solid fill), flat blocks cover only 10% of the lit part, and there is a face: the flat blocks / small palette come from crushed shadows, not counted as rendered texture
  - Photographic texture: noise σ=0.04, 44 colours, 44% flat blocks
  - Platform transcode (YouTube) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: Source is live action: reshoot per the shooting plan (shot size / camera setup / lighting); run rea-video plan --mode ai to remake with AI instead; real material the user must supply: live footage (whole frame)

</details>

<details class="ref"><summary>#11 00:08.091–00:09.051 · film / TV footage + code / editor overlays (subtitles, title); brings in real material (clip from a film / series)</summary>

![shot_011](shots/shot_011.jpg)

**Visible on screen** (check against the frames)
- Picture: Orange explosion fireball above host
- Acting: animated, conversati (medium) · eyes to camera, raised eyebrows, open-mouth emphasis
- Framing / light: medium close-up; centred; camera push-in; key light frontal (from the camera side; both sides of the subject about equally bright); soft light (wide lit-to-shadow ramp); warm tone
- Text track (subtitle/middle): This explosion is like / 4th on the list
- Text track (title/top): 229-1778+01
- [AI assistant review] Top half is borrowed film, news or stock footage (recognizable movie scenes, press photos, production stills) stacked over the host on camera in the bottom half; no AI artifacts (stable faces, real texts and objects)

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: film / TV footage 51%, live action 24%, AI-generated video 12% (fused_agent)
- ⚠️ To confirm: film / TV footage rests on a single image reader (the tools cannot measure this class): film / TV footage is easily confused with AI dramas and self-shot footage, take another look
- Material: film / TV source (rights belong to the studio): clip from a film / series
- Basis (tool measurements, not necessarily visible to the eye):
  - Low-light shot: 27% of the frame is near-black but grainy (not a solid fill), flat blocks cover only 1% of the lit part, and there is a face: the flat blocks / small palette come from crushed shadows, not counted as rendered texture
  - Photographic texture: noise σ=0.31, 230 colours, 12% flat blocks
  - Platform transcode (YouTube) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: Film / TV footage: the picture is cut from an existing film, series or short drama; a remake has to find the same clip in the source and cut it (rights belong to the studio, commercial use needs a licence); without the source, shoot it yourself with the same shot size, camera setup and lighting, or approximate it with AI; real material the user must supply: clip from a film / series (whole frame)

</details>

<details class="ref"><summary>#12 00:09.051–00:09.760 · film / TV footage + code / editor overlays (text labels); brings in real material (clip from a film / series)</summary>

![shot_012](shots/shot_012.jpg)

**Visible on screen** (check against the frames)
- Picture: Interstellar astronaut above host
- Acting: animated, conversati (medium) · eyes to camera, raised eyebrows, open-mouth emphasis
- Framing / light: medium close-up; centred; camera push-in; key light frame right, three-quarter front; soft light (wide lit-to-shadow ramp); neutral tone
- Text track (text/middle): VASA
- Text track (text/middle): 4th on the list
- [AI assistant review] Top half is borrowed film, news or stock footage (recognizable movie scenes, press photos, production stills) stacked over the host on camera in the bottom half; no AI artifacts (stable faces, real texts and objects)

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: film / TV footage 50%, live action 23%, AI-generated video 12% (fused_agent)
- ⚠️ To confirm: film / TV footage rests on a single image reader (the tools cannot measure this class): film / TV footage is easily confused with AI dramas and self-shot footage, take another look
- Material: film / TV source (rights belong to the studio): clip from a film / series
- Basis (tool measurements, not necessarily visible to the eye):
  - Low-light shot: 31% of the frame is near-black but grainy (not a solid fill), flat blocks cover only 3% of the lit part, and there is a face: the flat blocks / small palette come from crushed shadows, not counted as rendered texture
  - Photographic texture: noise σ=0.23, 112 colours, 14% flat blocks
  - Platform transcode (YouTube) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: Film / TV footage: the picture is cut from an existing film, series or short drama; a remake has to find the same clip in the source and cut it (rights belong to the studio, commercial use needs a licence); without the source, shoot it yourself with the same shot size, camera setup and lighting, or approximate it with AI; real material the user must supply: clip from a film / series (whole frame)

</details>

<details class="ref"><summary>#13 00:09.760–00:10.135 · film / TV footage + code / editor overlays (text labels, static graphics); brings in real material (clip from a film / series)</summary>

![shot_013](shots/shot_013.jpg)

**Visible on screen** (check against the frames)
- Picture: Dark Knight Batpod chase above host
- Acting: animated, conversati (medium) · eyes to camera, raised eyebrows, open-mouth emphasis
- Framing / light: medium close-up; centred; key light frame right, three-quarter front; soft light (wide lit-to-shadow ramp); neutral tone
- Text track (text/middle): of the wildest
- [AI assistant review] Top half is borrowed film, news or stock footage (recognizable movie scenes, press photos, production stills) stacked over the host on camera in the bottom half; no AI artifacts (stable faces, real texts and objects)

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: film / TV footage 50%, live action 23%, AI-generated video 12% (fused_agent)
- ⚠️ To confirm: film / TV footage rests on a single image reader (the tools cannot measure this class): film / TV footage is easily confused with AI dramas and self-shot footage, take another look
- Material: film / TV source (rights belong to the studio): clip from a film / series
- Basis (tool measurements, not necessarily visible to the eye):
  - Low-light shot: 42% of the frame is near-black but grainy (not a solid fill), flat blocks cover only 4% of the lit part, and there is a face: the flat blocks / small palette come from crushed shadows, not counted as rendered texture
  - Photographic texture: noise σ=0.15, 84 colours, 22% flat blocks
  - Platform transcode (YouTube) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: Film / TV footage: the picture is cut from an existing film, series or short drama; a remake has to find the same clip in the source and cut it (rights belong to the studio, commercial use needs a licence); without the source, shoot it yourself with the same shot size, camera setup and lighting, or approximate it with AI; real material the user must supply: clip from a film / series (whole frame)

</details>

<details class="ref"><summary>#14 00:10.135–00:11.386 · film / TV footage + code / editor overlays (subtitles, static graphics); brings in real material (clip from a film / series)</summary>

![shot_014](shots/shot_014.jpg)

**Visible on screen** (check against the frames)
- Picture: Batpod in tunnel above host
- Acting: animated, conversati (medium) · eyes to camera, raised eyebrows, open-mouth emphasis
- Framing / light: medium close-up; centred; camera pan / track; key light frame right, three-quarter front; soft light (wide lit-to-shadow ramp); neutral tone
- Text track (subtitle/middle): stunts / he's ever pulled.
- [AI assistant review] Top half is borrowed film, news or stock footage (recognizable movie scenes, press photos, production stills) stacked over the host on camera in the bottom half; no AI artifacts (stable faces, real texts and objects)

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: film / TV footage 50%, live action 24%, AI-generated video 12% (fused_agent)
- ⚠️ To confirm: film / TV footage rests on a single image reader (the tools cannot measure this class): film / TV footage is easily confused with AI dramas and self-shot footage, take another look
- Material: film / TV source (rights belong to the studio): clip from a film / series
- Basis (tool measurements, not necessarily visible to the eye):
  - Low-light shot: 45% of the frame is near-black but grainy (not a solid fill), flat blocks cover only 3% of the lit part, and there is a face: the flat blocks / small palette come from crushed shadows, not counted as rendered texture
  - Photographic texture: noise σ=0.17, 115 colours, 23% flat blocks
  - Platform transcode (YouTube) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: Film / TV footage: the picture is cut from an existing film, series or short drama; a remake has to find the same clip in the source and cut it (rights belong to the studio, commercial use needs a licence); without the source, shoot it yourself with the same shot size, camera setup and lighting, or approximate it with AI; real material the user must supply: clip from a film / series (whole frame)

</details>

<details class="ref"><summary>#15 00:11.386–00:11.929 · film / TV footage + code / editor overlays (text labels, static graphics); brings in real material (clip from a film / series)</summary>

![shot_015](shots/shot_015.jpg)

**Visible on screen** (check against the frames)
- Picture: Joker leaning from truck above host
- Acting: animated, conversati (medium) · eyes to camera, raised eyebrows, open-mouth emphasis
- Framing / light: medium close-up; centred; camera pan / track; key light frame right, three-quarter front; soft light (wide lit-to-shadow ramp); neutral tone
- Text track (text/middle): he's ever pulled.
- [AI assistant review] Top half is borrowed film, news or stock footage (recognizable movie scenes, press photos, production stills) stacked over the host on camera in the bottom half; no AI artifacts (stable faces, real texts and objects)

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: film / TV footage 51%, live action 24%, AI-generated video 12% (fused_agent)
- ⚠️ To confirm: film / TV footage rests on a single image reader (the tools cannot measure this class): film / TV footage is easily confused with AI dramas and self-shot footage, take another look
- Material: film / TV source (rights belong to the studio): clip from a film / series
- Basis (tool measurements, not necessarily visible to the eye):
  - Low-light shot: 53% of the frame is near-black but grainy (not a solid fill), flat blocks cover only 3% of the lit part, and there is a face: the flat blocks / small palette come from crushed shadows, not counted as rendered texture
  - Photographic texture: noise σ=0.16, 178 colours, 23% flat blocks
  - Platform transcode (YouTube) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: Film / TV footage: the picture is cut from an existing film, series or short drama; a remake has to find the same clip in the source and cut it (rights belong to the studio, commercial use needs a licence); without the source, shoot it yourself with the same shot size, camera setup and lighting, or approximate it with AI; real material the user must supply: clip from a film / series (whole frame)

</details>

<details class="ref"><summary>#16 00:11.929–00:12.930 · live action + code / editor overlays (text labels); brings in real material (live footage)</summary>

![shot_016](shots/shot_016.jpg)

**Visible on screen** (check against the frames)
- Picture: Host full frame, question to viewer
- Acting: animated, conversati (medium) · eyes to camera, raised eyebrows, open-mouth emphasis
- Camera / lighting: close-up; handheld; three-quarter key + fill (standard set-up); key light frame right, three-quarter front; lighting ratio about 1.5:1 (0.6 stops); soft light (wide lit-to-shadow ramp)
- Text track (text/middle): in Interstellar,
- [AI assistant review] Full-frame real person on camera in a home-studio setup (black cap and hoodie, shelves and warm lights behind), natural micro-movement and hand gestures; not an AI avatar or generated clip

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: live action 72%, AI-generated video 11%, AI avatar (talking head) 6% (fused_agent)
- Material: the user's real material: live footage
- Basis (tool measurements, not necessarily visible to the eye):
  - Low-light shot: 64% of the frame is near-black but grainy (not a solid fill), flat blocks cover only 10% of the lit part, and there is a face: the flat blocks / small palette come from crushed shadows, not counted as rendered texture
  - Photographic texture: noise σ=0.04, 44 colours, 43% flat blocks
  - Platform transcode (YouTube) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: Source is live action: reshoot per the shooting plan (shot size / camera setup / lighting); run rea-video plan --mode ai to remake with AI instead; real material the user must supply: live footage (whole frame)

</details>

<details class="ref"><summary>#17 00:12.930–00:13.597 · film / TV footage + code / editor overlays (text labels); brings in real material (clip from a film / series)</summary>

![shot_017](shots/shot_017.jpg)

**Visible on screen** (check against the frames)
- Picture: Interstellar cornfield and drone above host
- Acting: animated, conversati (medium) · eyes to camera, raised eyebrows, open-mouth emphasis
- Framing / light: medium close-up; centred; camera pan / track; key light frame right, three-quarter front; soft light (wide lit-to-shadow ramp); neutral tone
- Text track (text/middle): when Matthew McConaughey
- [AI assistant review] Top half is borrowed film, news or stock footage (recognizable movie scenes, press photos, production stills) stacked over the host on camera in the bottom half; no AI artifacts (stable faces, real texts and objects)

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: film / TV footage 51%, live action 24%, AI-generated video 12% (fused_agent)
- ⚠️ To confirm: film / TV footage rests on a single image reader (the tools cannot measure this class): film / TV footage is easily confused with AI dramas and self-shot footage, take another look
- Material: film / TV source (rights belong to the studio): clip from a film / series
- Basis (tool measurements, not necessarily visible to the eye):
  - Low-light shot: 28% of the frame is near-black but grainy (not a solid fill), flat blocks cover only 1% of the lit part, and there is a face: the flat blocks / small palette come from crushed shadows, not counted as rendered texture
  - Photographic texture: noise σ=0.94, 102 colours, 16% flat blocks

- Remake: Film / TV footage: the picture is cut from an existing film, series or short drama; a remake has to find the same clip in the source and cut it (rights belong to the studio, commercial use needs a licence); without the source, shoot it yourself with the same shot size, camera setup and lighting, or approximate it with AI; real material the user must supply: clip from a film / series (whole frame)

</details>

<details class="ref"><summary>#18 00:13.597–00:14.264 · film / TV footage + code / editor overlays (text labels); brings in real material (clip from a film / series)</summary>

![shot_018](shots/shot_018.jpg)

**Visible on screen** (check against the frames)
- Picture: McConaughey driving in car above host
- Acting: animated, conversati (medium) · eyes to camera, raised eyebrows, open-mouth emphasis
- Framing / light: medium close-up; left of centre; camera pull-out; neutral tone
- Text track (text/middle): drives through
- [AI assistant review] Top half is borrowed film, news or stock footage (recognizable movie scenes, press photos, production stills) stacked over the host on camera in the bottom half; no AI artifacts (stable faces, real texts and objects)

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: film / TV footage 51%, live action 24%, AI-generated video 12% (fused_agent)
- ⚠️ To confirm: film / TV footage rests on a single image reader (the tools cannot measure this class): film / TV footage is easily confused with AI dramas and self-shot footage, take another look
- Material: film / TV source (rights belong to the studio): clip from a film / series
- Basis (tool measurements, not necessarily visible to the eye):
  - Low-light shot: 49% of the frame is near-black but grainy (not a solid fill), flat blocks cover only 2% of the lit part, and there is a face: the flat blocks / small palette come from crushed shadows, not counted as rendered texture
  - Photographic texture: noise σ=0.17, 133 colours, 22% flat blocks

- Remake: Film / TV footage: the picture is cut from an existing film, series or short drama; a remake has to find the same clip in the source and cut it (rights belong to the studio, commercial use needs a licence); without the source, shoot it yourself with the same shot size, camera setup and lighting, or approximate it with AI; real material the user must supply: clip from a film / series (whole frame)

</details>

<details class="ref"><summary>#19 00:14.264–00:16.099 · film / TV footage + code / editor overlays (subtitles, text labels); brings in real material (clip from a film / series)</summary>

![shot_019](shots/shot_019.jpg)

**Visible on screen** (check against the frames)
- Picture: Truck kicking up dust in cornfield above host
- Acting: animated, conversati (medium) · eyes to camera, raised eyebrows, open-mouth emphasis
- Framing / light: medium close-up; centred; camera push-in; key light frame right, three-quarter front; soft light (wide lit-to-shadow ramp); warm tone
- Text track (subtitle/middle): the cornfields / chasing / that drone?
- Text track (text/middle): Well fake corn
- [AI assistant review] Top half is borrowed film, news or stock footage (recognizable movie scenes, press photos, production stills) stacked over the host on camera in the bottom half; no AI artifacts (stable faces, real texts and objects)

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: film / TV footage 50%, live action 23%, AI-generated video 12% (fused_agent)
- ⚠️ To confirm: film / TV footage rests on a single image reader (the tools cannot measure this class): film / TV footage is easily confused with AI dramas and self-shot footage, take another look
- Material: film / TV source (rights belong to the studio): clip from a film / series
- Basis (tool measurements, not necessarily visible to the eye):
  - Low-light shot: 27% of the frame is near-black but grainy (not a solid fill), flat blocks cover only 9% of the lit part, and there is a face: the flat blocks / small palette come from crushed shadows, not counted as rendered texture
  - Photographic texture: noise σ=0.27, 137 colours, 18% flat blocks
  - Platform transcode (YouTube) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: Film / TV footage: the picture is cut from an existing film, series or short drama; a remake has to find the same clip in the source and cut it (rights belong to the studio, commercial use needs a licence); without the source, shoot it yourself with the same shot size, camera setup and lighting, or approximate it with AI; real material the user must supply: clip from a film / series (whole frame)

</details>

<details class="ref"><summary>#20 00:16.099–00:17.267 · live action + code / editor overlays (text labels); brings in real material (live footage)</summary>

![shot_020](shots/shot_020.jpg)

**Visible on screen** (check against the frames)
- Picture: Host full frame
- Acting: animated, conversati (medium) · eyes to camera, raised eyebrows, open-mouth emphasis
- Camera / lighting: close-up; moving camera (gimbal / handheld pan); three-quarter key + fill (standard set-up); key light frame right, three-quarter front; lighting ratio about 1.4:1 (0.5 stops); soft light (wide lit-to-shadow ramp)
- Text track (text/middle): don't sell.
- [AI assistant review] Full-frame real person on camera in a home-studio setup (black cap and hoodie, shelves and warm lights behind), natural micro-movement and hand gestures; not an AI avatar or generated clip

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: live action 72%, AI-generated video 11%, AI avatar (talking head) 6% (fused_agent)
- Material: the user's real material: live footage
- Basis (tool measurements, not necessarily visible to the eye):
  - Low-light shot: 62% of the frame is near-black but grainy (not a solid fill), flat blocks cover only 10% of the lit part, and there is a face: the flat blocks / small palette come from crushed shadows, not counted as rendered texture
  - Photographic texture: noise σ=0.04, 45 colours, 43% flat blocks
  - Platform transcode (YouTube) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: Source is live action: reshoot per the shooting plan (shot size / camera setup / lighting); run rea-video plan --mode ai to remake with AI instead; real material the user must supply: live footage (whole frame)

</details>

<details class="ref"><summary>#21 00:17.267–00:17.935 · film / TV footage + code / editor overlays (text labels); brings in real material (clip from a film / series)</summary>

![shot_021](shots/shot_021.jpg)

**Visible on screen** (check against the frames)
- Picture: Green cornfield above host
- Acting: animated, conversati (medium) · eyes to camera, raised eyebrows, open-mouth emphasis
- Framing / light: medium close-up; centred; camera push-in; key light frame right, three-quarter front; soft light (wide lit-to-shadow ramp); warm tone
- Text track (text/middle): Nolan spent
- [AI assistant review] Top half is borrowed film, news or stock footage (recognizable movie scenes, press photos, production stills) stacked over the host on camera in the bottom half; no AI artifacts (stable faces, real texts and objects)

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: film / TV footage 50%, live action 23%, AI-generated video 12% (fused_agent)
- ⚠️ To confirm: film / TV footage rests on a single image reader (the tools cannot measure this class): film / TV footage is easily confused with AI dramas and self-shot footage, take another look
- Material: film / TV source (rights belong to the studio): clip from a film / series
- Basis (tool measurements, not necessarily visible to the eye):
  - Low-light shot: 27% of the frame is near-black but grainy (not a solid fill), flat blocks cover only 6% of the lit part, and there is a face: the flat blocks / small palette come from crushed shadows, not counted as rendered texture
  - Photographic texture: noise σ=0.54, 128 colours, 15% flat blocks
  - Platform transcode (YouTube) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: Film / TV footage: the picture is cut from an existing film, series or short drama; a remake has to find the same clip in the source and cut it (rights belong to the studio, commercial use needs a licence); without the source, shoot it yourself with the same shot size, camera setup and lighting, or approximate it with AI; real material the user must supply: clip from a film / series (whole frame)

</details>

<details class="ref"><summary>#22 00:17.935–00:19.645 · film / TV footage + code / editor overlays (subtitles, static graphics); brings in real material (clip from a film / series)</summary>

![shot_022](shots/shot_022.jpg)

**Visible on screen** (check against the frames)
- Picture: Aerial of field with people planting above host
- Acting: animated, conversati (medium) · eyes to camera, raised eyebrows, open-mouth emphasis
- Framing / light: medium close-up; centred; camera pull-out; key light frame right, three-quarter front; soft light (wide lit-to-shadow ramp); neutral tone
- Text track (subtitle/middle): $100,000 / planting real corn
- [AI assistant review] Top half is borrowed film, news or stock footage (recognizable movie scenes, press photos, production stills) stacked over the host on camera in the bottom half; no AI artifacts (stable faces, real texts and objects)

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: film / TV footage 47%, live action 22%, AI-generated video 11% (fused_agent)
- ⚠️ To confirm: film / TV footage rests on a single image reader (the tools cannot measure this class): film / TV footage is easily confused with AI dramas and self-shot footage, take another look
- Material: film / TV source (rights belong to the studio): clip from a film / series
- Basis (tool measurements, not necessarily visible to the eye):
  - Platform transcode (YouTube) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: Film / TV footage: the picture is cut from an existing film, series or short drama; a remake has to find the same clip in the source and cut it (rights belong to the studio, commercial use needs a licence); without the source, shoot it yourself with the same shot size, camera setup and lighting, or approximate it with AI; real material the user must supply: clip from a film / series (whole frame)

</details>

<details class="ref"><summary>#23 00:19.645–00:20.771 · film / TV footage + code / editor overlays (text labels); brings in real material (clip from a film / series)</summary>

![shot_023](shots/shot_023.jpg)

**Visible on screen** (check against the frames)
- Picture: Close planting footage above host
- Acting: animated, conversati (medium) · eyes to camera, raised eyebrows, open-mouth emphasis
- Framing / light: medium close-up; centred; key light frontal (from the camera side; both sides of the subject about equally bright); soft light (wide lit-to-shadow ramp); neutral tone
- Text track (text/bottom): E
- Text track (text/middle): in Canada.
- [AI assistant review] Top half is borrowed film, news or stock footage (recognizable movie scenes, press photos, production stills) stacked over the host on camera in the bottom half; no AI artifacts (stable faces, real texts and objects)

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: film / TV footage 50%, live action 23%, AI-generated video 12% (fused_agent)
- ⚠️ To confirm: film / TV footage rests on a single image reader (the tools cannot measure this class): film / TV footage is easily confused with AI dramas and self-shot footage, take another look
- Material: film / TV source (rights belong to the studio): clip from a film / series
- Basis (tool measurements, not necessarily visible to the eye):
  - Low-light shot: 40% of the frame is near-black but grainy (not a solid fill), flat blocks cover only 4% of the lit part, and there is a face: the flat blocks / small palette come from crushed shadows, not counted as rendered texture
  - Photographic texture: noise σ=0.19, 183 colours, 18% flat blocks
  - Platform transcode (YouTube) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: Film / TV footage: the picture is cut from an existing film, series or short drama; a remake has to find the same clip in the source and cut it (rights belong to the studio, commercial use needs a licence); without the source, shoot it yourself with the same shot size, camera setup and lighting, or approximate it with AI; real material the user must supply: clip from a film / series (whole frame)

</details>

<details class="ref"><summary>#24 00:20.771–00:22.022 · live action + code / editor overlays (text labels); brings in real material (live footage)</summary>

![shot_024](shots/shot_024.jpg)

**Visible on screen** (check against the frames)
- Picture: Host full frame
- Acting: animated, conversati (medium) · eyes to camera, raised eyebrows, open-mouth emphasis
- Camera / lighting: close-up; moving camera (gimbal / handheld pan); three-quarter key + fill (standard set-up); key light frame right, three-quarter front; lighting ratio about 1.4:1 (0.5 stops); unclear
- Text track (text/middle): 500 acres worth.
- Text track (text/middle): When the film
- [AI assistant review] Full-frame real person on camera in a home-studio setup (black cap and hoodie, shelves and warm lights behind), natural micro-movement and hand gestures; not an AI avatar or generated clip

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: live action 72%, AI-generated video 11%, AI avatar (talking head) 6% (fused_agent)
- Material: the user's real material: live footage
- Basis (tool measurements, not necessarily visible to the eye):
  - Low-light shot: 64% of the frame is near-black but grainy (not a solid fill), flat blocks cover only 10% of the lit part, and there is a face: the flat blocks / small palette come from crushed shadows, not counted as rendered texture
  - Photographic texture: noise σ=0.04, 45 colours, 44% flat blocks
  - Platform transcode (YouTube) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: Source is live action: reshoot per the shooting plan (shot size / camera setup / lighting); run rea-video plan --mode ai to remake with AI instead; real material the user must supply: live footage (whole frame)

</details>

<details class="ref"><summary>#25 00:22.022–00:23.023 · film / TV footage + code / editor overlays (subtitles); brings in real material (clip from a film / series)</summary>

![shot_025](shots/shot_025.jpg)

**Visible on screen** (check against the frames)
- Picture: Dirt road with helicopter above host
- Acting: animated, conversati (medium) · eyes to camera, raised eyebrows, open-mouth emphasis
- Framing / light: medium close-up; centred; camera pan / track; key light frame right, three-quarter front; soft light (wide lit-to-shadow ramp); neutral tone
- Text track (subtitle/middle): was finished, / he harvested
- [AI assistant review] Top half is borrowed film, news or stock footage (recognizable movie scenes, press photos, production stills) stacked over the host on camera in the bottom half; no AI artifacts (stable faces, real texts and objects)

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: film / TV footage 48%, live action 22%, AI-generated video 11% (fused_agent)
- ⚠️ To confirm: film / TV footage rests on a single image reader (the tools cannot measure this class): film / TV footage is easily confused with AI dramas and self-shot footage, take another look
- Material: film / TV source (rights belong to the studio): clip from a film / series
- Basis (tool measurements, not necessarily visible to the eye):
  - Low-light shot: 30% of the frame is near-black but grainy (not a solid fill), flat blocks cover only 19% of the lit part, and there is a face: the flat blocks / small palette come from crushed shadows, not counted as rendered texture
  - Photographic texture: noise σ=0.20, 128 colours, 26% flat blocks
  - Platform transcode (YouTube) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: Film / TV footage: the picture is cut from an existing film, series or short drama; a remake has to find the same clip in the source and cut it (rights belong to the studio, commercial use needs a licence); without the source, shoot it yourself with the same shot size, camera setup and lighting, or approximate it with AI; real material the user must supply: clip from a film / series (whole frame)

</details>

<details class="ref"><summary>#26 00:23.023–00:24.399 · film / TV footage + code / editor overlays (text labels); brings in real material (clip from a film / series)</summary>

![shot_026](shots/shot_026.jpg)

**Visible on screen** (check against the frames)
- Picture: Harvester loading corn above host
- Acting: animated, conversati (medium) · eyes to camera, raised eyebrows, open-mouth emphasis
- Framing / light: medium close-up; centred; key light frame right, three-quarter front; soft light (wide lit-to-shadow ramp); neutral tone
- Text track (text/middle): the remaining corn
- [AI assistant review] Top half is borrowed film, news or stock footage (recognizable movie scenes, press photos, production stills) stacked over the host on camera in the bottom half; no AI artifacts (stable faces, real texts and objects)

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: film / TV footage 51%, live action 24%, AI-generated video 12% (fused_agent)
- ⚠️ To confirm: film / TV footage rests on a single image reader (the tools cannot measure this class): film / TV footage is easily confused with AI dramas and self-shot footage, take another look
- Material: film / TV source (rights belong to the studio): clip from a film / series
- Basis (tool measurements, not necessarily visible to the eye):
  - Low-light shot: 29% of the frame is near-black but grainy (not a solid fill), flat blocks cover only 1% of the lit part, and there is a face: the flat blocks / small palette come from crushed shadows, not counted as rendered texture
  - Photographic texture: noise σ=0.51, 205 colours, 16% flat blocks
  - Platform transcode (YouTube) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: Film / TV footage: the picture is cut from an existing film, series or short drama; a remake has to find the same clip in the source and cut it (rights belong to the studio, commercial use needs a licence); without the source, shoot it yourself with the same shot size, camera setup and lighting, or approximate it with AI; real material the user must supply: clip from a film / series (whole frame)

</details>

<details class="ref"><summary>#27 00:24.399–00:25.817 · film / TV footage + code / editor overlays (subtitles, static graphics); brings in real material (clip from a film / series)</summary>

![shot_027](shots/shot_027.jpg)

**Visible on screen** (check against the frames)
- Picture: Corn field POV above host
- Acting: animated, conversati (medium) · eyes to camera, raised eyebrows, open-mouth emphasis
- Framing / light: medium close-up; centred; camera push-in; key light frame right, three-quarter front; soft light (wide lit-to-shadow ramp); neutral tone
- Text track (subtitle/middle): the remaining corn / for profit.
- [AI assistant review] Top half is borrowed film, news or stock footage (recognizable movie scenes, press photos, production stills) stacked over the host on camera in the bottom half; no AI artifacts (stable faces, real texts and objects)

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: film / TV footage 51%, live action 24%, AI-generated video 12% (fused_agent)
- ⚠️ To confirm: film / TV footage rests on a single image reader (the tools cannot measure this class): film / TV footage is easily confused with AI dramas and self-shot footage, take another look
- Material: film / TV source (rights belong to the studio): clip from a film / series
- Basis (tool measurements, not necessarily visible to the eye):
  - Low-light shot: 28% of the frame is near-black but grainy (not a solid fill), flat blocks cover only 3% of the lit part, and there is a face: the flat blocks / small palette come from crushed shadows, not counted as rendered texture
  - Photographic texture: noise σ=0.24, 202 colours, 16% flat blocks
  - Platform transcode (YouTube) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: Film / TV footage: the picture is cut from an existing film, series or short drama; a remake has to find the same clip in the source and cut it (rights belong to the studio, commercial use needs a licence); without the source, shoot it yourself with the same shot size, camera setup and lighting, or approximate it with AI; real material the user must supply: clip from a film / series (whole frame)

</details>

<details class="ref"><summary>#28 00:25.817–00:26.735 · live action + code / editor overlays (text labels); brings in real material (live footage)</summary>

![shot_028](shots/shot_028.jpg)

**Visible on screen** (check against the frames)
- Picture: Host full frame
- Acting: animated, conversati (medium) · eyes to camera, raised eyebrows, open-mouth emphasis
- Camera / lighting: close-up; moving camera (gimbal / handheld pan); three-quarter key + fill (standard set-up); key light frame right, three-quarter front; lighting ratio about 1.5:1 (0.5 stops); hard light (sharp shadow edge)
- Text track (text/middle): Inception,
- Text track (text/middle): when Joseph
- [AI assistant review] Full-frame real person on camera in a home-studio setup (black cap and hoodie, shelves and warm lights behind), natural micro-movement and hand gestures; not an AI avatar or generated clip

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: live action 72%, AI-generated video 11%, AI avatar (talking head) 6% (fused_agent)
- Material: the user's real material: live footage
- Basis (tool measurements, not necessarily visible to the eye):
  - Low-light shot: 60% of the frame is near-black but grainy (not a solid fill), flat blocks cover only 10% of the lit part, and there is a face: the flat blocks / small palette come from crushed shadows, not counted as rendered texture
  - Photographic texture: noise σ=0.05, 48 colours, 42% flat blocks
  - Platform transcode (YouTube) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: Source is live action: reshoot per the shooting plan (shot size / camera setup / lighting); run rea-video plan --mode ai to remake with AI instead; real material the user must supply: live footage (whole frame)

</details>

<details class="ref"><summary>#29 00:26.735–00:28.320 · film / TV footage + code / editor overlays (subtitles); brings in real material (clip from a film / series)</summary>

![shot_029](shots/shot_029.jpg)

**Visible on screen** (check against the frames)
- Picture: Inception rotating hallway fight above host
- Acting: animated, conversati (medium) · eyes to camera, raised eyebrows, open-mouth emphasis
- Framing / light: medium close-up; centred; camera push-in; key light frame right, three-quarter front; soft light (wide lit-to-shadow ramp); neutral tone
- Text track (subtitle/middle): Gordon-Levitt / is battling / the bad guys
- [AI assistant review] Top half is borrowed film, news or stock footage (recognizable movie scenes, press photos, production stills) stacked over the host on camera in the bottom half; no AI artifacts (stable faces, real texts and objects)

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: film / TV footage 49%, live action 23%, AI-generated video 12% (fused_agent)
- ⚠️ To confirm: film / TV footage rests on a single image reader (the tools cannot measure this class): film / TV footage is easily confused with AI dramas and self-shot footage, take another look
- Material: film / TV source (rights belong to the studio): clip from a film / series
- Basis (tool measurements, not necessarily visible to the eye):
  - Low-light shot: 44% of the frame is near-black but grainy (not a solid fill), flat blocks cover only 6% of the lit part, and there is a face: the flat blocks / small palette come from crushed shadows, not counted as rendered texture
  - Photographic texture: noise σ=0.18, 100 colours, 23% flat blocks
  - Platform transcode (YouTube) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: Film / TV footage: the picture is cut from an existing film, series or short drama; a remake has to find the same clip in the source and cut it (rights belong to the studio, commercial use needs a licence); without the source, shoot it yourself with the same shot size, camera setup and lighting, or approximate it with AI; real material the user must supply: clip from a film / series (whole frame)

</details>

<details class="ref"><summary>#30 00:28.320–00:29.863 · film / TV footage + code / editor overlays (subtitles); brings in real material (clip from a film / series)</summary>

![shot_030](shots/shot_030.jpg)

**Visible on screen** (check against the frames)
- Picture: Inception hallway fight above host
- Acting: animated, conversati (medium) · eyes to camera, raised eyebrows, open-mouth emphasis
- Framing / light: medium close-up; centred; camera push-in; key light frame right, three-quarter front; hard light (sharp shadow edge); warm tone
- Text track (subtitle/middle): in that spinning / hallway?
- [AI assistant review] Top half is borrowed film, news or stock footage (recognizable movie scenes, press photos, production stills) stacked over the host on camera in the bottom half; no AI artifacts (stable faces, real texts and objects)

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: film / TV footage 50%, live action 23%, AI-generated video 12% (fused_agent)
- ⚠️ To confirm: film / TV footage rests on a single image reader (the tools cannot measure this class): film / TV footage is easily confused with AI dramas and self-shot footage, take another look
- Material: film / TV source (rights belong to the studio): clip from a film / series
- Basis (tool measurements, not necessarily visible to the eye):
  - Low-light shot: 38% of the frame is near-black but grainy (not a solid fill), flat blocks cover only 5% of the lit part, and there is a face: the flat blocks / small palette come from crushed shadows, not counted as rendered texture
  - Photographic texture: noise σ=0.25, 101 colours, 18% flat blocks
  - Platform transcode (YouTube) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: Film / TV footage: the picture is cut from an existing film, series or short drama; a remake has to find the same clip in the source and cut it (rights belong to the studio, commercial use needs a licence); without the source, shoot it yourself with the same shot size, camera setup and lighting, or approximate it with AI; real material the user must supply: clip from a film / series (whole frame)

</details>

<details class="ref"><summary>#31 00:29.863–00:30.530 · film / TV footage + code / editor overlays (text labels); brings in real material (clip from a film / series)</summary>

![shot_031](shots/shot_031.jpg)

**Visible on screen** (check against the frames)
- Picture: Inception hallway fight above host
- Acting: animated, conversati (medium) · eyes to camera, raised eyebrows, open-mouth emphasis
- Framing / light: medium close-up; centred; camera pull-out; key light frame right, three-quarter front; hard light (sharp shadow edge); neutral tone
- Text track (text/middle): most epic scenes
- [AI assistant review] Top half is borrowed film, news or stock footage (recognizable movie scenes, press photos, production stills) stacked over the host on camera in the bottom half; no AI artifacts (stable faces, real texts and objects)

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: film / TV footage 48%, live action 22%, AI-generated video 11% (fused_agent)
- ⚠️ To confirm: film / TV footage rests on a single image reader (the tools cannot measure this class): film / TV footage is easily confused with AI dramas and self-shot footage, take another look
- Material: film / TV source (rights belong to the studio): clip from a film / series
- Basis (tool measurements, not necessarily visible to the eye):
  - Low-light shot: 42% of the frame is near-black but grainy (not a solid fill), flat blocks cover only 12% of the lit part, and there is a face: the flat blocks / small palette come from crushed shadows, not counted as rendered texture
  - Photographic texture: noise σ=0.12, 110 colours, 25% flat blocks
  - Platform transcode (YouTube) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: Film / TV footage: the picture is cut from an existing film, series or short drama; a remake has to find the same clip in the source and cut it (rights belong to the studio, commercial use needs a licence); without the source, shoot it yourself with the same shot size, camera setup and lighting, or approximate it with AI; real material the user must supply: clip from a film / series (whole frame)

</details>

<details class="ref"><summary>#32 00:30.530–00:31.406 · film / TV footage + code / editor overlays (text labels, static graphics); brings in real material (clip from a film / series)</summary>

![shot_032](shots/shot_032.jpg)

**Visible on screen** (check against the frames)
- Picture: Inception hallway fight above host
- Acting: animated, conversati (medium) · eyes to camera, raised eyebrows, open-mouth emphasis
- Framing / light: medium close-up; centred; key light frame right, three-quarter front; hard light (sharp shadow edge); neutral tone
- Text track (text/middle): in movie history.
- [AI assistant review] Top half is borrowed film, news or stock footage (recognizable movie scenes, press photos, production stills) stacked over the host on camera in the bottom half; no AI artifacts (stable faces, real texts and objects)

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: film / TV footage 49%, live action 23%, AI-generated video 12% (fused_agent)
- ⚠️ To confirm: film / TV footage rests on a single image reader (the tools cannot measure this class): film / TV footage is easily confused with AI dramas and self-shot footage, take another look
- Material: film / TV source (rights belong to the studio): clip from a film / series
- Basis (tool measurements, not necessarily visible to the eye):
  - Low-light shot: 50% of the frame is near-black but grainy (not a solid fill), flat blocks cover only 11% of the lit part, and there is a face: the flat blocks / small palette come from crushed shadows, not counted as rendered texture
  - Photographic texture: noise σ=0.10, 118 colours, 31% flat blocks
  - Platform transcode (YouTube) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content
  - 100% of sampled frames show a frontal face on a fixed camera, voice on the audio track

- Remake: Film / TV footage: the picture is cut from an existing film, series or short drama; a remake has to find the same clip in the source and cut it (rights belong to the studio, commercial use needs a licence); without the source, shoot it yourself with the same shot size, camera setup and lighting, or approximate it with AI; real material the user must supply: clip from a film / series (whole frame)

</details>

<details class="ref"><summary>#33 00:31.406–00:31.782 · film / TV footage + code / editor overlays (text labels, static graphics); brings in real material (clip from a film / series)</summary>

![shot_033](shots/shot_033.jpg)

**Visible on screen** (check against the frames)
- Picture: Inception fight above host
- Acting: animated, conversati (medium) · eyes to camera, raised eyebrows, open-mouth emphasis
- Framing / light: medium close-up; centred; camera push-in; key light frame right, three-quarter front; soft light (wide lit-to-shadow ramp); neutral tone
- Text track (text/middle): in movie history.
- [AI assistant review] Top half is borrowed film, news or stock footage (recognizable movie scenes, press photos, production stills) stacked over the host on camera in the bottom half; no AI artifacts (stable faces, real texts and objects)

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: film / TV footage 48%, live action 22%, AI-generated video 11% (fused_agent)
- ⚠️ To confirm: film / TV footage rests on a single image reader (the tools cannot measure this class): film / TV footage is easily confused with AI dramas and self-shot footage, take another look
- Material: film / TV source (rights belong to the studio): clip from a film / series
- Basis (tool measurements, not necessarily visible to the eye):
  - Low-light shot: 46% of the frame is near-black but grainy (not a solid fill), flat blocks cover only 13% of the lit part, and there is a face: the flat blocks / small palette come from crushed shadows, not counted as rendered texture
  - Photographic texture: noise σ=0.10, 104 colours, 30% flat blocks
  - Platform transcode (YouTube) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: Film / TV footage: the picture is cut from an existing film, series or short drama; a remake has to find the same clip in the source and cut it (rights belong to the studio, commercial use needs a licence); without the source, shoot it yourself with the same shot size, camera setup and lighting, or approximate it with AI; real material the user must supply: clip from a film / series (whole frame)

</details>

<details class="ref"><summary>#34 00:31.782–00:32.616 · live action + code / editor overlays (text labels); brings in real material (live footage)</summary>

![shot_034](shots/shot_034.jpg)

**Visible on screen** (check against the frames)
- Picture: Host full frame
- Acting: animated, conversati (medium) · eyes to camera, raised eyebrows, open-mouth emphasis
- Camera / lighting: close-up; moving camera (gimbal / handheld pan); soft frontal light (flat light); key light frontal (from the camera side; both sides of the subject about equally bright); lighting ratio about 1.2:1 (0.3 stops); soft light (almost no lit / shadow edge)
- Text track (text/middle): they just had a
- Text track (text/middle): camera
- [AI assistant review] Full-frame real person on camera in a home-studio setup (black cap and hoodie, shelves and warm lights behind), natural micro-movement and hand gestures; not an AI avatar or generated clip

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: live action 72%, AI-generated video 11%, AI avatar (talking head) 6% (fused_agent)
- Material: the user's real material: live footage
- Basis (tool measurements, not necessarily visible to the eye):
  - Low-light shot: 65% of the frame is near-black but grainy (not a solid fill), flat blocks cover only 11% of the lit part, and there is a face: the flat blocks / small palette come from crushed shadows, not counted as rendered texture
  - Photographic texture: noise σ=0.03, 41 colours, 45% flat blocks
  - Platform transcode (YouTube) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: Source is live action: reshoot per the shooting plan (shot size / camera setup / lighting); run rea-video plan --mode ai to remake with AI instead; real material the user must supply: live footage (whole frame)

</details>

<details class="ref"><summary>#35 00:32.616–00:33.992 · film / TV footage + code / editor overlays (subtitles); brings in real material (clip from a film / series)</summary>

![shot_035](shots/shot_035.jpg)

**Visible on screen** (check against the frames)
- Picture: Crew with camera on a rig above host
- Acting: animated, conversati (medium) · eyes to camera, raised eyebrows, open-mouth emphasis
- Framing / light: medium close-up; centred; camera push-in; key light frame right, three-quarter front; soft light (wide lit-to-shadow ramp); cool tone
- Text track (subtitle/middle): on a rotating / spindle.
- [AI assistant review] Top half is borrowed film, news or stock footage (recognizable movie scenes, press photos, production stills) stacked over the host on camera in the bottom half; no AI artifacts (stable faces, real texts and objects)

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: film / TV footage 50%, live action 23%, AI-generated video 12% (fused_agent)
- ⚠️ To confirm: film / TV footage rests on a single image reader (the tools cannot measure this class): film / TV footage is easily confused with AI dramas and self-shot footage, take another look
- Material: film / TV source (rights belong to the studio): clip from a film / series
- Basis (tool measurements, not necessarily visible to the eye):
  - Low-light shot: 34% of the frame is near-black but grainy (not a solid fill), flat blocks cover only 8% of the lit part, and there is a face: the flat blocks / small palette come from crushed shadows, not counted as rendered texture
  - Photographic texture: noise σ=0.47, 116 colours, 21% flat blocks
  - Platform transcode (YouTube) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: Film / TV footage: the picture is cut from an existing film, series or short drama; a remake has to find the same clip in the source and cut it (rights belong to the studio, commercial use needs a licence); without the source, shoot it yourself with the same shot size, camera setup and lighting, or approximate it with AI; real material the user must supply: clip from a film / series (whole frame)

</details>

<details class="ref"><summary>#36 00:33.992–00:35.160 · live action + code / editor overlays (subtitles, text labels); brings in real material (live footage)</summary>

![shot_036](shots/shot_036.jpg)

**Visible on screen** (check against the frames)
- Picture: Host full frame, eyes up
- Acting: animated, conversati (medium) · eyes to camera, raised eyebrows, open-mouth emphasis
- Camera / lighting: close-up; moving camera (gimbal / handheld pan); three-quarter key + fill (standard set-up); key light frame right, three-quarter front; lighting ratio about 1.5:1 (0.6 stops); soft light (wide lit-to-shadow ramp)
- Text track (subtitle/middle): Turns out, / Nolan built
- Text track (text/middle): the entire hallway
- [AI assistant review] Full-frame real person on camera in a home-studio setup (black cap and hoodie, shelves and warm lights behind), natural micro-movement and hand gestures; not an AI avatar or generated clip

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: live action 72%, AI-generated video 11%, AI avatar (talking head) 6% (fused_agent)
- Material: the user's real material: live footage
- Basis (tool measurements, not necessarily visible to the eye):
  - Low-light shot: 62% of the frame is near-black but grainy (not a solid fill), flat blocks cover only 10% of the lit part, and there is a face: the flat blocks / small palette come from crushed shadows, not counted as rendered texture
  - Photographic texture: noise σ=0.04, 44 colours, 42% flat blocks
  - Platform transcode (YouTube) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: Source is live action: reshoot per the shooting plan (shot size / camera setup / lighting); run rea-video plan --mode ai to remake with AI instead; real material the user must supply: live footage (whole frame)

</details>

<details class="ref"><summary>#37 00:35.160–00:35.744 · film / TV footage + code / editor overlays (text labels, static graphics); brings in real material (clip from a film / series)</summary>

![shot_037](shots/shot_037.jpg)

**Visible on screen** (check against the frames)
- Picture: White architectural model of the hallway above host
- Acting: animated, conversati (medium) · eyes to camera, raised eyebrows, open-mouth emphasis
- Framing / light: medium close-up; centred; camera pull-out; key light frame right, three-quarter front; hard light (sharp shadow edge); neutral tone
- Text track (text/middle): the entire hallway
- [AI assistant review] Top half is borrowed film, news or stock footage (recognizable movie scenes, press photos, production stills) stacked over the host on camera in the bottom half; no AI artifacts (stable faces, real texts and objects)

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: film / TV footage 50%, live action 23%, AI-generated video 12% (fused_agent)
- ⚠️ To confirm: film / TV footage rests on a single image reader (the tools cannot measure this class): film / TV footage is easily confused with AI dramas and self-shot footage, take another look
- Material: film / TV source (rights belong to the studio): clip from a film / series
- Basis (tool measurements, not necessarily visible to the eye):
  - Low-light shot: 28% of the frame is near-black but grainy (not a solid fill), flat blocks cover only 5% of the lit part, and there is a face: the flat blocks / small palette come from crushed shadows, not counted as rendered texture
  - Photographic texture: noise σ=0.20, 109 colours, 16% flat blocks
  - Platform transcode (YouTube) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: Film / TV footage: the picture is cut from an existing film, series or short drama; a remake has to find the same clip in the source and cut it (rights belong to the studio, commercial use needs a licence); without the source, shoot it yourself with the same shot size, camera setup and lighting, or approximate it with AI; real material the user must supply: clip from a film / series (whole frame)

</details>

<details class="ref"><summary>#38 00:35.744–00:37.245 · film / TV footage + code / editor overlays (subtitles); brings in real material (clip from a film / series)</summary>

![shot_038](shots/shot_038.jpg)

**Visible on screen** (check against the frames)
- Picture: Scaffolding construction of the hallway above host
- Acting: animated, conversati (medium) · eyes to camera, raised eyebrows, open-mouth emphasis
- Framing / light: medium close-up; centred; camera pull-out; key light frame right, three-quarter front; soft light (wide lit-to-shadow ramp); warm tone
- Text track (subtitle/middle): in one giant / rotating
- [AI assistant review] Top half is borrowed film, news or stock footage (recognizable movie scenes, press photos, production stills) stacked over the host on camera in the bottom half; no AI artifacts (stable faces, real texts and objects)

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: film / TV footage 51%, live action 24%, AI-generated video 12% (fused_agent)
- ⚠️ To confirm: film / TV footage rests on a single image reader (the tools cannot measure this class): film / TV footage is easily confused with AI dramas and self-shot footage, take another look
- Material: film / TV source (rights belong to the studio): clip from a film / series
- Basis (tool measurements, not necessarily visible to the eye):
  - Low-light shot: 26% of the frame is near-black but grainy (not a solid fill), flat blocks cover only 3% of the lit part, and there is a face: the flat blocks / small palette come from crushed shadows, not counted as rendered texture
  - Photographic texture: noise σ=0.30, 199 colours, 13% flat blocks
  - Platform transcode (YouTube) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: Film / TV footage: the picture is cut from an existing film, series or short drama; a remake has to find the same clip in the source and cut it (rights belong to the studio, commercial use needs a licence); without the source, shoot it yourself with the same shot size, camera setup and lighting, or approximate it with AI; real material the user must supply: clip from a film / series (whole frame)

</details>

<details class="ref"><summary>#39 00:37.245–00:38.997 · film / TV footage + code / editor overlays (subtitles); brings in real material (clip from a film / series)</summary>

![shot_039](shots/shot_039.jpg)

**Visible on screen** (check against the frames)
- Picture: Giant rotating centrifuge frame above host
- Acting: animated, conversati (medium) · eyes to camera, raised eyebrows, open-mouth emphasis
- Framing / light: medium close-up; centred; camera pan / track; key light frame right, three-quarter front; soft light (wide lit-to-shadow ramp); neutral tone
- Text track (subtitle/middle): rotating / centrifuge / and sent
- [AI assistant review] Top half is borrowed film, news or stock footage (recognizable movie scenes, press photos, production stills) stacked over the host on camera in the bottom half; no AI artifacts (stable faces, real texts and objects)

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: film / TV footage 51%, live action 24%, AI-generated video 12% (fused_agent)
- ⚠️ To confirm: film / TV footage rests on a single image reader (the tools cannot measure this class): film / TV footage is easily confused with AI dramas and self-shot footage, take another look
- Material: film / TV source (rights belong to the studio): clip from a film / series
- Basis (tool measurements, not necessarily visible to the eye):
  - Low-light shot: 34% of the frame is near-black but grainy (not a solid fill), flat blocks cover only 1% of the lit part, and there is a face: the flat blocks / small palette come from crushed shadows, not counted as rendered texture
  - Photographic texture: noise σ=0.30, 136 colours, 15% flat blocks
  - Platform transcode (YouTube) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: Film / TV footage: the picture is cut from an existing film, series or short drama; a remake has to find the same clip in the source and cut it (rights belong to the studio, commercial use needs a licence); without the source, shoot it yourself with the same shot size, camera setup and lighting, or approximate it with AI; real material the user must supply: clip from a film / series (whole frame)

</details>

<details class="ref"><summary>#40 00:38.997–00:40.957 · film / TV footage + code / editor overlays (subtitles); brings in real material (clip from a film / series)</summary>

![shot_040](shots/shot_040.jpg)

**Visible on screen** (check against the frames)
- Picture: Inception hotel hallway actors above host
- Acting: animated, conversati (medium) · eyes to camera, raised eyebrows, open-mouth emphasis
- Framing / light: medium close-up; centred; key light frame right, three-quarter front; soft light (wide lit-to-shadow ramp); neutral tone
- Text track (subtitle/middle): the real actors / tumbling around.
- [AI assistant review] Top half is borrowed film, news or stock footage (recognizable movie scenes, press photos, production stills) stacked over the host on camera in the bottom half; no AI artifacts (stable faces, real texts and objects)

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: film / TV footage 49%, live action 23%, AI-generated video 12% (fused_agent)
- ⚠️ To confirm: film / TV footage rests on a single image reader (the tools cannot measure this class): film / TV footage is easily confused with AI dramas and self-shot footage, take another look
- Material: film / TV source (rights belong to the studio): clip from a film / series
- Basis (tool measurements, not necessarily visible to the eye):
  - Low-light shot: 54% of the frame is near-black but grainy (not a solid fill), flat blocks cover only 10% of the lit part, and there is a face: the flat blocks / small palette come from crushed shadows, not counted as rendered texture
  - Photographic texture: noise σ=0.11, 97 colours, 29% flat blocks
  - Platform transcode (YouTube) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: Film / TV footage: the picture is cut from an existing film, series or short drama; a remake has to find the same clip in the source and cut it (rights belong to the studio, commercial use needs a licence); without the source, shoot it yourself with the same shot size, camera setup and lighting, or approximate it with AI; real material the user must supply: clip from a film / series (whole frame)

</details>

<details class="ref"><summary>#41 00:40.957–00:41.625 · live action + code / editor overlays (text labels); brings in real material (live footage)</summary>

![shot_041](shots/shot_041.jpg)

**Visible on screen** (check against the frames)
- Picture: Host full frame
- Acting: animated, conversati (medium) · eyes to camera, raised eyebrows, open-mouth emphasis
- Camera / lighting: close-up; moving camera (gimbal / handheld pan); soft frontal light (flat light); key light frontal (from the camera side; both sides of the subject about equally bright); lighting ratio about 1.1:1 (0.1 stops); soft light (almost no lit / shadow edge)
- Text track (text/middle): He actually
- Text track (text/middle): crashed the truck
- [AI assistant review] Full-frame real person on camera in a home-studio setup (black cap and hoodie, shelves and warm lights behind), natural micro-movement and hand gestures; not an AI avatar or generated clip

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: live action 72%, AI-generated video 11%, AI avatar (talking head) 6% (fused_agent)
- Material: the user's real material: live footage
- Basis (tool measurements, not necessarily visible to the eye):
  - Low-light shot: 63% of the frame is near-black but grainy (not a solid fill), flat blocks cover only 11% of the lit part, and there is a face: the flat blocks / small palette come from crushed shadows, not counted as rendered texture
  - Photographic texture: noise σ=0.04, 44 colours, 43% flat blocks
  - Platform transcode (YouTube) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: Source is live action: reshoot per the shooting plan (shot size / camera setup / lighting); run rea-video plan --mode ai to remake with AI instead; real material the user must supply: live footage (whole frame)

</details>

<details class="ref"><summary>#42 00:41.625–00:43.251 · film / TV footage + code / editor overlays (subtitles); brings in real material (clip from a film / series)</summary>

![shot_042](shots/shot_042.jpg)

**Visible on screen** (check against the frames)
- Picture: Dark Knight truck crash street above host
- Acting: animated, conversati (medium) · eyes to camera, raised eyebrows, open-mouth emphasis
- Framing / light: medium close-up; centred; camera pull-out; key light frame right, three-quarter front; hard light (sharp shadow edge); neutral tone
- Text track (subtitle/middle): crashed the truck / in Dark Night.
- [AI assistant review] Top half is borrowed film, news or stock footage (recognizable movie scenes, press photos, production stills) stacked over the host on camera in the bottom half; no AI artifacts (stable faces, real texts and objects)

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: film / TV footage 50%, live action 24%, AI-generated video 12% (fused_agent)
- ⚠️ To confirm: film / TV footage rests on a single image reader (the tools cannot measure this class): film / TV footage is easily confused with AI dramas and self-shot footage, take another look
- Material: film / TV source (rights belong to the studio): clip from a film / series
- Basis (tool measurements, not necessarily visible to the eye):
  - Low-light shot: 60% of the frame is near-black but grainy (not a solid fill), flat blocks cover only 3% of the lit part, and there is a face: the flat blocks / small palette come from crushed shadows, not counted as rendered texture
  - Photographic texture: noise σ=0.19, 87 colours, 20% flat blocks
  - Platform transcode (YouTube) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: Film / TV footage: the picture is cut from an existing film, series or short drama; a remake has to find the same clip in the source and cut it (rights belong to the studio, commercial use needs a licence); without the source, shoot it yourself with the same shot size, camera setup and lighting, or approximate it with AI; real material the user must supply: clip from a film / series (whole frame)

</details>

<details class="ref"><summary>#43 00:43.251–00:45.003 · film / TV footage + code / editor overlays (subtitles, text labels); brings in real material (clip from a film / series)</summary>

![shot_043](shots/shot_043.jpg)

**Visible on screen** (check against the frames)
- Picture: Tenet 747 plane explosion at airport above host
- Acting: animated, conversati (medium) · eyes to camera, raised eyebrows, open-mouth emphasis
- Framing / light: medium close-up; centred; camera pull-out; key light frontal (from the camera side; both sides of the subject about equally bright); soft light (wide lit-to-shadow ramp); warm tone
- Text track (subtitle/middle): He actually blew up / the plane / in Tenet.
- Text track (text/middle): Every one
- [AI assistant review] Top half is borrowed film, news or stock footage (recognizable movie scenes, press photos, production stills) stacked over the host on camera in the bottom half; no AI artifacts (stable faces, real texts and objects)

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: film / TV footage 48%, live action 22%, AI-generated video 11% (fused_agent)
- ⚠️ To confirm: film / TV footage rests on a single image reader (the tools cannot measure this class): film / TV footage is easily confused with AI dramas and self-shot footage, take another look
- Material: film / TV source (rights belong to the studio): clip from a film / series
- Basis (tool measurements, not necessarily visible to the eye):
  - Low-light shot: 27% of the frame is near-black but grainy (not a solid fill), flat blocks cover only 11% of the lit part, and there is a face: the flat blocks / small palette come from crushed shadows, not counted as rendered texture
  - Photographic texture: noise σ=0.18, 160 colours, 19% flat blocks
  - Platform transcode (YouTube) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: Film / TV footage: the picture is cut from an existing film, series or short drama; a remake has to find the same clip in the source and cut it (rights belong to the studio, commercial use needs a licence); without the source, shoot it yourself with the same shot size, camera setup and lighting, or approximate it with AI; real material the user must supply: clip from a film / series (whole frame)

</details>

<details class="ref"><summary>#44 00:45.003–00:46.129 · live action + code / editor overlays (text labels); brings in real material (live footage)</summary>

![shot_044](shots/shot_044.jpg)

**Visible on screen** (check against the frames)
- Picture: Host full frame
- Acting: animated, conversati (medium) · eyes to camera, raised eyebrows, open-mouth emphasis
- Camera / lighting: close-up; moving camera (gimbal / handheld pan); three-quarter key + fill (standard set-up); key light frame right, three-quarter front; lighting ratio about 1.4:1 (0.5 stops); soft light (wide lit-to-shadow ramp)
- Text track (text/middle): of his stunts are
- Text track (text/middle): DEHT
- Text track (text/middle): absolutely real.
- [AI assistant review] Full-frame real person on camera in a home-studio setup (black cap and hoodie, shelves and warm lights behind), natural micro-movement and hand gestures; not an AI avatar or generated clip

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: live action 72%, AI-generated video 11%, AI avatar (talking head) 6% (fused_agent)
- Material: the user's real material: live footage
- Basis (tool measurements, not necessarily visible to the eye):
  - Low-light shot: 64% of the frame is near-black but grainy (not a solid fill), flat blocks cover only 11% of the lit part, and there is a face: the flat blocks / small palette come from crushed shadows, not counted as rendered texture
  - Photographic texture: noise σ=0.04, 43 colours, 43% flat blocks
  - Platform transcode (YouTube) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: Source is live action: reshoot per the shooting plan (shot size / camera setup / lighting); run rea-video plan --mode ai to remake with AI instead; real material the user must supply: live footage (whole frame)

</details>

<details class="ref"><summary>#45 00:46.129–00:46.505 · film / TV footage + code / editor overlays (text labels); brings in real material (clip from a film / series)</summary>

![shot_045](shots/shot_045.jpg)

**Visible on screen** (check against the frames)
- Picture: Joker as nurse in hospital above host
- Acting: animated, conversati (medium) · eyes to camera, raised eyebrows, open-mouth emphasis
- Framing / light: medium close-up; centred; key light frame right, three-quarter front; hard light (sharp shadow edge); neutral tone
- Text track (text/middle): absolutely real.
- [AI assistant review] Top half is borrowed film, news or stock footage (recognizable movie scenes, press photos, production stills) stacked over the host on camera in the bottom half; no AI artifacts (stable faces, real texts and objects)

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: film / TV footage 50%, live action 23%, AI-generated video 12% (fused_agent)
- ⚠️ To confirm: film / TV footage rests on a single image reader (the tools cannot measure this class): film / TV footage is easily confused with AI dramas and self-shot footage, take another look
- Material: film / TV source (rights belong to the studio): clip from a film / series
- Basis (tool measurements, not necessarily visible to the eye):
  - Low-light shot: 29% of the frame is near-black but grainy (not a solid fill), flat blocks cover only 5% of the lit part, and there is a face: the flat blocks / small palette come from crushed shadows, not counted as rendered texture
  - Photographic texture: noise σ=0.19, 101 colours, 18% flat blocks
  - Platform transcode (YouTube) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: Film / TV footage: the picture is cut from an existing film, series or short drama; a remake has to find the same clip in the source and cut it (rights belong to the studio, commercial use needs a licence); without the source, shoot it yourself with the same shot size, camera setup and lighting, or approximate it with AI; real material the user must supply: clip from a film / series (whole frame)

</details>

<details class="ref"><summary>#46 00:46.505–00:46.838 · film / TV footage + code / editor overlays (text labels, static graphics); brings in real material (clip from a film / series)</summary>

![shot_046](shots/shot_046.jpg)

**Visible on screen** (check against the frames)
- Picture: Large explosion above host
- Acting: animated, conversati (medium) · eyes to camera, raised eyebrows, open-mouth emphasis
- Framing / light: medium close-up; centred; key light frame right, three-quarter front; soft light (wide lit-to-shadow ramp); warm tone
- Text track (text/middle): absolutely real.
- [AI assistant review] Top half is borrowed film, news or stock footage (recognizable movie scenes, press photos, production stills) stacked over the host on camera in the bottom half; no AI artifacts (stable faces, real texts and objects)

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: film / TV footage 47%, live action 22%, AI-generated video 11% (fused_agent)
- ⚠️ To confirm: film / TV footage rests on a single image reader (the tools cannot measure this class): film / TV footage is easily confused with AI dramas and self-shot footage, take another look
- Material: film / TV source (rights belong to the studio): clip from a film / series
- Basis (tool measurements, not necessarily visible to the eye):
  - Low-light shot: 28% of the frame is near-black but grainy (not a solid fill), flat blocks cover only 18% of the lit part, and there is a face: the flat blocks / small palette come from crushed shadows, not counted as rendered texture
  - Platform transcode (YouTube) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: Film / TV footage: the picture is cut from an existing film, series or short drama; a remake has to find the same clip in the source and cut it (rights belong to the studio, commercial use needs a licence); without the source, shoot it yourself with the same shot size, camera setup and lighting, or approximate it with AI; real material the user must supply: clip from a film / series (whole frame)

</details>

<details class="ref"><summary>#47 00:46.838–00:47.214 · film / TV footage + code / editor overlays (text labels); brings in real material (clip from a film / series)</summary>

![shot_047](shots/shot_047.jpg)

**Visible on screen** (check against the frames)
- Picture: Dunkirk-style war scene above host
- Acting: animated, conversati (medium) · eyes to camera, raised eyebrows, open-mouth emphasis
- Framing / light: medium close-up; centred; camera pan / track; key light frame right, three-quarter front; soft light (wide lit-to-shadow ramp); neutral tone
- Text track (text/middle): But here's
- [AI assistant review] Top half is borrowed film, news or stock footage (recognizable movie scenes, press photos, production stills) stacked over the host on camera in the bottom half; no AI artifacts (stable faces, real texts and objects)

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: film / TV footage 50%, live action 23%, AI-generated video 12% (fused_agent)
- ⚠️ To confirm: film / TV footage rests on a single image reader (the tools cannot measure this class): film / TV footage is easily confused with AI dramas and self-shot footage, take another look
- Material: film / TV source (rights belong to the studio): clip from a film / series
- Basis (tool measurements, not necessarily visible to the eye):
  - Low-light shot: 49% of the frame is near-black but grainy (not a solid fill), flat blocks cover only 9% of the lit part, and there is a face: the flat blocks / small palette come from crushed shadows, not counted as rendered texture
  - Photographic texture: noise σ=0.15, 135 colours, 25% flat blocks
  - Platform transcode (YouTube) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: Film / TV footage: the picture is cut from an existing film, series or short drama; a remake has to find the same clip in the source and cut it (rights belong to the studio, commercial use needs a licence); without the source, shoot it yourself with the same shot size, camera setup and lighting, or approximate it with AI; real material the user must supply: clip from a film / series (whole frame)

</details>

<details class="ref"><summary>#48 00:47.214–00:48.757 · live action + code / editor overlays (subtitles); brings in real material (live footage)</summary>

![shot_048](shots/shot_048.jpg)

**Visible on screen** (check against the frames)
- Picture: Host full frame
- Acting: animated, conversati (medium) · eyes to camera, raised eyebrows, open-mouth emphasis
- Camera / lighting: close-up; moving camera (gimbal / handheld pan); night / low-light ambient, no dedicated fill; key light frame right, three-quarter front; lighting ratio about 1.9:1 (0.9 stops); soft light (wide lit-to-shadow ramp)
- Text track (subtitle/middle): But here's / the spookiest part.
- [AI assistant review] Full-frame real person on camera in a home-studio setup (black cap and hoodie, shelves and warm lights behind), natural micro-movement and hand gestures; not an AI avatar or generated clip

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: live action 72%, AI-generated video 11%, AI avatar (talking head) 6% (fused_agent)
- Material: the user's real material: live footage
- Basis (tool measurements, not necessarily visible to the eye):
  - Low-light shot: 60% of the frame is near-black but grainy (not a solid fill), flat blocks cover only 9% of the lit part, and there is a face: the flat blocks / small palette come from crushed shadows, not counted as rendered texture
  - Photographic texture: noise σ=0.07, 46 colours, 39% flat blocks
  - Platform transcode (YouTube) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: Source is live action: reshoot per the shooting plan (shot size / camera setup / lighting); run rea-video plan --mode ai to remake with AI instead; real material the user must supply: live footage (whole frame)

</details>

<details class="ref"><summary>#49 00:48.757–00:51.259 · film / TV footage + code / editor overlays (subtitles); brings in real material (clip from a film / series)</summary>

![shot_049](shots/shot_049.jpg)

**Visible on screen** (check against the frames)
- Picture: Nolan in dark interview above host
- Acting: animated, conversati (medium) · eyes to camera, raised eyebrows, open-mouth emphasis
- Framing / light: medium close-up; centred; key light frame right, three-quarter front; soft light (wide lit-to-shadow ramp); neutral tone
- Text track (subtitle/middle): The real reason / Nolan doesn't / believe in CGI...
- [AI assistant review] Top half is borrowed film, news or stock footage (recognizable movie scenes, press photos, production stills) stacked over the host on camera in the bottom half; no AI artifacts (stable faces, real texts and objects)

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: film / TV footage 50%, live action 23%, AI-generated video 12% (fused_agent)
- ⚠️ To confirm: film / TV footage rests on a single image reader (the tools cannot measure this class): film / TV footage is easily confused with AI dramas and self-shot footage, take another look
- Material: film / TV source (rights belong to the studio): clip from a film / series
- Basis (tool measurements, not necessarily visible to the eye):
  - Low-light shot: 64% of the frame is near-black but grainy (not a solid fill), flat blocks cover only 7% of the lit part, and there is a face: the flat blocks / small palette come from crushed shadows, not counted as rendered texture
  - Photographic texture: noise σ=0.06, 104 colours, 38% flat blocks
  - Platform transcode (YouTube) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: Film / TV footage: the picture is cut from an existing film, series or short drama; a remake has to find the same clip in the source and cut it (rights belong to the studio, commercial use needs a licence); without the source, shoot it yourself with the same shot size, camera setup and lighting, or approximate it with AI; real material the user must supply: clip from a film / series (whole frame)

</details>

<details class="ref"><summary>#50 00:51.259–00:53.970 · live action + code / editor overlays (subtitles); brings in real material (live footage)</summary>

![shot_050](shots/shot_050.jpg)

**Visible on screen** (check against the frames)
- Picture: Host full frame smiling
- Acting: animated, conversati (medium) · eyes to camera, raised eyebrows, open-mouth emphasis
- Camera / lighting: close-up; handheld; three-quarter key + fill (standard set-up); key light frame right, three-quarter front; lighting ratio about 1.7:1 (0.8 stops); soft light (wide lit-to-shadow ramp)
- Text track (subtitle/middle): He says it doesn't feel / threatening enough / when you watch it back.
- [AI assistant review] Full-frame real person on camera in a home-studio setup (black cap and hoodie, shelves and warm lights behind), natural micro-movement and hand gestures; not an AI avatar or generated clip

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: live action 72%, AI-generated video 11%, AI avatar (talking head) 6% (fused_agent)
- Material: the user's real material: live footage
- Basis (tool measurements, not necessarily visible to the eye):
  - Low-light shot: 60% of the frame is near-black but grainy (not a solid fill), flat blocks cover only 9% of the lit part, and there is a face: the flat blocks / small palette come from crushed shadows, not counted as rendered texture
  - Photographic texture: noise σ=0.06, 48 colours, 40% flat blocks
  - Platform transcode (YouTube) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: Source is live action: reshoot per the shooting plan (shot size / camera setup / lighting); run rea-video plan --mode ai to remake with AI instead; real material the user must supply: live footage (whole frame)

</details>

<details class="ref"><summary>#51 00:53.970–00:57.808 · film / TV footage + code / editor overlays (static graphics); brings in real material (clip from a film / series)</summary>

![shot_051](shots/shot_051.jpg)

**Visible on screen** (check against the frames)
- Picture: Full-frame Dark Knight hospital demolition, Joker in nurse costume walking, no host
- Framing / light: medium close-up; centred; key light frame left, three-quarter front; medium-soft; neutral tone
- Text track (title/top): And if you were wondering... / Yes.
- [AI assistant review] Full-frame existing footage / news stock, no host; real explosion, real location; stable physics, no generative artifacts

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: film / TV footage 43%, live action 20%, 3D render 10% (fused_agent)
- ⚠️ To confirm: film / TV footage rests on a single image reader (the tools cannot measure this class): film / TV footage is easily confused with AI dramas and self-shot footage, take another look
- Material: film / TV source (rights belong to the studio): clip from a film / series
- Basis (tool measurements, not necessarily visible to the eye):
  - Rendered texture: 50% flat colour blocks, 95% of pixels use only 59 colours, 33% axis-aligned edges
  - Platform transcode (YouTube) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: Film / TV footage: the picture is cut from an existing film, series or short drama; a remake has to find the same clip in the source and cut it (rights belong to the studio, commercial use needs a licence); without the source, shoot it yourself with the same shot size, camera setup and lighting, or approximate it with AI; real material the user must supply: clip from a film / series (whole frame)

</details>

<details class="ref"><summary>#52 00:57.808–00:59.893 · film / TV footage + code / editor overlays (title); brings in real material (clip from a film / series)</summary>

![shot_052](shots/shot_052.jpg)

**Visible on screen** (check against the frames)
- Picture: Full-frame hospital explosion news-style still with caption box
- Framing / light: medium shot; centred; camera push-in; key light frontal (from the camera side; both sides of the subject about equally bright); soft light (almost no lit / shadow edge); neutral tone
- Text track (title/top): Christopher Nolan really blew / up a hospital for this scene. / up a hospital for this scene
- Text track (title/top): in The Dark Knight. / in The Dark Knight
- [AI assistant review] Full-frame existing footage / news stock, no host; real explosion, real location; stable physics, no generative artifacts

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: film / TV footage 47%, live action 22%, AI-generated video 11% (fused_agent)
- ⚠️ To confirm: film / TV footage rests on a single image reader (the tools cannot measure this class): film / TV footage is easily confused with AI dramas and self-shot footage, take another look
- Material: film / TV source (rights belong to the studio): clip from a film / series
- Basis (tool measurements, not necessarily visible to the eye):
  - Platform transcode (YouTube) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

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
