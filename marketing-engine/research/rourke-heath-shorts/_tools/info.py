import json,sys,re
pd=sys.argv[1]
b=json.load(open(f'{pd}/out/video/breakdown.json'))
print([k for k in b.keys()])
for s in b.get('shots',[]): print(s.get('id'), s.get('start'), s.get('end'), s.get('label') or s.get('verdict',{}).get('label') if isinstance(s.get('verdict'),dict) else s.get('label'))
src=open(f'{pd}/src/video.en.srt').read().split('\n\n')
last=''
for blk in src:
    L=blk.strip().split('\n')
    if len(L)<3: continue
    txt=' '.join(L[2:]).strip()
    if txt and txt!=last and not last.endswith(txt): print(L[1][:12],'|',txt)
    last=txt
