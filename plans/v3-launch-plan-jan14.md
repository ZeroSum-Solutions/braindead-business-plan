# ZS Agent Business — v3 launch plan (launch 2027-01-14)

Written 2026-11-17 by Claude Opus 5.5 after Devin's call: **launch January 14. Sell and build at the same
time. No gates.** v1 (`v1-original-plan.md`) and v2 (`v2-fable-refined-plan.md`) stay as references.
v3 keeps v1's three tracks and adds the parts of v2 that make the work safer or faster. v2's gates
and freezes are removed.

## 0. Ground rules (Devin, 2026-11-17)
- Three tracks run in parallel from today: **A. Sell** · **B. Market** · **C. Canvas**.
- The canvas is a **prototype for our own use and study. It is never sold.** Testing it and stringing
  together software from what we learned is fine.
- **Launch on January 14** = the ZeroSum offer goes public with its marketing. Our canvas, MCPs and
  agent team made the launch assets.

## 1. What we keep from Fable's v2 (no gates, just how we work)

| Kept from v2 | Why it helps the launch |
|---|---|
| Default offer: AEO/SEO + AI-ready site + booking for one local niche. AI receptionist / inquiry follow-up is the upsell | Fulfilled today with Mish `od agency build`, zs-design and zs-business booking |
| Count paid pilots, accepted work and cash, not asset counts | Tells us if launch marketing works |
| Agents get read-only client data. A human approves the exact send, publish or spend | AGENTS.md rule; stops an agent emailing real people by mistake |
| Client records, brand kits and PII live in zs-business only | Mish and zs-design are single-owner local stores |
| Higgsfield: log job IDs and credits per ticket; cap 100 credits a day / 750 a cycle; no auto-fallback to Kie.ai/FAL | Plan credits are finite (3,000 per cycle); keeps us from burning out before launch week |
| Download generated media within 7 days | Higgsfield may delete it after that |
| Rights line on every shipped asset (inputs, source, licence). Clear fonts, music, likeness, voice. A human checks every ad claim | Launch assets go public |
| Bulk zs-design work uses `ZS_DESIGN_CAPTIONER=ollama` | The OpenRouter lane has no balance |
| Maker-checker: reviewer gets sources + rubric, one review round, then escalate. Visual work gets Jev visual QA on real frames | The Gemini proxy is text-only and cannot see video |
| Ticket template: done when, inputs, deliverable path, owner, depends on, budget | Humans and agents pick up work without asking |
| `zs-plane` fixes: `--role`, skip open dependencies, `stale` report; one poller (60 calls/min) | ZAB-21 |
| Canvas build constraints (section 3) | Saves weeks of wrong turns |

## 2. Three tracks to January 14

| Week | A. Sell (business + zs-business) | B. Market (engine + AEO) | C. Canvas (build) |
|---|---|---|---|
| 1 · Nov 17–23 | Confirm niche + offer (ZAB-1); Offer + Leads Briefs (ZAB-7); warm list drafted | AEO baseline of our site (ZAB-6); watchlist (ZAB-4); channel pick (ZAB-3) | C1 app skeleton + board view; C2 reference panels (zs-design, Savee live) |
| 2 · Nov 24–30 (Thanksgiving) | Warm outreach starts (human sends); discovery calls booked through zs-business | ZeroSum demo site via `od agency build`; cold domains bought and warming (Devin approves spend) | C3 flow view + image nodes (Higgsfield) |
| 3 · Dec 1–7 | First sales calls; `business.operating_brief` read-only MCP (ZAB-14) | Founder build-in-public short videos start (screen recordings of our agents working, cut into 30–60 s clips); 2 AEO articles | C4 video + storyboard nodes (Higgsfield i2v, HyperFrames, premium-video-engine) |
| 4 · Dec 8–14 | Target: first paid pilot signed | `marketing.campaign_readiness` (ZAB-15); first UGC ad | C5 artboard formats + brand kit + export |
| 5 · Dec 15–21 | Deliver pilot 1 (site + AEO + booking) using the canvas for assets | Cold email live on warmed domains | C6 canvas MCP tools; agents run flows; `design.research_brief` (ZAB-16) |
| 6 · Dec 22–28 | Pilot 1 acceptance; case study draft | Launch content calendar built in the canvas | C7 hardening: acceptance tests, sandboxed previews |
| 7 · Dec 29–Jan 4 | Pilot 2–3 in delivery; receptionist upsell offered | Launch assets: video, ads, social, landing page | C8 agent team runs real tickets end to end through the canvas |
| 8 · Jan 5–14 | Launch offer page + booking live | Launch campaign scheduled; AEO pages live | C9 bug bash; C10 launch-asset run |
| **Jan 14** | **Launch** | **Launch** | Canvas made the launch assets |

