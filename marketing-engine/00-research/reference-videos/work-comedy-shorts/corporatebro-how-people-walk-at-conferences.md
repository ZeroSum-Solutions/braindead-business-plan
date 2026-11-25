# Why can't people just walk?! (on-screen caption: "How people walk at conferences")

Study only. Local and private. Techniques, not content.

## Source and real metadata
- URL: https://www.tiktok.com/@corporate.bro/video/7701179084646239501
- Creator: corporate.bro. Platform: TikTok. Form: short. Bucket: work-comedy-shorts.
- yt-dlp `.info.json` (pulled 2026-11-20): views 4,900,000; likes 579,500 (brief said 579,400);
  comments 3,754; reposts 64,000; uploaded 2026-10-27; duration 13 s (13.14 s measured).
- Like rate 11.8%. Creator median views 47,450 (from the pick brief, not re-checked), so outlier_x = 103.3.
- File: 576x1024 HEVC (TikTok served only a 540p rendition), 30 fps, AAC audio.
- Track: "original sound" (artist field: Corp). Description: "Why can't people just walk?!"
- Media: `/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/00-research/reference-videos/media/7701179084646239501.mp4`

## Correction to the pick brief and to the raw cut tool
The brief says "POV-to-reaction pacing". Measured, there is no POV and no reaction shot. It is a
catalogue: one handheld phone shot per "walker type", about 1.8 s each, seven in a row, one
static caption over all of them. The raw HyperFrames output (5 cuts, 6 shots) undercounts, because
the edit hides cuts behind the lens being covered (a body, a hand, a bag). Frame review found
two more (9.5 s, 11.27 s). Verified numbers are below and in `measure/7701179084646239501.cuts.verified.json`.

## Hook (0 to 3 s)
- Words: on-screen only, whole video: "How people walk at conferences". The creator's title
  "Why can't people just walk?!" is the post caption, not in the video.
- Visual: handheld follow shot from behind of a man in a navy blazer with a backpack and a green
  lanyard, weaving through a conference corridor in a fast, stiff, over-purposeful stride. The camera
  walks with him at shoulder height.
- Premise is readable at frame 1. Walker 1 ends at 1.63 s on a hard cut. Walker 2 (palm-lined
  hall) shows a man leaning out from behind a plant, then striding straight at the lens.
  Three jokes in 3 s, so there is no setup wait.
- No spoken hook is identified (no transcript; see Sound).

## Structure, beat by beat (timestamps from the cut data and frame strips)
| Time | Beat |
|---|---|
| 0.00 to 1.63 | Walker 1: backpack power-walker, followed from behind. A dark bag swings across the lens at 1.45 to 1.60 and the cut lands in that cover |
| 1.63 to 3.27 | Walker 2: wide hall with a palm in the foreground, a man walks away; a second man peeks out from behind the palm (about 2.0 s), then marches at the lens. His white shirt fills the frame at 3.0 and the lens dips to white, black (3.13), grey, then the next scene |
| 3.27 to 5.80 | Walker 3: follow shot into an elevator lobby (sign "This is ... room"). He glances back at the camera around 4.5 s with a stony look. A blazer shoulder and hand sweep the lens 5.6 to 5.8 |
| 5.80 to 7.73 | Walker 4: top-down escalator shot, hands behind his back, perfectly still. At the bottom he turns and the shoulder with the green lanyard fills the lens |
| 7.73 to 9.50 | Walker 5: a man in a white blazer plants himself mid-aisle on the phone, hand on hip, blocking the carpet. Then a handshake: a hand swings in and covers the lens (9.3 to 9.5) |
| 9.50 to 11.27 | Walker 6: chandelier hall, a man crouches or bends behind a table; later a man leans into the lens (face, then chin) and the screen goes dark |
| 11.27 to 13.14 | Walker 7: the same white-blazer man on a pink carpet, hands on hips, then arms flung wide like an aeroplane, striding toward the end of the aisle. Ends mid-stride, no beat after it |

The white-blazer man appears from walker 2 on. It reads as the creator playing most of the
walkers, so the series has a recurring character even though the caption says "people".

## Cut data (HyperFrames `measure cuts` plus frame review)
- Raw tool JSON: `/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/00-research/reference-videos/measure/7701179084646239501.cuts.json`
  (cuts at 1.633, 3.2, 3.267, 5.8, 7.733; "flash" at 3.133; longest "hold" 5.41 s, but that
  one contains two hidden cuts).
