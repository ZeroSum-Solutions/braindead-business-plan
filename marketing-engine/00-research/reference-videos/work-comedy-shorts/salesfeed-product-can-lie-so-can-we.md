# If product can lie about it so can we (SaaS sales rep, "We don't have that feature" / "It's on the roadmap")

Study only. Local and private. Techniques, not content.

## Source and real metadata
- URL: https://www.tiktok.com/@salesfeed/video/7441695696979381560
- Creator: salesfeed. Platform: TikTok. Form: short. Bucket: work-comedy-shorts.
- yt-dlp `.info.json` (pulled 2026-11-20): views 146,600; likes 4,232; comments 80; reposts 1,509;
  uploaded 2024-11-26; duration 16 s (16.35 s measured).
- Like rate 2.89%. Repost rate 1.03%. Creator median views 2,232.5 (from the pick brief, not re-checked),
  so outlier_x = 65.7.
- File: 576x1024 HEVC (TikTok served only a 540p rendition), 30 fps, AAC audio.
- Track: "original sound" (artist field: "ellouise's overlays"). Description: "If product can lie about it so can we
  #saassales #accountexecutive #techsaleslife #techlife #startuplife".
- Media: `/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/00-research/reference-videos/media/7441695696979381560.mp4`

## Check against the pick brief
The brief says "a deadpan caption and a quick cut". Measured: 2 cuts, 3 shots, none quick (6.8 s, 6.3 s, 3.3 s). The
"quick" part is the whole video length (16 s), not the cut rhythm. The cut is a hard cut into a different look, not a
snappy match cut. The joke is three beats: quoted line on screen, a long talking-head ramble, a costume-reveal punchline,
and a return to the desk for a sheepish smile.

## Hook (0 to 3 s)
- On-screen words (top of frame, frame 1 to about 4.6 s): "We don't have that feature" (in quote marks).
- Visual: man in a cap and glasses in a gaming/office room (dark triangle acoustic foam wall, arcade signs, neon
  purple), grey polo, hand rubbing his chin, smirking, then gesturing. He is already mid-thought on frame 1.
- The caption is the premise: the viewer sees a sales rep voicing the line a customer hears. The smirk and chin rub
  say "I am about to rationalise". No spoken hook is confirmed (no transcript).

## Structure, beat by beat (read from 2 fps and 5 to 10 fps frame sheets)
| Time | Beat |
|---|---|
| 0.0 to 4.6 | Caption "We don't have that feature" on screen. He grins, chin rub, waves a hand, starts explaining with open hands |
| 4.6 to 6.8 | Caption gone. He keeps talking to camera, two-hand gestures, glances off left (thinking up the spin) |
| 6.83 | HARD CUT (change score 54) to a different clip: black studio, new outfit (grey vest over maroon tee), soft yellow-white outline glow around him, small sparkles |
| 6.8 to 7.7 | Head tilted, eyes closed, serene "hero pose", vest closed, only fragments of the shirt text show ("on / dm") |
| 7.7 to 8.4 | Hands pull the vest open like a reveal: shirt reads "It's on the roadmap" |
| 8.4 to 13.1 | Holds the reveal: eyes open, head straightens, smug closed-mouth smile at the lens, glow and sparkles stay |
| 13.10 | HARD CUT (change score 59) back to the original desk setup, tighter on his chest and hands (hands clasped, watch visible) |
| 13.1 to 16.3 | Glances off left, a sheepish wince, ends on a small grin at the lens. Loops back to the start look |

## Cut data (HyperFrames `measure cuts`)
- JSON: `/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/00-research/reference-videos/measure/7441695696979381560.cuts.json`
- Cuts: 2 (at 6.833 s, frame 205, change 54.2; at 13.100 s, frame 393, change 59.3). No false cuts listed.
- Shots: 3 = 6.83 s, 6.27 s, 3.25 s. Average 5.45 s. Median 6.27 s. Longest hold 6.83 s.
- Both cuts are hard cuts with no transition, no flash and no whoosh in the frames. They change the whole look
  (room, outfit, lighting, framing), so each cut is a "scene change", not a continuity cut.
