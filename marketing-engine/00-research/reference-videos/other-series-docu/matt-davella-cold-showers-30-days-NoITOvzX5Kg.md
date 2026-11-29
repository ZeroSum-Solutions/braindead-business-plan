# Matt D'Avella - "I took cold showers for 30 days. Here's what I learned." (YouTube Short)

Study only. Local and private. Techniques are reusable; the content, footage, music and graphics are not.
Rights line: input = third-party YouTube Short, source = youtube.com via yt-dlp, licence = none (study copy, never republished). Key frames are small stills kept on the local machine only (git-ignored, never committed). The full video is in `../media/` (git-ignored).

Content note: the clip is built on shirtless, body-forward footage and clips of other people. We take the editing method only. ZAB footage is a founder at a desk with a phone; the "body in water" content is not copied.

## Source and real metadata (yt-dlp `info.json`, fetched 2026-11-19)
| Field | Value |
|---|---|
| URL | https://www.youtube.com/watch?v=NoITOvzX5Kg |
| Creator | Matt D'Avella (4.06M subscribers) |
| Uploaded | 2023-01-23 |
| Duration | 59 s (59.1 s) |
| Views / likes / comments | 6,450,359 / 389,612 / 5,500 (at fetch time; the brief said 6,450,349 / 389,613) |
| Like rate | 6.04 % of views (389,612 / 6,450,359) |
| Creator median views | 172,500 from the brief, not re-checked here (about 37x) |
| Best file | 608x1080 (true 9:16 at 1080 tall), AV1, 23.976 fps, AAC stereo 44.1 kHz |
| Description | Opens "Who's ready to embrace the flinch?" then a bio and links (habit course, YouTube course, newsletter, Instagram). No chapters. The Short is a teaser for a long video; "the flinch" is the long video's idea. |
| Tags | self-development, creativity, health, wellness, lifestyle design, lifestyle, advice |

Transcript: none. YouTube captions (`en-orig`, `en`) returned HTTP 429 on every try (the watch script twice, plain yt-dlp four times, once with alternate clients). Whisper was not used (rule). I read the burned-in text from frames. The spoken words are NOT known, so the "what he says" column below is inferred from picture and is marked as such.

Tools: yt-dlp, ffmpeg scene detection at 0.3 and 0.2, `silencedetect`, `ebur128`, per-second RMS, contact sheets (1 fps, 4 fps crops, one mid-shot frame per shot), individual frames read by eye. The `drawtext` filter is not in this ffmpeg build, so frames carry no burned-in timestamps.

## Verdict in one line
Not "minimal calm". It is a fast, warm, vertical mashup: a selfie-to-lens anchor that the edit keeps returning to, cut against 1 to 1.5 s phone and cinema B-roll, with only two pieces of on-screen text (a staggered title at 1.5 s and a one-word-concept label at 27 s). The edit slows down at the end so the lesson sits on a 6.7 s held face.

Correction to the brief: there is no on-screen day counter. "30 DAYS" appears once, in the title card. The "countdown" is a claim, not a visual device. If ZAB wants a visible countdown, we add it (see steals).

## Hook, 0-3 s
- Visual (frames f1): 0.0 to 0.7 s he is dry and calm, chin level, small closed-mouth smile, looking into the lens (selfie, arm extended, chest and face fill the frame). At about 0.9 s the cold water hits: the face contorts, then by 2 s he is shouting with the mouth open, hand slapping the head. The shower spray sits between lens and face as vertical streaks, so the lens is "wet" and the shot reads as real, not staged.
- Words: not known (no transcript). The title card is the hook text: "I TOOK / COLD SHOWERS / FOR 30 DAYS".
- Text timing (4 fps crop, +/- 0.125 s): "I TOOK" on at about 1.5 s, "COLD SHOWERS" at about 1.75 s, "FOR 30 DAYS" at about 2.5 s. The whole card holds until the first cut at 3.21 s, then it is gone. It builds line by line, each line stepped to the right (stair-step indent).
- What makes it work: contrast inside one shot (calm to chaos) in under 1 s, a physical reaction that needs no sound to understand, and a title that states the experiment and its length. Viewers are given the stake ("30 days") and a reason to wait ("what I learned") before the first cut.
- No intro, no logo, no "hey guys". Frame 0 is already the creator's face.

