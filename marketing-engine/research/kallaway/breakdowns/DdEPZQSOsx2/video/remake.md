---
videomd: 1
part: remake
tokens: 3856
---

## Remake plan

### Step by step

This is a motion-graphics explainer. Do the steps in this order; the detail for each is in the matching subsection below. 30% of the time is a talking head; its steps are included.

1. **Write the content**: write yours in the same 9 steps as the original (narrative line under “Content and structure”)
2. **Collect material**: the real material in the picture (UI screenshot, live footage, embedded video clip, AI-generated image, screen recording) needs the original files, listed under “What to prepare”; one reference image per recurring character to lock appearance across shots: Kallaway
3. **Shoot**: phone held vertical, mostly close-up, eye level; light: low key (subject lit on its own, background held black) — one tightly controlled key lights only the subject, one LED with a gridded softbox / snoot, from the front-side; grade: natural (close to the original colours) (setups under “Shoot”)
4. **Motion graphics**: have the agent make an editable first version and change the text and pictures on top of it rather than starting from scratch; the first version is only a start, where it differs from the original is under “Code build”
5. **Voice**: the original is TTS voice-over; record it yourself or use TTS; 12 lines with their pace in the script table under “Sound”; delivery per “Acting and emotion”
6. **Edit**: follow the order and lengths in the shot list; the original has 17 shots at 5.4s each; 2 transitions under “Edit”
7. **Subtitles and styled text**: import `packaging/subtitles.srt` and replace the words; timing and style under “Packaging layer”
8. **Sound effects**: 17; place similar ones from a library at the times under “Sound”
9. **Put it together and compare**: hand the shots you made to the agent; it places them on the original timeline, keeps the original where yours are missing, and renders a side-by-side comparison with the original

**live action 7 shots → 1 scene, 2 camera setups; code render / screen capture 10 shots → 1 code project (8 parts)**

### Shooting scenes

Shoot every shot of one scene before moving to the next; within a scene, shoot the wider sizes first and the close-ups last so the lighting is set only once. Leave about 1s of handle at both ends of every take.

**S1**: shots #2, #4, #8, #10, #12, #14, #16 (27.29s on screen); home studio, dark room, practical lights, soft front key
- Lighting: one big soft key in front plus coloured practical tubes in a dark room
- Setup close-up · handheld · pan / track: shots #2, 1.58s on screen, shoot about 3.6s
- Setup close-up · moving camera (gimbal / handheld pan) · pull-out/push-in: shots #4, #8, #10, #12, #14, #16, 25.71s on screen, shoot about 37.7s

### Code composition

Have a strong coding model (such as Claude Opus 5.5 or later, or the Gemini 4 series) rebuild it in code as one project, optionally on an HTML video framework such as HyperFrames or Remotion: cuts, transitions and each shot's key frames from "Rhythm and key frames", layout, colours and elements from the scenes below. Text and UI are 100% controllable, changing copy is a data change.

`rea-video code-remake <breakdown folder>` only makes a quick draft: it renders `code/remake.mp4` from each scene's sampled points / cut-out, motion and background glow and scores it. Particles, point clouds and data visualisations on a dark ground come close; an illustrated character's acting and morph transitions do not.

- Part 1: shots #1 (0.0–3.0s)
- Part 2: shots #3 (4.6–11.4s)
- Part 3: shots #5–#7 (15.8–29.8s)
- Part 4: shots #9 (31.8–47.4s)
- Part 5: shots #11 (51.0–55.5s)
- Part 6: shots #13 (59.6–63.2s)
- Part 7: shots #15 (67.4–71.4s)
- Part 8: shots #17 (78.8–91.2s)

