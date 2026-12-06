---
videomd: 1
part: remake
tokens: 11736
---

## Remake plan

### Step by step

This is a motion-graphics explainer. Do the steps in this order; the detail for each is in the matching subsection below. 28% of the time is a talking head; its steps are included.

1. **Write the content**: write yours in the same 11 steps as the original (narrative line under “Content and structure”)
2. **Collect material**: the real material in the picture (embedded video clip, UI screenshot, live footage) needs the original files, listed under “What to prepare”; one reference image per recurring character to lock appearance across shots: Kallaway
3. **Shoot**: phone held vertical, mostly close-up, eye level; light: low key (subject lit on its own, background held black) — one tightly controlled key lights only the subject, one LED with a gridded softbox / snoot, from the front-side; grade: natural (close to the original colours) (setups under “Shoot”)
4. **Motion graphics**: have the agent make an editable first version and change the text and pictures on top of it rather than starting from scratch; the first version is only a start, where it differs from the original is under “Code build”
5. **Voice**: the original is TTS voice-over; record it yourself or use TTS; 21 lines with their pace in the script table under “Sound”; delivery per “Acting and emotion”
6. **Edit**: follow the order and lengths in the shot list; the original has 29 shots at 4.6s each; 6 transitions under “Edit”
7. **Subtitles and styled text**: import `packaging/subtitles.srt` and replace the words; timing and style under “Packaging layer”
8. **Music**: find a track at the same tempo and mood (source: to confirm, about 91 BPM, F major)
9. **Sound effects**: 32; place similar ones from a library at the times under “Sound”
10. **Put it together and compare**: hand the shots you made to the agent; it places them on the original timeline, keeps the original where yours are missing, and renders a side-by-side comparison with the original

**live action 11 shots → 1 scene, 3 camera setups; code render / screen capture 18 shots → 1 code project (11 parts)**

### Shooting scenes

Shoot every shot of one scene before moving to the next; within a scene, shoot the wider sizes first and the close-ups last so the lighting is set only once. Leave about 1s of handle at both ends of every take.

**S1**: shots #3, #5, #9, #11, #15, #17, #19, #21, #24, #27, #29 (37.16s on screen); home studio, dark room, neon tubes, soft front key
- Lighting: one big soft key in front plus coloured practical tubes in a dark room
- Setup close-up · moving camera (gimbal / handheld pan) · pan / track/pull-out/push-in/static: shots #3, #5, #9, #19, #27, 14.36s on screen, shoot about 24.4s
- Setup close-up · handheld · pull-out/push-in/static: shots #11, #15, #17, #24, #29, 19.44s on screen, shoot about 29.4s
- Setup close-up · fixed camera (tripod / mount / on the desk) · static: shots #21, 3.36s on screen, shoot about 5.4s

### Code composition

Have a strong coding model (such as Claude Opus 5.5 or later, or the Gemini 4 series) rebuild it in code as one project, optionally on an HTML video framework such as HyperFrames or Remotion: cuts, transitions and each shot's key frames from "Rhythm and key frames", layout, colours and elements from the scenes below. Text and UI are 100% controllable, changing copy is a data change.

`rea-video code-remake <breakdown folder>` only makes a quick draft: it renders `code/remake.mp4` from each scene's sampled points / cut-out, motion and background glow and scores it. Particles, point clouds and data visualisations on a dark ground come close; an illustrated character's acting and morph transitions do not.

