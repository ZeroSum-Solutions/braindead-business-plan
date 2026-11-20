# Corporate Natalie: "What should we do????" (YouTube Short)

Study only. Private. Techniques, not content. Media stays in `media/` (git-ignored); only small key frames are tracked.

## Source and real metadata (yt-dlp info.json, pulled 2026-11-19)
- URL: https://www.youtube.com/watch?v=_VpDYEZMuns
- Title: "What should we do???? #pregnant #comedy #friendship #besties #pregnancyreveal"
- Channel: Corporate Natalie, 82,600 subscribers
- Views 828,323, likes 24,832 (3.0%), comments 112. Uploaded 2026-07-31. Duration 54 s.
- Best file available: 480x854, 30 fps, vertical 9:16 (yt-dlp format 697+140; no larger file was offered). Local file: `media/VpDYEZMuns.mp4`.
- Transcript: YouTube auto-captions returned HTTP 429 on three tries, so there is no caption file. Dialogue below is read from the burned-in captions in the frames (sampled every 1.5 s, so line times are within about 1.5 s). Sound claims come from ffmpeg `volumedetect` and `silencedetect`, not from listening. No Whisper was used.
- Key frames (8): `../frames/other-comedy-story-VpDYEZMuns/k1..k8`.

## Format in one line
A 54 s sitcom scene built as shot / reverse-shot between two locations, where one persistent title card sets the premise and two caption colours tell you who is talking.

## Hook, first 3 s
- Visual: two-shot of a couple on a sofa, close, both smiling at camera (k1). The white title box already sits at the top: "Telling your single friend you're pregnant". At 1.83 s the first cut jumps to the friend, mid-scream, eyes wide, mouth open (k2).
- Words: "We have some big news" (0-1.8 s), then "we're pregnant!!" (about 1.8-3 s), then "What?!" (about 3-4 s).
- Why it works: the title delivers the whole premise before any dialogue, so no setup time. The reveal lands at 1.83 s and the reaction face is the thumbnail. The viewer is already inside the scene.

## Structure, beat by beat (times approximate; shot cuts are measured)
| Time | Beat | Edit |
|---|---|---|
| 0.0-1.8 | Couple announces "big news" | One two-shot, held |
| 1.8-8.0 | Friend's overreaction: "we're pregnant!!", "What?!", "Oh my god", holds the test, "What are we gonna do?" | One long 6.1 s shot, the longest in the video. A silent pause (3.6-4.8 s) sits inside it while she studies the test |
| 8.0-12.3 | Couple confused ("Wait what do you mean? I don't get it"), friend: "I won't tell anyone about this", couple: "No Natalie" | Cuts every 0.4-1.1 s |
| 12.3-19.4 | Friend spirals: "Trying?!", "Oh my- ugh", "Did you- UGH"; couple: "It was not here" | Cuts 1.5-2 s apart |
| 19.4-27 | Physical gag: friend drops the test, "OH MY GOD EW", "There's pee on that"; couple: "Yes I peed on that"; "Have you told your mom??" "Ya our moms are thrilled!!" | Wider shot (standing, bending); cuts 2-3 s apart then speeds up |
| 27-33 | Role flip: couple says "I kinda expected you to be a little more excited"; friend: "we're gonna be hunkered down here with the baby", "We're not going to the bars anytime soon" | Slower, 2.5-3.2 s shots; deadpan |
| 32.8-36.8 | Escalation: "I already hate it", "I can't even look at this", "I'm sick" | Fastest cluster: 8 cuts in about 4 s, shots 0.4-0.7 s |
| 36.8-46 | Absurd complaints: "Is pregnancy contagious??", "I seriously feel nauseous", "You're acting like a child", "We were supposed to go to Uruguay", "Natalie you've never mentioned Uruguay", "in your life" | 0.6-2.5 s shots |
| 46-51.6 | Friend demands "can you please make it still??", "I don't want to deliver at"... | Medium pace |
| 51.6-54 | Button: friend holds the test, "Aubrey can I pull you for a chat for a second??", then extreme close-up "Ya that's my husband", then a blurry whip of window and sweater | Final shot is a handheld lurch; last 1.9 s is silent |

The comic engine is a reversal: the announcer becomes the one who needs comfort, and each beat adds a new selfish complaint (a "rule of escalating pettiness"). The ending line answers a running question with a non-sequitur.

