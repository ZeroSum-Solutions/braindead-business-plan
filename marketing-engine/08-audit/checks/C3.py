"""C3 (CMD): the 66-row calendar. Recomputed here from the JSON rows: every date once, Day 1 / soft launch / public rows, ZAB milestone links,
owner, status, pillar, weekly hours per person, script batch references, and visible HTML dates, milestones and hours."""
import re
import sys
import tempfile
from collections import Counter, defaultdict
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_EVEN
from urllib.parse import urlparse

CAP = {"devin": 40, "alex": 15, "meagan": 15}
ALLOWED = {"pillar": ("story", "decisions", "aeo", "build", "human"), "owner": tuple(CAP),
           "status": ("planned", "scripted", "approved", "filmed", "posted", "skipped")}
KEY = re.compile(r"ZAB-[1-9]\d*")
NUMBER = r"(?:\d+(?:\.\d*)?|\.\d+)(?:[eE][+-]?\d+)?"


def reconciled_hours(hours):
    # Weekly float sums reconcile to nine decimal places; caps use unrounded values.
    return Decimal(str(hours)).quantize(Decimal("0.000000001"), rounding=ROUND_HALF_EVEN)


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
    if displayed != weeks or any(h > CAP[p] for totals in displayed.values() for p, h in totals.items()):
        bad.append("displayed daily hours do not reconcile with weekly sums or exceed 40/15/15")
    labels = Counter(w.get("week") for w in html_weeks)
    if any(n != 1 or w not in weeks for w, n in labels.items()):
        bad.append("displayed weeks are duplicated or unexpected")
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
                    or any(reconciled_hours(hours) != reconciled_hours(total)
                           for total in (displayed[monday][person], weeks[monday][person]))):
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
    """Measure the scripted DOM in an isolated world, with requests blocked and the profile in scratch."""
    from base64 import b64encode
    from io import BytesIO
    from PIL import Image, ImageChops
    from _lib import envsafe
    from playwright.sync_api import TimeoutError, sync_playwright
    attempts, navigation = [], None
    with tempfile.TemporaryDirectory(prefix="verify-c3-") as tmp, sync_playwright() as pw:
        env = envsafe.tool_env()
        env.update({k: tmp for k in ("TMPDIR", "XDG_CACHE_HOME", "XDG_CONFIG_HOME")})
        with pw.chromium.launch_persistent_context(tmp, headless=True, offline=True, java_script_enabled=True,
                service_workers="block", accept_downloads=False, downloads_path=tmp, env=env,
                args=["--disable-background-networking"], viewport={"width": 1440, "height": 1000}) as browser:
            def block(route):
                request = route.request
                if (navigation is not None and request.is_navigation_request()
                        and request.resource_type == "document" and request.method == "GET"):
                    navigation.append(request.url)
                    route.fulfill(status=200, content_type="text/html", body="<!doctype html><title>Inert ticket</title>")
                else:
                    attempts.append(True)
                    route.abort()
            def block_socket(socket):
                attempts.append(True)
                socket.close()
            browser.route("**/*", block)
            browser.route_web_socket("**/*", block_socket)
            page = browser.pages[0]
            page.set_content(html, wait_until="load", timeout=15000)
            client = browser.new_cdp_session(page)
            frame = client.send("Page.getFrameTree")["frameTree"]["frame"]["id"]
            world = client.send("Page.createIsolatedWorld", {"frameId": frame, "worldName": "verify-c3"})["executionContextId"]
            def measure(function, argument=None):
                result = client.send("Runtime.callFunctionOn", {
                    "executionContextId": world, "functionDeclaration": function,
                    "arguments": [{"value": argument}], "awaitPromise": True, "returnByValue": True})
                if result.get("exceptionDetails"):
                    raise ValueError("calendar visibility measurement failed")
                return result["result"].get("value")
            def shot():
                return Image.open(BytesIO(page.screenshot(full_page=True, animations="disabled"))).convert("RGB")
            original = shot()
            saved = measure("""() => [...document.querySelectorAll('*')].map(e => {
                const saved = e.getAttribute('style');
                for (const p of ['-webkit-text-fill-color', '-webkit-text-stroke-color', 'text-shadow'])
                    e.style.setProperty(p, p === 'text-shadow' ? 'none' : 'transparent', 'important');
                return saved;
            })""")
            background = shot()
            measure("""saved => [...document.querySelectorAll('*')].forEach((e, i) => {
                if (saved[i] === null) e.removeAttribute('style'); else e.setAttribute('style', saved[i]);
            })""", saved)
            if original.size != background.size:
                raise ValueError("calendar geometry changed during text measurement")
            channels = ImageChops.difference(original, background).split()
            ink = ImageChops.lighter(ImageChops.lighter(channels[0], channels[1]), channels[2])
            buffer = BytesIO()
            ink.save(buffer, format="PNG")
            rows = measure(r"""async png => {
                const img = new Image(); img.src = 'data:image/png;base64,' + png;
                await img.decode();
                const mask = document.createElement('canvas'); mask.width = img.width; mask.height = img.height;
                const pixels = mask.getContext('2d', {willReadFrequently:true}); pixels.drawImage(img, 0, 0);
                const distinct = r => {
                    const x = Math.max(0, Math.floor(r.x + scrollX)), y = Math.max(0, Math.floor(r.y + scrollY));
                    const w = Math.min(mask.width, Math.ceil(r.right + scrollX)) - x;
                    const h = Math.min(mask.height, Math.ceil(r.bottom + scrollY)) - y;
                    if (w <= 0 || h <= 0) return false;
                    const data = pixels.getImageData(x, y, w, h).data;
                    for (let i = 0; i < data.length; i += 4) if (data[i]) return true;
                    return false;
                };
                const paint = document.createElement('canvas').getContext('2d', {willReadFrequently:true});
                const alpha = color => {
                    paint.clearRect(0, 0, 1, 1); paint.fillStyle = color; paint.fillRect(0, 0, 1, 1);
                    return paint.getImageData(0, 0, 1, 1).data[3];
                };
                // Noninteractive overlays still cover text and must participate in hit testing.
                document.querySelectorAll('*').forEach(e => e.style.setProperty('pointer-events', 'auto', 'important'));
                const paintedLayer = el => {
                    for (let e = el; e; e = e.parentElement) {
                        const s = getComputedStyle(e);
                        if (s.display === 'none' || s.contentVisibility === 'hidden' || +s.opacity === 0) return false;
                        if ([...s.filter.matchAll(/opacity\(([^)]*)\)/g)].some(m => parseFloat(m[1]) === 0)) return false;
                    }
                    return true;
                };
                const unpaintedBox = el => {
                    const s = getComputedStyle(el);
                    return el.namespaceURI === 'http://www.w3.org/1999/xhtml' && !el.shadowRoot &&
                        !el.localName.includes('-') &&
                        !el.matches('img,canvas,video,audio,iframe,object,embed,input,textarea,select,button,meter,progress,summary') &&
                        ![...el.childNodes].some(n => n.nodeType === Node.TEXT_NODE && /\S/.test(n.textContent)) &&
                        [s.content, getComputedStyle(el, '::before').content, getComputedStyle(el, '::after').content]
                            .every(c => c === 'none' || c === 'normal') &&
                        !alpha(s.backgroundColor) && s.backgroundImage === 'none' && s.borderImageSource === 'none' &&
                        s.boxShadow === 'none' && s.filter === 'none' && s.backdropFilter === 'none' &&
                        s.display !== 'list-item' &&
                        (s.outlineStyle === 'none' || !parseFloat(s.outlineWidth) || !alpha(s.outlineColor)) &&
                        ['Top', 'Right', 'Bottom', 'Left'].every(side =>
                            !parseFloat(s['border' + side + 'Width']) || !alpha(s['border' + side + 'Color']));
                };
                const unpainted = new Set([...document.querySelectorAll('*')].filter(unpaintedBox));
                const visible = el => {
                    const style = getComputedStyle(el);
                    if (el.closest('script,style,template,noscript') || style.visibility !== 'visible' ||
                        (style.webkitTextSecurity && style.webkitTextSecurity !== 'none'))
                        return false;
                    if (!alpha(style.webkitTextFillColor || style.color)) return false;
                    return paintedLayer(el);
                };
                const text = el => {
                    const walker = document.createTreeWalker(el, NodeFilter.SHOW_TEXT), words = [];
                    let n, last = null;
                    while ((n = walker.nextNode())) {
                        const parent = n.parentElement;
                        if (!n.textContent || !visible(parent)) continue;
                        parent.scrollIntoView({block:'center', inline:'center', behavior:'instant'});
                        const range = document.createRange();
                        let shown = '', first = true;
                        // Ignore empty hit-test boxes; painted layers and clipping still obstruct text.
                        for (let i = 0; i < n.length; i++) {
                            range.setStart(n, i); range.setEnd(n, i + 1);
                            const r = [...range.getClientRects()].find(r => r.width > 0 && r.height > 0 &&
                                document.elementsFromPoint(r.x + r.width / 2, r.y + r.height / 2)
                                    .find(e => e === parent || (paintedLayer(e) && !unpainted.has(e))) === parent &&
                                (/\s/.test(n.textContent[i]) || distinct(r)));
                            if (!r) {
                                if (/\S/.test(n.textContent[i])) shown += ' ';
                                continue;
                            }
                            const box = {left:r.left + scrollX, right:r.right + scrollX,
                                         top:r.top + scrollY, bottom:r.bottom + scrollY};
                            // Node boundaries add no space; rendered line breaks and gaps do.
                            if (first && last && (Math.min(last.bottom, box.bottom) <= Math.max(last.top, box.top) ||
                                Math.max(box.left - last.right, last.left - box.right) > 0.5)) shown += ' ';
                            shown += n.textContent[i];
                            last = box; first = false;
                        }
                        words.push(shown);
                    }
                    return words.join('').replace(/\s+/g, ' ').trim();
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
            }""", b64encode(buffer.getvalue()).decode("ascii"))
            for ri, row in enumerate(rows["rows"]):
                for ci, cell in enumerate(row):
                    accepted = []
                    for ai, (href, label) in enumerate(cell["links"]):
                        if not label:
                            continue
                        try:
                            # Activation uses original styles, without the paint probe's hit-test overrides.
                            probe = browser.new_page()
                            probe.set_content(html, wait_until="load", timeout=15000)
                            link = probe.locator("tbody tr").nth(ri).locator(":scope > td, :scope > th").nth(ci).locator("a[href]").nth(ai)
                            navigation = []
                            with browser.expect_event("requestfinished", predicate=lambda r: r.is_navigation_request()
                                                      and r.resource_type == "document", timeout=1000):
                                link.click(timeout=1000, no_wait_after=True)
                            if navigation == [href] and any(p.url == href and (p == probe or p.opener() == probe)
                                                            for p in browser.pages if p != page):
                                accepted.append([href, label])
                        except TimeoutError:
                            continue
                        finally:
                            navigation = None
                            for opened in browser.pages:
                                if opened != page:
                                    opened.close()
                    cell["links"] = accepted
    return rows, bool(attempts) or rows["external"]