- Shot 3 is framed tighter than shot 1 (head about 18% of frame height versus about 13%), a built-in punch-in feel
  from the cut itself.

## Caption style
- Text: "We don't have that feature" with typographic quote marks, sentence case, no end punctuation.
- Look: white, condensed bold sans (Oswald or Bebas-like TikTok "Classic" caption look), thin dark edge/shadow for
  legibility over the busy foam wall. Text width is about 90% of the frame.
- Position: top third (about 16 to 19% from top), a single centred line. It overlaps the cap brim in some frames
  because he leans up into it, which is a small flaw, not a design choice.
- Behaviour: one static phrase, on from frame 1 to about 4.6 s, then removed (a hard off, no fade). No word-by-word
  reveal, no colour or size emphasis, no animation.
- There is no second caption for "It's on the roadmap". The joke is carried by the physical prop (the shirt), so the
  punchline needs no text.

## Motion graphics
- One overlay effect on shot 2 only: a soft glowing outline cut around the subject plus drifting sparkle dots
  (the "ellouise's overlays" pack named in the track field). It makes a plain studio clip read as a divine reveal.
- Background in shot 2 is a dark hex-panel wall with a floor edge, so the subject was cut out or shot on dark.
- No zooms, stickers, arrows, lower-thirds or transitions.

## Sound
- Audio present the whole time. Mean about -18.5 dB, peak -5.2 dB. No silent gaps of 0.3 s or more at -35 dB.
- Labelled "original sound", so it is most likely the creator's own recording of speech and/or a reused
  overlay sound. I could not confirm words by ear and the watch script returned "none available" (captions missing,
  `--no-whisper`). Treat spoken content and music as unconfirmed.
- Steady level across both cuts suggests one continuous audio bed under all three shots (no sound change at the cuts
  measured by level).

## Framing and camera
- 9:16, locked phone shots, eye-level, subject centre. No handheld move.
- Shot 1: medium close, head at the top third, hands in the lower frame: lots of hand gesture. Real room with
  colour and depth (neon, foam wall) so the talking-head is not a flat wall.
- Shot 2: closer, head crops at the top edge, torso fills the lower half so the shirt text is large and readable on
  a phone. The reveal is staged inside the frame (hands open the vest).
- Shot 3: tighter on hands and chest than shot 1; wrist watch and ring visible. Reads as a different take of
  the same set.

## Ending and CTA
No CTA, no end card, no on-screen text at the end. It ends on a held sheepish grin that matches the first frame
closely, so the loop restarts into the same expression. Hashtags and the description carry discovery.

## Steal for ZAB (techniques on our footage, not their content)
1. Quote caption as the setup. Open on frame 1 with a quoted line a customer or an agent would say
   ("It's only a small bug", "The agents did that on their own") in 1 line, top third, white bold condensed,
   and let our face react under it. Remove it with a hard off at about 4 to 5 s, once the viewer has read it.
2. Visual punchline with a prop, not a caption. Write the real punchline on a physical object in the room (a
   tee, a sticky note, the whiteboard, the monitor) and reveal it on camera, so the text is part of the footage and
   needs no overlay.
3. Hard cut to a different look for the payoff. Shoot the payoff in a different spot or outfit, hard cut to it at
   about 40% of the runtime (6.8 s of 16 s), hold 6 s, then hard cut back to the desk setup. No transition needed.
4. Return shot as the sting. Cut back to the original framing for the last 3 s and end on a small reaction to the
   lens (a grin, a wince). It lets the viewer rewatch and gives a clean "N days left" end frame if a counter sits there.
5. One cheap glow for the "founder claim" moment. A soft outline glow and a few sparkles over a cut-out clip
   marks a boast or a fake promise. Use it only on the one beat where we are lying or overselling, so it reads as
   a signal. (Build with HyperFrames or CapCut overlays; no paid tools.)
6. Keep the middle talking-head real. Let the first 6 s be an unscripted-sounding ramble with big hand gestures
   in a lived-in room (colour, depth) so the cut to the reveal feels like a jump from "spin" to "truth".
7. Keep a 15 to 16 s ceiling for the daily post. Three shots, two cuts, no b-roll is enough for 65x reach here.