- Part 1: shots #1, #2 (0.0–5.8s)
- Part 2: shots #4 (6.6–12.6s)
- Part 3: shots #6–#8 (15.6–31.2s)
- Part 4: shots #10 (33.6–40.2s)
- Part 5: shots #12–#14 (44.0–51.6s)
- Part 6: shots #16 (58.4–68.8s)
- Part 7: shots #18 (72.8–82.8s)
- Part 8: shots #20 (87.7–89.2s)
- Part 9: shots #22, #23 (92.5–99.7s)
- Part 10: shots #25, #26 (102.4–121.4s)
- Part 11: shots #28 (124.5–132.0s)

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
| #1 | 0.0–4.0s | kinetic type | Title 'How To Create a Killer Hook' (italic serif 'Killer', red underline) over a script doc with HOOK/BODY/CTA rows and green highlight lines (type 5); at ~1.5 s an iPhone slides in with a creator reel, then title 'This Is The Reason Why Your Video Fails' with a pink retention curve (type 2). One-word captions above the speaker card. | static frame, elements move inside it | ground #000002 · #141417 #2f292b #dbdbdb #897264 · drawn #917564 #edeceb #574e46 #a7a9a6 | -VIEWS+ / How To Create a / Killer Hook. / Killer Hook |
| #2 | 4.0–5.8s | vector shapes | Title 'The Triple Hook Method' (italic serif 'Method'); red circle labelled 'The Triple', dark 3D fishing hook, three chapter rows '01 The Context / 02 The Lean / 03 Contrarian Snapback' blurred in (type 4). | static frame, elements move inside it | ground #000002 · #121215 #242425 #413c3c #937a68 · drawn #403737 #9c8270 #735f57 #f1f1ef | Method / The Triple Hook |
| #4 | 6.6–12.6s | kinetic type | Title 'Scroll-Proof Hook'; four phone frames with real reels and green/red user icons under them (types 3 + 11); at ~10.5 s the chapter list returns with '01 The Context' lit (type 4). | static frame, elements move inside it | ground #000002 · #101013 #201f20 #393434 #8b766a · drawn #786152 #443c36 #9a8779 #e8eae8 | Scroll-Proof Hook / The Triple Hook / SETUPVSRESULTS: / Productys Brand / spressoMachine / Metbod |
| #6 | 15.6–20.1s | vector shapes | Title 'Choose Relevent Topic' (sic) with red underline; concentric circles around a user icon, green dots = Topic, red dots = Outside Topic, legend below (types 13 + 11). | static | ground #191a1b · #0f0f13 #3c3637 #2b2428 #b37e6f · drawn #796356 #9f8474 #473f36 #e9eae5 | Choose / Choose Relevent Topic |
| #7 | 20.1–24.2s | kinetic type | Light grid ground; title 'Establish Context Immediately' with red underline; embedded TikTok tier-list creator video and a script doc whose green hook lines are linked by a red line (types 2 + 5). | static | white | Establish Context Immediately / WaysTo |
| #8 | 24.2–31.2s | kinetic type | Title 'Ways To Setup Context: Audio / Visuals / Text + Captions'; phone frame with a real 'TOOL KIT' reel of app icons circled in red ellipses, then a checklist with green ticks (types 2 + 4). | static | white | Ways To Setup Context: / Audio / Visuals / Ca / Text+ Captions |
| #10 | 33.6–40.2s | vector shapes | Title 'Delaying Context = Higher Skip Rates'; dark rounded chart card with a green/red 'Hook' bar and two skip-rate curves (green shallow, red steep) drawing on (type 6). | static frame, elements move inside it | ground #020202 · #151415 #2d2c2b #8d7b6f #5d5045 · drawn #6e5d4e #997f6e #3f332c #e9ebe8 | Skip rate / Delaying Context / Hook / Delaying Context = Higher Skip Rates |
| #12 | 44.0–48.2s | data chart | Chapter list again, '02 The Lean' lights red then highlights (type 4). | static frame, elements move inside it | ground #000002 · #111014 #1e1e21 #322e2d #514946 · drawn #403939 #766156 #9a8576 #f3f4f3 | The Triple Hook / The real reason you / Make |
| #13 | 48.2–50.2s | kinetic type | Title 'Make Them Lean In' (italic serif 'Lean In'); embedded creator reel 'The real reason you can't stop scrolling' (type 2). | picture drifts left | white, orange, red | can't stop scrolling / what did you see two videos ago. / Make Them Lean In / The real reason you |
| #14 | 50.2–51.6s | vector shapes | Same title; the reel shifts left and a grey user icon is pulled by red glow lines (types 2 + 11). | static | white, red, orange | REPRESENT / an't stop scrolling / Make Them Lean In / he real reason you |
| #16 | 58.4–68.8s | data chart | Light grid ground, three sub-scenes: 'Show Proof' with a creator video and an Instagram Insights screenshot '10,000 followers'; 'Reference a Pain Point' with a video showing SLOW/FAST days; 'Show Something Shocking' with a reel 'I JUST QUIT MY DREAM JOB' (type 2). | static | white | SLOW / 1REEL / Show Proof / Reference a Pain Point |
| #18 | 72.8–82.8s | vector shapes | Script doc with green highlighted lines; italic serif checks 'Is the context immediately clear? ✓' and 'Is there curiosity inducement? ✓' (type 5). | static frame, elements move inside it | ground #000204 · #212223 #302f2e #908176 #6b615b · drawn #968275 #5b4f49 #e8e8e5 #0a8108 | CTA / HOOK |
| #20 | 87.7–89.2s | data chart | Chapter list, '03 Contrarian Snapback' lit (type 4). | static frame, elements move inside it | ground #000002 · #101013 #201f22 #3a3535 #594f4b · drawn #7e695d #433d3d #a48d7a #f5f5f3 | REPRESEN / The Triple Hook / Method |
| #22 | 92.5–94.5s | data chart | Chapter list / 'Contrarian Snapback' card held while he names it (type 4). | static | ground #000002 · #101013 #1e1d20 #332e2e #877367 · drawn #8c7566 #504745 #f9f8f7 #b1b3b0 | The Triple Hook / Method / The Triple Hook. / H ok-L n Snap |
| #23 | 94.5–99.7s | kinetic type | 'Hook-Lean-Snap' card: line illustration of a rod with a red line, a fish in water, the line yanked the other way (type 16). | static frame, elements move inside it | ground #000000 · #101013 #191f28 #003959 #372d2a · drawn #917a69 #063b5a #58443f #e7eae7 | Hook- Lean -Snap |
| #25 | 102.4–108.4s | kinetic type | Title 'Video Context: Vegas Sphere = Biggest Screen Ever'; embedded clip of Kallaway at the Sphere; a dotted diagonal 'Story arc' line with a moving red dot, then a green line 'Contrarian Snap Back' breaking off (types 2 + 14). | static | ground #020202 · #1a1819 #36302d #584c43 #7b7470 · drawn #847d7b #594c44 #ad7856 #e6e4e2 | Video Context : / Vegas Sphere =Biggest Screen Ever |
| #26 | 108.4–121.4s | kinetic type | 108.4-111.2 the snap-back line finishes; then title 'The God-tier Hook Formula' with a red box behind italic serif 'God-tier'; a 3D metal hook behind three glossy rows that type in ('Buying into the context / Leaning towards one thing / Getting snapped back towards another'), then all turn green with a red flash (type 4). | static frame, elements move inside it | ground #000002 · #131316 #292b2a #897569 #554e49 · drawn #907b6d #5b403e #e6e7e4 #0c9d3f | Video Context : / Vegas Sphere = Biggest Screen Ever / Vegas Sphere =Biggest Screen Ever / TheGod-tier / TheGod-tiera / Hook |
| #28 | 124.5–132.0s | data chart | Light grid end card: title 'Comment "hook" To Get This Video' (italic serif keyword); YouTube video card with a dark map animation (red dot, '68MPH'), view counter 210K→437K→647K→700K, channel row 'Kallaway / Subscribe' (type 17). | static | ground #e0e0e0 · #0a0b0d #201f22 #8d8580 #342f2d · drawn #050505 #1a171a #393536 | Comment / Comment "hook' / To GetThis / Comment"hook" / To Get This Video |

