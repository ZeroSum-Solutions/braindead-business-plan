# Picks analysis: Devin's 91 ratings vs the edit playbook

Date: 2026-11-20. Inputs: `picks.json` (42 LOVE, 23 LIKE, 26 SKIP), the per-video breakdowns and cut data in
`/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/00-research/reference-videos/`,
`PLAYBOOK.md`, `03-pipelines/cut/recipes.py`, `05-brand/voice.md`, `05-brand/claims.md`.

House rules win over everything below. We copy techniques, never content, and never money numbers.

## 0. Method and measured baseline

- Score per item: LOVE = +2, LIKE = +1, SKIP = -1, unrated = 0. The sum covers the playbook's own sources plus
  the other rated videos that clearly show the same device (from the breakdowns). A "match" means the breakdown
  names the device; where I judged it from a description only, the row says "inferred".
- "Short" = a cut window of 95 s or less. Shot lengths come from the cut data (scene cuts, tail shot included).
- Raw cuts-per-minute (cpm) overstates flash edits. Example: donnelly 7670155017696873750 shows about 22 real
  changes in 46 s; ben_cord 7699530784599772436 has a real median shot of 2.02 s; Cameron HNBXWrvlP1M has 88
  flash fragments. The medians below use the raw cut data (Sol re-check 2026-11-20: LOVE median 1.67 s, 27.5 cpm,
  first cut 2.12 s from raw cuts), so treat fast-cut figures as upper bounds.

Measured (shorts with 5 or more shots):

| Metric | LOVE (n=16) | LIKE (n=9) | SKIP (n=13) |
|---|---|---|---|
| Median shot | 1.67 s | 2.94 s | 1.78 s |
| Cuts per minute | 27.5 | 20.7 | 22.8 |
| First cut | 2.12 s | 3.1 s | 1.83 s |
| p25 / p75 shot | 0.93 / 2.84 s | - | - |
| Share of shots under 1 s / over 4 s | 0.28 / 0.10 | - | - |
| Cuts in the first 10 s | 4.5 | - | - |
| Median shot, first 15 s vs rest | 1.64 vs 2.0 s | - | 2.07 vs 1.7 s |
| Last shot | 3.55 s | 2.2 s | 2.02 s |
| Longest shot | 7.0 s, at 30% of runtime | - | 5.4 s |
| Opens faster than the body | 12/16 | 6/9 | 4/13 |
| Last shot 3 s or longer | 9/16 | 4/9 | 4/13 |

All shorts (any shot count): LOVE n=19 med 1.88 s / 25.2 cpm / first cut 2.5 s; LIKE 4.18 / 12.8 / 4.07;
SKIP n=20 2.38 / 16.4 / 5.75. (The brief quoted SKIP 2.7 / 16.0 / 6.5; the gap comes from method: I include the
tail shot and exclude windows over 95 s.)

One-take shorts (under 5 shots): LOVE 3 (Ali Abdaal _HI_QPwLlGw, Sahil 7705813515499605261, Gibberlink
EtNagNezo8w), LIKE 3, SKIP 7. coldcallingonly 7634554489244060958 (LOVE, 168 s, 0 cuts) is a long one-take.

Long-form: LOVE n=22 med 2.62 s / 15.3 cpm / first cut 2.37 s / last shot 5.88 s, opens faster than the body
17/22. LIKE 3.43 / 10.5 / 4.77. SKIP n=6 2.72 / 13.8 / 2.85.

Key finding: speed alone does not separate LOVE from SKIP (SKIP skits also cut fast). What separates them is
(a) the shape: LOVE opens fast and holds the end; SKIP is flat or slows down at the start, and (b) the genre and
the stakes (section 3).

Genre skew (verified against each breakdown, not assumed):
- LOVE: founder journeys, "N days" challenges, AI-tool demos with real screens, money-or-time challenges.
- SKIP: about 11 workplace or comedy skits, about 6 sales-call skits or pranks, 6 crewed long-form essays or docs
  (Casey UvkgmyfMPks, Tom Scott 7DKv5H5Frt0, Will Tennyson IT0Aao0LJrw, Home Cafe KVBvuQv7DeA, Kevin Park
  180KJQryGwc, Timo lPXRrxSWwbI).
