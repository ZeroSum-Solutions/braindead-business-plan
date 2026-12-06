# Noel Deyzel - "Why does it have to be this way" (YouTube Short, fitness meme edit)

Study only. Local and private. Techniques are reusable; the content, footage and captions are not.
Rights line: input = third-party YouTube Short, source = youtube.com via yt-dlp, licence = none (study copy, never republished). Key frames are small stills kept on the local machine only (git-ignored, never committed). The full video is in `../media/` (git-ignored).

## Source and real metadata (yt-dlp `info.json`, fetched 2026-11-19)
| Field | Value |
|---|---|
| URL | https://www.youtube.com/watch?v=fdVjg6QPNt4 |
| Title | Why does it have to be this way (crying and broken-heart emoji) #bodybuilding #gym |
| Creator | Noel Deyzel (7,790,000 subscribers at fetch) |
| Uploaded | 2026-05-28 |
| Duration | 13.4 s (13.38 s video, 13.44 s audio) |
| Views / likes / comments | 13,181,238 / 282,145 / 2,500 (the brief said 13,181,099 views) |
| Like rate | 2.14 % of views (282,145 / 13,181,238) |
| Creator median views | 1,500,000 from the brief, not re-checked here (about 8.8x) |
| Best file | 608x1080 (true 9:16 vertical), AV1, 30 fps, AAC audio |
| Tags | gym humor, gym meme, bodybuilding, workout, fitness journey |

Transcript: none. YouTube captions returned HTTP 429 in yt-dlp, and the watch script (`--detail transcript --no-whisper`) found none. Whisper was not used (rule). The video has no speech we could read; the two burned-in captions are the whole script and were read from frames.

Tools: yt-dlp, ffmpeg scene scores per frame (`scene_score` metadata, because the plain `select='gt(scene,0.3)',showinfo` pipe printed nothing on this AV1 file), 30 fps frame strips around each transition, `silencedetect`, `volumedetect`, per-0.5 s loudness, contact sheets, frames read by eye.

## Verdict in one line
A "me versus reality" meme built from nine short clips, two static burned-in captions, and one idea per caption. The edit is simple. What carries it is the caption doing the setup while the picture pays it off (or contradicts it), and two different transitions (white flash, crossfade) that mark the two beats. About 9x the creator's median on a format this cheap to copy.

## Hook, 0-3 s
- Words (caption 1, on screen from frame 0, full phrase at once): "Me (6 foot 2) eating clean, gym 6 days a week, prioritising recovery:"
- Visual: first frame is a grimacing, mid-effort face in a gym (hat, grey tee, head down, teeth showing). No intro, no logo, no fade-in. At 0.93 s hard cut to a meal-prep close-up (rice, chicken, broccoli) that whip-pans to a selfie thumbs-up at about 2.5 s. At 3.0 s hard cut to a cable pulldown, partly out of frame.
- Why it holds: the caption is a complete setup with a stake (effort claim) and ends in a colon, so the viewer waits for the payoff. Three clips in 3 s, each a different location and a different proof of "discipline".

## Structure, beat by beat (timestamps from scene scores and 30 fps strips)
| Time | Shot | Transition in | Caption |
|---|---|---|---|
| 0.00-0.93 | Gym grimace, seated, handheld | none (frame 0) | Caption 1 (3 lines) |
| 0.93-3.00 | Meal-prep boxes close-up, whip-pan to selfie thumbs-up at about 2.5 s | hard cut | Caption 1 |
| 3.00-4.00 | Cable pulldown, subject cropped by frame edge | hard cut | Caption 1 |
| 4.00-5.93 | Locked-off full-body physique pose against a white door | hard cut | Caption 1 |
| 5.93-7.80 | "Result" shot: subject stands deadpan in a black tee and light trousers, looking at camera, plant and dog in frame | dip to white (about 5 frames out, one pure-white frame, about 2 frames in) | Caption 1 stays on the white frame, then is removed. This beat has no caption |
| 7.80-9.14 | Empty gym, cable station, camera tilting | crossfade (about 4 frames) from the previous shot | Caption 2 appears at about 7.85 s |
| 9.14-10.11 | Wide gym mirror shot: a distant figure in the mirror, dumbbell rack in front | hard cut | Caption 2 |
| 10.11-11.34 | Close, low-angle muscular upper body, arms crossed, neon wall art behind | hard cut | Caption 2 |
| 11.34-13.38 | Even closer, same pose, steel roof trusses behind, head tilted back | hard cut | Caption 2 to the end |

