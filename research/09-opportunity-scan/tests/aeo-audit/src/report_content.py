#!/usr/bin/env python3
"""Content of the three one-page "Find the leaks" reports.

Every fix lists evidence. Evidence kinds (build_report.py checks each one against stored data and stops on a mismatch):
  ans   : a verbatim quote from a stored engine answer (data/raw-<site>.json)
  site  : a verbatim quote from the site's own crawled text (data/crawl/<site>/*.md)
  chk   : a value computed from the site check (data/site-<site>.json); f(d) returns the text shown
  cnt   : how many of the 12 answers of one engine match a regex (computed, not typed)
Effort hours are the author's guesses for a person who can edit the site.
"""


def pages(d):
    return d["pages"]


def n_pages(d):
    return len(d["pages"])


def count(d, key, pred=lambda v: v):
    return sum(1 for p in d["pages"].values() if pred(p[key]))


def total(d, key):
    return sum(p[key] for p in d["pages"].values())


def path_page(d, tail):
    for u, p in d["pages"].items():
        if u.rstrip("/").endswith(tail.rstrip("/")):
            return p
    return None


def title_of(d, tail):
    p = path_page(d, tail)
    return p["title"] if p else "(page not crawled)"


SITES = {}

# ----------------------------------------------------------------------------------------------------------
SITES["zerosum"] = {
    "name": "Zero Sum Solutions",
    "domain": "zerosumsolutions.com",
    "place": "Los Angeles",
    "note": "Our own site. Used as the control: we know the truth, so every wrong answer is a measured leak.",
    "headline": "No buyer question names Zero Sum. Asked by name, ChatGPT mixes it up with two other companies "
                "and once calls the site inaccessible. Claude does not know it at all.",
    "fixes": [
        {
            "title": "Tell the engines which Zero Sum you are",
            "leak": "ChatGPT ties the name to an auto-marketing company and a different Los Angeles corporation.",
            "do": "Add Organization and Person markup (legal name, founder, sameAs links). Add one plain line on About with the legal entity. "
                  "Devin to confirm which entity owns the studio: a state record shows him at Zero-sum Inc.",
            "hours": 1.0,
            "ev": [
                {"k": "ans", "engine": "chatgpt", "id": 1, "quote": "There is a similarly named ZeroSum, an automotive marketing technology company"},
                {"k": "ans", "engine": "chatgpt", "id": 3, "quote": "does not establish that Zero-sum Inc. and “Zero Sum Solutions” are the same business"},
                {"k": "chk", "label": "Pages with sameAs links in the markup",
                 "f": lambda d: f"{count(d, 'has_sameas')} of {n_pages(d)}"},
            ],
        },
        {
            "title": "Make the price answer easy to quote",
            "leak": "One engine listed our prices once, then called the site inaccessible and unpriced.",
            "do": "Add a FAQ on /services (\"How much does a workflow automation project cost?\", 40 to 60 words) with FAQPage markup. "
                  "Add /llms.txt that points to the price page. The block is not on our side.",
            "hours": 2.0,
            "ev": [
                {"k": "ans", "engine": "chatgpt", "id": 4, "quote": "was inaccessible during my check, and searches found no published rate"},
                {"k": "ans", "engine": "chatgpt", "id": 2, "quote": "Published starting price"},
                {"k": "chk", "label": "Bot user agents that got HTTP 200 / pages with FAQPage markup / /llms.txt status",
                 "f": lambda d: f"{sum(1 for b in d['bots'].values() if b.get('http_status') == 200)} of {len(d['bots'])} / "
                                f"{count(d, 'has_faqpage')} of {n_pages(d)} / {d['files']['/llms.txt']['status']}"},
            ],
        },
        {
            "title": "Be on the places the engines send people",
            "leak": "Claude sends buyers to Clutch, Upwork and Yelp. The site links to none of them.",
            "do": "Open a Google Business Profile, a LinkedIn page and a Clutch profile. Link all three in the footer and in sameAs. "
                  "Google may need a postcard or video check: a person does that step.",
            "hours": 3.0,
            "ev": [
                {"k": "ans", "engine": "claude", "id": 9, "quote": "Searching Google Maps for \"website audit Los Angeles\" or browsing"},
                {"k": "cnt", "engine": "claude", "items": [("Clutch", r"Clutch"), ("Upwork", r"Upwork"), ("Yelp", r"Yelp")]},
                {"k": "chk", "label": "Pages with an outside profile link",
                 "f": lambda d: f"{count(d, 'social_links', lambda v: len(v) > 0)} of {n_pages(d)}"},
            ],
        },
        {
            "title": "Put the city and the job in every page title",
            "leak": "Only the home title says Los Angeles. Peers that ChatGPT picks have the city in the page URL.",
            "do": "Retitle each page as job + city (\"Workflow automation for small businesses in Los Angeles | Zero Sum\"). "
                  "Add the city to the four /for/ titles. Add one /los-angeles page with offer, prices and booking link.",
            "hours": 3.0,
            "ev": [
                {"k": "ans", "engine": "chatgpt", "id": 15, "quote": "https://breakwaterdigital.co/services/ai-consultant-los-angeles"},
                {"k": "ans", "engine": "chatgpt", "id": 15, "quote": "https://kelenai.com/locations/los-angeles/"},
                {"k": "chk", "label": "Titles",
                 "f": lambda d: " | ".join(title_of(d, t) for t in ("/services", "/process", "/about"))},
            ],
        },
        {
            "title": "Print the address and a contact line on every page",
            "leak": "The address sits only in the privacy and terms pages. No page shows a phone number.",
            "do": "Add one footer line to every page: studio name, city or address, email, and a phone if Devin wants one. "
                  "Match it letter for letter to the Google profile and the state record.",
            "hours": 0.5,
            "ev": [
                {"k": "ans", "engine": "chatgpt", "id": 3, "quote": "I could verify a related corporate record, but not a reliable founder biography"},
                {"k": "chk", "label": "Pages with a phone number / pages with a street address",
                 "f": lambda d: f"{count(d, 'phone_on_page')} of {n_pages(d)} / {count(d, 'street_address_on_page')} of {n_pages(d)}"},
            ],
        },
    ],
}

