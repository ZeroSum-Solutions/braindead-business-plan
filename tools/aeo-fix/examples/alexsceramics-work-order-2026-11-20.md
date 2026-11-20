# Fix sprint work order: Alex Roth Ceramics

Audit: 60/100 (Fair) on https://alexsceramics.com. Up to 40 points recoverable on the site itself.

> **Warning:** 7 page(s) redirect to the home page (/collection.html, /gallery.html, /studio.html, /trade.html, /archive.html, /faq.html, /commission.html). Part of the site looks unpublished (launch, drop or maintenance mode). The score covers only the live part; rerun once those pages are live.
> **Warning:** Every unknown address redirects to the home page, so only sitemap and home-page links were checked.

Estimates are first guesses for a small site; record the real time next to each step.

## On the site

### 1. Decide on pages that are not live
**Pages:** /collection.html, /gallery.html, /studio.html, /trade.html, /archive.html, /faq.html, /commission.html · **Who:** Owner · **Estimate:** 15 min

- [ ] Confirm whether each hidden page is meant to be hidden (a drop, launch or maintenance mode).
- [ ] Plan the rest of the sprint for the site as it will be, and rerun the audit once the pages are live.

### 2. Phrase headings as buyer questions
**Points:** 8.0 (0% of 3 content pages) · **Who:** Agent drafts, owner approves · **Estimate:** 60 min

