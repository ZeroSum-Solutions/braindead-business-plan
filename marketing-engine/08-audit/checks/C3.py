"""C3 (CMD): the 66-row calendar. Recomputed here from the JSON rows: every date once, Day 1 / soft launch / public rows, ZAB milestone links,
owner, status, pillar, weekly hours per person, script batch references, and visible HTML dates, milestones and hours."""
import re
import sys
import tempfile
from collections import Counter, defaultdict
from datetime import date, timedelta
from decimal import Decimal
from urllib.parse import urlparse

CAP = {"devin": 40, "alex": 15, "meagan": 15}
KEY = re.compile(r"ZAB-[1-9]\d*")
NUMBER = r"(?:\d+(?:\.\d*)?|\.\d+)(?:[eE][+-]?\d+)?"


def normalized_hours(hours):
    if not isinstance(hours, dict) or not hours:
        raise ValueError("no hours")
    totals = Counter()
    for person, value in hours.items():
        if isinstance(value, bool) or not isinstance(value, (int, float)):
            raise ValueError("non-numeric hours")
        amount = Decimal(str(value))
        if not amount.is_finite() or amount < 0:
            raise ValueError("non-finite or negative hours")
        totals[str(person).strip().lower()] += amount
    return totals


def rendered_hours_errors(rows, weeks, html_by, html_weeks):
    bad, displayed = [], defaultdict(Counter)
    for row in rows:
        dt = row.get("date")
        cells = [c["text"] for c in html_by.get(dt, [])
                 if re.fullmatch(r"hours\s+d\s*/\s*a\s*/\s*m", c.get("header", ""), re.I)]
        match = re.fullmatch(rf"({NUMBER})\s*/\s*({NUMBER})\s*/\s*({NUMBER})", cells[0]) if len(cells) == 1 else None
        values = tuple(map(Decimal, match.groups())) if match else ()
        try:
            expected = normalized_hours(row.get("hours"))
        except ValueError:
            expected = {}
        if not values or not all(h.is_finite() for h in values) or values != tuple(expected.get(p) for p in CAP):
            bad.append(f"{dt}: displayed daily hours differ from JSON or are missing")
            continue
        day = date.fromisoformat(dt)
        monday = (day - timedelta(days=day.weekday())).isoformat()
        for person, hours in zip(CAP, values):
            displayed[monday][person] += hours
    if Counter(w.get("week") for w in html_weeks) != Counter(weeks.keys()):
        bad.append("displayed weeks are missing, duplicated or unexpected")
    for week in html_weeks:
        monday, totals = week.get("week", ""), {}
        if monday not in weeks or not re.match(rf"Week of {re.escape(monday[5:])}\b", week.get("label", ""), re.I):
            bad.append(f"{monday}: missing or incorrect visible week label")
            continue
        for text in week.get("hours", []):
            match = re.fullmatch(rf"(Devin|Alex|Meagan)\s+({NUMBER})\s*/\s*({NUMBER})\s*h", text, re.I)
            if not match:
                bad.append(f"{monday}: missing or invalid displayed weekly hours")
                continue
            person, hours, cap = match[1].lower(), Decimal(match[2]), Decimal(match[3])
            if (person in totals or not hours.is_finite() or cap != CAP[person] or hours > cap
                    or hours != displayed[monday][person] or hours != weeks[monday][person]):
                bad.append(f"{monday}: {person} displayed weekly hours or limit differ")
            totals[person] = hours
        if set(totals) != set(CAP):
            bad.append(f"{monday}: weekly hours must name all three people once")
    return bad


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


