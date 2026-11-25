# Fix sprint work order: Zero Sum Solutions

Audit: 47/100 (Needs work) on https://zerosumsolutions.com. Up to 53 points recoverable on the site itself.

Platform: static. Scored on what static allows: 47.1/100.0 (47%).

Estimates are first guesses for a small site; record the real time next to each step.

## On the site

### 1. Open each section with a 40-60 word answer
**Points:** 8.0 (0% of 10 content pages (legal pages excluded)) · **Who:** Agent drafts, owner approves · **Estimate:** 90 min

- [ ] Under each question heading, write a 40-60 word plain answer that stands alone, using only facts already on the site or confirmed by the owner.
- [ ] Fix wrong facts the engines repeat first (see 'What the engines say').
- [ ] Owner approves every answer before it goes live.

### 2. Phrase headings as buyer questions
**Points:** 7.2 (10% of 10 content pages) · **Who:** Agent drafts, owner approves · **Estimate:** 60 min

- [ ] List the questions buyers ask (from the tracking prompts, the owner's inbox and the FAQ).
- [ ] Rename section headings on content pages to those questions.
- [ ] Owner approves the wording.

### 3. Publish /llms.txt
**Points:** 6 (missing (status 404)) · **Who:** Agent · **Estimate:** 15 min

- [ ] Generate it with `python3 -m zs_aeo_fix llms` from the live sitemap, review, publish at the site root.

### 4. Mark up the FAQ
**Points:** 4 (missing) · **Who:** Agent · **Estimate:** 20 min

- [ ] Generate FAQPage JSON-LD from the questions and answers already on the page (word for word).
- [ ] Leave out answers the business has not decided yet.

### 5. Date every content page
**Points:** 4.0 (0% of pages) · **Who:** Agent · **Estimate:** 20 min

- [ ] Add dateModified (and datePublished where known) to each page's WebPage JSON-LD.

### 6. Write alt text
**Points:** 4.0 (0% of 74 images) · **Who:** Agent drafts, owner approves · **Estimate:** 30 min

- [ ] Describe each image in plain words; the owner checks product names.

### 7. Add lastmod dates to the sitemap
**Points:** 3 (missing) · **Who:** Agent · **Estimate:** 30 min

- [ ] Give each sitemap entry the date its visible content last changed (not the build date).

### 8. Add a feed
**Points:** 3 (missing) · **Who:** Agent · **Estimate:** 45 min

- [ ] Publish an RSS or Atom feed of dated news (drops, launches, posts) and link it from every page's head.

### 9. Add the logo to the Organization
**Points:** 2 (missing) · **Who:** Agent · **Estimate:** 5 min

- [ ] Set logo to the site's logo file.

### 10. Add a WebPage entity per page
**Points:** 2 (missing) · **Who:** Agent · **Estimate:** 10 min

- [ ] Add a top-level WebPage (or AboutPage, ContactPage, Article) per page with url, name and description.

### 11. Link the official profiles
**Points:** 2 (missing) · **Who:** Agent drafts, owner approves · **Estimate:** 10 min

- [ ] Owner confirms which profiles are official (Instagram, Etsy, Google Business Profile, LinkedIn...).
- [ ] Add them as sameAs on the Organization.

### 12. Add breadcrumbs to inner pages
**Points:** 2 (missing) · **Who:** Agent · **Estimate:** 15 min

- [ ] Add a BreadcrumbList (Home > Page) to every inner page.

```
{"@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"Zero Sum Solutions","item":"https://zerosumsolutions.com/"},{"@type":"ListItem","position":2,"name":"PAGE","item":"PAGE_URL"}]}
```

### 13. Serve a markdown twin
**Points:** 2 (no) · **Who:** Agent · **Estimate:** 30 min

- [ ] Serve /index.md (or answer Accept: text/markdown) with the page's text.

### 14. Fix title lengths
**Points:** 1.9 (54% of pages) · **Who:** Agent · **Estimate:** 20 min

- [ ] Rewrite titles to 20-65 characters: what, for whom, brand.

### 15. Fix meta descriptions
**Points:** 1.9 (54% of pages) · **Who:** Agent · **Estimate:** 30 min

- [ ] Rewrite descriptions to 70-160 characters from the page's own facts.

## Close the sprint

- [ ] Rerun `python3 -m zs_aeo audit` and `track` with the same configs; compare with `python3 -m zs_aeo compare`.
- [ ] Write up the before/after table and the real time per step. The owner approves the exact copy before anything is published or sent.
