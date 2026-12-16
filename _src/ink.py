import cv2,numpy as np,base64,re,glob
from playwright.sync_api import sync_playwright
rng=np.random.default_rng(7)
def noise(h,w,sy,sx):
  n=rng.standard_normal((h,w));fy=np.fft.fftfreq(h)[:,None];fx=np.fft.rfftfreq(w)[None,:]
  n=np.fft.irfft2(np.fft.rfft2(n)*np.exp(-2*np.pi**2*((fy*sy)**2+(fx*sx)**2)),(h,w));return ((n-n.mean())/n.std()).astype(np.float32)
def ramp(t,P):
  o=np.zeros(t.shape+(3,),np.float32)
  for c in range(3): o[...,c]=np.interp(t,[p[0] for p in P],[int(p[1][1+2*c:3+2*c],16) for p in P])
  return o
GOLD=[(0,'#A8802A'),(.22,'#C79C38'),(.45,'#DDB94F'),(.65,'#EDD06E'),(.84,'#F8E79C'),(1,'#FFF8D2')]
H,W=184,2400
x=np.arange(W)[None,:]*np.ones((H,1));y=np.arange(H)[:,None]*np.ones((1,W))
LEAF=[(0,'#B88726'),(.2,'#D3A53A'),(.42,'#E6C057'),(.62,'#F3D677'),(.82,'#FBEBA6'),(1,'#FFF9DC')]
t=.55+.10*noise(H,W,14,70)+.05*noise(H,W,3,16)+.055*noise(H,W,.8,.8)+.13*np.sin(x*2*np.pi/800+.8*np.sin(y/60))
# leaf squares: faint tone steps and overlaps
sq=rng.normal(0,.035,12)[(x//200).astype(int)];t+=sq
seam=np.exp(-((x%200-noise(H,W,20,3)*1.5-4)**2)/5)*.10;t+=seam
g=ramp(np.clip(t,0,1),LEAF)
sp=noise(H,W,.8,.8);cl=noise(H,W,6,16);e=np.minimum(y,H-1-y)
th=2.75+np.clip(e/40,0,1)*.75-np.clip(cl,0,2)*.28
m=cv2.GaussianBlur((sp>th).astype(np.float32),(0,0),.6)*.75
o=g*(1-m[...,None])+np.float32([88,38,30])*m[...,None]
for yy,wd in ((15,3),(21,1.4),(H-16,3),(H-22,1.4)):
  l=np.clip(wd/2+.5-np.abs(y-yy-noise(H,W,9,90)*.35),0,1)*(.80+.08*noise(H,W,1.2,12));l=np.clip(l,0,1)[...,None]
  o=o*(1-l)+np.float32([92,16,30])*l
cv2.imwrite('paper.png',o[...,::-1].clip(0,255).astype(np.uint8))
F='/home/claude/sites/f/node_modules/@fontsource/'
def fam(n,pk,wt):
  css=open(F+f'{pk}/{wt}.css').read();r=''
  for q in re.finditer(r'src: url\(\./files/([^)]+woff2)\).*?unicode-range: ([^;]+);',css,re.S): r+=f'@font-face{{font-family:{n};src:url(data:font/woff2;base64,{base64.b64encode(open(F+pk+"/files/"+q[1],"rb").read()).decode()});unicode-range:{q[2]}}}'
  if not r:
    f=sorted(glob.glob(F+f'{pk}/files/*{wt}-normal.woff2'))[0];r=f'@font-face{{font-family:{n};src:url(data:font/woff2;base64,{base64.b64encode(open(f,"rb").read()).decode()})}}'
  return r
BR=f'@font-face{{font-family:BR;src:url(data:font/woff2;base64,{base64.b64encode(open("/home/claude/mandarin-reads-site/fonts/brush.woff2","rb").read()).decode()})}}'
T={'motto':(BR,'BR','读万卷书<span style="margin-left:.4em"></span>行万里路',300,1.1),'motto2':(BR,'BR','读万卷书<br>行万里路',300,1.06),
'en':(fam('A','kaushan-script',400),'A','Read ten thousand scrolls,<br>walk ten thousand miles.',180,1.2),'ru':(fam('A','marck-script',400),'A','Прочитай десять тысяч свитков,<br>пройди десять тысяч ли.',190,1.08),
'vi':(fam('A','charm',700),'A','Đọc vạn quyển sách,<br>đi vạn dặm đường.',170,1.3),'ko':(fam('A','nanum-brush-script',400),'A','만 권의 책을 읽고<br>만 리 길을 걷는다.',230,.98)}
with sync_playwright() as pw:
  b=pw.chromium.launch()
  for k,(css,f,tx,sz,lh) in T.items():
    pg=b.new_page(viewport={'width':3800,'height':900})
    pg.set_content(f'<style>{css}body{{margin:0;background:#000}}div{{display:inline-block;color:#fff;font:{sz}px/{lh} {f};padding:40px;white-space:nowrap;text-align:center}}</style><div>{tx}</div>')
    pg.evaluate('document.fonts.ready');pg.wait_for_timeout(700);pg.locator('div').screenshot(path='/tmp/t.png');a=cv2.imread('/tmp/t.png',0)
    if k=='ru': a=cv2.dilate(a,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(5,5)))
    if k=='ko': a=cv2.dilate(a,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(4,4)))
    h,w=a.shape
    # pigment: pooled and thin areas, fine metallic grain, slightly dry edges
    t=.60+.13*noise(h,w,sz*.12,sz*.2)+.10*noise(h,w,2.5,9)+.10*noise(h,w,1.3,1.3)
    c=ramp(np.clip(t,0,1),[(0,'#2A050D'),(.5,'#4A0C1A'),(1,'#6E1627')]);al=a.astype(np.float32)/255
    dry=np.clip(1.0-np.clip(noise(h,w,1.6,7)-1.35,0,1)*.55,0,1)
    d=cv2.distanceTransform((a>127).astype(np.uint8),cv2.DIST_L2,5);ed=noise(h,w,1.4,1.4);al*=np.where((d<2.6)&(ed>1.1),.7,1)*np.clip(dry*1.08,0,1)
    ys,xs=np.where(a>40);q=np.dstack([c[...,::-1]*al[...,None],al*255])[ys.min()-2:ys.max()+3,xs.min()-2:xs.max()+3]
    hh={'motto':150,'motto2':240}.get(k,170);q=cv2.resize(q.astype(np.float32),None,fx=hh/q.shape[0],fy=hh/q.shape[0],interpolation=cv2.INTER_AREA);q[...,:3]/=np.maximum(q[...,3:]/255,1e-3)
    cv2.imwrite(f'g_{k}.png',q.clip(0,255).astype(np.uint8));print(k,q.shape)
