# Marketing engine research library

One list of every teardown, research note and plan that feeds the marketing engine.
Visual index of the teardowns: `research/index.html`.

**What is in git and what is not.** This repo is public. Analyses, transcripts and scripts are
tracked. Third-party video, frames, stills, audio stems and signed-in scrapes stay local, on the
Mac Studio checkout (git-ignored by each folder's `.gitignore`). Business documents
(playbooks, scans, prospect data) stay in Devin's Inbox, never in this repo.

## Teardowns (`research/`)
| Folder | Subject | Main files |
|---|---|---|
| `kallaway/` | Kane Kallaway: 633 TikToks scored, 315 Shorts, 634 Instagram reels, 18 videos dissected with rea-video; two formats (split-screen story, education reel with comment keyword) | `findings/PLAYBOOK.md` (Fable 5.2, audited in `findings/SOL-AUDIT.md`), `report/index.html`, `findings/variables.csv`, `scripts/` |
| `3b1b-style/` | Welch Labs for 3Blue1Brown, long explainer | `style-guide.html`, `out/ai-video/VIDEO.md` |
| `ben-marriott-technique/` | Ben Marriott match-cut tutorial | `style-guide.html`, `out/video/VIDEO.md` |
| `rourke-heath-shorts/` | Rourke Heath, 5 shorts | `style-guide.html`, `*/out/video/VIDEO.md` |
| `motion-catalog/` | 121 saved motion references | `index.html` |

## Engine research (`00-research/`)
`video.md` (video stack), `distribution.md`, `intel.md`, `inventory.md`, `mousebot.md`,
`video-briefs/` (four YouTube video briefs), `video-transcripts/`, `reference-videos/`, `video-tests/`.

## Plans and audits
- `01-plan/`: `SPEC.md`, `RUBRIC.md`, `ACCEPTANCE-v2.md`, planner briefs and specs (Fable 5.2, GPT-6.2 Astra).
- `08-audit/`: acceptance runs, judge runs, reviews.
- Social studio (mobile) team pass: branch `team/social-studio-pass`, folder `plans/social-studio-mobile/team-pass/` (spec, 17 tickets, owner sheet, reference sweep). Not merged.

## Local only
Business documents, signed-in scrapes and media live outside git on Devin's machine; find the docs with `inbox-find --project zs-agent-business`.

## Kallaway project history
Built 2026-11-29 as a standalone local project and moved here the same day. The old folder is
archived locally (git history and media included).
