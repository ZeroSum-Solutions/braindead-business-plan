# ZeroSum agent-business research: answers for the 2026-11-17 meeting

Written 2026-11-17 with a 15-minute research budget. Most revenue figures come from trackers (Latka, Sacra, arr.club) and vendor blogs. Treat them as directional. "Unverified" means I found no source that I trust. Entries marked "(prior knowledge)" come from my own background knowledge and were not checked by search this session.

## TL;DR for the meeting

- **Pick 1: a productized AEO/SEO service plus tracker, dogfooded on ZeroSum.** The tool category is hot: Profound raised a $180M Series D at $1.8B, Peec reports about $20M ARR (Sacra estimate). Services are the fastest cash route to learn what works. [S12][S13]
- **Pick 2: AI receptionist / voice agent for local businesses.** Real demand: Beside reports $4M ARR and 20,000+ customers; Newo raised $25M. Reseller margins are healthy. Dogfood fit is partial: we can answer our own booking line. [S5][S6]
- **Pick 3: sell zs-business as the "agent-run business" kit** (CRM + booking + inbox + approvals + MCP adapter). Our moat is the approval gates and MCP adapter. Wrap it as a vertical "AI employee" for one niche, not a generic tool. [S18]
- **Do not lead with an MCP marketplace.** About 15,000+ servers exist and fewer than 5% earn anything (sources conflict). Ship MCP tools as a distribution channel for our products, not as a business. [S9]
- **Do not build a generic AI wrapper SaaS.** Reported gross margins are 25-35% and churn is high (weak sources). Only narrow, painful niches work. [S10]
- **Faceless AI channels are a risk, not a plan.** YouTube enforces "inauthentic content" at channel level; thousands of channels were flagged. Use founder-led content with AI-assisted production. [S11]
- **AI UGC ads: proven product category, thin as a services business.** Arcads reports $10-15M ARR with about 8 staff, but the tools are commoditizing. Use Higgsfield to make our own ads first. [S7]
- **Agent team pattern: supervisor + 3-6 named role agents + ticket queue + human approval on anything external + maker-checker.** This matches Anthropic's orchestrator-worker design. Budget tokens (about 15x chat) and turns. [S14]
- **Marketing order for Q1:** (1) founder-led short video using our own build logs, (2) cold email on warmed domains via Clay + Instantly, (3) AEO content and Reddit/YouTube presence, (4) partnerships. Human stays on: voice, offers, replies, relationship calls. [S8][S15]
- **AEO checklist first, llms.txt last.** llms.txt has no proven lift for citations; schema and direct-answer content are cheap. Track visibility with Peec or Otterly (from $29/mo). [S3][S13]
- **Apply Hormozi to the offer, not the tech:** Value Equation + guarantee on the receptionist/AEO offer, Core Four for lead gen, Money Models (attraction, upsell, downsell, continuity) for pricing. Use local skills `100m-offers` and `100m-leads`. [S16]
- **Decision for the meeting:** choose ONE vertical and ONE service-plus-software offer for a 30-day test. Our recommendation: AEO/SEO productized service for local SMBs, with the AI receptionist as the upsell.

---

## 1. Ranking of 8 AI business models (least ongoing work for most money)

Rank is my judgment from the evidence below. "Work" means ongoing human hours per $ of revenue once running. DOGFOOD = can ZeroSum use it on itself first.

