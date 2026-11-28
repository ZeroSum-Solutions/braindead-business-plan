# APE SHIP mobile — product and design plan

Written 2026-11-25 by Claude Fable 5.2 at Devin's request. Status: plan v0, not yet a logged team decision.
Scope: the iPhone app. This file is the brief for the first Paper design pass and for the build.

Sources read: the Savee study clone (`/Users/zero-suminc./projects/clones/savee-ios-clone/` — `COPYRIGHT.md`,
`docs/STORIES.md` (story map and M1 in full; 67 stories, 4 done), `docs/research/BEHAVIOR.md`,
`docs/research/MOTION.md`, screens 06, 22, 37); Devin's Savee saves of 2026-11-25 and the "ai chat" board (56 saves viewed as images); the APE SHIP logo-reveal set;
`BRIEF.md`, `README.md`, `plans/v3-launch-plan-jan14.md`, `meeting/decisions.md`; the Savee + Paper pipeline plan.

## 0. Conflicts with BRIEF.md and v3, and the call made here

BRIEF.md wins until the team logs a change. Each line below needs one `plane/decide.sh` entry.

| # | Conflict | Call made in this plan |
|---|---|---|
| 1 | BRIEF serves makers, creators and solo operators. Devin now says SaaS and e-commerce first. | Follow Devin. E-commerce already fits (makers who sell goods). SaaS founders are a new segment. |
| 2 | The name "APE SHIP" is not in BRIEF.md or `decisions.md` (name pick ZAB-51 is not logged). | Use APE SHIP as the product name. Log it. |
| 3 | v3 has no mobile app. The product is a web portal plus a web canvas (`canvas/app/`). Devin's 40 hours a week are already full. | The app is a thin native client of the same portal, agents and canvas. Jan 14 = a TestFlight build for the friends-and-family cohort, not an App Store release. |
| 4 | v3 bars Paper from the product canvas (Paper ToS 4(iv)). | Paper is the design tool for this pass only. The in-app canvas is the v3 canvas (Excalidraw board view) in a web view. |
| 5 | BRIEF: a person approves every send, post, spend and exact client-data write. | Kept, and made stricter on a phone: these four confirm by touch on the exact payload. A spoken "yes" never approves them. Sponsor talks approve per message. |
| 6 | Prices are $49 / $99 / $499 a month, no free trial. Apple has rules for in-app subscriptions. | Sign-up and billing stay on the web (Stripe). The app is sign-in only at launch. Check the current App Store rule before any public release (risk R6). |
| 7 | BRIEF: no faceless channels; AI avatars open (ZAB-54); paid ads tabled (ZAB-47). | The user films. Agents edit and schedule. No avatar video. Campaigns are organic, email and sponsors. No ad buying in the app. |
| 8 | BRIEF: no copying of third-party catalogues (Savee, Rebrand Gallery). | Boards hold only the user's own and agent-made assets. Inspiration is a links-only panel, as in v3. |

- **2026-11-26, Devin:** the base is Savee's iOS design with Savee's own colours, and one bottom bar that morphs
  into the agent chat. DESIGN.md wins over §7 and over the §11 composer and palette bullets.

## 1. Product thesis and first users

APE SHIP is a company in your pocket. You talk to one orange agent, and a team of AI employees plans the
business with you, writes the PRD, builds the brand, the site and the store, and then runs the daily work:
content, campaigns, sponsors, product listings and tasks. You approve the things that cost money or reach
real people. Everything else gets done. The brand promise comes from the logo films: **small beats big**
(one person with a crew of agents beats a staffed company) and **complex becomes simple** (a whole control
panel collapses into one orange button — in the app, that button is the orb).

First users, in this order:

1. **E-commerce founders**: one to three people who sell physical or digital goods on Shopify or Etsy.
   They need product shots, listings, a brand and a steady content rhythm. They already live on the phone.
2. **SaaS founders**: solo or two-person teams with a product and no marketing arm. They need positioning,
   a launch site, a content engine and sponsor or partner outreach.

Not first: agencies, enterprise seats, local services. The $499 tier stays on the web portal.

## 2. The agent team

The user talks to one agent. The rest work in the background and show up as named helmets in the status
pill. Eight roles; names are working names. No role gets its own colour: orange belongs to the orb.

| Role | Working name | What it does | Maps to v3 role |
|---|---|---|---|
| Chief | Ham | The voice. Intake, planning, PRD, routing, the daily brief. Owns every approval card. | — (new) |
| Brand designer | Ink | Palette, type, logo routes, motion idents, brand boards. | canvas agents |
| Builder | Forge | Website, landing pages, store theme, domains, launch checks. | Mish `od agency build` |
| Producer | Reel | Scripts, shot lists, edits the user's footage, captions, covers, schedules posts. | UGC/video maker |
| Marketer | Loop | Campaign plans, email, AEO/SEO pages, the content calendar. | content + SEO/AEO writer |
| Partnerships | Deal | Sponsor research, outreach drafts, negotiation drafts, deal tracking. | sales-ops agent |
| Merchant | Stock | Product shots, listings, AI descriptions, prices, Shopify and Etsy uploads. | — (new) |
| Operator | Tick | Tasks, schedule, invoices, Stripe reads, weekly numbers. | — (new) |

