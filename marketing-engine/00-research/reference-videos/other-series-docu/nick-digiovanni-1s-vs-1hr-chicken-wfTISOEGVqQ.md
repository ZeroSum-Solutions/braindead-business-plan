# Nick DiGiovanni - "1 Second vs 1 Hour Chicken" (YouTube Short)

Study only. Local and private. Techniques are reusable; the content, footage, graphics and the third-party reaction cutout are not.
Rights line: input = third-party YouTube Short, source = youtube.com via yt-dlp, licence = none (study copy, never republished). Key frames are small stills kept on the local machine only (git-ignored, never committed). The full video is in `../media/wfTISOEGVqQ.mp4` (git-ignored).

## Source and real metadata (yt-dlp `info.json`, fetched 2026-11-19)
| Field | Value |
|---|---|
| URL | https://www.youtube.com/watch?v=wfTISOEGVqQ |
| Creator | Nick DiGiovanni |
| Uploaded | 2026-09-11 |
| Duration | 29 s (29.10 s video, 29.11 s audio) |
| Views / likes / comments | 139,381,463 / 1,664,823 / 6,800 (at fetch time; the brief said 139,376,122 / 1,664,819) |
| Like rate | 1.19 % of views (1,664,823 / 139,381,463) |
| Creator median views | 24,000,000 from the brief, not re-checked here (about 5.8x) |
| Post text | "#chicken #challenge #viral" (hashtags only) |
| File | 608x1080 (9:16 vertical master), AV1, 30 fps (29.97) |
| Loudness | -13.5 LUFS integrated, loudness range 3.1 LU (loud and very even) |

Transcript: none. YouTube captions returned HTTP 429 on every try (4 attempts across languages and a sleep flag); Whisper was not used (rule). The video has no burned-in captions either, so the spoken words are unknown. Everything below that depends on speech is marked as inferred from the visuals.

Tools: yt-dlp, ffmpeg scene detection at 0.3 / 0.2 / 0.15, `silencedetect`, `ebur128`, 1 fps contact sheet, 8-frame sheets at chosen timestamps, frames read by eye.

## Verdict in one line
A four-step escalation (1 s, 1 min, 10 min, 1 hr) where one persistent four-icon progress bar at the top of the frame tells the whole story, so the cut can stay fast and the viewer never gets lost. The same four-shot mini-loop (wide setup, cook, hero close-up, verdict) repeats at four time values.

## Hook, 0-3 s
- Words: not known (no captions). Nick faces the lens, mouth moving, raw breaded drumstick on tongs above a pan of oil. Inferred: he states the challenge.
- Visual: shot 1 (0-2.5 s) is a centered wide with him, the chicken held up at left and the oil pan in the bottom third. A first icon (a drumstick-shaped "1s" token) pops in at about 0.3 s together with three greyed-out empty slots. So the viewer sees "four things will happen" before any action. At 1.5-2.0 s the "1s" icon enlarges near his hand as the chicken goes into the oil, then at 2.5 s a hard cut to a close-up of the 1-second result (pale, gummy, raw-looking batter). Action, payoff, escalation all start inside 3 s.