def run(ctx):
    parts = []
    calendar = ctx.O / "calendar.json"
    cal = ctx.json(calendar, {}) or {}
    rows = cal.get("rows", [])
    d0 = date(2026, 11, 23)
    want = [(d0 + timedelta(days=i)).isoformat() for i in range(66)]
    parts.append(("exactly 66 rows, one per date from 2026-11-23 to 2027-01-27, no gaps or repeats", [r.get("date") for r in rows] == want and want[-1] == "2027-01-27", f"{len(rows)} rows; first {rows[0].get('date') if rows else None}, last {rows[-1].get('date') if rows else None}"))
    parts.append(("the rows are numbered Day 1 to Day 66 in order", all(type(r.get("day")) is int for r in rows) and [r.get("day") for r in rows] == list(range(1, 67)), f"days {[r.get('day') for r in rows][:3]}...{[r.get('day') for r in rows][-2:]}"))
    pat = plane_base()
    miss = [r.get("date") for r in rows if not (all(r.get(k) in values for k, values in ALLOWED.items())
            and KEY.fullmatch(str(r.get("milestone", ""))) and ticket_link_ok(r.get("milestone_url"), r.get("milestone"), pat))]
    parts.append(("every row has an allowed pillar, owner and status, and a ZAB milestone with a link that opens exactly that ticket", bool(rows) and not miss, f"invalid or incomplete {miss[:4]}; Plane pattern {'known' if pat else 'unknown'}"))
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
    mg, bad_camera = [], []
    for r in rows:
        people = r.get("on_camera", [])
        if not isinstance(people, list) or any(not isinstance(p, str) or p.strip().lower() not in CAP for p in people):
            bad_camera.append(r.get("day"))
            continue
        if any(p.strip().lower() == "meagan" for p in people):
            mg.append(r.get("day"))
    unauthorized = [d for d in mg if not valid_consent or type(d) is not int or d not in consent]
    parts.append(("Meagan is on camera only in one consented video, on Day 1 or Day 66",
                  valid_consent and not bad_camera and len(mg) <= 1 and not unauthorized,
                  f"owners {dict(mc)}; valid consent {valid_consent}; on-camera days {mg}; unauthorized {unauthorized[:3]}; invalid on_camera days {bad_camera[:3]}"))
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
        dc = [c for c in tr if c.get("header", "").strip().lower() == "date"]
        ds = re.findall(r"\b\d{4}-\d{2}-\d{2}\b", dc[0]["text"]) if len(dc) == 1 else []
        if len(ds) == 1:
            dt = ds[0]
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
    parts.append(("rendered daily hours match JSON and weekly sums stay within 40/15/15; optional weekly cards match those sums and limits",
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
