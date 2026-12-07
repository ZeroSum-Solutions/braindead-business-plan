# Anna Akana - "Hearing voices #standupcomdey #comedy" (YouTube Short)

Study only. Local and private. Techniques are reusable; the content, script, footage and graphics are not.
Rights line: input = third-party YouTube Short, source = youtube.com via yt-dlp, licence = none (study copy, never republished). Key frames are small stills kept on the local machine only (git-ignored, never committed). The full video is in `../media/` (git-ignored).

Content note: the joke is built on a dark personal subject (family loss, self-harm voices). We take the editing method only. ZAB must not copy the topic; our comedy is nerves and awkward moments.

## Source and real metadata (yt-dlp `info.json`, fetched 2026-11-19)
| Field | Value |
|---|---|
| URL | https://www.youtube.com/watch?v=1fg_b-cun3Y |
| Creator | Anna Akana (2.8M subscribers) |
| Uploaded | 2024-01-26 |
| Duration | 30 s |
| Views / likes / comments | 1,999,446 / 134,493 / 815 (at fetch time; the brief said 1,999,443) |
| Like rate | 6.7 % of views (134,493 / 1,999,446) |
| Creator median views | 55,000 from the brief, not re-checked here (about 36x) |
| Best file | 608x1080, VP9, 24 fps (true 9:16 vertical master; 1080p tall) |
| Post description | empty (title and hashtags only) |

Transcript: none. YouTube captions returned HTTP 429 on three tries and the watch script found no captions; Whisper was not used (rule). The burned-in captions are the transcript, read from frames (see beats).

Tools: yt-dlp, ffmpeg scene detection at 0.3 / 0.15 / 0.1 / 0.06 / 0.02, `silencedetect`, `volumedetect`, per-second loudness, contact sheets at 1 fps and 2 fps, individual frames read by eye.

## Verdict in one line
One locked, continuous shot of a live stand-up set, reframed to 9:16, with a hard-to-ignore burned-in caption doing all the editing work. Zero hard cuts. This is the control case: what a Short looks like when performance and caption timing carry it.

## Hook, 0-3 s
- Words (caption, phrase 1 and 2): a first-person claim about a lifelong "irrational fear", then the specific reason ("Since my sister...") arrives at 2 s. A stated stake plus a personal reveal inside 3 s.
- Visual: she is mid-motion at frame 0 (walking into position, mic at mouth, looking off to camera left). By 1 s she has stopped and faces the lens. The stool and drink at left give the stage a real-place feel.
- Caption is on screen from frame 0. There is no title card, no intro, no logo, no "wait for it".
- What makes it work: the first sentence is a complete, specific, emotionally loaded statement. The viewer wants the "why", and it lands at 2 s.

## Structure, beat by beat (timestamps from 2 fps contact sheet, +/- 0.5 s)
| Time | Caption phrase (as shown) | Beat |
|---|---|---|
| 0.0-2.0 | "I have had this irrational fear" | Hook: states the fear |
| 2.0-3.5 | "Since my sister committed su!cide" | Reason, censored spelling on the loaded word |
| 3.5-4.5 | "That I'm destined" | Fear spelled out |
| 4.5-5.5 | "To follow" | continues |
| 5.5-7.0 | "In her footsteps" | Setup complete |
| 7.0-7.5 | "When I was 20" | Time anchor (shortest card, 0.5 s) |
| 7.5-9.5 | "I started hearing a voice" | Turn 1: the voice |
| 9.5-11.0 | "It was this one voice" | narrowing |
| 11.0-12.5 | "This one man" | Misdirect: the voice has a gender and a character |
| 12.5-14.0 | "And he would say" | Pre-punch breath |
| 14.0-15.0 and 17.0-18.5 | "K!ll yourself" (censored) | The dark line, said twice (a repeated bit) |
| 15.0-16.5 and 18.5-20.5 | "I'll show you how" | The voice's escalation, also repeated |
| 20.5-22.5 | "And even when they're not real" | Pivot: she steps back from the story and generalises |
| 22.5-23.5 | "They still" | Last setup word, 1 s |
| 23.5-28.0 | "MANSPLAIN" | Punchline, one big word held 4.5 s |
| 28.0-30.0 | (no caption) | Tail: laughter and applause, then end |

Shape: stakes (0-7) -> time jump (7) -> reveal of the voice (7.5-12.5) -> repeated escalating bit (14-20) -> pivot (20.5-22.5) -> one-word twist (23.5). The twist re-frames the dark setup as a joke about a different thing, so it is a misdirect-then-flip structure. 23.5 s of setup, 4.5 s of payoff.

## Shot count and cut rhythm (measured)
- Scene detection, whole frame: 0 events at 0.3, 0.15, 0.1, 0.06. Only 19 tiny events at 0.02, nearly all caption changes. Top-half crop (caption excluded) at 0.06: still 0 events.
- Shots: 1. Average shot length 30 s. There are no jump cuts, no punch-ins, no B-roll, no reaction cutaways, no zoom pushes.
- Reframing: the 9:16 crop slowly drifts. The stool starts at the left edge (0 s), slides toward the centre-left by 12 s and stays there. The wide stage shot is cropped to vertical and the crop follows her as she moves. It reads as a locked camera.
- The rhythm comes from the captions instead: 17 caption cards in 28 s, about 1.6 s per card (range 0.5 s to 4.5 s). Card changes are the "cuts" for the viewer.
- Audio rhythm: silence gaps (below -40 dB) of 0.4-1.2 s at 5.7, 8.5, 10.6, 11.9, 13.3, 14.7, 16.0, 17.7, 19.2, 21.7, 22.9 s. Her pauses are long and deliberate. The gaps are not trimmed out.

