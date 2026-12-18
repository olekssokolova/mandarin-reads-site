from datetime import datetime,timezone
import glob,json,re,subprocess,html
from pathlib import Path
SITE=Path('/home/claude/mandarin-reads-site')
MR='cooking quarrel01 quarrel02 firstaid01 firstaid02 soundtales01 soundtales02 wakeup01 wakeup02 animalminds01 animalminds02 sports01 sports02 journey01 idioms01 firstaid03 modernslang01 mythdetective01 xiaoming01 chengyu_spear4 oddjobs01 mythancient01 idioms02 wechat journey02 riddles02 games01 midautumn modernslang02 campus firstaid04 mythancient02 famoususy3 classics01 oddjobs02 mythdetective02 xiaoming02 games02 artfamily02 firstaid05 kidrhymes01 classics02 riddles01'.split()
CK='soundtales02 cooking quarrel01 firstaid01 animalminds01 soundtales01 firstaid02 sports01 quarrel02 animalminds02 wakeup01 sports02 wakeup02 journey01 idioms01 firstaid03 modernslang01 mythdetective01 xiaoming01 chengyu_spear4 oddjobs01 mythancient01 idioms02 wechat journey02 riddles02 games01 midautumn modernslang02 campus firstaid04 mythancient02 famoususy3 classics01 oddjobs02 mythdetective02 xiaoming02 games02 artfamily02 firstaid05 kidrhymes01 classics02 riddles01'.split()
TT=dict(mr={'cooking':'Salt or sugar?','quarrel02':'How to start a fight in Chinese','firstaid02':'Oil on fire? Never use water!','sports01':'Where did football begin?','firstaid03':"Earthquake: don't run!",'modernslang01':'What is 996?','xiaoming01':"Xiao Ming's first laundry",'mythancient01':'Who shot nine suns?','riddles02':'A person + a tree = ?','midautumn':'The piece nobody took','firstaid04':'Chest pain: never drive','artfamily02':'Why leave half the paper empty?','kidrhymes01':'You clap one, I clap one','riddles01':'Can you guess this character?'},ck={'soundtales02':'Почему кошка гоняется за крысой?','cooking':'Соль или сахар?','firstaid01':'Куда звонить в Китае?','quarrel02':'Как завязать драку по-китайски','firstaid02':'Горит масло? Только не вода!','sports01':'Где родился футбол?','wakeup01':'Каждый вечер — история','firstaid03':'Землетрясение: не беги!','modernslang01':'Что такое 996?','mythancient01':'Кто сбил девять солнц?','riddles02':'Человек + дерево = ?','firstaid04':'Боль в груди: не за руль!','artfamily02':'Зачем оставлять лист пустым?','riddles01':'Угадаешь этот иероглиф?'})
VI='soundtales02 cooking quarrel01 firstaid01 animalminds01 soundtales01 firstaid02 sports01 quarrel02 animalminds02 wakeup01 sports02 wakeup02'.split()
KO=[i for i in VI if i[:6]!='sports']
W=dict(ko=('1분 이야기 영상','천천히 읽어 주는 음성과 병음, 한국어 번역이 있는 짧은 영상입니다.','이야기 읽기','영상 재생'),vi=('Xem truyện trong một phút','Video ngắn có giọng đọc chậm, pinyin và bản dịch tiếng Việt. Sau đó đọc cả truyện miễn phí ngay tại đây.','Đọc truyện','Phát video'),mr=('Watch a story in a minute','Short videos with slow audio, pinyin and English. Then read the whole story here for free.','Read story','Play video'),ck=('Истории за минуту: смотрите и слушайте','Короткие видео с медленной озвучкой, пиньинем и переводом. А потом прочитайте всю историю здесь бесплатно.','Читать','Смотреть видео'))
# YouTube Shorts already published: add an id here and the link appears
YT=dict(mr=dict(wakeup01='rIKqQJaIhj0',soundtales02='oVpR3FamKrs',soundtales01='1OiylyYh0v0',firstaid02='UHEDCFQtf9g',firstaid01='rqqYqDbvmLQ',quarrel02='N5mOTubl6x0',quarrel01='7Tu0mMfvnbk',cooking='kbkI_SfRt0o',wakeup02='akCz6zfC6CU',animalminds01='rvotavTO9qI',animalminds02='LjiiOU4lAHw',sports01='p-8P8l0qgV8',sports02='9Zd5MvWEfII',journey01='4teM-oUJbt4',idioms01='txoq2Yyk4gU',firstaid03='xNWxgrQbEkY',modernslang01='3mRa0j5pQWY',mythdetective01='UlDKRxY7oXM',xiaoming01='cMBIwPRs090',chengyu_spear4='PdOzjYalz9c',oddjobs01='5TIg3XSAivY',mythancient01='Egj122s_INw',idioms02='FipeeSXkx4o',wechat='TO1rlj8JjOQ',journey02='NSt-fS1LKr0',riddles02='ARLMQRE3Zw0',games01='uHgHCXgU0vk',midautumn='yajKaD25TnM',modernslang02='3wvXqCO0Gx8',campus='-XhteC3F7A8',firstaid04='1dkZAIP_r1Y',mythancient02='JuhcxK1KENs',famoususy3='LtHfpSZ6rBU',classics01='FxqtaVpEI7c',oddjobs02='3diLT1wluZ8',mythdetective02='d0VDCWpJaz0',xiaoming02='Au24BwTOwoE',games02='qqeemKGr9q4',artfamily02='U2CVurnrrkc',firstaid05='CM8Swd6f1dI',kidrhymes01='LJMToYWSUL0',classics02='uVcUg35bhN0',riddles01='G0jCgesKEX8'),
 ck=dict(soundtales02='LoDM20TP-Lc',cooking='qmaPBiFpYRA',quarrel01='jl6z0wrmJKo',firstaid01='AEk5EEsGeAI',animalminds01='28uPanT7Nr0',soundtales01='bRhD17xcncs',firstaid02='uS-M8wMAsO0',sports01='NnKlcqNtM9Y',quarrel02='JzrpYO0EZx4',animalminds02='6J8Vo6y5k5U',wakeup01='J2q75PAm2fU',sports02='-80GihaR3d4',wakeup02='_ogq_gDhJ3w',journey01='MxdJY7Q6RCA',idioms01='q9pJ3uptKwQ',firstaid03='J3nsKKdNF48',modernslang01='XIIz5Fhkd-A',mythdetective01='0wzHE7B0liw',xiaoming01='5ZNLDNJPeq0',chengyu_spear4='cmp9EFfdCZs',oddjobs01='2hIbcuZT9LA',mythancient01='of3ZoHQzHV4',idioms02='aQB8HbTMJf8',wechat='tJTBrrV_2Yk',journey02='i4_wxJu19EE',riddles02='ThqLpdLNUxE',games01='Y5U73D3uGiY',midautumn='7l-m0Y1TEhs',modernslang02='P19O7ER5tYw',campus='hW0hUYI7Asg',firstaid04='4zUReTBbVts',mythancient02='9jm9g16q2Lw',famoususy3='0rs0JRfosbk',classics01='XOqROgaE42U',oddjobs02='rqZQvsDNn_c',mythdetective02='jS8_P1J_HCI',xiaoming02='GgzA0xnIN8A',games02='VsEkCkm12Tk',artfamily02='TcPuT8hrxhc',firstaid05='3apAbWvseXY',kidrhymes01='RXkouOWBw7o',classics02='rTg6hTO7pcM',riddles01='RInYk7DicoM'))