Caption 2 (2 lines, from about 7.85 s to the end): "My 5 foot friend just thinking about the gym:"

Reading of the idea: caption 1 sets up a self-image of discipline, the picture shows the effort and the result, then caption 2 flips the comparison to a second person and lets a very different physique answer it. The visual contradiction carries the joke; no line of text states it.

## Shot count and rhythm
- Hard cuts counted: 0.93, 3.00, 4.00, 5.93, 7.80, 9.14, 10.11, 11.34 = 8 transitions, 9 shots (5.93 is a dip to white and 7.80 is a crossfade, so 6 are plain hard cuts).
- Shot lengths (s): 0.93, 2.07, 1.00, 1.93, 1.87, 1.34, 0.97, 1.23, 2.04. Sum 13.38. Average 1.49 s, median 1.34 s, range 0.93-2.07 s.
- Shape: not a steady beat. Short-long-short, then two 1.9 s holds around the flash, then three fast shots (1.34, 0.97, 1.23) into the end. The last shot is held 2.0 s, long enough to loop cleanly.
- Within-shot motion adds extra "cuts" without a cut: the whip-pan from meals to selfie at 2.4-2.7 s (scene scores 0.07-0.10 in that window) and the camera tilt at 8.9-9.1 s.
- Scene-detect note: threshold 0.3 finds 5 of the 8 transitions (0.93, 3.0, 4.0, 10.11, 11.34); 0.15 adds 5.91; the crossfade at 7.77 scores only 0.12 and the cut at 9.14 only 0.07, because the footage on both sides looks alike. Use 0.05 plus a look at the frames for this style.

## Caption style
- Font: clean humanist sans in a semibold weight, the default look of the TikTok/Reels caption tool. White fill with a soft dark drop shadow (no hard outline, no box, no colour).
- Case: sentence case. Colon at the end of both captions. No all caps.
- Position: horizontally centred, vertically a little below the middle (about 54 % down the 9:16 frame), the same spot for both captions, in the safe zone clear of the lower UI.
- Size: about 5.5 % of frame height; the text block covers about 78 % of the width. Caption 1 wraps to 3 lines, caption 2 to 2 lines.
- Timing: the whole phrase appears at once (no word-by-word, no pop-in). Caption 1 stays 5.9 s and caption 2 about 5.5 s, so each outlasts the clips under it and is read in full by every viewer.
- Emphasis: none inside the text. Emphasis comes from the parenthetical "(6 foot 2)" and the contrast in the pictures.
- Emoji: none burned in. The crying and broken-heart emoji sit only in the title.
- Behaviour across cuts: the caption does not move or restart on a cut. It acts as a fixed frame while the picture changes under it.

## Motion graphics
- None. No zooms added in post, no stickers, no progress bar, no arrows.
- Only two transition effects: a dip to white with a single pure-white frame at 5.93-6.00 s (the caption stays on the white frame), and a roughly 4-frame crossfade at 7.77-7.87 s.
- Both effects are used once and only at the two points where the caption changes meaning. That scarcity is the technique.

