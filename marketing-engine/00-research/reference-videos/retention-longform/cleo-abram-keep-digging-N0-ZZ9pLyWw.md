# What If You Just Keep Digging? (Cleo Abram, Huge If True)

Study only. Local and private. Media: `media/N0-ZZ9pLyWw.mp4` (git-ignored). Techniques, not content.

## Source and real metadata (yt-dlp, pulled 2026-11-20)
- URL: https://www.youtube.com/watch?v=N0-ZZ9pLyWw
- Creator: Cleo Abram (channel "Cleo Abram", show "Huge If True")
- Uploaded 2024-11-18. Downloaded stream 10:29 (628.9 s), 1280x720, 23.976 fps (720p cap for long-form)
- Views 13,740,496, likes 179,458 (1.31%), comments 5,600 (yt-dlp counts at pull time)
- Creator median views 3,700,000 (from the pick brief, not re-checked), so outlier_x = 3.7
- Chapters are in the info.json: 13 chapters, each phrased as a question ("What happens in the mantle?", "Why is the Earth hot?", "Um, the magnetic field switches direction??").
- Note: the description lists two more chapters ("What don't we know?" 10:52, "Subscribe" 11:33) past the 10:29 stream we downloaded. The file we hold is the shorter cut. Cut data below is for this file.
- Transcript: not available. YouTube captions returned HTTP 429 on two tries and Whisper was off, so this is frames, chapters, cut data and loudness only. Spoken words are not quoted; the hook words come from the description, not from the audio.

## Cut data (HyperFrames `measure cuts`, saved at `measure/N0-ZZ9pLyWw.cuts.json`)
- 189 hard cuts, 190 shots over 628.85 s. About 18.0 cuts per minute overall.
- Average shot 3.31 s. Median 2.13 s. Longest hold 27.57 s (84.2 to 111.7 s, the depth ladder: one continuous scroll down the ground, labels pop in). Next: 21.15 s (428.6 to 449.8 s, magma-ocean freeze animation), 13.22 s (194 to 207 s), 12.97 s (571.7 to 584.6 s), 12.56 s (281.7 to 294.2 s).
- 50 shots are under 1 s. Most are animation beats (arrows, labels, a flash) or 3 to 6 frame bursts, not new camera setups.
- No shot is flagged as returning to an earlier setup (`continues` = 0), and `not_cuts` is empty. The edit alternates fixed "Cleo at desk" shots with fresh animation scenes. The desk setup is a constant frame (same bookcase, same red tee, same lighting), so it works as the home base.
- Cuts per minute, by 60 s bucket: 0-60 s 38, 60-120 s 16, 120-180 s 24, 180-240 s 11, 240-300 s 20, 300-360 s 13, 360-420 s 13, 420-480 s 13, 480-540 s 14, 540-600 s 17, 600-629 s 10.
- Rhythm rule: front-load. The first minute has 38 cuts (3x the middle). After that the pace drops to 11 to 24 per minute and the length of the shot follows the idea: long holds for a continuous animated descent, a flurry of 3 to 8 cuts for a gag or a reveal (11.6 to 14.1 s, 44.7 to 53.2 s).

## Hook (0 to 6 s)
- Visual: no logo, no title card. 0 to 0.92 s Cleo at her desk, medium shot, already mid-sentence, skeptical brow, one hand flicks out as if posing a puzzle. Hard cut at 0.918 s to a cartoon cross-section of Earth: a blue drill pod sits in a hole under the crust with the mantle and the bright core below. It holds 3.2 s while she keeps talking (voice-over). Hard cut at 4.087 s to a real photo of a rusted, bolted cap on a borehole in a patch of debris (the real hole). Next cut at 6.089 s.
- Words: not captured (no transcript). The description opens "Have you ever thought, 'what if I just dug a really really deep hole?'", and the chapter is titled "What if you dug a hole to Earth's core?", so that is the question the voice asks.
- Why it works: the face is moving on frame 0 (no dead air), the question is the whole premise, and the cartoon cut at 0.9 s answers "show me" before she finishes her breath. The real photo at 4 s tells the viewer this is not just a cartoon. The three pictures in 6 s set the contract: host, toy model, proof.
- Real strip checked frame by frame: `measure frames --range 0,3` (12 frames). Frames 1 to 4 (0 to 0.79 s) are all Cleo, frames 5 to 12 (1.08 to 2.96 s) are the animation with a slow drip of dirt at the bottom of the pod.

