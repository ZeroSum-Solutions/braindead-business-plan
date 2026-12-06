import subprocess,io
from PIL import Image,ImageDraw,ImageFont
F=ImageFont.truetype('/System/Library/Fonts/Menlo.ttc',26)
def frame(slug,t,w=540):
    raw=subprocess.check_output(['ffmpeg','-v','error','-ss',str(t),'-i',f'{slug}/src/video.mp4','-frames:v','1','-vf',f'scale={w}:-2','-f','image2pipe','-vcodec','png','-'])
    return Image.open(io.BytesIO(raw)).convert('RGB')
def label(im,t):
    d=ImageDraw.Draw(im); s=f'{t:.1f} s'; x,y=16,im.height-52
    d.rounded_rectangle((x-8,y-6,x+20+d.textlength(s,font=F),y+38),8,fill=(5,5,5)); d.text((x+6,y),s,fill='white',font=F)
    return im
G={'artlist-split':[0,7,26,41],'swap-stack':[0,9,17,36],'photoshop-split':[2,5,12,22.6],'prompt-cta':[0,6,32,47.5],'claude-mg':[0,4,13,22]}
for slug,ts in G.items():
    ims=[label(frame(slug,t),t) for t in ts]; W,H=ims[0].size; gap=8
    S=Image.new('RGB',(2*W+gap,2*H+gap),(5,5,5))
    for i,im in enumerate(ims): S.paste(im,((i%2)*(W+gap),(i//2)*(H+gap)))
    S.save(f'guide-assets/{slug}-grid.jpg',quality=82)
hs=[frame(s,0.0 if s!='photoshop-split' else 2,360) for s in G]
W,H=hs[0].size; S=Image.new('RGB',(5*W+4*12,H),(5,5,5))
for i,im in enumerate(hs): S.paste(im,(i*(W+12),0))
S.save('guide-assets/hero.jpg',quality=82)
print('ok')