- LIKE: mixed. Comedy skits land in LIKE at best, never LOVE.

## 1. Playbook items scored

Short names: Polsia OpsGJaijG10, CBCB FWkVBjcVw18, Cognition fjHtjT7GO1c, Gibberlink EtNagNezo8w, Comet
YeldJ4UezDQ, Cluely Rz3LD7u2KX8, Notion R1cF4T4lgI4, DAvella NoITOvzX5Kg, Ethier 1OotnhyXNKk, Nick wfTISOEGVqQ,
Isenberg ovLAIhbk3ek, Riley 7690318295072787743, ClaudeCode AJpK3YTTKZ4, Paolo Cr0ilL3Ym2U, ClickUp Jn60Tr_siYQ,
RyanGeorge UKVRaUDFN2Q, Dropout GPHeGt-Vn28, Natalie _VpDYEZMuns, Airrack 05pghXULmdw, Noel fdVjg6QPNt4,
Park 180KJQryGwc, Timo lPXRrxSWwbI, Smosh and Akana (unrated, 0).

### 1a. Recipes R1-R13

| Item | Playbook sources (rating) | Other rated matches | Score | Verdict |
|---|---|---|---|---|
| R1 Verdict first, then rewind | Polsia L, CBCB L, Cognition K | LOVE: freelancepete 7665026225328377091, Hormozi xRxVpjeHmeA, Dean zuabKT1sPEc, Jack Craig 1r0eyM7suUg, Kagan lBKfWcPT-Ug, Glencoco CkTX95lULYs. LIKE: Danyyil lTchl4s_oNE | 2+2+1+12+1 = **18** | **promote** |
| R2 Retake ladder | ClickUp S, RyanGeorge S, Nick L | none clear | -1-1+2 = **0** | **drop-source**: drop ClickUp and RyanGeorge; keep only the Nick idea (visible attempts toward a goal) |
| R3 One take, captions as editor | Akana 0, Gibberlink L, Dropout S | LOVE: Ali _HI_QPwLlGw, Sahil 7705813515499605261, coldcallingonly 7634554489244060958. LIKE: mikeweston 7707423481985502478, salesfeed 7441695696979381560, underdogsales 7600415486454533398. SKIP: Startup Ignition 6zqJozie1mo, wolfofinsurance 7688385600227003678, Dan Koe 7506244140032724255, saadsells 7483163546717637906, scottseiss 7372333936602582314, melodyplease 7699681013051493645, webdesignkian 7321777097431633157, ClickUp | 2-1+6+3-8 = **2** | **demote** (only with a persistent graphic; see section 4) |
| R4 Split stack: face below, proof above | Riley L, Isenberg L, Dropout S | LOVE: honeycove 7708203727936589086, adamstewart 7701363207578897671, revolutia 7696855710671424790, ben_cord 7699530784599772436, samdespo 7698483535568473396, sabrina 7705827138393378079 (card over face), Glencoco, Jack Craig, Tilbury xfOT2elC2Ok (bubble), Diary of a CEO eMnyT7e1F_8 (stacked interview, hook card on the seam). Caption sits on the seam in all | 2+2-1+20 = **23** | **promote** |
| R5 Day-label spine | CBCB L, Cognition K, Polsia L, Ethier L, Nick L | LOVE: Leila ODALZ_iIjRM, Jensen U3W3rQF5fl0 (DAY N), Tom Gregory DJ4wg4eM1-o, freelancepete, coldcallingonly (scoreboard), Glencoco (clock), Tilbury (clock), Trahan bus LLoO24HLr1o (progress bar), Dean (Day N plate), adamstewart (count-up). SKIP: Abhinav pJlnb_v0FHY, Park | 9+20-2 = **27** | **promote** (top-scoring item) |
| R6 Silence before the verdict | Gibberlink L, Dropout S, Smosh 0, Park S, Comet L, Cognition K | LOVE: coldcallingonly, Glencoco, Jensen (long-form only). Counter-evidence: 12 LOVE shorts are wall-to-wall audio (swerik, tomnoske, donnelly, samdespo, adamstewart, honeycove, revolutia, ben_cord, sabrina, tom.developer, Trahan, Ali) | 3+6 = **9** | **demote** to an optional layer, at most once |
| R7 Premise label, then contradiction | Natalie S, ClickUp S, Noel S | SKIP: Startup Ignition, cameronprofitt 7698979140145253638, Iman 7694300980669598998. No LOVE | -3-3 = **-6** | **drop-source** (every source is SKIP) |
| R8 Speaker colours | RyanGeorge S, Natalie S, Gibberlink L, Smosh 0 | LOVE: Diary of a CEO eMnyT7e1F_8 (speaker-coded captions). SKIP: simonsquibb 7706212255561551126, Iman | -1-1+2+2-2 = **0** | **demote** (keep only for real two-person calls with consent) |
| R9 Pop-out proof card | Cognition K, Notion L, ClaudeCode K, Airrack S, CBCB L | LOVE (real screen, arrow or box on the one number): tom.developer 7693645440335580438, Jack Craig, Dean, Kagan, Cleo N0-ZZ9pLyWw, Glencoco, honeycove, adamstewart, Internet Made Coder 6TQg96fFM0A (Riley already a source) | 5+18 = **23** | **promote** |
| R10 Calm, then impact | DAvella L, Polsia L | Ali MBPHU7aaklM slow push-in open (inferred) | 4+2 = **6** | **keep** |
| R11 Typed truth card | CBCB L, Comet L, Notion L | none new | **6** | **keep** |
| R12 Loop end | ClickUp S, Dropout S, Riley L, RyanGeorge S | SKIP: scottseiss, corporate.bro 7701179084646239501, melodyplease, Noel. Support for the held end: LOVE last shot 3 s or longer in 9/16 shorts vs SKIP 4/13 | -1-1+2-1-4 = **-5** (sources); held-end data supports it | **keep** the held reaction plus real question; re-source to LOVE holds (tom.developer, ben_cord, swerik, DAvella) |
| R13 Plant and pay off | CBCB L, Ethier L, Cluely L | Hormozi "90 DAYS LATER" plant (inferred) | 6+2 = **8** | **keep** |

