---
videomd: 1
part: remake
tokens: 8658
---

## Remake plan

### Step by step

This is a motion-graphics explainer. Do the steps in this order; the detail for each is in the matching subsection below. 27% of the time is a talking head; its steps are included.

1. **Write the content**: write yours in the same 19 steps as the original (narrative line under “Content and structure”)
2. **Collect material**: the real material in the picture (UI screenshot, embedded video clip, live footage) needs the original files, listed under “What to prepare”; one reference image per recurring character to lock appearance across shots: Kane Kallaway
3. **Shoot**: phone held vertical, mostly close-up; light: low key (subject lit on its own, background held black) — one tightly controlled key lights only the subject, one LED with a gridded softbox / snoot, from the front-side; grade: natural (close to the original colours) (setups under “Shoot”)
4. **Motion graphics**: have the agent make an editable first version and change the text and pictures on top of it rather than starting from scratch; the first version is only a start, where it differs from the original is under “Code build”
5. **Voice**: the original is TTS voice-over; record it yourself or use TTS; 10 lines with their pace in the script table under “Sound”; delivery per “Acting and emotion”
6. **Edit**: follow the order and lengths in the shot list; the original has 25 shots at 4.7s each; 5 transitions under “Edit”
7. **Subtitles and styled text**: import `packaging/subtitles.srt` and replace the words; timing and style under “Packaging layer”
8. **Music**: find a track at the same tempo and mood (source: to confirm, about 120 BPM, F major)
9. **Sound effects**: 33; place similar ones from a library at the times under “Sound”
10. **Put it together and compare**: hand the shots you made to the agent; it places them on the original timeline, keeps the original where yours are missing, and renders a side-by-side comparison with the original

**live action 10 shots → 1 scene, 2 camera setups; code render / screen capture 15 shots → 1 code project (10 parts)**

### Shooting scenes

Shoot every shot of one scene before moving to the next; within a scene, shoot the wider sizes first and the close-ups last so the lighting is set only once. Leave about 1s of handle at both ends of every take.

**S1**: shots #2, #5, #6, #8, #11, #14, #16, #20, #22, #24 (31.82s on screen); home studio, shallow depth of field
- Lighting: low key (subject lit on its own, background held black), key light frontal, warm (about 3000–4000K)
- Setup close-up · moving camera (gimbal / handheld pan) · pull-out/push-in: shots #2, #5, #6, #8, #20, #22, #24, 18.6s on screen, shoot about 32.6s
- Setup close-up · handheld · pull-out/push-in: shots #11, #14, #16, 13.22s on screen, shoot about 19.2s

### Code composition

Have a strong coding model (such as Claude Opus 5.5 or later, or the Gemini 4 series) rebuild it in code as one project, optionally on an HTML video framework such as HyperFrames or Remotion: cuts, transitions and each shot's key frames from "Rhythm and key frames", layout, colours and elements from the scenes below. Text and UI are 100% controllable, changing copy is a data change.

`rea-video code-remake <breakdown folder>` only makes a quick draft: it renders `code/remake.mp4` from each scene's sampled points / cut-out, motion and background glow and scores it. Particles, point clouds and data visualisations on a dark ground come close; an illustrated character's acting and morph transitions do not.

- Part 1: shots #1 (0.0–4.7s)
- Part 2: shots #3, #4 (6.7–17.3s)
- Part 3: shots #7 (21.1–22.4s)
- Part 4: shots #9, #10 (25.6–37.1s)
- Part 5: shots #12, #13 (41.6–57.3s)
- Part 6: shots #15 (60.8–70.5s)
- Part 7: shots #17–#19 (75.7–93.7s)
- Part 8: shots #21 (97.6–100.5s)
- Part 9: shots #23 (104.8–108.5s)
- Part 10: shots #25 (109.9–118.3s)

Remake assets (all in the report folder; hand them over together with the data below to whoever writes the code, or to an LLM):
- `shots/shot_XXX_first.jpg` / `_last.jpg`: first / last frame of each shot at full size, for layout, type size and margins
- `shots/shot_XXX_strip.jpg`: key frames about every 0.5 s, to follow the animation
- `shots/shot_XXX_elements.jpg` and `_el_NN.jpg` / `_st_NN.jpg` / `_ly_NN.jpg`: full-size crop of every element once settled, numbered as in the motion timeline; redraw shapes from them, cut out icons, logos and illustrations that cannot be redrawn
- `packaging/overlays.ass`, `packaging/timeline.json`: timing, position and colour of the text

How to build the pictures (by the measured picture type):
- kinetic type: Word-by-word spring() entrances (offset + scale + opacity), highlight boxes on key words; match font, size and leading from the frame
- vector shapes: SVG shapes + interpolate() / spring() keyframes, positions and timing measured from the frame
- data chart: SVG / D3 scales for axes and marks, numbers counted up with interpolate(), bars / lines grown with spring()

