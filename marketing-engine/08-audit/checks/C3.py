"""C3 (CMD): the 66-row calendar. Recomputed here from the JSON rows: every date once, Day 1 / soft launch / public rows, ZAB milestone links,
owner, status, pillar, weekly hours per person, scripted rows match the eight scripts, and the HTML holds every date and milestone."""
import math
import re
from collections import Counter, defaultdict
from datetime import date, timedelta
from html.parser import HTMLParser
from urllib.parse import urlparse

from verify import checklib

CAP = {"devin": 40, "alex": 15, "meagan": 15}
KEY = re.compile(r"ZAB-[1-9]\d*")


def plane_base():
    try:
        from plan import build
        return build.PLANE
    except Exception:
        return None


def ticket_link_ok(url, key, pattern):
    """The link opens exactly this ticket: https, the last path segment is the key (so ZAB-1 never matches ZAB-10), and,
    when the planner's Plane pattern is known, the URL is that pattern for this key."""
    u = str(url or "")
    try:
        pu = urlparse(u)
    except ValueError:
        return False
    segs = [x for x in pu.path.split("/") if x]
    if pu.scheme != "https" or not pu.hostname or not segs or segs[-1] != key or pu.query or pu.fragment:
        return False
    return pattern is None or u == pattern.format(key=key)


class Rows(HTMLParser):
    """The rendered table rows of calendar.html: per <tr> in a <tbody>, each cell's visible text and links (comments, scripts and styles are not rendered)."""

    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.rows, self.tr, self.td, self.a, self.body, self.skip = [], None, None, None, 0, 0

    def handle_starttag(self, tag, attrs):
        if tag in ("script", "style", "template"):
            self.skip += 1
        elif tag == "tbody":
            self.body += 1
        elif tag == "tr" and self.body:
            self.tr = []
        elif tag in ("td", "th") and self.tr is not None:
            self.td = {"text": "", "links": []}
        elif tag == "a" and self.td is not None:
            self.a = [dict(attrs).get("href", ""), ""]

    def handle_endtag(self, tag):
        if tag in ("script", "style", "template"):
            self.skip = max(0, self.skip - 1)
        elif tag == "tbody":
            self.body = max(0, self.body - 1)
        elif tag == "a" and self.a is not None and self.td is not None:
            self.td["links"].append((self.a[0], self.a[1].strip()))
            self.a = None
        elif tag in ("td", "th") and self.td is not None and self.tr is not None:
            self.td["text"] = re.sub(r"\s+", " ", self.td["text"]).strip()
            self.tr.append(self.td)
            self.td = None
        elif tag == "tr" and self.tr is not None:
            self.rows.append(self.tr)
            self.tr = None

    def handle_data(self, data):
        if self.skip:
            return
        if self.td is not None:
            self.td["text"] += " " + data
        if self.a is not None:
            self.a[1] += data


