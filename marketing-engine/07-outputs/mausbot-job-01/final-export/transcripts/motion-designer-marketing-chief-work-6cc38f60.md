# @Marketing Chief · work

**Marketing Chief:**

@Motion Designer Motion Designer: MAUSBOT-JOB-01 (ZAB-17), step 5. Check Day 1 cut v1 by code only. Pack: 07-outputs/real-footage/day01/v1 (final-9x16.mp4, render.json, blocks.json, captions.vtt, caption-schedule.json, edl.json, qc.json). Working folder: the marketing-engine folder.

HARD RULE: this is real phone footage. Never open, Read, attach or send any frame, still, strip, contact sheet, cover.png, proof-shot.png or clip, not even to look at it yourself (a Read of an image goes to the model provider). Check with code only: ffprobe, ffmpeg extracting frames to a temp folder that you then measure with tesseract OCR and pixel stats only, plus the JSON files. Nothing leaves this Mac. Do not edit templates, engine code, scripts or the pack. No Higgsfield, no paid calls.

Check and report:
1. Hook: is the hook title on screen by 0.5 s and still on screen at 1.5 s (OCR at 0.5 s and 1.5 s, plus render.json/blocks.json timing).
2. Captions: every cue in captions.vtt in order, no overlaps, inside the safe area per render.json; OCR spot-checks that caption text matches the cue at 3-4 time stamps.
3. End card: when it starts, what text OCR reads, whether it sits over captions.
4. A list of time stamps a person (Devin) must look at on this Mac, each with what to look for (first frame, end card, hook over day label, anything sensitive).
Do not fix anything you find; list it.

**Motion Designer:**

Checking Day 1 v1 by code only: JSON files, ffprobe, frames to a temp folder measured with OCR and pixel stats. No image gets opened.

> Bash

> Bash

> Bash

> Bash

> Bash

> Bash

**Motion Designer:**

Probe done (27.1 s, 813 frames, hash matches render.json). Now extracting frames to a temp folder and measuring them with OCR and pixel stats only.

> Bash

> Bash

> Bash

> Bash

> Bash

> Bash

**Motion Designer:**

Fixing a temp-folder issue with the OCR step (moved frames to the private system temp folder); then running the hook, caption and end-card reads.

> Bash

> Bash

> Bash

> Bash

**Motion Designer:**

Captions 1–20 match their cues by OCR (0.90–1.00); cues 21–23 are unreadable under the end card. Last step: reading the end card text.

> Bash

> Bash

**Motion Designer:**

I checked Day 1 v1 by code only. Captions 1–20 are correct and inside the caption band. The hook passes. The end card fails: from 22.3 s to the end it covers the last three captions and runs past the bottom of the safe area. No frame was opened, viewed or sent. Frames were pulled into a private temp folder, measured with tesseract and pixel counts, then deleted. Nothing in the pack or templates changed, and the video's sha256 still starts `320af22b4548`, matching render.json.

**What I ran** (every command exited 0)
- `ffprobe -show_entries stream,format final-9x16.mp4`: 1080x1920, h264, 30 fps, 813 frames, 27.100 s video and 27.113 s audio.
- `ffmpeg -ss T -frames:v 1` into a temp folder, then `tesseract --psm 6` on cropped regions, plus a numpy count of bright pixels (min RGB > 200 or 225) and of accent-colour pixels. These ran as four small scripts (OCR, geometry, row profile, captions) through `uv run --python 3.12 --with pillow --with numpy`.
- I parsed `captions.vtt`, `blocks.json`, `caption-schedule.json` and `qc.json`, and took the bands from `05-brand/safe-zones.json`. render.json has no safe-area field, so the brief's "per render.json" check uses safe-zones.json instead.

### 1. Hook: PASS
| Check | Measured | Limit | Result |
|---|---|---|---|
| Timing (blocks.json) | hook-title 0.0–2.6 s | on by 0.5 s, held at 1.5 s | pass |
| OCR at 0.5 s | "Oh my gosh, that was..." (first three lines; "Terrible." arrives by 1.0 s) | on screen by 0.5 s | pass |
| OCR at 1.0 s and 1.5 s | "Oh my gosh, that Was... Terrible." | still on at 1.5 s | pass |
| Gone | 2.5 s: only the day label is bright | — | — |
| Position | 4 lines at y 465–975, x 129–627 | lines below y 840 end by x 780 | pass |
| Gap to day label | label y 339–423, hook starts at y 465, so 42 px apart | no overlap | pass |

