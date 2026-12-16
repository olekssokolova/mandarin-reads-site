import cv2,numpy as np,glob,os,subprocess
g=lambda n:glob.glob('/mnt/user-data/uploads/**/'+n,recursive=True)[0]
O='/home/claude/mandarin-reads-site/img/bits';os.makedirs(O,exist_ok=True)
im=cv2.imread(g('site_mandarin_pieces.jpeg'));h,w=im.shape[:2]
m=np.zeros((h+2,w+2),np.uint8);t=im.copy()
cv2.floodFill(t,m,(3,3),0,(7,)*3,(7,)*3,4|cv2.FLOODFILL_MASK_ONLY|cv2.FLOODFILL_FIXED_RANGE|(255<<8))
a=255-m[1:-1,1:-1];a=cv2.morphologyEx(a,cv2.MORPH_OPEN,np.ones((5,5),np.uint8));a=cv2.morphologyEx(a,cv2.MORPH_CLOSE,np.ones((7,7),np.uint8))
n,l,s,_=cv2.connectedComponentsWithStats(a)
k=sorted([i for i in range(1,n) if s[i][4]>4000],key=lambda i:s[i][0]);print(len(k),[tuple(s[i]) for i in k])
for nm,i in zip(['seg','leaf','pair','whole','slice','curve'],k):
  x,y,W,H,_=s[i];q=np.where(l==i,255,0).astype(np.uint8)
  # fill inner holes
  c,_=cv2.findContours(q,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE);cv2.drawContours(q,c,-1,255,-1)
  q=cv2.GaussianBlur(cv2.erode(q,np.ones((3,3),np.uint8)),(3,3),0)
  cv2.imwrite('/tmp/b.png',np.dstack([im,q])[y:y+H,x:x+W]);subprocess.run(['convert','/tmp/b.png','-modulate','102,112','-quality','86',f'{O}/{nm}.webp'])
subprocess.run(['convert',g('site_mandarin_hero.jpeg'),'-quality','84','-strip',O+'/hero.webp'])