L = LOVE, K = LIKE, S = SKIP.

### 1b. Patterns P1-P11

| Item | Playbook sources | Other rated matches | Score | Verdict |
|---|---|---|---|---|
| P1 Frame 0 is the story | Dropout S, Smosh 0, Paolo K, Noel S, ClickUp S, RyanGeorge S, Airrack S, Akana 0 | LOVE stakes or timeframe title in the first 3 s (21): swerik 7697032126641835271, freelancepete, donnelly, Jensen, Tom Gregory, IMC, coldcallingonly, Hormozi, Jack Craig, Tilbury, Trahan day1 2Nc9en_coNc, Trahan bus, Glencoco, Dean, Leila, DAvella, Ethier, CBCB, Nick, Notion, tomnoske 7702590531754413333. Also Oscar fYnerEjjEq8 (one-word title cards by 7 s) | -4+44 = **40** | **keep**, re-source to the LOVE list. A static label from frame 0 also appears in SKIPs, so the stakes are what count |
| P2 Premise readable sound-off by 2-3 s | Natalie S, ClickUp S, Noel S, RyanGeorge S, Ethier L, Nick L, Airrack S | LOVE caption at 0 s: swerik, freelancepete, donnelly, Jensen, Tom Gregory, IMC, tomnoske | -1+14 = **13** | **keep** |
| P3 Hard cuts dominate | Noel S, CBCB L, Akana 0, ClickUp S, Gibberlink L, Dropout S | LOVE mostly hard cuts: tomnoske, Glencoco, Tilbury, Dean, Jack Craig, Leila (inferred from breakdowns). Counter: one designed transition in ben_cord, IMC, donnelly, revolutia, McKinnon EXaQ_lU4JIM | 1+12 = **13** | **keep**; allow one signature transition at most |
| P4 Cut fast, hold the payoff | Smosh 0, Natalie S, Cluely L, Notion L, Ethier L, DAvella L, Park S | LOVE holds: tom.developer 7.05 s, ben_cord 5.03 s, swerik 6.08 s, DAvella 6.7 s, Ali 9 s push-in, freelancepete 49 s. Measured: last shot 3.55 s LOVE vs 2.02 s SKIP | 6+10 = **16** | **promote** (measured) |
| P5 Quiet beats, once or twice | Gibberlink L, Dropout S, Smosh 0, Park S, Comet L, Cognition K, Akana 0 | LOVE: coldcallingonly, Glencoco, Jensen. SKIP with dead air: melodyplease, Startup Ignition, corporate.sween 7668329923567799566, wolfofinsurance, saadsells, webdesignkian, cameronprofitt, Dan Koe, ClickUp, Natalie, Noel | 3+6-11 = **-2** | **demote** |
| P6 No music is normal | Riley L, CBCB L, Gibberlink L, Natalie S, Dropout S, Akana 0, RyanGeorge S, Paolo K | Counter (LOVE with a music bed): Polsia, Notion, Comet, Cluely, Jensen, McKinnon. Most audio unverified (inferred) | **4** | **demote** to "music optional; a quiet bed is fine; never a licensed hit" |
| P7 Captions are a design system | Smosh, Natalie, Dropout, Akana, Paolo, RyanGeorge, Riley, Ethier, Airrack, Timo, Isenberg, Nick, DAvella, Polsia | LOVE one accent colour for numbers and keywords: tomnoske (lime), IMC, Jensen, Tom Gregory, Tilbury (yellow), ben_cord (cyan), Cleo (lime), Trahan (green and red pills). Note: 9 of 14 long-form LOVE in one batch have no speech captions; captions are a shorts habit | 8+16 = **24** | **promote** (add the accent colour rule) |
| P8 Visible series device | CBCB L, Cognition K, Polsia L, Ethier L, Nick L, Paolo K | Same 10 LOVE tracker matches as R5 | 10+20 = **30** | **promote** |
| P9 Real proof beats claims | Riley L, CBCB L, Gibberlink L, Cognition K, ClaudeCode K, Park S | Same 9 new LOVE matches as R9, plus Oscar fYnerEjjEq8 (cold open of real headline screens) | 7+20 = **27** | **promote** |
| P10 No CTA, end loops | ClickUp S, Dropout S, Smosh 0, RyanGeorge S, Riley L, Paolo K, Isenberg L | Counter: comment-keyword CTA in samdespo, adamstewart, ben_cord, sabrina (LOVE AI-demo shorts); subscribe cards in long-form | **2** | **keep** (house rule: no "like and follow"; keyword funnels are lead-gen and out of scope) |
| P11 Locked camera is a signature | ClickUp S, RyanGeorge S, Gibberlink L, Riley L, Smosh 0, Dropout S | LOVE locked and static: samdespo, tomnoske, coldcallingonly, Ali _HI_QPwLlGw, Sahil. Counter: 13 LOVE use digital punch-ins (section 2, R19) | 1+10 = **11** | **keep**, amended: locked tripod plus digital punch-ins |