## Structure, beat by beat
Timestamps from scene detection (cuts at 0.15 threshold), checked by eye on the first nine.
| Time | Beat | Shot and HUD |
|---|---|---|
| 0.0-2.5 | Setup + hook | Wide, Nick centered, chicken on tongs. HUD: 4 slots appear, "1s" active (tan). Icon pops large at the hand, then docks at slot 1 |
| 2.5-4.0 | Tier 1 result (1 s) | Close-up of pale, raw-looking chicken in hand. HUD "1s" still tan |
| 4.0-6.1 | Tier 2 setup (1 min) | Back to the wide. "1s" turns red (= fail, done), "1 MIN" appears. At about 5.5 s a big "1 MIN" icon drops in the middle of an empty pan shot (bubbling oil) then docks |
| 6.1-9.9 | Tier 2 result | Golden close-up in hand (6.1-7.9), then cutting board knife shot (7.9-9.9). "1 MIN" turns tan |
| 9.9-12.5 | Tier 2 verdict | Cut-open drumstick, raw pink inside. "1 MIN" red (fail). At about 12.0-12.5 s a shouting reaction cutout (a celebrity-chef meme face) is masked inside the hole of the cut-open piece for about 0.5 s: the one gag in the video |
| 12.5-14.6 | Tier 3 setup (10 min) | Wide again, tongs stirring. "10 MIN" appears (white, then tan) |
| 14.6-16.2 | Tier 3 result | Hand-held golden drumstick |
| 16.2-19.1 | Sauce | Red sauce pour in two beats |
| 19.1-20.4 | Sauce product shot | Bottle label held to camera (a brand placement, held a full beat) |
| 20.4-22.0 | Tier 3 verdict | Nick bites (20.4-20.95), bitten cross-section shows cooked white meat (20.95-22.0). "10 MIN" turns green (= pass). Only green icon in the video |
| 22.0-24.5 | Tier 4 setup (1 hr) | Wide + hard-bubbling pan. "1 HR" slot appears (black). A large "1 HR" icon floats at his forehead before docking |
| 24.5-26.1 | Tier 4 result | Close-up of black, charred drumstick |
| 26.1-29.1 | Tier 4 verdict | Nick bites it (reaction face), then two shots of the burnt cross-section. Ends on a held, un-captioned close-up |

Four tiers, each with a repeating 4-shot grammar: wide setup, cook, hero close-up, verdict (cut-open or bite). The grammar never changes, only the numbers. The viewer learns it in tier 1 and the tiers 2-4 pay off faster.

## Shot count and rhythm
- Hard cuts: 13 at threshold 0.3, 16 at 0.2 and 0.15. Counted at 0.15: **17 shots in 29.1 s, average 1.71 s, median 1.8 s**. Treat 17 as a floor: tier 4 has pan-to-pan matching cuts that score low (22-24 s shows no detected cut but a different framing), and the last two detected cuts (26.73, 26.99) are very close and may be one shot with a lighting change.
- Shot lengths (s): 2.50, 1.47, 2.17, 1.80, 1.97, 2.60, 2.14, 1.57, 2.84, 1.33, 0.57, 1.03, 2.50, 1.60, 0.63, 0.27, 2.10.
- Pattern: a steady 1.5-2.8 s for setup and result shots, then speed bursts at the verdict beats (0.57 s and 1.03 s at 20.4-22 s; 0.63 s and 0.27 s at 26-27 s). The cut speeds up where the payoff lands, then the last shot holds 2.1 s.
- Every shot is a motion shot (tongs lowering, knife drawing, pour, bite). There is no static talking shot longer than 2.5 s.

## Caption style
- No burned-in captions or subtitles at any point. The only text is the HUD icons. This is a counter-example to the heavy-caption style: the escalation HUD does the job of captions (it carries time, state and progress), and the speech is not needed to follow it.
- HUD text: "1s", "1 MIN", "10 MIN", "1 HR" in white, heavy, italic condensed caps with a dark outline, sitting on a drumstick-shaped icon. Number big, unit small below (for MIN and HR). 
- States by colour: grey ghost (not started) -> tan (in progress) -> red (failed) -> green (passed) -> black (the burnt, last tier). Colour is read in under 0.3 s.
- Position: a single row at the very top, about 5-8 % from the top edge, four slots across the width, inside the safe area. Never moves or covers the subject.

## Motion graphics
- Pop-and-dock: when a tier starts, its icon appears big at the point of action (hand, pan, forehead) for about 0.5-1 s, then shrinks and docks into its slot in the top row. It ties the number to the action (about 1-1.5 s per tier).
- Persistent top-row HUD for the full length (about 29 s). New slot "fills" as the tier starts.
- Colour-state change on the verdict (tan -> red/green) is the "ding" for the payoff.
- One 0.5 s meme overlay (face cutout masked into the cut-open hole) used as a reaction gag at the first failure, not repeated.
- No transitions beyond hard cuts. No zooms or shakes detected at this scale. Everything else is the real action.