## Structure beat by beat (chapters from info.json, cuts from the tool)
| Time | Beat | What the picture does |
|---|---|---|
| 0:00 | Hook: dig to the core | Cleo, cartoon drill, real capped borehole (above). |
| 0:06 to 1:05 | Build the game | Side-on animation. A depth marker (green dot, "1.4 KM", "5.3 KM", "8.8 KM", "11.6 KM") drops past a Mariana Trench cut-away (11 KM) and Mt. Everest (8.8 KM) so the scale lands without a number lecture. Black-and-white archive clip of drillers (framed on black bars) at about 0:30. Then a USA vs USSR flag race: "10 M / 0 M", "95 M", "163 M", "182 M / 781 M", "3,562 M", "10,186 M". The flag race is a joke about a space race, but down. |
| 0:44 to 0:53 | Gag flurry | Lime kinetic text "WHAT'S REALLY GOING ON?" with a hand-drawn white arrow pointing at the pod (44.7 s). Earth half-shell zoom out. A 1959-style "JOURNEY TO THE CENTER OF THE EARTH" title card (at about 47 to 49 s). Pixel-art stage with dinosaur bones and a UFO while a tiny red-shirted Cleo figure digs with a pickaxe. 11 cuts in 9 s. |
| 1:05 | What happens when I start digging? | Live-action Cleo is cut into the cartoon: a hand-cut figure of her standing in a hole, arms over her head (stop-motion style). A "DROP" lever on the pod. Depth ladder at 84 to 112 s (the 27 s hold): continuous scroll, each landmark pops with name + country in small caps (Kamioka Observatory 1,000 M, Sanford Lab 1,478 M, China's nuclear command bunker 2,000 M, Veryovkina Cave 2,212 M, Tautona 3,891 M, Kola 12,262 M). Vertical red thermometer on the right edge with a lime depth counter. |
| 2:25 | The deepest hole | Documentary insert: highlighted paper text with a yellow marker, black and white driller footage. Cleo on camera reacts. "THE MANTLE" title in flame-textured heavy type on black. |
| 3:03 to 3:45 | The mantle | Pod passes the Moho (labelled "MOHOROVICIC DISCONTINUITY", 93 KM). Arrows show convection loops over the map. Cleo explains to camera between cartoons. |
| 3:45 | Why is the Earth hot? | Red rock sphere and compression arrows (young Earth). Then a screen-share style card: cream background, two dark-teal bordered webcam frames (Cleo and an expert) side by side, then the expert full frame with a pill lower-third ("DR. MEGAN NEWCOMBE, GEOLOGIST AND VOLCANOLOGIST, UMD"). |
| 4:38 | Old ideas of the inside | Old portrait paintings (Halley, Newton) in a rounded frame with a hand-drawn formula next to a sphere diagram. Dark, desaturated, ink-on-paper look. |
| 5:06 | How do we know? | Sphere with seismic rays, P wave vs S wave lab block diagram, then "S WAVE SHADOW" label on the globe. Spare, diagram-first. |
| 5:59 to 7:13 | The core and the magnetic field | Pod crawls sideways in hot yellow at "4,400 C". Field lines drawn with blue and red lines. Geologic time chart zoomed to magnetic stripes at the seafloor. Expert split screen again. |
| 7:13 to 8:53 | Why is Earth in layers? | Long one: planet of molten sphere "~4.5 BILLION YEARS AGO", iron droplets (red dots, "Fe IRON" in a circle with a magnifier line) settling by gravity, then layers form. This is where the 21 s hold sits. |
| 8:53 | The center | Pod reaches the "2,936 KM" outer core and then the inner core "?" map (a dark ring with question marks). A real photo of a lab sphere (a model of the core) and the seismic sphere again. |
| 9:46 | Core spins at its own rate | Layers spinning with curved arrows, a small graph. |
| 10:05 to 10:23 | Wrap | Cleo to camera, then a short cut-away montage of the drill scenes and a tiny Cleo in a green field (cuts at 613.8, 616.2, 617.2, 618.3, 619.5 s). |
| 10:23 to 10:29 | End card | "HUGE*  *if true" with a SUBSCRIBE arrow, and a credits panel (Producer + Writer, Animator + Story Editor, Editor, Science Producer + Writer). Starts at 623.2 s, 5.7 s long. The audio fades under it. |

## Caption style (it is not a captioned video)
- No burnt-in word captions on the speech at all. Typography is only labels on the graphics, never a transcript.
- Depth/number labels: heavy sans, bright lime (about #C8FF00) numerals with a white unit and a small light-grey secondary line in smaller type ("1,000M" with "(3,280 FT)" and the place in small caps beneath). Always placed beside the thing it labels, never in a fixed bar. Always shown in the metric unit first, imperial second.
- Kinetic phrase: "WHAT'S REALLY GOING ON?" stacked in 4 lines, upper-case, lime with a dark drop shadow, a hand-drawn white arrow, placed in the empty side of the frame.
- Section titles: "THE MANTLE" is giant upper-case with a flame texture and scale push. The expert lower-third is a rounded pill, dark-teal fill, light text, cream card background.
- Brand colour set: lime + dark teal + cream + a warm orange/yellow/red for heat. The lime is the same as the "HUGE*" wordmark, so every number is also a brand mark.

## Motion graphics
- Flat 2D, hand-drawn look, one running hero: a blue drill pod. It is a character (a little dirt drips from the pod, it "lands" with a bump) so the viewer has someone to follow for 10 minutes.
- Every scale idea is shown as a vertical scroll with a counter: ground, Mariana Trench, Everest, the mine, Kola, Moho, mantle, core. The pod never leaves the centre line, the world moves. The thermometer at the right edge goes from cool to red as depth rises, a second signal besides the counter.
- Comparison races (USA 182 M vs USSR 10,186 M) use national flags on a flat bar and a fast counter, a clear "who is ahead" in 1 s.
- Archive and documents (b&w driller footage, highlighted PDF line, old portraits, a real core model, a real seismogram sim with "Simulated with AxiSEM3D" credit) are the only "real" pictures, always framed in a rounded rectangle or on black bars, so the real/cartoon line stays obvious.
- Live-action Cleo is cut out and dropped into the cartoon several times (hole, pixel stage, field), a tiny avatar of the host in the world.
- Movie-title card gag ("JOURNEY TO THE CENTER OF THE EARTH", gold serif on black) takes 3 s to get one laugh and a "this has been done before" reference.

## Sound, music, silence
- Not heard by me (no audio listening available). Loudness measured with ffmpeg `ebur128`: integrated -15.7 LUFS, loudness range 4.2 LU, so a loud, compressed mix with steady voice level. Sound design was not studied beyond that.
- The `silencedetect` pass (-40 dB, 0.4 s) flagged only the last 0.4 s of the file in the tail I read, so no deliberate silent beats are confirmed. Treat "silence beat" as not present in this video.

## Framing and camera
- Live action is one locked 16:9 desk shot, medium, eye level, red tee against a bookcase, a slight lean toward the lens when she asks a question. Cuts between this and the graphics happen every 5 to 20 s, so the face keeps coming back and the viewer re-attaches to a person.
- Expert interviews are shown as video-call windows (a cream background with dark-teal bordered frames, side-by-side then solo) instead of a real two-camera set, with the lower-third pill. That makes a remote Zoom-style recording look designed.
- No handheld, no punch-ins in the desk shot (the tool shows no minor scale changes). Energy comes from graphics and gestures.

## Ending / CTA
- No spoken "like and subscribe" is confirmed (no transcript). The only CTA is the visual end card at 623 s: "HUGE*", "SUBSCRIBE!" with an arrow, and the credits. Short (5.7 s), on-brand, and with the credit panel giving the animator and editor their own lines.
- The description frames the sub as "support optimistic science and tech journalism", a mission line, not a favour.

## Steal for ZAB (techniques applied to our footage, not content)
1. **Open on the face mid-thought, cut to the "model" inside 1 s.** For a "N days left" video: frame 0 = founder already talking (no logo), then at about 0.9 s hard cut to a simple graphic of the thing that is ticking (a day counter, a bank balance bar, the agent that has to make the first sale) held 3 s while the voice carries on, then a real proof cut (a real screenshot, a real email, the actual iPhone view) at about 4 s. Host, model, proof, in 6 s.
2. **One hero object that moves down a scale.** Pick a single marker (a lime dot with a number) and scroll the world past it: days left, dollars to first sale, calls made. Keep it on the centre line, put a side thermometer that fills red as time runs out. It is the same trick as the drill, so one asset carries the whole episode.
3. **Lime numeral + white unit + grey small line labels.** Use one heavy sans, one bright brand colour for the number only, the unit in white, the context in small caps below it. Lets us label a clip (real figures only, never invented) without word-by-word captions. Put it next to the thing, not in a fixed bar.
4. **Cut density by idea, not by clock.** Open with 35 to 40 cuts in the first minute (hook, gag, first proof). After that, hold a continuous 12 to 27 s shot only when something keeps changing inside it (a scrolling list, a call timer), and break into a 5 to 11 cut flurry for a gag or a reveal. Plan the length of each shot from the idea, then cut.
5. **The reference gag card.** A 3 s, full-frame fake title card (gold serif on black) to name a trope the viewer knows ("Cold-calling: the movie") gets a laugh and resets attention at the point where an explainer would sag. Do one per episode.
6. **Frame the real stuff, leave the made-up stuff flat.** Real footage (a call recording, a real dashboard) goes in a rounded frame or on black bars, the graphics stay flat 2D with one colour set. The viewer can always tell what is real. For a "built in public" channel that is a trust signal.
7. **Fake video-call frames for any second voice.** A cream card with dark-teal bordered windows and a pill lower-third makes a bad Zoom recording look intended. Use it for the first sales call replies or an advisor.
8. **End card in 6 s, brand wordmark + subscribe arrow + credits.** Cheap to build, a good place to name the agent roles as credits (the agents are the "crew").

## Files
- Poster: `gallery/N0-ZZ9pLyWw.jpg` (frame at 1.6 s, the cartoon drill under the crust, 960 wide, 44.8 KB).
- Preview: `gallery/N0-ZZ9pLyWw.preview.mp4` (0 to 60 s: the 38-cut opening with the hook, depth race, "WHAT'S REALLY GOING ON?", the movie-title gag; 960x540 h264 + aac, 6.5 MB).
- Cuts JSON: `measure/N0-ZZ9pLyWw.cuts.json`.
- Media and info.json: `media/N0-ZZ9pLyWw.mp4`, `media/N0-ZZ9pLyWw.info.json`.