## 2. New patterns (3+ LOVE, not in the playbook)

Phone-only = can Devin make it honestly from his own phone footage and screen recordings.

### R14 Stakes title: a number plus a deadline in the first 3 s

- Seen in 21 LOVE (list under P1). Typical: big 2-line title, 4-7 words, number first, sits over the face from
  0.0 s to about 2.5-3 s. Examples of shape (not content): "N days to do X", "Day N of Y", "I gave myself N hours".
- Phone-only: yes. Our number is days left or tasks, never money (claims.md bans revenue, income, profit, earn,
  results).
- Engine piece: the hook-title block exists (render.py, 0-2.6 s). Add a "stakes" variant: the number in the accent
  colour, the deadline in white.
- Recipe:
  - From: swerik, Jensen, Tom Gregory, Trahan day1, Leila, Nick, Ethier.
  - Hook: "N days left. Today: <one task>." 7 words or fewer, on screen by 0.3 s, held to 2.5 s.
  - Structure: stakes title, then the task, then the attempt, then the state at day end.
  - Rhythm: first cut by 2.1 s; 4-5 cuts in the first 10 s (LOVE 4.5).
  - Captions: the number in the accent colour, sentence case, 2 lines max.
  - Motion: none on the title, one punch-in on the first spoken word (inferred as best fit).
  - Sound: own voice, room tone.
  - Length: 25-60 s.
  - Honesty check: the number is the real count of days left; the task is the real task of that day; no money.

