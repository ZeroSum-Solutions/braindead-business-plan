# Alex Cattoni: "Genius Instagram Strategy" (sticker inserts + karaoke pill captions on a casual talking head)

Study only. Local and private. Media is in `media/` (git-ignored). Techniques are copied, content is not.

## Source and real metadata (yt-dlp `.info.json`, pulled 2026-11-20)
| Field | Value |
|---|---|
| URL | https://www.youtube.com/shorts/3McCkdRMEig |
| Creator | Alex Cattoni (YouTube Short), channel followers 430,000 |
| Views / likes / comments | 133,439 / 251 / 6 |
| Upload date | 2026-07-10 |
| Duration | 59 s (59.15 s file), 608x1080, 30 fps, AV1 + Opus source |
| Creator median views | 2,100 (from the pick brief, not re-checked) |
| outlier_x | 63.5 (133,439 / 2,100) |
| Bucket | caption-motion |

**Read these flags before copying anything.**
- Like rate is 0.19 percent and there are 6 comments on 133k views. That is far below normal, so the reach is probably paid or pushed, not earned. Her median is tiny, so 63.5x is inflated.
- It is a **paid partner post**: the description reads "Use code ALEX for your first month of Manychat Pro free! #manychatpartner". The whole script is a Manychat pitch and the end card is the sponsor offer.
- So: study the **craft** (captions, inserts, framing). Do not treat the view count as proof the format works.

## Hook (0-3 s)
- Words: not captioned. The title card replaces the speech captions for the first 3 s, and I have no transcript (no YouTube captions, `--no-whisper`). From the first caption after the title, the line runs on: "...for testing your hooks and offers for free, from someone who has literally wasted tens of thousands of dollars on funnels that don't work." So the first beat is a promise ("genius", a free test method) plus a credibility confession (wasted money).
- Visual: she is seated in a **wider frame** than the rest of the video (jeans, chair and desk edge visible), leaning toward the phone with a huge open-mouth smile, holding a small black object (a clicker or lipstick) at chest height. Hand and face move at once. She is already in motion on frame 1.
- Title card, top-left: "GENIUS" in huge magenta serif display caps, with "INSTAGRAM STRATEGY" under it in white condensed sans caps. No box, no plate, just a drop of shadow. It stays 0-3.0 s, then goes, and the speech captions take the same zone.
- Hook trick: **the widest, most energetic frame is the first one.** The next shot (5.7 s) is a tighter crop, so the video starts "loose and excited" and settles "close and talking".

## Structure, beat by beat (times from 2 fps contact sheets and 30 fps strips)
| Time | Beat | On screen |
|---|---|---|
| 0.0-3.0 | Hook + title | Wide frame, magenta "GENIUS / INSTAGRAM STRATEGY" title top-left, no speech caption |
| 3.0-5.7 | Promise | Speech captions start: "for testing your hooks", "and offers for free" |
| 5.73 | Jump cut | Tighter crop, same pose; lower-third captions continue |
| 5.7-11.0 | Credibility | "from someone who has literally wasted tens of thousands of dollars on funnels that don't work" |
| 11.07 | Jump cut | Same crop, new pose. **Screenshot card 1** pops in at ~11.0 (landing page for a free masterclass), held to ~13.8 on "I'm hosting a masterclass later this month and before I spend all this time..." |
| ~16.0-20.5 | **Sticker stack** | Pops in on the spoken word: laptop emoji (~16.0, "landing page"), envelope (~17.5, "follow-up emails"), shuffle-arrows tile (~18.5, "funnel"), money-bag (~19.5, "running paid"). All four sit in a row at chest height; they all clear at ~20.5 |
| 20.70 | Jump cut | New pose, same crop. "I instead used Manychat first" |
| ~21.0-23.8 | Brand sticker | White Manychat "m" glyph, top-left of her chest, tilted, while she says the brand name |
| 24-28.7 | Method | "to gauge interest and build a hungry waitlist of email subscribers before I had even set a date" |
| 28.77 / 28.93 | Double jump cut | Two cuts 5 frames apart (a 0.17 s sliver) that reset the pose before the proof line |
| ~29.0-32.5 | **Screenshot card 2** | Instagram post "Free Masterclass ... COMMENT 'RETAINER' BELOW" with the comment thread beside it. VO: "In just a few hours, this post got over 200 comments" |
| 32.57 | Jump cut + card swap | Stats card ("211 sends / 205 unique contacts / 83 emails / 0 phones") appears at ~32.5, held to ~34.0. VO: "80 email sign-ups for free" |
| 34.50 | Jump cut | Card clears. "I then used Manychat to automatically follow up these hot leads and ask the number one challenge that I could help them solve on the masterclass" |
| ~39.5-43.5 | **Screenshot card 3** | Flow-step card "Send Message #11, 81 sent, 100% delivered, 93.8% opened, 0% clicked" with the question text |
| 43.80 | Jump cut | Card clears, framing returns to the neutral crop. "Manychat makes it so freaking easy to test new offers, build your email list for free and monetize your social following, even if you have a tiny audience" |
| 53.83 | Jump cut + CTA slate | Sponsor end card appears ~0.1 s after the cut and holds to the end (about 5.3 s): "GET 30 DAYS FREE AT MANYCHAT.COM" in white bold caps, with a magenta serif pill "WITH CODE "ALEX"". Speech captions stop; she keeps talking over it |