# long YouTube videos: (story id, YouTube id, title, thumbnail file)
LONG=dict(mr=[('oldjobs01','iSXaUjw1WeM','The Corpse Driver'),('oldjobs02','Kju9W1Hr3dg','The Night Watchman'),('tea01','ru_tDcVFMBA',"The Tea Master's Student"),('modernzen01','I9kJlisx7oY','What is the sound of one hand?'),('redchamber01','9nKdggC0oVY','The Stone and the Flower'),('tales01','yfDxiUJ9VRw','Fairy tale or myth?'),('modernzen02','Bizitgnxj8U',"Bodhidharma: \"I don't know\""),('redchamber02','OfKXKPSw9ss','Daiyu arrives at the Jia mansion'),('tales02','5UiaaimxGz0','Every fairy tale has 31 parts')],
 ck=[('oldjobs01','c16wm-w1xC0','Погонщик мертвецов'),('oldjobs02','3knzC_Dw49k','Ночной сторож'),('tea01','F1q52x7dPUU','Ученик чайного мастера'),('modernzen01','W2WnT1Mzg4k','Как звучит одна ладонь?'),('redchamber01','KKEOmb3FQVA','Камень и цветок'),('tales01','TsEwfTD6QPA','Сказка или миф?'),('modernzen02','l91hysIxMZo','Бодхидхарма: «Не знаю»'),('redchamber02','fWa4G2lXPyw','Дайюй приезжает в дом Цзя'),('tales02','6JBY0w9GJSQ','В любой сказке 31 деталь')])