### R15 Running tracker: a progress plate that stays on screen

- Seen in 10 LOVE (list under R5): clock, scoreboard, tick-list, progress bar, Day N plate, count-up.
- Differs from R5: R5 shows the day once for about 3 s; R15 stays on screen and changes when progress changes.
- Phone-only: yes. Values: days left, tasks done today (for example "3/5 shipped"), agents running.
  coldcallingonly uses a money goal; we copy the device, not the number.
- Engine piece: a persistent tracker plate block with a value timeline (keyframed text changes).
- Recipe:
  - From: coldcallingonly, Glencoco, Tilbury, Trahan bus, Leila.
  - Hook: stakes title (R14) or the tracker at zero.
  - Structure: each beat ends with the tracker going up one step.
  - Rhythm: a tracker change every 5-10 s (inferred from Glencoco and Tilbury).
  - Captions: tracker in a fixed corner, outside the caption zone, small, never the first words.
  - Motion: a 150-200 ms tick on change (inferred).
  - Sound: no tick sound needed; optional soft click.
  - Length: 30-60 s.
  - Honesty check: each step must be a real done task, shown on screen or stated with proof.

### R16 Day 1 vs Day N: before and after burst

- Seen in 8 LOVE: Jack Craig, Dean, Ethier, Riley, CBCB, Leila, freelancepete, tom.developer.
- Phone-only: yes, once there is an archive. It needs clips from earlier days of the series.
- Engine piece: an archive clip picker (find day 1 footage of the same thing) and a 2-panel or quick-cut pair.
- Recipe:
  - From: Dean, Jack Craig, Ethier.
  - Hook: "Day 1" clip, then "Day N" clip, 1.0-1.5 s each, labels in the corner.
  - Structure: then vs now burst, then what changed, then the open question.
  - Rhythm: the burst cuts at 1.0-1.5 s; the body at 2-3 s.
  - Captions: hold one caption across the cut to bridge then and now (Dean does this).
  - Motion: same framing in both clips where possible.
  - Sound: own voice over both.
  - Length: 20-45 s.
  - Honesty check: both clips are real and dated; no reordering that implies a false sequence.

### R17 Flash-forward teaser: 1-2 s of later today, up front or near 8 s

- Seen in 7 LOVE: Hormozi ("90 DAYS LATER"), Glencoco (2 s at 8.8 s), Kagan, Jack Craig (proof first), Dean,
  freelancepete (after-state), CBCB. A lighter form of R1.
- Phone-only: yes, if the teaser shot is from the same day.
- Engine piece: an EDL step that copies one late clip to the start or to about 8 s, with a "Later today" tag.
- Recipe:
  - From: Glencoco, Hormozi, Kagan.
  - Hook: stakes title, then a 1.5-2 s teaser with "Later today" in the corner.
  - Structure: stakes, teaser, attempt, payoff where the teaser shot plays again in full.
  - Rhythm: teaser 1.5-2 s; payoff held 3-4 s.
  - Captions: the tag is small and sentence case.
  - Motion: none.
  - Sound: teaser audio ducked or cut on a word (inferred).
  - Length: 30-60 s.
  - Honesty check: the teaser must be from the same day and must appear again in context. claims.md "nothing
    staged or reordered": the tag makes the jump visible, so it is not a hidden reorder. Mark it in the EDL.

### R18 Numbered item card for tool demos

- Seen in 8 LOVE: ben_cord, sabrina, revolutia, samdespo, IMC ("Mistake #N"), Tom Gregory ("TIP"), Ali
  MBPHU7aaklM, Cleo (chapters).