- Verified JSON: `.../measure/7701179084646239501.cuts.verified.json`.
- Verified cuts: 6 (1.633, 3.267, 5.8, 7.733, 9.5, 11.267). Shots: 7.
  Shot lengths: 1.63, 1.63, 2.53, 1.93, 1.77, 1.77, 1.88 s.
  Average 1.88 s. Median 1.77 s. Longest hold 2.53 s. Shortest 1.63 s.
- The beat is almost metronomic: every shot lasts 1.6 to 2.5 s.
- The 3.2 / 3.267 pair in the raw output is one cut: white cover, a single black frame (3.133),
  then a grey ramp up to the next scene. Frame-accurate strips are in the scratchpad only.
- Five of the six cuts (3.27, 5.8, 7.73, 9.5 and 11.27) are "cover cuts": a body part, hand
  or bag passes over the lens, and the next clip starts on the other side. Only 1.633 is a plain
  hard cut (and it also follows a bag swinging across the lens). Cover cuts are why the tool
  scores them low (scene scores 0.13 to 0.25) and a human sees them as one continuous walk.

## Caption style
- One caption, the whole video: "How people walk at conferences". Sentence case, two lines,
  centred, white, medium-weight rounded sans (TikTok default look) with a soft dark edge.
- Position: upper third, about 15 to 22% from the top. It sits over ceiling or wall in most
  clips, and over the face-less shirt during cover cuts, so it never blocks the action.
- Behaviour: fully static. No word-by-word reveal, no emphasis colour, no animation in or out.
  It stays burned in on the black flash frame at 3.13 s, so it is an overlay, not part of the clips.
- It is the setup only. The joke is carried entirely by the performance and the cuts.

## Motion graphics
None. No stickers, arrows, zooms, speed ramps or transitions. All motion is the phone camera
and the performer. The only "effect" is the real lens-cover blur.

## Sound
- No transcript: the watch script found no captions and Whisper was off (`--no-whisper`), so
  speech content is unknown. I could not tell by ear what the audio holds.
- Level data: audio is present for the entire 13.1 s with no silence (mean -28.5 dB, peak
  -4.0 dB). The level steps up or down at nearly every cut (about -35 dB before 1.5 s, about
  -27 dB after; step at 3.5, 4.3, 5.6, 7.6, 9.7, 11.2), with one loud transient near 7.6 s
  (RMS -18.6 dB, just before the 7.73 cut). That pattern fits native clip audio per shot, not
  one music bed, but it is unconfirmed.
- Track is labelled "original sound", so no licensed song.

## Framing and camera
- 9:16, handheld phone, eye to shoulder height, one operator walking with the subject
  (follow shot from behind in walkers 1 to 4, then front or side on the later ones).
- One top-down shot (escalator) and one low shot (carpet hall) break the eye-level rhythm.
- Real convention-centre locations, daylight and overhead lighting, no grade or filter, no
  stabilisation. The mess is the look.
- Subjects stay in the lower two thirds so the top third is free for the caption.

## Ending and CTA
No CTA, no end card, no outro text. It stops mid-stride on the last walker (arms out, moving).
That abrupt stop invites a replay. Discovery comes from the caption and hashtags.

## Steal for ZAB (techniques on our footage, not their content)
1. One caption, one catalogue. Put a single "How founders ... " style line up in the top third
   for the whole clip and show 6 or 7 one-second-ish takes of different "types" (the nervous
   one, the over-confident one, the one who just got a reply). A daily "N days left" clip can
   reuse the caption format with the day number in it.
2. Cut on the lens cover. Shoot each take so a hand, shoulder, laptop lid or coat passes over
   the iPhone lens at the end and starts the next take at the same move. Cuts hide in the blur,
   so seven clips feel like one walk. Plan it in the shot list: "end every take on a hand over lens".
3. Hold every shot to 1.6 to 2.5 s. At 13 s that is 7 shots. Our 15 s episode can carry the
   same count. Keep the rhythm even; do not vary it for effect.
4. Play every part in the same costume plus one prop swap. One person, one jacket, one lanyard,
   a different posture each time, so it reads as a recurring character. For us, one founder,
   one hoodie, different tones of nerves (dialling, waiting, post-call).
5. Use the real location as the set, no staging. Bright, uncomposed, handheld, no filter. Shoot
   in the actual office or a real call setting and keep the top 20% of frame calm for the caption.
6. End on motion, not a button. Cut mid-action on the last gag with no outro text, so the loop
   replays; put the CTA in the post caption or comments, not on screen.