Remake assets (all in the report folder; hand them over together with the data below to whoever writes the code, or to an LLM):
- `shots/shot_XXX_first.jpg` / `_last.jpg`: first / last frame of each shot at full size, for layout, type size and margins
- `shots/shot_XXX_strip.jpg`: key frames about every 0.5 s, to follow the animation
- `shots/shot_XXX_elements.jpg` and `_el_NN.jpg` / `_st_NN.jpg` / `_ly_NN.jpg`: full-size crop of every element once settled, numbered as in the motion timeline; redraw shapes from them, cut out icons, logos and illustrations that cannot be redrawn
- `packaging/overlays.ass`, `packaging/timeline.json`: timing, position and colour of the text

How to build the pictures (by the measured picture type):
- data chart: SVG / D3 scales for axes and marks, numbers counted up with interpolate(), bars / lines grown with spring()
- kinetic type: Word-by-word spring() entrances (offset + scale + opacity), highlight boxes on key words; match font, size and leading from the frame
- vector shapes: SVG shapes + interpolate() / spring() keyframes, positions and timing measured from the frame

| Shot | Time | Build | Picture | Camera | Colours | On-screen text |
|---|---|---|---|---|---|---|
| #1 | 0.0–3.0s | data chart | Light dotted ground; title 'This New Type Of Content Is Going Crazy Viral Right Now' (italic serif 'Crazy Viral'); a 3x3 grid of real reel thumbnails pops in with green view pills 4.1M, 3.1M, 1.6M, 3.4M, 1.1M, 2.4M (type 3). | static | white | KITH / This New Type Of / Is Going Crazy Viral Right Now / This New Type Of Content / Jordan / pushing |
| #3 | 4.6–11.4s | data chart | Title 'This Is How Social Media Used To Look Like Before'; a horizontal timeline 2021→2024 with red dots branches into 'Entertainment' and 'Educational', each with an Instagram profile grid (@MrBeast, @Kallawaymarketing) (types 14 + 7). | static frame, elements move inside it | white, orange | 2024 / This Is How Social Media / Used To Look Like Before / @MrBeast |
| #5 | 15.8–28.4s | data chart | Timeline adds a third node 'Storytelling'; embedded reels ('INSTANT COLOR GRADE' with glow arcs, then an @omgadrian reel) with italic serif side notes 'Amazing at building authority' (types 14 + 2). | static frame, elements move inside it | white, red | COLOR GRADE / This Is How Social Media / Used To Look Like Before / INSTANT |
| #6 | 28.4–28.9s | kinetic type | Same scene; the @omgadrian reel swaps to a car-wheel shot, side note 'Tough to' types in (type 2). | static frame, elements move inside it | white, orange | KITH / Tough / it's / This Is How Social Media. / Used To Look Like Before |
| #7 | 28.9–29.8s | kinetic type | Same scene; 'Tough to scale' completes next to the wheel reel (type 2). | static frame, elements move inside it | white | Tough to scale / This Is How Social Media / Used To Look Like Before |
| #9 | 31.8–47.4s | data chart | Title 'This Is How AI Changed Social Media Forever' (italic serif 'Changed'); timeline 2025→2026, an AI-generated room image card, the education branch splits into 'Application / Tactical Edu. / Eduslop'; an eduslop example reel '$21.7M content strategist breaks down viral reel' (types 14 + 2). | static frame, elements move inside it | white, orange | This Is How AI Changed. / Social Media Forever / This Is How AI Changed |
| #11 | 51.0–55.5s | data chart | Horizontal carousel of real reels on the tree under 'Tactical Edu.', including '30 days of content' calendar-style reels and a '6/5' counter (types 3 + 15). | static frame, elements move inside it | white | KITH / Tactical Edu. / Here'showto / PLAN / 30 / SL |
| #13 | 59.6–63.2s | vector shapes | Carousel switches to the 'Application' node: real reels including a fitness-band product reel and '1 Winning' (type 3). | picture drifts right | white, blue | KITH / FUEL |
| #15 | 67.4–71.4s | vector shapes | Labels 'Scenarios / Case Studies / Hypotheticals / Live Builds' over a carousel of real reels with an 'Application' tag (types 3 + 4). | picture drifts left | white, blue, orange | KITH / Application / Scenar / Scenarios / CaseStu / cenarios |
| #17 | 78.8–91.2s | kinetic type | 78.8-84.5: title 'These Formats Will Change Social Media Forever' (italic serif 'Change') over a five-node tree whose Storytelling / Application / Tactical Edu. nodes turn green (type 4/14). From 84.6: end card 'Comment "Format" To Get The Doc' with a red box behind 'To Get The Doc' and a grid of 14 document thumbnails filling in (type 17). | static | ground #06070a · #f6f6f6 #211f22 #dad7d8 #494444 · drawn #f2f0f0 #947d6f #4e4d42 | These Formats Will Change / Social Media Forever / These Formats will Change / Commentd / Comment "Format / To Get The Doc |

