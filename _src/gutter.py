"""Scattered mandarins for the empty side columns of the English story pages (one tall tile per side, repeats)."""
import random
from PIL import Image,ImageFilter
B='/home/claude/mandarin-reads-site/img/bits/';P={k:Image.open(B+k+'.webp').convert('RGBA') for k in('seg','leaf','pair','whole','slice','curve')}
W,H=740,3000
def tile(seed,name):
  r=random.Random(seed);im=Image.new('RGBA',(W,H));placed=[]
  seq=['whole','leaf','seg','slice','curve','leaf','pair','seg','whole','curve','slice','leaf','pair','curve','seg','leaf','slice','whole','curve','pair','leaf','seg']
  big=dict(whole=230,slice=200,pair=250,seg=205,curve=185,leaf=150)
  for k in seq*2:
    for _ in range(400):
      s=big[k]*r.uniform(.72,1.12);R=s*.56;x=r.uniform(R+6,W-R-6);y=r.uniform(0,H)
      if all((x-a)**2+min(abs(y-b),H-abs(y-b))**2>((R+c)*1.04)**2 for a,b,c in placed): break
    else: continue
    placed.append((x,y,R));p=P[k];f=s/max(p.size);p=p.resize((round(p.width*f),round(p.height*f)),Image.LANCZOS)
    a=r.uniform(-14,14) if k=='whole' else r.uniform(0,360);p=p.rotate(a,expand=True,resample=Image.BICUBIC)
    sh=Image.new('RGBA',(p.width+60,p.height+60),(190,90,0,0));al=Image.new('L',sh.size);al.paste(p.getchannel('A').point(lambda v:v*.3),(30,42));sh.putalpha(al.filter(ImageFilter.GaussianBlur(11)))
    for dy in(-H,0,H):
      X,Y=round(x-p.width/2),round(y-p.height/2)+dy
      if Y+p.height+40<0 or Y-40>H: continue
      for q,ox in((sh,30),(p,0)):
        t=Image.new('RGBA',(W,H));t.paste(q,(X-ox,Y-ox));im=Image.alpha_composite(im,t)
  im.save(B+name,quality=80,method=6);print(name,len(placed))
tile(4,'side-l.webp');tile(11,'side-r.webp')
