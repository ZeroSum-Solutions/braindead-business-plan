# onboysmedia: "Human Resources" (animated two-hander HR sketch)

Study only. Local, private. Media is git-ignored and never republished.

## Source and real metadata (yt-dlp info.json)
- URL: https://www.tiktok.com/@onboysmedia/video/7639116474732317965
- Platform / form: TikTok, short, 64 s (64.58 s file), 576x1024 (540p, the best size TikTok served), 24 fps, HEVC + AAC
- Views 1,900,000 / likes 294,800 (15.5%) / comments 821 / reposts 49,700
- Upload date 2026-05-12. Creator median views 461,250, so **outlier_x = 4.1**
- Track: "original sound" by "On Boys" (the channel's own voices; no licensed song in metadata)
- Local file: `/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/00-research/reference-videos/media/7639116474732317965.mp4`
- Cut data: `/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/00-research/reference-videos/measure/7639116474732317965.cuts.json`
- Transcript: yt-dlp lists no subtitles, Whisper skipped (--no-whisper), and there are NO burned-in captions in this video. The dialogue words are therefore unknown to this breakdown. Everything below is read from frames and audio levels only. Do not quote jokes from this file.

Correction to the pick note: this is **not live-action**. It is a flat 2D cartoon (limited animation: a few mouth shapes, hand and eyebrow poses, pen and glasses props) of two fixed characters in two fixed set pictures. Multi-actor here means two voices, not two bodies on a set. The study value is the cut grammar and the pacing, not the performance.

## Hook (0 to 2.25 s)
- Words: unknown (no captions, no transcript). The man is mid-speech from frame 1.
- Visual: shot 1 is a man in a navy suit standing in an open office door, hallway behind him, wide-eyed, mouth already moving, one hand drifting to the door handle. Full-height, centred, no title card, no caption, no logo, no fade in. First audio frame is already voice (RMS goes from -34 dB to -19 dB in 2 samples).
- Hook mechanism: the setup is an image, not a line. "Nervous man at HR's door" reads in under a second. At 2.25 s the cut to the HR woman looking up over her glasses gives the first reaction beat.

## Structure, beat by beat (times from the cut data, +-0.1 s)
The whole video is strict shot / reverse-shot. Every one of the 23 story cuts flips speaker (man, woman, man, woman...). The camera never moves inside a shot.

| Time | Shot | What happens |
|---|---|---|
| 0.0-2.25 | Man in doorway | Opening line, nervous posture, hand on door |
| 2.25-4.25 | Woman at desk | Reaction: eyebrows up over glasses, pen mid-note |
| 4.25-7.4 | Man | Longer reply, open-palm and shrug gestures |
| 7.4-14.0 | Woman, 6.6 s | First long HR answer. Pen waved as a prop, head tilts |
| 14.0-16.0 | Man 0.8 s, woman 1.25 s | Quick volley: the rhythm tightens (two sub-1.3 s shots in a row) |
| 16.0-20.0 | Man, 4 s | Hand over mouth, then arm out: the "oh no" beat |
| 20.0-47.0 | 14 alternating shots, 0.9 to 3.25 s | Escalating back-and-forth. The shortest shots (0.92, 1.21, 1.29, 1.29 s) fall in the middle where the dialogue ping-pongs |
| 47.0-55.9 | Woman, 8.8 s (longest hold) | Her big monologue. Pen set down on the notebook, both arms flung wide, hands open. This is the biggest physical performance and the longest uncut shot |
| 55.9-56.8 | Man, 0.9 s | Reaction beat |
| 56.8-63.0 | Woman, 6.2 s | Picks the pen up and writes again. Around 59.5 s her lenses go white (glasses glare) while she looks down at the page: a "judging" gag with no sound cue I could find |
| 63.0 | Pop | She is gone: empty chair and open notebook, held about 0.4 s. A pop, not a cut (measure flags it at only 20.9 change) |
| ~63.4 | Black | One frame-range of black |
| 63.4-64.6 | Punch-in | Tight, cropped close-up of her face on black, the pink outlined brand word "On" then "Boys" stacked over the eyes and mouth |

Likely payoff: the vanish gag at 63.0 and the sign-off. I cannot say what the last line is, because the audio is not transcribed.

## Cut data (HyperFrames `measure cuts`, frame-accurate at 24 fps)
- 26 cuts, 27 shots (the last 3 are the vanish, black and brand tag at 63.0 to 64.58)
- Story shots only (first 24, 0 to 63.0 s): average 2.62 s, median 2.12 s
- All 27 shots: average 2.39 s, median 2.0 s
- Longest hold 8.83 s (47.04 to 55.88, her monologue); next 6.58 s and 6.21 s. Shortest story shots 0.83 s and 0.92 s (x2)
- Cut rate: 1 cut per 2.4 s overall, roughly 25 per minute
- Cut times (s): 2.25, 4.25, 7.375, 13.958, 14.792, 16.042, 20.042, 21.333, 23.167, 26.417, 28.417, 29.625, 31.792, 32.708, 34.417, 35.708, 37.833, 40.417, 42.667, 44.917, 47.042, 55.875, 56.792, then 63.0, 63.417, 63.708
- Cuts are all hard cuts. All are 69 to 72 on the change score, because every cut jumps between two completely different set pictures
- Caveat: the shot count is real but small things like gestures and mouth changes are not cuts. There are no punch-ins inside the story (zoom is constant), only the final brand punch-in

## Caption style
None. No subtitles, no burned-in words anywhere in the 64 s. All text is in the set: a wall poster "HUMAN RESOURCES / Hardest. Realest." and a small "Boys" logo box behind the woman. The only overlay is the end tag "On Boys" in pink, rounded serif, thick white outline, stacked on two lines, centred over the face, appearing as two beats ("On", then "Boys").

## Motion graphics
- No b-roll, no screen inserts, no sound-effect graphics, no emoji
- Production design carries the joke: the HR woman's wall poster is a gag, and her environment never changes, so the sign-off logo reads as "part of the office"
- Two fixed looks: man = cold hallway, centred; woman = warm desk with plant, poster, notebook. Colour contrast (navy vs yellow jacket and pink shirt) makes the speaker obvious even with the sound off

## Sound, music, silence
- Voice runs from the first frame to the end. ffmpeg silencedetect at -35 dB and 0.3 s found no silences at all: the dialogue is back-to-back with no breath gaps longer than 0.3 s
- No music bed detected (level stays flat around -15 to -17 dB mean, max 0 dB, so it is a loud, compressed voice mix). I cannot rule out a very quiet bed
- No audible stinger on the vanish at 63.0, from level data alone

## Framing and camera
- 9:16, static camera, locked-off. Subject always centred, head at the upper third, hands in frame, lots of space below for the desk
- Man: full-length with the door. Woman: waist-up behind the desk. The framings differ in scale, which makes every cut a visible "change of person"
- The only camera move in the whole video is the final punch-in on black

## Ending / CTA
- No verbal or text CTA, no follow prompt, no end caption. Sign-off is a character-gag exit (she vanishes), a black beat, and the brand word stacked over a close-up. Total outro 1.6 s
- The channel name is the final word, so it works as a verbal-free signature instead of a CTA

## Steal for ZAB (techniques, not content)
1. **Open on a situation, mid-speech.** First frame is a person in a doorway already talking, no title and no ramp. For ZAB: frame 1 of every "N days left" clip should be the founder already mid-sentence at the place the problem lives (desk, call, door), not a greeting. Cut the audio so the voice starts on frame 1.
2. **Alternate two angles of one person to fake a dialogue.** Our footage is one founder. Film every first sales call or nerve spiral twice: once as the "nervous me" (wide, standing, off-balance) and once as the "calm me" or the "buyer voice" (waist-up at a desk, still). Cut strictly between the two on each line. A speaker flip every cut makes the scene read without captions.
3. **Different scale and colour per voice.** Man wide and cool, woman mid and warm made the speaker readable with sound off. Give "founder" and "the voice in his head / the customer" different framing, lens distance and one colour element (jacket, light, wall).
4. **Cut rhythm: 2 to 3 s average, then break it twice.** Most shots sit in the 1 to 3 s band. The longest holds (8.8 s and 6.2 s) are saved for the biggest physical beat and the final gag. For ZAB edits, a 15 to 25 s clip can hold 6 to 9 shots, and one uncut hold of 5 to 6 s on the funniest or most nervous thing.
5. **Dialogue with no air.** Zero silences above 0.3 s in 64 s. Trim every pause from the founder's audio so the two voices overlap in rhythm. Then add a deliberate silence beat once (our counter-move) right before the payoff.
6. **Prop and gesture variety inside static shots.** Pen waved, set down, picked up, glasses glare: small prop actions inside a locked-off frame give the eye a beat to follow when there is no cut. Build one prop gag per clip (coffee, laptop, phone with the dialled number).
7. **Gag exit plus brand tag.** She vanishes, then black, then the channel name stacked over a punch-in on black in 1.6 s. For ZAB: end on a visual exit (founder leaves frame, chair stays empty) then a 1 s "N days left" card. No spoken CTA.

## Limits of this breakdown
- Dialogue not transcribed (no captions, Whisper off). Beat contents and the last line are not known
- Animated, so the "camera" and "framing" notes describe an edit, not shooting technique; ZAB footage is real iPhone footage
- Lowest outlier of the set (4.1x) because the creator's median is already 461K; the 15.5% like rate is the useful number