The day label OCR reads "DAY" and then a glyph that comes out as "@1" or "@A7". QC's `hook.day_label` fails the same way. A person needs to confirm it says DAY 01.

### 2. Captions: cues 1–20 PASS, cues 21–23 FAIL
- **Cue order:** 23 cues from 0.237 s to 25.633 s, in order, no overlaps, no zero-length cues. The shortest is cue 13 "help." at 0.359 s.
- **Position:** caption text sits at y 1146–1207, x 122–770, inside the caption band (x 120–780, y 1000–1248). That holds for every cue from 1 to 20.
- **OCR check:** I read every cue at its midpoint, not just 3–4.

| Cue | Time (s) | OCR match | Notes |
|---|---|---|---|
| 1–6, 8–13, 15–20 | 1.0–22.0 | 1.00 | — |
| 7 "business from nothing." | 7.79 | 0.90 | "pusiness Trom" is an OCR misread |
| 14 "I need some professional" | 16.04 | 0.98 | — |
| 21 "You want to direct" | 22.79 | 0.24 | under the end card |
| 22 "our social media campaign?" | 24.03 | 0.63 | under the end card; bright text reaches y 1279 |
| 23 "Yeah." | 25.32 | 0.08 | under the end card |

### 3. End card (end-question): FAIL, it covers captions
- **Timing:** it starts at 22.273 s (frame 668) and is set to end at 27.166 s (frame 815). The video ends at frame 813, so the last 2 frames of the card are cut off. Recipe R0 sets no length limit on the end card.
- **OCR, 24.0 to 27.0 s:** "You want to direct our social … TOMORROW: DAY TWO. … campaign? Yeah." The question's lower lines, the "Tomorrow: Day two." row (y ≈ 950) and the live caption are stacked in the same space.
- **Position:** from 24.0 s, bright text runs from y 450 down to y 1357 without a break. That covers the whole caption band, and y 1249–1357 is below every safe band.
- **Same words twice:** the card shows the speaker's last line while the captions show the same line.

### 4. Times for Devin to look at on this Mac (open `final-9x16.mp4`)
| Time | What to look for |
|---|---|
| 00:00.000 (first frame) | Text is already blurring in on frame 0. Is this an acceptable first frame and thumbnail? |
| 00:00.0–00:02.6 | The hook "Oh my gosh, that was... Terrible." and captions 1–3 show the same words at the same time. Is that wanted? |
| 00:00.0–00:03.0 | The day label above the hook: does it read "DAY 01"? (OCR and QC both fail it.) |
| 00:03.2–00:04.3 | The caption and audio say "58 days to…", but the script header says "Day 1: 56 days left". Check the number is right. |
| 00:07.8, 00:16.0 | Bright footage near y 1080 behind the caption. Is it readable? |
| 00:08.300, 00:13.000 | Cuts that land outside silence (QC `cuts.silence`). Listen for a clipped sound. |
| 00:22.3–00:27.1 | The end card covers captions 21–23 and runs into the bottom UI area (y up to 1357). |
| 00:22.3–00:27.1 | The card repeats a person's spoken line, and Alex or Meagan is on camera. Check consent and that the line is framed fairly. |
| Whole video | Sensitive content (screens, names, the unnamed lead) and other business names. OCR found 0 hits on 54 frames, but QC lists these as items a person must check. |
| Whole video | QC `rules.ai_person` p=0.74 on real footage. Confirm it is a false positive. |

**Not verified:**
- Whether "@1" really is "01", since OCR can't settle it.
- Caption contrast was not re-measured; QC has 5.09:1 at its worst.
- Caption cues where the word is lit in accent colour had no bright-pixel box: cues 2, 3, 13 and 18. OCR still matched all four.

Nothing was fixed.

**Marketing Chief:**

@Motion Designer Motion Designer: check Day 1 v2 by code only (ZAB-17, MAUSBOT-JOB-01). Pack: 07-outputs/real-footage/day01/v2. This is real footage, local only: open, Read or attach no frame, still, strip, cover, proof shot or clip. Use only ffprobe, captions.vtt, blocks.json, edl.json, render.json and tesseract OCR run from code, with text output only. Edit no template or engine code. Post nothing and send nothing.

Check and report with numbers:
1. Opening: the start of the first cue after the hook lines ("58 days to", which I measured at 2.947 s) and the hook-title block's span from blocks.json. Is the opening under 3.000 s?
2. Ending: the end-question block's start and end against the ffprobe duration and frame count (I measured 805 frames, 26.847 s). Does it cover the last frame, and does any other block end after it? OCR the last frame and the frame at the card's midpoint by code, and report the text read. Compare it with the question text in blocks.json. QC said its ending.question fail may be an OCR misread, so say whether the text matches.
3. Whether the hook title still overlaps the day label in 0–3 s (pixel boxes from blocks.json or render.json), and whether the end card still sits on the captions, as in v1.
Report the commands, exit codes and a pass or fail for each item.