**Picture scenes** (a new scene whenever what is drawn moves or changes shape as a whole inside a shot. `frames/` holds first / middle / last full-size frames per scene, `scene_XX_layer.png` the drawn layer of the middle frame (background and text removed, alpha by how strongly it stands out), `frames/points/scene_XX.json` samples of that layer, one `x y r g b a` per row with x, y in 0–1. Place particles, trace lines or redraw shapes from these instead of guessing from a description. `track` in `frames/scenes.json` follows the layer's centre and spread over time)

| Scene | Shot | Time | Ground | Background glow | Drawn colours | Pieces | Area (x0 y0 x1 y1) | Motion |
|---|---|---|---|---|---|---|---|---|
| scene_01 | #10 | 33.6–40.2s | #000000 | #57504c, centre (0.43, 0.82), radius 0.27 | #8c7864 #4d3632 | 38 | 0.09 0.16 0.91 0.98 | near still |

When built, score it with `rea-video compare original remake --scenes frames/scenes.json -o dir` (each side's drawn layer is taken against its own ground, so a new ground colour still compares) and fix the lowest-scoring scenes first, from `compare_worst.jpg`.

Per-shot motion timeline (measured: positions in % of frame width / height, colours sampled once the element settles; read together with the key-frame strip)

**Motion #1 0.0–4.0s · 6 events**

- Ground #000002; other main colours #141417 #2f292b #dbdbdb #897264; drawn layer #917564 #edeceb #574e46 #a7a9a6
Element crops (numbers match the motion list below; L = the continuously moving layer mid-shot and at the end, S = elements that never move), full-size files in `shots/`:

- S1. never moves: shape / text block · x 24%–75%, y 8%–17% · #fcfcfb · text “How To Create a / Killer Hook. / Killer Hook” · [crop](shots/shot_001_st_01.jpg)
- S2. never moves: shape / text block · x 6%–38%, y 73%–96% · #857870 · [crop](shots/shot_001_st_02.jpg)
- S3. never moves: shape / text block · x 34%–42%, y 82%–86% · #201b18 · [crop](shots/shot_001_st_03.jpg)
- S4. never moves: shape / text block · x 89%–94%, y 85%–88% · #151324 · [crop](shots/shot_001_st_04.jpg)
- [crop L1](shots/shot_001_ly_01.jpg) [crop L2](shots/shot_001_ly_02.jpg) · Continuous layer: 24% of the frame moves through the whole shot (x 29%–91%, y 19%–100%), e.g. drifting gradients, particle flow, breathing glow
1. 0.07–3.53s · middle right (x 56%–96%, y 22%–100%) · appears, unfolds upward (draw-on / grow / wipe), ease-in-out · #dbd1d2 · [crop](shots/shot_001_el_01.jpg)
2. 1.40–1.87s · middle right (x 53%–100%, y 19%–100%) · changes, moves upward, ease-in-out · #423a34 · text “CLONING HOOKS” · [crop](shots/shot_001_el_02.jpg)
3. 1.53–1.93s · middle left (x 0%–22%, y 21%–65%) · changes, moves leftward, ease-out · #000000 · [crop](shots/shot_001_el_03.jpg)
4. 1.53–1.67s · middle left (x 27%–29%, y 21%–61%) · disappears, moves upward, instant · #262826 · text “CTA / HOOK / BODY” · [crop](shots/shot_001_el_04.jpg)
5. 3.27–3.47s · bottom right (x 53%–100%, y 70%–100%) · changes, moves downward, linear · #282220 · [crop](shots/shot_001_el_05.jpg)
6. 3.53–3.87s · top (x 27%–71%, y 18%–35%) · changes, moves rightward, linear · #a17d7d · text “HOOK / BODY / ThisIs The Reason” · [crop](shots/shot_001_el_06.jpg)

**Motion #2 4.0–5.8s (blur in) · 6 events**

- Ground #000002; other main colours #121215 #242425 #413c3c #937a68; drawn layer #403737 #9c8270 #735f57 #f1f1ef
Element crops (numbers match the motion list below; L = the continuously moving layer mid-shot and at the end, S = elements that never move), full-size files in `shots/`:

- S1. never moves: shape / text block · x 6%–36%, y 73%–95% · #847870 · [crop](shots/shot_002_st_01.jpg)
- S2. never moves: shape / text block · x 76%–94%, y 73%–100% · #484546 · [crop](shots/shot_002_st_02.jpg)
- S3. never moves: shape / text block · x 36%–40%, y 82%–86% · #201b1a · [crop](shots/shot_002_st_03.jpg)
- [crop L1](shots/shot_002_ly_01.jpg) [crop L2](shots/shot_002_ly_02.jpg) · Continuous layer: 24% of the frame moves through the whole shot (x 18%–84%, y 16%–100%), e.g. drifting gradients, particle flow, breathing glow
1. 4.11–4.51s · top (x 16%–80%, y 15%–20%) · appears, slides rightward, linear · #dbdbdb · text “The Triple Hook” · [crop](shots/shot_002_el_01.jpg)
2. 4.11–4.51s · top (x 29%–84%, y 20%–30%) · appears, scales up, ease-in-out · #4b4a4b · text “The Triple Hook / Method” · [crop](shots/shot_002_el_02.jpg)
3. 4.11–4.84s · bottom (x 42%–87%, y 70%–100%) · changes, linear · #6e5142 · [crop](shots/shot_002_el_03.jpg)
4. 4.17–4.51s · top (x 31%–67%, y 8%–12%) · changes, moves leftward, ease-in-out · #000000 · [crop](shots/shot_002_el_04.jpg)
5. 4.37–4.77s · middle left (x 18%–31%, y 44%–49%) · appears, ease-out · #1a1416 · [crop](shots/shot_002_el_05.jpg)
6. 4.51–5.31s · middle (x 18%–82%, y 56%–61%) · changes, moves leftward, ease-out · #000000 · [crop](shots/shot_002_el_06.jpg)

**Motion #4 6.6–12.6s · 6 events**

- Ground #000002; other main colours #101013 #201f20 #393434 #8b766a; drawn layer #786152 #443c36 #9a8779 #e8eae8
Element crops (numbers match the motion list below; L = the continuously moving layer mid-shot and at the end, S = elements that never move), full-size files in `shots/`:

- S1. never moves: shape / text block · x 6%–36%, y 73%–96% · #82756f · [crop](shots/shot_004_st_01.jpg)
- S2. never moves: shape / text block · x 36%–40%, y 82%–86% · #1f1a17 · [crop](shots/shot_004_st_02.jpg)
- [crop L1](shots/shot_004_ly_01.jpg) [crop L2](shots/shot_004_ly_02.jpg) · Continuous layer: 21% of the frame moves through the whole shot (x 18%–87%, y 16%–100%), e.g. drifting gradients, particle flow, breathing glow
1. 7.43–11.69s · bottom (x 47%–87%, y 65%–95%) · changes, moves downward, ease-out · #2f2823 · text “hypnotize / a viewer / that” · [crop](shots/shot_004_el_01.jpg)
2. 8.03–11.69s · bottom right (x 56%–98%, y 62%–100%) · changes, moves leftward, ease-out · #3a2a26 · [crop](shots/shot_004_el_02.jpg)
3. 9.36–11.83s · bottom (x 13%–98%, y 49%–100%) · changes, unfolds upward (draw-on / grow / wipe), ease-in-out · #1a1919 · text “hypnotize / FOR SUN / UBERE” · [crop](shots/shot_004_el_03.jpg)
4. 10.43–11.23s · top (x 18%–80%, y 10%–54%) · changes, moves downward, ease-out · #131313 · text “Scroll-Proof Hook / SETUPVSRESULTS: / Guru Tier List” · [crop](shots/shot_004_el_04.jpg)
5. 10.63–11.63s · middle right (x 80%–96%, y 29%–46%) · changes, moves leftward, ease-out · #0d0d0d · [crop](shots/shot_004_el_05.jpg)
6. 12.23–12.49s · middle (x 16%–82%, y 14%–55%) · changes, moves downward, linear · #232323 · text “Scroll-Proof Hook / SETUPVSRESULTS: / Guru Tier List” · [crop](shots/shot_004_el_06.jpg)

**Motion #6 15.6–20.1s · 0 events**

- Ground #191a1b; other main colours #0f0f13 #3c3637 #2b2428 #b37e6f; drawn layer #796356 #9f8474 #473f36 #e9eae5
Element crops (numbers match the motion list below; L = the continuously moving layer mid-shot and at the end, S = elements that never move), full-size files in `shots/`:

- S1. never moves: shape / text block · x 7%–60%, y 74%–100% · #100d11 · [crop](shots/shot_006_st_01.jpg)
- S2. never moves: shape / text block · x 58%–64%, y 74%–79% · #171211 · [crop](shots/shot_006_st_02.jpg)
- S3. never moves: shape / text block · x 69%–82%, y 74%–75% · #282329 · [crop](shots/shot_006_st_03.jpg)
- S4. never moves: shape / text block · x 89%–93%, y 74%–78% · #161220 · [crop](shots/shot_006_st_04.jpg)
- S5. never moves: shape / text block · x 91%–93%, y 95%–99% · #2f2a27 · [crop](shots/shot_006_st_05.jpg)
- [crop L1](shots/shot_006_ly_01.jpg) [crop L2](shots/shot_006_ly_02.jpg) · Continuous layer: 7% of the frame moves through the whole shot (x 22%–84%, y 11%–100%), e.g. drifting gradients, particle flow, breathing glow

**Motion #7 20.1–24.2s (dissolve in) · 0 events**

- No element motion measured (still picture or only slight changes)

**Motion #8 24.2–31.2s (dissolve in) · 0 events**

- No element motion measured (still picture or only slight changes)

**Motion #10 33.6–40.2s · 2 events**

- Ground #020202; other main colours #151415 #2d2c2b #8d7b6f #5d5045; drawn layer #6e5d4e #997f6e #3f332c #e9ebe8
Element crops (numbers match the motion list below; L = the continuously moving layer mid-shot and at the end, S = elements that never move), full-size files in `shots/`:

- S1. never moves: vertical line · x 9%–11%, y 18%–50% · #292929 · [crop](shots/shot_010_st_01.jpg)
- S2. never moves: vertical line · x 89%–91%, y 18%–50% · #515151 · [crop](shots/shot_010_st_02.jpg)
- S3. never moves: shape / text block · x 6%–40%, y 73%–96% · #847871 · [crop](shots/shot_010_st_03.jpg)
- [crop L1](shots/shot_010_ly_01.jpg) [crop L2](shots/shot_010_ly_02.jpg) · Continuous layer: 7% of the frame moves through the whole shot (x 22%–91%, y 66%–100%), e.g. drifting gradients, particle flow, breathing glow
1. 33.63–34.83s · top (x 9%–91%, y 8%–24%) · appears, slides rightward, linear · #1f1609 · text “Delaying Context / Hook / Delaying Context = Higher Skip Rates” · [crop](shots/shot_010_el_01.jpg)
2. 33.63–36.96s · middle (x 9%–91%, y 24%–60%) · appears, slides upward, ease-out · #14120d · text “Skip rate” · [crop](shots/shot_010_el_02.jpg)

**Motion #12 44.0–48.2s · 5 events**

- Ground #000002; other main colours #111014 #1e1e21 #322e2d #514946; drawn layer #403939 #766156 #9a8576 #f3f4f3
Element crops (numbers match the motion list below; L = the continuously moving layer mid-shot and at the end, S = elements that never move), full-size files in `shots/`:

- S1. never moves: shape / text block · x 22%–35%, y 36%–38% · #1b1b1b · text “The Context / 01” · [crop](shots/shot_012_st_01.jpg)
- S2. never moves: shape / text block · x 22%–64%, y 50%–57% · #353535 · [crop](shots/shot_012_st_02.jpg)
- S3. never moves: shape / text block · x 6%–40%, y 73%–95% · #857871 · [crop](shots/shot_012_st_03.jpg)
- S4. never moves: shape / text block · x 91%–94%, y 73%–76% · #21202e · [crop](shots/shot_012_st_04.jpg)
- [crop L1](shots/shot_012_ly_01.jpg) [crop L2](shots/shot_012_ly_02.jpg) · Continuous layer: 12% of the frame moves through the whole shot (x 13%–91%, y 16%–100%), e.g. drifting gradients, particle flow, breathing glow
1. 44.11–44.37s · top left (x 0%–38%, y 16%–39%) · changes, moves downward, ease-out · #000000 · text “01 / The Context” · [crop](shots/shot_012_el_01.jpg)
2. 44.11–44.71s · middle left (x 0%–47%, y 40%–57%) · changes, moves rightward, ease-out · #000000 · text “02TheLean / 02 TheLean” · [crop](shots/shot_012_el_02.jpg)
3. 46.84–47.51s · bottom (x 33%–100%, y 68%–100%) · changes, moves upward, ease-in-out · #503f35 · text “step 2 / triple / is where” · [crop](shots/shot_012_el_03.jpg)
4. 47.11–48.11s · middle (x 4%–76%, y 38%–56%) · changes, unfolds leftward (draw-on / grow / wipe), ease-in · #353334 · text “what did you see two videos ago / 02TheLean / 02 TheLean” · [crop](shots/shot_012_el_04.jpg)
5. 47.77–48.11s · top (x 7%–73%, y 16%–40%) · changes, moves upward, ease-in · #222121 · text “The Triple Hook / Method / 01” · [crop](shots/shot_012_el_05.jpg)

**Motion #13 48.2–50.2s · 0 events**

- No element motion measured (still picture or only slight changes)

**Motion #14 50.2–51.6s · 0 events**

- No element motion measured (still picture or only slight changes)

**Motion #16 58.4–68.8s · 0 events**

- No element motion measured (still picture or only slight changes)

**Motion #18 72.8–82.8s · 5 events**

- Ground #000204; other main colours #212223 #302f2e #908176 #6b615b; drawn layer #968275 #5b4f49 #e8e8e5 #0a8108
Element crops (numbers match the motion list below; L = the continuously moving layer mid-shot and at the end, S = elements that never move), full-size files in `shots/`:

- S1. never moves: shape / text block · x 67%–73%, y 31%–35% · #232323 · text “BODY” · [crop](shots/shot_018_st_01.jpg)
- S2. never moves: shape / text block · x 61%–73%, y 35%–51% · #232323 · text “CTA” · [crop](shots/shot_018_st_02.jpg)
- S3. never moves: shape / text block · x 62%–73%, y 54%–55% · #232323 · text “CTA” · [crop](shots/shot_018_st_03.jpg)
- S4. never moves: shape / text block · x 6%–38%, y 73%–96% · #857871 · [crop](shots/shot_018_st_04.jpg)
- S5. never moves: shape / text block · x 36%–42%, y 82%–87% · #1f1a19 · [crop](shots/shot_018_st_05.jpg)
- [crop L1](shots/shot_018_ly_01.jpg) [crop L2](shots/shot_018_ly_02.jpg) · Continuous layer: 8% of the frame moves through the whole shot (x 22%–87%, y 16%–100%), e.g. drifting gradients, particle flow, breathing glow
1. 73.07–73.87s · middle right (x 60%–78%, y 16%–59%) · changes, unfolds rightward (draw-on / grow / wipe), ease-in · #232323 · text “HOOK / BODY / CTA” · [crop](shots/shot_018_el_01.jpg)
2. 73.60–76.73s · top (x 22%–56%, y 16%–21%) · disappears, unfolds upward (draw-on / grow / wipe), ease-in-out · #232323 · text “HOOK” · [crop](shots/shot_018_el_02.jpg)
3. 74.47–76.47s · middle (x 24%–47%, y 24%–49%) · disappears, moves rightward, ease-in-out · #232323 · text “BODY / CTA / Is thecontext” · [crop](shots/shot_018_el_03.jpg)
4. 76.07–76.53s · top (x 20%–56%, y 12%–21%) · disappears, moves rightward, ease-out · #232323 · text “HOOK” · [crop](shots/shot_018_el_04.jpg)
5. 76.07–78.33s · middle (x 13%–100%, y 14%–66%) · changes, moves leftward, ease-out · #010100 · text “HOOK / BODY / CTA” · [crop](shots/shot_018_el_05.jpg)

**Motion #20 87.7–89.2s · 3 events**

- Ground #000002; other main colours #101013 #201f22 #3a3535 #594f4b; drawn layer #7e695d #433d3d #a48d7a #f5f5f3
Element crops (numbers match the motion list below; L = the continuously moving layer mid-shot and at the end, S = elements that never move), full-size files in `shots/`:

- S1. never moves: shape / text block · x 16%–83%, y 15%–30% · #fcfcfc · text “The Triple Hook / Method” · [crop](shots/shot_020_st_01.jpg)
- S2. never moves: shape / text block · x 22%–39%, y 30%–37% · #1a1a1a · text “01” · [crop](shots/shot_020_st_02.jpg)
- S3. never moves: shape / text block · x 53%–78%, y 40%–49% · #1f1f1f · [crop](shots/shot_020_st_03.jpg)
- S4. never moves: shape / text block · x 20%–80%, y 46%–56% · #3e3e3e · [crop](shots/shot_020_st_04.jpg)
- S5. never moves: shape / text block · x 6%–38%, y 73%–95% · #857870 · [crop](shots/shot_020_st_05.jpg)
- S6. never moves: shape / text block · x 84%–94%, y 73%–100% · #494949 · [crop](shots/shot_020_st_06.jpg)
- S7. never moves: shape / text block · x 35%–42%, y 82%–87% · #1f1a19 · [crop](shots/shot_020_st_07.jpg)
- S8. never moves: shape / text block · x 56%–62%, y 82%–85% · #1e1a22 · [crop](shots/shot_020_st_08.jpg)
- [crop L1](shots/shot_020_ly_01.jpg) [crop L2](shots/shot_020_ly_02.jpg) · Continuous layer: 8% of the frame moves through the whole shot (x 13%–84%, y 30%–100%), e.g. drifting gradients, particle flow, breathing glow
1. 87.79–87.85s · middle (x 40%–60%, y 49%–50%) · disappears, instant · #2d2d2d · [crop](shots/shot_020_el_01.jpg)
2. 87.79–88.72s · bottom (x 22%–91%, y 69%–100%) · changes, moves rightward, ease-in-out · #5e4638 · text “step 3 / is / REPRESEN” · [crop](shots/shot_020_el_02.jpg)
3. 89.12–89.19s · bottom (x 56%–73%, y 95%–100%) · appears, instant · #674c3f · [crop](shots/shot_020_el_03.jpg)

**Motion #22 92.5–94.5s · 5 events**

- Ground #000002; other main colours #101013 #1e1d20 #332e2e #877367; drawn layer #8c7566 #504745 #f9f8f7 #b1b3b0
Element crops (numbers match the motion list below; L = the continuously moving layer mid-shot and at the end, S = elements that never move), full-size files in `shots/`:

- S1. never moves: shape / text block · x 22%–42%, y 30%–32% · #1a1a1a · text “01” · [crop](shots/shot_022_st_01.jpg)
- S2. never moves: shape / text block · x 22%–42%, y 35%–37% · #222222 · text “01” · [crop](shots/shot_022_st_02.jpg)
- S3. never moves: shape / text block · x 39%–73%, y 40%–46% · #1f1f1f · text “The Lean / TheLean” · [crop](shots/shot_022_st_03.jpg)
- S4. never moves: shape / text block · x 6%–38%, y 73%–96% · #867871 · [crop](shots/shot_022_st_04.jpg)
- S5. never moves: shape / text block · x 56%–67%, y 73%–85% · #333025 · [crop](shots/shot_022_st_05.jpg)
- S6. never moves: shape / text block · x 58%–61%, y 74%–76% · #2f2618 · [crop](shots/shot_022_st_06.jpg)
- S7. never moves: shape / text block · x 34%–40%, y 82%–86% · #1f1a17 · [crop](shots/shot_022_st_07.jpg)
- [crop L1](shots/shot_022_ly_01.jpg) [crop L2](shots/shot_022_ly_02.jpg) · Continuous layer: 10% of the frame moves through the whole shot (x 18%–87%, y 30%–100%), e.g. drifting gradients, particle flow, breathing glow
1. 92.59–93.45s · bottom right (x 51%–100%, y 69%–100%) · changes, unfolds leftward (draw-on / grow / wipe), linear · #524f4c · text “call it / contrarian / snapback.” · [crop](shots/shot_022_el_01.jpg)
2. 92.99–94.05s · middle (x 22%–87%, y 51%–56%) · changes, unfolds leftward (draw-on / grow / wipe), linear · #333333 · text “03 Contrarian Snapback / 03 ContrarianSnapback” · [crop](shots/shot_022_el_02.jpg)
3. 93.72–94.39s · middle left (x 9%–53%, y 39%–56%) · changes, moves leftward, ease-in · #1e1c1c · text “02 / The Lean / 03 Contrarian Snapback” · [crop](shots/shot_022_el_03.jpg)
4. 94.19–94.39s · top (x 11%–82%, y 15%–30%) · changes, moves leftward, linear · #383838 · text “The Triple Hook / Method / The Triple Hook.” · [crop](shots/shot_022_el_04.jpg)
5. 94.19–94.39s · middle (x 16%–60%, y 30%–38%) · changes, moves leftward, linear · #222020 · text “01 / The Context” · [crop](shots/shot_022_el_05.jpg)

**Motion #23 94.5–99.7s · 10 events**

- Ground #000000; other main colours #101013 #191f28 #003959 #372d2a; drawn layer #917a69 #063b5a #58443f #e7eae7
Element crops (numbers match the motion list below; L = the continuously moving layer mid-shot and at the end, S = elements that never move), full-size files in `shots/`:

- S1. never moves: horizontal line · x 13%–71%, y 12%–13% · #3a3a3a · [crop](shots/shot_023_st_01.jpg)
- S2. never moves: horizontal line · x 7%–47%, y 45%–46% · #031f2d · [crop](shots/shot_023_st_02.jpg)
- S3. never moves: horizontal line · x 7%–33%, y 49%–50% · #003a5a · [crop](shots/shot_023_st_03.jpg)
- S4. never moves: horizontal line · x 9%–71%, y 55%–57% · #023a5a · [crop](shots/shot_023_st_04.jpg)
- S5. never moves: shape / text block · x 6%–38%, y 73%–95% · #847770 · [crop](shots/shot_023_st_05.jpg)
- S6. never moves: shape / text block · x 62%–73%, y 73%–79% · #353548 · [crop](shots/shot_023_st_06.jpg)
- S7. never moves: shape / text block · x 78%–94%, y 73%–89% · #504f4c · [crop](shots/shot_023_st_07.jpg)
- S8. never moves: shape / text block · x 82%–91%, y 90%–91% · #1c1a21 · [crop](shots/shot_023_st_08.jpg)
- [crop L1](shots/shot_023_ly_01.jpg) [crop L2](shots/shot_023_ly_02.jpg) · Continuous layer: 10% of the frame moves through the whole shot (x 4%–96%, y 29%–100%), e.g. drifting gradients, particle flow, breathing glow
1. 94.55–96.01s · middle (x 0%–96%, y 12%–57%) · changes, moves rightward, linear · #021e2a · text “Hook- Lean -Snap” · [crop](shots/shot_023_el_01.jpg)
2. 94.55–95.88s · middle right (x 71%–96%, y 49%–58%) · changes, unfolds rightward (draw-on / grow / wipe), linear · #003a5a · [crop](shots/shot_023_el_02.jpg)
3. 94.61–95.01s · top right (x 82%–89%, y 16%–40%) · changes, unfolds rightward (draw-on / grow / wipe), linear · #000000 · [crop](shots/shot_023_el_03.jpg)
4. 94.68–97.95s · middle (x 20%–47%, y 30%–40%) · changes, unfolds leftward (draw-on / grow / wipe), ease-out · #040203 · [crop](shots/shot_023_el_04.jpg)
5. 94.68–97.35s · middle (x 11%–71%, y 49%–55%) · changes, unfolds rightward (draw-on / grow / wipe), linear · #174966 · [crop](shots/shot_023_el_05.jpg)
6. 94.75–98.75s · bottom right (x 58%–87%, y 74%–96%) · changes, moves downward, ease-in-out · #332a26 · [crop](shots/shot_023_el_06.jpg)
7. 97.55–98.48s · bottom right (x 60%–98%, y 74%–100%) · changes, scales up, ease-out · #58493d · [crop](shots/shot_023_el_07.jpg)
8. 97.81–99.61s · middle (x 9%–93%, y 24%–48%) · changes, unfolds downward (draw-on / grow / wipe), ease-in-out · #0b0f0d · [crop](shots/shot_023_el_08.jpg)
9. 98.15–98.41s · middle (x 60%–71%, y 30%–38%) · disappears, moves leftward, linear · #450404 · [crop](shots/shot_023_el_09.jpg)
10. 99.61–99.68s · bottom right (x 60%–78%, y 92%–100%) · appears, instant · #644a3e · [crop](shots/shot_023_el_10.jpg)

**Motion #25 102.4–108.4s · 8 events**

- Ground #020202; other main colours #1a1819 #36302d #584c43 #7b7470; drawn layer #847d7b #594c44 #ad7856 #e6e4e2
Element crops (numbers match the motion list below; L = the continuously moving layer mid-shot and at the end, S = elements that never move), full-size files in `shots/`:

- S1. never moves: shape / text block · x 11%–89%, y 11%–16% · #e4e4e4 · text “Video Context : / Vegas Sphere =Biggest Screen Ever” · [crop](shots/shot_025_st_01.jpg)
- S2. never moves: shape / text block · x 6%–37%, y 73%–97% · #867873 · [crop](shots/shot_025_st_02.jpg)
- S3. never moves: shape / text block · x 62%–71%, y 73%–76% · #35384c · [crop](shots/shot_025_st_03.jpg)
- S4. never moves: shape / text block · x 76%–94%, y 73%–88% · #504c48 · [crop](shots/shot_025_st_04.jpg)
- S5. never moves: shape / text block · x 33%–40%, y 82%–87% · #1f1a19 · [crop](shots/shot_025_st_05.jpg)
- [crop L1](shots/shot_025_ly_01.jpg) [crop L2](shots/shot_025_ly_02.jpg) · Continuous layer: 21% of the frame moves through the whole shot (x 7%–89%, y 19%–100%), e.g. drifting gradients, particle flow, breathing glow
1. 102.51–102.91s · top left (x 0%–40%, y 15%–35%) · changes, moves leftward, ease-out · #19141e · [crop](shots/shot_025_el_01.jpg)
2. 102.51–103.11s · middle right (x 58%–87%, y 35%–59%) · appears, slides leftward, ease-in-out · #170b0d · text “Contrarian Snap Back” · [crop](shots/shot_025_el_02.jpg)
3. 102.51–102.91s · middle left (x 0%–7%, y 36%–59%) · disappears, moves rightward, ease-out · #131016 · [crop](shots/shot_025_el_03.jpg)
4. 102.57–105.77s · top (x 44%–51%, y 18%–26%) · appears, slides rightward, ease-out · #0d0b10 · [crop](shots/shot_025_el_04.jpg)
5. 104.57–104.64s · top (x 31%–40%, y 19%–23%) · disappears, instant · #413e3b · [crop](shots/shot_025_el_05.jpg)
6. 104.97–106.97s · middle right (x 53%–98%, y 30%–45%) · appears, slides rightward, ease-in-out · #1a1e04 · text “Contrarian Snap Back” · [crop](shots/shot_025_el_06.jpg)
7. 107.37–107.77s · middle left (x 7%–51%, y 41%–62%) · changes, moves rightward, ease-in · #443b33 · text “is actually / leastimpressive part / least impressive part” · [crop](shots/shot_025_el_07.jpg)
8. 108.11–108.37s · middle (x 33%–47%, y 41%–46%) · appears, scales up, ease-in · #826b56 · [crop](shots/shot_025_el_08.jpg)

**Motion #26 108.4–121.4s · 6 events**

- Ground #000002; other main colours #131316 #292b2a #897569 #554e49; drawn layer #907b6d #5b403e #e6e7e4 #0c9d3f
Element crops (numbers match the motion list below; L = the continuously moving layer mid-shot and at the end, S = elements that never move), full-size files in `shots/`:

- S1. never moves: shape / text block · x 6%–38%, y 73%–95% · #857871 · [crop](shots/shot_026_st_01.jpg)
- S2. never moves: shape / text block · x 62%–67%, y 73%–75% · #2d2e24 · [crop](shots/shot_026_st_02.jpg)
- S3. never moves: shape / text block · x 69%–94%, y 73%–79% · #3d363b · [crop](shots/shot_026_st_03.jpg)
- S4. never moves: shape / text block · x 36%–38%, y 84%–86% · #1f1a17 · [crop](shots/shot_026_st_04.jpg)
- S5. never moves: shape / text block · x 89%–94%, y 90%–100% · #293848 · [crop](shots/shot_026_st_05.jpg)
- [crop L1](shots/shot_026_ly_01.jpg) [crop L2](shots/shot_026_ly_02.jpg) · Continuous layer: 9% of the frame moves through the whole shot (x 22%–82%, y 14%–100%), e.g. drifting gradients, particle flow, breathing glow
1. 111.17–111.24s · top (x 11%–89%, y 12%–16%) · disappears, instant · #919191 · text “Video Context : / Vegas Sphere = Biggest Screen Ever / Vegas Sphere =Biggest Screen Ever” · [crop](shots/shot_026_el_01.jpg)
2. 111.17–111.24s · middle (x 22%–80%, y 25%–61%) · disappears, instant · #131703 · text “Contrarian Snap Backd / Contrarian Snap Backe / Story arc” · [crop](shots/shot_026_el_02.jpg)
3. 111.91–112.51s · middle (x 27%–62%, y 24%–60%) · changes, moves upward, ease-in-out · #232323 · text “Contrarian Snap Backd / Contrarian Snap Backe / Story arc” · [crop](shots/shot_026_el_03.jpg)
4. 116.44–120.11s · bottom right (x 53%–96%, y 79%–100%) · changes, unfolds rightward (draw-on / grow / wipe), ease-in-out · #44362f · [crop](shots/shot_026_el_04.jpg)
5. 118.17–119.31s · top (x 27%–69%, y 10%–20%) · changes, moves rightward, ease-in · #a44148 · text “Video Context : / Vegas Sphere = Biggest Screen Ever / Vegas Sphere =Biggest Screen Ever” · [crop](shots/shot_026_el_05.jpg)
6. 120.11–120.77s · middle (x 22%–76%, y 29%–54%) · changes, moves rightward, ease-in-out · #282828 · text “Contrarian Snap Backd / Contrarian Snap Backe / Contrarian Snap Back” · [crop](shots/shot_026_el_06.jpg)

**Motion #28 124.5–132.0s · 5 events**

- Ground #e0e0e0; other main colours #0a0b0d #201f22 #8d8580 #342f2d; drawn layer #050505 #1a171a #393536
Element crops (numbers match the motion list below; L = the continuously moving layer mid-shot and at the end, S = elements that never move), full-size files in `shots/`:

- S1. never moves: shape / text block · x 6%–55%, y 73%–100% · #100d11 · [crop](shots/shot_028_st_01.jpg)
- S2. never moves: shape / text block · x 60%–62%, y 73%–76% · #131112 · [crop](shots/shot_028_st_02.jpg)
- S3. never moves: shape / text block · x 80%–84%, y 94%–96% · #110f13 · [crop](shots/shot_028_st_03.jpg)
- [crop L1](shots/shot_028_ly_01.jpg) [crop L2](shots/shot_028_ly_02.jpg) · Continuous layer: 16% of the frame moves through the whole shot (x 16%–91%, y 28%–100%), e.g. drifting gradients, particle flow, breathing glow
1. 124.59–127.19s · middle (x 4%–93%, y 26%–60%) · appears, slides leftward, ease-out · #060606 · text “Kallaway / Join / Subscribe” · [crop](shots/shot_028_el_01.jpg)
2. 124.79–126.05s · top (x 22%–78%, y 15%–24%) · appears, slides rightward, linear · #434343 · text “Comment / Comment "hook' / To GetThis” · [crop](shots/shot_028_el_02.jpg)
3. 129.45–130.39s · middle (x 22%–78%, y 28%–54%) · changes, moves leftward, ease-in-out · #181717 · text “70MPH / 61MPH / 2MPH” · [crop](shots/shot_028_el_03.jpg)
4. 130.05–130.85s · bottom right (x 38%–100%, y 68%–81%) · changes, moves rightward, ease-in-out · #362f29 · text “linked / a video / explain it” · [crop](shots/shot_028_el_04.jpg)
5. 130.12–130.85s · bottom right (x 93%–100%, y 82%–98%) · disappears, scales up, ease-in-out · #131221 · [crop](shots/shot_028_el_05.jpg)

### Real material in the picture (the original files are needed)

21 shots, 98.6s (74%) contain real material (screen recordings, screenshots, photos, embedded video); a model cannot stand in for them:

- **UI screenshot** (part of the frame): shots #1, #16, #28, 22.0s in all
- **embedded video clip** (part of the frame): shots #1, #4, #7, #8, #13, #14, #16, #25, #26, 53.9s in all
- **live footage** (whole frame): shots #3, #5, #9, #11, #15, #17, #19, #21, #24, #27, #29, 37.2s in all

### Acting and emotion

In a prompt, describe the visible expression and movement rather than words like “happy” or “sad”, and keep it smaller rather than bigger (strong emotion words tend to give mask faces and forced smiles); get the expression right in the first frame; for shots with lines, make the voice with its delivery first and let the picture act to it. For generated shots the Face and Movement below are already in the generation-unit prompts.

**all 29 shots**

| Shot | Who | Emotion (strength) | Face | Movement / change | Delivery | How to get it |
|---|---|---|---|---|---|---|
| #1 | A (Kallaway) | confident (light) | eyes to camera, eyebrows up on key words | open-hand gestures, small lean in | — | expression in the first frame |
| #2 | A (Kallaway) | confident (light) | eyes to camera, eyebrows up on key words | open-hand gestures, small lean in | — | expression in the first frame |
| #3 | A (Kallaway) | confident (strong) ★key | eyes to camera, eyebrows up on key words | open-hand gestures, small lean in | fast, clear, upbeat, punchy stress on key words | actor plays it |
| #4 | A (Kallaway) | confident (light) | eyes to camera, eyebrows up on key words | open-hand gestures, small lean in | — | expression in the first frame |
| #5 | A (Kallaway) | confident (medium) | eyes to camera, eyebrows up on key words | open-hand gestures, small lean in | fast, clear, upbeat, punchy stress on key words | actor plays it |
| #6 | A (Kallaway) | confident (light) | eyes to camera, eyebrows up on key words | open-hand gestures, small lean in | — | expression in the first frame |
| #7 | A (Kallaway) | confident (light) | eyes to camera, eyebrows up on key words | open-hand gestures, small lean in | — | expression in the first frame |
| #8 | A (Kallaway) | confident (light) | eyes to camera, eyebrows up on key words | open-hand gestures, small lean in | — | expression in the first frame |
| #9 | A (Kallaway) | confident (medium) | eyes to camera, eyebrows up on key words | open-hand gestures, small lean in | fast, clear, upbeat, punchy stress on key words | actor plays it |
| #10 | A (Kallaway) | confident (light) | eyes to camera, eyebrows up on key words | open-hand gestures, small lean in | — | expression in the first frame |
| #11 | A (Kallaway) | confident (medium) | eyes to camera, eyebrows up on key words | open-hand gestures, small lean in | fast, clear, upbeat, punchy stress on key words | actor plays it |
| #12 | A (Kallaway) | confident (light) | eyes to camera, eyebrows up on key words | open-hand gestures, small lean in | — | expression in the first frame |
| #13 | A (Kallaway) | confident (light) | eyes to camera, eyebrows up on key words | open-hand gestures, small lean in | — | expression in the first frame |
| #14 | A (Kallaway) | confident (light) | eyes to camera, eyebrows up on key words | open-hand gestures, small lean in | — | expression in the first frame |
| #15 | A (Kallaway) | confident (medium) | eyes to camera, eyebrows up on key words | open-hand gestures, small lean in | fast, clear, upbeat, punchy stress on key words | actor plays it |
| #16 | A (Kallaway) | confident (light) | eyes to camera, eyebrows up on key words | open-hand gestures, small lean in | — | expression in the first frame |
| #17 | A (Kallaway) | confident (medium) | eyes to camera, eyebrows up on key words | open-hand gestures, small lean in | fast, clear, upbeat, punchy stress on key words | actor plays it |
| #18 | A (Kallaway) | confident (light) | eyes to camera, eyebrows up on key words | open-hand gestures, small lean in | — | expression in the first frame |
| #19 | A (Kallaway) | confident (medium) | eyes to camera, eyebrows up on key words | open-hand gestures, small lean in | fast, clear, upbeat, punchy stress on key words | actor plays it |
| #20 | A (Kallaway) | confident (light) | eyes to camera, eyebrows up on key words | open-hand gestures, small lean in | — | expression in the first frame |
| #21 | A (Kallaway) | excited (strong) ★key | eyes to camera, eyebrows up on key words | open-hand gestures, small lean in | fast, clear, upbeat, punchy stress on key words | actor plays it |
| #22 | A (Kallaway) | confident (light) | eyes to camera, eyebrows up on key words | open-hand gestures, small lean in | — | expression in the first frame |
| #23 | A (Kallaway) | confident (light) | eyes to camera, eyebrows up on key words | open-hand gestures, small lean in | — | expression in the first frame |
| #24 | A (Kallaway) | confident (medium) | eyes to camera, eyebrows up on key words | open-hand gestures, small lean in | fast, clear, upbeat, punchy stress on key words | actor plays it |
| #25 | A (Kallaway) | confident (light) | eyes to camera, eyebrows up on key words | open-hand gestures, small lean in | — | expression in the first frame |
| #26 | A (Kallaway) | confident (light) | eyes to camera, eyebrows up on key words | open-hand gestures, small lean in | — | expression in the first frame |
| #27 | A (Kallaway) | confident (medium) | eyes to camera, eyebrows up on key words | open-hand gestures, small lean in | fast, clear, upbeat, punchy stress on key words | actor plays it |
| #28 | A (Kallaway) | confident (light) | eyes to camera, eyebrows up on key words | open-hand gestures, small lean in | — | expression in the first frame |
| #29 | A (Kallaway) | confident (medium) | eyes to camera, eyebrows up on key words | open-hand gestures, small lean in | fast, clear, upbeat, punchy stress on key words | actor plays it |

- **expression in the first frame**: Get the expression right in the first frame; the prompt only describes the motion and the change
- **actor plays it**: Filmed: hand the face, movement and delivery to the actor as direction, and rehearse the pauses and tone against the original once
