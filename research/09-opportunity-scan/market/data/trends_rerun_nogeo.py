import json
from pytrends.request import TrendReq
out={}
for g in [["AI SEO","answer engine optimization","generative engine optimization","AEO","ChatGPT for business"],["AI SEO","show up in ChatGPT","website for small business","online booking system","Meilisearch"]]:
    p=TrendReq(hl='en-US',tz=480,timeout=(10,30))
    p.build_payload(g,timeframe='today 5-y',geo='US')
    d=p.interest_over_time()
    out[" | ".join(g)]={"dates":[str(x.date()) for x in d.index],**{k:[int(v) for v in d[k]] for k in g}}
    print("ok",g,flush=True)
json.dump(out,open("tr2/trends_rerun_nogeo.json","w"))
