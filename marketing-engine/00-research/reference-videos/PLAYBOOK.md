# Reference-video style playbook

Built 2026-11-19 from 24 reverse-engineered videos ([INDEX.md](INDEX.md)). Study only: the media
stays in the git-ignored `media/` folder and is never republished. We copy techniques, never
content, footage, music or words.

Who reads this: the Video Editor and Motion Designer bots, and the person who approves each cut.
Every recipe runs on Devin's real phone footage. Our own rules win over any reference:
[`05-brand/claims.md`](../../05-brand/claims.md) (nine rules, banned words) and
[`05-brand/voice.md`](../../05-brand/voice.md) (sentence case, no emoji, no exclamation marks,
hook of 7 words or fewer visible by 0.5 s, small corner day label that is never the first words).

How to read the evidence: each claim links the breakdown it comes from. Numbers (shot counts,
lengths, loudness) were measured with ffmpeg in those breakdowns. Most videos had no transcript
(YouTube returned HTTP 429, Whisper was off), so spoken words are often unknown and sound notes
come from level data, not listening. Where a breakdown says "inferred", so does this file.

Short names used below (all links go to the breakdown):
[Park](field-founder/kevin-park-saas-startup-idea-to-revenue.md),
[Timo](field-founder/founder-day-in-life-timo-nikolai.md),
[Isenberg](field-founder/isenberg-4-md-files-ovLAIhbk3ek.md),
[Riley](field-founder/riley-saas-challenge.md),
[Polsia](field-founder/24h-inside-30m-ai-startup-no-employees.md),
[CBCB](field-founder/cbcb-saas-10-days-FWkVBjcVw18.md),
[Gibberlink](field-ai-demo/gibberlink-two-ai-agents-phone-call.md),
[Cognition](field-ai-demo/cognition-devin-launch.md),
[Comet](field-ai-demo/comet-perplexity.md),
[Cluely](field-ai-demo/cluely-cheating-tool-for-everything.md),
[ClaudeCode](field-ai-demo/introducing-claude-code-AJpK3YTTKZ4.md),
[Notion](field-ai-demo/notion-3-agents.md),
[ClickUp](other-comedy-story/clickup-money-talks.md),
[Natalie](other-comedy-story/corporate-natalie-what-should-we-do-VpDYEZMuns.md),
[RyanGeorge](other-comedy-story/ryan-george-guys-who-named-the-saw-UKVRaUDFN2Q.md),
[Dropout](other-comedy-story/everyone-works-here-like-a-family-GPHeGt-Vn28.md),
[Smosh](other-comedy-story/smosh-i-think-he-needs-help-bw6R-NPixsw.md),
[Akana](other-comedy-story/anna-akana-hearing-voices-1fg_b-cun3Y.md),
[DAvella](other-series-docu/matt-davella-cold-showers-30-days-NoITOvzX5Kg.md),
[Ethier](other-series-docu/jeremy-ethier-fake-steroids-100-days-1OotnhyXNKk.md),
[Paolo](other-series-docu/japanese-wife-hates-foreign-husband-part3-Cr0ilL3Ym2U.md),
[Nick](other-series-docu/nick-digiovanni-1s-vs-1hr-chicken-wfTISOEGVqQ.md),
[Airrack](other-series-docu/airrack-7-11-bring-your-own-cup-day-05pghXULmdw.md),
[Noel](other-series-docu/noel-deyzel-bodybuilding-meme-fdVjg6QPNt4.md).

---

## 1. Patterns that recur in the outliers

### P1. Frame 0 is already the story
No logo, no greeting, no title card in the short-form outliers. They open mid-action or mid-sentence:
[Dropout](other-comedy-story/everyone-works-here-like-a-family-GPHeGt-Vn28.md) (speech at 0.03 s,
caption at 0.33 s), [Smosh](other-comedy-story/smosh-i-think-he-needs-help-bw6R-NPixsw.md),
[Paolo](other-series-docu/japanese-wife-hates-foreign-husband-part3-Cr0ilL3Ym2U.md),
[Noel](other-series-docu/noel-deyzel-bodybuilding-meme-fdVjg6QPNt4.md),
[ClickUp](other-comedy-story/clickup-money-talks.md),
[RyanGeorge](other-comedy-story/ryan-george-guys-who-named-the-saw-UKVRaUDFN2Q.md),
[Airrack](other-series-docu/airrack-7-11-bring-your-own-cup-day-05pghXULmdw.md),
[Akana](other-comedy-story/anna-akana-hearing-voices-1fg_b-cun3Y.md). The brand-led openers
([Comet](field-ai-demo/comet-perplexity.md) logo sting, [Notion](field-ai-demo/notion-3-agents.md)
1.2 s logo, [Cognition](field-ai-demo/cognition-devin-launch.md) wordless spoiler) are the weak
part of those videos, and they lean on an audience that already knows the brand.

### P2. The premise is readable with sound off by about 2-3 s
A persistent premise label ([Natalie](other-comedy-story/corporate-natalie-what-should-we-do-VpDYEZMuns.md),
[ClickUp](other-comedy-story/clickup-money-talks.md)), a caption ending in a colon
([Noel](other-series-docu/noel-deyzel-bodybuilding-meme-fdVjg6QPNt4.md)), a prop held to the lens
([RyanGeorge](other-comedy-story/ryan-george-guys-who-named-the-saw-UKVRaUDFN2Q.md),
[Ethier](other-series-docu/jeremy-ethier-fake-steroids-100-days-1OotnhyXNKk.md)), a ghost progress
bar ([Nick](other-series-docu/nick-digiovanni-1s-vs-1hr-chicken-wfTISOEGVqQ.md)), or one number on
the real thing ([Airrack](other-series-docu/airrack-7-11-bring-your-own-cup-day-05pghXULmdw.md)).

