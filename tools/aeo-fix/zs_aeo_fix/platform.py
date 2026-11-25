"""What each platform lets us fix, and the audit score counted only on what it allows.

A client on Squarespace cannot serve a markdown twin, so the report must not count those points as a failure
we could fix. `platform_score` gives the score on what the platform allows; the work order lists the rest under
"not possible here" with the option to move to a site we build (the Launch Kit), where every fix is possible.

Check ids come from tools/aeo/zs_aeo/audit.py. Keep this in step with adapters/hosted.py `not_possible`.
"""

PLATFORMS = ("static", "shopify", "wix", "squarespace")

LIMITS = {
    "static": {},
    "shopify": {"markdown": "Shopify cannot serve markdown twins without an app (our Shopify app, later)."},
    "wix": {"markdown": "Wix cannot serve extra files such as markdown twins."},
    "squarespace": {"markdown": "Squarespace cannot serve extra files such as markdown twins.",
                    "robots": "Squarespace writes robots.txt itself and does not allow edits."},
}

MOVE_OFFER = ("Every fix above that the platform blocks is possible on a site we build and host (Launch Kit, "
              "sell/offer-brief.md). Offer it when the client wants every point, or when the platform's limits keep "
              "costing them; it is an upsell, never a condition of the sprint.")


def limits(platform):
    if platform not in LIMITS:
        raise ValueError(f"platform must be one of {', '.join(PLATFORMS)}")
    return LIMITS[platform]


def platform_score(audit, platform):
    """(earned, possible, pct) counting only the checks the platform allows."""
    blocked = limits(platform)
    possible = earned = 0.0
    for c in audit.get("checks", []):
        if c["id"] in blocked:
            continue
        possible += c["points"]
        earned += c["earned"]
    pct = round(100 * earned / possible) if possible else 0
    return round(earned, 1), round(possible, 1), pct