# release time of Shorts 24-43 (same minute as on YouTube); until then the entry stays hidden, site.js shows it
_N=MR[23:]
_D=[(18,20),(18,23),(19,20),(19,23)]+[(d,h) for d in range(20,25) for h in (16,20,23)]+[(31,20)]
DUE={i:f'2026-12-{d:02d}T{h:02d}:00:00+08:00' for i,(d,h) in zip(_N,_D)}
def due(i):
  if i not in DUE or datetime.fromisoformat(DUE[i])<=datetime.now(timezone.utc): return ''
  return f' hidden data-d="{DUE[i]}"'
YTT=dict(mr='Watch on YouTube',ck='Смотреть на YouTube',vi='Xem trên YouTube',ko='YouTube에서 보기')
# batch 5 (Shorts 44-63 and the full-length story videos): ids, release times, titles
B5=json.load(open('/home/claude/sites/_b5.json')) if Path('/home/claude/sites/_b5.json').exists() else None
if B5:
  MR+=B5['order'];CK+=B5['order']
  for k in('mr','ck'):
    TT[k].update(B5['tt'][k]);YT[k].update(B5['yt'][k]);LONG[k]+=[tuple(x) for x in B5['long'][k]]
  DUE.update({i:t+':00+08:00' for i,t in B5['due'].items()})
LDUE={v:t+':00+08:00' for k in(B5['ldue'] if B5 else {}) for v,t in [(k,B5['ldue'][k])]} if B5 else {}
def ldue(v):
  if v not in LDUE or datetime.fromisoformat(LDUE[v])<=datetime.now(timezone.utc): return ''
  return f' hidden data-d="{LDUE[v]}"'
def surl(ed,i): return ed.url(i) if i in ed.ids else '/'+ed.c['sub']+f"hsk-{ed.T[i]['level']}.html"
def items(key):
  if key in('vi','ko'):
    return [(i,None,dict(vi='Muối hay đường?',ko='소금? 설탕?')[key] if i=='cooking' else json.load(open(f'/home/claude/short/{key}/{i}.json'))['hook']) for i in dict(vi=VI,ko=KO)[key]]
  p,ids=('MR',MR) if key=='mr' else ('CK',CK); o=[]
  for n,i in enumerate(ids,1):
    f=[x for x in glob.glob(f'/home/claude/{p} Short {n:02d} *.mp4')]; assert len(f)==1,(n,f)
    o.append((i,f[0],TT[key].get(i) or re.sub(r'^.*Short \d\d (.*)\.mp4$',r'\1',f[0])))
  return o
def build():
  for key in('mr','ck','vi','ko'):
    d=SITE/'video'/key; d.mkdir(parents=True,exist_ok=True)
    for i,f,t in items(key):
      snd=[]
      if key in('vi','ko'):
        f=f'/home/claude/short/{key}/{i}_hi.mp4'; snd=['-i','/home/claude/short/'+('mix.wav' if i=='cooking' else f'v/{i}_mix.wav'),'-map','0:v','-map','1:a','-shortest']
      if not (d/f'{i}.mp4').exists():
        subprocess.run(['ffmpeg','-v','error','-y','-i',f,*snd,'-vf','scale=720:1280','-c:v','libx264','-profile:v','high','-preset','fast','-crf','27','-pix_fmt','yuv420p','-c:a','aac','-b:a','80k','-movflags','+faststart',str(d/f'{i}.mp4')],check=True)
        subprocess.run(['ffmpeg','-v','error','-y','-ss','3','-i',f,'-frames:v','1','-vf','scale=360:640','-q:v','5',str(d/f'{i}.jpg')],check=True)
