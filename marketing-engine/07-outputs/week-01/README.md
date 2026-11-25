# Week one plan: Mon 2026-11-23 to Sun 2026-11-29

A proposal for the team to accept or change at the Monday review. Nothing in this folder posts,
sends or spends. The data is in `plan.json`; offer routing is in `offers.md`; `check.py` checks
both against the sources.

```
python3 marketing-engine/07-outputs/week-01/check.py                          # the plan
python3 marketing-engine/07-outputs/week-01/check.py --first-post 2026-11-25  # a proposed first-post date
```

Sources: `BRIEF.md` (wins over everything else), `meeting/decisions.md`,
`marketing-engine/00-research/reference-videos/PLAYBOOK.md`,
`marketing-engine/07-outputs/phone-edits/footage-index.json` and `rights.json`, `data/events.jsonl`,
`research/07-aeo-baseline/baseline-2026-11-19.md`.

## 1. Production dates and publish dates are separate

- **Production dates are fixed** (section 5). Filming starts at the Nov 23 meeting (ZAB-17).
- **Publish dates are not set.** The first public post date is open (BRIEF.md sections 2 and 7a,
  ZAB-53). The seven videos have slot numbers 1 to 7, not dates. When a person records the
  first-post date P, slot n goes out on P + (n - 1) days unless the team reorders them.
- A slot goes out only after its last production day, so edit, QC and approval have a day. With
  this calendar the **earliest first post is Wed Nov 25** (slot 1 is edited Tue 24). The
  `--first-post` check tests a proposed date and prints each slot's label.
- Each post still needs a person's approval of the exact file and text.

## 2. Countdown labels

The corner label is `N days left`, counted to Thu 2027-01-14 (soft launch, BRIEF.md section 2). It is
rendered from the **real publish date**, not the production date. It never appears as the first words
of a video. Check: Nov 17 = 58 and Nov 19 = 56, which matches the phone edits.

| If published on | Mon 23 | Tue 24 | Wed 25 | Thu 26 | Fri 27 | Sat 28 | Sun 29 |
|---|---|---|---|---|---|---|---|
| Label | 52 days left | 51 days left | 50 days left | 49 days left | 48 days left | 47 days left | 46 days left |

- When the footage is older than the publish date, the first scene carries a small stamp such as
  "Filmed Nov 19". The label and the picture then never disagree.
- The baked-in cards in the current edits are wrong on every week-one date and must be re-rendered.
  Edit A has "56 DAYS LEFT". Edit C has "58 DAYS LEFT" at frame 0, "56 DAYS LEFT" on the IMG_0311
  segment and the "DAY 03" end card.
- On and after Jan 14 there is no countdown label until the team picks one.
- **Open: one numbering system (team call).** There are three systems now:
  - the brief's "Day 1 of 58", counted from Nov 17
  - the engine calendar's "Day 1 of 66", with Day 1 = Nov 23
  - the phone edits' "N days left"

  PLAYBOOK R5 says to use one device for the whole series. "Day 1 of 58" is Devin's preferred hook
  (ZAB-17). Until the team picks, this plan uses "days left", because it is true on any publish date
  before Jan 14.

## 3. Consent (`meeting/decisions.md`, ZAB-3 correction of 2026-11-17)

| Person | Rule this week |
|---|---|
| Meagan | She is not a public face. She may appear in the first OR the last video, and only after her yes is recorded. Today `rules.json` `meagan_on_camera_days` is empty. Slot 1's default cut is Devin only (IMG_0284 and IMG_0311). The table excerpt (IMG_0285, 20.7-25.3 s) is added only with her yes and Alex's yes to that exact excerpt, and only if slot 1 really is the first public post. She is in no other cut or shot list. She may be named in speech, and on a card if she agrees. |
| Alex | Pending in `rights.json`. Slot 1's table excerpt and the name-pick video show him only after his yes is on ZAB-17. |
| Greeting-card lead | `review_needed`. Her business details are muted and kept out of captions unless she gives written OK. These are the business type, the 1,500 cards, the 19 years, the hand-created designs and the Publisher files. `plan.json` marks each detail absent or redacted for every segment of slot 2. The request to her is a held draft: `drafts/lead-permission-HELD.md`. |
| Money lines | "A million dollars a month" (IMG_0284) and "50K per month" (IMG_0285) stay out of every cut (claims rule 2). |

Brand flags: `name_approved` and `price_approved` are both false. So no name and no price appears on
screen or in speech.

## 4. The seven videos and the spare

Each video has a recipe (R-numbers from PLAYBOOK section 2), an audience, an offer (see `offers.md`)
and a next step. The full shot lists, fixes and gates are in `plan.json`.

