# usage: quicksheet.py video out.jpg step
import sys,subprocess
from PIL import Image,ImageDraw
v,out,step=sys.argv[1],sys.argv[2],float(sys.argv[3])
dur=float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',v]))
ims=[]
t=0.0
while t<dur-0.05:
    raw=subprocess.check_output(['ffmpeg','-v','error','-ss',f'{t:.2f}','-i',v,'-frames:v','1','-vf','scale=180:320','-f','image2pipe','-vcodec','png','-'])
    import io; ims.append((t,Image.open(io.BytesIO(raw)).convert('RGB'))); t+=step
cols=12; W,H=180,320; S=Image.new('RGB',(cols*W,((len(ims)+cols-1)//cols)*(H+16)),'black'); d=ImageDraw.Draw(S)
for i,(t,im) in enumerate(ims):
    x=(i%cols)*W;y=(i//cols)*(H+16);S.paste(im,(x,y));d.text((x+3,y+H+2),f'{t:.1f}s',fill='yellow')
S.save(out,quality=80)