## Cut data
Source: `measure/3McCkdRMEig.cuts.json` (HyperFrames `measure cuts`, v0.9.72).
- Tool-reported cuts: **9** at 5.73, 11.07, 20.70, 28.77, 28.93, 32.57, 34.50, 43.80, 53.83 s. That gives **10 shots**.
- Shot lengths (s): 5.73, 5.33, 9.63, 8.07, **0.17**, 3.63, 1.93, 9.30, 10.03, 5.32.
- Average shot **5.91 s**, median **5.53 s**, **longest hold 10.03 s** (43.80-53.83). Without the 0.17 s sliver, the average is 6.5 s.
- The tool marks the 34.5-43.8 and 43.8-53.8 shots as "continues: 4", meaning four card or caption changes inside one shot. Those are graphics, not camera cuts.
- Check against frames: every reported cut is a **jump cut on a single take** (same background, slightly different head and hand position, about 1.0-1.1x crop change on a few). I found no extra punch-ins that the tool missed. The one visible zoom step is the first cut (wide to tight at 5.73 s).
- Graphics cadence: a new sticker, card or caption state lands about every 1-3 s. The pill caption changes every 0.5-1.5 s.
- Takeaway: **a cut every ~6 s plus a sticker or card every ~3 s.** The cuts are small pose resets. The inserts carry the energy.

## Caption style
Two systems, in two zones, never mixed.
1. **Speech captions (top, just below the title zone, about 16% from the top; not at the bottom).** A **dark rounded pill** (near-black, about 70 percent opacity, tight padding) behind **white editorial serif text**, a Times/Playfair-feel condensed serif at roughly 30 px on 1080 wide, sentence case, commas and full stops kept, centre-aligned. 1-4 words per pill, about 3 on average. **Karaoke-style word highlight**: the word being spoken is full white, words not yet said are dimmed grey, and some words are bolder. The pill resizes to the phrase and the whole phrase swaps at the next chunk, so it is phrase-by-phrase with a word-level sweep. No emoji, no colour on keywords.
2. **Title and CTA cards (also top).** Magenta serif display caps ("GENIUS") with a white condensed sans caps subline at the start. At the end, white heavy-sans caps ("GET 30 DAYS FREE AT MANYCHAT.COM") stacked above a **magenta rounded-rectangle pill with white serif caps** ("WITH CODE "ALEX""). The magenta is the one accent colour of the whole video and matches the pink art on her wall.
- Safe zone: speech captions sit above her forehead (top 15-20%), the stickers sit at chest height at the left/right edges, and her face (centre third) is never covered. Screenshot cards take the lower 30% and overlap her chest and hands only.
- Why top: it keeps the lower half free for the sticker and card inserts, so captions and inserts never fight.