- Phone-only: yes, with screen recordings.
- Engine piece: a "#N" card block plus the split layout (R4) for the screen.
- Recipe:
  - From: ben_cord, sabrina, Tom Gregory.
  - Hook: "N things my agents did today" style title, 7 words or fewer.
  - Structure: #1 card, screen proof, one-line why; repeat; end on the best item.
  - Rhythm: each item 6-10 s; card on screen 0.8-1.2 s (inferred).
  - Captions: number in the accent colour.
  - Motion: card slides in or cuts in; one style per video.
  - Sound: own voice.
  - Length: 30-60 s.
  - Honesty check: real tools and real screens; no mock UI (samdespo, ia_hipster, duncanrogoff use mock cards; do
    not copy that); blur client data.

### R19 Same-take punch-in to hide jump cuts

- Seen in 14 LOVE: tomnoske, donnelly, IMC, Tom Gregory, ben_cord, sabrina, honeycove, revolutia, tom.developer,
  Glencoco, Tilbury (63% of cuts), Ali short (1.3x), Ali long, Dean.
- Phone-only: yes. The engine already does this (`zoom_alternate=True` default in edl.py).
- Engine piece: none new. Keep it on in R0; allow it in R3 (section 4).
- This is a parameter rule, not a separate recipe. Scale 1.15-1.3x on alternate segments (Ali uses 1.3x).

### R20 One accent colour for numbers and keywords

- Seen in 8 LOVE (list under P7).
- Phone-only: yes.
- Engine piece: caption styler rule: numbers and one keyword per line take the accent colour; everything else white.
- Folded into P7 rather than a full recipe. Contrast must stay 4.5:1 or more.

Other LOVE devices seen in fewer than 3 LOVE: stage-direction asterisk captions (Trahan day1 only; Airrack SKIP
also uses it), caption held across a cut (Dean only). Not promoted.

## 3. What to avoid (common in SKIP, rare in LOVE)

| Trait | SKIP | LOVE |
|---|---|---|
| Staged comedy, or a premise with no real stakes | about 17 (11 office skits, 6 sales-call skits or pranks) | 0 as the main frame |
| "Real call" label over a performance | several sales skits | 0 |
| One actor playing several roles | corporate.bro, corporate.sween, simonsquibb, Iman (inferred) | 0 |
| One static caption, no caption system | most skits | rare |
| Zero cuts and no proof on screen | Startup Ignition, wolfofinsurance, Dan Koe, saadsells, webdesignkian | 0 (LOVE one-takes carry a tracker or graphics) |
| No progress or number device | most SKIP | rare: 31 of 42 LOVE show a number, day or tracker (inferred count from sections 1-2) |
| Slow start (first 15 s slower than the body) | 9/13 SKIP shorts | 4/16 LOVE shorts |
| Short end (last shot under 3 s) | 9/13 | 7/16 |
| Crewed long-form: licensed music, no captions, stock or drone footage | Casey, Tom Scott, Will Tennyson, Home Cafe, Park, Timo | 0 |

Not discriminating (common in both, so not a reason to drop anything): no CTA, a premise label from frame 0, no
music, fast raw cut rate.

LOVE items we must not copy as content (copy the device only):
- Money figures: swerik, freelancepete, donnelly, coldcallingonly, Dean, Glencoco, Tilbury, Kagan.
- Staged or stock material: revolutia (Minecraft stock), IMC (staged actors), McKinnon (acted hook), Cluely
  (actors), Ethier (placebo setup).
- Mock UI: samdespo cards (LIKE: ia_hipster 7700930204788641056, duncanrogoff 7700349941637500173).
- Comment-keyword CTAs: samdespo, adamstewart, ben_cord, sabrina.

## 4. Parameter changes to the selectable recipes

### R0 daily (default)

