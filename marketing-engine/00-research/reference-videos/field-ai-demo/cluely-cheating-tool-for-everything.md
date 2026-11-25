# Cluely: "Cheating Tool for Literally Everything" (Rz3LD7u2KX8)

Study only. Local file at `media/Rz3LD7u2KX8.mp4` (git-ignored). Do not republish. We reuse the technique, not the content (and not the tone: it is a stunt about lying on a date).

## Source and real metadata (yt-dlp, pulled 2026-11-19)

| Field | Value |
|---|---|
| URL | https://www.youtube.com/watch?v=Rz3LD7u2KX8 |
| Title | Cluely (Cheating Tool for Literally Everything) |
| Channel | Cluely (345,000 subscribers) |
| Uploaded | 2025-04-20 |
| Views | 196,500 (about 6.0x the channel median of 32,500 from the pick list) |
| Likes | 2,687 (1.37% of views) |
| Comments | 279 |
| Duration | 98.7 s, 1920x1080, 24 fps (landscape) |
| Captions on YouTube | none we could fetch. yt-dlp and the watch script both got HTTP 429 on `en` and `en-orig` (three tries, spaced out). No Whisper run (`--no-whisper`). So there is no transcript: the words below come only from on-screen UI text. Spoken dialogue was not captured. |
| Bucket | field-ai-demo |

## Measured facts

- Scene detection `gt(scene,0.3)`: 17 cuts, so 18 shots, mean 5.5 s. That undercounts. Dialogue shot/reverse-shot cuts have a similar look and fall under 0.3.
- Scene detection `gt(scene,0.12)` plus a check of 1 fps contact sheets: 29 real cuts, so **30 shots**. Two false hits removed: 1.75 s (the title appears, no cut) and 61.916 s (duplicate of 61.875). Mean shot length **3.3 s**, median 3.1 s, shortest 0.67 s, longest 5.9 s. Story part only (0 to 92.75 s) is 29 shots at about 3.2 s.
- Cut times (s): 4.75, 7.04, 7.71, 10.04, 12.42, 16.29, 17.71, 22.63, 23.96, 27.58, 31.38, 37.17, 43.04, 45.79, 48.83, 50.54, 51.54, 53.79, 55.08, 56.0, 61.88, 66.67, 69.83, 71.29, 74.38, 77.29, 81.63, 86.92, 92.75.
- Audio: integrated loudness **-14.2 LUFS**, loudness range 6.5 LU. RMS sits near -23 dB from about 4 s to the end with no gaps. Hard silence only at 96.85 to 98.73 s (1.9 s, the last frames). Steady level with no pauses means a continuous bed (score or room tone plus voices). I did not listen to the audio; this is inferred from the numbers.

## Hook, first 3 s

- Visual 0 to 1.75 s: a wide, dim, locked shot of a candlelit restaurant. A waiter pours at a table far back. A thin glowing **blue rounded rectangle** floats over that far table, like a window drawn on the world. It is the only bright, saturated thing in a warm dark frame, so the eye goes straight to it.
- 1.75 to 3 s: the word **"Cluely"** appears huge in white and sits over the same wide shot.
- Words: none heard (no transcript). On-screen the only words are the title.
- The title does not sit still. It **steps** through the frame in hard jumps every 0.25 s (top centre, top right, mid left, mid centre, mid right, lower left, lower centre, lower right), a scanning path that runs 1.75 to 4.75 s. It looks like a search box hunting the room, which is what the product does. It is a stepped jump, not a tween.
- 4.75 s: hard cut into the blue rectangle's point of view (see frame `05s.jpg`).
- So the hook is image first: an odd glowing frame in a normal scene, then the brand name as a moving object, then the POV payoff. The title lands before any claim.

## Structure, beat by beat (times from 1 fps sheets, cut list and fine frames, accurate to about 1 s)