| Slot | Video | Real story (source) | Footage | Recipe | Audience | Offer |
|---|---|---|---|---|---|---|
| 1 | Three friends, one deadline | Nov 17 kickoff plus the Nov 19 call verdict (IMG_0284, IMG_0311; evt_73cc1d1c898db01a450e) | Edit C re-cut as C v2: a 12 s moment, Devin-only by default, three hook variants | R7, R1, R12, R5 | Everyday viewers, solo starters | New-business launch |
| 2 | Take 5 | Five takes of the pre-call intro, then "that was terrible" (IMG_0306-0311) | Edit A re-cut as A v2: "Rehearsals" in recorded order, lead details muted, 30-40 s | R2, R6, R12, R5 | Founders who dread sales calls | Established studio |
| 3 | Picking a name | Nov 23 name pick, 5 ideas each (evt_4470b7b0dc40bfd4e5db, ZAB-51) | Shot list, filmed Mon 23: Meagan framed out, no name idea readable or audible | R1, R3, R6, R12, R5 | Solo starters naming a business | New-business launch |
| 4 | Seventy hours, plus AI | Hours 40/15/15 (evt_a78b8b44ee15471cd38e, ZAB-46) | Shot list, filmed Mon 23 | R11, R3, R12 | Builders, part-time founders | New-business launch |
| 5 | Where do I even start | Who we serve: website, social, portfolio (evt_1a7cb3e2d762c64f2977, room notes) | Shot list: split stack with a real screen | R4, R9, R12, R5 | People starting alone | New-business launch |
| 6 | Would an AI name you | Leads with the buyer outcome (being named when a customer asks an AI who to hire). Evidence: Nov 19 baseline, 16 category questions in six test setups, Google AI Mode 5/16, the other five 0/16 (evt_186a8429a2bb51eeda88) | Shot list: real dated screen plus a proof card | R9, R4, R6, R12, R5 | Established owners | Established studio |
| 7 | After the call | What happened after the Nov 19 call (IMG_0311) | Shot list, filmed Fri 27 only if there is a real, dated update | R10, R11, R12, R5 | Founders, small-business owners | Established studio |
| spare | Every task on one board | The ZAB board set up Nov 17: 96 tickets, 10 weekly cycles (BRIEF.md section 4) | Shot list: board screen plus a typed card | R11, R9, R12, R5 | Solo starters | New-business launch |

Slots 3 and 7 do not know their ending yet, so each has two written endings and the true one is
chosen. For slot 3, the title, hook and caption are chosen from the same verified outcome. If nothing
real and dated happened by Friday, slot 7 moves to week two and the spare W1-SP takes its place. No
outcome is implied that did not happen. Each video also has a `viewer_action` in `plan.json`. In
week one it is "answer the question" or nothing, because no tested link exists yet.

Speaker colours (R8) are not used. They need both Alex's and Meagan's yes.

## 5. Production calendar (fixed)

| Day | Work | People |
|---|---|---|
| Mon 23 | Review meeting. Record the consent answers (`drafts/consent-ask-team.md`), the first-post decision and the name pick. Then film W1-03, W1-04 and the talking half of W1-05, under an hour in total. | Devin, Alex, Meagan |
| Tue 24 | Edit W1-01 (three hook variants), W1-02 and W1-04. QC. Open the approval requests. | Video Editor, Motion Designer, QC Judge, Gatekeeper |
| Wed 25 | Edit W1-03 and W1-05. Devin records the screen captures for W1-05 and W1-06. | Video Editor, Devin |
| Thu 26 | Thanksgiving. No production, and nothing needs a person. | none |
| Fri 27 | Edit W1-06. Film W1-07 only if there is a real update; otherwise record the board screen for W1-SP. | Video Editor, Devin |
| Sat 28 | Edit W1-07 or W1-SP. | Video Editor, Motion Designer |
| Sun 29 | 18:00 Intel Scout refresh. The Chief drafts week two from the real results and the open consents. | Intel Scout, Marketing Chief |

## 6. What a person must decide or do

1. Meagan: yes or no to the IMG_0285 excerpt in the first video, picture and voice (ZAB-3, ZAB-17).
2. Alex: yes or no to that excerpt and to the name-pick video (ZAB-17).
3. The first public post date (ZAB-53). The earliest date the calendar supports is Wed Nov 25.
4. The countdown system for the series: days left, Day N of 58, or Day N of 66.
5. The name (ZAB-51). It stays hidden in W1-03 until `name_approved` is true.
6. Whether to send the held permission request to the lead, sent from Devin's own account.
7. A test booking on `/book`, plus the launch-offer page and the bio link (see `offers.md`).
