# Iman Gadzhi Unscripted: "She always regrets it..." (white captions, yellow for the bluff)

Study only. Local and private. Media is in `media/` (git-ignored). Techniques are copied, content is not.

## Source and real metadata (yt-dlp `.info.json`, pulled 2026-11-20)
| Field | Value |
|---|---|
| URL | https://www.tiktok.com/@imangadzhi/video/7694300980669598998 |
| Creator | Iman Gadzhi, Unscripted account (@imangadzhi), TikTok |
| Views / likes / comments / reposts | 6,800,000 / 380,100 / 274 / 1,738 (like rate 5.6%) |
| Upload date | 2026-10-08 |
| Duration | 29.0 s, 576x1024 (9:16 canvas), 25 fps, HEVC + AAC, source 540p |
| Creator median views | 74,100 (from the pick brief, not re-checked) |
| outlier_x | 91.8 (6,800,000 / 74,100) |
| Bucket | caption-motion |
| Sound | "original sound" (dialogue). No separate music track credited |
| Transcript | None from the watch script (`--no-whisper`, no platform captions). Words below are read off the burned-in captions, so they are the caption text, not a verified transcript |

## Hook (0-3 s)
- Words: top line "It's not what it looks like..." is on screen from frame 1 and stays until 4.6 s. First spoken caption "A girl's hair band." (a woman in a car holds up a hair band to camera).
- Visual: the footage is a 4:3-ish crop **letterboxed inside the 9:16 frame**. The black bar above the picture holds the static title line. The woman looks into a phone and holds the object up at 0.3 s. At 1.24 s a hard cut to the man (Iman) eating noodles with chopsticks, who answers the same sentence: "That is... not mine? My mum's, obviously."
- Why it holds: the title is a promise of a lie ("not what it looks like") and the first image already shows the evidence (a hair band) and a guilty-looking guy. The viewer wants to see how the excuse fails. The title is a pure setup line, it does not name a topic.

## Structure, beat by beat (times from frames and measure cuts)
Caption words are read off the frames. The skit has four short "reveal" scenes in two cars, each ending in a whiteout flash or a hard cut.
| Time | Beat | On screen |
|---|---|---|
| 0.0-1.24 | Evidence | Woman, car 1 (dark interior, red seats). Title line top. Caption "A girl's / hair band." |
| 1.24-4.64 | The bluff | Iman, eating noodles, purple lenses. Captions "That is / not mine?" then yellow "My mum's / obviously." Jump cut at 2.92 (closer) and 4.16 (looser). Yellow "What?" at ~4.4 |
| 4.64-5.4 | Flash transition | Whiteout burst (about 0.75 s, 5 cut events in the tool output). Title line fades into the white. Audio spike at 4.6 s (about +10 dB over the bed) |
| 5.4-12.36 | Scene 2: convertible | New location, daylight. "Ooohhh!" "Surprise / surprise." The couple swap shots every 0.8-1.9 s. "Another girl's / hair band..." then yellow "Uhmm.." (~11.5 s) |
| 12.36-13.12 | Flash transition 2 | Second whiteout burst into scene 3 |
| 13.12-18.84 | Scene 3 | Woman in blue top: "No hair band / in sight." Iman: "Congratulations! I'm proud." Yellow "checked / around, but.." The woman laughs (18.0-18.8) |
| 19.24-26.96 | Scene 4: sun flare | Woman with ponytail and lens flare: "I didn't know / you use Rhode / lip balm." Iman, yellow "Yeah it's.." then "I didn't know." then yellow "It's... Uhm.." Quiet reaction shots, slower (2.0-2.4 s holds) |
| 26.96-29.0 | Twist, desaturated | The woman is suddenly in black and white, captions "I yet / ... / again / regret / through / Iman's car..." It ends mid-sentence on "Iman's car...", no end card, no CTA. Tied back to the title ("She always regrets it...") |

## Cut data
Source: `measure/7694300980669598998.cuts.json` (HyperFrames `measure cuts`, v0.9.72, 25 fps).
- The tool lists **28 cut events**, 29 raw shots. Ten of those (4.64-5.4 s and 12.36-13.12 s) are fragments of the two whiteout flashes. Counting each flash as one transition gives **20 edit points and 21 shots** (18 hard or jump cuts, 2 flash transitions).
- Average shot **1.31 s**, median **1.24 s**, longest hold **2.44 s** (19.24-21.68, the quiet "Rhode lip balm" beat). Shortest real shot 0.4 s (18.84-19.24).
- Raw-tool numbers for comparison: average 1.0 s over 29 shots. Use the 21-shot numbers.
- Pace is fast and steady: about 1 edit every 1.4 s, never a hold above 2.5 s. Speaker changes drive most cuts (woman, Iman, woman, Iman), a standard two-person shot/reverse-shot, but every cut is placed on a new caption word.
- Cut density does not slow at the end. The last scene is the longest per shot (about 2 s) because the joke is the twist, not the pace.

