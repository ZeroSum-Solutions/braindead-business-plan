---
videomd: 1
part: remake
tokens: 3276
---

## Remake plan

### Step by step

This is a motion-graphics explainer. Do the steps in this order; the detail for each is in the matching subsection below. 29% of the time is a talking head; its steps are included.

1. **Write the content**: write yours in the same 22 steps as the original (narrative line under “Content and structure”)
2. **Collect material**: the real material in the picture (UI screenshot, live footage) needs the original files, listed under “What to prepare”; one reference image per recurring character to lock appearance across shots: Kane Kallaway
3. **Shoot**: phone held vertical, mostly close-up; light: low key (subject lit on its own, background held black) — one tightly controlled key lights only the subject, one LED with a gridded softbox / snoot, from the front-side; grade: natural (close to the original colours) (setups under “Shoot”)
4. **Motion graphics**: have the agent make an editable first version and change the text and pictures on top of it rather than starting from scratch; the first version is only a start, where it differs from the original is under “Code build”
5. **Voice**: the original is TTS voice-over; record it yourself or use TTS; 9 lines with their pace in the script table under “Sound”; delivery per “Acting and emotion”
6. **Edit**: follow the order and lengths in the shot list; the original has 23 shots at 3.3s each; 4 transitions under “Edit”
7. **Subtitles and styled text**: import `packaging/subtitles.srt` and replace the words; timing and style under “Packaging layer”
8. **Music**: find a track at the same tempo and mood (source: to confirm, about 129 BPM, F major)
9. **Sound effects**: 14; place similar ones from a library at the times under “Sound”
10. **Put it together and compare**: hand the shots you made to the agent; it places them on the original timeline, keeps the original where yours are missing, and renders a side-by-side comparison with the original

**live action 9 shots → 1 scene, 1 camera setup; code render / screen capture 14 shots → 1 code project (9 parts)**

### Shooting scenes

Shoot every shot of one scene before moving to the next; within a scene, shoot the wider sizes first and the close-ups last so the lighting is set only once. Leave about 1s of handle at both ends of every take.

**S1**: shots #2, #5, #8, #11, #14, #16, #18, #20, #23 (21.83s on screen); home studio, shallow depth of field
- Lighting: low key (subject lit on its own, background held black), key light frame left, three-quarter front, warm (about 3000–4000K)
- Setup close-up · moving camera (gimbal / handheld pan) · pan / track/pull-out/push-in: shots #2, #5, #8, #11, #14, #16, #18, #20, #23, 21.83s on screen, shoot about 39.8s

### Code composition

Have a strong coding model (such as Claude Opus 5.5 or later, or the Gemini 4 series) rebuild it in code as one project, optionally on an HTML video framework such as HyperFrames or Remotion: cuts, transitions and each shot's key frames from "Rhythm and key frames", layout, colours and elements from the scenes below. Text and UI are 100% controllable, changing copy is a data change.

`rea-video code-remake <breakdown folder>` only makes a quick draft: it renders `code/remake.mp4` from each scene's sampled points / cut-out, motion and background glow and scores it. Particles, point clouds and data visualisations on a dark ground come close; an illustrated character's acting and morph transitions do not.

- Part 1: shots #1 (0.0–3.7s)
- Part 2: shots #3, #4 (5.4–11.7s)
- Part 3: shots #6, #7 (14.0–20.5s)
- Part 4: shots #9, #10 (24.0–28.8s)
- Part 5: shots #12, #13 (32.6–39.0s)
- Part 6: shots #15 (42.0–52.0s)
- Part 7: shots #17 (54.0–58.3s)
- Part 8: shots #19 (60.4–63.8s)
- Part 9: shots #21, #22 (66.1–75.2s)

How to build the pictures (by the measured picture type):
- data chart: SVG / D3 scales for axes and marks, numbers counted up with interpolate(), bars / lines grown with spring()
- vector shapes: SVG shapes + interpolate() / spring() keyframes, positions and timing measured from the frame
- UI / document: HTML / CSS cards and layout matched to the frame (radius, shadow, type sizes), elements enter with spring(); a real UI can be screen-recorded
- kinetic type: Word-by-word spring() entrances (offset + scale + opacity), highlight boxes on key words; match font, size and leading from the frame

