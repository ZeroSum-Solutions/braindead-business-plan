# How this video was made: video.mp4

**In one line**: Older (April 2024) hard 50/50 split: Photoshop screen recording on top, full-width talking head below, one feature in 23 s.
**How it was made**: Mixed production: screen recording / screenshot 66% + still image + pan/zoom 32% + static hold 2%

- 0:22 · vertical 9:16 · 8 shots, 2.9s each on average
- Confidence 100%, based on: tool measurements + AI assistant reviewed 8 shots + user corrections
- ⚠️ 3 points are uncertain, see “Open questions”

![storyboard](storyboard.jpg)

# Part one · Breakdown: how this video is built

## What makes it work

- **The hook**: 0-3 s: the top half zooms from a portrait into the eye with a '5x Zoom' label in white serif with black outline, while he says 'Photoshop's new feature allows you to upscale your images to crazy quali
- 0-3 s result first: zoom into the eye with a '5x Zoom' label
- 3-16 s steps in menu order as screen recording: Filter > Neural Filters > Super Zoom > magnifier > OK
- 16-22 s repeat the payoff zoom, then 'follow for more Photoshop tips' at about 20-22 s
- 22.5 s last frame is the cover: before/after split portrait with a Ps icon and yellow 'UPSCALE' title

## Production pipeline at a glance

| Stage | What this video uses | Remake approach |
|---|---|---|
| **Base picture** | screen recording / screenshot 4 shots (66%), still image + pan/zoom 3 shots (32%), static hold 1 shot (2%); includes real material in 7 shots (98%) | screen recording / motion graphics in code; a single image held or moved |
| **Packaging** | 8 subtitle lines (middle, up to 2 rows): white text, keywords highlighted in black, line height 1.3%; entrance: hard in×5, scale pop×1; styled text ×1 (large size, yellow fill): "UPSCALE"; text label ×8: "pexels-pixabay", "3D Mode", "5x Zoom", "5x Zoom", "2800", "3D Mode" …; counter ×13: "4000", "50", "00", "500", "3400", "3100" …; SFX hits on: subtitle in ×2, text label in ×1 | export `packaging/subtitles.srt` for timeline alignment |
| **Sound** | voice（human recording）, music (131 BPM, to confirm), 4 distinct effects (6 hits) | voice: record it yourself; music: find a track with the same tempo and mood; effects: add from a library at the listed times |

## Content and structure

- The narrative line below comes from reading each shot; the lines were not transcribed separately, subtitle text is under “Packaging layer”

**Narrative line**

Keep this line in a remake: same order, same job at each step, with the point refilled from your own cases, numbers and material, so it is more than a change of subject.

| Time | Shots | Job | What it says |
|---|---|---|---|
| 0.0–3.3s | #1 | grab attention | Show the upscaled result first with a punch-in |
| 3.3–16.4s | #2–#4 | add information | Open the menu → Open Neural Filters → Find and run the filter |
| 16.4–18.9s | #5, #6 | show evidence | Zoom into the output → Detail close-up |
| 18.9–23.0s | #7, #8 | call to action | Payoff zoom under the follow line → Cover frame at the end |

## Shot list

