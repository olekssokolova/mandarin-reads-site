import glob,json,re,subprocess,html
from pathlib import Path
SITE=Path('/home/claude/mandarin-reads-site')
MR='cooking quarrel01 quarrel02 firstaid01 firstaid02 soundtales01 soundtales02 wakeup01 wakeup02 animalminds01 animalminds02 sports01 sports02'.split()
CK='soundtales02 cooking quarrel01 firstaid01 animalminds01 soundtales01 firstaid02 sports01 quarrel02 animalminds02 wakeup01 sports02 wakeup02'.split()
TT=dict(mr={'cooking':'Salt or sugar?','quarrel02':'How to start a fight in Chinese','firstaid02':'Oil on fire? Never use water!','sports01':'Where did football begin?'},ck={'soundtales02':'Почему кошка гоняется за крысой?','cooking':'Соль или сахар?','firstaid01':'Куда звонить в Китае?','quarrel02':'Как завязать драку по-китайски','firstaid02':'Горит масло? Только не вода!','sports01':'Где родился футбол?','wakeup01':'Каждый вечер — история'})
VI='soundtales02 cooking quarrel01 firstaid01 animalminds01 soundtales01 firstaid02 sports01 quarrel02 animalminds02 wakeup01 sports02 wakeup02'.split()
W=dict(vi=('Xem truyện trong một phút','Video ngắn có giọng đọc chậm, pinyin và bản dịch tiếng Việt. Sau đó đọc cả truyện miễn phí ngay tại đây.','Đọc truyện','Phát video'),mr=('Watch a story in a minute','Short videos with slow audio, pinyin and English. Then read the whole story here for free.','Read the story','Play video'),ck=('Истории за минуту: смотрите и слушайте','Короткие видео с медленной озвучкой, пиньинем и переводом. А потом прочитайте всю историю здесь бесплатно.','Читать историю','Смотреть видео'))
def items(key):
  if key=='vi':
    return [(i,None,'Muối hay đường?' if i=='cooking' else json.load(open(f'/home/claude/short/vi/{i}.json'))['hook']) for i in VI]
  p,ids=('MR',MR) if key=='mr' else ('CK',CK); o=[]
  for n,i in enumerate(ids,1):
    f=[x for x in glob.glob(f'/home/claude/{p} Short {n:02d} *.mp4')]; assert len(f)==1,(n,f)
    o.append((i,f[0],TT[key].get(i) or re.sub(r'^.*Short \d\d (.*)\.mp4$',r'\1',f[0])))
  return o
def build():
  for key in('mr','ck','vi'):
    d=SITE/'video'/key; d.mkdir(parents=True,exist_ok=True)
    for i,f,t in items(key):
      snd=[]
      if key=='vi':
        f=f'/home/claude/short/vi/{i}_hi.mp4'; snd=['-i','/home/claude/short/'+('mix.wav' if i=='cooking' else f'v/{i}_mix.wav'),'-map','0:v','-map','1:a','-shortest']
      if not (d/f'{i}.mp4').exists():
        subprocess.run(['ffmpeg','-v','error','-y','-i',f,*snd,'-vf','scale=720:1280','-c:v','libx264','-profile:v','high','-preset','fast','-crf','27','-pix_fmt','yuv420p','-c:a','aac','-b:a','80k','-movflags','+faststart',str(d/f'{i}.mp4')],check=True)
        subprocess.run(['ffmpeg','-v','error','-y','-ss','3','-i',f,'-frames:v','1','-vf','scale=360:640','-q:v','5',str(d/f'{i}.jpg')],check=True)
def panel(key,ed):
  """list of videos beside the phone on the home page"""
  if key not in W: return ''
  h,p,rd,pl=W[key]; e=lambda s:html.escape(s,quote=True)
  c=''.join(f'<li><button type="button" class="vc" data-v="/video/{key}/{i}.mp4" data-p="/video/{key}/{i}.jpg" aria-label="{e(pl)}: {e(t)}"><span class="vt"><img src="/video/{key}/{i}.jpg" width="360" height="640" alt=""></span><b>{e(t)}</b></button><p>HSK {ed.T[i]["level"]} · <a href="{ed.url(i)}">{rd}</a></p></li>' for i,f,t in items(key))
  return f'<section class="vpan" id="watch" aria-label="{e(h)}"><h2>{h}</h2><ul tabindex="0">{c}</ul></section>'
if __name__=='__main__': build()