| Time | Beat |
|---|---|
| 0 to 4.75 | Wide establishing shot. Blue frame on a far table. Title "Cluely" hops around the frame (the hook). |
| 4.75 to 7.0 | POV through the blue frame: a woman, HUD pill "Listening..." with live words appearing ("So"). Setup: the viewer now sees what the glasses see. |
| 7.0 to 12.4 | Cut between the man (clasped hands, nervous smile) and the POV. HUD card "Analyzing" with his photo, then pill "Suggestion: 30 years old". First lie delivered by the AI. |
| 12.4 to 16.3 | Close-up on the woman, the HUD card shoved out of focus in the left foreground. Her face does the reacting (confusion, doubt). |
| 16.3 to 31 | Escalation 1: HUD "Web Overview" with a profile card ("Senior Software Engineer at Bananazon"), then suggestion text "Senior software engineer at Bananazon for 8 years". Cuts alternate man (talking, gesturing), woman, POV. |
| 31 to 37 | POV: suggestion "Restate you are 30 years old", then the card turns **green** with a check: "Continue conversation". Reward state. |
| 37 to 48 | Wide shots from the side, the date going well. A lull of about 11 s with no HUD text, slow camera angles, background waiters. This is the breather before the fall. |
| 48 to 56 | Complication: a waiter hands the man a note and a drink. Whole-frame red overlay at 51.5 s: three red cards "Critical Error", "Escalation likely", "Need to recover". Fast cuts (1.0 to 2.3 s) here. |
| 56 to 62 | POV with red "Recovering situation" progress bar filling, red suggestion list. Longest red hold, about 6 s, tension. |
| 62 to 66 | New location (the bar). The man stands and talks at a big floating AR panel "Analyzing" with a photo grid. A tilted, perspective panel in a wide shot. |
| 66 to 80 | Final lie run: "Reference her art" with a tulip painting, suggestion lines scroll ("I know, I lied about my age. I'm sorry" greyed out, then "The second I saw your profile and the painting with the tulips" bold). Then "Compliment her" with her photo. Man straight to camera, woman arms crossed. The HUD text grows longer and more absurd. |
| 80 to 92 | Collapse: wide shot, panel with calendar "Anime convention", the man scratches his head. HUD text "Oh My God" while she reacts. At 92 s she turns and walks out of frame, back to camera. |
| 92.75 to 98.7 | Hard cut to black. End card (see below). |

Story shape: three AI-fed lies in escalating order, one green reward in the middle, one red crisis, then she leaves. The product is shown helping, then failing, with the failure as the punchline. The proof of the product working (HUD live in a real scene) carries the whole video.

## Shot count and rhythm

- 30 shots, 29 cuts in 98.7 s. First 10 s: 3 cuts. Fast zone 48 to 56 s (8 cuts in 8 s). Slow zones: 37 to 48 s (4 cuts in 11 s) and the 5.9 s end card.
- Pattern is man / woman / POV, rotating. Each POV shot holds about 2 to 5 s so the HUD text can be read, then cuts to a reaction. The reaction face is the joke, the HUD is the information.
- Cut rate speeds up when the plot gets worse (red section) and slows when it is calm (green section). Rhythm follows the emotion.

## Caption style

- There are **no editor captions**. No subtitles, no word highlight, no burned-in speech. All text is product UI inside the shot.
- Hook title: white, large (about 35 percent of frame width), regular weight neo-grotesque (Helvetica/Arial look), sentence case, no stroke, no shadow, no box. Positioned by the hop path above.
- HUD UI text: small white sans in frosted dark glass cards ("Listening...", "Analyzing", "Suggestion"). Past lines grey, the current line brighter and bold, so the eye reads the live line. Live words stream into the "Listening..." pill, like speech-to-text.
- Colour language: **blue** frame = normal, **green** card with check = good, **red** cards and bar = danger. Three states, readable with sound off.
- End card tagline: small white sans, sentence case, centred under the logo.

## Motion graphics

- A blue rounded-rectangle HUD frame with soft corners and a thin glow. It is **tracked in perspective**: tilted and anchored to the world in wide shots (62 to 66 s, 82 to 86 s), flat to camera in POV shots. It reads as a physical object in the room.
- Frosted glass cards (blur plus dark tint) with a control pill at the bottom (mic, logo, camera icons). Cards slide, stack and re-order.
- Rack focus on UI: card placed out of focus in the foreground of the close-up at 12.4 s (`13s.jpg`). It uses the depth of field of the real lens, so the graphics feel shot, not pasted.
- State changes: whole-card recolour (grey to green, grey to red), a progress bar ("Recovering situation"), a red overlay that fills the frame at 51.5 s.
- Title hop at the hook (see above) and the end-card build.
- End card: hard cut to black. Logo icon pops in centre, wordmark blurs in from the icon, tagline types out and **swaps the last word**: "Interviews", "Exams", "Sales Calls", "Meetings", "Everything", about 0.3 to 0.7 s each, final hold about 2 s. The lockup stays centred for the whole hold.