| # | Model | Typical pricing | Margin (reported) | Work-to-revenue | Proof (revenue claims) | DOGFOOD |
|---|---|---|---|---|---|---|
| 1 | AI receptionist / voice agents for local business (reseller or own product) | Reseller $300-$1,500/mo per client; ElevenLabs Reception reported at $29/mo self-serve (headline only) | Reseller gross margin likely 60%+ on usage cost (unverified, my estimate) | Low after setup; support and call QA remain | Beside: $4M ARR, 20,000+ customers; Newo: $25M Series A; RingCentral AI Receptionist: 8,300 customers [S5][S6] | MEDIUM: answer our own booking line via zs-business |
| 2 | Productized SEO + AEO content / visibility service | Retainers $1-5K/mo (agency range, vendor sources) | 50-70% gross, 20-35% net for well-run agencies [S1] | Medium; content is automatable, review is human | Tool category: Profound $1.8B valuation; Peec about $20M ARR (Sacra est.); Otterly ~$0.77M (Latka, low confidence) [S12][S13] | HIGH: we need our own AEO |
| 3 | Vertical AI agent / "AI employee" for SMB niche | Outcome or seat pricing; $1,500-$3,000/mo cited as the solo-founder target (trends.vc) [S18] | Software-like if usage costs are controlled; unverified | Medium early, low later | Enterprise: Sierra $150-200M ARR (conflicting), Harvey $300M ARR (one source); SMB: Avoca raised $125M [S18]. Lindy, Sintra, Relevance AI revenue: unverified | HIGH: zs-business already runs our CRM/booking |
| 4 | AI automation agency / retainers | Discovery $1.5-3K, build $5-25K, retainer $1-5K/mo; average retainer about $3.2K [S1] | 50-70% gross; 20-35% net (conservative source) vs 55-80% claims from vendors [S1] | High: custom builds, client support | Mostly anecdote; small studios averaged 19% net in 2025 (Iota Finance via Automaton) [S1] | MEDIUM: we can automate our own ops |
| 5 | AI UGC / ad creative services | Per-video $50-300 or retainer $2-6K/mo (prior knowledge, unverified) | Good on cost; price pressure from tools | Medium: briefs, review, testing | Tools: Arcads $15M annual revenue Apr 2026 (Latka, CEO-confirmed), Creatify $5-9M (conflicting) [S7] | HIGH: Higgsfield subscription makes our own ads |
| 6 | Templates / skills / MCP marketplaces | Most servers free; paid tier $19-$149/mo; marketplace take reported at 15% (one vendor claim) [S9] | High if sold, but few buyers | Low per unit, low volume | Apify reportedly paid out over $560K to developers in Sept 2025 (aggregator, single source). Under 5% of servers earn anything [S9] | HIGH: we ship these anyway |
| 7 | Micro-SaaS / AI wrapper | $19-$99/mo | Thin wrappers 25-35% gross vs 70-85% classic SaaS (weak source) [S10] | Medium: support, churn | Base rate: hundreds to low thousands MRR; median profitable about $4.2K MRR (weak sources) [S10] | MEDIUM |
| 8 | Faceless content channels | AdSense, sponsorships | High cost margin | Medium: channel-level policy risk | YouTube flagged thousands of channels; 16 large channels terminated in Jan 2026 (HackerNoon) [S11] | LOW: no brand fit |

Notes.
- Most agency margin claims come from vendor blogs. The conservative source (Automaton) is the one to plan with. [S1]
- ARR numbers for private AI companies are often run-rate or monthly x12. One source cites a $14M vs $3M gap for 11x. [S18]

---

## 2. Proven vs trending (late 2025 to Nov 2026)

### Proven (money and customers on record)
- **Voice receptionist for SMB:** Beside $4M ARR / 20,000+ customers; RingCentral 8,300 AI Receptionist customers; Retell AI reported $50M ARR (headline only, not opened). [S5][S6]
- **AI UGC ad tools:** Arcads about $15M annual revenue (Latka, Apr 2026) with 8 staff; Creatify $5-9M. [S7]
- **AI-search visibility software:** Profound $180M Series D at $1.8B (Sept 2026); Peec about $20M ARR (Sacra estimate, company claims vary). [S12][S13]
- **Vertical enterprise agents:** Sierra, Harvey (see table). [S18]
- **Retainers as the standard agency model.** [S1]
- **Supervisor + specialist agents** as the common production design; Anthropic reports its lead + subagent system beat a single agent by 90.2% on its internal eval. [S14]

### Trending (strong buzz, thin proof)
- **MCP monetization:** many servers, almost no revenue. [S9]
- **llms.txt as an AEO lever:** disputed; Google does not use it as a signal (per one checklist source). [S3]
- **"AI employee" personas** (Sintra, Lindy): popular, revenue unverified. [S18]
- **AI SDR / cold email by AI:** an analysis of 100K paired sends found AI-written emails got 4.1% replies vs 5.2% human. Deliverability drives outcome. [S8]
- **Zero-click shift:** a randomized study found AI Overviews cut organic clicks 39.8% (1,065 users, so small sample); AI Mode reached only 0.34% of searches in Jan-Apr 2026 (SparkToro). [S4]
- **Faceless AI channels:** policy risk is rising. [S11]

---

## 3. Marketing: channels and automation