| Parameter | Now | Change to | LOVE evidence |
|---|---|---|---|
| zoom_alternate | True (engine default) | keep True; scale 1.15-1.3x | 14 LOVE use punch-ins (R19) |
| First cut | not set | target by 2.1 s, hard cap 3.0 s | LOVE first cut 2.12 s; LIKE 3.1 s |
| Shot length, first 15 s | not set | median target 1.6 s | LOVE 1.64 s; 12/16 open faster than the body |
| Shot length, rest | not set | median target 2.0-2.8 s | LOVE rest 2.0 s; p75 2.84 s |
| Cuts in the first 10 s | not set | 4-5 | LOVE 4.5 |
| Last shot | end-question card only | hold the final reaction 3-4 s, then the end question 2 s or less | LOVE last 3.55 s vs SKIP 2.02 s; 9/16 vs 4/13 |
| Hook | hook-title 0-2.6 s | keep; add the R14 stakes variant (number plus deadline, accent colour) | 21 LOVE stakes titles |
| Day label | whole cut from 0 s (R0; only recipe formats put it after the hook) | move it to 2.6-5.6 s, after the hook (needs a render change and its pinned test); offer the R15 tracker once built | 10 LOVE trackers |
| Length | 20-45 s | keep 20-45 s default; up to 60 s opt-in when the story needs it | LOVE shorts dur: median 57 s, range 29-94 s over 17 entries (Sol re-check) |

### R2 retake-ladder

| Parameter | Now | Change to | Evidence |
|---|---|---|---|
| Default use | selectable | keep selectable, never default | sources score 0; 2 of 3 sources are SKIP skits |
| Last rung | same rhythm | hold the final rung 3-4 s | LOVE last shot 3.55 s |
| zoom_alternate | False | keep False (same framing is the device) | no LOVE counter-evidence |
| Rungs | 3-5 | 3-4, each rung 1.5-3 s | LOVE median shot 1.67 s; p75 2.84 s (inferred fit) |
| silence_beats | one, 0.6-1.5 s | allow zero; at most one | P5 scores -2; wall-to-wall audio in 12 LOVE shorts |
| Add | - | a visible attempt counter (R15 plate "Take 3") | Nick, the only LOVE source |

### R3 one-take

| Parameter | Now | Change to | Evidence |
|---|---|---|---|
| caption_rate max gap | 4.5 s | 2.5 s | Ali _HI_QPwLlGw changes graphic state about every 2 s; coldcallingonly shows a word every 0.3-0.5 s |
| Required layer | none | a persistent tracker (R15) or a proof element (R9) | LOVE one-takes all carry one; 7 SKIP one-takes do not |
| Push-in | one slow push-in | keep; allow one 1.15-1.3x punch-in at the payoff | Ali short 1.3x |
| max_pause | 1.2 s (pauses 0.5-1.2 s kept) | 0.8 s; keep at most one pause over 0.5 s | P5 and R6 demoted; SKIP one-takes carry dead air |
| Length | 15-30 s | 15-35 s | Sahil 33 s; Ali about 94 s window (inferred; long for us) |
| Default use | selectable | keep selectable, not default | R3 scores 2: LOVE 3 vs SKIP 7 one-take shorts |

### Decisions after the GPT-6.1 Sol review (2026-11-20)

The sample is small (16 edited LOVE shorts, 3 LOVE one-takes), so the numbers are targets for the editor, not QC gates.
Applied in `recipes.py` (settings, advisory) and the editor role:
- R0: first cut near 2.1 s (no hard cap); 4-5 cuts in the first 10 s; body shots 2.0-2.8 s; end on 3-4 s of moving footage
  with speech, then the question in 2 s or less (added silence would fail `cuts.dead_air`, frozen padding `cuts.freeze`).
- R2: never the default, real attempts only, prefer 3-4 rungs (3-5 accepted), no rung cut short; 0-1 silence beats (QC already allows 0).
- R3: never the default; length 15-35 s (QC changed); aim for a caption every 2.5 s with the 4.5 s QC limit kept.
Not applied: R2 final-rung hold, R3 required tracker (the loved Sahil short has none), R3 payoff punch-in, R3 0.8 s pause cap.
Open, needs a render change: R0 day label after the hook; R0 zoom scale (renderer already pushes 1.00-1.16).
R17 flash-forward: Devin approved it as a labelled exception to recorded order (2026-11-20): 2 s or less of a later moment of the same day,
tagged "Later today", shown again in its real place.