## Structure, beat by beat
Cut times are exact (ffmpeg scene scores above 0.3). Beat names are my reading of the pictures; spoken content is inferred.
| Time | Shot(s) | Picture | Beat (inferred) |
|---|---|---|---|
| 0.00-3.21 | 1 | Selfie in shower, calm then water hit, title builds | Hook: the experiment and its length |
| 3.21-6.30 | 2-3 | Tight shot, mouth open under spray; then pink-tile bathroom, face in profile, talking | Reaction, then first pitch to camera |
| 6.30-12.01 | 4-6 | Back view walking into the shower (pink tile, maroon trim); gold showerhead macro; top-down through the showerhead, spray in face | The ritual: "this is what I did" |
| 12.01-14.10 | 7-8 | Archive clip of a bearded man in an outdoor shower, then the same man meditating on a rock above a valley | Authority insert: the person who made this famous |
| 14.10-21.23 | 9-10 | Towel on face (3.3 s), then selfie anchor, talking to lens (3.8 s) | First real talking beat: first-hand claim |
| 21.23-25.86 | 11-13 | Three other people in cold showers: blond man gasping, man checking a watch, woman gasping | Proof by crowd: everyone flinches |
| 25.86-28.24 | 14-15 | Creator in grey tee, hands on hips, looking down (wide, tripod); then selfie with the label THE FLINCH | Dread, then the concept is named at about 27.4 s |
| 28.24-29.45 | 16 | Bearded man in a metal-wall shower, wincing | Cutaway that shows the named concept |
| 29.45-33.07 | 17-18 | Stage talk: the archive man with a mic (close), then wide with a slide titled "Physiology of the Iceman" and a TEDx Amsterdam banner | Science/credibility |
| 33.07-37.62 | 19-22 | Laptop and notebook; pen writing; creator in teal tee at a table; a woman talking to camera in a dim room | Research / "I looked into it" montage |
| 37.62-40.12 | 23 | Creator in navy tee turning the shower knob (soft cut at 39.04 to a macro of the hand on the gold knob) | Setup: starting the 30 days |
| 40.12-43.88 | 24 | Top-down shot through the showerhead, hands wiping face (3.75 s) | The attempt |
| 43.88-47.30 | 25-26 | Woman wincing in shower; bearded man laughing/groaning in shower | More flinch reactions |
| 47.30-48.97 | 27 | Wide: man towelling off (tripod, bright, no face) | Exit, tonal reset |
| 48.97-52.39 | 28 | Selfie anchor, face half behind a pink towel, talking (3.4 s) | Back to the voice |
| 52.39-59.10 | 29 | Selfie anchor, one held shot (6.7 s, soft punch-in at 56.1 s), ends looking into the lens | Lesson/payoff, then a hard stop |

## Shot count and rhythm
- 29 shots at scene threshold 0.3 (28 cuts). At 0.2 the detector adds two soft cuts (39.04 s and 56.10 s), so 31 if you count a punch-in and a match cut.
- Average 2.04 s per shot, median 1.63 s, shortest 0.83 s (shot 19, laptop), longest 6.71 s (shot 29). 10 of 29 shots are under 1.5 s. 22 of 29 are under 2.5 s.
- 16 cuts fall in the first 30 s and 12 in the last 29 s.
- The rhythm has three gears: (1) 1.5 to 1.9 s through the opening ritual, (2) a montage burst of 0.8 to 1.3 s from 12 to 14 s, 21 to 29 s and 33 to 37 s, (3) long holds only on the talking selfie: 3.3 s, 3.8 s, 3.4 s, 6.7 s. Every shot over 3 s is the creator speaking to the lens (or the 3.75 s top-down attempt). B-roll is never held longer than about 2 s.
- All cuts are hard cuts. No dissolves, whip pans, speed ramps or flashes. Continuity comes from palette (warm beige and pink) and from the selfie anchor returning.
- Soft cuts: a digital punch-in at 56.1 s (face grows from about 40 % to 60 % of the frame, same take) to freshen a 6.7 s hold, and a match-on-action at 39.04 s (turning the knob, then macro of the knob).

