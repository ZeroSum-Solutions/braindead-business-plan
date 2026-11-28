import json,urllib.request
apps={"bigvu":1124958568,"vn":1343581380}
allr={}
for n,i in apps.items():
    rows=[]
    for p in range(1,6):
        u=f"https://itunes.apple.com/us/rss/customerreviews/page={p}/id={i}/sortby=mostrecent/json"
        try: d=json.load(urllib.request.urlopen(u,timeout=20))
        except Exception as e: print(n,p,e); break
        es=d["feed"].get("entry",[])
        if isinstance(es,dict): es=[es]
        for e in es:
            if "im:rating" not in e: continue
            rows.append({"app":n,"id":i,"rating":int(e["im:rating"]["label"]),"date":e["updated"]["label"][:10],"title":e["title"]["label"],"text":e["content"]["label"],"author":e["author"]["name"]["label"],"version":e["im:version"]["label"]})
    allr[n]=rows
    print(n,len(rows),"low:",sum(r["rating"]<=3 for r in rows))
json.dump(allr,open("appstore-reviews-2.json","w"),indent=1)