## Shot count and rhythm (ffmpeg select='gt(scene,0.3)')
- 36 cuts, 37 shots over 54 s. Average shot 1.46 s, median 1.24 s, shortest 0.40 s, longest 6.14 s.
- 14 of 37 shots are under 1.0 s. Cuts at 0.15 sensitivity add 6 more, all inside shots (camera moves), not new cuts.
- Cut times (s): 1.83, 7.97, 9.80, 10.57, 11.17, 12.30, 14.23, 15.70, 16.13, 17.67, 18.13, 19.37, 22.53, 24.70, 25.40, 26.77, 27.23, 28.47, 29.57, 32.80, 33.33, 33.93, 34.33, 35.03, 35.60, 36.77, 39.27, 40.53, 41.10, 41.97, 42.57, 43.87, 46.03, 47.80, 49.20, 51.63.
- Pattern: one slow establishing hold (0-8 s) so the premise lands, then cut-on-line-change, ping-pong between the two locations; the cut rate climbs toward each emotional peak and relaxes on the deadpan beats.
- Cuts land on the speaker change, not mid-line. Reaction shots (silent face) are the shortest.

## Captions
- Burned in, phrase level (1-2 lines, about 3-7 words), not word by word. No pop-in animation or karaoke highlight seen.
- Position: lower third, about 77% down the frame (y about 660 of 854), centred. Small (about 4% of frame width per line), bold sans-serif, sentence case, with a dark drop shadow/thin edge. Casual punctuation ("??", "!!", "UGH", "OH MY GOD EW" in caps for peaks).
- Colour codes the speaker: yellow = the couple, white = the friend. This lets one frame carry two voices without name labels (k1 yellow, k2 white).
- Persistent title card: white rounded rectangle, black bold sans, two lines, top of frame (about 15-25% down). Same text for all 54 s. It never animates.

## Motion graphics
- None beyond the two text layers. No transitions, zooms, stickers, emoji, sound-effect captions or progress bars. The edit is hard cuts only. Interest comes from performance and cutting.
- One in-camera "effect": a handheld whip and blur at the very end (k8) as the camera is moved, acting as a transition-out.

## Sound
- Dialogue-led. Mean volume -21.9 dB, peak 0 dB (loud, close mic).
- `silencedetect` (-35 dB, min 0.3 s) finds only seven short gaps (0.33-0.64 s) plus a final 1.9 s silent tail. A continuous music bed would not drop below -35 dB, so there is almost certainly no music. Quiet gaps are timed as "beats" for reactions (3.6-4.8 s, 14.5-15.0 s, 42.0-42.4 s).
- Ending: the video stops on silence plus blur, no outro music or sting.

## Framing and camera
- Vertical 9:16, handheld phone, eye level, locked or near-locked.
- Two clean sets: couple in front of a window and an olive plant; friend in front of a bookshelf. Different backgrounds make the "who is talking" read instant and let the cut act as the conversation.
- Mostly tight to medium shots; faces fill the frame (k2, k3, k7). One wider shot for the physical gag (standing, bending over the sofa).
- Same title and caption safe area across both locations, so the overlays never jump.

## Ending / CTA
- No spoken or on-screen CTA. No "follow" card. The ending is a joke button plus a blurred whip, then silence. Retention is driven by the last-line payoff (and likely rewatch/loop).
- Description: hashtags only.

## Steal for ZAB (Zero Sum daily founder countdown, real phone footage, comedy of nerves)
1. **Persistent premise card.** Put one fixed white-box title in the top 20% for the whole clip (e.g. "Day 52 until launch: telling the team the demo is tomorrow"). No intro; the premise is on screen at frame 0. Motion Designer: static, never animated, same font and box on every episode of the series.
2. **Speaker colour-coding for captions.** Founder = one colour, the "voice of the nerves" or the agent = another (white vs yellow here). Gives a two-voice joke from a single phone take. Video Editor: phrase captions, 1-2 lines, lower third at about 77% down, 3-7 words, caps only for the peak words.
3. **Cut on the line change; speed up toward the panic.** Hold one 5-6 s opening shot, then ping-pong cuts that shrink from about 2 s to 0.4-0.7 s in the last third (8 cuts in 4 s), then relax. Maps to a nerves escalation: calm start, mounting dread.
4. **Reaction beat of silence inside a shot.** A 1 s quiet face pause before the line gets the laugh. Do not cover it with music; cut hard around it.
5. **No music, hard cuts only.** Real room tone and dialogue match the "real phone footage" brief and avoid music licensing. Add a sound effect only if it is a joke.
6. **Reversal ending with a non-sequitur button, then silence.** End on the unexpected last line plus a handheld lurch/blur, not a CTA card. For the countdown, close each episode on the day number or a small absurd detail and let the silence run about 1.5 s. Put the CTA in the comment or caption, not the cut.
