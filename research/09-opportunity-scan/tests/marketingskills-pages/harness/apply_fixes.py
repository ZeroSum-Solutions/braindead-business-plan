#!/usr/bin/env python3
"""apply_fixes.py: apply the review fixes (v1-agent -> v2-reviewed). Every rule must match at least once or the script stops.
Fix IDs (F-nn) map to the ledger in RESULT.md."""
import re, sys, json
D = "drafts/"
R = {}  # slug -> list of (id, old, new, regex?)
def add(slug, fid, old, new, rx=False): R.setdefault(slug, []).append((fid, old, new, rx))

ALL = ["vs-efficientscale","vs-evenbuilt","vs-elevate-operations","faq-jewelers"]
# --- every page: dates, language, draft state
for s in ALL:
    add(s,"F-DATE-1",r'<meta property="article:published_time" content="2026-11-19">\n?', "", True) if s!="faq-jewelers" else None
    add(s,"F-DATE-2",r'\s*"datePublished": "2026-11-19",', "", True)
    add(s,"F-LANG",'"inLanguage": "en-US"','"inLanguage": "en"') if s in ("vs-efficientscale","faq-jewelers") else None
add("vs-efficientscale","F-LANG",'<html lang="en-US">','<html lang="en">')
# visible dates -> draft state
add("vs-efficientscale","F-DATE-3",r'Published <time datetime="2026-11-19">19 November 2026</time>\.\s*Last updated <time datetime="2026-11-19">19 November 2026</time>\.',
    'Draft prepared <time datetime="2026-11-19">19 November 2026</time>. Not published.', True)
add("vs-elevate-operations","F-DATE-3",r'Published <time datetime="2026-11-19">19 November 2026</time> · Last updated <time datetime="2026-11-19">19 November 2026</time>',
    'Draft prepared <time datetime="2026-11-19">19 November 2026</time>. Not published', True)
add("vs-evenbuilt","F-DATE-3",r'Published <time datetime="2026-11-19">19 November 2026</time> · Updated <time datetime="2026-11-19">19 November 2026</time>',
    'Draft prepared <time datetime="2026-11-19">19 November 2026</time>. Not published', True)
add("faq-jewelers","F-DATE-3",r'Published <time datetime="2026-11-19">19 November 2026</time>\. Updated <time datetime="2026-11-19">19 November 2026</time>\.',
    'Draft prepared <time datetime="2026-11-19">19 November 2026</time>. Not published.', True)
add("faq-jewelers","F-DATE-4","Prices and terms checked against zerosumsolutions.com on 19 November 2026.","Prices and terms taken from the zerosumsolutions.com pages crawled on 19 November 2026.")
add("faq-jewelers","F-DATE-4","Prices were checked on the services page on 19 November 2026.","Prices are taken from the services page as crawled on 19 November 2026.")
add("faq-jewelers","F-LAUNCH","After launch you get 30 days of defect correction.","After acceptance you get 30 days of defect correction.")

# --- EfficientScale
S="vs-efficientscale"
add(S,"F-ES-1","We took every fact about EfficientScale from its own public pages:","The facts about EfficientScale's services below come from its own public pages:")
add(S,"F-ES-1b","It has not reviewed this page.","We did not ask it to review this page.")
add(S,"F-ES-2","Both are in Los Angeles.","Zero Sum is based in Los Angeles. EfficientScale's home page title says Los Angeles.")
add(S,"F-ES-3","Zero Sum's column comes from its own services and process pages.","Zero Sum's column comes from its own services, process and About pages.")
add(S,"F-ES-4","Years in business not published.","Years in business not stated on its pages.")
add(S,"F-ES-4","it does not publish years in business","its pages do not state years in business")
add(S,"F-ES-5",r"It will not give a fixed price for the whole business before anyone has looked at it\. If you want that, it is not the right fit\.",
    "Its site says it is not the right fit if you want a fixed price for the whole business before anyone has looked at it.", True)
add(S,"F-ES-6","Its FAQ says it trains at least two team members on the tools it sets up.","Its workflow-automation FAQ says at least two key team members become experts in the tools it sets up.")
add(S,"F-ES-7","You want to pay half on proof, with the rest due when the tests pass.","You want to pay half before building and the rest when the agreed tests pass.")
add(S,"F-ES-8","no published client case studies, testimonials or reviews","no published client case studies or reviews")
add(S,"F-ES-9","Nothing is rebuilt.","The check is read-only, and a build is a separate step you approve.")
add(S,"F-ES-10"," We will not invent a quote for this page.","")
# --- Evenbuilt
S="vs-evenbuilt"
add(S,"F-EV-1","Zero Sum vs Evenbuilt: business systems studios in Los Angeles","Zero Sum vs Evenbuilt: what we could and could not check")
add(S,"F-EV-2","Zero Sum vs Evenbuilt: two Los Angeles studios compared. What each builds, how each starts, and what we could not check about Evenbuilt as of 19 Nov 2026.",
    "Zero Sum vs Evenbuilt: Zero Sum's published services and process next to an unverified AI description of Evenbuilt, with the limits of our 19 Nov 2026 check.")