**Approval matrix.** "Touch" = an approval card confirmed by press-and-hold on the exact payload.

| Action | Agent may do alone | Needs the user's touch |
|---|---|---|
| Plan, research, draft, design, edit video, write copy | Yes | — |
| Save drafts to boards, create tasks, propose a schedule | Yes | — |
| Read connected accounts (store, social, calendar, Stripe) | Yes, after the one-time connect | Connecting an account (OAuth) |
| Publish a site or a store theme | — | Yes, per launch |
| Post or schedule a public post | — | Yes, one hold per post. No batch approval. |
| Send any message to a real person (sponsor, customer, email list) | — | Yes, per message, including every counter-offer |
| Create or change a live product, price or inventory | — | Yes, per listing, with a before/after diff |
| Spend money (domain, plan, credits, sponsor deal, refund) | — | Yes, per charge, with the amount and the payee |
| Delete anything without a backup | — | Yes, and never by voice |

Every approval writes a receipt (who, what payload, when) that the user can open from Today.

## 3. Core journeys

### J1. Ground zero to launch
1. **Open.** The glass voice home is the whole screen. The orb says one line and listens.
2. **Talk it out.** The user describes the idea. Ham asks one question at a time. When a tap is faster than
   a sentence, a card pops up: choice chips, a fact slip, an account match ("Are these your accounts?").
3. **PRD.** Ham drafts the PRD in sections (problem, buyer, offer, price, channels, 30-day plan). Each
   section arrives as a PRD card: approve, edit by voice, or redo. The finished PRD is a document tile.
4. **Identity.** The glass drops to the pill and the board grid shows through. Ink has filled five boards:
   Brand, Logo, Motion, Email, Marketing. The user picks with palette and logo-route cards. Picks become
   the brand tokens that every other agent uses.
5. **Canvas.** A swipe from the left edge pulls the canvas in. The user chats (text or voice) and the crew
   makes brand pieces, site pages and marketing material on artboards.
6. **Launch.** "Launch it" opens the launch check: domain, pages, store, payments, legal lines. Each line
   is green or has one fix. Press and hold the launch control. The site or store goes live.

Done when: a new user with no assets has a PRD, a picked identity and a live page from the phone alone.

### J2. The daily run loop
1. Morning: the status pill shows "3 for you". Ham gives a 20-second brief by voice.
2. **Today** (swipe from the right edge) lists approvals first, then the user's tasks, then the schedule.
3. **Film.** A task says "Film: 3 clips, 20 s each" with a shot list. The camera opens with the script as
   a teleprompter strip. Clips land on the Producer's desk.
4. **Edit.** Reel cuts, captions and covers the clips. A post preview card comes back with the caption, the
   cover and the proposed slot.
5. **Post.** The user approves by touch. The post goes out at the slot (see section 9 for how at launch).
6. Evening: Tick logs what shipped and what moved (orders, sign-ups, replies).

### J3. Campaign and sponsors
1. The user says "plan the spring drop". Loop returns a campaign card: goal, 3 content pillars, a 4-week
   calendar, email beats. Approving it creates tasks and schedule slots; it publishes nothing.
2. Deal builds a sponsor shortlist with a fit reason for each. The user picks names with chips.
3. Deal drafts each first message. Each message is one approval card. Nothing sends without a touch.
4. Replies come back as an offer card: their offer, Deal's advised counter, the floor the user set.
   The user accepts, counters (a number stepper) or passes. Each counter is its own approved message.
5. A signed deal becomes tasks (deliverables, dates) and an invoice draft for Tick.

### J4. Product shots to store
1. The user photographs a product on any surface. Stock cuts it out and makes studio shots and one
   lifestyle set in the brand style (Higgsfield first, per the billing lanes).
2. Stock writes the title, description, tags, variants and a price suggestion with its reasoning.
3. A listing card shows it as the shopper will see it. The user edits by voice or by tapping a field.
4. Approve by touch. Stock creates the product on Shopify (as a draft first, then active on a second
   touch) or on Etsy. The product tile on the Shelf board (Shelf is the board; Stock is the agent) flips from Draft to Live.

## 4. Information architecture and navigation (iPhone)

Note: the Savee iPhone layout was never observed. `BEHAVIOR.md` marks the tab bar, drawer and hero zoom as
"inferred, not observed"; every capture is the Mac/iPad build. APE SHIP does not copy that inferred layout.

**One ground, one glass, two side panes, sheets for everything else. No tab bar. No hamburger.**

```
            [ status pill: crew + "for you" count ]          <- top, tap = Crew sheet
 CANVAS  <-  |            GROUND: THE GRID            |  ->  TODAY
 (left pane) |  boards · documents · Shelf (products) |  (right pane)
 swipe right |                                        |  swipe left
 from left   |   [ GLASS: orb + ask field + mic ]     |  from right
 edge        |   pill -> half -> full (voice home)    |  edge
```

