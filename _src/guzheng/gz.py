"""Guzheng background music: real CC0 guzheng notes (Pufermufin, freesound 396868, via XSXB-Band-Samples)
playing the folk song Mo Li Hua with a guzheng-style accompaniment."""
import glob,re,subprocess,wave,numpy as np
sr=48000; SM={}
def load():
  for f in sorted(glob.glob('/home/claude/gzsrc/guzheng/*')):
    if not re.search(r'-(45-v1-rr1|57-v1-rr1|60-v1-rr[12]|62-v1-rr[13]|67-v1-rr[12]|67-v2-rr1|72-v1-rr2|74-v1-rr1)\.',f): continue  # only clean takes
    m=int(re.search(r'-(\d+)-v',f)[1]); x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-ac','1','-ar','48000','-f','f32le','-'],capture_output=True).stdout,'f4').astype(float)
    X=np.fft.rfft(x);q=np.fft.rfftfreq(len(x),1/sr);x=np.fft.irfft(X*(q>.8*440*2**((m-69)/12)),len(x))  # no rumble
    x=x[max(0,np.argmax(abs(x)>.05)-48):]; y=x[2400:50400];n=1<<19;S=abs(np.fft.rfft(y*np.hanning(len(y)),n));fr=np.fft.rfftfreq(n,1/sr);f0=440*2**((m-69)/12);b=(fr>f0*.96)&(fr<f0*1.04)
    e=min(len(x),int(.35*sr)); x=x/np.sqrt((x[:e]**2).mean())*.12; k=int(.25*sr);x[-k:]*=np.linspace(1,0,k)
    SM.setdefault(m,[]).append((fr[b][S[b].argmax()],x))
def note(m,rng,bend=0,vib=0):
  k=min(SM,key=lambda q:abs(q-m)+(.3 if q<m else 0)); f,x=SM[k][rng.integers(len(SM[k]))]
  r=440*2**((m-69)/12)/f; N=int(len(x)/r); t=np.arange(N)/sr
  c=np.zeros(N)
  if bend: c-=bend*np.clip(1-(t-.05)/.16,0,1)
  if vib: c+=vib*np.sin(2*np.pi*5.2*t)*np.clip((t-.18)/.25,0,1)
  return np.interp(np.cumsum(r*2**(c/12)),np.arange(len(x)),x,right=0)
DEG={1:0,2:2,3:4,5:7,6:9}
def p(s): # "5," low, "1'" high
  return DEG[int(s[0])]+12*s.count("'")-12*s.count(',')