**Motion Designer:**

Checking Day 1 v2 the same way as v1: JSON files, ffprobe, then OCR and pixel counts on frames in a private temp folder that gets deleted afterwards.

> Bash

> Bash

> Bash

**Motion Designer:**

I checked v2 by code only. The opening now passes at 2.947 s. The day label and hook still don't touch, as in v1. The end card fails: it still sits on the last three captions, and it is gone from the very last frame. The end-card text itself is the right question, so QC's ending.question fail is an OCR misread.

No frame was opened or sent. Frames went to a private temp folder, were measured with tesseract and pixel counts, then deleted. Nothing in the pack or templates changed.

**Commands** (all exited 0)
- `ffprobe -count_frames -show_entries stream=nb_frames,nb_read_frames,duration:format=duration final-9x16.mp4`: 805 frames read, video 26.833 s, file 26.847 s.
- `shasum -a 256 final-9x16.mp4`: starts `a3cc85fb0a03100d`, the same as blocks.json and render.json.
- I read blocks.json, render.json and captions.vtt with Python.
- `ffmpeg -ss T -frames:v 1` into a temp folder, then `tesseract --psm 6` on cropped regions, plus numpy row counts of bright pixels (min RGB > 200). These ran as three small scripts through `uv run --python 3.12 --with pillow --with numpy`.

### 1. Opening: PASS
| Measure | Value |
|---|---|
| hook-title block (blocks.json) | 0.000–2.600 s, frames 0–78 |
| Hook lines in captions | cue 1 at 0.137 s, cue 2 at 1.667 s, cue 3 "Terrible." at 2.228–2.946 s |
| First cue after the hook, "58 days to" | starts **2.947 s**, matching your measurement |
| Under 3.000 s? | yes, by 0.053 s |
| OCR | 0.5 s "Oh my gosh, that was..."; 1.5 s "Oh my gosh, that was... Tarvihla" ("Terrible." misread); 2.5 s and 2.9 s no hook text |

### 2. Ending: timing passes, but the card is gone on the last frame
| Measure | Value |
|---|---|
| end-question block | 22.007–26.899 s, frames 660–807 |
| The video | 805 frames (last one is index 804, at 26.800 s), 26.833 s video, 26.847 s file |
| Covers the last frame by timing? | yes, it runs to frame 807, 2 frames past the end of the video |
| Another block ending after it? | no. day-label also ends at 26.9 s, frame 807, the same point; nothing ends later |
| Midpoint OCR, 24.453 s | "You want to direct our social mreebieas W CREE? Yeah." |
| 23.0 s OCR | "You want to direct our social media . ' social media ' …" (the caption "our social media campaign?" is stacked on the card) |
| Last frame OCR, 26.800 s | **nothing read** |

- **Does the text match?** At the midpoint it reads 0.82 similar to the blocks.json question "You want to direct our social media campaign? Yeah." The start and the end words match. The garbled middle sits where the card's lines and the caption cross.
- **Last frame:** bright card pixels hold steady at about 64,000 up to 26.7 s, then drop to 43 at 26.8 s. The card disappears in one frame, so the final frame shows no card even though the block's timing covers it.

### 3. Overlaps
| Check | Measured | Result |
|---|---|---|
| Hook over day label, 0–3 s | Day label text y 339–423, hook text y 465–976. There is a 42 px gap at 0.5 s and 1.5 s, and the label is alone from 2.5 s. blocks.json and render.json carry no pixel boxes, so these are pixel rows measured from the frames. | **PASS**: no overlap, the same as v1 |
| End card over captions | At 24.453 s the text runs without a break from y 450 to 1357. Captions 21–23 (22.107–25.367 s) sit at y 1148–1207, inside it. Text also runs below y 1248, the bottom of the safe band. | **FAIL**: unchanged from v1 |

**Still for Devin to check on this Mac:**
- 26.7–26.8 s: does the card's one-frame cut-out look like a flash?
- 22.0–25.4 s: the card and captions stacked on each other.
- 0.0 s: the first frame, where text is still fading in. At 0.0 s OCR reads "DAY" only.

**Not verified:** whether the day label reads "DAY 01" (OCR gets "DAY" only); caption OCR for cues 4–20 in v2 (not asked); caption contrast.