## Motion graphics (the craft worth studying)
- **Pop-in sticker stack.** Four emoji-style 3D stickers (laptop, envelope, shuffle arrows, money bag) pop in one by one, on the spoken word, at about 1 s spacing. Each lands in a fixed slot in a row at chest height, so the row builds like a list. The laptop is slightly rotated and shadowed so it reads as a physical object, not a flat icon. They hold and clear together.
- **Brand letter sticker.** The white Manychat "m" glyph pops in, tilted about 10 degrees, at the exact word "Manychat". One logo, one beat.
- **Screenshot cards as evidence.** Three real-UI screenshots (landing page, Instagram post + comments, stats panel, flow-step stats) slide up from the lower third as a white card with a soft shadow, held 2.5-4 s, then clear on the next jump cut. They are proof, matched to the number she says ("over 200 comments", "80 email sign-ups", "81 sent, 93.8% opened").
- **Cards clear on the cut.** Inserts leave at a jump cut (cut 4, 7 and 8), so the cut hides the exit.
- **Title card at the very start**, replacing the caption zone, so the hook has a "headline" and no speech caption is needed.
- **CTA slate** as a magenta pill, last 5 s.
- Not seen: speed ramps, zooms on the inserts, sound-reactive motion, transitions. It is flat, clean, fast.

## Sound, music, silence
- Integrated loudness -25.5 LUFS (a quiet mix), loudness range 5.4 LU. This is a normal single-mic talking voice with no big dynamics.
- I could not separate a music bed or SFX with the free tools in this pass, and I did not listen. Treat music and SFX as **not determined**.
- Transcript: YouTube had no captions to pull, and the watch skill with `--no-whisper` returned none. The words above come from the burned-in captions.

## Framing and camera
- Vertical phone-style frame, 608x1080, handheld-feel but locked: she sits at a desk in a coloured studio (black wall, pink art, plants), head in the upper-middle third, **close to the lens** after the first 5.7 s so her face is large. Green top against a dark wall gives high contrast.
- Eye line is on the lens, with big hand gestures and head tilts. Eyebrows, glances and smiles do the "cuts" within each shot.
- A prop in her hand at chest height (small black object) stays in every shot. It anchors the sticker row because stickers land just beside it.
- One zoom step: the wide hook frame, then the tight frame for the other 53 s.

## Ending and CTA
- Sponsor CTA slate (code + URL) from 53.9 s to the end, 5.3 s. It is the longest-held graphic in the video. Speech continues over it with no captions. There is no end title echo, no loop line.
- It is a plain commercial close. For ZAB the transferable idea is the **CTA in a single colour pill** held for the last 5 s over a live face, not the sponsor structure.

## Steal for ZAB (techniques, applied to our footage)
1. **Title card in place of captions for the first 3 s.** Put "DAY 47 / 47 DAYS LEFT" as a huge serif word (accent colour) with a small white sans subline, top-left, over a high-energy first frame. Start speech captions when the title leaves, in the same zone. Our iPhone footage already has headroom.
2. **Dark-pill, serif, karaoke captions at the top 16%.** Near-black pill, white serif, spoken word at full white and the rest grey, 3 words per chunk. Keeps the bottom free for stickers and cards and reads as "editorial", not "meme". One accent colour only, kept for the title and CTA.
3. **Sticker stack on the spoken noun.** When the founder lists things ("landing page, emails, ads, a cold call"), pop one sticker per word in a row at chest height, about 1 s apart, then clear them all on the next jump cut. Build it once as a HyperFrames component (position, pop, clear) and reuse it for the "what I did today" list.
4. **Evidence cards for real numbers.** For "3 calls booked", "0 sales", "$0 in the account", show the actual dashboard screenshot as a white card at the lower third, 2.5-4 s, in sync with the number. Real UI beats animated text for trust, and our product is real software.
5. **Clear inserts on the jump cut.** Plan the cut and the exit together, so no exit animation is needed. One take, a pose reset every ~6 s, a graphic every ~3 s.
6. **Wide-open hook frame, then tighten.** Start one step wider than the rest, with the loosest body language ("I'm about to call a stranger"), then cut to a tight crop for the rest. The first 5 s signal "casual and real", the rest is intimate.
7. (Caution) Do not copy the 0.17 s double cut or the sponsor slate. And do not assume the reach came from the format: likes and comments suggest it did not.

## Artefacts
- Media: `/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/00-research/reference-videos/media/3McCkdRMEig.mp4`
- Cuts JSON: `/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/00-research/reference-videos/measure/3McCkdRMEig.cuts.json`
- Poster: `/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/00-research/reference-videos/gallery/3McCkdRMEig.jpg` (frame at 0.9 s, title card over the wide hook frame)
- Preview: `/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/00-research/reference-videos/gallery/3McCkdRMEig.preview.mp4` (whole 59 s, 540x960, h264+aac, 7.3 MB)
