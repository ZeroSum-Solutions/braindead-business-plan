# AEO pilot dogfood: alexsceramics.com, "before" run (ZAB-112)

Date: 2026-11-19. Business: Alex Roth Ceramics (Alex's own studio), first test of the AEO audit
and fix sprint before we sell it. Config: `configs/alexsceramics.json`, prompts:
`configs/prompts-alexsceramics.json` (4 branded, 12 category).

**Observed (the audit fetched only these URLs).** The audit sampled the 4 URLs that the sitemap lists:
`/`, `/contact.html`, `/info.html` and `/privacy.html`. It scored 3 of them as content pages (the
legal page is excluded). The audit holds no redirect evidence for any other page.

**Reported by Alex, not checked here.** Alex says the site is in "mug drop" mode and that the FAQ,
studio, lamp, trade and commission pages redirect (307) to the home page, and that `/editions.html`
is live. This run did not fetch those pages, so the redirect claim is unverified; the audit scores
only the 4 sitemap URLs. If drop mode is the cause, part of the answer-readiness and FAQ gap
(up to 24 points) would come from hidden pages; re-run the audit when the rest of the site is live
(Alex expects photos next week). The freshness items (page dates, sitemap lastmod, feed, about 10
points) do not depend on drop mode.

## Site audit: 60/100 (Fair) — `audit-2026-11-19.json`

| Category | Score | Notes |
|---|---|---|
| Crawler access | 20/20 | 14/14 AI bots allowed and served 200; robots.txt lists the sitemap |
| Structured data | 14/20 | Organization, Person, Store, Product, logo, sameAs present. Missing FAQPage and BreadcrumbList |
| Answer readiness | 0/20 | 0 of 3 content pages have a question heading or a 40-60 word answer; no FAQ content live |
| Discovery and freshness | 8/20 | llms.txt valid, sitemap present. No sitemap lastmod, no feed, no date signals, no markdown twin |
| Entity and meta | 18/20 | Titles, descriptions, canonicals, OG, alt text (62/62 images) all pass. No author byline |

## AI answers

| Engine | Branded (4) | Category (12) | Notes |
|---|---|---|---|
| Google AI Mode (EGO Lite) — `track-google-ai-mode-2026-11-19.json` | 3 visible | 0 | Knows the studio from Instagram and Facebook (76 of the source links). Says there is **no published return or shipping policy** (wrong: `info.html#shipping` is live). Q3 answered correctly about Alex but scored not visible (no brand name in the answer) |
| Claude, no tools — `track-claude-2026-11-19.json` | 0 | 0 | Does not know the business; declines to guess |
| Claude with web search | 0 | 0 | Search finds no site or shop under the name; one answer did read alexsceramics.com but would not vouch for it |
| ChatGPT | not run | not run | Needs the dedicated `CODEX_HOME` login (README) and codex is not installed on Alex's Mac |
| Gemini | not run | not run | Not run: the :11458 proxy was on the Mac mini only (retired 2026-11-27; the lane is now `agy -p`) |
| Perplexity | not run | not run | The free UI now shows "Sign up and repeat your request" for logged-out queries; the capture got no answers |

Category queries are won by Etsy, Ceramicah, Studio Jed, Loram Ceramics, Salt Stone, Oblist, Artful Home,
Reddit and editorial lists (NYT, Architectural Digest, The Kitchn).

## Fix list, in order of payoff (projected, not observed)

The gains below are estimates from the scoring rules, not re-run scores. Every number is for the
current 3-content-page denominator.

1. **Answer blocks on the live pages (projected +10.7 of 16).** The 16 points (question headings 8,
   answer blocks 8) are split across the 3 content pages. Fixing the home page and `info.html` earns
   about 2/3 of them (10.7); the full 16 needs the contact page too, or more content pages.
   On the home page and `info.html`, phrase section
   headings as buyer questions ("What is a sgraffito mug?", "How do the drops work?", "Do you ship
   outside the US?", "What is your return policy?") and open each with a 40-60 word plain answer.
   Directly fixes Google's wrong "no return policy" answer.
2. **Put the FAQ back during drop mode, with FAQPage markup (+8).** `faq.html` exists but redirects.
   Either allow it in drop mode or move the drop and shipping Q&A onto `info.html`; add FAQPage JSON-LD
   in `tools/seo.py`.
3. **Freshness signals (+7).** `dateModified` in each page's JSON-LD and `lastmod` in the sitemap
   (arc-backend `middleware.js`).
4. **Drop feed (+3).** An RSS/Atom feed of editions and drops; drops are dated news, which suits a feed.
5. **Small structure fixes (+6).** BreadcrumbList on inner pages, an author byline (Alex Roth) on
   content pages, a markdown twin (`/index.md`).
6. **Off-site entity (not scored, likely biggest for category queries).** The engines learn about the
   studio from Instagram and Facebook, not the site. Add the studio to the places category answers cite:
   an Etsy or marketplace listing that links back, Google Business Profile (if there is a studio
   address), maker directories, and one or two press or blog features. Owner task already open in the
   site's TODO: add the site to Google Search Console and Bing Webmaster Tools and submit the sitemap.

Projected, not observed: item 1 alone, on the home page and `info.html` only, would take the audit from
60 to about 71 (60 + 10.7). Items 2-5 add up to 24 more points on paper, so the earlier "about
95/100" assumed every fix lands on every page. Re-run with the same configs after the fixes and
compare with `python3 -m zs_aeo compare` for the observed number.