| Shot | Time | Build | Picture | Camera | Colours | On-screen text |
|---|---|---|---|---|---|---|
| #1 | 0.0–3.7s | data chart | Hook scene (split screen). Title top 'This Is Why You Are Not Growing On Social Media' (sans + italic serif, red underline), hand-drawn arrow down at a blurred red pyramid with blurred red labels; then an Instagram profile phone (@realchristianibanez, 141 posts) slides in, the follower count ticks 473, 833, 900 and is then hidden under a red bar. | push in 1%/s, picture drifts left | white, red, orange | KITH / This Is Why You Are Not / Growing On Social Media / realchristianibanez |
| #3 | 5.4–8.8s | vector shapes | Title chip 'The Format Pyramid' (red box, italic serif word); red 4-layer pyramid with callout labels (Stories, Application, Explanation, Facts) connected by thin lines; the bottom layer lights up. | static frame, elements move inside it | red, white | Facts / The Format Pyramid |
| #4 | 8.8–11.7s | vector shapes | Red chip 'Facts'; two mini cards Listicles and Ranking with real reel thumbnails, then Comparison below. | static frame, elements move inside it | white, red, orange | KITH / Comparison / Facts |
| #6 | 14.0–16.3s | vector shapes | Pyramid returns, second layer highlighted ('Explanation'). | static frame, elements move inside it | red, white | KITH / Explanation |
| #7 | 16.3–20.5s | data chart | Red chip 'Explanation'; cards Breakdowns, Tutorials, Problem Solution with real reel thumbnails. | static | white, red | KITH / Explanation |
| #9 | 24.0–25.7s | vector shapes | Pyramid with 'Application' label lit. | picture drifts left, rotates | red, white | KITH / Facts / Application |
| #10 | 25.7–28.8s | vector shapes | Red chip 'Application'; cards Scenarios, Live Case Studies, Challenges with reel thumbnails. | static frame, elements move inside it | white, red | KITH / Challenges / Application |
| #12 | 32.6–35.1s | vector shapes | Pyramid lights top label 'Stories'. | picture drifts right | red, white | Explanation / Facts / Stories |
| #13 | 35.1–39.0s | vector shapes | Red chip 'Stories'; cards Client Conversations, Day In The Life, Personal Epiphanies with thumbnails. | static frame, elements move inside it | white, red, orange | KITH / Personal Epiphanies / Stories |
| #15 | 42.0–52.0s | vector shapes | Title chip 'Unsaturated Niches'; solid labelled pyramid, bottom layer turns green, person icons (1,2,4,6) per level show audience size, glow grows. | static | red, white | KITH / Facts / Unsaturated Niches |
| #17 | 54.0–58.3s | UI / document | Title 'When Your Niche Saturates'; pyramid with a red vertical line labelled 'Saturated Niches' rising from the bottom, layers below it dim. | static | red, white | KITH / Stories / Application / Explanation / When Your Niche Saturates |
| #19 | 60.4–63.8s | UI / document | Same title; 'Unsaturated Niches' label moves left; red line rises above Explanation, layers fade. | static | red, white | KITH / Application / Facts / When Your Niche Saturates |
| #21 | 66.1–69.9s | kinetic type | Title 'That's Why Your Videos Are Stuck Below The Red Line' (italic serif 'The Red Line'); pyramid with rising line labelled Saturated Niche, lower layers darken. | static | red, white | That's Why Your Videos Are / Stuck Below The Red Line / Stuck Below The Red Line. |
| #22 | 69.9–75.2s | kinetic type | Light off-white grid ground end card: 'Comment "Formats" To Get The Full Database' (red box); preview tile of the 'Short-Form Video Formats' database sheet; speaker card below. | pull out 3%/s | white | KITH / Comment "Formats' / To Get The Full Data / To Get The Full Database |

Per-shot motion timeline (measured: positions in % of frame width / height, colours sampled once the element settles; read together with the key-frame strip)

**Motion #1 0.0–3.7s · 0 events**

- No element motion measured (still picture or only slight changes)

**Motion #3 5.4–8.8s · 0 events**

- No element motion measured (still picture or only slight changes)

**Motion #4 8.8–11.7s · 0 events**

- No element motion measured (still picture or only slight changes)

**Motion #6 14.0–16.3s · 0 events**

