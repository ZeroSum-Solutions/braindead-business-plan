"""Local profiles (ZAB-127): Google Business Profile, Bing Places, Apple Business Connect from one facts file.

The kit gives each profile's fields, filled only from the approved facts, lists the facts still missing, and the
steps our agent follows after the client adds ZeroSum as a manager. Name, address and phone must read the same
everywhere, so every profile uses the facts file's exact strings.

Facts used (optional unless marked): name*, description*, url*, phone, email, address {streetAddress,
addressLocality, addressRegion, postalCode, addressCountry}, service_area (list of places, for businesses that
travel to customers), hours {"mon": "09:00-17:00", ...}, category (the main business category as the
platform names it), categories (extra), logo, image, same_as, founded (YYYY).
"""
DAYS = ("mon", "tue", "wed", "thu", "fri", "sat", "sun")

ACCESS = {
    "google": "Client: Business Profile (search the business name on Google, signed in) > ⋮ > Business Profile "
              "settings > People and access > Add > ZeroSum's email, role Manager.",
    "bing": "Agent: Bing Places > import from Google Business Profile once Google is done (keeps them identical).",
    "apple": "Client: Apple Business Connect > Settings > Users > invite ZeroSum's email (confirm the role names on "
             "the first client).",
}


def _limit(text, n):
    return text if len(text) <= n else None


def kit(facts):
    addr = facts.get("address") or {}
    street = bool(addr.get("streetAddress"))
    location = "storefront" if street else ("service area" if facts.get("service_area") else "online only")
    common = {
        "name": facts["name"], "website": facts["url"] + "/", "phone": facts.get("phone") or None,
        "category": facts.get("category") or None, "extra_categories": facts.get("categories") or [],
        "hours": {d: (facts.get("hours") or {}).get(d) for d in DAYS} if facts.get("hours") else None,
        "address": addr if street else None, "service_area": facts.get("service_area") or None,
        "logo": facts.get("logo") or None, "cover_photo": facts.get("image") or None,
        "opening_year": facts.get("founded") or None,
    }
    google = dict(common, description=_limit(facts["description"], 750),
                  social_links=facts.get("same_as") or [])
    bing = dict(common, description=_limit(facts["description"], 1000))
    apple = dict(common, about=_limit(facts["description"], 500))
    missing = []
    if not facts.get("category"):
        missing.append("category: the main category exactly as Google lists it (e.g. 'Pottery store')")
    if location == "online only":
        missing.append("address or service_area: Google lists only businesses that meet customers in person "
                       "(a storefront or a service area). An online-only business skips Google and Apple maps.")
    if not facts.get("hours"):
        missing.append("hours, if customers can visit or call")
    if not facts.get("phone"):
        missing.append("phone (optional, but it must match everywhere if used)")
    if google["description"] is None:
        missing.append("a description of 750 characters or fewer for Google (the facts one is longer)")
    if apple["about"] is None:
        missing.append("a 500-character version of the description for Apple")
    return {"location_type": location, "google": google, "bing": bing, "apple": apple, "missing": missing}


def report(k, name):
    out = [f"# Local profiles kit: {name}", "", f"Location type: **{k['location_type']}**.", "",
           "Every profile uses these exact strings. Name, address and phone must match the site and each other.", ""]
    for key, title in (("google", "Google Business Profile"), ("bing", "Bing Places"), ("apple", "Apple Business Connect")):
        out += [f"## {title}", "", f"Access: {ACCESS[key]}", ""]
        for f, v in k[key].items():
            if v not in (None, [], {}):
                out.append(f"- **{f}:** {v}")
        out.append("")
    out += ["## Upkeep (monthly, agent)", "",
            "- Post one update (a drop, a launch, a how-to) with a photo; the owner approves the text.",
            "- Answer new questions from customers with approved facts; reply to every review, honestly.",
            "- Ask real customers for reviews after a delivery (never fake or paid reviews).",
            "- Recheck that name, address, phone, hours and site match the facts file.", ""]
    out += ["## Missing facts (ask the owner)", ""] + ([f"- {m}" for m in k["missing"]] or ["- none"]) + [""]
    return "\n".join(out)