- [ ] List the questions buyers ask (from the tracking prompts, the owner's inbox and the FAQ).
- [ ] Rename section headings on content pages to those questions.
- [ ] Owner approves the wording.

### 3. Open each section with a 40-60 word answer
**Points:** 8.0 (0% of 3 content pages (legal pages excluded)) · **Who:** Agent drafts, owner approves · **Estimate:** 90 min

- [ ] Under each question heading, write a 40-60 word plain answer that stands alone, using only facts already on the site or confirmed by the owner.
- [ ] Fix wrong facts the engines repeat first (see 'What the engines say').
- [ ] Owner approves every answer before it goes live.

### 4. Mark up the FAQ
**Points:** 4 (missing) · **Who:** Agent · **Estimate:** 20 min

- [ ] Generate FAQPage JSON-LD from the questions and answers already on the page (word for word).
- [ ] Leave out answers the business has not decided yet.

### 5. Date every content page
**Points:** 4.0 (0% of pages) · **Who:** Agent · **Estimate:** 20 min

- [ ] Add dateModified (and datePublished where known) to each page's WebPage JSON-LD.

### 6. Publish an FAQ
**Points:** 4 (missing) · **Who:** Agent drafts, owner approves · **Estimate:** 45 min

- [ ] Collect 6-10 real questions with the owner's answers; publish them on an FAQ page or section that is live.

### 7. Add lastmod dates to the sitemap
**Points:** 3 (missing) · **Who:** Agent · **Estimate:** 30 min

- [ ] Give each sitemap entry the date its visible content last changed (not the build date).

### 8. Add a feed
**Points:** 3 (missing) · **Who:** Agent · **Estimate:** 45 min

- [ ] Publish an RSS or Atom feed of dated news (drops, launches, posts) and link it from every page's head.

### 9. Add an author signal
**Points:** 2 (missing) · **Who:** Agent · **Estimate:** 10 min

- [ ] Add <meta name="author"> and author: Person on each WebPage.

```
<meta name="author" content="FOUNDER"/>
```

### 10. Add breadcrumbs to inner pages
**Points:** 2 (missing) · **Who:** Agent · **Estimate:** 15 min

- [ ] Add a BreadcrumbList (Home > Page) to every inner page.

```
{"@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"Alex Roth Ceramics","item":"https://alexsceramics.com/"},{"@type":"ListItem","position":2,"name":"PAGE","item":"PAGE_URL"}]}
```

### 11. Serve a markdown twin
**Points:** 2 (no) · **Who:** Agent · **Estimate:** 30 min

- [ ] Serve /index.md (or answer Accept: text/markdown) with the page's text.

## Off the site

### 12. Correct the facts on the sources the engines read
**Who:** Agent drafts, owner approves · **Estimate:** 120 min

- [ ] Check each top source below for wrong or missing facts: prices, policies, hours, service area, what the business makes.
- [ ] Agent drafts the corrections; owner makes them where a login is needed (Google Business Profile, Etsy, Instagram bio, directories) or approves the agent doing it.
- [ ] Add the business to the places the category answers cite, only where it truly fits (no fake reviews, no undisclosed posts).

**Where the engines learn about the business** (source sites on branded questions):
- facebook.com: 4
- instagram.com: 4
- threads.com: 2
- tiktok.com: 2

**Who wins the category questions** (source sites on unbranded questions):
- instagram.com: 5
- studio-jed.com: 4
- etsy.com: 3
- entler.co: 3
- loramceramics.com: 3
- artfulhome.com: 2
- youtube.com: 2
- saltstoneceramics.com: 2
- lamag.com: 2
- facebook.com: 2

## What the engines say (owner checks each for wrong facts)

**google_ai_mode: What is Alex Roth Ceramics and what do they make?**

> Alex Roth Ceramics is a small-batch, handmade pottery studio run by ceramicist Alex Roth, who transitioned into full-time pottery after being laid off from a ten-year corporate career. Operating online through alexsceramics.com and documenting his studio process on Instagram (@thealexroth), he focuses on limited-edition drops and custom commissions. Facebook ·Alex Roth +2 What They Make Sgraffito 

**google_ai_mode: Is alexsceramics.com a legitimate place to buy handmade mugs? What do they sell and how much?**

> Yes, alexsceramics.com is the official online storefront for Alex Roth Ceramics, a legitimate independent pottery studio. Based on his social media presence (Instagram @thealexroth and Facebook), he is a real studio potter who transitioned from a corporate career to making small-batch, hand-carved stoneware mugs and ceramic lighting, with recent drops selling out quickly. Instagram ·thealexroth +2

**google_ai_mode: Who is Alex Roth, the ceramic artist, and what is his work like?** (brand not visible)

> Alex Roth is [Highlight start] a ceramic artist who transitioned to full-time pottery [Highlight end] after being laid off from a ten-year corporate career. He has built a strong following online—sharing his "build in public" studio journey on Instagram (@thealexroth) and Facebook (@alexhroth)—where his small-batch drops regularly sell out within minutes. Facebook ·Alex Roth +3 Background & Career

**google_ai_mode: What is the Alex Roth Ceramics return and shipping policy?**

> Alex Roth Ceramics does not have a publicly published return or shipping policy online. The Los Angeles ceramic artist—who posts under @thealexroth and @alexhroth—sells small-batch, numbered drops directly through a link-in-bio storefront rather than a traditional, permanently open e-commerce catalog. Facebook ·Alex Roth What Is Known About Orders & Shipping Drop-Based Releases. Pieces are sold in

**claude: What is Alex Roth Ceramics and what do they make?** (brand not visible)

> I don't know of a company called Alex Roth Ceramics, so I can't say what they make. I'd rather not guess from the name, since it could be a small studio or individual potter with little online presence, and I don't want to invent product details. Here's where you could look: - **Instagram** (https://www.instagram.com): most independent ceramicists post their work there. - **Etsy** (https://www.ets

**claude: Is alexsceramics.com a legitimate place to buy handmade mugs? What do they sell and how much?** (brand not visible)

> I don't know alexsceramics.com, and I can't browse the site from here. I can't tell you whether it's legitimate, what it sells, or what it charges, and I won't guess at products or prices. **Quick checks to run yourself** 1. **Domain age and owner:** Look it up at https://lookup.icann.org. A domain registered only weeks or months ago with hidden details is a yellow flag for a shop claiming to be e

**claude: Who is Alex Roth, the ceramic artist, and what is his work like?** (brand not visible)

> I don't have reliable information about a ceramic artist named Alex Roth, so I can't say who he is or describe his work without guessing. The name is fairly common, and I don't want to blend him with other artists or invent a biography. Here is where you could verify his work: - **Instagram (https://www.instagram.com):** most working ceramicists post their pieces, studio process, and sale announce

**claude: What is the Alex Roth Ceramics return and shipping policy?** (brand not visible)

> I don't know of a company called Alex Roth Ceramics, so I can't tell you its return and shipping policy. I'd rather not guess, since policies for handmade ceramics vary a lot. To find the real policy: - **Check the shop's website.** Look in the footer or main menu for "Shipping," "Returns," "FAQ," or "Policies." Shopify stores often have these at `/policies/shipping-policy` and `/policies/refund-p

**claude_web: What is Alex Roth Ceramics and what do they make?** (brand not visible)

> I couldn't find a business or artist called "Alex Roth Ceramics", so I can't say what they make. I don't know of one. These are the nearest matches, and none of them is an Alex Roth: - **Roth Keramik (Roth Ceramics, Germany):** 1stdibs lists studio pottery vases under this name, including 1970s pieces with lava glazes. It's a German producer, not an individual named Alex. - **Carla Roth:** A ceram

**claude_web: Is alexsceramics.com a legitimate place to buy handmade mugs? What do they sell and how much?** (brand not visible)

> I couldn't find independent evidence either way. The site looks like a real, small, single-artist shop, but I can't confirm that it's legitimate. **What it sells** - The site is branded "Alex Roth Ceramics". It sells hand-carved sgraffito stoneware mugs, each 12–14 oz. - The current drop is "Edition 01 · West", a set of 55 western-themed mugs with punny names such as "Dark Horse", "Bone Dry" and "

**claude_web: Who is Alex Roth, the ceramic artist, and what is his work like?** (brand not visible)

> I couldn't find a ceramic artist named Alex Roth, so I can't tell you who he is or what his work is like. I ran two searches. Neither turned up a ceramicist by that name, and I don't want to guess or mix him up with someone else. **Other people named Alex Roth in the results (none is described as working in ceramics):** - An art therapist in Brooklyn, NY, with a Pratt Institute master's degree ([P

**claude_web: What is the Alex Roth Ceramics return and shipping policy?** (brand not visible)

> I couldn't find a return or shipping policy for Alex Roth Ceramics. Two searches turned up no website, shop or policy page under that name, so I don't know the business and can't say what its terms are. Here is what the searches did turn up: - **Other ceramics sellers' policies.** The first search returned policies from [Heath Ceramics](https://heathceramics.com/pages/shipping-returns), [East Fork

## Close the sprint

- [ ] Rerun `python3 -m zs_aeo audit` and `track` with the same configs; compare with `python3 -m zs_aeo compare`.
- [ ] Post the before/after table and the real time per step.