## Captions and on-screen text
No subtitles and no word-by-word captions. Only two overlays were found (checked at about 1 fps plus one frame per shot, so an overlay under 1 s could be missed):
1. Title card, 1.5 to 3.2 s: white, ALL CAPS, bold condensed squared sans (Bebas/Teko class), soft drop shadow, no box. Three lines, left-weighted, each line indented further right than the one above (stair-step). Lines pop in one at a time. Sits in the lower third of the 9:16 frame, over his chest, clear of the face. Emphasis: none (all words the same weight); the number "30" is not coloured or enlarged.
2. Label, about 27.4 to 28.2 s (0.8 s): two stacked dark charcoal boxes, centred in the lower half. "THE" in a small box on top, "FLINCH" in a wider, bigger box below, both in off-white, extra-wide geometric display caps with a squared "L" (Syne/Krona class). "THE" lands first, "FLINCH" about 0.2 s later. It disappears on the cut at 28.24 s.
Spoken words are not on screen, so the viewer needs sound for the argument but not for the gag.

## Motion graphics
Almost none: the two text overlays above and no animated shapes, counters, arrows or progress bars. The only "graphic" language is borrowed footage: a conference slide held in frame (f5) as evidence. Position, scale and timing of the text are the whole motion design.

## Sound, music, silence
I cannot listen; this is from levels (ffmpeg), not from ears.
- Loudness: integrated -21.4 LUFS, loudness range 2.9 LU. Very flat. Per-second RMS stays between -21 and -27 dB for 0 to 57 s, so the track is continuous, voice-led, with no silent gaps and no obvious music drops.
- Dips: a short quiet second near 20 s (-29 dB) and a fade at 57 to 59 s (-27.5, -30.7, then silence from 58.84 s). The ending is a quick dip into silence, not a music sting or a button.
- Whether a music bed exists under the voice is NOT verified.
- On-screen reaction audio (gasps, yelps) in the cutaway shots is likely kept, which would explain the level not dropping during the montage. Not verified.

## Framing and camera
- True 9:16, 608x1080. Subject centred. Faces fill 40 to 60 % of frame height in talking shots.
- Selfie anchor (shots 1, 10, 15, 28, 29): phone or compact camera at arm's length or propped low, lens slightly below the face, looking into the lens, wide-angle edge stretch visible. Same bathroom door and wood panel in shots 10, 15 and 29, so the anchor reads as one "set" (shot 28 is a different bathroom with a mirror and tile).
- Practical POV: a camera mounted at the showerhead looking down (shots 6, 24) so the spray hits the lens. A second wet-lens selfie (shot 1).
- Cinema B-roll: shallow depth of field macros (gold showerhead, pen on notebook, hand on knob), a tripod wide (hands on hips, man towelling off) and a locked profile (teal tee). These are the "pay-off" visual quality; the selfie is the "real" quality. The mix is the style.
- Colour: warm pink and beige bathrooms graded to match across at least 3 bathrooms.
- Third-party footage (the archive man, the TEDx stage, the gasping woman and the others) is mixed in. We do not copy this. ZAB would use own footage, team members, or consented customers.

## Ending and CTA
- No CTA on screen or in the frame: no "follow", no link, no end card. The description holds the links.
- The last 6.7 s is one held selfie, ending looking straight at the lens with the mouth closed, then silence and a hard stop at 59.1 s.
- YouTube "Most replayed" heatmap (from `info.json`, 100 buckets of 0.6 s) is highest at the start, decays to a floor around 30 to 50 s, then rises again from 52 s and spikes in the last bucket (59.4 s bucket value 0.24). So viewers replay or loop at the end. A hook that starts on the same selfie framing the video ends on (calm face to lens) makes a clean loop.