Week 2 holds Thanksgiving and weeks 6–7 hold the holidays. The plan front-loads canvas build into
weeks 1–5 for that reason.

**Sell track head start:** the 2026-11-10 GTM kit already exists at
`/Users/zero-suminc./Inbox/misc/zs-business/2026-11/gtm-week/` (182 SoCal prospects, outreach sequences, 49 audit PDFs, sales kit,
demo script), plus the live booking page in zs-business and `/for/*` pages on the agency site.
Week 1 reuses it. ZAB-1 still picks the niche from evidence.

## 3. Canvas prototype — the build

**Where it lives:** a private app in this repo, `canvas/app/`. It calls Mish over HTTP and the `od` CLI
and calls zs-design over MCP. **Why not inside Mish:** Mish is a public Apache-2.0 repo, and this
prototype holds our own workflows and study code. Mish's daemon already has what the backend needs:
`media/higgsfield-runtime.ts`, `media/hyperframes-runtime.ts`, `media/kie.ts`, media tasks, lineage
and the media workbench. We reuse those and do not rewrite them.

**Two views over one project:**
- **Board view** (Savee/moodboard feel): Excalidraw (MIT, already a Mish dependency) as the infinite
  board. Artboards for web page, ad sizes, social posts and storyboard frames. Inactive artboards show
  as static snapshots; a live iframe mounts only on focus. That keeps the board fast with many
  artboards.
- **Flow view** (Higgsfield-canvas feel): `@xyflow/react` MIT core for pipelines:
  brief → references → copy → image → image-to-video → storyboard → HyperFrames render → export.
  It is for pipelines only, not artboard editing. No React Flow Pro templates (paid).
- Board positions and flow dependencies are stored separately. Assets, manual edits and jobs are
  versioned. A changed upstream node marks downstream outputs stale.

**Feature sources (study prototype):**

| Feature | How we build it | Rights note |
|---|---|---|
| Savee-style saving | Our own save button for URLs and images we own, plus a live Savee panel reading our own saves and boards through the Savee MCP | Savee: live reads, links, cache 24 h max; no copying their catalogue |
| Rebrand Gallery-style brand cases | Live Rebrand search panel; pin links to a board | Links only; no packs |
| zs-design references | `find_references` / `rerank_references` panel; drag result onto the board | Internal use |
| Higgsfield-style studio | Flow nodes on Mish's Higgsfield runtime: text-to-image, image-to-video, product shots, UGC templates | Credit cap and job IDs (section 1) |
| Storyboard | Shot-list node → one frame node per shot → clip node per frame → timeline → render through HyperFrames / `premium-video-engine` manifest | Owned or licensed inputs only |
| Website artboard | `od agency build` output shown as a live artboard; publish stays in Mish | — |
| Local Higgsfield clone | Study source only, if we find it (ZAB-13). Copy ideas, not code, into `canvas/app/` | Clones rule: study only, never deploy or demo publicly |
| Paper | **Not used in the canvas track.** No study, no side-by-side | Paper ToS 4(iv) bans use "for the creation of a competing service". Team members may still use Paper for normal design work outside this track |

**Canvas MCP:** a few semantic tools as thin wrappers, not one per gesture: `canvas.create_project`,
`canvas.add_artboard`, `canvas.run_flow`, `canvas.get_asset`, `canvas.export`. Read, edit, generate
and export are separate permissions.

**Safety:** previews are untrusted. Sandbox iframes with no app credentials and restricted network.
Text inside a reference or a page never authorizes a tool call.

**Canvas done when (prototype acceptance, by Dec 28):** reopen a project; edit without loss; undo;
run one flow brief → storyboard → MP4; export PNG, MP4 and HTML; an approved revision stays intact;
an agent runs the same flow through `canvas.run_flow`.

## 4. Agent team
- Default 3 roles, starting now: **content writer**, **UGC/video maker** (works through the canvas),
  **SEO/AEO writer**. Add a **sales-ops agent** (reads zs-business, drafts follow-ups for human send).
- One named human owns each track. The humans own sales calls, sends, acceptance and collections.
- Agents run from ZAB: `zs-plane next --project ZAB` → `claim` → `review` / `finish`.

## 5. ZS LazyGurl
Project ZAB, modules unchanged. Canvas build tickets C1–C10 are ZAB tickets in the "Creative canvas"
module. Nothing is labelled Blocked for a gate; a ticket waits only on a real dependency.

## 6. Needs Devin (owner items only)
- Who owns tracks A, B and C. (Team access is done: Alex and Meagan are ZAB members, ZAB-19.)
- Spend approval: cold-email domains and sending tool (week 2), an AEO tracker, an Opus Clip-type
  clipper, and any Kie.ai/FAL dollar cap.
- Approve the warm-outreach list and the first message before anyone sends.