| Surface | What lives there | How you get there |
|---|---|---|
| **Glass** (voice home) | The orb, the live transcript, generative cards. Full height during setup and any voice session; a pill at the bottom otherwise. It never leaves the screen: that is "sticky". | Tap or drag the pill up. Long-press the orb anywhere to talk at once. |
| **Grid** (ground) | Boards (Brand, Logo, Motion, Email, Marketing), documents (PRD, plans), and **Shelf**: the products and services board, which is also the public catalogue page. | It is the root. Drag the glass down. |
| **Canvas** (left pane) | The artboard canvas plus a chat dock (text or voice). | Swipe right from the left edge on the root, or tap the left pillar handle. |
| **Today** (right pane) | Approvals, tasks, schedule, receipts, weekly numbers. | Swipe left from the right edge on the root, or tap the status pill count. |
| **Sheets** | Board detail, tile detail, PRD, launch check, post preview, product detail, Crew, connect, settings. | Tap. Sheets appear at once from the bottom edge over a still, undimmed ground, and close with a short fade. |

Rules:
- Edge swipes work only on the root (grid or glass at pill). Inside a pushed board the left edge is the
  system back gesture, so the canvas opens from the pillar handle there. Each pane has a visible 4×44 pt
  pillar on its edge, so the gesture is never hidden.
- Depth is two levels at most: root → board → sheet. Anything deeper becomes a sheet on a sheet.
- Settings, billing link, connected accounts and sign-out sit in one sheet behind the avatar at the top right
  of Today. Nothing else gets a menu.
- Search is a mode of the glass pill: type or ask "show me the logo routes".

## 5. The voice agent screen

**The surface.** A slab of thick, dark-tinted glass over the grid. At full height it covers the screen from
the status pill down, with a 10 pt margin on each side and a 36 pt radius, so the ground stays visible at the
edges and blurred through the body. It has real thickness: a 6 pt lit rim, a top highlight, a dark inner
bottom edge (recipe in section 7). The orb's orange light bleeds into the glass from below, so the slab
reads as lit from inside.

**Sticky.** The glass has three detents: pill (64 pt), half (46% of height), full. It drags with viscous
resistance (a finger moves it 1:0.85) and rubber-bands past the ends. It snaps to the nearest detent. It
cannot be dismissed. While the agent holds a blocking card it will not drop below half.

**The orb.** One orange sphere seen through a glass dome: Ham's visor, and the "one orange button" from the
helmet film. 132 pt at full, 72 pt at half, 40 pt in the pill. Core gradient `#FFC07A → #FD5C0E → #B93A00`.

| State | Orb | Glass and pill | Sound and haptic |
|---|---|---|---|
| Idle | Breathes: scale 1.00 ↔ 1.03 over 4 s. Slow inner drift. | Under-glow at 12%. | — |
| Listening | Grows to 1.12. The rim bends with mic level (40 ms attack, 240 ms release). | Under-glow at 22%. Live caption of the user's words. | Soft tick on start. |
| Thinking | Shrinks to 0.90. The core becomes a 5×5 dot matrix that sweeps. | Status pill shows one plain line ("Reading your shop"). | — |
| Speaking | Lobes pulse with speech level. | Words appear as spoken. | — |
| Handing off | A small satellite leaves the orb, flies to the status pill and docks as the agent's helmet. The orb keeps a thin ring. | Status pill: "Reel is cutting 3 clips". | Light impact on dock. |
| Waiting for you | Still. A ring with one gap rotates once every 6 s. | The card pulses its confirm control once. | — |
| Muted / offline | Hollow grey ring, no fill. | Line of text says why. Text input still works. | Warning on entry. |

**Transcript.** Captions are always on. The glass shows the last two turns only: the user's words in
`ink-2`, the agent's in `ink`. Words arrive one at a time. Older turns slide up and fade at the top edge.
Pull down inside the glass to open the full history sheet. Cards stay in the history as collapsed receipts.
Typing is the same thread: tap the ask field in the pill and the keyboard comes up under the glass.

**Interruption.**
- Barge-in: when the user speaks over the agent, the audio ducks within 150 ms and stops within 300 ms. The
  orb snaps to Listening. The unspoken part of the line dims in the transcript.
- Tap the orb to stop the agent. Press and hold the orb for push-to-talk in a noisy room.
- When a card is up, the agent says its one line and then waits. It does not talk over a decision.
- Touch wins: tapping a card never cuts the audio unless the tap resolves the card.
- Voice can answer chips, slips and pickers. Voice can never approve money, posts, sends or store writes.

**Voice stack requirement.** Streaming speech in and out, barge-in, under 800 ms to first audio, captions
from the same stream. The prototype uses Apple's on-device speech and system voices (no cost). A paid
real-time voice vendor is a new spend and is Devin's call (section 10, R3).

