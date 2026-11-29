# ClickUp Comedy - "Money really does talk" (YouTube Short)

Study only. Local and private. Techniques are reusable; the content, script, footage and graphics are not.
Rights line: input = third-party YouTube Short, source = youtube.com via yt-dlp, licence = none (study copy, never republished). Key frames below are small stills kept on the local machine only (git-ignored, never committed). The full video is in `../media/Jn60Tr_siYQ.mp4` (git-ignored).

## Source and real metadata (yt-dlp `info.json`, fetched 2026-11-19)
| Field | Value |
|---|---|
| URL | https://www.youtube.com/watch?v=Jn60Tr_siYQ |
| Channel | ClickUpComedy (31,500 subscribers) |
| Uploaded | 2026-10-15 |
| Duration | 17 s (16.7 s of video, 16.76 s of audio) |
| Views / likes / comments | 6,099,108 / 53,178 / 746 |
| Like rate | 0.87 % of views (53,178 / 6,099,108) |
| Channel median views (last 60 Shorts) | 16,500, taken from the brief, not re-checked here. 6,099,108 / 16,500 = about 370x |
| Post text | "#corporatehumor #workmemes #officehumor" (hashtags only, no description) |
| File | 608x1080 (best <= 1080p that YouTube offered), AV1, 30 fps, 228 kbps video, AAC 128 kbps |
| Audio level | mean -20.9 dB, peak 0.0 dB (ffmpeg volumedetect) |

Transcript: none. yt-dlp, the watch script (`--detail transcript --no-whisper`) and a direct curl of the caption URL all returned HTTP 429 from YouTube. Whisper is off by rule. So this study is frames plus audio level only. I cannot say whether the soundtrack is speech, music or both. See "Sound".

Tools: yt-dlp, ffmpeg scene detection at 0.3, 0.15, 0.08 and 0.04, `volumedetect`, a per-0.25 s RMS pass over the audio, label-region pixel diffs at 30 fps, and a 4 fps labelled contact sheet read by eye.

## The core idea
One locked-off phone shot of an office meeting room. A text label sets the premise ("POV: your attitude based on pay"). A second label shows a salary. One actor walks in, plays the attitude that matches that salary, and walks out. The salary label hard-swaps and the same actor walks in again, in a better outfit and with more swagger. Five salary rungs: $60k, $90k, $120k, $175k, $250k. The last rung is the payoff: pink polo and sunglasses.

There is no editing you can see. Scene detection finds zero cuts at every threshold from 0.3 down to 0.04. The "cuts" are hidden at moments when the room is empty.

## Hook, 0-3 s
- Words: none confirmed (no transcript).
- Visual at 0.00 s: the first frame is already mid-action. The actor in a pale-blue shirt is entering from the right edge and looking off to the left. No title card, no logo sting, no fade in, no black frame.
- Text at 0.00 s, both labels already on screen: "POV: your attitude based on pay" and "$60k". The whole premise is readable in frame 1.
- 0.0-2.0 s: the actor walks to centre, gives a flat shrug with open palms, a "meh" face (frames at 1.0 s and 1.25 s), then walks out left at about 2.0 s.
- 2.1-2.4 s: room is empty for about 0.3 s. This is the first hidden cut.
- 2.3 s: label swaps to $90k. Actor re-enters at about 2.5 s, now in a tie. The rule of the video is taught by 3 s: the number goes up, the person changes.

## Structure beat by beat (times measured from frames, label pixel diffs and audio RMS)
| Time | Label | Actor and costume | Action | Empty-room gap before next beat |
|---|---|---|---|---|
| 0.0-2.1 s | $60k | Pale-blue open shirt, untucked | Walks in already moving, flat shrug, bored face | 2.1-2.4 s (0.3 s) |
| 2.3-4.2 s | $90k (swap at 2.30 s) | Shirt and tie | Friendly wave, easy smile, small hand gestures | 4.1-4.5 s (0.4 s) |
| 4.43-7.0 s | $120k (swap at 4.43 s) | Grey suit jacket and tie | Finger-point at camera, smirk, chin up | 6.9-7.2 s (0.3 s) |
| 7.33-12.6 s | $175k (swap at 7.33 s) | Navy puffer vest over shirt, watch | Longest beat (5.3 s). Points at camera "you", open-palm gestures, leans on the desk | 12.6-13.0 s (0.4 s) |
| 13.1-15.3 s | $250k (swap at 13.10 s) | Salmon polo, sunglasses | Touches sunglasses, wide expansive shrug and arm sweep, final smug lean | from 15.3 s |
| 15.4-16.7 s | $250k stays | Nobody | Empty room held for about 1.3 s, audio still running until 16.75 s | end |