### P3. Hard cuts dominate, and the energy comes from captions or performance
Hard cuts dominate the comedy examples, and few of the 24 use designed transitions. The exceptions mark a beat change once
([Noel](other-series-docu/noel-deyzel-bodybuilding-meme-fdVjg6QPNt4.md) white dip and crossfade,
[CBCB](field-founder/cbcb-saas-10-days-FWkVBjcVw18.md) whip into the story). Several big
performers have zero or one cut: [Akana](other-comedy-story/anna-akana-hearing-voices-1fg_b-cun3Y.md)
(0 cuts, 17 caption cards in 28 s), [ClickUp](other-comedy-story/clickup-money-talks.md) (0 detected
cuts, with probable hidden stitches), [Gibberlink](field-ai-demo/gibberlink-two-ai-agents-phone-call.md) (1 shot, 69.6 s),
[Dropout](other-comedy-story/everyone-works-here-like-a-family-GPHeGt-Vn28.md) (2 cuts, 3 shots in 13 s).
When there are few cuts, the caption change rate carries the pace (about one card per 1-1.6 s).

### P4. Rhythm is cut fast, hold the payoff
Shots shrink toward the peak, then one long hold on the face or the result:
[Smosh](other-comedy-story/smosh-i-think-he-needs-help-bw6R-NPixsw.md) (2.27 s down to 0.87 s, then
a silent wide), [Natalie](other-comedy-story/corporate-natalie-what-should-we-do-VpDYEZMuns.md)
(a burst of 7 cut markers in about 4 s, then longer shots),
[Cluely](field-ai-demo/cluely-cheating-tool-for-everything.md) (1-2.3 s in the crisis, then a 6 s
hold on the recovery HUD), [Notion](field-ai-demo/notion-3-agents.md) (7.5, 2.8, 1.3 s, then one
28.5 s detector segment that holds UI motion inside it), [Ethier](other-series-docu/jeremy-ethier-fake-steroids-100-days-1OotnhyXNKk.md)
(1.33 s hook average, holds of 6-7.8 s on the emotional beats),
[DAvella](other-series-docu/matt-davella-cold-showers-30-days-NoITOvzX5Kg.md) (0.8-1.3 s bursts,
final 6.7 s held selfie), [Park](field-founder/kevin-park-saas-startup-idea-to-revenue.md) (clusters
of 0.7-1.5 s cuts, then 8-20 s holds).

### P5. Quiet beats, used once or twice, each with a job
The quiet moments differ in depth and job (pre-punchline, pivot, chapter turn, tagline):
[Gibberlink](field-ai-demo/gibberlink-two-ai-agents-phone-call.md) (1.7 s on the pivot),
[Dropout](other-comedy-story/everyone-works-here-like-a-family-GPHeGt-Vn28.md) (0.67 s drop to
-48 dB with a blank caption), [Smosh](other-comedy-story/smosh-i-think-he-needs-help-bw6R-NPixsw.md)
(quiet wide before the payoff), [Park](field-founder/kevin-park-saas-startup-idea-to-revenue.md)
(1 s at the MVP chapter turn), [Comet](field-ai-demo/comet-perplexity.md) (0.82 s before the
tagline), [Cognition](field-ai-demo/cognition-devin-launch.md) (2.5 s hold on the logs),
[Akana](other-comedy-story/anna-akana-hearing-voices-1fg_b-cun3Y.md) (1 s before the punchline).
Counter-evidence: [Ethier](other-series-docu/jeremy-ethier-fake-steroids-100-days-1OotnhyXNKk.md),
[Isenberg](field-founder/isenberg-4-md-files-ovLAIhbk3ek.md),
[Paolo](other-series-docu/japanese-wife-hates-foreign-husband-part3-Cr0ilL3Ym2U.md) and
[Nick](other-series-docu/nick-digiovanni-1s-vs-1hr-chicken-wfTISOEGVqQ.md) never go silent.
Silence suits comedy and reveals; explainers and voice-over runs stay continuous.

### P6. No music is normal
No sustained music bed detected in the level data:
[Riley](field-founder/riley-saas-challenge.md), [CBCB](field-founder/cbcb-saas-10-days-FWkVBjcVw18.md)
(no bed, but short meme-audio inserts, which we do not copy),
[Gibberlink](field-ai-demo/gibberlink-two-ai-agents-phone-call.md),
[Natalie](other-comedy-story/corporate-natalie-what-should-we-do-VpDYEZMuns.md),
[Dropout](other-comedy-story/everyone-works-here-like-a-family-GPHeGt-Vn28.md),
[Akana](other-comedy-story/anna-akana-hearing-voices-1fg_b-cun3Y.md),
[RyanGeorge](other-comedy-story/ryan-george-guys-who-named-the-saw-UKVRaUDFN2Q.md),
[Paolo](other-series-docu/japanese-wife-hates-foreign-husband-part3-Cr0ilL3Ym2U.md). That is
good news for us: no licensing, and real room tone reads as real.

### P7. Captions are a design system, chosen per format
Three families recur:
- Phrase cards of 1-7 words, centred, lower-middle (55-78 % down), hard swaps:
  [Smosh](other-comedy-story/smosh-i-think-he-needs-help-bw6R-NPixsw.md),
  [Natalie](other-comedy-story/corporate-natalie-what-should-we-do-VpDYEZMuns.md),
  [Dropout](other-comedy-story/everyone-works-here-like-a-family-GPHeGt-Vn28.md),
  [Akana](other-comedy-story/anna-akana-hearing-voices-1fg_b-cun3Y.md),
  [Paolo](other-series-docu/japanese-wife-hates-foreign-husband-part3-Cr0ilL3Ym2U.md),
  [RyanGeorge](other-comedy-story/ryan-george-guys-who-named-the-saw-UKVRaUDFN2Q.md).
