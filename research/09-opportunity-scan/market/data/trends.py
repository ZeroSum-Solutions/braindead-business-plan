import json, time, sys
from pytrends.request import TrendReq
groups=[
 ["AI SEO","answer engine optimization","generative engine optimization","AEO","GEO"],
 ["AI SEO","ChatGPT for business","AI receptionist","AI chatbot for website","AI bookkeeping"],
 ["AI SEO","marketing automation","Mautic","Chatwoot","open source CRM"],
 ["AI SEO","AI agency","AI automation agency","failed payment recovery","dunning"],
 ["AI SEO","customer feedback survey tool","Formbricks","Typeform alternative","HubSpot alternative"],
 ["AI SEO","Intercom alternative","Zendesk alternative","Mailchimp alternative","Papermark"],
]
out={}
for g in groups:
    for attempt in range(4):
        try:
            p=TrendReq(hl='en-US',tz=480,timeout=(10,30))
            p.build_payload(g,timeframe='today 5-y',geo='US')
            d=p.interest_over_time()
            out[" | ".join(g)]={ "dates":[str(x.date()) for x in d.index], **{k:[int(v) for v in d[k]] for k in g}}
            print("ok",g,flush=True); break
        except Exception as e:
            print("err",g,str(e)[:120],flush=True); time.sleep(20*(attempt+1))
    time.sleep(8)
json.dump(out,open("trends_raw.json","w"))
# related queries
rel={}
for t in ["answer engine optimization","generative engine optimization","AI receptionist","AI automation agency","Mautic","Chatwoot","open source CRM","failed payment recovery","AI bookkeeping"]:
    for attempt in range(3):
        try:
            p=TrendReq(hl='en-US',tz=480,timeout=(10,30))
            p.build_payload([t],timeframe='today 12-m',geo='US')
            r=p.related_queries()[t]
            rel[t]={k:(None if r[k] is None else r[k].head(8).to_dict('records')) for k in ("top","rising")}
            print("rel ok",t,flush=True); break
        except Exception as e:
            print("rel err",t,str(e)[:100],flush=True); time.sleep(20)
    time.sleep(6)
json.dump(rel,open("trends_rel.json","w"))