ML="3:1 3:.5 5:.5 6:.5 1':.5 1':.5 6:.5 | 5:1 5:.5 6:.5 5:2 | 3:1 3:.5 5:.5 6:.5 1':.5 1':.5 6:.5 | 5:1 5:.5 6:.5 5:2 | 5:1 5:1 5:1 3:.5 5:.5 | 6:1 6:1 5:2 | 3:1 2:.5 3:.5 5:1 3:.5 2:.5 | 1:1 1:.5 2:.5 1:2 | 3:.5 2:.5 1:.5 3:.5 2:1.5 3:.5 | 5:1 6:.5 1':.5 5:2 | 2:1 3:.5 5:.5 2:.5 3:.5 1:.5 6,:.5 | 5,:2 6,:1 1:1 | 2:1.5 3:.5 1:.5 2:.5 1:.5 6,:.5 | 5,:4".split('|')
CH=[1,5,1,5,1,6,1,1,1,5,5,5,5,5]
def make(dur,tonic=67,bpm=72,seed=1,out='m.wav'):
  if not SM: load()
  rng=np.random.default_rng(seed); L=np.zeros((int((dur+8)*sr),2)); beat=60/bpm
  def put(t,m,a,**k):
    s=note(m,rng,**k); i=int((t+rng.normal(0,.006))*sr); i=max(0,i); e=min(len(L),i+len(s)); pan=np.clip(.5+(m-67)/60,.25,.75)
    if e>i: L[i:e,0]+=a*s[:e-i]*np.sqrt(1-pan); L[i:e,1]+=a*s[:e-i]*np.sqrt(pan)
  sc=[tonic+12*o+d for o in range(-3,3) for d in(0,2,4,7,9)]
  def gl(t,a,b,d,v): # sweep over the strings
    q=[x for x in sc if min(a,b)<=x<=max(a,b)]; q=q if b>a else q[::-1]
    for i,m in enumerate(q): put(t+d*(i/len(q))**.85,m,v*(.55+.45*i/len(q)))
  def arp(t,c,v,pat=(0,7,12,16)):
    r=tonic+DEG[c]-24; r+=12 if r<40 else 0
    P={1:(0,7,12,16),5:(0,7,12,14),6:(0,7,12,15)}[c]
    for i,x in enumerate(P): put(t+i*beat/2,r+x,v*(1 if i==0 else .6))
  end=dur-4.5; t=.15; gl(t,tonic-17,tonic+12,.9,.5); t+=1.5; verse=0
  while t<end:
    for b,(bar,c) in enumerate(zip(ML,CH)):
      if t>=end: break
      arp(t,c,.5)
      if verse%2==1: arp(t+2*beat,c,.35)
      u=t
      for w in bar.split():
        n,d=w.split(':');d=float(d);m=tonic+p(n)-(12 if verse%3==2 else 0)
        if u>=end: break
        if d>=2 and verse%2==1 and b!=13: # tremolo (yaozhi) on long notes
          k=int(d*beat/.085)
          for j in range(k): put(u+j*.085,m,.34*(.5+.5*np.sin(np.pi*(j+1)/(k+1))))
        else:
          put(u,m,.95 if u==t else .8,bend=2 if (d>=1 and n[0] in'36' and rng.random()<.45) else 0,vib=.18 if d>=1 else 0)
          if verse%2==1 and u==t: put(u,m-12,.45)
          if d>=1 and rng.random()<.22 and verse%2==0: put(u-.07,m+(3 if n[0] in'36' else 2),.35)
        u+=d*beat
      if b in(3,7) : gl(t+3.1*beat,tonic+12,tonic-12,.75*beat,.28)
      t+=4*beat
    if t<end: # interlude
      for c in((1,6,5,1) if verse%2==0 else (6,1,5,6,5,1)):
        if t>=end: break
        arp(t,c,.55);arp(t+2*beat,c,.4)
        for j in range(2):
          put(t+(1+j*2)*beat,tonic+[7,9,12,4][rng.integers(4)],.5,vib=.15)
        t+=4*beat
      gl(t-.9,tonic-12,tonic+12,.8,.35)
    verse+=1
  for i,x in enumerate((-24,-12,-5,0,4,7,12)): put(end+.2+i*.13,tonic+x if tonic+x>=38 else tonic+x+12,.75)
  # small room reverb
  n=int(1.8*sr);ir=np.random.default_rng(9).standard_normal((n,2))*np.exp(-np.arange(n)/sr*3.6)[:,None];ir=ir/np.sqrt((ir**2).sum(0))
  F=1<<int(np.ceil(np.log2(len(L)+n)));wet=np.fft.irfft(np.fft.rfft(L,F,0)*np.fft.rfft(ir,F,0),F,0)[:len(L)]
  f=np.fft.rfftfreq(len(wet),1/sr);wet=np.fft.irfft(np.fft.rfft(wet,axis=0)*(1/(1+(f/4500)**2)*(f>150))[:,None],len(wet),0)
  y=(L+.3*wet)[:int(dur*sr)];k=int(1.2*sr);y[-k:]*=np.linspace(1,0,k)[:,None];y/=abs(y).max()
  w=wave.open(out,'wb');w.setnchannels(2);w.setsampwidth(2);w.setframerate(sr);w.writeframes((y*30000).astype('<i2').tobytes());w.close()
def mix(voice,music,out,extra=None,vi='-15.5'):
  """music sits low under the voice and comes up where nobody speaks"""
  ins=['-i',voice,'-i',music]+(['-i',extra] if extra else [])
  fc=f"[0:a]loudnorm=I={vi}:TP=-1.5:LRA=9,aresample=48000,asplit[v][k];[1:a]loudnorm=I=-24:TP=-3:LRA=11,volume=6dB,aresample=48000[m0];[m0][k]sidechaincompress=threshold=0.03:ratio=2.5:attack=60:release=900[m];"+("[2:a]volume=0.22[f];[v][m][f]amix=inputs=3" if extra else "[v][m]amix=inputs=2")+":normalize=0,alimiter=limit=0.89,aformat=channel_layouts=stereo[a]"
  subprocess.run(['ffmpeg','-y','-loglevel','error']+ins+['-filter_complex',fc,'-map','[a]','-ar','48000',out],check=True)
