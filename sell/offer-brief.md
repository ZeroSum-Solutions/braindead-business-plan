# Offer brief — Braindead (ZAB-7)

**Update 2026-12-01 (Sell track restart).** Since the brief was accepted:
- The company is **Braindead** (ZAB-51, 2026-11-30); the site will be gobraindead.com.
- Devin chose the newer self-serve prices and terms (ZAB-122, ZSB-81). Alex and Meagan accept or decline
  them through item 1; until then they are marked ⚠ below.
- The first paid offer is the **AEO audit and fix sprint** (ZAB-110, SS-022), new section 4.1.
- The draft agreement for the audit is `sell/audit-agreement.md` (ZAB-34, SS-021). The warm-message drafts
  are `sell/warm-messages.md` (ZAB-32). Nothing in them is sent or published without a person's yes.
- Positioning proposal (Alex, 2026-11-24, draft PR #16): any business stage, evaluate → optimize →
  automate, alongside Shopify, with Braindead as its own first case. Section 1 still reads "solo operators"
  until Devin and Meagan confirm.

**Status (original): DRAFT, written 2026-11-18 for Alex.** ZAB-7 is done when this brief and
`leads-brief.md` reflect the current customer, prices, channels and refund policy, and Alex and
Meagan record acceptance on the ticket. Prices and policies below are copied from `BRIEF.md` §3 and
the ZAB-7 decisions. Everything marked ⚠ is not decided; this draft does not decide it.

Structure follows the $100M Offers method: dream outcome, problems, solutions, stack, guarantee,
scarcity, name.

## 1. Who it is for

Solo operators who sell online: products, or themselves as a service (a physical service or what
they know). Not one niche (ZAB-1).

Research (`research/04-solo-starters/segment-scores.md`, judgment scores) ranks
**visual-portfolio service solos** highest: interior designers, photographers, stylists, florists,
event and makeup artists. Their portfolio is the product, and one booked project is worth far more
than the setup price. Use them for examples and first outreach. This is a starting point, not a
niche decision; target picks come from the AI-recommendation data set (ZAB-50).

Mark (interior design) is an example, not a confirmed prospect.

## 2. Dream outcome

"I am open for business. People can find me, see my work and book me, and I did not have to learn
ten tools to get there."

The four value levers, in the customer's terms:

| Lever | Today, without us | With the Launch Kit |
|---|---|---|
| Outcome | A half-built site, an Instagram page, a free booking link | One place: site, portfolio, booking, found by AI assistants |
| Likelihood it works | Stalls at the tooling | We build it; they approve it |
| Time | Weeks of evenings | 14 days from complete intake (section 4) |
| Effort | Pick, learn and connect 4–6 tools | Answer questions, send photos, approve |

## 3. Problems and what we do about each

| Problem the solo has | What we deliver | How we make it |
|---|---|---|
| "I do not have a real website." | A site built for their trade | Mish (`od agency build`), zs-design |
| "My work is scattered across my phone and Instagram." | A portfolio laid out to sell | zs-design references, their photos |
| "People message me and I lose them." | Booking page with confirmations | zs-business booking (tested in ZAB-33) |
| "Nobody finds me, and AI assistants never mention me." | AEO setup: plain service pages, answered questions, consistent facts | AEO method from ZAB-6 |
| "My social profiles look like a hobby." | Social profiles set up to match the site | Brand kit in zs-business |
| "Once it is built, who keeps it running?" | Care plan | Agents draft, a person approves |

## 4. The offer

### Agency (we do it for you) — available now

| Item | Price | What is in it |
|---|---|---|
| **Launch Kit** | **$1,500** one-off | Site, portfolio, booking, AEO setup, social profiles |
| **Founding price** | **$750** | Same Launch Kit, for the first 3 clients, in exchange for case-study rights |
| **Care** | **$99/month** | Hosting, uptime and security updates, backups, a monthly check of the business's listings and how AI search describes it, and up to 30 minutes of small edits a month (text or photo swaps; minutes do not roll over). New pages, redesigns and new integrations are extra, quoted at $200/hour |

Delivery: 14 days from complete intake (photos, copy and logins all in). Bigger projects can
carry a longer quoted time; we adjust once the first builds are timed.

Free testers get self-serve portal access only, with no free Launch Kit (settled 2026-11-23; this
replaces ZAB-48's "first build clients may be free"). A free tester does not use one of the 3
founding slots; the founding clients count as paid (ZAB-53). The founders check in with every
free tester to collect feedback on the site and what to fix or improve.

### 4.1 AEO audit and fix sprint (we find it, then we fix it) — the first paid offer

The test from ZAB-110: run it before Jan 14, continue only on a payment or deposit, drop it by mid-December
otherwise. Built and tested on Alex's sites and our own (zerosumsolutions.com, then gobraindead.com).

| Item | Price | What is in it |
|---|---|---|
| **AEO audit** | **$500** one-off (Stripe link approved, ZAB-148 item 9) | A 0–100 site audit (`tools/aeo`), the business's questions asked on the answer engines twice on two days, who gets named instead, and a fix plan in priority order. Delivered as a report with evidence. Delivery date quoted per audit until one timed audit proves 5 business days (item 29) |
| **Fix sprint** | **$1,500**; the $500 audit is credited, so $1,000 more after an audit (Alex, 2026-12-03) | **We make every fix ourselves**, on any platform (static, Shopify, Wix, Squarespace, WordPress): structured data, answer blocks, llms.txt, AI crawlers allowed, sitemap and IndexNow, listings and profiles. The client approves the copy and gives access; they never do manual fixes. Where a platform cannot take a fix, we say so and offer the Launch Kit move instead |
| **Care** | $99/month (section 4) | Includes the monthly AI-search check: tracking on the same questions, what changed, and the next fixes (`zs_aeo_fix measure`) |

What we may say about it: "We check how AI assistants answer your customers' questions, show you who they
name instead of you, and fix what is in your control." Never a promise to appear in an answer.

### Self-serve (you do it with our agents) — soft launch Jan 14, public Jan 27

**⚠ Newer set (ZAB-122, ZSB-81, Devin 2026-11-28), pending Alex and Meagan through item 1:**

| Price | Note |
|---|---|
| **$49/month** | Tier names as in ZSB-81 (zs-business PR #145) |
| **$99/month** | |
| **$199/month** | |
| Enterprise by quote | |

Terms in the newer set: a 14-day trial with a card, no money-back, and a refund never deletes data.

The older set, kept for the record until the newer one is accepted:

| Tier | Price | For |
|---|---|---|
| **Solo** | **$49/month** | One person starting out |
| **Pro** | **$99/month** | A solo who needs more |
| **Enterprise** | **$499/month** ⚠ | Larger teams. The room said "500"; confirm the exact figure before any public price |

Tiers differ by business size, features, seats and departments, with usage limits on image
generation and agents. Devin drafts the limits by Dec 1 (ZAB-57). No tier limits are stated here.

**Dissent on record:** Meagan holds that self-serve should be $37 a month or less. The agreed
prices stand (2 to 1). This brief does not change them.

### Established businesses — unchanged

The 2026-11-10 sales-kit ladder stays: $1,000 read-only check → website audit from $1,500 →
assessment from $2,500 → first workflow from $5,000 → Care $750/month; Hub Studio $99/month, Pro
$199/month. Floor: $200 per founder hour.

## 5. Guarantee and refunds

**Self-serve (decided 2026-11-17, superseded):** no free trial. The first month is the tier price.
14-day money-back promise, no questions asked. On refund, the account data is deleted.
**⚠ Newer terms (ZAB-122):** a 14-day trial with a card, no money-back, and a refund never deletes data.
They replace the line above once Alex and Meagan accept them.

**AEO audit:** ⚠ refund terms are part of the one-page agreement (`sell/audit-agreement.md`), which needs
Devin's separate yes (ZAB-148 item 9).

**Agency Launch Kit (Alex 2026-11-19, Meagan confirmed 2026-11-23):** full refund before the
build starts. Once the build starts, two revision rounds and no cash refund.

## 6. Scarcity and urgency (true ones only)

- **3 founding slots at $750.** This is real: the price ends after three clients.
- **About 20 free tester places** on the portal at soft launch (ZAB-48).
- No invented deadlines. No countdown that resets.

## 7. What we may say, and what we may not

Say:
- "We build your site, portfolio and booking, and set you up to be found by AI assistants."
- "Founding price for our first three clients, in exchange for a case study."
- "You approve everything before it goes live."

Do not say:
- Any revenue, lead or ranking promise. We have no result to cite yet in this launch window.
- "Guaranteed to appear in ChatGPT." Nobody can promise that.
- Any client count, cash target or deadline that the team has not agreed (ZAB-53).
- The Enterprise price in public, until confirmed.
- ~~A product name, until ZAB-51 is decided.~~ Decided 2026-11-30: Braindead. Say "Braindead" and
  gobraindead.com once the site is live; until then, no public link.

A person checks every claim before it is sent or published.

## 8. Name of the offer

"Launch Kit" is the working name from the decision log. It may change with the product name
(ZAB-51). Keep "Founding price" and "Care" as they are.

## 9. Answers to the open questions (Alex, 2026-11-19; Meagan confirmed 2026-11-23)

Logged on ZAB-106.

1. **Agency refund policy.** Full refund before the build starts. Once the build starts, two
   revision rounds and no cash refund. Rejected: no guarantee; revisions until approved. This
   covers the agency offer only; the self-serve promise is in section 5.
2. **Delivery time.** 14 days from complete intake (photos, copy and logins all in). Adjust once
   the first builds are timed; bigger projects can carry a longer quoted time.
3. **Care at $99/month.** Contents as in section 4. Extras are quoted at $200/hour.
4. **The $200 founder-hour floor.** Applies to the $1,500 Launch Kit as an internal budget check:
   the package is scoped to fit about 7.5 founder hours, with agents doing the rest. It is not a
   promise or cap shown to the client. The three $750 founding clients are exempt; the
   case-study rights cover the difference.
5. **Founding slots and free builds** (ZAB-53). Three paid founding clients at $750, counted as
   paid. Free build clients do not use a founding slot. The founders check in with every free
   tester for feedback on the site and what to fix or improve. Free testers get self-serve
   portal access only, with no free Launch Kit. This replaces the ZAB-48 line that first build
   clients may be free.
6. **Case-study rights.** A founding client grants business name, logo, site URL, before/after
   screenshots and one quote. Numbers and on-camera video only if they opt in. They approve each
   piece before it is published and can withdraw consent for future use. Goes into the
   agreement (ZAB-34).

## 10. Acceptance

| Person | Accepted | Date | Note |
|---|---|---|---|
| Alex | Yes | 2026-11-24 | Answers written 2026-11-19 |
| Meagan | Yes | 2026-11-23 | Confirmed all six answers on ZAB-106 |