- Word-by-word with one active-word accent:
  [Riley](field-founder/riley-saas-challenge.md) (orange active word, sentence case),
  [Ethier](other-series-docu/jeremy-ethier-fake-steroids-100-days-1OotnhyXNKk.md) (blue pill),
  [Airrack](other-series-docu/airrack-7-11-bring-your-own-cup-day-05pghXULmdw.md),
  [Timo](field-founder/founder-day-in-life-timo-nikolai.md) (first 13 s only). Not every word-led
  example marks one active word: check the breakdown before quoting it as the model.
- Key words only, or no captions, with a label system doing the work:
  [Isenberg](field-founder/isenberg-4-md-files-ovLAIhbk3ek.md),
  [Nick](other-series-docu/nick-digiovanni-1s-vs-1hr-chicken-wfTISOEGVqQ.md),
  [DAvella](other-series-docu/matt-davella-cold-showers-30-days-NoITOvzX5Kg.md),
  [Polsia](field-founder/24h-inside-30m-ai-startup-no-employees.md) (tiny subtitles on 4-5 hinge lines).

Speaker colour is the only emphasis in three comedy outliers
([RyanGeorge](other-comedy-story/ryan-george-guys-who-named-the-saw-UKVRaUDFN2Q.md),
[Natalie](other-comedy-story/corporate-natalie-what-should-we-do-VpDYEZMuns.md),
[Gibberlink](field-ai-demo/gibberlink-two-ai-agents-phone-call.md) dots). Captions sit clear of
the face in every careful example ([Riley](field-founder/riley-saas-challenge.md) on the seam,
[ClickUp](other-comedy-story/clickup-money-talks.md) above the head).

### P8. A visible series device makes daily posts read as one show
Day pill ([CBCB](field-founder/cbcb-saas-10-days-FWkVBjcVw18.md)), persistent pill title
([Cognition](field-ai-demo/cognition-devin-launch.md)), clock stamp
([Polsia](field-founder/24h-inside-30m-ai-startup-no-employees.md)), day-counter cards and Day 1 vs
Day n tiles ([Ethier](other-series-docu/jeremy-ethier-fake-steroids-100-days-1OotnhyXNKk.md)),
four-slot HUD ([Nick](other-series-docu/nick-digiovanni-1s-vs-1hr-chicken-wfTISOEGVqQ.md)), fixed
title template ([Paolo](other-series-docu/japanese-wife-hates-foreign-husband-part3-Cr0ilL3Ym2U.md)).
Note [DAvella](other-series-docu/matt-davella-cold-showers-30-days-NoITOvzX5Kg.md) claims 30 days
and shows no counter, so a counter is a choice, not a requirement.

### P9. Real proof beats claims
The founder and AI outliers show the real thing on screen at the moment it is said: a typed prompt
([Riley](field-founder/riley-saas-challenge.md)), real pricing screens
([CBCB](field-founder/cbcb-saas-10-days-FWkVBjcVw18.md)), real hardware
([Gibberlink](field-ai-demo/gibberlink-two-ai-agents-phone-call.md)), the error at the midpoint
([Cognition](field-ai-demo/cognition-devin-launch.md)), a disclosed speed-up
([ClaudeCode](field-ai-demo/introducing-claude-code-AJpK3YTTKZ4.md)), dated phone clips
([Park](field-founder/kevin-park-saas-startup-idea-to-revenue.md)).

### P10. No CTA in the video, and the end loops
No promotional CTA is documented in the other 19 of 24. They stop on the payoff, a held face, or a dare:
[ClickUp](other-comedy-story/clickup-money-talks.md) (empty-room tail as loop seam),
[Dropout](other-comedy-story/everyone-works-here-like-a-family-GPHeGt-Vn28.md),
[Smosh](other-comedy-story/smosh-i-think-he-needs-help-bw6R-NPixsw.md),
[RyanGeorge](other-comedy-story/ryan-george-guys-who-named-the-saw-UKVRaUDFN2Q.md),
[Riley](field-founder/riley-saas-challenge.md) (echo of the hook),
[Paolo](other-series-docu/japanese-wife-hates-foreign-husband-part3-Cr0ilL3Ym2U.md) (open dare:
6,100 comments; Riley's end is also a dare, not a sales ask), [Isenberg](field-founder/isenberg-4-md-files-ovLAIhbk3ek.md) and more. The five
with a CTA are [Timo](field-founder/founder-day-in-life-timo-nikolai.md),
[CBCB](field-founder/cbcb-saas-10-days-FWkVBjcVw18.md),
[Cognition](field-ai-demo/cognition-devin-launch.md), [Notion](field-ai-demo/notion-3-agents.md)
(URL only) and [Airrack](other-series-docu/airrack-7-11-bring-your-own-cup-day-05pghXULmdw.md)
(over the action, 2.7 s before the end). Our voice rule already matches: end on a real question or
tomorrow's stakes.

### P11. A locked camera is a signature, not a limit
Locked or near-locked phone or tripod frames in [ClickUp](other-comedy-story/clickup-money-talks.md),
[RyanGeorge](other-comedy-story/ryan-george-guys-who-named-the-saw-UKVRaUDFN2Q.md),
[Gibberlink](field-ai-demo/gibberlink-two-ai-agents-phone-call.md),
[Riley](field-founder/riley-saas-challenge.md) (talking head is one take),
[Smosh](other-comedy-story/smosh-i-think-he-needs-help-bw6R-NPixsw.md),
[Dropout](other-comedy-story/everyone-works-here-like-a-family-GPHeGt-Vn28.md). Matching the frame
across episodes is our choice, not something the references prove: it is the cheapest series
identity we can test.

> **Updated 2026-11-20 with Devin's ratings of 91 reference videos** ([picks.json](picks.json),
> scored in [PICKS.md](PICKS.md)). Read PICKS.md before choosing a recipe. In short: copy the
> videos he loved (founder journeys, "N days" challenges, AI tools on real screens), not the office
> skits and sales-call skits he skipped. Promoted: R5 day-label spine, R4 split stack, R9 pop-out
> proof, R1 verdict first. Demoted: R3 one take, R6 silence beat, R8 speaker colours. R2 keeps only
> the Nick idea (visible attempts toward a goal); R7 is dropped (every source was skipped). New
> recipes R14-R18 (stakes title, running tracker, Day 1 vs Day N, flash-forward, numbered card) are
> in PICKS.md section 2. Measured on loved shorts: the first cut lands by about 2.1 s, the opening
> is cut faster than the body, and the last shot is held 3 s or more. Pauses are rare: 12 loved
> shorts have none. The live list with scores: `bin/engine cut recipes`.

