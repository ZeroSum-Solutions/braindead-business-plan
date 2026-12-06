# usage: lipcheck.py pick_dir t0 t1 out.jpg x y w h (fractions of frame)
import sys,subprocess
from PIL import Image,ImageDraw,ImageFont
pd,t0,t1,out=sys.argv[1],float(sys.argv[2]),float(sys.argv[3]),sys.argv[4]; x,y,w,h=map(float,sys.argv[5:9])
subprocess.run(['ffmpeg','-v','error','-y','-ss',str(t0),'-t',str(t1-t0),'-i',f'{pd}/src/video.mp4','-vf',f'fps=10,crop=iw*{w}:ih*{h}:iw*{x}:ih*{y},scale=200:-2','/tmp/_lc_%03d.png'.replace('/tmp',pd)],check=True)
import glob
fs=sorted(glob.glob(f'{pd}/_lc_*.png')); ims=[Image.open(f) for f in fs]; W,H=ims[0].size; cols=10
S=Image.new('RGB',(cols*W,((len(ims)+cols-1)//cols)*(H+20)),'black');d=ImageDraw.Draw(S)
for i,im in enumerate(ims):
    X=(i%cols)*W;Y=(i//cols)*(H+20);S.paste(im,(X,Y));d.text((X+3,Y+H+2),f'{t0+i/10:.1f}',fill='yellow')
S.save(out,quality=85)
for f in fs: __import__('os').remove(f)