def rendered_rows(html):
    """Measure the loaded DOM with scripts enabled, requests blocked and the browser profile in scratch."""
    from _lib import envsafe
    from playwright.sync_api import sync_playwright
    attempts = []
    with tempfile.TemporaryDirectory(prefix="verify-c3-") as tmp, sync_playwright() as pw:
        env = envsafe.tool_env()
        env.update({k: tmp for k in ("TMPDIR", "XDG_CACHE_HOME", "XDG_CONFIG_HOME")})
        with pw.chromium.launch_persistent_context(tmp, headless=True, offline=True, java_script_enabled=True,
                service_workers="block", accept_downloads=False, downloads_path=tmp, env=env,
                args=["--disable-background-networking"], viewport={"width": 1440, "height": 1000}) as browser:
            def block(route):
                attempts.append(True)
                route.abort()
            def block_socket(socket):
                attempts.append(True)
                socket.close()
            browser.route("**/*", block)
            browser.route_web_socket("**/*", block_socket)
            page = browser.pages[0]
            page.set_content(html, wait_until="load", timeout=15000)
            rows = page.evaluate(r"""() => {
                const paint = document.createElement('canvas').getContext('2d', {willReadFrequently:true});
                // Noninteractive overlays still cover text and must participate in hit testing.
                document.querySelectorAll('*').forEach(e => e.style.setProperty('pointer-events', 'auto', 'important'));
                const visible = el => {
                    const style = getComputedStyle(el);
                    if (el.closest('script,style,template,noscript') || style.visibility !== 'visible')
                        return false;
                    paint.clearRect(0, 0, 1, 1);
                    paint.fillStyle = style.webkitTextFillColor || style.color;
                    paint.fillRect(0, 0, 1, 1);
                    if (!paint.getImageData(0, 0, 1, 1).data[3]) return false;
                    for (let e = el; e; e = e.parentElement) {
                        const s = getComputedStyle(e);
                        if (s.display === 'none' || s.contentVisibility === 'hidden' || +s.opacity === 0) return false;
                        if ([...s.filter.matchAll(/opacity\(([^)]*)\)/g)].some(m => parseFloat(m[1]) === 0)) return false;
                    }
                    return true;
                };
                const text = el => {
                    const walker = document.createTreeWalker(el, NodeFilter.SHOW_TEXT), words = [];
                    let n;
                    while ((n = walker.nextNode())) {
                        const parent = n.parentElement;
                        if (!n.textContent.trim() || !visible(parent)) continue;
                        parent.scrollIntoView({block:'center', inline:'center', behavior:'instant'});
                        const range = document.createRange();
                        let shown = '';
                        // Only the foremost hit proves the character is not covered or clipped.
                        for (let i = 0; i < n.length; i++) {
                            range.setStart(n, i); range.setEnd(n, i + 1);
                            const painted = [...range.getClientRects()].some(r => r.width > 0 && r.height > 0 &&
                                document.elementFromPoint(r.x + r.width / 2, r.y + r.height / 2) === parent);
                            shown += painted ? n.textContent[i] : ' ';
                        }
                        words.push(shown);
                    }
                    return words.join(' ').replace(/\s+/g, ' ').trim();
                };
                const headers = new Map([...document.querySelectorAll('table')].map(t =>
                    [t, t.tHead?.rows[0] ? [...t.tHead.rows[0].cells].map(text) : []]));
                return {
                    external: [...document.querySelectorAll('script,link,img,iframe,source,video,audio')].some(e =>
                        ['src', 'href'].some(a => /^(?:https?:)?\/\//i.test((e.getAttribute(a) || '').trim()))),
                    rows: [...document.querySelectorAll('tbody tr')].map(tr => [...tr.cells].map(td => ({
                        text: text(td), header: headers.get(tr.closest('table'))[td.cellIndex] || '',
                        links: [...td.querySelectorAll('a[href]')].map(a => [a.getAttribute('href'), text(a)])
                    }))),
                    weeks: [...document.querySelectorAll('section[data-week]')].map(w => ({
                        week: w.getAttribute('data-week'), label: w.querySelector('h3') ? text(w.querySelector('h3')) : '',
                        hours: [...w.querySelectorAll('.hours .hr')].map(text)
                    }))
                };
            }""")
    return rows, bool(attempts) or rows["external"]