## Caption style
- Font: bold neo-grotesque sans (Helvetica/Inter feel), mixed case, ending punctuation kept ("hair band.", "not mine?", "Uhmm.."). Small for a TikTok caption: about 4 percent of the frame height. Light drop shadow only. No box, no outline, no emoji.
- Position: **centre of the frame, over the chest/lower face**, about 50 percent down. Not the usual bottom third, which TikTok's UI covers. The static title line lives in the black letterbox bar at the top (about 8 percent down).
- Timing: **short phrases of 1-3 words**, each lasting 0.5-1.0 s, swapped hard (no animation, no pop, no bounce). They read as a word-by-word rhythm because the phrases are so short. Lines break on the comedic beat ("That is / not mine?", "No hair band / in sight.").
- Emphasis: **white by default, yellow on the speaker who is bluffing or hesitating**. Yellow lines seen: "My mum's obviously.", "What?", "Uhmm..", "checked around, but..", "Yeah it's..", "It's... Uhm..". All are Iman's nervous or lying lines. The woman and his confident lines ("Congratulations! I'm proud.") stay white. So the colour is not "loud word", it is "this is the guilty tell". Trailing dots (.. or ...) are used for the stalling.
- Title line: white, same font, one weight, never animated, gone at the first flash.

## Motion graphics
- Almost none. No stickers, no arrows, no zooms. The only effects are two **whiteout flash transitions** with film-grain streaks, one **lens-flare scene** (real sun, not an overlay), and a **colour-to-black-and-white switch** on the last scene.
- The letterbox: the picture sits in a 4:3 band and the black bars are used for the title and for TikTok UI clearance.

## Sound, music, silence
- Dialogue-only "original sound". Level stays continuous at about -14 to -27 dB RMS with no silent gap above 0.15 s (silencedetect at -40 dB found none), so every beat is carried by voice and room tone.
- Level spikes at the cuts (for example +10 dB at 4.6 s on the first flash), which suggests a short whoosh or hit on the flashes. I could not listen to it, so this is read from the RMS curve only.
- Reaction beats are quieter (-22 to -27 dB at 3.5-4.5 s and 24-26 s), so the "silence beat" is a drop in level, not true silence.

## Framing and camera
- Two phones or a phone and a dash/handheld camera facing each person in turn, shot from chest height, selfie distance. Faces fill about 60 percent of the picture and sit in the upper-middle, with the caption landing on the chest below them.
- Four different locations/lightings in 29 s (dark car, sunny convertible, flare, black and white) keep the repetition of the gag fresh.
- Handheld, imperfect framing (the woman's head leaves the frame at 6-8 s) is left in. It reads as real footage.

## Ending
- No CTA, no end card, no loop line. The final caption "Iman's car..." is cut off mid-thought in B&W, which sets up the title's "regrets" and makes rewatching likely (the viewer wants to hear the sentence again).

## Steal for ZAB (techniques, not content)
1. **Static setup line in the letterbox.** Put the first-frame promise ("It's not what it looks like..." type: a line that sets up a lie or a gap) in a black bar above the picture, un-animated, for the first 4-5 s. For ZAB: a line like "Day 12. The agent sent the email. I did not read it." on iPhone footage cropped to 4:3 inside the 9:16 frame.
2. **Caption colour = emotional state, not loudness.** White for normal speech, one yellow for the moments the founder is bluffing, stalling or caught ("Uhm.." "it's fine.."). One rule for the whole series, so viewers learn to read yellow as the nervous tell. It suits the comedy of nerves.
3. **Centre-chest caption, 1-3 words, hard swap.** Break lines on the comic beat rather than on grammar, keep punctuation and trailing dots, no animation. Cheap to build in HyperFrames and it stays out of TikTok's bottom UI.
4. **Flash-to-next-scene transition.** A 0.5-0.8 s whiteout with a small audio hit moves between sales calls or locations and resets the viewer's attention. Use it only at scene changes, twice at most in 30 s.
5. **Cut on every new caption word, and never hold over 2.5 s.** Average 1.3 s per shot. For ZAB: cut between the founder's face, the screen and the phone call on each beat. Leave one longer 2 s hold for the punchline or the nervous silence.
6. **Last-scene style change plus cutoff ending.** Switch the final beat to black and white (or any one visual change) and end on an unfinished sentence that links back to the title. For ZAB: end the "N days left" episode on the next day's number or an unanswered call.