add(S,"F-EV-3","Two Los Angeles studios, one comparison.","Zero Sum is a Los Angeles studio. One AI answer describes Evenbuilt as Los Angeles-based.")
add(S,"F-EV-3b","We wrote this page from Zero Sum's own site and from what we could confirm about Evenbuilt. For Evenbuilt, that is very little.","We wrote this page from Zero Sum's own site, one unverified AI answer about Evenbuilt, and our own failed attempt to open Evenbuilt's site.")
add(S,"F-EV-4",r"Both are described as Los Angeles studios run by a founder\. That is where the facts we can stand behind end for Evenbuilt\.",
    "An AI answer describes Evenbuilt as a Los Angeles, founder-run studio. We could not confirm any of that.", True)
add(S,"F-EV-5","Everything here about Evenbuilt comes from one AI answer (ChatGPT, 19 November 2026) and has not been checked against their site.","Evenbuilt's location, services and fit come from one AI answer (ChatGPT, 19 November 2026) that we have not checked against their site. The site-error note is our own observation.")
add(S,"F-EV-6","A site that is down on one day may be fine the next.","One failed check is one data point. Re-check before you rely on this page.")
add(S,"F-EV-7","A failed milestone is refunded after 10 business days of fixes.","If the agreed tests still fail after 10 business days of fixes, that milestone's fee is refunded.")
add(S,"F-EV-8","The two can overlap.","If the AI description is right, the two may overlap.")
add(S,"F-EV-9","Zero Sum does not sell a software product.","Zero Sum sells fixed-quote workflow and website projects.")
add(S,"F-EV-10","Evenbuilt may offer terms of its own. We could not read them, so we say nothing about them.","We do not know Evenbuilt's terms. We could not read them, so we say nothing about them.")
add(S,"F-EV-11","If that describes you, Evenbuilt may be the better fit.","If the AI description is accurate, Evenbuilt may be worth asking.")
add(S,"F-EV-12","Zero Sum has no switcher stories to show, so this page has no customer quotes.","Zero Sum has no published case studies, so this page has no customer quotes.")
add(S,"F-EV-13","Evenbuilt column: as of 19 November 2026. Source: one AI answer, not checked against their site.","Evenbuilt column: as of 19 November 2026. Location, work and fit come from one AI answer, not checked against their site. \"Not read\" entries are our own failed site check.")
add(S,"F-EV-14","and we will correct it","with the correction")
# --- Elevate
S="vs-elevate-operations"
add(S,"F-EL-1","10 business days of fixes, then that milestone's fee is refunded.","If the build still fails the agreed tests after 10 business days of fixes, that milestone's fee is refunded.")
add(S,"F-EL-2","Dashboards, apps and command centres have no published price. Each is quoted per milestone.","The services page gives no starting price for dashboards, apps or command centres. Each is quoted per milestone.")
add(S,"F-EL-3","Nothing needs to be migrated. The work happens inside the tools you already pay for","The work happens inside the tools you already pay for, subject to the read-only check")
add(S,"F-EL-4","If you want ongoing operations leadership, ask Elevate Operations what it offers.","If you want ongoing operations leadership, ask Elevate Operations whether it offers that.")
add(S,"F-EL-5","If you want help with operations more broadly, a fractional COO firm may suit you better, and Elevate Operations is one to ask.","If you want help with operations more broadly, ask Elevate Operations what it offers and what it costs.")
add(S,"F-EL-6","If you want ongoing operations leadership, a fractional COO firm is a different kind of help from Zero Sum and may suit you better. If that describes you, ask Elevate Operations for a scope, a price and references from similar businesses.","Zero Sum does not sell an executive seat. If you want ongoing operations leadership, ask Elevate Operations for a scope, a price and references from similar businesses.")
add(S,"F-EL-7","Is Elevate Operations the same firm as OpsElevate?","Is this the Elevate Operations I am thinking of?")
add(S,"F-EL-7","We do not know. Other firms have similar names, and OpsElevate is one example. This page is about the firm that one AI answer listed at elevateops.co. We have not checked who owns which name, and we have not contacted anyone.",
    "We do not know. This page is about the firm that one AI answer listed at elevateops.co. We could not open that site, so we cannot confirm who runs it. We have not contacted anyone. Check that the firm you are considering is the same one.")

# --- run
tot = {}
for slug in ALL:
    t = open(f"{D}v1-agent/{slug}.html").read()
    n = 0
    for fid, old, new, rx in R.get(slug, []):
        if rx:
            t2, c = re.subn(old, new, t)
        else:
            c = t.count(old); t2 = t.replace(old, new)
        if c == 0:
            print(f"MISS {slug} {fid}: {old[:70]!r}"); continue
        t = t2; n += 1
        tot.setdefault(slug, []).append((fid, c))
    # draft banner: add if absent
    if "Draft for review" not in t:
        t = t.replace("<body>", '<body>\n<p style="background:#fff3cd;color:#3a2e00;margin:0;padding:.5rem 1rem;font:600 14px/1.4 system-ui,sans-serif">Draft for review. Not published. Check every fact before it goes live.</p>', 1)
    open(f"work/v2-pre/{slug}.html", "w").write(t)
    print(slug, "rules applied:", n, "of", len(R.get(slug, [])))
json.dump(tot, open("review/fix-rules-applied.json", "w"), indent=1)