## Steal for ZAB (daily founder countdown, real phone footage, comedy of nerves)
1. Calm-then-impact hook, single shot, under 1 s. Open on the founder looking into the lens, calm, for about 0.7 s; then the "stimulus" lands (an email, a Stripe alert, a bot message, a call) and the face breaks. One take, phone, no cut for the first 3.2 s. This is the nerves joke in the time budget of the hook.
2. Stair-step title with the number last. Same title format every episode, built line by line at about 1.5 s, 1.75 s and 2.5 s, held until the first cut: "I RAN MY / BUSINESS WITH AI / FOR DAY 7" (our wording; the day number is the last line in so the viewer reads N last). Bold condensed caps, white, soft shadow, no box, lower third, clear of the face. The Motion Designer bot should build the title as a three-line template with a day variable.
3. Add the countdown the source lacks. The source never shows a counter. ZAB's series should: a small day chip ("DAY 07/30", same font as the title) in the same corner every time, and the title's last line carries the number. This is our edge on top of what we studied, not something we saw.
4. Speed ramp to a held lesson. Edit spec for the Video Editor bot, taken from the 59 s timeline: about 1.5 to 1.9 s per shot in the opening, 0.8 to 1.3 s bursts for proof and reaction cutaways, then the last two beats are long holds on the face (3.4 s and 6.7 s). Never hold a B-roll cut over 2 s; only the founder speaking to the lens is held over 3 s. Add one digital punch-in (about 40 to 60 % face size) inside the final hold at about 3.7 s from its start to stop the hold feeling static.
5. One recurring anchor set. The selfie anchor is shot in the same corner with the same door and light every time it appears (3 of the anchor's 5 appearances share one door). ZAB: same desk, same wall, same phone height every day, so the daily episodes look like one series and the anchor can be cut between B-roll like the source does.
6. Named-concept label, once per episode, 0.8 s. A two-box stacked label ("THE" small, then the one-word concept big), dark charcoal boxes, off-white wide caps, centred lower half, landing at about 45 % of the runtime on the line that names the lesson ("THE FLINCH" at 27.4 s of 59). ZAB equivalent: "THE SEND BUTTON", "THE EMPTY INBOX", "THE REFRESH". Pop THE, then the concept 0.2 s later, gone on the next cut.
7. Evidence cutaways, 4 s, phone-native. The source spends about 4.5 s (33 to 37.6 s) on a fast "I looked into it" run: laptop, pen writing, a slide held in frame. ZAB version: our own screen recordings, a notebook with the plan, the agent log scrolling, a Slack thread, each 0.8 to 1.3 s, no stock.
8. Reaction cutaways at 1.1 s. Funny nerves read best from other faces: a teammate, a friend, a customer wincing at the same news. Use only people who consented; the source uses third-party clips, which we do not copy.
9. End hard on the lens, no CTA, loop-friendly. Last frame: founder looking into the lens, mouth closed, then cut to silence. The Short loops back to a hook that starts on the same framing, which fits the rising replay heatmap seen from 52 s on.

## Key frames (small stills, tracked)
`../frames/other-series-docu-NoITOvzX5Kg/`
- f1-hook-0-1-2-3s.jpg: the hook at 0, 1, 2, 3 s (title build).
- f2-11s-top-down-spray.jpg: showerhead-mounted POV.
- f3-12.5s-iceman-archive-insert.jpg: archive authority insert.
- f4-27.7s-the-flinch-label.jpg: the two-box concept label.
- f5-32s-tedx-slide-evidence.jpg: slide-held-in-frame evidence cutaway.
- f6-34.4s-pen-notes-research.jpg: macro pen on notebook.
- f7-55.6-vs-56.6-punch-in.jpg: the soft punch-in (left 55.6 s, right 56.6 s).
- f8-58.8s-end-on-lens.jpg: the end frame.
