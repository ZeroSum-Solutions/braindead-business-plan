import sys
from PIL import Image
n=sys.argv[1]; out=sys.argv[2]; root=sys.argv[3] if len(sys.argv)>3 else "."
ims=[Image.open(f"{root}/{n}/frame-{p:03d}.png").convert("RGB").resize((270,480)) for p in (0,25,50,75,100)]
s=Image.new("RGB",(280*5,480),(30,30,30))
for i,im in enumerate(ims): s.paste(im,(i*280,0))
s.save(out)
