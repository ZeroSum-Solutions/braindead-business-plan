#!/usr/bin/env python3
"""Outlier scan prototype (ZAB-68 intel layer). No API key, no spend, stdlib only.
Reads each YouTube channel's public RSS feed (15 latest uploads with view counts),
scores each upload as views / median(views of the OTHER uploads), prints JSON lines.
Usage: outlier_scan.py handle_or_UCid [...]   (handle resolved from the public channel page)
Limits: 15-upload window; views are a snapshot, so age is reported and a views/day column is added."""
import json, re, statistics, sys, urllib.request, datetime as dt
UA = {"User-Agent": "Mozilla/5.0", "Cookie": "CONSENT=YES+1"}
def get(url):
    return urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=30).read().decode("utf-8", "replace")
def channel_id(h):
    if h.startswith("UC") and len(h) == 24: return h
    m = re.search(r'"(?:externalId|channelId)":"(UC[\w-]{22})"', get(f"https://www.youtube.com/@{h.lstrip('@')}"))
    return m.group(1) if m else None
def scan(h, now=None):
    now = now or dt.datetime.now(dt.timezone.utc)
    cid = channel_id(h)
    if not cid: return []
    x = get(f"https://www.youtube.com/feeds/videos.xml?channel_id={cid}")
    author = (re.search(r"<author>\s*<name>(.*?)</name>", x, re.S) or [0, h])[1]
    rows = []
    for e in re.findall(r"<entry>.*?</entry>", x, re.S):
        g = lambda p: re.search(p, e, re.S)
        rows.append(dict(channel=author, video=g(r"<yt:videoId>(.*?)<")[1], title=re.sub(r"&quot;|&#39;|&amp;", lambda m: {"&quot;": '"', "&#39;": "'", "&amp;": "&"}[m[0]], g(r"<title>(.*?)</title>")[1]),
                         published=g(r"<published>(.*?)</published>")[1][:10], views=int(g(r'<media:statistics views="(\d+)"')[1])))
    for r in rows:
        others = [o["views"] for o in rows if o is not r]
        base = statistics.median(others) if len(others) >= 5 else None
        age = max((now - dt.datetime.fromisoformat(r["published"] + "T00:00:00+00:00")).days, 1)
        r.update(baseline=base, outlier=round(r["views"] / base, 2) if base else None, views_per_day=round(r["views"] / age, 1), age_days=age)
    return rows
if __name__ == "__main__":
    allrows = []
    for h in sys.argv[1:]:
        try: allrows += scan(h)
        except Exception as ex: print(f"# skip {h}: {ex}", file=sys.stderr)
    # only count videos older than 3 days so a fresh upload is not judged on a partial run
    for r in sorted([r for r in allrows if r["outlier"] and r["age_days"] >= 3], key=lambda r: -r["outlier"])[:12]:
        print(json.dumps(r))