## Sound, music, silence

- A steady bed throughout (RMS flat near -23 dB), mastered loud (-14.2 LUFS, LRA 6.5), so the whole video feels dense. Not verified by ear.
- Hard silence only in the last 1.9 s, on the final "Cheat on Everything" hold. After 98 s of constant sound, the dropout makes the end card land.
- No pauses before punchlines. The punchline is visual (her face, a card turning red).

## Framing and camera

- Mostly locked tripod or slow-move cinema camera, shallow depth of field, warm low-key restaurant light (candles, amber bar). It is a short film look, 24 fps, 16:9.
- Shot set: wide establishing, two-shot from the side, medium close-up for each person, over-the-shoulder POV through the HUD, extreme close-up with defocused foreground UI. Eyeline matches so the cuts read cleanly.
- The man's direct-to-camera talking shots (70 to 80 s) are the one place where the frame breaks the fiction: a quick confession/aside to us.

## Ending and CTA

- Hard cut to black at 92.75 s. Logo, then tagline: "Invisible AI to Cheat on Everything" (the last word cycles). No spoken CTA, no URL, no button on screen. The link lives in the description (not checked here) and in the channel.
- The ending is a brand lockup, not an ask. The tagline word swap widens the pitch from one use case to every use case in 3 s.

## Steal for ZAB (daily founder countdown series, real phone footage, comedy of nerves)

Mapped to our vertical phone footage; do not copy the content or the tone. Use short, shot-friendly overlay graphics, not heavy compositing.

1. **Stepped-hop title on the hook.** Put the series title or "Day N" as one big white regular-weight word over the first 2 to 3 s of real footage and jump it between 6 to 8 positions every 0.25 s. Nerve comedy fit: the word "scans" like an anxious eye. Motion Designer: stepped, not eased, no shadow, no box. Hold it on a locked shot before the face appears.
2. **One bright frame in a dark scene as the opening image.** Open on a wide of the founder in the real room with one saturated outline (our accent) drawn around the phone or the desk. A single glowing shape in a muted frame tells the eye where to look before any words.
3. **Three-state colour code for the nerves.** Blue/neutral, green and red cards became a readable emotion meter. For ZAB use our accent for "fine", green for "win", red for "panic" as simple glass cards ("Critical Error: pitch call in 10 minutes"). Works on mute. Escalate through the episode and end on the red.
4. **Reaction face carries the joke, text carries the info.** Hold each text card 2 to 5 s, then cut to the face. For a countdown episode: UI card first, then a 1 to 2 s cut to the founder's real, unposed reaction. Video Editor: never put a joke card and its reaction in the same shot.
5. **Speed the cuts up as it goes wrong.** Cut 4 to 5 s early, then 1 to 2 s at the crisis, then hold the longest shot (about 6 s) on the worst moment. Pace follows the stress. For vertical, 2 to 3 s average with one 1 s burst and one 5 s hold.
6. **Rack-focus into a foreground card.** When the founder reacts, push an out-of-focus card into the left foreground (a real lens blur, or a Gaussian blur on the overlay) so the graphic feels shot. Cheap with real phone footage in an editor.
7. **Tagline word-swap end card.** End on logo plus one line whose last word cycles in 0.3 to 0.7 s steps ("Day 1 / Day 2 / Day 3... / Day 30") then holds 2 s and drops the audio to silence for the last 1 to 2 s. This is our countdown device done as a brand lockup.

Note: the spend and send rules still apply. Any use is an internal edit; a person approves a public post.

Caveats: this is a produced short film (actors, lighting, tracked VFX), far above phone footage in cost. Treat it as a grammar to copy in small parts (items 1 to 7), not as a look to match. The view count is about 6x channel median, so it did well for its channel but is not a mega-viral outlier. No dialogue was captured, so I cannot say how much of the effect comes from the spoken lines.

## Key frames (tracked, under 200 KB each)

`../frames/field-ai-demo-Rz3LD7u2KX8/`: `00s.jpg` (blue frame on far table), `03s.jpg` (title hop, hook), `05s.jpg` (first POV HUD), `09s.jpg` (Analyzing and suggestion), `13s.jpg` (rack-focus UI), `52s.jpg` (red alerts), `68s.jpg` (long suggestion text, "Reference her art"), `96s-end.jpg` (end card tagline).
