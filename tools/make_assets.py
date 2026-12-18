#!/usr/bin/env python3
"""Generate assets/print.png and assets/demo.gif (PIL). Deterministic."""
import math, os
from PIL import Image, ImageDraw, ImageFont
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ACC="#f87171"; ACC2="#fb923c"; NAME="Particles in Space Lab"; N="1482"
def rgb(h): return tuple(int(h[i:i+2],16) for i in (1,3,5))
def font(sz,bold=True):
    for p in ["/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf" if bold else "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"]:
        if os.path.exists(p): return ImageFont.truetype(p,sz)
    return ImageFont.load_default()
def frame(t=0.0):
    W,H=1200,675; img=Image.new("RGB",(W,H),(7,9,15)); d=ImageDraw.Draw(img,"RGBA")
    for i in range(90):
        x=(i*137)%W; y=(i*89)%H; d.ellipse([x,y,x+2,y+2],fill=(255,255,255,90))
    d.rounded_rectangle([48,40,112,104],18,fill=rgb(ACC))
    d.text((80,72),N,anchor="mm",font=font(20),fill=(11,13,20))
    d.text((132,52),NAME,font=font(40),fill=(238,241,248))
    d.text((134,100),"ARA "+N+"  ·  EN / PT / ES  ·  local-first",font=font(20,False),fill=(167,174,196))
    for j,lab in enumerate(["EN","PT","ES"]):
        x=990+j*62; on=(j==int(t*3)%3)
        d.rounded_rectangle([x,48,x+52,84],18,fill=rgb(ACC) if on else (30,34,48))
        d.text((x+26,66),lab,anchor="mm",font=font(17),fill=(11,13,20) if on else (220,226,240))
    d.rounded_rectangle([48,140,1152,430],26,fill=(255,255,255,14),outline=(255,255,255,40))
    motif="arcs"
    if motif=="arcs":
        cx,cy=600,430
        for k,r in enumerate([120,190,260,330]):
            col=rgb(ACC) if k%2==0 else rgb(ACC2)
            d.arc([cx-r,cy-r,cx+r,cy+r],180,360,fill=col+(230,),width=16)
        d.ellipse([cx-52,cy-52,cx+52,cy+52],fill=(59,130,246))
        a=math.pi*(1.08+0.8*t); x=cx+260*math.cos(a); y=cy+260*math.sin(a)
        d.ellipse([x-13,y-13,x+13,y+13],fill=(255,255,255)); d.ellipse([x-8,y-8,x+8,y+8],fill=rgb(ACC))
    elif motif=="cards":
        for k in range(5):
            x=86+k*212; lift=int(10*math.sin(t*6.28+k))
            d.rounded_rectangle([x,190+lift,x+184,392+lift],20,fill=(255,255,255,16),outline=rgb(ACC)+(200,),width=2)
            d.ellipse([x+58,214+lift,x+126,282+lift],outline=rgb(ACC),width=6)
            d.line([x+92,282+lift,x+92,330+lift],fill=rgb(ACC2),width=6)
            d.rounded_rectangle([x+24,344+lift,x+160,358+lift],7,fill=(255,255,255,70))
            d.rounded_rectangle([x+44,366+lift,x+140,378+lift],6,fill=rgb(ACC)+(190,))
    else:
        pts=[(48,430),(220,300),(360,380),(520,240),(680,370),(840,270),(1000,380),(1152,320),(1152,430)]
        d.polygon(pts,fill=(16,26,20))
        for k,(x,y) in enumerate([(520,240),(840,270),(220,300)]):
            d.pieslice([x-46,y-40,x+46,y+52],180,360,fill=rgb(ACC))
            d.rectangle([x-46,y+4,x+46,y+34],fill=(230,236,245))
            d.line([x,y-38,x+70,y-86],fill=(255,255,255),width=5)
        d.ellipse([1010,180,1062,232],fill=(245,240,200))
    stats=[('9.41/10', 'trapped flux index'), ('3 mm', 'Al shielding'), ('EN·PT·ES', 'trilingual UI'), ('14820', 'local port')]
    for k,(v,lab) in enumerate(stats):
        x=48+k*282
        d.rounded_rectangle([x,462,x+262,606],22,fill=(255,255,255,12),outline=(255,255,255,34))
        d.text((x+24,486),v,font=font(44),fill=rgb(ACC))
        d.text((x+24,548),lab,font=font(19,False),fill=(167,174,196))
    return img
os.makedirs(os.path.join(ROOT,"assets"),exist_ok=True)
frame(0.35).save(os.path.join(ROOT,"assets","print.png"))
frames=[frame(i/24) for i in range(24)]
frames[0].save(os.path.join(ROOT,"assets","demo.gif"),save_all=True,append_images=frames[1:],duration=90,loop=0)
print("assets ok")