## Sound
- Audio is present throughout (AAC, mean -15.7 dB, max -5.0 dB). The track is not identified: yt-dlp gives no music or track field and no transcript exists. Treat it as a platform sound or voice clip, not as something we can name.
- Loudness: near-silent at 0.0 s, a spike at 0.5 s, a quiet pocket from about 1.5 to 3.0 s (about -39 to -44 dB while the meal-prep whip-pan runs), sound returns right on the 3.0 s cut, then a steady climb from about -25 dB to about -10 dB by 12.5-13.4 s.
- Reading: a deliberate quiet gap before the first "proof" cut, then audio that rises into the end. No separate music bed or sound effect is audible on the white flash.

## Framing and camera
- Native vertical 9:16 at 608x1080, all handheld phone clips except the locked-off door pose (4.0-5.93 s) and the result shot (5.93-7.8 s), which are tripod-still.
- Mixed sources on purpose: gym, kitchen, home, different lighting, different lenses. The mismatch reads as "real footage the creator already had".
- Subject placed centre or slightly off, eyes in the upper third; in the last two shots the head sits at the top edge and the frame is cropped tight and low (looking up at the subject), which makes the figure look larger.
- Caption sits over the subject's torso and clear of the face in nearly every shot.

## Ending and CTA
- No CTA, no outro, no logo, no end card. The last shot is a 2.0 s hold on a tight close-up with caption 2 still up, and the audio is at its loudest.
- Loop: the file starts on a mid-action face and ends mid-pose with the line still unanswered, so the replay feels natural. Under 15 s with no dead frame at either end.
- Engagement cues are in the title (an emotional line, an emoji, two hashtags), not in the video.

## Steal for ZAB (daily founder countdown series, real phone footage, comedy of nerves)
1. Caption sets up, picture contradicts. Write a "Me (the plan):" caption that claims calm and preparation, and lay real shaky, nervous phone footage under it. The colon-ended first-person caption is a free hook. Open on a mid-action frame, no title card.
2. Two captions, two beats, one flip. Caption 1 runs about 6 s over the "what I said I'd do" montage; caption 2 starts after one transition and flips the comparison ("Me, day N of the countdown:"). For a 13-15 s Short keep exactly two captions.
3. Reserve fancy transitions for the beat change. Hard cuts everywhere, one dip to white (or a short dip to black) at the punchline, and one crossfade when the second caption starts. Do not spend them anywhere else. Easy for the Video Editor bot to template: `cut, cut, cut, dip-white, cut/crossfade, cut`.
4. Drop the caption off the payoff beat. At the white flash the caption disappears and the "result" shot plays bare for about 1.9 s. For ZAB: pull the text during the single most awkward real moment (the nervous pause, the failed take) so the face does the joke.
5. Shot rhythm for a 13-15 s countdown: 9 shots, average about 1.5 s, one or two 2 s holds, a fast run of three shots (about 1.0-1.3 s) into a 2 s final hold. Count the shots in the cut list before delivery and compare to these numbers.
6. Loop-ready length and sound. Under 15 s, no outro, last frame is the open question. Put a quiet gap (about 1 s) before the first real cut and let audio rise to the end; with our own voice, that means the nervous breath before the first line, then louder as the countdown number appears. Use the same caption position (just below the middle, centred, white semibold with soft shadow) on every episode so the series is recognisable. Mix sources (car, desk, street, kitchen) within one episode.

Do not copy: the physique content, body-comparison humour or the specific lines. Keep the structure and timing only.

## Key frames (small JPEGs, 8 of 8 max, under 200 KB each)
Folder: `noel-deyzel-bodybuilding-meme-fdVjg6QPNt4-frames/` in this directory. File names are `tSSss.jpg` read as seconds with two decimals: `t0000s` = 0.00 s, `t0100s` = 1.00 s, `t0320s` = 3.20 s, `t0450s` = 4.50 s, `t0597s` = 5.97 s (white flash), `t0630s` = 6.30 s (payoff, no caption), `t0820s` = 8.20 s (caption 2 up), `t1050s` = 10.50 s (close-up).
