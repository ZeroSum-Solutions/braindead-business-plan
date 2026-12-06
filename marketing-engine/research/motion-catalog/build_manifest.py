import re
import csv, json, sys
rows = list(csv.reader(open(sys.argv[1]), delimiter='\t'))
def clean(t):
    t=t.strip()
    t=re.sub(r'\s+UI Design Inspiration - Collect UI$', ' \u2014 Collect UI', t)
    t=re.sub(r'\s*::\s*Behance$', ' \u2014 Behance', t)
    return t
items = []
for r in rows:
    sid_full, sid, aid, w, h, title, n, dec, tags = (r + [''])[:9]
    if dec != 'K':
        continue
    items.append({"id": sid, "title": clean(title), "w": int(w), "h": int(h),
                  "src": f"media/{sid}.mp4", "poster": f"media/{sid}.jpg",
                  "url": f"https://savee.com/i/{sid}/",
                  "tags": [t for t in tags.split(',') if t]})
js = json.dumps(items, ensure_ascii=False).replace('</', '<\\/')
tpl = open(sys.argv[2]).read()
open(sys.argv[3], 'w').write(tpl.replace('__MANIFEST__', js).replace('__COUNT__', str(len(items))))
print(len(items))