---

## 2. Edit recipes

Each recipe lists the settings the bots need. "Length" is the target for the platform named.
Every recipe also passes the house gate, whatever the reference did:
- Hook: 7 words or fewer, on screen by 0.5 s, held to at least 1.5 s. A reference that shows its
  first text later (D'Avella at 1.5 s) is adapted, not copied.
- Captions: sentence case, 56 px or more, 2 lines max, contrast 4.5:1 or more (measure the text
  against its box or the frame, not only the shadow), inside `safe-zones.json`, no emoji, no
  exclamation marks. Where a reference uses ALL CAPS, we use sentence case at heavier weight;
  small mono uppercase is only for labels like `DAY 54`.
- Day label: small, corner, never the first words, so it enters after the hook.
- Ending: a real question or tomorrow's stakes, on screen or in the post text that ships with it.
- Timings marked "ZAB" are our adaptation, not a measured value from a reference.

### R1. Verdict first, then rewind
- From: [Polsia](field-founder/24h-inside-30m-ai-startup-no-employees.md) (confession voice-over
  from frame 0 over calm frames; founder visible at the desk at 2.3 s, first on-camera words at
  6.8 s), [Cognition](field-ai-demo/cognition-devin-launch.md) (wordless 2 s preview of the
  finished state), [CBCB](field-founder/cbcb-saas-10-days-FWkVBjcVw18.md) (six-cut flash-forward
  with day pills at 4.0-7.2 s). The labelled chronological rewind and the earlier face are ZAB.
- Hook: the real reaction line from later in the day, in Devin's voice, by 0.3 s. Picture can be
  his face, or quiet establishing phone shots under the line (Polsia) with the face by 2-5 s (ZAB).
- Structure: verdict (2-4 s), a time card ("Two days earlier"), the build-up in order, the moment,
  back to the verdict line or the aftermath, a real question.
- Rhythm: 2-3 s shots in the build-up, a 1-2 s burst right before the moment, a 3-5 s hold on the
  aftermath face.
- Captions: phrase cards, one accent word per card. A time card in the series style.
- Motion: time card only, plus the day label in a corner.
- Sound: room tone throughout. A 0.5-1 s drop to silence on the cut to "After the call".
- Length: 45-70 s. Platform: Reels, TikTok, Shorts.
- Honesty check: the verdict shown first must be the real verdict of the event shown later. The
  rewind is labelled. That keeps rule 9 (nothing out of order that changes what happened).

### R2. Retake ladder
- From: [ClickUp](other-comedy-story/clickup-money-talks.md) (five rungs of 2.1, 1.9, 2.6, 5.3 and
  2.2 s, label hard-swaps in one frame, payoff rung, 1.3 s empty tail),
  [RyanGeorge](other-comedy-story/ryan-george-guys-who-named-the-saw-UKVRaUDFN2Q.md) (rising
  absurdity across dialogue turns, after a slower setup),
  [Nick](other-series-docu/nick-digiovanni-1s-vs-1hr-chicken-wfTISOEGVqQ.md) (same four-shot
  grammar each step, so later steps pay off faster). Hard audio cuts and room tone are ZAB choices.
- Hook: take 1 already running at frame 0, with a small label ("Take 1") hard-swapping at each cut.
- Structure: 4-5 rungs of the same line. Short rungs of 2-3 s, one long rung of about 5 s where it
  goes off the rails, a payoff rung, then the verdict.
- Rhythm: cut on the restart, not mid-word. Same framing every rung. No zooms except one punch-in
  on the honest line (optional).
- Captions: phrase cards on the spoken words; the take label is a separate small label above the
  head, no animation.
- Motion: the take label swap only.
- Sound: hard audio cuts between takes, room tone, no music. Loudest moment at the payoff.
- Length: 25-45 s. Platform: Shorts, TikTok, Reels.
- Honesty check: real takes, numbered in the order they were recorded (check file creation
  times). A line pulled from later in a take, or from another take, is not a new take number; if
  the order cannot be kept, drop the ordinals and call it "Rehearsals".

### R3. One take, captions as the editor
- From: [Akana](other-comedy-story/anna-akana-hearing-voices-1fg_b-cun3Y.md) (0 cuts, 17 cards in
  28 s, punchline word held 4.5 s), [Gibberlink](field-ai-demo/gibberlink-two-ai-agents-phone-call.md)
  (one locked take, mode switch at about 40 %), [Dropout](other-comedy-story/everyone-works-here-like-a-family-GPHeGt-Vn28.md)
  (a blank caption during a 0.67 s silence).
- Hook: first caption is a full first-person line by 0.3 s.
- Structure: setup, turn, a held punchline card.
- Rhythm: one shot, or 2-3 at most. One card every 1-1.6 s (minimum 0.5 s). Trim dead air over 1.2 s,
  keep pauses of 0.5-1 s.
- Captions: phrase cards of 1-4 words. The punchline card is about 1.5x larger and held 3-4.5 s.
  Leave the caption blank during a silence.
- Motion: none, or one slow digital push-in by default. Add a punch-in or B-roll beat every 4-6 s
  only if the take looks flat (the Akana breakdown's adaptation note, not a measured value).
- Hook gate: the first card must stay up at least 1.5 s even though later cards swap faster.
- Sound: his mic and room only.
- Length: 15-30 s. Platform: Shorts, TikTok, Reels.

### R4. Split stack: face below, proof above
- From: [Riley](field-founder/riley-saas-challenge.md) is the layout reference (60/40, proof on
  top, one locked talking take, 2-3 word caption chunks on the seam, 5 true hard cuts in 129 s
  in the proof panel). Variants: [Isenberg](field-founder/isenberg-4-md-files-ovLAIhbk3ek.md)
  (45/55 graphic over face, for 2 s only) and
  [Dropout](other-comedy-story/everyone-works-here-like-a-family-GPHeGt-Vn28.md) (face on top,
  blurred listener crop below, caption on the seam in shot 1 only).
- Hook: the claim in his own words over the proof layer by 0.5 s.
- Structure: claim, proof (screen recording of the real agent run, Plane, the canvas app), the
  moment it breaks or works, a dare or a question that echoes the hook.
- Rhythm: talking half is one take with no punch-ins. The proof half pans and zooms on one canvas;
  save hard cuts for one reveal (ZAB target; Riley has five).
- Captions: 2-3 word chunks, sentence case, white, active word marked in our violet accent, on
  the seam. Check 4.5:1: white text on a violet `#847dff` box measures 3.30:1 and fails, so use
  the violet as an underline or text colour on dark, or darken the box.
- Motion: virtual camera on the proof canvas. Live cursor visible.
- Sound: voice only, pauses trimmed to about 0.3 s except one 0.6-0.7 s beat after the scary line.
- Length: 45-90 s. Platform: TikTok first, then Shorts and Reels.
- Honesty check: proof is a real recording at that moment; speed-ups are labelled (R9).

### R5. Day-label spine
- From: [CBCB](field-founder/cbcb-saas-10-days-FWkVBjcVw18.md) (white rounded "day N" pill, entry
  varies), [Cognition](field-ai-demo/cognition-devin-launch.md) (persistent top pill),
  [Polsia](field-founder/24h-inside-30m-ai-startup-no-employees.md) (two-line clock stamp, 3 s,
  0.3 s fades), [Ethier](other-series-docu/jeremy-ethier-fake-steroids-100-days-1OotnhyXNKk.md)
  (day-counter strip, Day 1 vs Day n tiles), [Nick](other-series-docu/nick-digiovanni-1s-vs-1hr-chicken-wfTISOEGVqQ.md)
  (ghost slots that change colour on the verdict beat).
- Use: a layer added to every other recipe, not a video by itself.
- What each reference shows: CBCB and Ethier have reusable day graphics; Polsia's first clock
  stamp has two lines and later ones one line, held 3-4 s; Cognition's pill runs about 21-84 s of
  one demo; Nick's slots track steps inside one video, not days; Paolo's part number is in the
  upload title only.
- Spec (ZAB): one small corner plate with one value, either `DAY 54` (day of the series) or
  `54 days left` (countdown). Pick one per series and do not mix them. It enters after the hook,
  never as the first words (voice rule). Show it on the first shot of each scene for about 3 s
  with short fades, then hide it. Same position every episode.
- Optional weekly-recap variant: Day 1 vs Day n tiles, only with numbers that are visible in the
  footage, the repo or a log (claims table).
- Motion Designer builds it once with two text props (day number, scene time).

### R6. Silence before the verdict
- From: [Gibberlink](field-ai-demo/gibberlink-two-ai-agents-phone-call.md),
  [Dropout](other-comedy-story/everyone-works-here-like-a-family-GPHeGt-Vn28.md),
  [Smosh](other-comedy-story/smosh-i-think-he-needs-help-bw6R-NPixsw.md),
  [Park](field-founder/kevin-park-saas-startup-idea-to-revenue.md),
  [Comet](field-ai-demo/comet-perplexity.md), [Cognition](field-ai-demo/cognition-devin-launch.md).
- Use: one beat inside any recipe, at most twice per video.
- What the references show: quiet beats with different jobs and depths. Dropout drops to -48 dB
  for 0.67 s before the boast; Smosh dips to about -33 dB on a held wide before the payoff;
  Gibberlink has gaps of 2.6, 2.1 and 1.7 s between turns, the last on the pivot; Park's 1 s marks
  a chapter turn; Comet's 0.82 s sits before the tagline; Cognition holds 2.5 s on the logs.
- Spec (ZAB test range): 0.6-1.5 s of near or true silence right before the reveal, on a held face
  or a black frame. Blank caption. No whoosh or riser. Keep the rest of the mix even. Test true
  silence against a room-tone dip.

### R7. Premise label, then contradiction
- From: [Natalie](other-comedy-story/corporate-natalie-what-should-we-do-VpDYEZMuns.md) (static
  white title box for all 54 s), [ClickUp](other-comedy-story/clickup-money-talks.md) (premise
  label plus counter, above the head), [Noel](other-series-docu/noel-deyzel-bodybuilding-meme-fdVjg6QPNt4.md)
  (first-person caption ending in a colon, picture contradicts it, second caption flips it).
- Hook: a white rounded label in the top band from frame 0, 7 words or fewer, sentence case, e.g.
  the shape "Me, planning the sales call:". It must describe footage we have.
- Structure: about 6 s of setup clips under caption 1, a dip to white into one uncaptioned result
  shot (about 1.9 s), then a short crossfade that brings in caption 2 ("Me, on the call:"),
  payoff clips, 2 s final hold. Noel uses those two transitions; a single transition is the
  simplified ZAB version.
- Rhythm: 9 shots in 13-15 s, average about 1.5 s, last shot about 2 s.
- Captions: two captions total, whole phrase at once, held 5-6 s each; no caption on the result
  shot between them, so the bare face carries it. Caption 1 is the hook: 7 words or fewer.
- Motion: none beyond the one transition.
- Sound: real audio; let it rise toward the end.
- Length: 13-20 s. Platform: Shorts, Reels, TikTok.
- Honesty check: clips in each half must be what the caption says, and from the same story.

### R8. Speaker colours: three friends, one cut
- From: [RyanGeorge](other-comedy-story/ryan-george-guys-who-named-the-saw-UKVRaUDFN2Q.md)
  (colour equals speaker, J-cut lead of 0.08 s or more), [Natalie](other-comedy-story/corporate-natalie-what-should-we-do-VpDYEZMuns.md)
  (two colours, cuts shorten toward the peak), [Gibberlink](field-ai-demo/gibberlink-two-ai-agents-phone-call.md)
  (one dot per speaker), [Smosh](other-comedy-story/smosh-i-think-he-needs-help-bw6R-NPixsw.md)
  (wide to open a beat, tight for the line).
- Hook: open mid-conversation on the listener's reaction, the other person's line already running.
- Structure: speaker-turn ping-pong, cut on each line change, a button line, hard stop.
- Rhythm: three sub-1 s cuts in the hook, then keep setup time (Ryan George holds three
  3.6-4.6 s shots), then 1.4-2.6 s shots to escalate, a 3.5 s held reaction at the end. The next
  speaker's caption leads the picture cut by 2-3 frames (measured in Ryan George); the audio lead
  is inferred. Use a J-cut only on real dialogue from the same exchange.
- Captions: phrase cards; one colour per person (Devin in the violet accent, Meagan and Alex in two
  neutrals). Same position every shot.
- Motion: none.
- Sound: dialogue and room tone only.
- Length: 20-55 s. Platform: Shorts, Reels, TikTok.
- Gate: Meagan's and Alex's yes to being posted, recorded on the ticket before the cut goes to
  approval. Ryan George plays all four characters himself; we never invent a voice for a real
  person.

### R9. Pop-out proof card
- From: [Cognition](field-ai-demo/cognition-devin-launch.md) (dim the frame to about 45 %, lift
  the active panel as a centred rounded card), [Notion](field-ai-demo/notion-3-agents.md) (same
  screen at two scales, alternating every 5-15 s), [ClaudeCode](field-ai-demo/introducing-claude-code-AJpK3YTTKZ4.md)
  (floating window with soft shadow on a flat field, disclosed speed-up caption),
  [Airrack](other-series-docu/airrack-7-11-bring-your-own-cup-day-05pghXULmdw.md) (insert of the
  real thing with one arrow, 0.80-2.30 s), [CBCB](field-founder/cbcb-saas-10-days-FWkVBjcVw18.md)
  (screen recording where app text or a number must be read, blurred tile until the payoff).
- Use: wherever Devin mentions something on a screen (the agent board, an inbox, a log).
- Spec: phone shot dims to about 45 %, the screen recording rises as a rounded card for 3-5 s,
  cursor or tap visible. One arrow or highlight box at most. If the recording is sped up, a small
  bottom caption says the measured rate ("Shown at 8x" only if it is 8x).
- Honesty check: real recording of that day, sensitive fields blurred (rule 8), no prices while
  `price_approved` is false.

### R10. Calm, then impact
- From: [DAvella](other-series-docu/matt-davella-cold-showers-30-days-NoITOvzX5Kg.md) (calm 0.7 s,
  impact at 0.9 s, stair-step title, selfie anchor, 6.7 s held lesson, named-concept label at
  about 45 %), [Polsia](field-founder/24h-inside-30m-ai-startup-no-employees.md) (panic in the
  voice over a peaceful frame).
- Hook: Devin calm to the lens, then the real stimulus lands (the call rings, the reply arrives)
  and his face changes, in one take for about 3 s.
- Structure: hook, 0.8-1.3 s evidence cutaways from our own material, back to the selfie anchor
  in the same spot, a held lesson at the end.
- Captions: the hook line (7 words or fewer) is on screen by 0.5 s and held to 1.5 s (house
  gate; D'Avella's own title starts at 1.5 s). It can then build out as a three-line stair-step
  title (sentence case, heavy weight) by 2.5 s. Otherwise sparse. One two-box concept label ("The send button") at about 45 % of runtime for 0.8 s.
- Motion: title pop-in and the label only. One punch-in inside the last hold.
- Sound: continuous; fade at the end.
- Length: 30-60 s. Platform: Shorts, Reels.
- Honesty check: the stimulus is a real moment, not re-staged.

### R11. Typed truth card
- From: [CBCB](field-founder/cbcb-saas-10-days-FWkVBjcVw18.md) (white sans typewriter card on black
  with a caret; the 3-4 s hold is ZAB), [Comet](field-ai-demo/comet-perplexity.md) (whole verb
  phrases blur in, only the verb changes; typing happens inside the product UI),
  [Notion](field-ai-demo/notion-3-agents.md) (two-step hook: line one at 1.2 s, line two added
  under it at 2.0 s without a cut).
- Use: the daily lesson, or the one line that names what happened, between scenes.
- Spec: full black, sentence case, left-aligned, type-on with caret, 3-4 s. Two-step version: line
  one, then line two added under it. Only words Devin said or wrote that day, or plain factual
  labels; no invented inner monologue.

### R12. Loop end
- From: [ClickUp](other-comedy-story/clickup-money-talks.md) (1.3 s empty-room tail with sound,
  cold audio cut, same room at frame 0), [Dropout](other-comedy-story/everyone-works-here-like-a-family-GPHeGt-Vn28.md)
  (0.57 s button back on the face it opens on), [Riley](field-founder/riley-saas-challenge.md) (last
  frame returns to the tweet first seen at 2.9 s),
  [RyanGeorge](other-comedy-story/ryan-george-guys-who-named-the-saw-UKVRaUDFN2Q.md) (hard stop on a
  3.47 s held reaction; a different character from the opener).
- Use: the ending of any short recipe.
- Spec: no promotional end card. End on the held reaction, then the real question or tomorrow's
  stakes (a short card, or the post text that ships with the cut), then a hard stop or a cold
  audio cut. If the first and last frames share the framing, the loop is free. Never "like and
  follow".

### R13. Plant and pay off
- From: [CBCB](field-founder/cbcb-saas-10-days-FWkVBjcVw18.md) (blurred cost tiles planted at
  65-75 s and again near 150 s, paid off from 601 s),
  [Ethier](other-series-docu/jeremy-ethier-fake-steroids-100-days-1OotnhyXNKk.md) (contract
  highlighted at about 20 s, read out near 2:00),
  [Cluely](field-ai-demo/cluely-cheating-tool-for-everything.md) (a blue rectangle seen early becomes
  the POV frame at 4.75 s).
- Use: any cut longer than about 30 s, or a series arc across days (B and later episodes).
- Spec: show one real object early (a screen, a note, a whiteboard line) for 1-2 s with no
  explanation, or blurred. Bring it back at the payoff, readable, with the same framing. One plant
  per cut.
- Honesty check: only real artifacts from that day. The plant must not imply a result that did not
  happen, and nothing sensitive is unblurred at either end (rule 8).

---

## 3. Our three edits: which recipes, what to change

Edits are described in
`/Users/zero-suminc./Inbox/html/zs-agent-business/2026-11/2026-11-19-zs-agent-business-phone-edits.html`.

### A. Take 5 (comedy, 45.7 s)
Recipes: R2 retake ladder, R6 silence, R12 loop end, R5 day label.
- Fix the take order first. File creation times put IMG_0309 (18:07:02Z) before IMG_0310
  (18:09:39Z), but the edit labels 0310 "Take 4" and 0309 "Take 5". Either renumber in recorded
  order or drop the ordinals and label them "Rehearsals". Using 0309 twice as "Take 5" must not
  read as two takes.
- Real takes 1-4 run 3.9, 6.7, 6.3 and 4.5 s. Trim the duplicated setup in takes 2 and 3 so the
  rungs shorten toward the honest take, with one longer rung (R2, ClickUp: 2.1-5.3 s).
- Swap the label in one frame on the cut. Drop the per-take zoom; test one punch-in only, on the
  admission line.
- About 0.95 s of silence already follows the "After the call" card. Keep it as the R6 beat; do not
  add a second one.
- End on the held reaction for about 1.5 s. Put "How do you get better at sales calls?" on a short
  card or in the post text. Test both.
- Aim for 30-40 s.

### B. 56 days left (story, 68.7 s, v3)
Recipes: R1 verdict first, R5 day label, R8 speaker colours, R9 pop-out proof card, R6 silence,
R13 plant and pay off.
- Fix the gate failures first: the "conv" caption style is uppercase (use sentence case), and white
  on the `#847dff` box is 3.30:1 (needs 4.5:1; darken the box or use violet as text on dark).
- The first caption appears at about 1.0 s; the hook must be up by 0.5 s and held 1.5 s.
- R1 is already the spine. Tighten the cold open to the line plus the face in 2-4 s, then the
  "Two days earlier" card.
- v3 changes caption style with the mood (three styles). The references mostly keep one family per
  video, but that alone is a weak case for flattening. Run v3 against a one-family version and
  let the result decide.
- A 1.50 s silence already precedes "I need help". Keep that as the one R6 beat; do not add another
  before "that was terrible".
- R13: plant the pre-call prep (the real screen or notes) early, pay it off after the call.
- R8 for the table scene with Meagan and Alex. Their yes to being posted is recorded on the ticket
  before approval, for both B and C.
- Cut the lead's business details (1,500 cards, 19 years) unless she gives written permission
  (claims 5). R9 only for a real screen, blurred.
- Shrink shots in the 5 s before the call (P4), then hold the aftermath face 3-5 s.
- The "STRESS shakes" effect has no reference; test it on its own against a plain version.

### C. 15 s hook test (15.7 s)
Recipes: R7 premise label, R1 verdict first, R12 loop end. (Not R3: the cut uses 4 segments.)
- Run a controlled test: same body, same runtime, same ending, only the first 2 s change.
  1. Stakes first (current), with the day label moved out of frame 0.
  2. Verdict first (R1): "Oh my gosh, that was terrible" at 0.0 s, then the stakes line.
  3. Premise label (R7): a static top-band label from frame 0, 7 words or fewer, taken from the
     recording (for example "My first sales call, three friends"; check the words against the
     audio).
- Today `58 DAYS LEFT` is on screen at frame 0, which breaks the day-label rule. Bring it in after
  the hook, small, in a corner.
- Keep captions as phrase cards in sentence case.
- End: hold the "miracle" line's face 1.5 s and cut hard; the question or stakes go in the post
  text. Compare 3 s hold across the three variants only.

---

## 4. What not to copy

These techniques appear in the references but break our rules. The bots must refuse them.

| Technique | Seen in | Why not | Rule |
|---|---|---|---|
| Numbers or money on screen that are not real or not approved (Day 1 vs Day n stats, "-$1.99", revenue, MRR, spend tiles) | [Ethier](other-series-docu/jeremy-ethier-fake-steroids-100-days-1OotnhyXNKk.md), [Airrack](other-series-docu/airrack-7-11-bring-your-own-cup-day-05pghXULmdw.md), [CBCB](field-founder/cbcb-saas-10-days-FWkVBjcVw18.md), [Park](field-founder/kevin-park-saas-startup-idea-to-revenue.md) (title) | No fake numbers; no prices while `price_approved` is false; no revenue or result claims | claims 2, 3; banned words "revenue", "income" |
| The money targets in our own footage ("a million dollars a month", "50K per month") | IMG_0284, IMG_0285 | Income claims | claims 2 |
| Faking the result or the setting (staged luxury opener, rigged scale, placebo trick on a person) | [Timo](field-founder/founder-day-in-life-timo-nikolai.md), [Ethier](other-series-docu/jeremy-ethier-fake-steroids-100-days-1OotnhyXNKk.md), [Cluely](field-ai-demo/cluely-cheating-tool-for-everything.md) | Nothing staged | claims 9 |
| Hidden stitches that make several takes read as one (suspected in one clip, not proven across days) | [ClickUp](other-comedy-story/clickup-money-talks.md) | Reordering or merging that changes what happened, unless labelled | claims 9 |
| Take labels out of recorded order, or one take shown twice as two | our own edit A (IMG_0309 / IMG_0310) | Reordered in a way that changes meaning | claims 9 |
| Putting words in someone's mouth: invented inner-voice captions, a second "nervous Devin" voice he did not say, a caption that changes meaning | [RyanGeorge](other-comedy-story/ryan-george-guys-who-named-the-saw-UKVRaUDFN2Q.md), [Isenberg](field-founder/isenberg-4-md-files-ovLAIhbk3ek.md) (mascot), [Comet](field-ai-demo/comet-perplexity.md) (typed monologue) | Captions show only what was said; typed cards only what was written or plain labels | edits page "where the line is"; claims 9 |
| Stock, meme or third-party reaction clips, borrowed tweets, vintage stock | [CBCB](field-founder/cbcb-saas-10-days-FWkVBjcVw18.md), [Polsia](field-founder/24h-inside-30m-ai-startup-no-employees.md), [Timo](field-founder/founder-day-in-life-timo-nikolai.md), [Riley](field-founder/riley-saas-challenge.md) | No rights line; a third party's material | AGENTS rights line; claims 5 |
| AI mascots, avatars or generated people | [Isenberg](field-founder/isenberg-4-md-files-ovLAIhbk3ek.md), [CBCB](field-founder/cbcb-saas-10-days-FWkVBjcVw18.md) (cartoon avatar) | No AI people (ZAB-54 open); generated media also spends Higgsfield credits | claims 7 |
| Straw-man caricatures of critics, crossed-out competitor logos, "anyone can build any SaaS in hours" | [Riley](field-founder/riley-saas-challenge.md) | No competitor comparisons; no time-to-result promise; humour never mocks others | claims "never make"; voice humour rule |
| A lie or a cheat as the joke | [Cluely](field-ai-demo/cluely-cheating-tool-for-everything.md), [Ethier](other-series-docu/jeremy-ethier-fake-steroids-100-days-1OotnhyXNKk.md) | Tone and trust; we laugh at ourselves | voice humour rule |
| ALL CAPS sentence captions, emoji, "!!" (also our own edit B v3 "conv" style) | [Smosh](other-comedy-story/smosh-i-think-he-needs-help-bw6R-NPixsw.md), [Akana](other-comedy-story/anna-akana-hearing-voices-1fg_b-cun3Y.md), [Natalie](other-comedy-story/corporate-natalie-what-should-we-do-VpDYEZMuns.md), [Ethier](other-series-docu/jeremy-ethier-fake-steroids-100-days-1OotnhyXNKk.md) | Sentence case, no emoji, no exclamation marks | voice on-screen rules |
| "Day N" as the first words, or as the giant hook title | Suggested adaptations in the [Cluely](field-ai-demo/cluely-cheating-tool-for-everything.md) (step-hop title) and [Park](field-founder/kevin-park-saas-startup-idea-to-revenue.md) (countdown caption) breakdowns, not things those videos do; also our own edit C (`58 DAYS LEFT` at frame 0) | Day label is small, corner, never the first words | voice on-screen rules |
| "Sub 2 ..." or "like and follow" CTAs | [Airrack](other-series-docu/airrack-7-11-bring-your-own-cup-day-05pghXULmdw.md), [CBCB](field-founder/cbcb-saas-10-days-FWkVBjcVw18.md) | Banned ending | voice ending rule; banned phrase |
| A brand sting or logo as the first seconds | [Comet](field-ai-demo/comet-perplexity.md), [Notion](field-ai-demo/notion-3-agents.md) | Dead air for a cold viewer; no product name yet | voice hook rule; claims 6 |
| White captions on a `#847dff` box (3.30:1) or any pair under 4.5:1 | our own edit B v3 | Fails caption contrast | voice on-screen rules |
| Showing a lead's or tester's details without written OK | our own footage (greeting-card lead) | Client material needs permission | claims 5 |

Caveat on reach: [Notion](field-ai-demo/notion-3-agents.md)'s 15.8 M views with a 0.04 % like
rate look paid, so its craft is usable but its numbers are not evidence of what works.