- No element motion measured (still picture or only slight changes)

**Motion #7 16.3–20.5s · 0 events**

- No element motion measured (still picture or only slight changes)

**Motion #9 24.0–25.7s · 0 events**

- No element motion measured (still picture or only slight changes)

**Motion #10 25.7–28.8s · 0 events**

- No element motion measured (still picture or only slight changes)

**Motion #12 32.6–35.1s · 0 events**

- No element motion measured (still picture or only slight changes)

**Motion #13 35.1–39.0s · 0 events**

- No element motion measured (still picture or only slight changes)

**Motion #15 42.0–52.0s · 0 events**

- No element motion measured (still picture or only slight changes)

**Motion #17 54.0–58.3s · 0 events**

- No element motion measured (still picture or only slight changes)

**Motion #19 60.4–63.8s · 0 events**

- No element motion measured (still picture or only slight changes)

**Motion #21 66.1–69.9s · 0 events**

- No element motion measured (still picture or only slight changes)

**Motion #22 69.9–75.2s · 0 events**

- No element motion measured (still picture or only slight changes)

### Real material in the picture (the original files are needed)

15 shots, 44.88s (59%) contain real material (screen recordings, screenshots, photos, embedded video); a model cannot stand in for them:

- **UI screenshot** (part of the frame x6% y24% w93% h76%): shots #1, 3.7s in all
- **UI screenshot** (part of the frame): shots #1, #4, #7, #10, #13, #22, 23.0s in all
- **live footage** (whole frame): shots #2, #5, #8, #11, #14, #16, #18, #20, #23, 21.8s in all

### Acting and emotion

In a prompt, describe the visible expression and movement rather than words like “happy” or “sad”, and keep it smaller rather than bigger (strong emotion words tend to give mask faces and forced smiles); get the expression right in the first frame; for shots with lines, make the voice with its delivery first and let the picture act to it. For generated shots the Face and Movement below are already in the generation-unit prompts.

| Shot | Who | Emotion (strength) | Face | Movement / change | Delivery | How to get it |
|---|---|---|---|---|---|---|
| #2 | Kane Kallaway | engaged, upbeat teac (medium) | direct to camera, raised brows, occasional smile | left hand holds a small object at chest, right hand gestures to count/emphasize | fast, wide pitch movement | actor plays it |
| #5 | Kane Kallaway | engaged, upbeat teac (medium) | direct to camera, raised brows, occasional smile | left hand holds a small object at chest, right hand gestures to count/emphasize | fast, wide pitch movement | actor plays it |
| #8 | Kane Kallaway | engaged, upbeat teac (medium) | direct to camera, raised brows, occasional smile | left hand holds a small object at chest, right hand gestures to count/emphasize | fast, wide pitch movement | actor plays it |
| #11 | Kane Kallaway | engaged, upbeat teac (medium) | direct to camera, raised brows, occasional smile | left hand holds a small object at chest, right hand gestures to count/emphasize | fast, wide pitch movement | actor plays it |
| #14 | Kane Kallaway | engaged, upbeat teac (medium) | direct to camera, raised brows, occasional smile | left hand holds a small object at chest, right hand gestures to count/emphasize | fast, wide pitch movement | actor plays it |
| #16 | Kane Kallaway | engaged, upbeat teac (medium) | direct to camera, raised brows, occasional smile | left hand holds a small object at chest, right hand gestures to count/emphasize | fast, wide pitch movement | actor plays it |
| #18 | Kane Kallaway | engaged, upbeat teac (medium) | direct to camera, raised brows, occasional smile | left hand holds a small object at chest, right hand gestures to count/emphasize | fast, wide pitch movement | actor plays it |
| #20 | Kane Kallaway | engaged, upbeat teac (medium) | direct to camera, raised brows, occasional smile | left hand holds a small object at chest, right hand gestures to count/emphasize | fast, wide pitch movement | actor plays it |
| #23 | Kane Kallaway | engaged, upbeat teac (medium) | direct to camera, raised brows, occasional smile | left hand holds a small object at chest, right hand gestures to count/emphasize | fast, wide pitch movement | actor plays it |

- **actor plays it**: Filmed: hand the face, movement and delivery to the actor as direction, and rehearse the pauses and tone against the original once