Channel effectiveness below is my judgment from the evidence plus prior knowledge. Few primary sources report channel ROI; mark all ROI claims unverified.

| Channel | Why it fits | Automate with | Must stay human |
|---|---|---|---|
| Founder-led short video (TikTok, Reels, Shorts, X) | Build-in-public proof from our own agent team is hard to copy | Record once; Opus Clip for clips; Buffer or Metricool for scheduling; Higgsfield for b-roll and hooks | The story, the opinions, the face and voice |
| Cold email | Direct to SMB owners; works if deliverability is managed | Clay (enrichment) + Instantly or Smartlead (sending); n8n or Composio to connect CRM (zs-business) [S8] | Offer, target list rules, reply handling, any claim in the copy |
| UGC / paid ads | Fast test of offers | Higgsfield Marketing Studio, Arcads, Creatify [S7] | Compliance, final approval, budget |
| SEO / AEO content | Compounds; also our own product | Our agent team drafts; tracker via Peec or Otterly [S13] | Facts, quotes, final edit, original data |
| Communities (Reddit, Discord, Skool-style) | Reddit is a heavy AI citation source (claims of 40-47%, unverified) [S3] | Monitoring alerts only | All posting; fake or astroturfed posts get banned |
| Partnerships (agencies, SMB tools, consultants) | Cheapest distribution for a reseller offer | CRM follow-up sequences | The relationship |

Cold email facts: B2B open rates fell from about 35-45% (2022) to about 12-18% (Q1 2026) per a vendor-affiliated source; new domains need 2-4 weeks of ramp-up; reply rates range 0.45-4.5% depending on how they are counted. [S8]

---

## 4. Leading voices per channel

I verified only items with a source. Everything else is prior knowledge and needs a quick check before the meeting.

| Name | Channel / focus | Why it matters | Status |
|---|---|---|---|
| Liam Ottley | YouTube, AI automation agency (Morningside AI) | Popularized the AAA model; about 713K subscribers (third-party list) [S17] | Verified (third-party) |
| Nick Saraev | YouTube, Make.com and n8n automation | About 200K subscribers (third-party list) [S17] | Verified (third-party) |
| Greg Isenberg | YouTube + Startup Ideas Podcast, ideas and vibe-coded products | About 667-673K subscribers (July 2026 trackers) [S17b] | Verified (trackers) |
| Jono Catliff | YouTube, AI agency and community | About 100K subscribers [S17] | Verified (third-party) |
| Alex Hormozi | YouTube, podcast, books; Acquisition.com | Still active: $100M Money Models launched Aug 2025 [S16] | Book verified; current audience size unverified |
| Codie Sanchez | YouTube, buying boring businesses | Relevant for the "buy and automate" angle | Unverified this session (prior knowledge) |
| Alex Finn, Matt Wolfe, Nate Herk, Matthew Berman | AI tools and agent tutorials | Prior knowledge; check before citing | Unverified |
| Neil Patel, Ahrefs YouTube, Kevin Indig, Lily Ray | SEO / AEO | Prior knowledge | Unverified |
| Arcads and Creatify founders (Romain Torres) | UGC ads | Public revenue interviews [S7] | Verified (interviews) |

Action: assign one person to pull current subscriber counts and top-10 recent videos for each name from YouTube directly.

---

## 5. Building an agent team of employees

**Proven pattern (use this):**
1. One supervisor agent routes work and checks results. It does not just aggregate; it checks citations and contradictions. [S14]
2. 3-6 named role agents (for example: Researcher, Writer, Outbound, Support, Ops). Avoid swarms. [S14]
3. A ticket queue as shared state (zs-business inbox and approvals fit here).
4. Human approval gate on anything customer-facing, irreversible, or paid. [S14]
5. Maker-checker: a second agent or model reviews each output before it ships. Per our own rules, use another model family.
6. Explicit budgets for turns, tokens and dollars; circuit breakers on repeated failure. [S14]
7. Delegation prompts with clear objective, scope and done check. Anthropic found poor subagent behavior came from vague delegation. [S14]

**Frameworks and products**

