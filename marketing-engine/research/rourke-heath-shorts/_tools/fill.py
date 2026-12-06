# usage: fill.py <pick_dir> <spec.json>: merges spec into the review_answers.json template
import json,sys
pd,spec=sys.argv[1],json.load(open(sys.argv[2]))
p=f'{pd}/out/video/review_answers.json'; a=json.load(open(p))
a['by']='claude'
for s in a['shots']:
    v=spec['shots'].get(s['id'])
    if not v: continue
    s['label_probs']=v['p']; s['image_source']=v['src']; s['evidence']=v['ev']; s['description']=v['desc']
    s['narrative']={'role':v.get('role',''),'point':v.get('point','')}
    if 'split' in v: s['split_suggestion']=v['split']
    if 'perf' in v: s['performance'].update(v['perf'])
    if 'assets' in v: s['embedded_assets']=v['assets']
for k in ('story','narration'):
    if k in spec: a[k]=spec[k]
if 'aspects' in spec:
    for k,val in spec['aspects'].items(): a['aspects'][k]=val
if 'cast_style' in spec: a['cast']['style']=spec['cast_style']
json.dump(a,open(p,'w'),indent=1,ensure_ascii=False)
print('filled',sum(1 for s in a['shots'] if s['label_probs']),'/',len(a['shots']))
