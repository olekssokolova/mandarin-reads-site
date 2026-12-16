import gz,subprocess,glob,os
from meta_ru import R,name
du=lambda f,s='v':float(subprocess.run(['ffprobe','-v','error','-select_streams',s,'-show_entries','stream=duration','-of','csv=p=0',f],capture_output=True,text=True).stdout.split()[0])
O='/mnt/user-data/outputs/ck_guzheng';os.makedirs(O,exist_ok=True)
J=[]
for n,(i,f,*_) in enumerate(R,1):
  if n>10: J.append((name(n,f),f'v/{i}_voice.wav',None,f'ru/{i}_hi.mp4','-15',f'ru/{i}_up.mp4'))
B=['','oldjobs01','oldjobs02','tea','modernzen01','redchamber01','tales01','modernzen02','redchamber02','tales02']
for n in range(1,10):
  f=glob.glob(f'/mnt/user-data/outputs/long*/CK Long 0{n}*.mp4')[0]
  J.append((os.path.basename(f),'L/voice.wav' if n==1 else f'B/{B[n]}_v.wav','L/fx.wav' if n==1 else None,f,'-15.5',None))
for q,(nm,v,fx,vid,vi,up) in enumerate(J):
  D=du(vid);key=[67,65,69,64,66,68][q%6];bpm=[76,72,80,68,70,74][(q*5+1)%6]
  gz.make(D,key,bpm,q+2,'/tmp/g_m.wav');gz.mix(v,'/tmp/g_m.wav','/tmp/g_mix.wav',fx,vi)
  def mux(vv,o,b): subprocess.run(['ffmpeg','-y','-loglevel','error','-i',vv,'-i','/tmp/g_mix.wav','-map','0:v','-map','1:a','-c:v','copy','-c:a','aac','-b:a',b,'-t',str(D),'-movflags','+faststart',o],check=True)
  o=f'{O}/{nm}';mux(vid,o,'192k')
  if up: mux(up,'/home/claude/'+nm,'96k')
  r=subprocess.run(['ffmpeg','-hide_banner','-i',o,'-af','ebur128=peak=true','-f','null','-'],capture_output=True,text=True).stderr.split('Summary:')[1].split()
  print(nm,key,bpm,'v',round(D,2),'a',round(du(o,'a'),2),'voice',round(du(v,'a'),2),'I',r[r.index('I:')+1],'peak',r[r.index('Peak:')+1],round(os.path.getsize(o)/1e6,1),'MB',round(os.path.getsize('/home/claude/'+nm)/1e6,2) if up else '',flush=True)