| Tool | Use for | Note |
|---|---|---|
| Claude Agent SDK | Our core runtime | No independent comparative production data found |
| OpenAI Agents SDK | Handoffs and guardrails | Not covered by my search; unverified |
| LangGraph | Stateful graphs; one team uses it for production | [S14] |
| CrewAI | Prototyping (one team's use) | [S14] |
| n8n / Zapier / Composio | Glue to SaaS tools | Prior knowledge |
| Lindy, Relevance AI, Sintra | No-code "AI employee" products; competitors for the SMB lane | Revenue unverified |

**What fails**
- Cascading errors when one agent's bad output feeds the next. [S14]
- Infrastructure and integration problems, not model quality (ZenML analysis of 1,200 deployments, as reported). [S14]
- Cost blowups when all agents can talk to each other; multi-agent runs use about 15x chat tokens. [S14]
- Tasks that need one shared context or many dependencies. [S14]
- A claim that 40% of pilots fail within six months circulates in derivative posts; I could not verify it.

---

## 6. SEO + AEO in 2026

**Why now:** AI Overviews reduced organic clicks 39.8% in a 1,065-user randomized study; 68% of US Google searches ended without a click in early 2026 (SparkToro, via TechWyse). AI Mode share is still tiny (0.34%). [S4]

**Checklist (ordered by cost vs. evidence)**
1. Let AI crawlers in: check robots.txt for GPTBot, ClaudeBot, PerplexityBot, Google-Extended. [S2][S3]
2. Start every section with a 40-60 word direct answer; use question-shaped headings. [S3]
3. Add Article and FAQ schema; keep entity data consistent (Organization, sameAs links). Note: schema has minimal effect on Perplexity per one source. [S3]
4. Build brand mentions where AI engines cite: Reddit, YouTube, review sites, Wikipedia-style entity pages. Reddit reportedly makes up 40-47% of some engines' citations (unverified, vendor analyses). [S3]
5. Publish original data and named expert authors; AI engines favor sources that add something new.
6. Fix speed and Core Web Vitals. [S3]
7. Track citations weekly across ChatGPT, Perplexity, Google AI Overviews and Claude; log which prompts name us.
8. llms.txt: add it last. Cheap, but no proven citation lift and Google ignores it. Useful for developer docs. [S3]

**Tracking tools**

| Tool | Fit | Evidence |
|---|---|---|
| Profound | Enterprise | $180M Series D, $1.8B valuation [S12] |
| Peec AI | Mid-market | About $20M ARR (Sacra est.) [S13] |
| Otterly.AI | Cheapest self-serve, from $29/mo | [S13] |
| Scrunch, AthenaHQ | Alternatives | Named in a vendor list; not checked [S13] |

Claude as an answer engine: no tracking data found; unverified.

---

## 7. Hormozi frameworks as Q1 checklists

Local skills: `/Users/zero-suminc./projects/tools/zs-skills/skills/research/100m-offers/SKILL.md` and `/Users/zero-suminc./projects/tools/zs-skills/skills/research/100m-leads/SKILL.md`. Run them; do not copy their content here. Money Models and Rule of 100 have no local skill (candidate to add).

**Grand Slam Offer / Value Equation ($100M Offers).** Run `100m-offers` per business.
- [ ] Name the dream outcome in the customer's words.
- [ ] Raise perceived likelihood: case studies, guarantee, trial results.
- [ ] Cut time delay: first win inside 7 days (for example, receptionist live in 48 hours).
- [ ] Cut effort and sacrifice: done-for-you onboarding.
- [ ] Add bonuses and a risk-reversing guarantee; name the offer.

**Core Four + lead magnets ($100M Leads).** Run `100m-leads`.
- [ ] Warm outreach to existing contacts; cold outreach; content; paid ads.
- [ ] One lead magnet per offer: a free AEO audit or a "calls you missed" report.
- [ ] Pick one channel, hit a volume target, then add a second.

**Rule of 100.** 100 outreach actions per day for one core channel, or 100 minutes of content per day (as Hormozi states it; prior knowledge).
- [ ] Automate the action count with Clay + Instantly; a human reviews the first 50 sends.

**"More, better, new."** Scale an ad or channel in that order: more volume, better creative, then new channels. (prior knowledge)

**$100M Money Models (published 2025).** A money model is a sequence of offers: attraction, upsell, downsell, continuity. The attraction offer should pay back acquisition cost within about 30 days. [S16]
- [ ] Attraction: free or $1 audit.
- [ ] Upsell: done-for-you setup.
- [ ] Downsell: self-serve tool tier.
- [ ] Continuity: monthly retainer or subscription.

---

## Sources

- [S1] https://automatonagency.com/insights/ai-automation-agency-economics (agency margins, retainers); also https://enterprisedna.co/resources/ai-pulse/ai-pulse-2026-08-25-the-ai-implementation-agency-retainer-model-has-settled-into
- [S2] https://writesonic.com/blog/aeo-checklist
- [S3] https://hackernoon.com/the-dev-tool-aeo-checklist ; https://geotoolbox.ai/blog/aeo-best-practices ; https://www.weply.chat/blog/answer-engine-optimization-guide
- [S4] https://ppc.land/researchers-find-google-ai-overviews-cut-publisher-clicks-39-8/ ; https://www.techwyse.com/news/reports-data/google-zero-click-searches-68-percent-2026
- [S5] https://siliconangle.com/2026/02/10/newo-lands-25m-bring-production-ready-ai-receptionists-small-businesses/
- [S6] https://ascendants.in/the-ascendants/beside-ai-that-answers-your-phone-raises-32-million/ ; https://runtimewire.com/article/elevenlabs-reception-ai-receptionist-small-business ; https://enterprisedna.co/resources/news/retell-ai-50m-arr-voice-ai-market-validation-2026 (headline only)
- [S7] https://getlatka.com/companies/arcads.ai ; https://founderpath.com/resources/romain-torres-arcads-10m-arr-ai-video-ads-sales ; https://sacra.com/c/creatify ; https://www.arr.club/arcads-ai/arcads-ai-arr-hit-20m-with-a-team-of-10 (unverified $20M)
- [S8] https://dupple.com/learn/cold-email-deliverability-2026 ; https://syncgtm.com/blog/state-of-cold-email-2026 ; https://www.digitalapplied.com/blog/ai-sdr-real-performance-100k-email-analysis-2026
- [S9] https://dev.to/t49qnsx7qtkpanks/15000-mcp-servers-97m-monthly-downloads-and-almost-no-one-getting-paid-4g7b ; https://dev.to/nicolas_fainstein/the-state-of-mcp-monetization-in-2026-28i4
- [S10] https://preuve.ai/blog/are-micro-saas-ideas-still-profitable-2026 ; https://egoistai.pages.dev/articles/ai-saas-microstartup-case-studies
- [S11] https://hackernoon.com/youtubes-ai-slop-crackdown-cant-tell-a-directed-ai-film-from-a-bot-farm ; https://www.tubefilter.com/2026-07-13/youtube-inauthentic-content-monetization-policy-update/
- [S12] https://agentmarketcap.ai/blog/2026/10/07/profound-180m-series-d-1-8b-aeo-agentic-marketing-platform ; https://valueaddvc.com/blog/ai-search-optimization-startups-2026-geo-aeo-funding-investors
- [S13] https://sacra.com/c/peec/ ; https://sacra.com/research/peec-vs-profound/ ; https://yespress.io/six-tools-racing-brand-into-ai-answers.md
- [S14] https://www.anthropic.com/engineering/multi-agent-research-system ; https://dev.to/wilsonhoe/the-cascade-problem-why-your-multi-agent-system-will-break-in-production-and-the-5-patterns-that-3i5i ; https://jacar.es/en/lessons-from-agents-in-production-in-2025-summary-for-2026/
- [S15] https://coldiq.com/blog/how-the-top-1-make-cold-email-work-in-2026
- [S16] https://jxnl.co/writing/2025/08/20/the-100m-money-models-the-complete-report ; https://www.supersummary.com/100m-money-models/summary/
- [S17] https://www.atakinteractive.com/blog/17-ai-youtubers-were-actually-watching-right-now ; [S17b] https://creatordb.app/creatorstats/gregisenberg/
- [S18] https://trends.vc/ai-employees-named-personas-cautionary-tale-outcome-pricing/ ; https://www.saasmag.com/vertical-ai-agents-eating-horizontal-saas/ ; https://algeriatech.news/vertical-ai-agent-startups-enterprise-funding-wave-avoca-neocognition-2026/

Not verified in this session: Lindy, Sintra, Relevance AI revenue; Codie Sanchez and Hormozi current subscriber counts; OpenAI Agents SDK specifics; Claude as an answer engine tracking; Rosie, Smith.ai and Goodcall revenue; Pew data on AI Overviews.