Shape: four short rungs of about 2-2.7 s that teach the pattern, one long rung (5.3 s) where the swagger builds, then a short payoff (2.2 s) and a held empty frame. The payoff is a costume change plus sunglasses, not a line of dialogue.

The video also loops cleanly. Frame 0 has the actor mid-entry in the empty room, and the last frames are the same empty room.

## Shot count and rhythm
- Visible shots by scene detection: 1 (zero events at 0.3, 0.15, 0.08 and 0.04). Average shot length is the whole 16.7 s.
- Real structure: 5 acts plus a tail. Act length 2.1, 1.9, 2.6, 5.3, 2.2 s; tail 1.3 s. Average act length (5 acts, 14.2 s) = 2.8 s.
- Hidden cut points: 4 empty-room gaps (2.1-2.4, 4.1-4.5, 6.9-7.2, 12.6-13.0 s). Each gap is 0.3-0.4 s. The cut is almost certainly stitched inside these gaps, because every act starts with a new outfit and the room is empty. I cannot prove that from pixels alone; lighting in the gaps is not identical (a small brightness drift is measurable). Treat "stitched at empty frames" as the working model.
- No zoom, no punch-in, no speed ramp, no transitions, no shake.

## Captions and on-screen text
Two labels, both always on screen from 0.00 s to the end. Neither ever animates in.
- Premise label: "POV: your attitude based on pay". Two lines, centred, horizontally centred at about 50 % x, sitting at about 12-22 % of frame height.
- Number label: "$60k" and so on. One line, centred, smaller box, directly under the premise label at about 27-33 % of frame height, with a small speech-bubble tail pointing down-left toward the actor's head. The tail makes it read as a thought bubble about whoever is in frame.
- Style: black semibold geometric sans-serif, sentence case ("POV" in caps, "based on pay" in lower case), white rounded-rectangle box with about 12-16 px corner radius, tight padding, no outline, no shadow, no gradient. This is the native TikTok and Shorts "caption label" look: white box, black text.
- Colour: black text on white. No accent colour, no emphasis colour. Emphasis comes from the number changing, not from styling.
- Timing: the number label hard-swaps (single-frame change at 2.30, 4.43, 7.33 and 13.10 s; label diff spikes in one frame only, no fade, no pop, no slide). The swap happens while the actor is out of frame or just entering, so the eye reads "new person, new number" together.
- Position is above the head and above the action, so it never covers the face or hands.

## Motion graphics
None. There is no animation layer: no stickers, no emoji overlays, no progress bar, no sound-wave, no arrows, no logo, no end card. The only graphic device is two static labels and four instant text swaps. All the energy comes from the actor.

## Sound
- Mean -20.9 dB, peak 0.0 dB. The mix is hot.
- Audio comes in bursts separated by near-digital silence (RMS under -48 dB, several under -55 dB) at about 0.75, 1.75, 2.75, 3.75, 5.5, 6.5, 11.25-11.5 and 14.75 s. In the first four seconds the gaps fall about once a second. That is a spoken-phrase or beat-cut rhythm, not room tone: a live room would never drop to -67 dB. The audio was edited.
- From 4.5 s to 11.0 s the sound is nearly continuous at -14 to -27 dB.
- The loudest stretch is 12.75-14.0 s (about -10 dB), exactly when the polo-and-sunglasses rung enters. Something swells at the payoff.
- Sound continues at about -17 dB across the empty-room tail (15.4-16.6 s) and then cuts to digital silence at 16.75 s. The video does not fade out.
- Not verifiable without a transcript: whether any of this is dialogue, a licensed trend sound, or music. I did not guess.

