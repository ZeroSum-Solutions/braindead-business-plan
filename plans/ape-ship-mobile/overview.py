import html, json
from PIL import Image, ImageDraw, ImageFont
G=[
 ("Home",[("h1-home-now-stage","H1 Home · now stage","MAIN HOME. One big card for the thing that needs you (swipe 1 of 3), two buttons, crew rings with progress, flush gallery below."),
          ("s1-home","S1 Home (alt)","Old Home: 2-column gallery only, full bleed. Kept as a reference, replaced by H1.")]),
 ("Ham, the voice",[("v1-ham-voice-stage","V1 Ham · voice stage","Full-screen talk to Ham. Live transcript, agent progress, money asks with hold-to-approve."),
          ("s6-voice-sheet","S6 Ham sheet","The tab-bar pill grows into a sheet. Ham answers, shows agent cards and approval cards.")]),
 ("Tasks and crew",[("t1-tasks-crew-race","T1 Tasks · crew race","Your tasks in a swipe row. Each agent rides a progress lane; a blocked one is red and says what it needs."),
          ("s8-tasks","S8 Tasks","Plain task list: yours and the crew's.")]),
 ("Business and boards",[("s2-business-boards","S2 Business · Boards","Brand profile with flush board covers: Brand, Logo, Motion, Email."),
          ("s3-board-logo","S3 Board · Logo","One board: flush 2-column gallery of logo routes, led by Ink."),
          ("s4-item-approval","S4 Item · Post approval","One post: who made it, checked claims, schedule, hold to post.")]),
 ("Today and calendar",[("s5-today","S5 Today","Today's feed of what the crew did and what needs you."),
          ("c1-island-calendar-open","C1 Island calendar open","The top pill opens into a 2-week calendar with the next blocker."),
          ("c2-island-calendar-collapsed","C2 Island calendar closed","Pill shows date, needs-you count and next deadline. Live agent card floats over the gallery."),
          ("s9-calendar","S9 Calendar","Full calendar to launch day.")]),
 ("Roadmap",[("r1-roadmap-portals","R1 Roadmap · portals","30-day launch as a vertical file of image portals. Now portal is big and live."),
          ("r2-roadmap-portal-open","R2 Portal open","Tap a portal: full-bleed stage with progress and the blocker."),
          ("s10-roadmap","S10 Roadmap","Earlier roadmap list.")]),
 ("Create and outside the app",[("s7-create","S7 Create","Upload, film, save a link, new board."),
          ("c3-live-activity","C3 Live Activity","Lock screen and Dynamic Island while the app is closed.")]),
]
# HTML
cards=""
for sec,items in G:
    cards+=f'<section><h2>{html.escape(sec)}</h2><div class="row">'
    for f,t,d in items:
        cards+=f'<figure><img src="savee-base/{f}.png" loading="lazy" alt="{html.escape(t)}"><figcaption><b>{html.escape(t)}</b><span>{html.escape(d)}</span></figcaption></figure>'
    cards+='</div></section>'
page=f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>APE SHIP screens</title>
<link href="https://fonts.googleapis.com/css2?family=Geist:wght@400;500;600&family=Geist+Mono:wght@400&display=swap" rel="stylesheet">
<style>
:root{{--bg:#0E0E0E;--card:#171717;--sep:#2E2E2E;--ink:#FCFCFC;--ink2:#9A9A9A;--live:linear-gradient(135deg,#7B61FF,#3DD6F5,#FF7AD9)}}
*{{box-sizing:border-box}}body{{margin:0;background:var(--bg);color:var(--ink);font-family:Geist,system-ui,sans-serif}}
header{{padding:48px 32px 8px;max-width:1400px;margin:auto}}h1{{font-size:40px;font-weight:600;margin:0 0 6px;letter-spacing:-.02em}}
.sub{{font-family:"Geist Mono",monospace;font-size:12px;letter-spacing:.08em;color:var(--ink2);text-transform:uppercase}}
section{{max-width:1400px;margin:auto;padding:28px 32px;border-top:1px solid var(--sep)}}
h2{{font-family:"Geist Mono",monospace;font-weight:400;font-size:13px;letter-spacing:.1em;text-transform:uppercase;color:var(--ink2);margin:0 0 18px}}
.row{{display:flex;gap:28px;flex-wrap:wrap}}figure{{margin:0;width:300px}}
img{{width:300px;border-radius:28px;display:block;border:1px solid var(--sep);cursor:zoom-in}}
figcaption{{padding:12px 4px 0;display:flex;flex-direction:column;gap:4px}}figcaption b{{font-weight:500;font-size:16px}}figcaption span{{color:var(--ink2);font-size:14px;line-height:1.45}}
figure:first-child img{{outline:2px solid transparent}}
@media(max-width:700px){{header,section{{padding-left:16px;padding-right:16px}}figure,img{{width:100%}}}}
</style></head><body><header><h1>APE SHIP — all screens</h1><div class="sub">18 screens · 7 features · galleries: 2 columns, 2 pt black seam, square corners, full bleed to the top</div></header>
{cards}
<script>document.querySelectorAll('img').forEach(i=>i.onclick=()=>open(i.src))</script></body></html>'''
open("overview.html","w").write(page)
# PNG sheet
fb="/System/Library/Fonts/SFNS.ttf"
try: F=ImageFont.truetype(fb,30); Fs=ImageFont.truetype(fb,22); Fh=ImageFont.truetype(fb,26)
except: F=Fs=Fh=ImageFont.load_default()
S=0.5; W,H=390,844; g=40
cols=max(len(i) for _,i in G)
rowh=60+H+110
out=Image.new("RGB",(g+cols*(W+g),g+len(G)*rowh),(14,14,14)); d=ImageDraw.Draw(out)
y=g
for sec,items in G:
    d.text((g,y),sec.upper(),fill=(154,154,154),font=Fh); x=g
    for f,t,_ in items:
        im=Image.open(f"savee-base/{f}.png").convert("RGB").resize((W,H),Image.LANCZOS)
        out.paste(im,(x,y+50)); d.text((x,y+50+H+14),t,fill=(252,252,252),font=Fs); x+=W+g
    y+=rowh
out.save("savee-base/all-pages-overview.png"); print(out.size)