def run(ctx):
    parts = []
    cal = ctx.json("07-outputs/acceptance-01/calendar.json", {}) or {}
    rows = cal.get("rows", [])
    d0 = date(2026, 11, 23)
    want = [(d0 + timedelta(days=i)).isoformat() for i in range(66)]
    parts.append(("exactly 66 rows, one per date from 2026-11-23 to 2027-01-27, no gaps or repeats", [r.get("date") for r in rows] == want and want[-1] == "2027-01-27", f"{len(rows)} rows; first {rows[0].get('date') if rows else None}, last {rows[-1].get('date') if rows else None}"))
    parts.append(("the rows are numbered Day 1 to Day 66 in order", [r.get("day") for r in rows] == list(range(1, 67)), f"days {[r.get('day') for r in rows][:3]}...{[r.get('day') for r in rows][-2:]}"))
    pat = plane_base()
    miss = [r.get("date") for r in rows if not (r.get("pillar") and KEY.fullmatch(str(r.get("milestone", ""))) and ticket_link_ok(r.get("milestone_url"), r.get("milestone"), pat)
                                                 and r.get("owner") and r.get("status"))]
    parts.append(("every row has a pillar, a ZAB milestone with a link that opens exactly that ticket, an owner and a status", bool(rows) and not miss, f"incomplete {miss[:4]}; Plane pattern {'known' if pat else 'unknown'}"))
    by = {r.get("date"): r for r in rows}
    d1, soft, pub = by.get("2026-11-23", {}), by.get("2027-01-14", {}), by.get("2027-01-27", {})
    parts.append(("Day 1 is Monday 2026-11-23, soft launch 2027-01-14 is Day 53, public launch 2027-01-27 is Day 66", d1.get("day") == 1 and soft.get("day") == 53 and pub.get("day") == 66 and d1.get("weekday") == "Monday"
                  and soft.get("weekday") == "Thursday" and pub.get("weekday") == "Wednesday" and cal.get("soft_launch") == "2027-01-14" and cal.get("go_live") == "2027-01-27", f"{d1.get('label')}; {soft.get('label')}; {pub.get('label')}"))
    wk = defaultdict(lambda: Counter())
    badh = []
    for r in rows:
        try:
            d = date.fromisoformat(str(r.get("date")))
        except ValueError:
            badh.append(f"{r.get('date')}: not a date")
            continue
        monday = d - timedelta(days=d.weekday())
        hrs = r.get("hours")
        if not isinstance(hrs, dict) or not hrs:
            badh.append(f"{r.get('date')}: no hours")
            continue
        for who, h in hrs.items():
            if isinstance(h, bool) or not isinstance(h, (int, float)) or not math.isfinite(h) or h < 0:
                badh.append(f"{r.get('date')}: {who} {h!r}")
                continue
            wk[monday.isoformat()][str(who).strip().lower()] += h
    over = [f"{w} {who} {h}" for w, c in wk.items() for who, h in c.items() if h > CAP.get(who, 0)]
    parts.append(("hours per person per week stay within 40 (Devin), 15 (Alex) and 15 (Meagan), recomputed from the rows (every row has finite hours of 0 or more)",
                  not over and not badh and bool(wk), f"{len(wk)} weeks; over {over[:3]}; bad hours {badh[:3]}"))
    scripts = {d.get("day"): d for d in (ctx.json("07-outputs/acceptance-01/week/scripts.json", {}) or {}).get("days", [])}
    by_day = {r.get("day"): r for r in rows}
    # the eight scripted days are Days 1 to 8 whatever their status now (scripted, filmed, posted); any row naming a script must match it
    mism = [n for n in range(1, 9) if n not in scripts or not by_day.get(n) or scripts[n].get("script_id") != by_day[n].get("script_id") or scripts[n].get("pillar") != by_day[n].get("pillar")]
    stray = [r.get("day") for r in rows if r.get("script_id") and (r.get("day") not in scripts or scripts[r.get("day")].get("script_id") != r.get("script_id"))]
    parts.append(("Days 1 to 8 carry the same script ID and pillar as week/scripts.json, and no other row names a script that is not there", len(scripts) >= 8 and not mism and not stray,
                  f"{len(scripts)} scripts; mismatched {mism}; stray {stray[:3]}"))
    mc = Counter(str(r.get("owner")) for r in rows)
    mg = [r.get("date") for r in rows if "meagan" in [str(x).strip().lower() for x in (r.get("on_camera") or [])] and r.get("day") not in (1, 66)]
    parts.append(("Meagan is on camera only on Day 1 and Day 66 (rule from the brief)", not mg, f"owners {dict(mc)}; other on-camera days {mg[:3]}"))
    h = ctx.text("07-outputs/acceptance-01/calendar.html")
    rp = Rows()
    try:
        rp.feed(h)
        rp.close()
    except Exception:
        rp.rows = []
    # rendered rows only (HTML comments and scripts are not rows): each JSON row must appear as a table row with its date,
    # pillar, a link to its own milestone, owner and status
    html_by = {}
    for tr in rp.rows:
        m = next((re.search(r"\b(\d{4}-\d{2}-\d{2})\b", c["text"]) for c in tr if re.search(r"\b\d{4}-\d{2}-\d{2}\b", c["text"])), None)
        if m:
            html_by.setdefault(m.group(1), tr)
    hbad = []
    for r in rows:
        tr = html_by.get(r.get("date"))
        if tr is None:
            hbad.append(f"{r.get('date')}: no rendered row")
            continue
        cells = [c["text"].lower() for c in tr]
        links = [lk for c in tr for lk in c["links"]]
        if not any(c == str(r.get("pillar", "")).lower() for c in cells):
            hbad.append(f"{r.get('date')}: pillar")
        if not any(href == r.get("milestone_url") and txt == r.get("milestone") for href, txt in links):
            hbad.append(f"{r.get('date')}: milestone link")
        if not any(c == str(r.get("owner", "")).lower() for c in cells):
            hbad.append(f"{r.get('date')}: owner")
        if not any(c == str(r.get("status", "")).lower() for c in cells):
            hbad.append(f"{r.get('date')}: status")
    external = re.search(r"<(?:script|link|img|iframe|source|video|audio)\b[^>]+(?:src|href)\s*=\s*[\"']?(?:https?:)?//", h, re.I)
    parts.append(("calendar.html renders all 66 rows as table rows with the date, pillar, milestone ticket link, owner and status, and loads no script, style or image from outside",
                  len(rows) == 66 and len(html_by) >= 66 and not hbad and not external, f"{len(rp.rows)} rendered rows, {len(html_by)} with a date; problems {hbad[:3]}; external {bool(external)}"))
    # `engine plan check` also demands every full week be exactly 40/15/15 and adds pillar-mix rules the rubric does not ask for; it is
    # run for the record but this row is scored on the rubric's own limits recomputed above
    pc = ctx.engine("plan", "check")
    parts.append(("engine plan check runs (exit and output recorded; scoring uses this check's own recompute of the rubric limits)", not pc.timed_out and pc.rc in (0, 1) and "calendar check:" in pc.out,
                  f"exit {pc.rc}; {([ln for ln in pc.out.strip().splitlines() if ln.strip()][-1:] or [''])[0][:150]}"))
    parts.append(checklib.tests_part(ctx, "engine test --only plan", "plan", min_tests=10))
    return ctx.all_of(parts)