Per-shot motion timeline (measured: positions in % of frame width / height, colours sampled once the element settles; read together with the key-frame strip)

**Motion #1 0.0–3.0s · 0 events**

- No element motion measured (still picture or only slight changes)

**Motion #3 4.6–11.4s · 0 events**

- No element motion measured (still picture or only slight changes)

**Motion #5 15.8–28.4s · 0 events**

- No element motion measured (still picture or only slight changes)

**Motion #6 28.4–28.9s · 0 events**

- No element motion measured (still picture or only slight changes)

**Motion #7 28.9–29.8s · 0 events**

- No element motion measured (still picture or only slight changes)

**Motion #9 31.8–47.4s · 0 events**

- No element motion measured (still picture or only slight changes)

**Motion #11 51.0–55.5s · 0 events**

- No element motion measured (still picture or only slight changes)

**Motion #13 59.6–63.2s · 0 events**

- No element motion measured (still picture or only slight changes)

**Motion #15 67.4–71.4s · 0 events**

- No element motion measured (still picture or only slight changes)

**Motion #17 78.8–91.2s · 3 events**

- Ground #06070a; other main colours #f6f6f6 #211f22 #dad7d8 #494444; drawn layer #f2f0f0 #947d6f #4e4d42
Element crops (numbers match the motion list below; L = the continuously moving layer mid-shot and at the end, S = elements that never move), full-size files in `shots/`:

- S1. never moves: shape / text block · x 6%–40%, y 73%–94% · #867a70 · [crop](shots/shot_017_st_01.jpg)
- S2. never moves: shape / text block · x 63%–69%, y 73%–74% · #2f3d54 · [crop](shots/shot_017_st_02.jpg)
- [crop L1](shots/shot_017_ly_01.jpg) [crop L2](shots/shot_017_ly_02.jpg) · Continuous layer: 6% of the frame moves through the whole shot (x 22%–84%, y 36%–100%), e.g. drifting gradients, particle flow, breathing glow
1. 81.77–89.83s · bottom right (x 62%–100%, y 64%–100%) · changes, unfolds upward (draw-on / grow / wipe), ease-in-out · #6b5044 · [crop](shots/shot_017_el_01.jpg)
2. 83.37–86.43s · bottom right (x 69%–93%, y 64%–89%) · changes, moves downward, ease-out · #564b43 · [crop](shots/shot_017_el_02.jpg)
3. 84.43–86.43s · middle (x 4%–98%, y 6%–64%) · appears, slides rightward, linear · #f4eced · text “These Formats Will Change / Social Media Forever / Entertainment” · [crop](shots/shot_017_el_03.jpg)

### Real material in the picture (the original files are needed)

17 shots, 91.21s (100%) contain real material (screen recordings, screenshots, photos, embedded video); a model cannot stand in for them:

- **UI screenshot** (part of the frame): shots #1, #3, #17, 22.2s in all
- **live footage** (whole frame): shots #2, #4, #8, #10, #12, #14, #16, 27.3s in all
- **embedded video clip** (part of the frame): shots #5–#7, #9, #11, #13, #15, 41.8s in all
- **AI-generated image** (part of the frame): shots #9, 15.6s in all
- **screen recording** (part of the frame x24% y6% w50% h40%): shots #11, 4.5s in all