# ----------------------------------------------------------------------------------------------------------
SITES["whiskey"] = {
    "name": "Whiskey Crumbs",
    "domain": "whiskeycrumbs.com",
    "place": "Leander, Texas",
    "note": "Public site of a home bakery. Read-only: a polite crawl of 8 pages. Nothing sent to the business.",
    "headline": "ChatGPT knows the bakery, but from Zola and The Knot, and it repeats their numbers instead of the site's. "
                "No buyer question names it. Claude, asked without web search, does not know it.",
    "fixes": [
        {
            "title": "Make price and payment rules match everywhere",
            "leak": "ChatGPT quotes Zola: from $5 per person (a unit the site does not use) and a retainer. The site says paid in full.",
            "do": "Put the pricing-page numbers on Zola and The Knot. Add three plain lines at the top of the pricing page: "
                  "price per dozen, payment rule, lead time. Use the same wording everywhere.",
            "hours": 1.5,
            "ev": [
                {"k": "ans", "engine": "chatgpt", "id": 2, "quote": "lists a starting price of $5 per person"},
                {"k": "ans", "engine": "chatgpt", "id": 2, "quote": "A retainer/payment is required to secure your date"},
                {"k": "site", "quote": "payment is due in full at the time of booking"},
                {"k": "chk", "label": "Prices on the pricing page",
                 "f": lambda d: ", ".join(path_page(d, "/custom-sugar-cookies/pricing")["prices_on_page"])},
            ],
        },
        {
            "title": "Say the product and the town in every page title",
            "leak": "Titles read \"Whiskey Crumbs - Pricing\". No page has a search description. Home loads at two URLs.",
            "do": "Retitle: \"Custom sugar cookies in Leander, TX | Whiskey Crumbs\", same pattern per page. Open each page with the product and the town. "
                  "Set a search description if the site tool allows it (guess). Drop the duplicate /home page.",
            "hours": 0.5,
            "ev": [
                {"k": "ans", "engine": "chatgpt", "id": 7, "quote": "Budget about $60–$75 per dozen"},
                {"k": "chk", "label": "Titles",
                 "f": lambda d: " | ".join(title_of(d, t) for t in ("/gallery", "/pricing", "/ordering"))},
                {"k": "chk", "label": "Pages with a search description / duplicate home URL",
                 "f": lambda d: f"{count(d, 'meta_description_len', lambda v: v > 0)} of {n_pages(d)} / "
                                f"{'yes' if path_page(d, '/home') else 'no'}"},
            ],
        },
        {
            "title": "Answer the shipping and classes questions in plain text",
            "leak": "ChatGPT could not confirm shipping or classes. The site covers both, but thinly.",
            "do": "On each class page, add format, level, price, next dates and how to book, as text. On the ordering page, add one line: "
                  "no shipping (Texas cottage rules), pickup in Leander, local delivery for a fee. List classes on Eventbrite too.",
            "hours": 1.0,
            "ev": [
                {"k": "ans", "engine": "chatgpt", "id": 3, "quote": "I couldn’t find a public class listing or confirmation that they teach classes"},
                {"k": "ans", "engine": "chatgpt", "id": 3, "quote": "I couldn’t confirm mail shipping"},
                {"k": "chk", "label": "Words on the online / in-person / other class pages",
                 "f": lambda d: " / ".join(str(path_page(d, t)["words"]) for t in
                                           ("/online-classes", "/in-person-classes", "/other-classes"))},
            ],
        },
        {
            "title": "Add alt text to every image",
            "leak": "For hand-painted cookies, ChatGPT named a rival whose page says \"watercolor\" in text. This gallery has no alt text, so it says nothing an engine can quote.",
            "do": "Describe each photo in one line: product, occasion, colours, town. Start with the 41 gallery images. "
                  "The site tool should allow alt text per image (guess).",
            "hours": 1.5,
            "ev": [
                {"k": "ans", "engine": "chatgpt", "id": 5, "quote": "explicitly offers watercolor designs and gold/silver metallic details in its detailed custom-cookie tier"},
                {"k": "chk", "label": "Images with no alt attribute (all crawled pages) / gallery page",
                 "f": lambda d: f"{total(d, 'images_without_alt')} of {total(d, 'images')} / "
                                f"{path_page(d, '/gallery')['images_without_alt']} of {path_page(d, '/gallery')['images']}"},
            ],
        },
        {
            "title": "Link the site to the places buyers check",
            "leak": "No page links to Instagram, Facebook, Zola or The Knot. Claude sends buyers to the first two.",
            "do": "Add footer links to Instagram and Facebook (if they exist), Zola, The Knot and the Your Baking Bestie feature. "
                  "Open a Google Business Profile with the home address hidden. A person does the verification.",
            "hours": 1.5,
            "ev": [
                {"k": "ans", "engine": "chatgpt", "id": 4, "quote": "Your Baking Bestie"},
                {"k": "cnt", "engine": "claude", "items": [("Instagram", r"Instagram"), ("Facebook", r"Facebook"), ("Etsy", r"Etsy")]},
                {"k": "chk", "label": "Pages with an outside profile link",
                 "f": lambda d: f"{count(d, 'social_links', lambda v: len(v) > 0)} of {n_pages(d)}"},
            ],
        },
    ],
}

