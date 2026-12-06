import sys
from PIL import Image, ImageDraw, ImageFont
rows=[l.rstrip('\n').split('\t') for l in open('top35.tsv')][:30]
W,H=216,384; cols=10
sheet=Image.new('RGB',(cols*W,3*(H+40)),'black'); d=ImageDraw.Draw(sheet)
try: f=ImageFont.truetype('/System/Library/Fonts/Helvetica.ttc',16)
except: f=ImageFont.load_default()
for i,(vid,v,_,t) in enumerate(rows):
    im=Image.open(f'thumbs/{vid}.jpg').convert('RGB')
    w,h=im.size
    if w>h:  # letterboxed hq: crop centre 9:16
        cw=int(h*9/16); im=im.crop(((w-cw)//2,0,(w-cw)//2+cw,h))
    im=im.resize((W,H)); x=(i%cols)*W; y=(i//cols)*(H+40)
    sheet.paste(im,(x,y)); vv=int(v); vs=f'{vv/1e6:.1f}M' if vv>=1e6 else f'{vv//1000}k'
    d.text((x+4,y+H+2),f'#{i+1} {vs}',fill='yellow',font=f); d.text((x+4,y+H+20),vid,fill='white',font=f)
sheet.save('contact-top30.jpg',quality=85)