## Caption style
- Burned in by the creator, not YouTube's own captions.
- Font: heavy geometric sans, bold italic, ALL CAPS (looks like a Lexend / Poppins class face). Size is large: a 3-word line spans about 60 % of frame width. The punchline word is about 1.5x bigger and spans about 90 %.
- Colour: two-tone, bright yellow and white, with a thin dark outline or shadow for legibility over the dark stage and her pink outfit.
- Position: centred, about 55-65 % down the frame, over her torso. Not the bottom 15 %, so it is clear of the YouTube Shorts UI.
- Lines: 1-3 lines, 1-4 words per card. Phrase-level cards, not full sentences and not single words (except the punchline).
- Emphasis: words inside one card flip between yellow and white. Sampled frames show no stable "sweep" rule (it is not a simple left-to-right karaoke), so read it as per-word colour toggling that keeps the eye moving on a static card. The punchline word is all yellow.
- Censoring: sensitive words are spelled with a "!" in place of a vowel inside the caption itself. This keeps the clip monetisable and recommendable while the spoken word stays clear.
- The caption is gone for the last 2 s (laughter tail).

## Motion graphics
- None. No icons, stickers, arrows, sound effects overlays, progress bars or lower thirds.
- The only "graphic" is the caption, which pops in per phrase. No visible slide or scale animation between cards at 2 fps sampling (hard swap).

## Sound, music, silence
- Audio is her mic plus the room. No music bed, no sound design, no riser or stinger. Clean stereo Opus.
- Loudness: mean about -28.6 dB, peak -6.5 dB. Speech per-second means run from about -22 to -33 dB.
- Silence is a tool: 11 gaps of 0.4-1.2 s sit between phrases. The 1 s hold before the punchline (22.9-23.6 s) lines up with the "THEY STILL" card, then the one-word payoff.
- The last 6 s stay loud at -23 to -29 dB, which is the audience reaction. Letting the laugh run under the held "MANSPLAIN" card is the payoff.

## Framing and camera
- True vertical 9:16 delivered at 608x1080. Source was a wide venue shot, cropped in post.
- Full-length figure, head at about 12 % from the top, feet visible. She fills about 75 % of frame height. A stool with a drink and a dark curtain give depth. Purple-lit rug at the bottom.
- The camera is far back with a long lens feel, so there is no handheld shake. Eye-line is to the lens or just off it.
- Performer gestures (hand on hip, open hands) supply the "movement" in place of cuts.

## Ending and CTA
- No CTA. No end card, no "follow", no handle, no loop trick.
- The ending is the punchline word held for 4.5 s plus 2 s of laughter, then a hard stop. Comment count is only 815 against 134k likes, so the clip drives likes and shares, not conversation.

## Steal for ZAB (map to our footage: daily founder countdown, real phone footage, comedy of nerves)
1. **Put the stake in the first caption and show it by 2 s.** Open on a full first-person claim, not a greeting: "Day 9 and I still have not told anyone what this is." The viewer learns the reason at 2 s, as here. Done when: caption 1 is a full sentence and the "why" shows by 2.0 s.
2. **Caption is the editor on single-take phone footage.** One locked phone shot, 1.5 s caption cards, 1-4 words each, 0.5 s minimum and one long hold for the payoff. Our Video Editor bot can build a cut rhythm from card changes with zero cuts. Done when: card count is 12-18 per 28 s clip and no card is under 0.5 s.
3. **Two-tone caption, big bold italic caps, set at 55-65 % height.** Yellow and white with a thin dark outline, centred over the torso and clear of the Shorts UI. Pair with the Motion Designer bot's caption template; punchline word at about 1.5x size. Done when: the caption survives a mid-grey phone screenshot and stays above the bottom 20 %.
4. **Hold the punchline word alone for 3-4.5 s.** For a countdown day ("Day 7 of 30"), the twist (the thing that went wrong) is one big word or number held on screen while the room noise or the founder's silent reaction plays. Done when: the final payoff card is a single item held at least 3 s.
5. **Leave the pauses in.** Keep 0.5-1.0 s gaps between lines instead of trimming to jump cuts. For comedy of nerves, a visible swallow, glance or hesitation is the joke. Our editor should only trim dead air over 1.2 s. Done when: no cut removes a pause shorter than 1.2 s.
6. **Censor sensitive or flaggable words inside the caption itself ("!" for a vowel)** and keep the spoken line. Good for any money, health or competitor word. Done when: no flagged word appears fully spelled in a burned-in card.
7. **Repeat the bit.** The dark line and its follow-up are each said twice before the pivot. A repeated line escalates with no extra footage: say the countdown line twice with a changed second card ("Day 7. Day 7 again."). Done when: the repeat uses the same caption position and a new colour pattern.

## What NOT to copy
- The topic. The comedy rests on a real-life loss and self-harm voices. ZAB humour stays on nerves, deadlines and small awkward moments.
- Zero motion graphics works for a performer with a big stage presence. A founder on a phone needs more visual change than this: pair these caption and hold techniques with a punch-in or B-roll beat every 4-6 s (see the sketch and founder breakdowns).
- The cropping needs a wide source. A phone shot already vertical will not have room to drift; use a small digital zoom instead.

## Evidence index
- Frames: `./anna-akana-hearing-voices-1fg_b-cun3Y-frames/` (8 stills at 0, 1, 2, 3, 12, 21, 24, 29.5 s, 360 px wide, about 20-26 KB each).
- Source file and info.json: `../media/1fg_b-cun3Y.mp4`, `../media/1fg_b-cun3Y.info.json` (git-ignored).