## 5. LOVE coverage index (all 42)

| id | Short name | Where used |
|---|---|---|
| 7697032126641835271 | swerik | P1, P2, P4, R14 |
| 7665026225328377091 | freelancepete | R1, R5, P1, P4, R16, R17 |
| 7702590531754413333 | tomnoske | P1, P2, P7, P11, R19 |
| 7670155017696873750 | donnelly | P1, P2, P3, R19 |
| 6TQg96fFM0A | Internet Made Coder | R9, P1, P7, R18, R19 |
| U3W3rQF5fl0 | Jensen Tung | R5, R6, P1, P6, P7, R14 |
| DJ4wg4eM1-o | Tom Gregory | R5, P1, P7, R14, R18, R19 |
| fYnerEjjEq8 | Oscar Lindhardt | P1, P9, section 0: cold open of real headline screens, one-word title cards, first cut 1.46 s |
| 7698483535568473396 | samdespo | R4, P10, P11, R18, section 3 |
| 7701363207578897671 | adamstewart | R4, R5, R9, P10 |
| 7708203727936589086 | honeycove | R4, R9, R19 |
| 7696855710671424790 | revolutia | R4, P3, R18, R19, section 3 |
| 7699530784599772436 | ben_cord | R4, P4, P7, R18, R19 |
| 7705827138393378079 | sabrina | R4, R18, R19 |
| 7693645440335580438 | tom.developer | R9, P4, R16, R19 |
| 7634554489244060958 | coldcallingonly | R3, R5, R6, P1, P11, R15 |
| xRxVpjeHmeA | Hormozi theme park | R1, R13, P1, R17 |
| zuabKT1sPEc | Dean Johnson | R1, R5, R9, R16, R17, R19 |
| CkTX95lULYs | Glencoco | R1, R4, R5, R6, R9, R15, R17 |
| 1r0eyM7suUg | Jack Craig | R1, R4, R9, R16, R17 |
| xfOT2elC2Ok | Mark Tilbury | R4, R5, P7, R15, R19 |
| 2Nc9en_coNc | Trahan day1 | P1, P7, R14 |
| LLoO24HLr1o | Trahan bus | R5, P1, R15 |
| lBKfWcPT-Ug | Kagan | R1, R9, R17 |
| EXaQ_lU4JIM | McKinnon | P3, P6, section 3 |
| MBPHU7aaklM | Ali Abdaal systems | R10, R18, R19 |
| N0-ZZ9pLyWw | Cleo Abram | R9, P7, R18 |
| _HI_QPwLlGw | Ali Abdaal financially free | R3, P4, P11, R19, section 4 |
| ODALZ_iIjRM | Leila Hormozi | R5, P1, R15, R16 |
| 7705813515499605261 | Sahil | R3, P11, section 4 |
| eMnyT7e1F_8 | Diary of a CEO | R4, R8: stacked split, hook card on the seam, role tag with arrow, speaker-coded captions |
| ovLAIhbk3ek | Isenberg | R4, P7, P10 |
| 7690318295072787743 | Riley | R4, R9, R12, P6, P9, R16 |
| OpsGJaijG10 | Polsia | R1, R5, R10, P6, P8 |
| FWkVBjcVw18 | CBCB | R1, R5, R11, R13, P8, R16, R17 |
| EtNagNezo8w | Gibberlink | R3, R6, R8, P3, P5, P11 |
| YeldJ4UezDQ | Comet | R6, R11, P5, P6 |
| Rz3LD7u2KX8 | Cluely | R13, P4, P6, section 3 |
| R1cF4T4lgI4 | Notion | R9, R11, P1, P4, P6 |
| NoITOvzX5Kg | DAvella | R10, P1, P4, R12 |
| 1OotnhyXNKk | Ethier | R5, R13, P1, P2, R14, R16 |
| wfTISOEGVqQ | Nick | R2, R5, P1, P2, P8, R14 |
