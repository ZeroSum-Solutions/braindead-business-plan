import json,urllib.parse,urllib.request,re,html,sys
qs=["capcut","opus clip","opusclip","descript","captions.ai mirage","instagram edits app","submagic","postiz","buffer scheduling reels","short form video editing workflow","auto captions app creator","vizard ai clips"]
out=[]
for q in qs:
    for tag in ("comment","story"):
        u="https://hn.algolia.com/api/v1/search?"+urllib.parse.urlencode({"query":q,"tags":tag,"numericFilters":"created_at_i>1733000000","hitsPerPage":12})
        try: d=json.load(urllib.request.urlopen(u,timeout=20))
        except Exception as e: print(q,e); continue
        for h in d["hits"]:
            t=html.unescape(re.sub("<[^>]+>"," ",h.get("comment_text") or h.get("title") or ""))
            out.append({"q":q,"date":h["created_at"][:10],"url":"https://news.ycombinator.com/item?id="+h["objectID"],"author":h.get("author"),"text":t[:700]})
json.dump(out,open("hn-raw.json","w"),indent=1)
print(len(out))
