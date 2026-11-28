# Idea brief: Social Studio (iPhone prototype)

Author: Rick. Date: 2026-11-28. Mode: brownfield. Full report: `/Users/zero-suminc./projects/zs-agent-business-wt/social-studio-team-pass/plans/social-studio-mobile/team-pass/01-essence.md`.

## Essence
Film once on the phone, get a captioned cut in under a minute, fix it with a thumb, and watch the app stop making the fixes you keep making. (v1 learns three settings only: opening air, join air, zoom.)

## For whom
Devin, one person, filming short talking videos on his own iPhone. He is also the whole test panel. The goal is education and fun, not a product launch (`SCOPE.md`).

## The pain today
The cut is the slow part. The one full engine run took 34 min 23 s and failed QC 42/52. A first cut took 65 min 34 s. The one human note, "tighten the opening to under 3 s", took 724 s to apply (`acceptance-02/result.md`, rows A4, A6). Devin makes the same kind of fix again and again, and the tools never learn it.

## The promise
Film. Get a captioned first cut in under 60 s, with no model call. Fix it by thumb or by pointing and describing. Tap Looks good. Next time the opening is already tight.

## What it is NOT
- Not a posting tool: nothing leaves the phone. The "Post" button feeds a local Feed.
- Not a trend tracker or analytics suite with real numbers. Numbers come from the engine's rehearsal set.
- Not a billed-API product. Subscription lanes only; secrets from ZS Vault.
- Not a team tool. One user.

## Not now (my recommendation; the first cut is Devin's call)
Discover refresh and Rising, Scout role, hook builder and linter, campaigns, "Plan tomorrow", schedule sheet, caption edit, approval-hash demo, demo clock, simulated generator and planted preference, hook weights, master render tied to a revision. Real posting, Postiz and the comment inbox stay cut.

## 3 riskiest assumptions (for the Researcher)
1. His fixes repeat enough (the same diff in 3 of the last 4 videos) for a default to move. If they do not, the learning loop has nothing to learn.
2. He will film or import real clips, not only test files. The learned-default proof needs about three real videos after phase 2.
3. The no-model first cut is good enough to fix by thumb. If most first cuts are SKIP, he fixes everything and nothing clusters. The nine real HDR clips can test this in phase 0.

## Devin's own words worth keeping
- "never leave the app: I can film, touch up after the AI edits, see social trends, plan out campaigns, track and schedule posts, and track analytics. Those analytics should help self improve the system." (`concepts_brief.md` §1)
- "We dont need two bars one right above the other" (APE SHIP `DESIGN.md` line 10)
- "education and fun" (the purpose of the prototype, `SCOPE.md`)

## Ideas now (details in the report, §6)
1. Rate the first cut of nine real clips, plus one `cut studio` edit, in phase 0.
2. Use `data/_rehearsal` as the stand-in data.
3. A "What you fixed" strip after Looks good.
4. A Photos picker before the in-app camera.
Later: a taste duel.
