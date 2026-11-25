"""The fix sprint playbook, one entry per audit check (ids from tools/aeo/zs_aeo/audit.py).

who:     "agent" (an agent can do it alone with repo or CMS access), "owner" (needs the client: a login, a
         decision, or facts only they know), "both" (agent drafts, owner approves).
minutes: first estimates for one small site (5-20 pages). Replace them with the timings measured on the first
         sprints (alexsceramics.com, ZAB-113); the plan prints them as estimates.
snippet: a starting point the agent fills from the site's own facts. Never invent prices, policies or claims.
"""

FIXES = {
    # A. Crawler access
    "bots": dict(who="both", minutes=20, title="Let AI crawlers in",
        steps=["ZeroSum's default: allow every known AI crawler. Answer bots (OAI-SearchBot, ChatGPT-User, "
               "Claude-SearchBot, Claude-User, PerplexityBot, Perplexity-User) come first: they are how the "
               "assistants find and cite the site. Training bots (GPTBot, ClaudeBot, Google-Extended...) are "
               "allowed too unless the owner chooses otherwise.",
               "Platform switches: Squarespace Settings > Crawlers, untick 'Block known AI crawlers'; Wix, check "
               "the AI crawler setting; Shopify, check robots.txt.liquid for AI Disallow lines.",
               "Allow the blocked bots in robots.txt.",
               "If robots.txt already allows them, the 403/429 comes from the host or CDN bot protection: the owner "
               "(or whoever runs hosting) allows those user agents there."]),
    "robots": dict(who="agent", minutes=10, title="Publish robots.txt with a Sitemap line",
        steps=["Add /robots.txt that allows all and names the sitemap."],
        snippet="User-agent: *\nAllow: /\n\nSitemap: https://{domain}/sitemap.xml\n"),
    # B. Structured data
    "org": dict(who="agent", minutes=20, title="Add an Organization entity",
        steps=["Add top-level Organization (or LocalBusiness / Store / ProfessionalService) JSON-LD to every page, "
               "with name, url, logo, email and sameAs, from facts already on the site."],
        snippet='{{"@context":"https://schema.org","@type":"Organization","@id":"https://{domain}/#organization",'
                '"name":"{name}","url":"https://{domain}/","logo":"https://{domain}/LOGO","sameAs":["PROFILE_URL"]}}'),
    "person": dict(who="agent", minutes=10, title="Name the founder",
        steps=["Add founder: {\"@type\": \"Person\", \"name\": ...} to the Organization."]),
    "faq": dict(who="agent", minutes=20, title="Mark up the FAQ",
        steps=["Generate FAQPage JSON-LD from the questions and answers already on the page (word for word).",
               "Leave out answers the business has not decided yet."]),
    "breadcrumb": dict(who="agent", minutes=15, title="Add breadcrumbs to inner pages",
        steps=["Add a BreadcrumbList (Home > Page) to every inner page."],
        snippet='{{"@type":"BreadcrumbList","itemListElement":[{{"@type":"ListItem","position":1,"name":"{name}",'
                '"item":"https://{domain}/"}},{{"@type":"ListItem","position":2,"name":"PAGE","item":"PAGE_URL"}}]}}'),
    "webpage": dict(who="agent", minutes=10, title="Add a WebPage entity per page",
        steps=["Add a top-level WebPage (or AboutPage, ContactPage, Article) per page with url, name and description."]),
    "logo": dict(who="agent", minutes=5, title="Add the logo to the Organization", steps=["Set logo to the site's logo file."]),
    "sameas": dict(who="both", minutes=10, title="Link the official profiles",
        steps=["Owner confirms which profiles are official (Instagram, Etsy, Google Business Profile, LinkedIn...).",
               "Add them as sameAs on the Organization."]),
    # C. Answer readiness
    "question_headings": dict(who="both", minutes=60, title="Phrase headings as buyer questions",
        steps=["List the questions buyers ask (from the tracking prompts, the owner's inbox and the FAQ).",
               "Rename section headings on content pages to those questions.",
               "Owner approves the wording."]),
    "answer_blocks": dict(who="both", minutes=90, title="Open each section with a 40-60 word answer",
        steps=["Under each question heading, write a 40-60 word plain answer that stands alone, using only facts "
               "already on the site or confirmed by the owner.",
               "Fix wrong facts the engines repeat first (see 'What the engines say').",
               "Owner approves every answer before it goes live."]),
    "faq_content": dict(who="both", minutes=45, title="Publish an FAQ",
        steps=["Collect 6-10 real questions with the owner's answers; publish them on an FAQ page or section that is live."]),
    # D. Discovery and freshness
    "llms_txt": dict(who="agent", minutes=15, title="Publish /llms.txt",
        steps=["Generate it with `python3 -m zs_aeo_fix llms` from the live sitemap, review, publish at the site root."]),
    "sitemap": dict(who="agent", minutes=15, title="Publish sitemap.xml",
        steps=["List every live, indexable page; leave out cart, account and noindex pages."]),
    "lastmod": dict(who="agent", minutes=30, title="Add lastmod dates to the sitemap",
        steps=["Give each sitemap entry the date its visible content last changed (not the build date)."]),
    "rss": dict(who="agent", minutes=45, title="Add a feed",
        steps=["Publish an RSS or Atom feed of dated news (drops, launches, posts) and link it from every page's head."]),
    "dates": dict(who="agent", minutes=20, title="Date every content page",
        steps=["Add dateModified (and datePublished where known) to each page's WebPage JSON-LD."]),
    "markdown": dict(who="agent", minutes=30, title="Serve a markdown twin",
        steps=["Serve /index.md (or answer Accept: text/markdown) with the page's text."]),
    # E. Entity and meta
    "title": dict(who="agent", minutes=20, title="Fix title lengths", steps=["Rewrite titles to 20-65 characters: what, for whom, brand."]),
    "description": dict(who="agent", minutes=30, title="Fix meta descriptions", steps=["Rewrite descriptions to 70-160 characters from the page's own facts."]),
    "canonical": dict(who="agent", minutes=10, title="Add canonical links", steps=["Add rel=canonical to every page."]),
    "og": dict(who="agent", minutes=10, title="Add Open Graph tags", steps=["Add og:title, og:description, og:image, og:url."]),
    "alt": dict(who="both", minutes=30, title="Write alt text", steps=["Describe each image in plain words; the owner checks product names."]),
    "h1": dict(who="agent", minutes=10, title="One h1 per page", steps=["Keep exactly one h1 per page."]),
    "author": dict(who="agent", minutes=10, title="Add an author signal",
        steps=["Add <meta name=\"author\"> and author: Person on each WebPage."],
        snippet='<meta name="author" content="FOUNDER"/>'),
}

# Pages the audit found that are not live (tools/aeo coverage, PR #12). The owner decides; the agent reruns.
NOT_LIVE = dict(who="owner", minutes=15, title="Decide on pages that are not live",
    steps=["Confirm whether each hidden page is meant to be hidden (a drop, launch or maintenance mode).",
           "Plan the rest of the sprint for the site as it will be, and rerun the audit once the pages are live."])

OFF_SITE = dict(who="both", minutes=120, title="Correct the facts on the sources the engines read",
    steps=["Check each top source below for wrong or missing facts: prices, policies, hours, service area, what the "
           "business makes.",
           "Agent drafts the corrections; owner makes them where a login is needed (Google Business Profile, Etsy, "
           "Instagram bio, directories) or approves the agent doing it.",
           "Add the business to the places the category answers cite, only where it truly fits (no fake reviews, no "
           "undisclosed posts)."])