### Acting and emotion

In a prompt, describe the visible expression and movement rather than words like “happy” or “sad”, and keep it smaller rather than bigger (strong emotion words tend to give mask faces and forced smiles); get the expression right in the first frame; for shots with lines, make the voice with its delivery first and let the picture act to it. For generated shots the Face and Movement below are already in the generation-unit prompts.

**all 17 shots**

| Shot | Who | Emotion (strength) | Face | Movement / change | Delivery | How to get it |
|---|---|---|---|---|---|---|
| #1 | A (Kallaway) | confident (light) | eyes to camera, eyebrows up on key words | open-hand gestures, small lean in | — | expression in the first frame |
| #2 | A (Kallaway) | confident (strong) ★key | eyes to camera, eyebrows up on key words | open-hand gestures, small lean in | fast, clear, upbeat, punchy stress on key words | actor plays it |
| #3 | A (Kallaway) | confident (light) | eyes to camera, eyebrows up on key words | open-hand gestures, small lean in | — | expression in the first frame |
| #4 | A (Kallaway) | confident (medium) | eyes to camera, eyebrows up on key words | open-hand gestures, small lean in | fast, clear, upbeat, punchy stress on key words | actor plays it |
| #5 | A (Kallaway) | confident (light) | eyes to camera, eyebrows up on key words | open-hand gestures, small lean in | — | expression in the first frame |
| #6 | A (Kallaway) | confident (light) | eyes to camera, eyebrows up on key words | open-hand gestures, small lean in | — | expression in the first frame |
| #7 | A (Kallaway) | confident (light) | eyes to camera, eyebrows up on key words | open-hand gestures, small lean in | — | expression in the first frame |
| #8 | A (Kallaway) | confident (medium) | eyes to camera, eyebrows up on key words | open-hand gestures, small lean in | fast, clear, upbeat, punchy stress on key words | actor plays it |
| #9 | A (Kallaway) | confident (light) | eyes to camera, eyebrows up on key words | open-hand gestures, small lean in | — | expression in the first frame |
| #10 | A (Kallaway) | confident (medium) | eyes to camera, eyebrows up on key words | open-hand gestures, small lean in | fast, clear, upbeat, punchy stress on key words | actor plays it |
| #11 | A (Kallaway) | confident (light) | eyes to camera, eyebrows up on key words | open-hand gestures, small lean in | — | expression in the first frame |
| #12 | A (Kallaway) | confident (medium) | eyes to camera, eyebrows up on key words | open-hand gestures, small lean in | fast, clear, upbeat, punchy stress on key words | actor plays it |
| #13 | A (Kallaway) | confident (light) | eyes to camera, eyebrows up on key words | open-hand gestures, small lean in | — | expression in the first frame |
| #14 | A (Kallaway) | confident (strong) ★key | eyes to camera, eyebrows up on key words | open-hand gestures, small lean in | fast, clear, upbeat, punchy stress on key words | actor plays it |
| #15 | A (Kallaway) | confident (light) | eyes to camera, eyebrows up on key words | open-hand gestures, small lean in | — | expression in the first frame |
| #16 | A (Kallaway) | confident (medium) | eyes to camera, eyebrows up on key words | open-hand gestures, small lean in | fast, clear, upbeat, punchy stress on key words | actor plays it |
| #17 | A (Kallaway) | confident (light) | eyes to camera, eyebrows up on key words | open-hand gestures, small lean in | — | expression in the first frame |

- **expression in the first frame**: Get the expression right in the first frame; the prompt only describes the motion and the change
- **actor plays it**: Filmed: hand the face, movement and delivery to the actor as direction, and rehearse the pauses and tone against the original once