def run(ctx):
    parts = []
    calendar = ctx.O / "calendar.json"
    cal = ctx.json(calendar, {}) or {}
    rows = cal.get("rows", [])
    d0 = date(2026, 11, 23)
    want = [(d0 + timedelta(days=i)).isoformat() for i in range(66)]
    parts.append(("exactly 66 rows, one per date from 2026-11-23 to 2027-01-27, no gaps or repeats", [r.get("date") for r in rows] == want and want[-1] == "2027-01-27", f"{len(rows)} rows; first {rows[0].get('date') if rows else None}, last {rows[-1].get('date') if rows else None}"))
    parts.append(("the rows are numbered Day 1 to Day 66 in order", [r.get("day") for r in rows] == list(range(1, 67)), f"days {[r.get('day') for r in rows][:3]}...{[r.get('day') for r in rows][-2:]}"))
    pat = plane_base()
    miss = [r.get("date") for r in rows if not (r.get("pillar") and KEY.fullmatch(str(r.get("milestone", ""))) and ticket_link_ok(r.get("milestone_url"), r.get("milestone"), pat)
                                                 and r.get("owner") and r.get("status"))]
    parts.append(("every row has a pillar, a ZAB milestone with a link that opens exactly that ticket, an owner and a status", bool(rows) and not miss, f"incomplete {miss[:4]}; Plane pattern {'known' if pat else 'unknown'}"))
    inventory = ctx.json(ctx.root.parent / "plane" / "zab-keys.json", {}) or {}
    keys = {i.get("key") for i in inventory.get("issues", []) if isinstance(i, dict) and KEY.fullmatch(str(i.get("key", "")))}
    inventory_present = bool(keys)
    # The approved board update includes tickets absent from the original 43-ticket snapshot.
    additions = ctx.json(ctx.root.parent / "plane" / "setup-2026-11-17.json", {}) or {}
    keys.update(f"ZAB-{i['seq']}" for i in additions.get("update_issues", [])
                if isinstance(i, dict) and type(i.get("seq")) is int and i["seq"] > 0 and i.get("title"))
    unknown = sorted({str(r.get("milestone")) for r in rows if r.get("milestone") not in keys})
    parts.append(("every milestone exists in the ZAB ticket inventory", inventory_present and not unknown,
                  f"{len(keys)} inventory tickets; unknown {unknown[:6]}"))
    by = {r.get("date"): r for r in rows}
    d1, soft, pub = by.get("2026-11-23", {}), by.get("2027-01-14", {}), by.get("2027-01-27", {})
    parts.append(("Day 1 is Monday 2026-11-23, soft launch 2027-01-14 is Day 53, public launch 2027-01-27 is Day 66", d1.get("day") == 1 and soft.get("day") == 53 and pub.get("day") == 66 and d1.get("weekday") == "Monday"
                  and soft.get("weekday") == "Thursday" and pub.get("weekday") == "Wednesday" and cal.get("soft_launch") == "2027-01-14" and cal.get("go_live") == "2027-01-27", f"{d1.get('label')}; {soft.get('label')}; {pub.get('label')}"))
    wrong = [n for n, r, key in ((1, d1, "ZAB-51"), (53, soft, "ZAB-45"), (66, pub, "ZAB-45"))
             if r.get("label") != f"Day {n} of 66" or r.get("milestone") != key]
    parts.append(("Days 1, 53 and 66 have their correct labels and milestones (ZAB-51, ZAB-45, ZAB-45)",
                  not wrong, f"incorrect days {wrong}"))
    wk = defaultdict(lambda: Counter())
    badh = []
    for r in rows:
        try:
            d = date.fromisoformat(str(r.get("date")))
        except ValueError:
            badh.append(f"{r.get('date')}: not a date")
            continue
        monday = d - timedelta(days=d.weekday())
        try:
            hrs = normalized_hours(r.get("hours"))
        except ValueError as exc:
            badh.append(f"{r.get('date')}: {exc}")
            continue
        for who, h in hrs.items():
            wk[monday.isoformat()][who] += h
    over = [f"{w} {who} {h}" for w, c in wk.items() for who, h in c.items() if h > CAP.get(who, 0)]
    parts.append(("hours per person per week stay within 40 (Devin), 15 (Alex) and 15 (Meagan), recomputed from the rows (every row has finite hours of 0 or more)",
                  not over and not badh and bool(wk), f"{len(wk)} weeks; over {over[:3]}; bad hours {badh[:3]}"))
    first = {d.get("day"): d for d in (ctx.json(ctx.O / "week/scripts.json", {}) or {}).get("days", [])}
    scripts, batch_bad = dict(first), []
    for manifest in ctx.files(ctx.O, "week-d*/scripts.json"):
        batch = ctx.json(manifest)
        if not isinstance(batch, dict) or not isinstance(batch.get("days"), list):
            batch_bad.append(f"{manifest.parent.name}: invalid manifest")
            continue
        for d in batch["days"]:
            if not isinstance(d, dict) or type(d.get("day")) is not int or not 1 <= d["day"] <= 66 or not d.get("script_id") or not d.get("pillar"):
                batch_bad.append(f"{manifest.parent.name}: invalid script")
                continue
            n = d["day"]
            if n in scripts and any(d.get(k) != scripts[n].get(k) for k in ("script_id", "pillar")):
                batch_bad.append(f"day {n}: conflicting scripts")
            scripts[n] = d
    by_day = {r.get("day"): r for r in rows}
    # the eight scripted days are Days 1 to 8 whatever their status now (scripted, filmed, posted); any row naming a script must match it
    mism = [n for n in range(1, 9) if n not in first or not first[n].get("script_id") or not by_day.get(n) or first[n].get("script_id") != by_day[n].get("script_id") or first[n].get("pillar") != by_day[n].get("pillar")]
    stray = [r.get("day") for r in rows if r.get("script_id") and (r.get("day") not in scripts or any(scripts[r.get("day")].get(k) != r.get(k) for k in ("script_id", "pillar")))]
    parts.append(("Days 1 to 8 match week/scripts.json; every script reference matches an entry in week or week-d* manifests", len(first) >= 8 and not mism and not stray and not batch_bad,
                  f"{len(scripts)} scripts; mismatched {mism}; stray {stray[:3]}; invalid batches {batch_bad[:3]}"))
    mc = Counter(str(r.get("owner")) for r in rows)
    rules = ctx.json("03-pipelines/script/rules.json", {})
    consent = rules.get("meagan_on_camera_days", []) if isinstance(rules, dict) else None
    valid_consent = isinstance(consent, list) and len(consent) <= 1 and all(type(d) is int and d in (1, 66) for d in consent)
    mg = [r.get("day") for r in rows if "meagan" in [str(x).strip().lower() for x in (r.get("on_camera") or [])]]
    unauthorized = [d for d in mg if not valid_consent or type(d) is not int or d not in consent]
    parts.append(("Meagan is on camera only in one consented video, on Day 1 or Day 66",
                  valid_consent and len(mg) <= 1 and not unauthorized,
                  f"owners {dict(mc)}; valid consent {valid_consent}; on-camera days {mg}; unauthorized {unauthorized[:3]}"))
    h = ctx.text(ctx.O / "calendar.html")
    try:
        rendered, requests = rendered_rows(h)
        html_rows, html_weeks = rendered["rows"], rendered["weeks"]
    except Exception as exc:
        html_rows, html_weeks, requests = [], [], False
        parts.append(("calendar HTML visibility measurement succeeds", False, type(exc).__name__))
    # rendered rows only (HTML comments and scripts are not rows): each JSON row must appear as a table row with its date,
    # pillar, a link to its own milestone, owner and status
    html_by, dates = {}, Counter()
    for tr in html_rows:
        ds = set(re.findall(r"\b\d{4}-\d{2}-\d{2}\b", " ".join(c["text"] for c in tr)))
        if len(ds) == 1:
            dt = next(iter(ds))
            dates[dt] += 1
            html_by[dt] = tr
    hbad = []
    for r in rows:
        tr = html_by.get(r.get("date"))
        if tr is None:
            hbad.append(f"{r.get('date')}: no rendered row")
            continue
        columns = defaultdict(list)
        for c in tr:
            columns[c.get("header", "").strip().lower()].append(c)
        for field in ("pillar", "owner", "status"):
            cells = columns[field]
            if len(cells) != 1 or cells[0]["text"].lower() != str(r.get(field, "")).lower():
                hbad.append(f"{r.get('date')}: {field} column")
        dc = columns["date"]
        if len(dc) != 1 or re.findall(r"\b\d{4}-\d{2}-\d{2}\b", dc[0]["text"]) != [r.get("date")]:
            hbad.append(f"{r.get('date')}: date column")
        if r.get("day") in (1, 53, 66):
            if len(columns["day"]) != 1 or columns["day"][0]["text"] != str(r["day"]):
                hbad.append(f"{r.get('date')}: day number")
            weekday = date.fromisoformat(r["date"]).strftime("%A").lower()
            if len(dc) != 1 or dc[0]["text"].replace(r["date"], "", 1).strip().lower() not in (weekday, weekday[:3]):
                hbad.append(f"{r.get('date')}: weekday")
        links = [lk for c in columns["milestone"] for lk in c["links"]] if len(columns["milestone"]) == 1 else []
        if not any(href == r.get("milestone_url") and txt == r.get("milestone") for href, txt in links):
            hbad.append(f"{r.get('date')}: milestone link column")
    parts.append(("calendar.html renders all 66 rows as table rows with the date, pillar, milestone ticket link, owner and status, and loads no script, style or image from outside",
                  len(rows) == 66 and len(html_rows) == 66 and dates == Counter(want) and not hbad and not requests,
                  f"{len(html_rows)} table rows, {sum(dates.values())} with one visible date; problems {hbad[:3]}; external {requests}"))
    hour_bad = rendered_hours_errors(rows, wk, html_by, html_weeks)
    parts.append(("rendered daily hours match JSON and displayed weekly totals match both daily sums and the 40/15/15 limits",
                  bool(rows) and bool(wk) and not hour_bad, f"{len(html_weeks)} displayed weeks; problems {hour_bad[:3]}"))
    # `engine plan check` also demands every full week be exactly 40/15/15 and adds pillar-mix rules the rubric does not ask for; it is
    # run for the record but this row is scored on the rubric's own limits recomputed above
    with tempfile.TemporaryDirectory(prefix="verify-c3-plan-") as tmp:
        env = {k: tmp for k in ("TMPDIR", "XDG_CACHE_HOME", "XDG_CONFIG_HOME")}
        env["PYTHONDONTWRITEBYTECODE"] = "1"
        # Use the running interpreter, avoiding the shell launcher's uv cache writes and downloads.
        argv = [sys.executable, str(ctx.root / "bin" / "engine.py"), "--root", str(ctx.root)]
        pc = ctx.sh([*argv, "plan", "check", str(calendar)], cwd=ctx.path(tmp), env=env)
        parts.append(("engine plan check runs (exit and output recorded; scoring uses this check's own recompute of the rubric limits)", not pc.timed_out and not pc.truncated and pc.rc in (0, 1) and "calendar check:" in pc.out,
                      f"exit {pc.rc}; {([ln for ln in pc.out.strip().splitlines() if ln.strip()][-1:] or [''])[0][:150]}"))
        tests = ctx.sh([*argv, "test", "--only", "plan"], cwd=ctx.path(tmp), env=env, timeout=900)
        n = sum(int(x) for x in re.findall(r"Ran (\d+) tests?", tests.out))
        skipped = sum(int(x) for x in re.findall(r"skipped=(\d+)", tests.out))
        xfail = sum(int(x) for x in re.findall(r"expected failures=(\d+)", tests.out))
        parts.append(("engine test --only plan", tests.ok and n - skipped - xfail >= 10,
                      f"ran {n} tests, {skipped} skipped, {xfail} expected failures; exit {tests.rc}"))
    return ctx.all_of(parts)
