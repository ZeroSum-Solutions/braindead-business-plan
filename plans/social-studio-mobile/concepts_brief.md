# Concept brief: Social Studio (mobile prototype)

Elephant draft, 2026-11-28. Read `SCOPE.md` first: it sets the rules and wins over this file.

## 1. The ask, in Devin's words

"The ultimate AI agent driven social media app suitable for a mobile phone. The goal is to never leave the app: I can film, touch up after the AI edits, see social trends, plan out campaigns, track and schedule posts, and track analytics. Those analytics should help self improve the system."

It is a prototype for education and fun. It runs on Devin's Mac and his own iPhone. Nothing is posted or distributed. There are no blockers from licences, platform review or the marketing engine's posting rules.

## 2. The user and the one loop

One user: Devin, filming build-in-public vertical video. Voice: show the work, tell it like a friend (`/Users/zero-suminc./projects/zs-agent-business/marketing-engine/05-brand/voice.md`).

The loop the app must close without leaving it:

1. **See** what is working (trends, outliers, hooks from reference creators).
2. **Plan** a campaign and today's script.
3. **Film** in the app, with the script as a teleprompter.
4. **Edit**: the agent makes the first cut, captions and cover.
5. **Touch up** on a phone timeline, by finger or by telling the agent.
6. **Schedule and post** (simulated in the prototype).
7. **Measure** how it did.
8. **Learn**: the numbers change the next plan, hook and edit recipe.

## 3. What exists already (sources to read)

| Source | What it gives |
|---|---|
| `research/04-local-inventory.md` | Everything reusable on this Mac. The marketing engine already cuts phone footage into an `edl-v1` cut list, captions through HyperFrames, runs QC, plans a calendar, scans trends, and computes lift and weekly experiments. It is a command line with JSONL files: no API, no phone client, no camera, no posting. Its analytics loop has only run on rehearsal data. |
| `research/03-landscape.md` | Open-source editors, schedulers, on-phone tech, platform APIs, Monid. No maintained open-source CapCut-like iPhone editor exists. OpenCut has a good timeline model. Postiz is the strongest scheduler. |
| `research/01-videos.md`, `research/02-channels.md` | Reverse-engineered reference videos and channels (may still be arriving). |
| `/Users/zero-suminc./projects/zs-agent-business/plans/ape-ship-mobile/PLAN.md` and `DESIGN.md` | A wider iPhone app plan (2026-11-25). Its journey J2 is this same film, edit, post loop. Native SwiftUI, typed cards, press-and-hold approvals. |
| `/Users/zero-suminc./projects/zs-agent-business/marketing-engine/00-research/reference-videos/PLAYBOOK.md` | 24 earlier reverse-engineered videos. |
| `/Users/zero-suminc./projects/tools/third-party/` | Local clones: hyperframes, OpenMausBot (agent runtime with an iOS companion and phone relay), claude-video, last30days-skill, marketingskills, and more in `ADOPTED.md`. |
| `/Users/zero-suminc./projects/mish` | Media generation daemon (`od media generate`), generative UI packages. |
| `/Users/zero-suminc./projects/plant-stager-ios` | A working native SwiftUI toolchain that already signs and installs on Devin's phone. |

## 4. Open questions for the council

Each council member answers these independently. Give a pick and the reason, not a survey.

1. **Where does work run?** Capture on the phone is given. Decide for: first cut, transcript, caption render, touch-up preview, final render. Options: all on the Mac over the local network, all on the phone, or split. Say what happens when the phone is away from the Mac.
2. **What is the phone client?** Native SwiftUI, React Native or Expo, or a web app (PWA or WKWebView shell). Judge by: camera and teleprompter quality, a smooth touch timeline, speed to a working prototype on one iPhone.
3. **How does the phone talk to the engine?** A new thin HTTP API over `bin/engine`, an MCP server, OpenMausBot's phone relay, or something else. Include the streamed agent channel and file transfer for large video.
4. **The touch-up editor.** What is the edit model (extend `edl-v1`, adopt OpenCut's tick-based tracks, or other), what can a finger do in v1, and how do agent edits and finger edits share one history?
5. **The agents.** Which agents exist, what each owns, and what the user sees of them. Keep it small enough to build.
6. **Trends.** Which sources, given the prototype may scrape and may use any local tool. Paid sources are optional extras.
7. **Schedule and post, simulated.** What stands in for the platforms so the scheduling and tracking features are real to use: a local feed simulator, self-hosted Postiz with no live accounts, or other.
8. **The self-improvement loop without real posts.** What data stands in for metrics, what the loop is allowed to change on its own (hooks, recipes, prompts, calendar), and how the user sees that it learned.
9. **Relation to APE SHIP.** Standalone app, or the first slice of APE SHIP. Say what is shared.
10. **Build order.** Phases with a demo at the end of each. The first phase must put a working loop slice on the phone fast.

## 5. Lenses to run on the answer

- **YAGNI:** what can be cut and still feel like the one-stop shop?
- **Cost and quota:** subscription model lanes only; what burns quota or needs a paid vendor?
- **UX:** one thumb, one screen at a time; where does the user wait and what do they see?
- **Observability:** how do we know each stage worked?
- **Tech debt:** what does the prototype borrow that a product would have to replace?
- **Inventive:** one idea that makes this better than CapCut plus a scheduler plus a dashboard.

## 6. Fixed points

- Models run through the subscription lanes (`claude -p`, `codex exec`, local proxies). No billed Anthropic or OpenAI API.
- ffmpeg 9.1 on this Mac has no `drawtext`, `subtitles` or `ass` filter. Captions and motion graphics render through HyperFrames.
- Paid vendors (Monid, ScrapeCreators) are optional.
- Keep a `THIRD_PARTY.md` list of everything borrowed.