| # | Frame | Time | What it says | Picture | Camera | Made with |
|---|---|---|---|---|---|---|
| 1 | ![#1](shots/shot_001_first.jpg) | 0:00.0 · 3.3s | grab attention: Show the upscaled result first with a punch-… | Zoom from a portrait into the eye, '5x Zoom' label; talking … | static | still image + pan/zoom |
| 2 | ![#2](shots/shot_002_first.jpg) | 0:03.3 · 2.7s | add information: Open the menu | Photoshop screen recording: Filter menu open over the portra… | static | screen recording / screenshot |
| 3 | ![#3](shots/shot_003_first.jpg) | 0:05.9 · 0.8s | add information: Open Neural Filters | Neural Filters panel loading. | static (subject moves) | screen recording / screenshot |
| 4 | ![#4](shots/shot_004_first.jpg) | 0:06.7 · 9.7s | add information: Find and run the filter | Screen recording of Super Zoom settings and the magnifier be… | static | screen recording / screenshot |
| 5 | ![#5](shots/shot_005_first.jpg) | 0:16.4 · 2.1s | show evidence: Zoom into the output | Zooming into the upscaled document in Photoshop. | smooth move | screen recording / screenshot |
| 6 | ![#6](shots/shot_006_first.jpg) | 0:18.5 · 0.5s | show evidence: Detail close-up | Upscaled face close-up. | static (subject moves) | still image + pan/zoom |
| 7 | ![#7](shots/shot_007_first.jpg) | 0:18.9 · 3.6s | call to action: Payoff zoom under the follow line | Slow zoom into the eye while he says 'this is insane, follow… | static | still image + pan/zoom |
| 8 | ![#8](shots/shot_008_first.jpg) | 0:22.5 · 0.5s | call to action: Cover frame at the end | Thumbnail/cover card held for the last 0.5 s. | static | static hold |

## Cast, scenes and props

- **Visual style**: Photoshop dark UI and a photo portrait on top, natural webcam below.

- No cast extracted this time (needs AI image reading); shots where the face detector saw a face (person or character): #1–#8

## Packaging layer (subtitles / styled text / stickers / sound-effect hits)

- 8 subtitle lines (middle, up to 2 rows): white text, keywords highlighted in black, line height 1.3%; entrance: hard in×5, scale pop×1
- styled text ×1 (large size, yellow fill): "UPSCALE"
- text label ×8: "pexels-pixabay", "3D Mode", "5x Zoom", "5x Zoom", "2800", "3D Mode" …
- counter ×13: "4000", "50", "00", "500", "3400", "3100" …
- SFX hits on: subtitle in ×2, text label in ×1

<details class="ref"><summary>text timeline (30 rows)</summary>

| Time | Kind | Text | Style | In / out | SFX |
|---|---|---|---|---|---|
| 0.00–3.10s | text label | pexels-pixabay-60644.jpg | grey text, keywords highlighted in grey, line height 1.2% (about 22px) | — | — |
| 0.50–3.10s | text label | 3D Mode | grey text, line height 0.8% (about 16px) | hard out | — |
| 0.50–0.60s | counter | 4000 | grey text, keywords highlighted in grey, line height 0.9% (about 17px) | hard in / hard out | — |
| 0.50–0.60s | counter | 50 | grey text, line height 0.6% (about 12px) | hard in / hard out | — |
| 0.50–0.60s | counter | 00 | grey text, bold, line height 0.5% (about 11px) | hard in / hard out | — |
| 0.50–0.60s | counter | 500 | grey text, grey outline, line height 0.5% (about 11px) | hard in / hard out | — |
| 1.00–3.10s | counter | 3400 | grey text, keywords highlighted in black, line height 0.9% (about 17px) | hard in / hard out (bounces / changes colour midway) | — |
| 1.30–1.60s | text label | 5x Zoom | white text, black outline, line height 5.2% (about 100px) | hard in / hard out | — |
| 2.00–3.60s | counter | 3100 | grey text, keywords highlighted in grey, line height 0.9% (about 17px) |  (bounces / changes colour midway) | — |
| 2.00–2.60s | counter | 3000 | grey text, line height 0.6% (about 12px) | — | — |
| 2.00–3.10s | text label | 5x Zoom | white text, black outline, line height 5.1% (about 98px) | hard in / hard out | — |
| 3.00–3.30s | text label | 2800 | grey text, keywords highlighted in grey, line height 0.9% (about 17px) | hard out | click |
| 4.00–5.10s | subtitle | Sharpen | black text, white outline, line height 1.3% (about 26px) | pop | pop |
| 4.50–5.10s | subtitle | Stylize ⏎ Video | black text, white outline, line height 1.2% (about 23px) | hard out | — |
| 5.90–6.70s | subtitle | CREATIVE | grey text, line height 1.2% (about 24px) | hard in / hard out | — |
| 6.50–6.60s | subtitle | Landscape Mi... | grey text, keywords highlighted in black, line height 1.2% (about 24px) | hard in / hard out | — |
| 6.70–7.60s | subtitle | Colorize | white text, black outline, line height 1.3% (about 26px) | hard in | — |
| 7.00–15.60s | subtitle | Style Transfer | white text, keywords highlighted in black, line height 1.2% (about 24px) | — | — |
| 7.50–15.60s | subtitle | Colorize | white text, line height 1.3% (about 26px) | hard in | — |
| 16.00–16.10s | subtitle | Colorize | white text, keywords highlighted in black, line height 1.3% (about 26px) | hard in / hard out | pop |
| 17.00–20.60s | text label | 3D Mode | grey text, line height 0.9% (about 17px) | hard in / hard out | — |
| 18.00–19.10s | counter | 500 | grey text, line height 0.9% (about 17px) | pop / shrink out | — |
| 18.50–19.10s | counter | 3000 | grey text, line height 0.9% (about 17px) | slide in / hard out | — |
| 18.50–19.60s | counter | 6500 | grey text, keywords highlighted in grey, line height 0.8% (about 16px) | fade in / hard out (bounces / changes colour midway) | — |
| 18.50–21.10s | counter | 2500 | grey text, keywords highlighted in grey, line height 0.9% (about 17px) | hard in / fade out | — |
| 19.50–19.60s | counter | 5800 | grey text, line height 0.8% (about 15px) | hard out | — |
| 20.00–20.60s | text label | Untitled4  ⏎ 3600 | grey text, keywords highlighted in black, line height 0.9% (about 17px) | pop / hard out | — |
| 20.00–22.10s | counter | 3000 | grey text, line height 0.9% (about 17px) | pop / hard out | — |
| 22.50–23.00s | text label | Ps | cyan text, black box, gradient, keywords highlighted in blue, line height 3.8% (about 74px) | hard in | — |
| 22.50–23.00s | styled text | UPSCALE | yellow text, black outline, bold, line height 8.1% (about 155px) | hard in | — |

</details>

- Remake: import `packaging/subtitles.srt` into your editor and replace the words; styled version in `packaging/overlays.ass`

## Sound

**Voice**

- male-leaning
- Source: human recording
- Remake: record it yourself: phone or lavalier mic close to the mouth, in a quiet room; rewrite the lines from the script table

**Music**

- Tempo: 131 BPM; D minor; ending: ends_with_video
- Source: to confirm
- Remake: The original track leans stock library music: search a library by BPM / mood / key for a similar track, or generate a royalty-free track in a similar style with AI

**Sound effects** (6 hits, 4 distinct sounds)

| Sound | Listen | Type | Times used | At | On screen |
|---|---|---|---|---|---|
| F1 | [listen](sfx/sfx_01.wav) | click | 1 | 3.1s | text label "2800" appears |
| F2 | [listen](sfx/sfx_02.wav) | pop | 3 | 3.8s, 5.6s, 15.9s | subtitle "Sharpen" appears; subtitle "Colorize" appears |
| F3 | [listen](sfx/sfx_03.wav) | pop | 1 | 9.6s | — |
| F4 | [listen](sfx/sfx_04.wav) | ding | 1 | 12.6s | — |

- Remake: play each sound, find a similar one in your editor's library and place it at the times under “At”

**Listen to the tracks**

- voice: [stems/vocals.wav](stems/vocals.wav)
- music: [stems/music.wav](stems/music.wav)

<details class="ref"><summary>Sound measurements and evidence</summary>

![audio](audio.png)

- Loudness -19.6 dBFS, peak -0.1 dBFS
- sound runs across cuts, laid in post as one bed (background changes 6.3dB at cuts vs 6.9dB within shots)
- Voice on 80% of the duration, pitch about 147.0Hz
- Voice source: human recording (human recording 74%, TTS voice-over 22%, native dialogue from the AI video model 4%)
  - The reviewer says the narrator is a real person: Presenter talks to camera in the bottom half for the full 23 s; mouth shapes change continuously in sync with the line (10 fps crop 1-3 s). Note: short-haired look and a different room (yellow slat wa
  - Voice and background sound run across cuts: the voice-over was laid on separately in post (TTS or a human voice-over)
- tempo may also be 65.4/261.7 BPM; music on 78% of the duration (4.5–22.5s); section changes at 18.5s; 14% of cuts land on a beat (chance: about 24%)
- Music source: to confirm (stock library music 52%, AI-generated music 30%, well-known song 17%)
  - The music is a bed under the picture: in a regular video the bed usually comes from a stock library (prior)
  - The voice is speech / narration, not singing (sustained-pitch ratio 0.11): a regular "voice-over + music bed" video
  - Music and video end together: edited to length or custom-made (either source possible, weak evidence)
  - Nothing about this track beyond the format prior and weak cues like the ending (no source heard, no platform music tag): source to confirm; an AI-generated bed cannot be told from a library bed here
  - How to confirm: Check the music tag on the original Douyin / Xiaohongshu / TikTok post: a song title → existing track; "original sound - @creator" → uploaded by the creator (for music videos, usually an AI song)
  - How to confirm: Run it through Shazam / ACRCloud or another song-ID service: a hit means an existing song

</details>

## Open questions

- Shot #3 (5.9–6.7s): embedded video clip: real material or generated, to confirm
- No AI listened to the soundtrack (the review covered the picture only): real voice versus TTS is inferred from the waveform; the effects were found on the separated effects track and their types are estimated from the sound. Play the stems and each effect under “Sound” to check
- music source to confirm: most likely stock library music (52%); how to check is under “Sound”

# Part two · Remake plan

## Remake it yourself: do it in this order

Copy the method and the rhythm, not the pictures: keep what each part does and fill it with your own content and material.

This is a screen tutorial / software demo. Do the steps in this order; the detail for each is in the matching subsection below. 34% of the time is a stills with pan and zoom (photo story); its steps are included.

1. **Write the content**: write yours in the same 4 steps as the original (narrative line under “Content and structure”)
2. **Collect material**: the real material in the picture (photo, screen recording, UI screenshot) needs the original files, listed under “What to prepare”
3. **Motion graphics**: have the agent make an editable first version and change the text and pictures on top of it rather than starting from scratch; the first version is only a start, where it differs from the original is under “Code build”
4. **Stills with moves**: swap in your images; the agent moves them the way the original does
5. **Voice**: the original is human recording; record it yourself or use TTS
6. **Edit**: follow the order and lengths in the shot list; the original has 8 shots at 2.9s each; 4 transitions under “Edit”
7. **Subtitles and styled text**: import `packaging/subtitles.srt` and replace the words; timing and style under “Packaging layer”
8. **Music**: find a track at the same tempo and mood (source: to confirm, about 131 BPM, D minor)
9. **Sound effects**: 6; place similar ones from a library at the times under “Sound”
10. **Put it together and compare**: hand the shots you made to the agent; it places them on the original timeline, keeps the original where yours are missing, and renders a side-by-side comparison with the original

### What to prepare

- Real files shown in the picture (screenshots, photos, recordings; get the originals):
  - **photo** (whole frame): shots #1, #6, #7, 7.3s in all
  - **UI screenshot** (whole frame): shots #2–#5, 15.2s in all
  - **screen recording** (part of the frame x29% y1% w29% h13%): shots #2, 2.7s in all
  - **screen recording** (part of the frame x29% y15% w29% h13%): shots #2, 2.7s in all

### Code build

Have a strong coding model (such as Claude Opus 5.5 or later, or the Gemini 4 series) rebuild it in code as one project, optionally on an HTML video framework such as HyperFrames or Remotion: cuts, transitions and each shot's key frames from "Rhythm and key frames", layout, colours and elements from the scenes below. Text and UI are 100% controllable, changing copy is a data change.

`rea-video code-remake <breakdown folder>` only makes a quick draft: it renders `code/remake.mp4` from each scene's sampled points / cut-out, motion and background glow and scores it. Particles, point clouds and data visualisations on a dark ground come close; an illustrated character's acting and morph transitions do not.

- Part 1: shots #2–#5 (3.3–18.5s); #2–#5 use real screen recordings

Remake assets (all in the report folder; hand them over together with the data below to whoever writes the code, or to an LLM):
- `shots/shot_XXX_first.jpg` / `_last.jpg`: first / last frame of each shot at full size, for layout, type size and margins
- `shots/shot_XXX_strip.jpg`: key frames about every 0.5 s, to follow the animation
- `shots/shot_XXX_elements.jpg` and `_el_NN.jpg` / `_st_NN.jpg` / `_ly_NN.jpg`: full-size crop of every element once settled, numbered as in the motion timeline; redraw shapes from them, cut out icons, logos and illustrations that cannot be redrawn
- `packaging/overlays.ass`, `packaging/timeline.json`: timing, position and colour of the text

How to build the pictures (by the measured picture type):
- data chart: SVG / D3 scales for axes and marks, numbers counted up with interpolate(), bars / lines grown with spring()

| Shot | Time | Build | Picture | Camera | Colours | On-screen text |
|---|---|---|---|---|---|---|
| #2 | 3.3–5.9s | data chart | Photoshop screen recording: Filter menu open over the portrait. | static | white, orange | Q / File Edit Image Layer Type Select Filter 3D View Plugins Window Help /  AutoSelect: / Show Transform Controls / 3D Mc / -luca-de-massis-83080741-9136297.jpg @ 13.9% (Layer 0, RGB/8) * |
| #3 | 5.9–6.7s | data chart | Neural Filters panel loading. | static frame, elements move inside it | ground #4f4f4f · #c9c7bb #2b2623 #eee6d3 #ecbe5b · drawn #302215 #e9e2cf #f0bf5c #594a3c | File Edit Image Layer Type Select Filter 3D View Plugins Window Help / 100% / ill creen / pexels-anna-nekrashevich-6476077.jpg  / pexels-luca-demassis-83080741-9136297.jpg @ 13.9% (Layer 1, RGB/8) * / pexels-cottonbro-3662874.jpg  |
| #4 | 6.7–16.4s | data chart | Screen recording of Super Zoom settings and the magnifier being clicked. | static | white, orange | File / Edit Image Layer Type Select Filter 3D View Plugins Window Help /  Scroll All Windows / 100% / Ft Screen / ill Screen |
| #5 | 16.4–18.5s | data chart | Zooming into the upscaled document in Photoshop. | static frame, elements move inside it | white, orange | age Layer Type Select Filter 3D View Plugins Window Help /  AutoSelect: / 3D Mod / 874.jpg  / Untitled2  / Untitled-3 pexels-davdkuko-2743754.jpg pexels-jose-antonio-espinosa-3813500-17473725.jpg Untitled-4  |

Per-shot motion timeline (measured: positions in % of frame width / height, colours sampled once the element settles; read together with the key-frame strip)

<details class="ref"><summary>Motion #2 3.3–5.9s · 0 events</summary>

- No element motion measured (still picture or only slight changes)

</details>

<details class="ref"><summary>Motion #3 5.9–6.7s · 2 events</summary>

![#3 5.9–6.7s](shots/shot_003_strip.jpg)

- Ground #4f4f4f; other main colours #c9c7bb #2b2623 #eee6d3 #ecbe5b; drawn layer #302215 #e9e2cf #f0bf5c #594a3c
Element crops (numbers match the motion list below; L = the continuously moving layer mid-shot and at the end, S = elements that never move), full-size files in `shots/`:

![#3 5.9–6.7s](shots/shot_003_elements.jpg)

- S1. never moves: shape / text block · x 4%–84%, y 84%–100% · #e7dad6 · [crop](shots/shot_003_st_01.jpg)
- S2. never moves: shape / text block · x 89%–93%, y 89%–93% · #fdf2d4 · [crop](shots/shot_003_st_02.jpg)
- S3. never moves: shape / text block · x 93%–98%, y 99%–100% · #f9e8d1 · [crop](shots/shot_003_st_03.jpg)
- [crop L1](shots/shot_003_ly_01.jpg) [crop L2](shots/shot_003_ly_02.jpg) · Continuous layer: 7% of the frame moves through the whole shot (x 0%–100%, y 57%–100%), e.g. drifting gradients, particle flow, breathing glow
1. 6.07–6.13s · top (x 2%–98%, y 1%–4%) · changes, instant · #515151 · text “File Edit Image Layer Type Select Filter 3D View Plugins Window Help /  Scrll ll Windows / 100%” · [crop](shots/shot_003_el_01.jpg)
2. 6.27–6.33s · top (x 42%–51%, y 26%–32%) · appears, instant · #5a7788 · [crop](shots/shot_003_el_02.jpg)

</details>

<details class="ref"><summary>Motion #4 6.7–16.4s · 0 events</summary>

- No element motion measured (still picture or only slight changes)

</details>

<details class="ref"><summary>Motion #5 16.4–18.5s · 0 events</summary>

- No element motion measured (still picture or only slight changes)

</details>

### Local rebuild

- #1 still image + pan/zoom 3.3s; #6 still image + pan/zoom 0.5s; #7 still image + pan/zoom 3.6s; #8 static hold 0.5s: one image + the measured zoom / pan parameters, rendered straight from ffmpeg

### Edit

- Cut in the order and lengths of the shot list
- Approach: Hard 50/50 split, screen recording on top with cuts on each menu step, talking head continuous below
- Rhythm: 2.9s per shot; transitions cut×3, jump cut×4

## Appendix

### Shot by shot

Each shot has two parts: what is visible on screen, and how the tools infer it was made (with the basis); remake prompts last. Folded by default.

<details class="ref"><summary>#1 00:00.000–00:03.251 · still image + pan/zoom (photo) + code / editor overlays (text labels, static graphics); brings in real material (photo)</summary>

![shot_001](shots/shot_001.jpg)

**Visible on screen** (check against the frames)
- Picture: Zoom from a portrait into the eye, '5x Zoom' label; talking head below.
- Text track (text/middle): 5x Zoom
- Text track (text/middle): 5x Zoom
- Text track (title/top): dow Help / iko-2743754.jpg / pexels-jose-antonio-espinosa-3813500-174 / pexels-pixabay-62289.jpg
- [AI assistant review] Portrait photo zooms in to an eye close-up, '5x Zoom' text label added
- [AI assistant review] Bottom half: live talking head

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: still image + pan/zoom 100%, live action 0%, AI-generated video 0% (user)
- Still source: photo
- Material: the user's real material: photo
- Basis (tool measurements, not necessarily visible to the eye):
  - [User correction] Changed to still image + pan/zoom: Reviewed by eye: zoom into a photo
  - Photographic texture: noise σ=0.39, 206 colours, 3% flat blocks
  - Platform transcode (YouTube) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content
  - 100% of sampled frames show a frontal face on a fixed camera, voice on the audio track

- Remake: Still-image move: one image + the measured zoom / pan parameters, reproduced exactly with local ffmpeg; real material the user must supply: photo (whole frame)

</details>

<details class="ref"><summary>#2 00:03.251–00:05.932 · screen recording / screenshot; brings in real material (UI screenshot, screen recording)</summary>

![shot_002](shots/shot_002.jpg)

**Visible on screen** (check against the frames)
- Picture: Photoshop screen recording: Filter menu open over the portrait.
- Text on objects in the scene (not subtitles): Other
- Text track (text in the picture/middle): Render / Sharpen / Stylize / Video
- Text track (text in the picture/middle): Q
- Text track (text in the picture/top): File Edit Image Layer Type Select Filter /  AutoSelect: / Show Transform Controls / 3D Mc
- Text track (text in the picture/top): Filter Gallery... / Adaptive Wide Angle. / Alt+Shift+ Ctrl+A / Camera Raw Filter...
- [AI assistant review] Photoshop menu bar and Filter menu open

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: screen recording / screenshot 100%, live action 0%, AI-generated video 0% (user)
- Material: the user's real material: UI screenshot, screen recording
  - screen recording: a light UI panel holding 15 text items (15 of them small type)
  - screen recording: a light UI panel holding 11 text items (11 of them small type)
- Basis (tool measurements, not necessarily visible to the eye):
  - [User correction] Changed to screen recording / screenshot: Reviewed by eye: Photoshop screen recording
  - OCR reads 6 lines of small text: the frame holds a UI / document screenshot
  - Platform transcode (YouTube) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content
  - 100% of sampled frames show a frontal face on a fixed camera, voice on the audio track

- Remake: Screen recording / screenshot: rebuild from a real screen recording or web screenshot; real material the user must supply: UI screenshot (whole frame), screen recording (part of the frame x29% y1% w29% h13%), screen recording (part of the frame x29% y15% w29% h13%)

</details>

<details class="ref"><summary>#3 00:05.932–00:06.736 · screen recording / screenshot; brings in real material (UI screenshot)</summary>

![shot_003](shots/shot_003.jpg)

**Visible on screen** (check against the frames)
- Picture: Neural Filters panel loading.
- Text on objects in the scene (not subtitles):  New document, Cancel
- Text track (text in the picture/middle): PORTRAITS / Selected face / Skin Smoothing / Smart Portrait
- Text track (text in the picture/middle): Makeup Transfer / CREATIVE / Landscape Mi...
- Text track (text in the picture/middle): Style Transfer / Are you satisfied with the results? / COLOR /  Yes
- Text track (text in the picture/middle): Color Transfer / Beta / Colorize
- [AI assistant review] Neural Filters panel loading

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: screen recording / screenshot 100%, live action 0%, AI-generated video 0% (user)
- Material: the user's real material: UI screenshot; real or not, to confirm: embedded video clip
- Basis (tool measurements, not necessarily visible to the eye):
  - [User correction] Changed to screen recording / screenshot: Reviewed by eye: Photoshop screen recording
  - OCR reads 8 lines of small text: the frame holds a UI / document screenshot
  - Rendered texture: 36% flat colour blocks, 95% of pixels use only 176 colours, 59% axis-aligned edges
  - Platform transcode (YouTube) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content
  - 100% of sampled frames show a frontal face on a fixed camera, voice on the audio track

- Remake: Screen recording / screenshot: rebuild from a real screen recording or web screenshot; real material the user must supply: UI screenshot (whole frame)

</details>

<details class="ref"><summary>#4 00:06.736–00:16.389 · screen recording / screenshot; brings in real material (UI screenshot)</summary>

![shot_004](shots/shot_004.jpg)

**Visible on screen** (check against the frames)
- Picture: Screen recording of Super Zoom settings and the magnifier being clicked.
- Text on objects in the scene (not subtitles):  New document, Cancel,  Noise reduction, Sharpen
- Text track (text in the picture/middle): Selected face / Makeup Transfer / CREATIVE / Style Transfer
- Text track (text in the picture/middle): Landscape Mi... / Beta / Style Transfer / COLOR
- Text track (text in the picture/middle): larmonization / Landscape Mixer / Color Transfer / Beta
- Text track (text in the picture/middle): PHOTOGRAPHY / Super Zoom / Depth Blur / RESTORATION
- Motion beats within the shot: 9.52s, 11.16s
- [AI assistant review] Neural Filters list, Super Zoom selected, preview of the portrait then the fabric close-up

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: screen recording / screenshot 100%, live action 0%, AI-generated video 0% (user)
- Material: the user's real material: UI screenshot
- Basis (tool measurements, not necessarily visible to the eye):
  - [User correction] Changed to screen recording / screenshot: Reviewed by eye: Photoshop screen recording
  - OCR reads 8 lines of small text: the frame holds a UI / document screenshot
  - Platform transcode (YouTube) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content
  - 100% of sampled frames show a frontal face on a fixed camera, voice on the audio track

- Remake: Screen recording / screenshot: rebuild from a real screen recording or web screenshot; real material the user must supply: UI screenshot (whole frame)

</details>

<details class="ref"><summary>#5 00:16.389–00:18.467 · screen recording / screenshot; brings in real material (UI screenshot)</summary>

![shot_005](shots/shot_005.jpg)

**Visible on screen** (check against the frames)
- Picture: Zooming into the upscaled document in Photoshop.
- Text track (text in the picture/top): age Layer Type Select Filter 3D View Plu /  AutoSelect: /  Show Transform Controls / 3D Mod
- [AI assistant review] Canvas zooms into the new document

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: screen recording / screenshot 100%, live action 0%, AI-generated video 0% (user)
- Material: the user's real material: UI screenshot
- Basis (tool measurements, not necessarily visible to the eye):
  - [User correction] Changed to screen recording / screenshot: Reviewed by eye: Photoshop screen recording
  - A face covers 6% of the frame and appears in 100% of sampled frames: a close-up of a person, flat colour blocks mostly come from walls / clothing, rendered-texture cues down-weighted
  - Photographic texture: noise σ=0.40, 211 colours, 20% flat blocks
  - Platform transcode (YouTube) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: Screen recording / screenshot: rebuild from a real screen recording or web screenshot; real material the user must supply: UI screenshot (whole frame)

</details>

<details class="ref"><summary>#6 00:18.467–00:18.936 · still image + pan/zoom (photo) + code / editor overlays (title, static graphics); brings in real material (photo)</summary>

![shot_006](shots/shot_006.jpg)

**Visible on screen** (check against the frames)
- Picture: Upscaled face close-up.
- Text track (title/top): dow Help / 3D Mode / iko-2743754.jpg / pexels-jose-antonio-espinosa3813500-1747
- [AI assistant review] Full-bleed face close-up, no UI

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: still image + pan/zoom 100%, live action 0%, AI-generated video 0% (user)
- Still source: photo
- Material: the user's real material: photo
- Basis (tool measurements, not necessarily visible to the eye):
  - [User correction] Changed to still image + pan/zoom: Reviewed by eye: zoom into a photo
  - Photographic texture: noise σ=0.42, 238 colours, 3% flat blocks
  - Platform transcode (YouTube) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content
  - 100% of sampled frames show a frontal face on a fixed camera, voice on the audio track

- Remake: Still-image move: one image + the measured zoom / pan parameters, reproduced exactly with local ffmpeg; real material the user must supply: photo (whole frame)

</details>

<details class="ref"><summary>#7 00:18.936–00:22.522 · still image + pan/zoom (photo) + code / editor overlays (subtitles, title, static graphics); brings in real material (photo)</summary>

![shot_007](shots/shot_007.jpg)

**Visible on screen** (check against the frames)
- Picture: Slow zoom into the eye while he says 'this is insane, follow for more Photoshop tips'.
- Text track (subtitle/middle): Ps / UPSCALE
- Text track (title/top): dow Help / 3D Moc / rko-2743754.jpg  / pexels-jose-antonio-espinosa-38135001747
- [AI assistant review] Slow push into the eye, no UI

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: still image + pan/zoom 100%, live action 0%, AI-generated video 0% (user)
- Still source: photo
- Material: the user's real material: photo
- Basis (tool measurements, not necessarily visible to the eye):
  - [User correction] Changed to still image + pan/zoom: Reviewed by eye: zoom into a photo
  - Photographic texture: noise σ=0.39, 207 colours, 3% flat blocks
  - Platform transcode (YouTube) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content
  - 100% of sampled frames show a frontal face on a fixed camera, voice on the audio track

- Remake: Still-image move: one image + the measured zoom / pan parameters, reproduced exactly with local ffmpeg; real material the user must supply: photo (whole frame)

</details>

<details class="ref"><summary>#8 00:22.522–00:22.991 · static hold (designed / rendered graphic) + code / editor overlays (subtitles, styled text)</summary>

![shot_008](shots/shot_008.jpg)

**Visible on screen** (check against the frames)
- Picture: Thumbnail/cover card held for the last 0.5 s.
- Text track (subtitle/middle): Ps / UPSCALE
- [AI assistant review] Full-frame before/after portrait split by a white line, Ps icon, yellow 'UPSCALE' title with black outline

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: static hold 100%, live action 0%, AI-generated video 0% (user)
- Still source: graphic
- Material: rendered by the creator
- Basis (tool measurements, not necessarily visible to the eye):
  - [User correction] Changed to static hold: Reviewed by eye: cover card
  - Picture is almost entirely still: 100% of adjacent frames are pixel-identical, first-to-last frame difference 0.00
  - Photographic texture: noise σ=0.48, 126 colours, 3% flat blocks
  - Platform transcode (YouTube) has compressed the sensor noise away: noise cues no longer apply, live action vs AI rests on frame rate and picture content

- Remake: Static frame: one held image is enough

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
