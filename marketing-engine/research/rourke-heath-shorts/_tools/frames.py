# usage: frames.py <pick_dir> [step]
import json, subprocess, sys, os
from PIL import Image, ImageDraw, ImageFont
pd=sys.argv[1]; step=float(sys.argv[2]) if len(sys.argv)>2 else 1.0
v=f'{pd}/src/video.mp4'; fd=f'{pd}/frames'; os.makedirs(fd,exist_ok=True)
dur=float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',v]))
cuts=[c['t'] for c in json.load(open(f'{pd}/cuts.json'))['cuts']]
f=ImageFont.truetype('/System/Library/Fonts/Helvetica.ttc',22)
def grab(t,name):
    p=f'{fd}/{name}.jpg'
    if not os.path.exists(p):
        subprocess.run(['ffmpeg','-v','error','-y','-ss',f'{t:.2f}','-i',v,'-frames:v','1','-vf','scale=270:-2','-q:v','3',p])
    return p
def sheet(times,out,cols=10):
    ims=[(t,Image.open(grab(t,f't{t:06.2f}'))) for t in times]
    W,H=ims[0][1].size; rows=(len(ims)+cols-1)//cols
    S=Image.new('RGB',(cols*W,rows*(H+28)),'black'); d=ImageDraw.Draw(S)
    for i,(t,im) in enumerate(ims):
        x=(i%cols)*W;y=(i//cols)*(H+28);S.paste(im,(x,y));d.text((x+4,y+H+2),f'{t:.2f}s',fill='yellow',font=f)
    S.save(out,quality=80)
n=int(dur/step)+1
ts=[round(i*step,2) for i in range(n) if i*step<dur-0.05]
sheet(ts,f'{pd}/sheet-every{step}s.jpg')
ct=[]
for c in cuts:
    for dt in (-0.15,0.15): 
        t=round(c+dt,2)
        if 0<=t<dur: ct.append(t)
if ct: sheet(ct,f'{pd}/sheet-cuts.jpg')
print('dur',dur,'frames',len(ts),'cutframes',len(ct))