# ----------------------------------------------------------------------------------------------------------
SITES["evensen"] = {
    "name": "Evensen Design",
    "domain": "evensendesign.com",
    "place": "Austin, Texas",
    "note": "Public site of an interior design studio. Read-only: a polite crawl that honours the robots.txt delay. Nothing sent.",
    "headline": "ChatGPT knows the studio well, through AD PRO and Houzz. No buyer question names it, "
                "and Claude, asked without web search, does not know it.",
    "fixes": [
        {
            "title": "Publish how a project starts and what it costs",
            "leak": "The site shows no price. ChatGPT quotes a Houzz range and a generic city rate.",
            "do": "Add a \"Starting a project\" block to /services: first call, fee structure, a typical range or starting figure, timeline. "
                  "The studio sets the numbers. Use the same wording on Houzz and AD PRO.",
            "hours": 1.5,
            "ev": [
                {"k": "ans", "engine": "chatgpt", "id": 4, "quote": "typical project cost of $200,000–$10 million"},
                {"k": "ans", "engine": "chatgpt", "id": 7, "quote": "published full-service design fees start around $2,000 per room"},
                {"k": "chk", "label": "Pages that show a price",
                 "f": lambda d: f"{count(d, 'prices_on_page', lambda v: len(v) > 0)} of {n_pages(d)}"},
            ],
        },
        {
            "title": "Fix titles, headings and the misspelled URL",
            "leak": "The home title repeats the name. No search descriptions. Services and Contact share one H1. Project URLs say /porfolio/.",
            "do": "Retitle: \"Interior designer in Austin, TX | Evensen Design\", same pattern per page. Write a 140-character description for each. "
                  "Give each page its own H1. Redirect /porfolio/ to /portfolio/.",
            "hours": 1.5,
            "ev": [
                {"k": "ans", "engine": "claude", "id": 1, "quote": "I don't have reliable information about a business called Evensen Design in Austin, Texas"},
                {"k": "chk", "label": "Home title / pages with a search description",
                 "f": lambda d: f"{title_of(d, 'evensendesign.com')} / {count(d, 'meta_description_len', lambda v: v > 0)} of {n_pages(d)}"},
                {"k": "chk", "label": "Services H1 / Contact H1 / project URLs with the typo",
                 "f": lambda d: f"{'; '.join(path_page(d, '/services')['h1'][:1])} / {'; '.join(path_page(d, '/contact')['h1'][:1])} / "
                                f"{sum('/porfolio/' in u for u in d['sitemap_urls'])}"},
            ],
        },
        {
            "title": "Add studio and founder markup",
            "leak": "No page has structured data. ChatGPT builds its picture from AD PRO and Houzz, which list name, address and phone.",
            "do": "Add ProfessionalService and Person markup (address, phone, founder Erica Volkmer, sameAs to Houzz, AD PRO, Instagram, Google Maps). "
                  "An SEO plugin can do this in one sitting.",
            "hours": 1.0,
            "ev": [
                {"k": "ans", "engine": "chatgpt", "id": 4, "quote": "lists the same founder, website, address and phone number"},
                {"k": "chk", "label": "Pages with any structured data",
                 "f": lambda d: f"{count(d, 'ld_types', lambda v: len(v) > 0)} of {n_pages(d)}"},
            ],
        },
        {
            "title": "Give hospitality and commercial work its own page",
            "leak": "Buyers ask who designs hotels and restaurants. ChatGPT names firms with a hospitality page. The site has none.",
            "do": "Add /hospitality/ and /vacation-homes/: three named projects each, with city, scope and alt text, under a first line such as "
                  "\"Boutique hotel and restaurant interiors in Austin\". Link both from home.",
            "hours": 4.0,
            "ev": [
                {"k": "ans", "engine": "chatgpt", "id": 6, "quote": "https://joelmozersky.com/hospitality/"},
                {"k": "ans", "engine": "chatgpt", "id": 12, "quote": "belong on a strong Texas hospitality-design shortlist"},
                {"k": "chk", "label": "Site URLs with hospitality or vacation in the path (of the URLs in the sitemap)",
                 "f": lambda d: f"{sum(('hospitality' in u or 'vacation' in u) for u in d['sitemap_urls'])} of {len(d['sitemap_urls'])}"},
            ],
        },
        {
            "title": "Describe the portfolio images",
            "leak": "Every image has empty alt text. The furniture page has 50 words.",
            "do": "Write one line of alt text per project image: room, materials, city. Add 150 words on furniture and styling to /details/. "
                  "The furniture and styling question went to other studios.",
            "hours": 2.0,
            "ev": [
                {"k": "ans", "engine": "chatgpt", "id": 11, "quote": "LSD Studio is the closest match to your brief"},
                {"k": "chk", "label": "Images with empty alt / words on /details/",
                 "f": lambda d: f"{total(d, 'images_empty_alt')} of {total(d, 'images')} / {path_page(d, '/details')['words']}"},
            ],
        },
    ],
}