## Framing and camera
- Locked-off vertical phone shot at about chest height, one fixed position for the full 16.7 s. No handheld drift, no pan, no tilt, no focus pull.
- The actor walks left-to-right into frame and exits left every time. Entry and exit stay on the same screen edges, so the loop reads as "same office, different person at the door".
- Actor sits in the middle third of the frame, standing behind a wooden meeting table, head at about 45-60 % of frame height.
- Foreground: the back of a seated coworker's head (dark hair, bottom-left, out of focus) and a dark monitor. These sit in the same place in every act. They make the shot feel like "you are in the meeting", and they leave the top 40 % of the frame clear for text.
- Practical light only, white office, wood desk. Bright, even, no colour grade that stands out.

## Ending and CTA
- No CTA. No end card, no "follow", no logo, no question to the audience.
- The ending is the payoff costume (sunglasses and shrug) followed by 1.3 s of the empty room. The empty room acts as the loop seam and a beat for the laugh.
- Comments are 746 on 6.1 M views. Likes are 0.87 %. The Short earns reach through the premise and the loop, not through a CTA.

## Steal for ZAB (techniques only, mapped to our footage: daily founder countdown, real phone footage, comedy of nerves)
1. **Lock the phone off and never move it.** Pick one fixed frame per series (the founder's desk, the stairwell, the kitchen) and shoot every daily episode from the same spot. The unchanged frame is the series signature, and it makes small changes (face, outfit, counter) the whole joke. Brief for the Video Editor bot: no punch-ins or reframes on the countdown series.
2. **Put the premise and the counter in frame 1, no intro.** A two-line white-box label for the premise at 12-22 % height and a one-line number label under it at 27-33 % height. Start already in motion at 0.00 s. For ZAB the number label is the countdown ("Day 9 of 30", "9 days to launch", "$0 MRR"). Brief for the Motion Designer bot: static white rounded box, black semibold sans, no entrance animation, safe zone above the head.
3. **Hard-swap the counter in one frame, never animate it.** The counter changes at 2.3, 4.4, 7.3 and 13.1 s with a single-frame swap, timed to a person leaving or entering. Use that for the daily countdown: swap "Day 9" to "Day 8" the instant the founder leaves frame. It is cheap, it is readable, and it avoids template-looking number tickers.
4. **Cut on an empty frame to hide the join.** Record each nerves beat as its own take, leave the frame (walk out, step out, cover the lens with a hand), and join takes in the 0.3-0.4 s the frame is empty. Scene detection sees one shot, and a viewer sees one continuous bit. This is how real phone footage from different days or moods can read as one escalating scene.
5. **Escalation ladder with a long middle rung and a short payoff.** Four short rungs teach the pattern (2-2.7 s each), then one rung runs more than twice as long (5.3 s) so the swagger can build, then a short payoff (2.2 s). For comedy of nerves, invert it: the ladder is "your confidence based on [metric]", with confidence going down as the number goes up, and a final rung that breaks the pattern with a prop (sunglasses here; a paper bag, a cold coffee, a pillow for us).
6. **Hold a quiet beat at the end, and let the end match the start.** Hold the empty frame for 1.3 s after the payoff with sound still running, then cut the audio cold. Frame 0 starts mid-action in the same empty room, so the Short loops. For ZAB the empty-desk frame can be the loop seam and also the place where tomorrow's number is teased.
7. **Edit the audio, not just the picture.** Even with one shot, the track has hard silence gaps about once a second in the first four seconds, then a loudness swell at the payoff. Brief for the Video Editor bot: cut sound in short phrases, leave dead air between them, and put the loudest moment at the payoff.

Not worth copying: the hashtag-only post text, the no-CTA ending (ZAB needs a follow or link), and the casting and costume gag itself (that is ClickUp Comedy's content).

## Key frames (small stills in `frames/`)
`clickup-money-talks_0_0s.jpg` (hook, premise plus $60k), `_1_0s` (shrug), `_2_5s` ($90k, re-entry in tie), `_5_0s` ($120k, suit), `_8_0s` ($175k, vest, long beat), `_12_8s` (exit, empty-room gap), `_14_0s` ($250k, sunglasses payoff), `_16_5s` (empty tail).