Anchors: orb states list [Orb tqdW0h0](https://savee.com/i/tqdW0h0/) (idle, listening, thinking, speaking labels) ·
orange orb in a glass sphere [Orb a6EuuA4](https://savee.com/i/a6EuuA4/) · orb inside a nav pill
[Orb mDx5wF6](https://savee.com/i/mDx5wF6/) · orange dot-matrix "Thinking" [Loading 6z7wQHW](https://savee.com/i/6z7wQHW/) ·
glass lens over heavy type [Liquid Glass Cwn4UP2](https://savee.com/i/Cwn4UP2/) · lit dark phone frame with one bottom
button [Motion eYZF_hM](https://savee.com/i/eYZF_hM/).

## 6. Generative UI catalogue

The agent never sends layout. It sends a typed card (`type`, `payload`, `blocking`, `risk`) that matches a
schema; the app draws the native card. Unknown types fall back to a text line. Shared rules:

- **Enter:** a card launches out of the orb: it starts at the orb's centre at 20% scale and 0 opacity and
  rises to its place with `spring-launch`. The orb dips to 0.94 and recovers. Light impact on landing.
- **Place:** cards sit in the glass above the orb. One card is active. Up to two more show as 8 pt peeks.
- **Exit, resolved:** the card collapses to a one-line receipt chip that slides up into the transcript
  (`spring-settle`). Success haptic.
- **Exit, deferred:** swipe the card to the right; it flies to the right edge and lands in Today.
- **Risk cards** (money, post, send, store write) have a hold control: press and hold 0.8 s while an orange
  line fills the card's border; haptic ramps and ends in a firm impact. Release early = nothing happens.

| # | Card | Shows | Interaction | Motion detail | Anchor |
|---|---|---|---|---|---|
| 1 | **Chips** | 2–6 short answers, one line of context | Tap one (or several, then Done). Voice works. | Chips pop in a 30 ms stagger; the chosen chip fills orange, the rest fall away. | "Get started, 1 of 5" pill [Onboarding mLlncKr](https://savee.com/i/mLlncKr/) |
| 2 | **Fact slip** | 3–5 facts the agent heard (name, price, buyer) as an editable sentence | Tap a highlighted word to fix it; "Looks right". | Highlighted words underline in sequence as the agent reads them. | sentence-style status card [Contact List sgZeEle](https://savee.com/i/sgZeEle/) |
| 3 | **Account match** | Found accounts as rows: avatar, handle, platform, followers, a match reason | Toggle each row; "These are mine". A wrong row flips to "Not me". | Avatars fan out from a stack into rows. | stacked-avatar invite pill [Invite tFzqJkG](https://savee.com/i/tFzqJkG/) |
| 4 | **PRD section** | Section title, 4–8 lines, a "1 of 6" tick rail | Approve, "Change…" (voice edit, diff in orange), Redo | Approved sections stack as thin slabs under the card. | glass reasoning panel with timed steps [Agentic reasoning Tv6U4bb](https://savee.com/i/Tv6U4bb/) |
| 5 | **Palette picker** | 3 palettes as full-bleed swatch strips with a mini brand sample each | Swipe sideways; tap to pick; long-press a swatch to swap it. | The whole glass under-glow takes the focused palette for 600 ms, then returns to orange. | named-swatch palette board [Branding lvWb2Tv](https://savee.com/i/lvWb2Tv/) |
| 6 | **Logo routes** | 3 routes (wordmark, symbol, combination) on black and on white | Tap to enlarge; pick one; "More like this". | The picked route drops into place "with weight" (`ease-drop`), the others slide off. | identity sheet with mark, palette and uses [Orven identity P9A3u3Y](https://savee.com/i/P9A3u3Y/) |
| 7 | **Slot picker** | A week strip with 3 suggested slots and the reason ("your buyers are on at 7 pm") | Tap a slot or drag the marker; Confirm. | The marker snaps with a selection tick. | island with a meeting row and time [Dynamic Island 1_QTrBV](https://savee.com/i/1_QTrBV/) |
| 8 | **Approval ticket** (risk) | Amount in large mono digits, payee, what it buys, the budget bar after the charge | Hold to approve; Decline; "Ask why" | A ticket shape with a torn edge; on approve the stub tears off and flies to Today as a receipt. | credit and invoice panel in mono digits [Invoice Q5tWEq3](https://savee.com/i/Q5tWEq3/) · pass with tear-off stub [CSS x-9WRDP](https://savee.com/i/x-9WRDP/) |
| 9 | **Connect** | Platform mark, the exact scopes in plain words, what agents will and will not do | "Connect" opens the platform's own sign-in sheet; returns with a tick. | The card holds in a locked state while the sheet is up, then unlocks with a success haptic. | dark glass sign-in card [Sign Up LqlKKW2](https://savee.com/i/LqlKKW2/) |
| 10 | **Post preview** (risk) | The post at 9:16 or 4:5, caption, cover, slot, platform chips | Scrub the video; edit the caption; hold to approve. | The preview plays muted in the card; on approve it shrinks into the Today schedule. | media card with stats and one action [Reading app cards 3cDKORY](https://savee.com/i/3cDKORY/) |
| 11 | **Offer counter** (risk) | Their offer, the advised counter, the user's floor, the draft message | Number stepper for the counter; hold to send; Accept; Pass | Their number and yours sit on one scale; the gap bar shrinks as you step. | routing modal with a live price and a rate table [Modal sobSevo](https://savee.com/i/sobSevo/) |
| 12 | **Listing** (risk) | Product shots carousel, title, price, description, variants, the store it goes to | Tap a field to edit; voice edit; hold to upload. | A Draft tag flips to Live on success. | product grid with rounded image tiles and prices [E-Commerce tnURX9Q](https://savee.com/i/tnURX9Q/) |
| 13 | **Crew progress** | Each working agent: task line, a thin bar, an ETA | Tap a row to open its work; Pause all. | Bars move in steps; a finished row ticks and folds away. | "Active agents" card with bars and ETAs [AI EgiZRBL](https://savee.com/i/EgiZRBL/) · build popover with steps [AI 9tYcnzo](https://savee.com/i/9tYcnzo/) |
| 14 | **Launch check** (risk) | 5–7 lines (domain, pages, store, payments, legal), each green or one fix | Tap a red line to fix it; hold the launch control. | On launch the orb lifts 24 pt and the status pill reads "Live". One firm haptic. No confetti. | checkout summary with one full-width pay button [Checkout B81LfQP](https://savee.com/i/B81LfQP/) |

## 7. Design system → see DESIGN.md

Replaced on 2026-11-26 by [DESIGN.md](DESIGN.md): Savee's measured palette, contrast, type scale, spacing, motion
and haptics, and the morphing bottom bar. The v0 values (#08090B ground, Archivo, 16 pt tiles, 10 pt gaps, orb,
no tab bar, the "stranger says same app" check) are retired. Geist and Geist Mono stay as the UI and mono faces.

## 8. Screens for the first Paper pass (390×844, in build order)

Paper file: `APE SHIP — Mobile v0`, one page `Screens`, one page `Components` (glass, orb states, the 14
cards), one page `Sources` listing the anchors below. Check fonts with `get_font_family_info` first
(Archivo, Geist, Geist Mono). Use product-like sample content, never Savee images.

**1. Voice home (setup).** Purpose: first run; the whole product in one frame.
Layout: status bar; a small status pill at the top centre ("Ham · ready"); the glass slab from y≈112 to the
bottom inset, 10 pt side margins, a blurred hint of the empty grid behind. Upper third: two transcript
turns at 22 pt ("What are we building?"). Centre-low: the 132 pt orb with its under-glow. Below the orb: a
row with a keyboard glyph, a mute glyph and nothing else. No logo, no nav.
Anchors: [Orb a6EuuA4](https://savee.com/i/a6EuuA4/) orange orb in a glass sphere on black ·
[Orb tqdW0h0](https://savee.com/i/tqdW0h0/) four named orb states · [Motion eYZF_hM](https://savee.com/i/eYZF_hM/)
dark frame lit from the bottom edge · [Orb CVtyd2f](https://savee.com/i/CVtyd2f/) glass lens bending what is behind.

**2. Voice home with a card (account match).** Purpose: show generative UI in the glass.
Layout: same glass; the orb drops to 72 pt and shifts down; an account-match card (radius 28, opaque
`surface`) sits above it with three account rows and "These are mine"; one peek edge of a second card
behind; the agent line above reads "I found these. Yours?".
Anchors: [Invite tFzqJkG](https://savee.com/i/tFzqJkG/) stacked avatars in a pill ·
[Agentic reasoning Tv6U4bb](https://savee.com/i/Tv6U4bb/) glass panel over content with step rows ·
[Loading 6z7wQHW](https://savee.com/i/6z7wQHW/) orange dot-matrix thinking pill.

**3. PRD.** Purpose: review and approve the plan.
Layout: a full-height sheet on the ground. Title in stacked display caps (business name, then "PLAN"). Six
section slabs; approved ones are collapsed with a tick, the active one is open with body text and
Approve / Change / Redo; a thin "4 of 6" tick rail on the left. The agent pill floats at the bottom.
Anchors: [Typography iTPWaYC](https://savee.com/i/iTPWaYC/) heavy black stacked caps on orange ·
[Text Editor 3Xlx1FM](https://savee.com/i/3Xlx1FM/) dark text block with a floating format pill ·
[Onboarding mLlncKr](https://savee.com/i/mLlncKr/) "1 of 5 completed" progress pill.

**4. Grid (home after setup).** Purpose: the Savee-principle surface with APE SHIP's own layout.
Layout: status pill at the top ("3 for you · 2 working"); a section label "BRAND" in display caps; one
full-width hero tile (the logo on its colour); then two staggered columns of 16-radius tiles, 10 pt gaps
(palette strip, type specimen, motion ident still, email header, social post). Board stacks have a label
tab. The agent pill at the bottom: 40 pt orb, "Ask or say it", mic. 4×44 pillars on both edges.
Anchors: [Folders UI dark oRVMkW8](https://savee.com/i/oRVMkW8/) dark folder cards with stacked files ·
[Orb mDx5wF6](https://savee.com/i/mDx5wF6/) orb leading a dark pill · [AI ty5hu5M](https://savee.com/i/ty5hu5M/)
island status with a one-line task · [Menu f7oKMHY](https://savee.com/i/f7oKMHY/) pillar handle on the left edge.

**5. Board detail: Logo.** Purpose: choose the identity.
Layout: pushed board. Display-caps title "LOGO". Three route tiles, each full width, shown on black and on
off-white halves; the picked one carries an orange "Picked" tab. Below: mono and small-size tests as small
tiles. The glass is at half height with a logo-routes card: "Route B holds up at 16 px. Pick it?".
Anchors: [Orven identity P9A3u3Y](https://savee.com/i/P9A3u3Y/) identity board with mark, palette and uses ·
[Branding lvWb2Tv](https://savee.com/i/lvWb2Tv/) labelled swatch columns · [Branding glbKb6h](https://savee.com/i/glbKb6h/)
mono text with highlighted words on black.

**6. Canvas (left pane).** Purpose: make things by chat.
Layout: the pane covers the screen; a 24 pt slice of the grid shows on the right with its pillar. A dotted
dark canvas holds three artboards (site hero at 390 wide, a 4:5 post, an email header), one selected with
an orange outline and a size label. Top: a small pill with the artboard name and Undo. Bottom: the chat
dock — a glass pill with the orb, a text field ("Make the headline shorter") and a mic; above it one
agent line and a Crew progress card with two rows.
Anchors: [Agentic reasoning Tv6U4bb](https://savee.com/i/Tv6U4bb/) glass chat panel floating over artboards ·
[AI 9tYcnzo](https://savee.com/i/9tYcnzo/) build pill with a step popover · [AI EgiZRBL](https://savee.com/i/EgiZRBL/)
agent rows with bars.

**7. Launch check.** Purpose: go live from the phone.
Layout: a sheet at 86% height. Title "LAUNCH" in display caps with the small rocket mark. Six check lines
with mono status on the right (Domain, Pages, Store, Payments, Legal, Analytics); one line red with "Fix".
A site preview thumbnail. At the bottom, a full-width hold control: "Hold to launch", orange border fill.
Anchors: [Checkout B81LfQP](https://savee.com/i/B81LfQP/) receipt lines and one full-width button ·
[AI 9tYcnzo](https://savee.com/i/9tYcnzo/) Build / Sign / Notarize / Upload step rail ·
[CSS x-9WRDP](https://savee.com/i/x-9WRDP/) pass with a tear-off stub.

**8. Today (right pane).** Purpose: the daily run loop.
Layout: the pane covers the screen; a 24 pt slice of the grid on the left. Header: the date in display caps
and the avatar. Block 1 "FOR YOU": two approval tickets (a post, a $18 domain charge) with hold controls.
Block 2 "TASKS": a checklist with agent helmets on the agent-owned rows. Block 3 "SCHEDULE": a day strip
with three slots. Footer: three mono figures (orders, sign-ups, replies).
Anchors: [Todo List uwYpxRn](https://savee.com/i/uwYpxRn/) plain circle checklist · [Tracking cards l1aYX7P](https://savee.com/i/l1aYX7P/)
dark card with a big number and labelled rows · [Dynamic Island 1_QTrBV](https://savee.com/i/1_QTrBV/) island with a
meeting row · [Invoice Q5tWEq3](https://savee.com/i/Q5tWEq3/) mono money panel.

**9. Film and post.** Purpose: film → edit → post.
Layout: two states side by side on one artboard set. (a) Camera: full-bleed viewfinder, a teleprompter strip
in glass at the top with the current script line, shot counter "2 / 3", a record control ringed in orange.
(b) Post preview: the glass at full with a 9:16 preview card, caption, platform chips, the slot
("Thu 7:00 pm") and "Hold to schedule". State (b) is the post-MVP design; on Jan 14 the control reads
"Share to Instagram" and opens the iOS share sheet.
Anchors: [Reading app cards 3cDKORY](https://savee.com/i/3cDKORY/) media card with stats and one action ·
[AI AAekPvl](https://savee.com/i/AAekPvl/) agent face in the island and on the lock screen with step lines ·
[Newsfeed qPPF5vR](https://savee.com/i/qPPF5vR/) dark feed with a video post.

**10. Shelf and product.** Purpose: products and services page, and store upload.
Layout: the grid in its Shelf section: display-caps "SHELF", two columns of product tiles with a name, a
mono price and a Draft or Live tab. One product open as a sheet at 80%: shots carousel, title, price,
AI description with an "Written by Stock" line, variants, a Shopify chip, and "Hold to upload".
Anchors: [E-Commerce tnURX9Q](https://savee.com/i/tnURX9Q/) product grid with rounded tiles and prices ·
[E-Commerce CJ6Zhu_](https://savee.com/i/CJ6Zhu_/) saved items with category chips and a total ·
[Modal sobSevo](https://savee.com/i/sobSevo/) modal with a price figure and a table.

## 9. MVP for Jan 14, later work, build approach, integrations

### Jan 14 (TestFlight, friends-and-family cohort) versus later

| In for Jan 14 | Later (after Jan 27) |
|---|---|
| Glass voice home with the orb states; text fallback | Paid real-time voice vendor, wake word, CarPlay |
| Cards 1–6, 8–9, 12–14 (chips, slip, account match, PRD, palette, logo routes without "More like this", ticket, connect, listing, crew, launch) | "More like this" logo generation in-card, slot picker, post preview with direct posting, offer counter |
| J1 end to end: voice → PRD → Brand and Logo boards → canvas → launch a page | Motion, Email and Marketing boards filled by agents |
| Grid, board detail, Shelf, Today with approvals and receipts | Schedule sync with calendars, weekly numbers |
| Canvas as a web view of the v3 board view, with the native chat dock | Native canvas editing, flow view on the phone |
| Shopify: connect, read, create a draft product, activate on a second touch | Etsy uploads, inventory and price sync |
| Film in-app with a script strip; the agent edit comes back as a file; post through the iOS share sheet | Direct scheduled posting to Instagram, TikTok and YouTube |
| Sponsor shortlist and message drafts; the user sends from their own mail app | In-app sending and the negotiation loop |
| Sign in to an account made on the web portal | In-app purchase or sign-up, iPad, Android |

### Build approach
- **Native SwiftUI, iPhone only**, the current iOS and one back. A new Xcode project and bundle id.
- **The Savee study clone donates code structure only**, and only after its own thread finishes (4 of 67
  stories are done; the pipeline plan says to stay out of it until then). Modules that exist today:
  `Components/MasonryGrid.swift`, `Shell/SheetOverlay.swift`, `Shared/TokenStore.swift`, `Shared/AppGroup.swift`,
  the `ShareExtension` shape and the `UnitTests` / `UITests` harness. No Savee
  asset, copy, GraphQL text, colour set or spring value moves over. Files are copied one at a time and
  renamed. Gate before any build leaves the Mac: `grep -riE "savee|stash"` over the new repo returns
  nothing, and no file from the clone's `media/`, `docs/screens/`, `docs/qa/` or `docs/research/graphql/` exists.
- **The app is a client.** Agents, client records and brand kits stay in zs-business and the portal
  (BRIEF rule). The app talks to one API: sessions, a streamed agent channel, cards, approvals, boards.
- **Generative UI is a closed catalogue.** The server sends typed card JSON, validated on both ends. The
  app never renders agent-written layout or code. Text inside a page or a reference never triggers a tool.
- **Canvas** = `WKWebView` on the v3 canvas board view in a phone mode; the chat dock and panes are native.
- **Orb** = a small shader view driven by one `state` and one `level` value, so design and code share a spec.
- **Design first:** Paper pass (section 8) → `ui-ux-buddy` review → tokens exported to the repo → SwiftUI.

### Integrations

Platform rules below are from general knowledge on 2026-11-25. Confirm each against the platform's current
developer terms before a ticket is written.

| Integration | Use | Jan 14 | Risk |
|---|---|---|---|
| Shopify | Read store, draft and publish products, theme | Yes (draft + activate) | Low. Aligned with BRIEF ("alongside Shopify"). Public app listing needs review later. |
| Stripe | Read payments and payouts; billing on the web | Read only | Low. |
| Calendar (EventKit, Google) | Schedule slots, film reminders | EventKit only | Low. |
| Instagram | Read profile for account match; post | Read + share sheet | **High.** Publishing needs a professional account and app review. |
| TikTok | Read profile; post | Share sheet | **High.** Direct posting needs an audit; unaudited apps are limited to private posts. |
| YouTube | Upload Shorts | Share sheet | **High.** Uploads from unverified API projects are locked private until an audit. |
| Etsy | Create listings | No | **High.** Commercial API access needs approval; listing rules on AI-made content need a check. |
| Mail (send as the user) | Sponsor outreach | No (mail app hand-off) | Medium. Sender reputation and consent rules. |
| Media generation (Higgsfield, Kie) | Product shots, edits | Yes, through Mish | Medium. Customer-facing terms are still open (ZAB-56). |

## 10. Risks and the cut list

| # | Risk | What we do |
|---|---|---|
| R1 | **Too much for seven weeks.** v3 already fills Devin's 40 hours. | The app is a thin client. Cut in the order below. Go/no-go for the app at the Jan 13 check (ZAB-44); the web portal ships without it if needed. |
| R2 | **Looks like Savee.** | The keep/change table in section 7, the side-by-side check, the clone grep gate, new copy and marks. |
| R3 | **Voice feels slow or cannot be interrupted.** | Prototype on Apple's on-device speech. Measure time to first audio. A paid voice vendor is new spend: Devin decides after the prototype. Text always works. |
| R4 | **Glass costs frames and contrast.** | One blurred surface on screen at a time; cards inside the glass are opaque; thick tint at full height; test on a three-year-old iPhone. |
| R5 | **Posting and store APIs are gated by review.** | Share-sheet posting and Shopify drafts at launch. Start the Instagram, TikTok and Etsy reviews in December; they take weeks. |
| R6 | **App Store rules on subscriptions and on AI-made content.** | TestFlight only on Jan 14. Read the current guideline on external purchase before a public build. No purchase UI or price in the app until then. |
| R7 | **An agent acts on the wrong thing** (wrong account, wrong price, wrong recipient). | Account match before any read; hold-to-approve on the exact payload; diffs on store writes; receipts; no voice approval; drafts first on Shopify. |
| R8 | **Sponsor outreach reads as spam or makes a promise the user did not make.** | Per-message approval, the user's own address, a floor the user sets, no auto-reply. |
| R9 | **Generated listings or shots misdescribe a product.** | The user's photo stays as image 1; the listing card shows the shopper view; a person checks every claim (BRIEF rule). |
| R10 | **Segment and name are not logged decisions.** | Log both before any public page says "APE SHIP for SaaS and e-commerce". |

**Cut list, in order (first to go first):**
1. Offer counter and in-app sponsor sending (keep drafts).
2. In-app camera and teleprompter (use the system camera and the share extension to hand clips in).
3. Motion, Email and Marketing boards (keep Brand and Logo).
4. Etsy, then all direct social posting (keep the share sheet).
5. The Today pane (approvals fall back to cards in the glass and a list sheet).
6. The canvas pane on the phone (open the web canvas in the browser from a tile).
7. Live voice (ship text plus push-to-talk dictation; the orb and glass stay).

Never cut: the glass voice home, the orb, cards 1–4 and 8 (chips, fact slip, account match, PRD section,
approval ticket), the grid, hold-to-approve.

**Next step:** build screens 1, 2 and 4 in Paper with the tokens in section 7, check them against the
anchors, then the other seven.

## 11. Composer, island and crew (Devin, 2026-11-26) — supersedes the orb and pill parts of §2 and §5

> **Update, same day:** the separate composer is gone. The tab pill's second slot is Ham; tapping it morphs the pill
> into the ask field and then the Ham sheet (DESIGN.md, "Bottom bar"). Orange is no longer a UI colour: listening
> and thinking are white, risk is #FF453A. The crew avatars below are unchanged.

- **One composer.** Each screen has one glass bar at the bottom: 346 × 58, radius 29.
  - The left slot shows Ham's state:
    - Idle: Ham avatar.
    - Listening: Ham avatar with an orange ring.
    - Thinking: orange 7 × 7 dot matrix and the word "Thinking".
  - The centre holds the field, the live caption or a status line.
  - The right holds the mic. While listening it turns orange and shows a waveform.
  - No separate orb, Thinking pill, keyboard or mute buttons, or status cards.
- **Island = background crew only.** It shows one ape avatar with the name and the task ("Forge  site build"), or a stack of avatars with a count ("3 working"), plus a neutral progress ring. Ham's own state never appears there. Neither do file names or brand names.
- **Crew.** Eight soft-3D astronaut apes and monkeys on black: one render style, but a different species, helmet and expression each, so they read apart at 24 px. Each species fits the job through a real animal trait. Files are in `apes/` (sources) and `apes/avatars/` (256 px crops). Earlier sets are in `apes/_v1/` and `apes/_v2/`.
  - Ham (Chief): silverback gorilla, which leads and protects its troop. Clear bubble helmet. Calm, strong, assured. The only one with the orange helmet light.
  - Ink (Brand designer): orangutan, the ape known for painting. Tall oval glass dome, pencil. Dreamy half-smile.
  - Forge (Builder): chimpanzee, the tool maker. Gunmetal hard shell, welding visor up. Focused, tongue out.
  - Reel (Producer): mandrill, the most colourful primate. White racing helmet, headset mic. Big energetic grin.
  - Loop (Marketer): white-handed gibbon, whose song carries for kilometres. Halo-ring helmet. Mouth open mid-call.
  - Deal (Partnerships): older olive baboon, which lives by alliances. Brass porthole helmet, bow tie. Knowing smile, raised brow.
  - Stock (Merchant): capuchin, the monkey that learned to trade tokens. Quilted puffer helmet. Shopkeeper grin and wink.
  - Tick (Operator): Japanese macaque, the keeper of routine. Black wraparound-visor helmet, round glasses. Serene and unflappable.
  Crew avatars also mark task assignees.
- **Brand separation** (from the GPT-6.2 Sol and Grok 4.7 reviews in `reviews/2026-11-26-brand-separation/`):
  - The OS keeps #000, #F8F7F3, #A9AFB8, #6B727C, #2C333C, Geist and Geist Mono.
  - Labels are Archivo 800, 13 px, 0.06em.
  - Orange #FD5C0E is used only for listening, thinking and risk ("Hold to pay").
  - Canvas selection and the size badge are neutral.
  - The sample brand's orange swatch is now #D5DDD8, so it can't be mistaken for the OS orange.