## Sound
- Loudness is -13.5 LUFS integrated with a loudness range of only 3.1 LU: loud and flat for the whole 29 s, no quiet gaps (no silence at -35 dB longer than 0.15 s).
- Content (inferred from the visuals, not heard): his voice, frying sizzle and bite sounds. We cannot confirm whether any music is under it. Treat as "dense, never silent, sound effects carry the verdict".

## Framing and camera
- 9:16 vertical. The set is a bright, clean home kitchen with a soft, blurred background.
- Two frames alternate: (a) a centered wide with his face just above the pan and the object at the left, face top-third; (b) macro close-ups of the object held in his hand against a blurred torso. The cut-open and bite shots are the hero close-ups.
- Camera appears fixed on a tripod in (a) and handheld or very close in (b). Shallow depth of field on every close-up, so the object is the subject and the face is a soft backdrop.
- Same object in the same hand position every tier, so tier-to-tier comparison is automatic.

## Ending and CTA
- No CTA, no end card, no text, no logo. It stops on a held burnt cross-section close-up (2.1 s).
- The first frame is a wide with the pan and the last frame is a close-up of the object, so it loops only loosely. The "what does 1 hour taste like?" payoff is the hook for the replay.
- The sauce bottle shown for a full beat (19.1-20.4 s) is a brand placement inside the content.

## Steal for ZAB (founder countdown series, real phone footage, comedy of nerves)
1. **The four-slot progress bar.** Build a top-row HUD of the same shape: "Day 1 / Day 7 / Day 30 / Day 100" (or "1 call / 10 calls / 50 calls") with ghost slots from frame 0. The bar tells the viewer where the video is going in 0.3 s and replaces captions for narrative.
2. **Colour-state payoff.** Reuse the grey -> tan -> red/green logic as the nerves meter: grey (not started) -> amber (in progress) -> red (it went badly) -> green (it worked). Change the colour on the beat the result lands, not before.
3. **Pop-and-dock icons.** Each step's token first appears large on the action (the phone, the door, the hand) for under a second, then shrinks to its slot. Motion Designer can build this as one reusable 12-frame animation.
4. **The 4-shot loop per tier.** Wide setup, action, hero close-up, verdict. With phone footage: wide of the founder, the attempt, a close-up of the phone or face, then the verdict reaction. Same grammar each step, so the viewer is never lost and every step pays off faster.
5. **Speed up at the payoff.** Keep setup and result shots at 1.5-2.5 s, drop the verdict beats to 0.3-1.0 s, then hold the last shot about 2 s. Matches the shaky, fast "comedy of nerves" rhythm without losing clarity.
6. **One gag per video, not one per step.** The only meme overlay is half a second at the first failure. Allow one such reaction cutout (our own founder face, never someone else's) at the worst moment, and keep everything else real.
7. **Caption-free is allowed when a HUD tells the story.** If the founder is mid-motion and the HUD is clear, skip burned-in subtitles. Use captions only where the HUD is silent. Test both.
8. **Do not copy**: the food, the chef, the sauce placement, the third-party reaction cutout, or the exact icon shape.

## Key frames (tracked, 405 px wide, each under 40 KB)
Folder: `nick-digiovanni-1s-vs-1hr-chicken-wfTISOEGVqQ-frames/`
- `00_00s.jpg` hook wide, before the HUD appears
- `01_50s.jpg` hook with the "1s" icon popped at the hand
- `05_50s.jpg` tier 2: a big "1 MIN" icon centered on the pan before docking
- `09_95s.jpg` tier 2 verdict: cut-open raw
- `12_20s.jpg` the one meme overlay inside the cut-open piece
- `16_30s.jpg` tier 3: sauce pour with three icons docked
- `22_00s.jpg` tier 4 setup: full four-slot HUD (red, red, green, black)
- `28_80s.jpg` last frame: burnt cross-section

## Gaps and caveats
- No transcript and no burned-in captions: spoken words and whether music exists are unknown.
- Shot count is a floor (17); a few low-score matching cuts in tier 4 are likely missed.
- Creator median views is from the brief, not re-checked.