# the top 5 apps video, first in the list: it opens the app list page
TOP={'mr': ('/best-apps-to-learn-chinese.html#video', 'Top 5 apps to learn Chinese', 'Video and full list'), 'ck': ('/ru/prilozheniya-dlya-izucheniya-kitayskogo.html#video', 'Топ-5 приложений для китайского', 'Видео и весь список')}
def top(k):
  if k not in TOP: return ''
  u,t,r=TOP[k]; return f'<li class="vl"><a class="vc" href="{u}"><span class="vt"><img src="/video/{k}/top5-apps-s.jpg" width="320" height="180" alt=""></span><b>{t}</b></a><p><a href="{u}">{r}</a></p></li>'
def panel(key,ed):
  """list of videos beside the phone on the home page"""
  if key not in W: return ''
  h,p,rd,pl=W[key]; e=lambda s:html.escape(s,quote=True)
  y=YT.get(key,{}); u=lambda i:f'https://www.youtube.com/shorts/{y[i]}'
  c=top(key)+''.join(f'<li{due(i) if key in ("mr","ck") else ""}><button type="button" class="vc" data-v="/video/{key}/{i}.mp4" data-p="/video/{key}/{i}.jpg"'+(f' data-y="{u(i)}" data-yt="{YTT[key]}"' if i in y else '')+f' aria-label="{e(pl)}: {e(t)}"><span class="vt"><img src="/video/{key}/{i}.jpg" width="360" height="640" alt=""></span><b>{e(t)}</b></button><p>HSK {ed.T[i]["level"]} · <a href="{ed.url(i)}">{rd}</a>'+(f' · <a href="{u(i)}" target="_blank" rel="noopener" aria-label="{YTT[key]}: {e(t)}">YouTube</a>' if i in y else '')+'</p></li>' for i,f,t in (items(key)[:22:-1]+items(key)[13:23]+items(key)[:13] if key in('mr','ck') else items(key)))
  c+=''.join(f'<li class="vl"{ldue(v)}><a class="vc" href="https://youtu.be/{v}" target="_blank" rel="noopener" aria-label="{YTT[key]}: {e(t)}"><span class="vt"><img src="/video/{key}/long{n}.jpg" width="320" height="180" loading="lazy" alt=""></span><b>{e(t)}</b></a><p>HSK {ed.T[i]["level"]} · <a href="{surl(ed,i)}">{rd}</a> · <a href="https://youtu.be/{v}" target="_blank" rel="noopener" aria-label="{YTT[key]}: {e(t)}">YouTube</a></p></li>' for n,(i,v,t) in enumerate(LONG.get(key,[]),1))
  return f'<section class="vpan" id="watch" aria-label="{e(h)}"><h2>{h}</h2><ul tabindex="0">{c}</ul></section>'
LW=dict(mr='Full video with key words',ck='Полное видео с ключевыми словами',vi='Video đầy đủ',ko='전체 영상')
WA=dict(mr='Watch the one-minute video',ck='Видео за минуту',vi='Xem video một phút',ko='1분 영상 보기')
_IT={}
def watch(key,i):
  """button with the story's short video, on the story page"""
  if key not in _IT: _IT[key]={x[0]:x[2] for x in items(key)}
  if i not in _IT[key]: return ''
  e=lambda s:html.escape(s,quote=True); t=_IT[key][i]; v=YT.get(key,{}).get(i); y=f'https://www.youtube.com/shorts/{v}'
  return f'<p class="wv"{due(i) if key in ("mr","ck") else ""}><button type="button" class="vc" data-v="/video/{key}/{i}.mp4" data-p="/video/{key}/{i}.jpg"'+(f' data-y="{y}" data-yt="{YTT[key]}"' if v else '')+f' aria-label="{W[key][3]}: {e(t)}"><img src="/video/{key}/{i}.jpg" width="360" height="640" loading="lazy" alt=""><span>▶ {WA[key]}</span></button>'+(f'<a href="{y}" target="_blank" rel="noopener">YouTube</a>' if v else '')+''.join(f'<a href="https://youtu.be/{lv}" target="_blank" rel="noopener"{ldue(lv)}>{LW[key]}</a>' for li,lv,lt in LONG.get(key,[]) if li==i or (B5 and i in B5['lin'].get(lv,[])))+'</p>'
if __name__=='__main__': build()
