# usage: cutstats.py cuts.json duration [merge_gap]
import json,sys,statistics
c=sorted(x['t'] for x in json.load(open(sys.argv[1]))['cuts']); dur=float(sys.argv[2]); gap=float(sys.argv[3]) if len(sys.argv)>3 else 0.3
m=[]
for t in c:
    if m and t-m[-1]<gap: continue
    m.append(t)
b=[0]+m+[dur]; L=[b[i+1]-b[i] for i in range(len(b)-1)]
print(json.dumps({'raw':len(c),'merged':len(m),'cuts_per_min':round(len(m)/dur*60,1),'median_shot':round(statistics.median(L),2),'longest':round(max(L),2),'cuts':[round(x,2) for x in m]}))
