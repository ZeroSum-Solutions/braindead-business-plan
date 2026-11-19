# AEO pilot dogfood: alexsceramics.com, "before" run (ZAB-112)

Date: 2026-11-19. Business: Alex Roth Ceramics (Alex's own studio), first test of the AEO audit
and fix sprint before we sell it. Config: `configs/alexsceramics.json`, prompts:
`configs/prompts-alexsceramics.json` (4 branded, 12 category).

The site is in "mug drop" mode: only `/`, `/contact.html`, `/info.html`, `/privacy.html` (and
`/editions.html`) are live. FAQ, studio, lamp, trade and commission pages redirect (307) to the home
page, and the sitemap lists only those 4 URLs. The audit therefore scores what crawlers can see now.

**Read the 60/100 with drop mode in mind.** Drop mode is most of the answer-readiness and FAQ gap
(up to 24 points): the pages that would carry buyer questions and answers are hidden. Alex expects
photos next week to make the rest of the site live, which should lift the score before any other
fix; re-run the audit then. The freshness items (page dates, sitemap lastmod, feed, about 10 points)
do not depend on drop mode.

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
| Gemini | not run | not run | The :11458 proxy is on Devin's Mac mini only |
| Perplexity | not run | not run | The free UI now shows "Sign up and repeat your request" for logged-out queries; the capture got no answers |

Category queries are won by Etsy, Ceramicah, Studio Jed, Loram Ceramics, Salt Stone, Oblist, Artful Home,
Reddit and editorial lists (NYT, Architectural Digest, The Kitchn).

## Fix list, in order of payoff

1. **Answer blocks on the live pages (+16).** On the home/Editions page and `info.html`, phrase section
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

Items 1-5 bring the audit to about 95/100 once the pages are live. Re-run with the same configs after
the fixes and compare with `python3 -m zs_aeo compare`.
