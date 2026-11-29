# How this video was made: video.mp4

**In one line**: Hard 50/50 split on a light theme: code-rendered motion graphics in the top half, full-width talking head below, pointing up at the graphics; promotes making motion graphics with Claude Code and Hyper
**How it was made**: Mixed production: code / template render 51% + screen recording / screenshot 49%

- 0:31 · vertical 9:16 · 6 shots, 5.3s each on average
- Confidence 100%, based on: tool measurements + AI assistant reviewed 6 shots + user corrections
- ⚠️ 3 points are uncertain, see “Open questions”

![storyboard](storyboard.jpg)

# Part one · Breakdown: how this video is built

## What makes it work

- **The hook**: 0 s: black title card 'AI EDITED THIS, WTF!' with 'Claude x Motion Graphics' and a 3D-tilted video panel, while he says 'Claude can now create custom motion graphics for your videos' and points up wit
- Top half changes about every 1.5 s (title, follow pill, floating phones, Claude window, folder, photos, NY-to-London map, template catalog, terminal, prompt box): the graphics are themselves the proof
- 3-11 s credibility line: 'I paid a professional motion graphics artist to create all of these motion graphics'
- 16-31 s the how-to is the real template site, an 'npx hyperframes add instagram-follow' install line and a Claude prompt box: tool, command, result
- No caption track: the only on-screen words are the graphics' own titles ('All made by Claude', 'WTF!!', 'NEW YORK TO LONDON')

## Production pipeline at a glance

| Stage | What this video uses | Remake approach |
|---|---|---|
| **Base picture** | code / template render 5 shots (51%), screen recording / screenshot 1 shot (49%); includes real material in 1 shot (49%) | screen recording / motion graphics in code |
| **Packaging** | 3 subtitle lines (top, up to 1 rows): black text, line height 3.8%; entrance: hard in×1; SFX hits on: subtitle in ×1 | export `packaging/subtitles.srt` for timeline alignment |
| **Sound** | voice（human recording）, 8 distinct effects (11 hits) | voice: record it yourself; effects: add from a library at the listed times |

## Content and structure

- The narrative line below comes from reading each shot; no spoken dialogue or overlaid subtitles

**Narrative line**

Keep this line in a remake: same order, same job at each step, with the point refilled from your own cases, numbers and material, so it is more than a change of subject.

| Time | Shots | Job | What it says |
|---|---|---|---|
| 0.0–1.2s | #1 | grab attention | Bold claim title card with a 3D video panel |
| 1.2–14.3s | #2–#4 | show evidence | First example graphic → More examples, labelled 'All made by Claude' → Map animation example |
| 14.3–16.1s | #5 | set the scene | Name the source |
| 16.1–31.7s | #6 | add information | Template site, install line, prompt, result |

## Shot list