| Shot | Time | Build | Picture | Camera | Colours | On-screen text |
|---|---|---|---|---|---|---|
| #1 | 0.0–4.7s | kinetic type | Hook scene (split screen). Title top 'How Do You Make Boring Content Addictive?' (sans + italic serif 'Boring Content Addictive?', red underline). Centre: four creator-video cards swap every ~0.25 s (man in sunglasses, 'The Benefits of Being Busy' post, bearded man, tattooed man), then a glowing white circle with a head silhouette and red brain, then a list card (Spreadsheet, Accounting, Water bottle, Corporate meeting) turning red. Bottom: speaker card. | static frame, elements move inside it | white, red | How Do / How Do You Make / Boring / Content / Boring Content Addictive? |
| #3 | 6.7–12.3s | kinetic type | Framework tracker: title 'Ultimate Storytelling Framework'; red node 'Ultimate Storytelling' linked by thin lines to four glass rows (New reveal, Contrast framing, Urgency, Bullseye proof) that blur in until named. | static frame, elements move inside it | ground #000204 · #19191c #343031 #8e776b #59504d · drawn #8d776d #4e4948 #efedec #94041f | Ultimate / Ultimate Storytelling / Framework / Frameworkd |
| #4 | 12.3–17.3s | kinetic type | Title 'How To Make Boring Topic Feel New'; two rounded cards: 'The old advice: Walk everyday' vs 'New study: Walking Every Day Can Reduce Early Death Risk' with 39% / 30-60 min stats; red highlight words. | static frame, elements move inside it | ground #000002 · #181718 #2b2829 #897667 #584f4d · drawn #7d6559 #9d8878 #553a3c #efefee | How To Make / Boring / Boring Topic Feel New / How To Make. |
| #7 | 21.1–22.4s | vector shapes | Grey document card titled 'Drinking water' with placeholder text lines (the boring script), speaker card below. | push in 1%/s | ground #000002 · #242627 #151517 #343233 #4b4847 · drawn #544c49 #7f7874 #a37458 #e1e4de | — |
| #9 | 25.6–34.5s | kinetic type | Title '1. New Reveal'; a document card types out 'New research shows that drinking water at a specific time of day will spike your energy more than coffee'; then Old Advice vs New Reveal documents side by side, the new one turns green-highlighted. | static frame, elements move inside it | ground #000002 · #252628 #161518 #4b4543 #3a3434 · drawn #72635c #9a8170 #494341 #e0e5e2 | 1. New Reveal / 1. New Reveal. / ice / New Reveal / Newresearch shows that / New research shows that |
| #10 | 34.5–37.1s | kinetic type | Framework tracker returns: node linked to rows, 'Contrast Framing' lights up. | static frame, elements move inside it | white, red | New reveal / Ultimate Storytelling / Frameworkd / Framework |
| #12 | 41.6–51.3s | data chart | Title '2. Contrast Framing'; two documents (Old Advice / New Reveal) collapse into one script card that types 'Now everyone knows they should drink 8 cups of water per day... turns out that number is made up and what really matters isn't how much you drink'; small pixel water-glass icons appear. | static | ground #000002 · #242526 #141417 #332e2e #484343 · drawn #71635d #998476 #4a4341 #e1e4e2 | 2. Contrast Framing |
| #13 | 51.3–57.3s | data chart | Two tall rounded cards 'Old Belief: How much?' (8 cups a day, grid of blue glass icons) and 'New Reveal: When?' (specific time, red clock icon), labels over each. | static frame, elements move inside it | ground #000204 · #121315 #282628 #474240 #cedce5 · drawn #8f7667 #554441 #eeefee #98c0d0 | 2.Contrast Framing |
| #15 | 60.8–70.5s | data chart | Tracker lights 'Urgency' row; '3. Urgency' gauge (Normal to Maximum Impact) with red 'Urgency' turbo button, needle swings to max; title becomes 'Make Your Stories 10/10 Addictive' with video cards orbiting a red circle, then head silhouette, then a 3x3 grid of 'New reveal' tiles with red Urgency button. | static frame, elements move inside it | white, red | SAMEHOOK / Ultimate Storytelling / Frameworkd / Framework / 3.Urgency / Make |
| #17 | 75.7–85.5s | data chart | Title '3. Urgency'; glass card 'How much? & when? 8 cups/day + Timing' with glass icons, below it a card 'Research journal: New study published - Drinking water & daily energy' with paper preview, then the gauge fills green. | static frame, elements move inside it | ground #020202 · #191417 #302828 #50453c #756458 · drawn #927566 #5f4341 #e1e3e3 #a1bbc6 | 3.Urgency / Howmuch?&when? / 8 cups/day+Timing / 8 cups/day+ Timinga / 8 cups/day+ Timing / 8 cups/day+ Timinge |
| #18 | 85.5–88.6s | kinetic type | Framework tracker, fourth row named 'Bullseye Proof'. | static | ground #000204 · #1d1a1e #3a3737 #958075 #675b57 · drawn #8f7a70 #514947 #eeebea #95031e | New reveal / Ultimate Storytelling / Frameworkd / Framework / Make The / Reveal Believable |
| #19 | 88.6–93.7s | kinetic type | Light off-white grid ground: title 'Make The Reveal Believable'; rows 'Drink 8 cups of water' -> 'New reveal = Timing' -> 'Professional study' joined by red lines, last row green-highlighted. | static | white | Make The / Reveal Believable |
| #21 | 97.6–100.5s | kinetic type | Light ground 'Proof Makes It Believable' with the same rows, red circle selects 'Professional study'. | static frame, elements move inside it | white | Drink 8 cups of water / New reveal = Timing / Proof Makes / It Believable |
| #23 | 104.8–108.5s | kinetic type | Framework tracker with all four rows, then red concentric rings with radial lines around the whole tree ('combined create the illusion'). | static | ground #040102 · #20171b #332d2f #8b756a #584f4d · drawn #947b6e #544b48 #ede9e9 #86051d | New reveal / Urgency / Ultimate / Ultimate Storytelling / Framework |
| #25 | 109.9–118.3s | kinetic type | Light ground end card: 'Comment "novelty" For Video + Claude Skill'; purple preview tile morphs into the reel card, then an orange 'Illusion of Novelty.skill' file icon; speaker card below. | static frame, elements move inside it | white | NOVELTY / Comment / Comment "novelty" / For / For Video / For Video + Claude |

