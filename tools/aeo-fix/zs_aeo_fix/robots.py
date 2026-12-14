"""robots.txt for pages that are not the client's: competitor pages (gaps) and cited sources (sources).

The same rules tools/aeo's audit follows for its own crawl (RFC 9309): a 4xx robots.txt means no restrictions,
a 5xx or unreachable one means everything is disallowed. One robots.txt read per host per run.
"""
from urllib.parse import urlsplit

from zs_aeo.audit import parse_robots, robots_allows

AGENT = "zs-aeo"
REFUSED = "robots.txt does not allow it"


def allowed(fetch, url, cache):
    u = urlsplit(url)
    key = (u.scheme, u.netloc)
    if key not in cache:
        try:
            r = fetch.get(f"{u.scheme}://{u.netloc}/robots.txt")
        except Exception:   # unreachable: fail closed
            cache[key] = None
        else:
            cache[key] = parse_robots(r.body) if r.status == 200 else ({} if 400 <= r.status < 500 else None)
    groups = cache[key]
    if groups is None:
        return False
    return robots_allows(groups, AGENT, (u.path or "/") + ("?" + u.query if u.query else ""))