| # | Frame | Time | What it says | Picture | Camera | Made with |
|---|---|---|---|---|---|---|
| 1 | ![#1](shots/shot_001_first.jpg) | 0:00.0 · 1.2s | grab attention: Bold claim title card with a 3D video panel | Black title card with a 3D-tilted video panel; talking head … | static (subject moves) | code / template render |
| 2 | ![#2](shots/shot_002_first.jpg) | 0:01.2 · 2.3s | show evidence: First example graphic | Instagram-style follow pill animation and floating phones on… | static | code / template render |
| 3 | ![#3](shots/shot_003_first.jpg) | 0:03.5 · 7.7s | show evidence: More examples, labelled 'All made by Claude' | Claude chat window, path line into a folder, photo cards bur… | static (subject moves) | code / template render |
| 4 | ![#4](shots/shot_004_first.jpg) | 0:11.2 · 3.1s | show evidence: Map animation example | Travel-map motion graphic from New York to London. | static (subject moves) | code / template render |
| 5 | ![#5](shots/shot_005_first.jpg) | 0:14.3 · 1.7s | set the scene: Name the source | Orbiting photo cards and the HyperFrames logo. | static | code / template render |
| 6 | ![#6](shots/shot_006_first.jpg) | 0:16.1 · 15.7s | add information: Template site, install line, prompt, result | Real UI screenshots animated in: template catalog, install c… | static (subject moves) | screen recording / screenshot |

## Cast, scenes and props

- **Visual style**: Off-white flat UI motion graphics with soft shadows (code-rendered), one dark title card, and a high-key talking head.

- No cast extracted this time (needs AI image reading); shots where the face detector saw a face (person or character): #1–#6

## Packaging layer (subtitles / styled text / stickers / sound-effect hits)

- 3 subtitle lines (top, up to 1 rows): black text, line height 3.8%; entrance: hard in×1
- SFX hits on: subtitle in ×1

<details class="ref"><summary>text timeline (3 rows)</summary>

| Time | Kind | Text | Style | In / out | SFX |
|---|---|---|---|---|---|
| 0.00–2.80s | subtitle | AI EDITED THIS, WTF! | black text, line height 3.8% (about 72px) | hard out | — |
| 12.00–12.60s | subtitle | LONDON | black text, line height 4.5% (about 86px) | hard out | pop |
| 13.50–13.60s | subtitle | NO | grey text, line height 1.3% (about 26px) | hard in / hard out | — |

</details>

- Remake: import `packaging/subtitles.srt` into your editor and replace the words; styled version in `packaging/overlays.ass`

## Sound

**Voice**

- Source: human recording
- Remake: record it yourself: phone or lavalier mic close to the mouth, in a quiet room; rewrite the lines from the script table

**Sound effects** (11 hits, 8 distinct sounds)

| Sound | Listen | Type | Times used | At | On screen |
|---|---|---|---|---|---|
| F1 | [listen](sfx/sfx_01.wav) | pop | 1 | 2.5s | — |
| F2 | [listen](sfx/sfx_02.wav) | whoosh | 1 | 5.2s | — |
| F3 | [listen](sfx/sfx_03.wav) | pop | 1 | 6.4s | — |
| F4 | [listen](sfx/sfx_04.wav) | whoosh | 1 | 7.8s | — |
| F5 | [listen](sfx/sfx_05.wav) | pop | 1 | 11.9s | subtitle "LONDON" appears |
| F6 | [listen](sfx/sfx_06.wav) | ding | 4 | 14.1s, 16.4s, 19.5s, 25.8s | — |
| F7 | [listen](sfx/sfx_07.wav) | other | 1 | 18.7s | — |
| F8 | [listen](sfx/sfx_08.wav) | ding | 1 | 22.7s | — |

- Remake: play each sound, find a similar one in your editor's library and place it at the times under “At”

**Listen to the tracks**

- voice: [stems/vocals.wav](stems/vocals.wav)

<details class="ref"><summary>Sound measurements and evidence</summary>

![audio](audio.png)

- Loudness -13.8 dBFS, peak -0.1 dBFS
- sound runs across cuts, laid in post as one bed (background changes 7.5dB at cuts vs 4.8dB within shots)
- Voice on 65% of the duration, pitch about 182.2Hz
- Voice source: human recording (human recording 74%, TTS voice-over 22%, native dialogue from the AI video model 4%)
  - The reviewer says the narrator is a real person: He talks to camera in the full-width bottom half for the whole 31.7 s; mouth shapes change in sync (10 fps crop 1-3 s), pointing up at the graphics with both index fingers.
  - Voice and background sound run across cuts: the voice-over was laid on separately in post (TTS or a human voice-over)

</details>

## Open questions

- Shot #4 (11.2–14.3s): photo / image: real material or generated, to confirm
- Shot #5 (14.3–16.1s): photo / image: real material or generated, to confirm
- No AI listened to the soundtrack (the review covered the picture only): real voice versus TTS is inferred from the waveform; the effects were found on the separated effects track and their types are estimated from the sound. Play the stems and each effect under “Sound” to check

# Part two · Remake plan

## Remake it yourself: do it in this order

Copy the method and the rhythm, not the pictures: keep what each part does and fill it with your own content and material.

This is a motion-graphics explainer. Do the steps in this order; the detail for each is in the matching subsection below. 49% of the time is a screen tutorial / software demo; its steps are included.

1. **Write the content**: write yours in the same 4 steps as the original (narrative line under “Content and structure”)
2. **Collect material**: the real material in the picture (UI screenshot) needs the original files, listed under “What to prepare”
3. **Motion graphics**: have the agent make an editable first version and change the text and pictures on top of it rather than starting from scratch; the first version is only a start, where it differs from the original is under “Code build”
4. **Voice**: the original is human recording; record it yourself or use TTS; delivery per “Acting and emotion”
5. **Edit**: follow the order and lengths in the shot list; the original has 6 shots at 5.3s each
6. **Subtitles and styled text**: import `packaging/subtitles.srt` and replace the words; timing and style under “Packaging layer”
7. **Sound effects**: 11; place similar ones from a library at the times under “Sound”
8. **Put it together and compare**: hand the shots you made to the agent; it places them on the original timeline, keeps the original where yours are missing, and renders a side-by-side comparison with the original

### What to prepare

- Real files shown in the picture (screenshots, photos, recordings; get the originals):
  - **UI screenshot** (whole frame): shots #6, 15.7s in all

### Code build

Have a strong coding model (such as Claude Opus 5.5 or later, or the Gemini 4 series) rebuild it in code as one project, optionally on an HTML video framework such as HyperFrames or Remotion: cuts, transitions and each shot's key frames from "Rhythm and key frames", layout, colours and elements from the scenes below. Text and UI are 100% controllable, changing copy is a data change.

`rea-video code-remake <breakdown folder>` only makes a quick draft: it renders `code/remake.mp4` from each scene's sampled points / cut-out, motion and background glow and scores it. Particles, point clouds and data visualisations on a dark ground come close; an illustrated character's acting and morph transitions do not.

- Part 1: shots #1–#6 (0.0–31.7s); #6 use real screen recordings

Remake assets (all in the report folder; hand them over together with the data below to whoever writes the code, or to an LLM):
- `shots/shot_XXX_first.jpg` / `_last.jpg`: first / last frame of each shot at full size, for layout, type size and margins
- `shots/shot_XXX_strip.jpg`: key frames about every 0.5 s, to follow the animation
- `shots/shot_XXX_elements.jpg` and `_el_NN.jpg` / `_st_NN.jpg` / `_ly_NN.jpg`: full-size crop of every element once settled, numbered as in the motion timeline; redraw shapes from them, cut out icons, logos and illustrations that cannot be redrawn
- `packaging/overlays.ass`, `packaging/timeline.json`: timing, position and colour of the text

How to build the pictures (by the measured picture type):
- kinetic type: Word-by-word spring() entrances (offset + scale + opacity), highlight boxes on key words; match font, size and leading from the frame
- data chart: SVG / D3 scales for axes and marks, numbers counted up with interpolate(), bars / lines grown with spring()
- UI / document: HTML / CSS cards and layout matched to the frame (radius, shadow, type sizes), elements enter with spring(); a real UI can be screen-recorded
- vector shapes: SVG shapes + interpolate() / spring() keyframes, positions and timing measured from the frame

| Shot | Time | Build | Picture | Camera | Colours | On-screen text |
|---|---|---|---|---|---|---|
| #1 | 0.0–1.2s | kinetic type | Black title card with a 3D-tilted video panel; talking head points up below. | static frame, elements move inside it | ground #000206 · #f9f9f9 #624f48 #e0d7d1 #ba937a · drawn #f6f6f7 #d5cabd #a5907e #665b53 | AI EDITED THIS, WTF! / Claude x Motion Graphics /  Claude x Motion Graphics |
| #2 | 1.2–3.5s | kinetic type | Instagram-style follow pill animation and floating phones on off-white. | static | ground #f7faf9 · #dad5d0 #b4afae #9c877c #1a1a1a · drawn #161515 #564b48 #956e54 #a49d97 | AI EDITED THIS, WTF! /  Claude x Motion Graphics / AI EDITEDTHIS, WTF! /  Claude x Metion Graphics / Reels / Reols |
| #3 | 3.5–11.2s | data chart | Claude chat window, path line into a folder, photo cards bursting out. | static frame, elements move inside it | white | *Claude / Create 5 videos of me] |
| #4 | 11.2–14.3s | UI / document | Travel-map motion graphic from New York to London. | static frame, elements move inside it | white | Six-second transatlantic hop / NEW YORK TO / pob / SWEDEN / LONDON / 5,570 km compressed |
| #5 | 14.3–16.1s | vector shapes | Orbiting photo cards and the HyperFrames logo. | static | white | Search.... |
| #6 | 16.1–31.7s | UI / document | Real UI screenshots animated in: template catalog, install command, Claude prompt, browser preview of the result. | static frame, elements move inside it | white | Do / HeyGen / HyperFrames / Documentation / Catalog / Search.. |

**Picture scenes** (a new scene whenever what is drawn moves or changes shape as a whole inside a shot. `frames/` holds first / middle / last full-size frames per scene, `scene_XX_layer.png` the drawn layer of the middle frame (background and text removed, alpha by how strongly it stands out), `frames/points/scene_XX.json` samples of that layer, one `x y r g b a` per row with x, y in 0–1. Place particles, trace lines or redraw shapes from these instead of guessing from a description. `track` in `frames/scenes.json` follows the layer's centre and spread over time)

| Scene | Shot | Time | Ground | Background glow | Drawn colours | Pieces | Area (x0 y0 x1 y1) | Motion |
|---|---|---|---|---|---|---|---|---|
| scene_01 | #1 | 0.0–1.2s | #000309 | #fefdfd, centre (0.47, 0.79), radius 0.49 | #f3f2ee #a7816b #595155 | 208 | 0.06 0.16 0.98 0.96 | near still |
| scene_02 | #2 | 1.2–3.5s | #ffffff | #896759, centre (0.56, 0.65), radius 0.37 | #6b574e #1d1c1a #b0937a | 398 | 0.20 0.24 0.96 0.99 | near still |
| scene_03 | #3 | 3.5–8.3s | #f5f6ee | #8e6b5b, centre (0.54, 0.84), radius 0.30 | #725c53 #b18d75 #352a26 | 173 | 0.07 0.51 0.96 0.99 | near still |
| scene_04 | #3 | 8.3–11.2s | #f5f6ee | #8d6b5c, centre (0.44, 0.47), radius 0.44 | #705c4d #929a93 #28251c | 309 | 0.04 0.07 0.95 0.99 | morphs in from the last scene, zoom out 3%/s, pans (+1.1%, -0.6%)/s |
| scene_05 | #4 | 11.2–14.3s | #d8dfe1 | #876758, centre (0.54, 0.76), radius 0.20 | #50443d #858b8c #f9fcf9 | 350 | 0.09 0.05 0.96 0.99 | zoom in 1%/s |
| scene_06 | #5 | 14.3–16.1s | #0a0b0e | #fbf9f7, centre (0.48, 0.78), radius 0.49 | #f9f9f6 #cdc4b5 #787160 | 232 | 0.02 0.09 0.98 0.96 | near still |

When built, score it with `rea-video compare original remake --scenes frames/scenes.json -o dir` (each side's drawn layer is taken against its own ground, so a new ground colour still compares) and fix the lowest-scoring scenes first, from `compare_worst.jpg`.

Per-shot motion timeline (measured: positions in % of frame width / height, colours sampled once the element settles; read together with the key-frame strip)

<details class="ref"><summary>Motion #1 0.0–1.2s · 1 events</summary>

![#1 0.0–1.2s](shots/shot_001_strip.jpg)

- Ground #000206; other main colours #f9f9f9 #624f48 #e0d7d1 #ba937a; drawn layer #f6f6f7 #d5cabd #a5907e #665b53
Element crops (numbers match the motion list below; L = the continuously moving layer mid-shot and at the end, S = elements that never move), full-size files in `shots/`:

![#1 0.0–1.2s](shots/shot_001_elements.jpg)

- [crop L1](shots/shot_001_ly_01.jpg) [crop L2](shots/shot_001_ly_02.jpg) · Continuous layer: 48% of the frame moves through the whole shot (x 2%–100%, y 22%–100%), e.g. drifting gradients, particle flow, breathing glow
1. 0.07–0.40s · bottom left (x 4%–29%, y 69%–90%) · disappears, moves leftward, ease-in-out · #af8470 · [crop](shots/shot_001_el_01.jpg)

</details>

<details class="ref"><summary>Motion #2 1.2–3.5s · 10 events</summary>

![#2 1.2–3.5s](shots/shot_002_strip.jpg)

- Ground #f7faf9; other main colours #dad5d0 #b4afae #9c877c #1a1a1a; drawn layer #161515 #564b48 #956e54 #a49d97
Element crops (numbers match the motion list below; L = the continuously moving layer mid-shot and at the end, S = elements that never move), full-size files in `shots/`:

![#2 1.2–3.5s](shots/shot_002_elements.jpg)

- S1. never moves: shape / text block · x 16%–38%, y 56%–68% · #ccbba4 · [crop](shots/shot_002_st_01.jpg)
- S2. never moves: shape / text block · x 59%–63%, y 56%–57% · #395173 · [crop](shots/shot_002_st_02.jpg)
- S3. never moves: shape / text block · x 67%–97%, y 56%–75% · #3c4c5f · text “Reels” · [crop](shots/shot_002_st_03.jpg)
- S4. never moves: shape / text block · x 9%–13%, y 60%–64% · #c9a881 · [crop](shots/shot_002_st_04.jpg)
- S5. never moves: shape / text block · x 21%–28%, y 69%–80% · #d6cdc3 · [crop](shots/shot_002_st_05.jpg)
- S6. never moves: shape / text block · x 91%–94%, y 69%–71% · #c3c9d2 · [crop](shots/shot_002_st_06.jpg)
- S7. never moves: shape / text block · x 93%–100%, y 71%–75% · #6e7076 · [crop](shots/shot_002_st_07.jpg)
- [crop L1](shots/shot_002_ly_01.jpg) [crop L2](shots/shot_002_ly_02.jpg) · Continuous layer: 27% of the frame moves through the whole shot (x 11%–100%, y 9%–100%), e.g. drifting gradients, particle flow, breathing glow
1. 1.27–1.53s · top (x 18%–82%, y 22%–34%) · changes, moves leftward, ease-out · #131717 · text “Rourke / Follow / @rourke” · [crop](shots/shot_002_el_01.jpg)
2. 1.53–1.67s · top (x 36%–82%, y 25%–31%) · appears, slides rightward, instant · #0089f7 · text “Rourke / Follow / @rourke” · [crop](shots/shot_002_el_02.jpg)
3. 2.33–2.60s · top right (x 58%–78%, y 25%–31%) · disappears, linear · #008afb · text “Follow / Following ~” · [crop](shots/shot_002_el_03.jpg)
4. 2.60–3.40s · top (x 0%–100%, y 21%–36%) · changes, moves leftward, ease-in-out · #857c7a · text “Rourke / Follow / @rourke” · [crop](shots/shot_002_el_04.jpg)
5. 2.67–3.47s · top (x 0%–96%, y 0%–19%) · changes, moves leftward, ease-in-out · #a59994 · text “AI EDITED THIS, WTF! /  Claude x Motion Graphics / AI EDITEDTHIS, WTF!” · [crop](shots/shot_002_el_05.jpg)
6. 2.67–3.40s · top (x 40%–58%, y 0%–12%) · changes, moves upward, ease-in-out · #a78f8a · text “AI EDITED THIS, WTF! / AI EDITEDTHIS, WTF! / Reels” · [crop](shots/shot_002_el_06.jpg)
7. 2.67–2.93s · middle (x 44%–71%, y 36%–50%) · appears, unfolds downward (draw-on / grow / wipe), ease-out · #b3b2b3 · [crop](shots/shot_002_el_07.jpg)
8. 2.73–3.47s · middle left (x 0%–38%, y 36%–56%) · appears, unfolds leftward (draw-on / grow / wipe), instant · #c4babb · [crop](shots/shot_002_el_08.jpg)
9. 2.73–3.40s · middle (x 40%–60%, y 45%–56%) · appears, slides downward, linear · #afadab · text “All made by Claude” · [crop](shots/shot_002_el_09.jpg)
10. 2.80–3.47s · middle right (x 73%–96%, y 39%–58%) · appears, slides downward, ease-in-out · #afabb0 · text “Reels” · [crop](shots/shot_002_el_10.jpg)

</details>

<details class="ref"><summary>Motion #3 3.5–11.2s · 0 events</summary>

- No element motion measured (still picture or only slight changes)

</details>

<details class="ref"><summary>Motion #4 11.2–14.3s · 0 events</summary>

- No element motion measured (still picture or only slight changes)

</details>

<details class="ref"><summary>Motion #5 14.3–16.1s · 0 events</summary>

- No element motion measured (still picture or only slight changes)

</details>

<details class="ref"><summary>Motion #6 16.1–31.7s · 0 events</summary>

- No element motion measured (still picture or only slight changes)

</details>

### Acting and emotion

In a prompt, describe the visible expression and movement rather than words like “happy” or “sad”, and keep it smaller rather than bigger (strong emotion words tend to give mask faces and forced smiles); get the expression right in the first frame; for shots with lines, make the voice with its delivery first and let the picture act to it. For generated shots the Face and Movement below are already in the generation-unit prompts.

| Shot | Who | Emotion (strength) | Face | Movement / change | Delivery | How to get it |
|---|---|---|---|---|---|---|
| #1 | Rourke Heath | excited (medium) ★key | eyebrows up, talking to lens | points up with both index fingers at the graphic | fast, direct | voice first, then drive |

- **voice first, then drive**: Speaking: make the voice with its delivery first (TTS with tone tags only where the emotion turns, or a real recording), then drive mouth and face from that audio (Kling Avatar, OmniHuman); with a video model that makes sound itself, put the line and its delivery in the prompt together

### Edit

- Cut in the order and lengths of the shot list
- Approach: Hard 50/50 split; top half animated cards with eased slides, bottom talking head unbroken
- Rhythm: 5.3s per shot; transitions cut×5

## Appendix

### Shot by shot

Each shot has two parts: what is visible on screen, and how the tools infer it was made (with the basis); remake prompts last. Folded by default.

<details class="ref"><summary>#1 00:00.000–00:01.200 · code / template render</summary>

![shot_001](shots/shot_001.jpg)

**Visible on screen** (check against the frames)
- Picture: Black title card with a 3D-tilted video panel; talking head points up below.
- Acting: excited (medium) · eyebrows up, talking to lens; delivery: fast, direct
- Text track (text in the picture/middle): VANS / custom clasuc / ustom classic
- Text track (text in the picture/top): AI EDITED THIS, WTF! / Claude x Motion Graphics /  Claude x Motion Graphics
- [AI assistant review] Bold white sans title 'AI EDITED THIS, WTF!' and 'Claude x Motion Graphics' on black
- [AI assistant review] Tilted 3D box with a video on its faces

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: code / template render 100%, live action 0%, AI-generated video 0% (user)
- Material: rendered by the creator
- Basis (tool measurements, not necessarily visible to the eye):
  - [User correction] Changed to code / template render: Reviewed by eye: code-rendered motion graphics
  - Native 60fps with almost no duplicate frames: generators usually output 24/30fps, native high-frame-rate footage is mostly phone / camera captured
  - Platform transcode (YouTube) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content
  - 100% of sampled frames show a frontal face on a fixed camera, voice on the audio track

- Remake: Code render: have a strong coding model (such as Claude Opus 5.5 or later, or the Gemini 4 series) rebuild it in code from the rhythm, key frames and layout, optionally on an HTML video framework such as HyperFrames or Remotion; 100% controllable, no video model needed

</details>

<details class="ref"><summary>#2 00:01.200–00:03.533 · code / template render</summary>

![shot_002](shots/shot_002.jpg)

**Visible on screen** (check against the frames)
- Picture: Instagram-style follow pill animation and floating phones on off-white.
- Text track (text in the picture/middle): Rourke / Follow / @rourke / 886.9Kfollowers
- Text track (text in the picture/middle): VANS / aricm dlasuc / cstom classic / urstom classic
- Text track (text in the picture/middle): Reels / All made by Claude
- Text track (text in the picture/top): AI EDITED THIS, WTF! /  Claude x Motion Graphics / AI EDITEDTHIS, WTF! /  Claude x Metion Graphics
- [AI assistant review] Rounded profile pill 'Rourke' with a Follow button that changes to Following, floating phone mock-ups

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: code / template render 100%, live action 0%, AI-generated video 0% (user)
- Material: rendered by the creator
- Basis (tool measurements, not necessarily visible to the eye):
  - [User correction] Changed to code / template render: Reviewed by eye: code-rendered motion graphics
  - Platform transcode (YouTube) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content
  - 100% of sampled frames show a frontal face on a fixed camera, voice on the audio track

- Remake: Code render: have a strong coding model (such as Claude Opus 5.5 or later, or the Gemini 4 series) rebuild it in code from the rhythm, key frames and layout, optionally on an HTML video framework such as HyperFrames or Remotion; 100% controllable, no video model needed

</details>

<details class="ref"><summary>#3 00:03.533–00:11.200 · code / template render</summary>

![shot_003](shots/shot_003.jpg)

**Visible on screen** (check against the frames)
- Picture: Claude chat window, path line into a folder, photo cards bursting out.
- Text track (text in the picture/middle): *Claude / How can I help you today? / Claude
- Text track (text in the picture/middle): All made by Claude / WTF!! / CUBA
- Text track (text in the picture/middle): character-sheet.png / Create 5 videos / character-sheet.ong / Create 5.videos of me
- Text track (text in the picture/middle): VANS / custom classic / SIQN CO / custom classuc
- [AI assistant review] Face card over a Claude chat window, orange line drawing to a blue folder, photos flying out
- [AI assistant review] Captions 'All made by Claude' and 'WTF!!' are part of the graphics

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: code / template render 100%, live action 0%, AI-generated video 0% (user)
- Material: rendered by the creator
- Basis (tool measurements, not necessarily visible to the eye):
  - [User correction] Changed to code / template render: Reviewed by eye: code-rendered motion graphics
  - Platform transcode (YouTube) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content
  - 100% of sampled frames show a frontal face on a fixed camera, voice on the audio track

- Remake: Code render: have a strong coding model (such as Claude Opus 5.5 or later, or the Gemini 4 series) rebuild it in code from the rhythm, key frames and layout, optionally on an HTML video framework such as HyperFrames or Remotion; 100% controllable, no video model needed

</details>

<details class="ref"><summary>#4 00:11.200–00:14.350 · code / template render</summary>

![shot_004](shots/shot_004.jpg)

**Visible on screen** (check against the frames)
- Picture: Travel-map motion graphic from New York to London.
- Text track (text in the picture/middle): CUBA / DOMINICAN / New York / MON
- Text track (text in the picture/middle): ANS / VANS / ESIQN C
- Text track (text in the picture/middle): New York / JFK/NYC / pressed / BELGIUM
- Text track (text in the picture/middle): YORK TO / ON / UNITE / KINGDO
- [AI assistant review] Flat map, 'NEW YORK TO LONDON' title, dotted route with a plane, avatar pin at London

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: code / template render 100%, live action 0%, AI-generated video 0% (user)
- Material: rendered by the creator; real or not, to confirm: photo / image
- Basis (tool measurements, not necessarily visible to the eye):
  - [User correction] Changed to code / template render: Reviewed by eye: code-rendered motion graphics
  - OCR reads 5 lines of small text: the frame holds a UI / document screenshot
  - Native 60fps with almost no duplicate frames: generators usually output 24/30fps, native high-frame-rate footage is mostly phone / camera captured
  - Platform transcode (YouTube) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content
  - 100% of sampled frames show a frontal face on a fixed camera, voice on the audio track

- Remake: Code render: have a strong coding model (such as Claude Opus 5.5 or later, or the Gemini 4 series) rebuild it in code from the rhythm, key frames and layout, optionally on an HTML video framework such as HyperFrames or Remotion; 100% controllable, no video model needed

</details>

<details class="ref"><summary>#5 00:14.350–00:16.050 · code / template render</summary>

![shot_005](shots/shot_005.jpg)

**Visible on screen** (check against the frames)
- Picture: Orbiting photo cards and the HyperFrames logo.
- Text track (text in the picture/middle): VANS / custom classuc / custom clasuc / custom classc
- Text track (text in the picture/middle): HeyGen / HyperFrames
- Text track (text in the picture/middle): Search....
- [AI assistant review] Photo cards orbit on dark, then a HeyGen HyperFrames logo

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: code / template render 100%, live action 0%, AI-generated video 0% (user)
- Material: rendered by the creator; real or not, to confirm: photo / image
- Basis (tool measurements, not necessarily visible to the eye):
  - [User correction] Changed to code / template render: Reviewed by eye: code-rendered motion graphics
  - Platform transcode (YouTube) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content
  - 100% of sampled frames show a frontal face on a fixed camera, voice on the audio track

- Remake: Code render: have a strong coding model (such as Claude Opus 5.5 or later, or the Gemini 4 series) rebuild it in code from the rhythm, key frames and layout, optionally on an HTML video framework such as HyperFrames or Remotion; 100% controllable, no video model needed

</details>

<details class="ref"><summary>#6 00:16.050–00:31.700 · screen recording / screenshot; brings in real material (UI screenshot)</summary>

![shot_006](shots/shot_006.jpg)

**Visible on screen** (check against the frames)
- Picture: Real UI screenshots animated in: template catalog, install command, Claude prompt, browser preview of the result.
- Text track (text in the picture/middle): Search... / #K / X Post Card / Social Overlays
- Text track (text in the picture/middle): Social Overlays / Instagram Follow / Reddit Post Card / X Post Card
- Text track (text in the picture/middle): macOs Notification / Reddit Post Card / TikTok Follow / Animated X/Twitter pos
- Text track (text in the picture/middle): Spotify Now Playing / TikTok Follow / Shader Transitions / Chromatic Radial Split
- [AI assistant review] Template catalog list (Instagram Follow, X Post Card...), terminal 'npx hyperframes add instagram-follow', Claude prompt box with thumbnails, localhost browser preview

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: screen recording / screenshot 100%, live action 0%, AI-generated video 0% (user)
- Material: the user's real material: UI screenshot
- Basis (tool measurements, not necessarily visible to the eye):
  - [User correction] Changed to screen recording / screenshot: Reviewed by eye: real UI screenshots
  - OCR reads 8 lines of small text: the frame holds a UI / document screenshot
  - Platform transcode (YouTube) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content
  - 100% of sampled frames show a frontal face on a fixed camera, voice on the audio track

- Remake: Screen recording / screenshot: rebuild from a real screen recording or web screenshot; real material the user must supply: UI screenshot (whole frame)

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