**Picture scenes** (a new scene whenever what is drawn moves or changes shape as a whole inside a shot. `frames/` holds first / middle / last full-size frames per scene, `scene_XX_layer.png` the drawn layer of the middle frame (background and text removed, alpha by how strongly it stands out), `frames/points/scene_XX.json` samples of that layer, one `x y r g b a` per row with x, y in 0–1. Place particles, trace lines or redraw shapes from these instead of guessing from a description. `track` in `frames/scenes.json` follows the layer's centre and spread over time)

| Scene | Shot | Time | Ground | Background glow | Drawn colours | Pieces | Area (x0 y0 x1 y1) | Motion |
|---|---|---|---|---|---|---|---|---|
| scene_01 | #12 | 41.6–51.3s | #000000 | #5a534e, centre (0.44, 0.58), radius 0.38 | #8a776c #584d49 | 38 | 0.10 0.43 0.92 0.98 | near still |

When built, score it with `rea-video compare original remake --scenes frames/scenes.json -o dir` (each side's drawn layer is taken against its own ground, so a new ground colour still compares) and fix the lowest-scoring scenes first, from `compare_worst.jpg`.

Per-shot motion timeline (measured: positions in % of frame width / height, colours sampled once the element settles; read together with the key-frame strip)

**Motion #1 0.0–4.7s · 0 events**

- No element motion measured (still picture or only slight changes)

**Motion #3 6.7–12.3s · 10 events**

- Ground #000204; other main colours #19191c #343031 #8e776b #59504d; drawn layer #8d776d #4e4948 #efedec #94041f
Element crops (numbers match the motion list below; L = the continuously moving layer mid-shot and at the end, S = elements that never move), full-size files in `shots/`:

- S1. never moves: shape / text block · x 6%–44%, y 73%–98% · #827770 · [crop](shots/shot_003_st_01.jpg)
- S2. never moves: shape / text block · x 78%–94%, y 73%–100% · #4f4a46 · [crop](shots/shot_003_st_02.jpg)
- S3. never moves: shape / text block · x 53%–62%, y 85%–93% · #201b1a · [crop](shots/shot_003_st_03.jpg)
- [crop L1](shots/shot_003_ly_01.jpg) [crop L2](shots/shot_003_ly_02.jpg) · Continuous layer: 15% of the frame moves through the whole shot (x 7%–87%, y 24%–100%), e.g. drifting gradients, particle flow, breathing glow
1. 6.92–7.78s · top (x 20%–78%, y 8%–15%) · appears, slides rightward, linear · #b3b3b3 · text “Ultimate / Ultimate Storytelling / Framework” · [crop](shots/shot_003_el_01.jpg)
2. 6.92–7.78s · middle right (x 62%–84%, y 48%–50%) · appears, slides leftward, ease-out · #494949 · [crop](shots/shot_003_el_02.jpg)
3. 7.32–8.45s · middle left (x 0%–16%, y 34%–49%) · appears, unfolds rightward (draw-on / grow / wipe), ease-out · #710419 · text “Ultimate” · [crop](shots/shot_003_el_03.jpg)
4. 8.45–11.72s · bottom (x 56%–76%, y 95%–100%) · disappears, moves rightward, ease-in-out · #362c2a · [crop](shots/shot_003_el_04.jpg)
5. 9.12–11.65s · bottom right (x 60%–91%, y 72%–100%) · changes, moves rightward, ease-in-out · #141113 · [crop](shots/shot_003_el_05.jpg)
6. 11.65–11.72s · middle (x 29%–56%, y 64%–68%) · appears, instant · #999999 · text “1 framework / is the / ultimate” · [crop](shots/shot_003_el_06.jpg)
7. 12.12–12.25s · top right (x 60%–100%, y 21%–40%) · changes, moves downward, instant · #343434 · [crop](shots/shot_003_el_07.jpg)
8. 12.12–12.25s · middle (x 20%–58%, y 25%–49%) · changes, moves rightward, instant · #5b0217 · text “Ultimate / Storytelling” · [crop](shots/shot_003_el_08.jpg)
9. 12.12–12.25s · middle right (x 60%–100%, y 42%–50%) · changes, moves leftward, instant · #1e1e1e · [crop](shots/shot_003_el_09.jpg)
10. 12.12–12.25s · middle right (x 60%–100%, y 52%–60%) · changes, moves leftward, instant · #1b1b1b · [crop](shots/shot_003_el_10.jpg)

**Motion #4 12.3–17.3s · 5 events**

- Ground #000002; other main colours #181718 #2b2829 #897667 #584f4d; drawn layer #7d6559 #9d8878 #553a3c #efefee
Element crops (numbers match the motion list below; L = the continuously moving layer mid-shot and at the end, S = elements that never move), full-size files in `shots/`:

- S1. never moves: shape / text block · x 6%–47%, y 73%–98% · #837870 · [crop](shots/shot_004_st_01.jpg)
- S2. never moves: shape / text block · x 51%–62%, y 85%–92% · #1f1a19 · [crop](shots/shot_004_st_02.jpg)
- [crop L1](shots/shot_004_ly_01.jpg) [crop L2](shots/shot_004_ly_02.jpg) · Continuous layer: 11% of the frame moves through the whole shot (x 11%–100%, y 38%–100%), e.g. drifting gradients, particle flow, breathing glow
1. 12.37–13.57s · top (x 16%–84%, y 10%–19%) · appears, slides rightward, ease-in-out · #a09fa0 · text “How To Make / Boring / Boring Topic Feel New” · [crop](shots/shot_004_el_01.jpg)
2. 12.64–13.17s · middle left (x 0%–11%, y 38%–51%) · changes, unfolds rightward (draw-on / grow / wipe), ease-in-out · #000000 · [crop](shots/shot_004_el_02.jpg)
3. 14.50–16.77s · middle (x 9%–89%, y 38%–61%) · changes, unfolds upward (draw-on / grow / wipe), ease-in-out · #25191a · text “The old advice / Walk / The old advice.” · [crop](shots/shot_004_el_03.jpg)
4. 14.97–15.10s · bottom left (x 11%–40%, y 64%–71%) · changes, moves upward, instant · #000000 · [crop](shots/shot_004_el_04.jpg)
5. 15.04–15.90s · top (x 20%–80%, y 25%–35%) · appears, slides leftward, linear · #191919 · text “The old advice / Walk everyday / It's good for your health.” · [crop](shots/shot_004_el_05.jpg)

**Motion #7 21.1–22.4s · 3 events**

- Ground #000002; other main colours #242627 #151517 #343233 #4b4847; drawn layer #544c49 #7f7874 #a37458 #e1e4de
Element crops (numbers match the motion list below; L = the continuously moving layer mid-shot and at the end, S = elements that never move), full-size files in `shots/`:

- S1. never moves: shape / text block · x 31%–69%, y 26%–54% · #262626 · [crop](shots/shot_007_st_01.jpg)
- S2. never moves: shape / text block · x 44%–51%, y 70%–74% · #332d25 · [crop](shots/shot_007_st_02.jpg)
- S3. never moves: shape / text block · x 6%–69%, y 73%–98% · #7b736c · [crop](shots/shot_007_st_03.jpg)
- S4. never moves: shape / text block · x 80%–94%, y 73%–100% · #46413f · [crop](shots/shot_007_st_04.jpg)
- [crop L1](shots/shot_007_ly_01.jpg) [crop L2](shots/shot_007_ly_02.jpg) · Continuous layer: 19% of the frame moves through the whole shot (x 22%–84%, y 18%–100%), e.g. drifting gradients, particle flow, breathing glow
1. 21.13–21.80s · middle (x 27%–73%, y 21%–57%) · changes, moves leftward, ease-in-out · #262626 · text “Drinking water is good for / Drinking water is good for you” · [crop](shots/shot_007_el_01.jpg)
2. 21.13–21.66s · bottom right (x 60%–76%, y 75%–100%) · changes, unfolds downward (draw-on / grow / wipe), ease-in-out · #2c2523 · [crop](shots/shot_007_el_02.jpg)
3. 21.20–21.46s · middle (x 40%–58%, y 35%–38%) · appears, slides rightward, ease-in-out · #4d4d4d · [crop](shots/shot_007_el_03.jpg)

**Motion #9 25.6–34.5s · 6 events**

- Ground #000002; other main colours #252628 #161518 #4b4543 #3a3434; drawn layer #72635c #9a8170 #494341 #e0e5e2
Element crops (numbers match the motion list below; L = the continuously moving layer mid-shot and at the end, S = elements that never move), full-size files in `shots/`:

- S1. never moves: shape / text block · x 32%–68%, y 8%–12% · #fcfcfc · text “1. New Reveal / 1. New Reveal.” · [crop](shots/shot_009_st_01.jpg)
- S2. never moves: shape / text block · x 6%–44%, y 73%–99% · #827871 · [crop](shots/shot_009_st_02.jpg)
- S3. never moves: shape / text block · x 51%–60%, y 88%–92% · #201b1a · [crop](shots/shot_009_st_03.jpg)
- [crop L1](shots/shot_009_ly_01.jpg) [crop L2](shots/shot_009_ly_02.jpg) · Continuous layer: 14% of the frame moves through the whole shot (x 24%–82%, y 19%–100%), e.g. drifting gradients, particle flow, breathing glow
1. 29.43–33.43s · bottom right (x 71%–100%, y 62%–98%) · changes, moves upward, ease-out · #664c42 · [crop](shots/shot_009_el_01.jpg)
2. 30.43–34.43s · middle (x 7%–80%, y 20%–55%) · changes, moves downward, ease-in-out · #262626 · text “New research s / New research shows that / drinking” · [crop](shots/shot_009_el_02.jpg)
3. 30.77–33.57s · middle (x 7%–91%, y 57%–64%) · disappears, moves leftward, ease-in-out · #262626 · [crop](shots/shot_009_el_03.jpg)
4. 30.97–33.63s · top (x 29%–71%, y 16%–19%) · appears, slides rightward, ease-in-out · #525252 · text “New Reveal” · [crop](shots/shot_009_el_04.jpg)
5. 32.10–34.43s · middle (x 0%–91%, y 19%–55%) · changes, moves rightward, linear · #262626 · text “New research s / New research shows that / drinking” · [crop](shots/shot_009_el_05.jpg)
6. 33.10–33.97s · bottom (x 40%–87%, y 68%–89%) · changes, moves leftward, ease-in-out · #45342f · text “research / says / drinkingd” · [crop](shots/shot_009_el_06.jpg)

**Motion #10 34.5–37.1s · 0 events**

- No element motion measured (still picture or only slight changes)

**Motion #12 41.6–51.3s · 7 events**

- Ground #000002; other main colours #242526 #141417 #332e2e #484343; drawn layer #71635d #998476 #4a4341 #e1e4e2
Element crops (numbers match the motion list below; L = the continuously moving layer mid-shot and at the end, S = elements that never move), full-size files in `shots/`:

- S1. never moves: shape / text block · x 24%–76%, y 12%–15% · #f8f8f8 · text “2. Contrast Framing” · [crop](shots/shot_012_st_01.jpg)
- S2. never moves: shape / text block · x 6%–47%, y 73%–99% · #817770 · [crop](shots/shot_012_st_02.jpg)
- S3. never moves: shape / text block · x 51%–58%, y 87%–92% · #1f1a19 · [crop](shots/shot_012_st_03.jpg)
- [crop L1](shots/shot_012_ly_01.jpg) [crop L2](shots/shot_012_ly_02.jpg) · Continuous layer: 14% of the frame moves through the whole shot (x 20%–82%, y 21%–100%), e.g. drifting gradients, particle flow, breathing glow
1. 41.69–51.02s · top right (x 80%–91%, y 24%–29%) · appears, unfolds upward (draw-on / grow / wipe), ease-in-out · #3e3e3e · [crop](shots/shot_012_el_01.jpg)
2. 42.69–43.02s · middle right (x 89%–91%, y 31%–55%) · disappears, linear · #272727 · [crop](shots/shot_012_el_02.jpg)
3. 42.96–43.42s · middle right (x 67%–89%, y 31%–55%) · changes, moves leftward, ease-in-out · #000000 · text “your energy more than coffee” · [crop](shots/shot_012_el_03.jpg)
4. 43.62–44.69s · middle (x 53%–76%, y 34%–60%) · disappears, moves downward, linear · #000000 · [crop](shots/shot_012_el_04.jpg)
5. 46.42–48.89s · middle (x 16%–78%, y 20%–64%) · changes, moves upward, ease-in-out · #383838 · text “Old Advice. / New Reveal / New research shows that” · [crop](shots/shot_012_el_05.jpg)
6. 47.76–48.22s · middle (x 22%–44%, y 64%–65%) · appears, ease-in-out · #171717 · [crop](shots/shot_012_el_06.jpg)
7. 50.29–51.22s · middle (x 7%–87%, y 20%–64%) · changes, moves leftward, ease-in · #2a2829 · text “Old Advice. / New Reveal / New research shows that” · [crop](shots/shot_012_el_07.jpg)

**Motion #13 51.3–57.3s · 7 events**

- Ground #000204; other main colours #121315 #282628 #474240 #cedce5; drawn layer #8f7667 #554441 #eeefee #98c0d0
Element crops (numbers match the motion list below; L = the continuously moving layer mid-shot and at the end, S = elements that never move), full-size files in `shots/`:

- S1. never moves: shape / text block · x 6%–47%, y 73%–98% · #837a71 · [crop](shots/shot_013_st_01.jpg)
- S2. never moves: shape / text block · x 51%–60%, y 87%–93% · #1f1a1a · [crop](shots/shot_013_st_02.jpg)
- [crop L1](shots/shot_013_ly_01.jpg) [crop L2](shots/shot_013_ly_02.jpg) · Continuous layer: 7% of the frame moves through the whole shot (x 33%–91%, y 65%–100%), e.g. drifting gradients, particle flow, breathing glow
1. 51.33–51.99s · top (x 24%–93%, y 15%–20%) · changes, moves leftward, linear · #6e6e6e · text “2.Contrast Framing” · [crop](shots/shot_013_el_01.jpg)
2. 51.33–51.99s · top left (x 18%–38%, y 24%–28%) · appears, slides leftward, linear · #646263 · text “Old Belief” · [crop](shots/shot_013_el_02.jpg)
3. 51.33–52.19s · middle (x 7%–93%, y 29%–60%) · appears, slides rightward, linear · #121212 · text “How much? / When? / 8 cups” · [crop](shots/shot_013_el_03.jpg)
4. 53.59–55.66s · bottom right (x 80%–100%, y 66%–99%) · changes, moves upward, ease-in-out · #54453d · [crop](shots/shot_013_el_04.jpg)
5. 53.66–54.66s · middle left (x 13%–42%, y 32%–56%) · appears, slides upward, linear · #81d8ec · text “How much? / 8 cups / 8 cups a day” · [crop](shots/shot_013_el_05.jpg)
6. 55.66–56.13s · top right (x 60%–84%, y 24%–28%) · appears, linear · #505050 · text “Ra / New Reveal” · [crop](shots/shot_013_el_06.jpg)
7. 55.86–56.53s · middle right (x 58%–87%, y 32%–54%) · appears, slides rightward, ease-out · #efcdd2 · text “When? / Specific / Specific time” · [crop](shots/shot_013_el_07.jpg)

**Motion #15 60.8–70.5s · 0 events**

- No element motion measured (still picture or only slight changes)

**Motion #17 75.7–85.5s · 6 events**

- Ground #020202; other main colours #191417 #302828 #50453c #756458; drawn layer #927566 #5f4341 #e1e3e3 #a1bbc6
Element crops (numbers match the motion list below; L = the continuously moving layer mid-shot and at the end, S = elements that never move), full-size files in `shots/`:

- S1. never moves: shape / text block · x 32%–38%, y 8%–11% · #fbfbfb · [crop](shots/shot_017_st_01.jpg)
- S2. never moves: shape / text block · x 62%–68%, y 8%–12% · #fcfafb · [crop](shots/shot_017_st_02.jpg)
- S3. never moves: shape / text block · x 6%–47%, y 73%–99% · #827871 · [crop](shots/shot_017_st_03.jpg)
- S4. never moves: shape / text block · x 51%–60%, y 86%–94% · #201b1a · [crop](shots/shot_017_st_04.jpg)
- [crop L1](shots/shot_017_ly_01.jpg) [crop L2](shots/shot_017_ly_02.jpg) · Continuous layer: 13% of the frame moves through the whole shot (x 27%–96%, y 16%–100%), e.g. drifting gradients, particle flow, breathing glow
1. 76.90–84.17s · bottom right (x 47%–91%, y 38%–98%) · changes, moves rightward, ease-in-out · #3b1f22 · text “example, / could be / likea” · [crop](shots/shot_017_el_01.jpg)
2. 77.90–81.57s · middle left (x 9%–24%, y 38%–68%) · appears, slides upward, ease-out · #161616 · text “published:today / published: t” · [crop](shots/shot_017_el_02.jpg)
3. 81.30–85.03s · middle right (x 51%–87%, y 19%–95%) · changes, moves upward, ease-out · #28130b · text “How much? & when? / 8 cups/day+ Timing / example,” · [crop](shots/shot_017_el_03.jpg)
4. 81.57–81.70s · top (x 38%–64%, y 6%–12%) · changes, moves upward, instant · #010101 · text “3.Urgency” · [crop](shots/shot_017_el_04.jpg)
5. 83.57–85.37s · middle (x 20%–62%, y 40%–69%) · changes, moves leftward, ease-in-out · #341914 · text “example, / could be / likea” · [crop](shots/shot_017_el_05.jpg)
6. 84.10–85.37s · top (x 16%–73%, y 15%–35%) · changes, moves leftward, ease-in · #3f3d3d · text “How much? & when? / 8 cups/day+ Timing / Howmuch?&when?” · [crop](shots/shot_017_el_06.jpg)

**Motion #18 85.5–88.6s · 5 events**

- Ground #000204; other main colours #1d1a1e #3a3737 #958075 #675b57; drawn layer #8f7a70 #514947 #eeebea #95031e
Element crops (numbers match the motion list below; L = the continuously moving layer mid-shot and at the end, S = elements that never move), full-size files in `shots/`:

- S1. never moves: shape / text block · x 20%–78%, y 7%–15% · #fcfcfc · text “Ultimate Storytelling / Frameworkd / Framework” · [crop](shots/shot_018_st_01.jpg)
- S2. never moves: shape / text block · x 6%–47%, y 73%–98% · #817770 · [crop](shots/shot_018_st_02.jpg)
- S3. never moves: shape / text block · x 87%–94%, y 73%–76% · #594f4d · [crop](shots/shot_018_st_03.jpg)
- S4. never moves: shape / text block · x 51%–60%, y 85%–93% · #201b1a · [crop](shots/shot_018_st_04.jpg)
- [crop L1](shots/shot_018_ly_01.jpg) [crop L2](shots/shot_018_ly_02.jpg) · Continuous layer: 15% of the frame moves through the whole shot (x 7%–87%, y 22%–100%), e.g. drifting gradients, particle flow, breathing glow
1. 85.53–86.46s · middle (x 33%–100%, y 22%–50%) · changes, moves leftward, ease-out · #131213 · text “New reveal / Contrast / Framing” · [crop](shots/shot_018_el_01.jpg)
2. 85.53–86.66s · middle right (x 87%–100%, y 52%–60%) · disappears, unfolds leftward (draw-on / grow / wipe), ease-in-out · #282828 · [crop](shots/shot_018_el_02.jpg)
3. 85.53–87.99s · bottom right (x 60%–100%, y 74%–100%) · changes, unfolds rightward (draw-on / grow / wipe), ease-in-out · #2c2933 · [crop](shots/shot_018_el_03.jpg)
4. 85.99–87.93s · bottom right (x 56%–100%, y 71%–100%) · changes, unfolds leftward (draw-on / grow / wipe), ease-out · #211e21 · [crop](shots/shot_018_el_04.jpg)
5. 88.39–88.53s · middle (x 0%–87%, y 21%–59%) · changes, moves leftward, instant · #220b17 · text “New reveal / Contrast / Framing” · [crop](shots/shot_018_el_05.jpg)

**Motion #19 88.6–93.7s · 0 events**

- No element motion measured (still picture or only slight changes)

**Motion #21 97.6–100.5s · 0 events**

- No element motion measured (still picture or only slight changes)

**Motion #23 104.8–108.5s · 5 events**

- Ground #040102; other main colours #20171b #332d2f #8b756a #584f4d; drawn layer #947b6e #544b48 #ede9e9 #86051d
Element crops (numbers match the motion list below; L = the continuously moving layer mid-shot and at the end, S = elements that never move), full-size files in `shots/`:

- S1. never moves: shape / text block · x 6%–58%, y 73%–99% · #7f766f · [crop](shots/shot_023_st_01.jpg)
- S2. never moves: shape / text block · x 80%–94%, y 73%–79% · #544c48 · [crop](shots/shot_023_st_02.jpg)
- S3. never moves: shape / text block · x 60%–62%, y 80%–82% · #faf9e9 · [crop](shots/shot_023_st_03.jpg)
- S4. never moves: shape / text block · x 91%–94%, y 80%–85% · #495b6f · [crop](shots/shot_023_st_04.jpg)
- [crop L1](shots/shot_023_ly_01.jpg) [crop L2](shots/shot_023_ly_02.jpg) · Continuous layer: 22% of the frame moves through the whole shot (x 18%–84%, y 20%–100%), e.g. drifting gradients, particle flow, breathing glow
1. 104.84–106.44s · middle (x 9%–91%, y 14%–65%) · appears, slides leftward, ease-in-out · #201116 · text “Ultimate / 4 steps / Ultimate Storytelling” · [crop](shots/shot_023_el_01.jpg)
2. 104.84–105.17s · middle left (x 0%–7%, y 32%–49%) · appears, linear · #580419 · [crop](shots/shot_023_el_02.jpg)
3. 104.97–105.50s · middle (x 47%–73%, y 45%–49%) · appears, slides rightward, ease-in-out · #434343 · text “Urgency” · [crop](shots/shot_023_el_03.jpg)
4. 105.37–106.64s · middle (x 47%–73%, y 45%–49%) · appears, linear · #484848 · text “Urgency” · [crop](shots/shot_023_el_04.jpg)
5. 107.57–108.37s · middle (x 18%–82%, y 25%–65%) · changes, moves upward, ease-in-out · #160f11 · text “Ultimate / 4 steps / New reveal” · [crop](shots/shot_023_el_05.jpg)

**Motion #25 109.9–118.3s · 0 events**

- No element motion measured (still picture or only slight changes)

### Real material in the picture (the original files are needed)

13 shots, 54.72s (46%) contain real material (screen recordings, screenshots, photos, embedded video); a model cannot stand in for them:

- **UI screenshot** (part of the frame): shots #1, #15, #25, 22.9s in all
- **embedded video clip** (part of the frame): shots #1, 4.7s in all
- **live footage** (whole frame): shots #2, #5, #6, #8, #11, #14, #16, #20, #22, #24, 31.8s in all

### Acting and emotion

In a prompt, describe the visible expression and movement rather than words like “happy” or “sad”, and keep it smaller rather than bigger (strong emotion words tend to give mask faces and forced smiles); get the expression right in the first frame; for shots with lines, make the voice with its delivery first and let the picture act to it. For generated shots the Face and Movement below are already in the generation-unit prompts.

| Shot | Who | Emotion (strength) | Face | Movement / change | Delivery | How to get it |
|---|---|---|---|---|---|---|
| #2 | Kane Kallaway | engaged, upbeat teac (medium) | direct to camera, raised brows, occasional smile | left hand holds a small object at chest, right hand gestures to count/emphasize | fast, wide pitch movement | actor plays it |
| #5 | Kane Kallaway | engaged, upbeat teac (medium) | direct to camera, raised brows, occasional smile | left hand holds a small object at chest, right hand gestures to count/emphasize | fast, wide pitch movement | actor plays it |
| #6 | Kane Kallaway | engaged, upbeat teac (medium) | direct to camera, raised brows, occasional smile | left hand holds a small object at chest, right hand gestures to count/emphasize | fast, wide pitch movement | actor plays it |
| #8 | Kane Kallaway | engaged, upbeat teac (medium) | direct to camera, raised brows, occasional smile | left hand holds a small object at chest, right hand gestures to count/emphasize | fast, wide pitch movement | actor plays it |
| #11 | Kane Kallaway | engaged, upbeat teac (medium) | direct to camera, raised brows, occasional smile | left hand holds a small object at chest, right hand gestures to count/emphasize | fast, wide pitch movement | actor plays it |
| #14 | Kane Kallaway | engaged, upbeat teac (medium) | direct to camera, raised brows, occasional smile | left hand holds a small object at chest, right hand gestures to count/emphasize | fast, wide pitch movement | actor plays it |
| #16 | Kane Kallaway | engaged, upbeat teac (medium) | direct to camera, raised brows, occasional smile | left hand holds a small object at chest, right hand gestures to count/emphasize | fast, wide pitch movement | actor plays it |
| #20 | Kane Kallaway | engaged, upbeat teac (medium) | direct to camera, raised brows, occasional smile | left hand holds a small object at chest, right hand gestures to count/emphasize | fast, wide pitch movement | actor plays it |
| #22 | Kane Kallaway | engaged, upbeat teac (medium) | direct to camera, raised brows, occasional smile | left hand holds a small object at chest, right hand gestures to count/emphasize | fast, wide pitch movement | actor plays it |
| #24 | Kane Kallaway | engaged, upbeat teac (medium) | direct to camera, raised brows, occasional smile | left hand holds a small object at chest, right hand gestures to count/emphasize | fast, wide pitch movement | actor plays it |

- **actor plays it**: Filmed: hand the face, movement and delivery to the actor as direction, and rehearse the pauses and tone against the original once
