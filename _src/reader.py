"""Story reader pages: 5 free stories on top, series down the side, audio bar."""
import json,re,hashlib,subprocess,html
from videos import watch
from pathlib import Path
esc=lambda s:html.escape(s,quote=True)
H=Path('/home/claude'); SITE=H/'mandarin-reads-site'
AUD=dict(mr='https://mandarin-reads-content-gate.oleks-sokolova.workers.dev/audio/',ck='https://chitay-kitay-content-gate.oleks-sokolova.workers.dev/audio/',vi='https://doc-hoa-content-gate.oleks-sokolova.workers.dev/audio/',ko='https://dokseo-haneo-audio.oleks-sokolova.workers.dev/audio/')
U=dict(
mr=dict(free='Free stories',ser='Series',serp='The first two episodes are free.',ep='Episode {}',inapp='{} more episodes in the app',play='Play',pause='Pause',speed='Speed',py='Pinyin',tr='Translation',mark='Mark as read',marked='Read',prev='Previous',next='Next',err='The audio did not load. Check your connection and try again.',ttl='{t} ({z}): HSK {n} Chinese story | MandarIN Reads',d='Read “{t}” ({z}) in Chinese, HSK {n}, with audio, pinyin, word meanings and English translation. {s}'),
ck=dict(free='Бесплатные тексты',ser='Серии',serp='Первые два эпизода бесплатные.',ep='Эпизод {}',inapp='Ещё эпизодов в приложении: {}',play='Слушать',pause='Пауза',speed='Скорость',py='Пиньинь',tr='Перевод',mark='Отметить прочитанным',marked='Прочитано',prev='Назад',next='Дальше',err='Аудио не загрузилось. Проверьте соединение и попробуйте ещё раз.',ttl='{t} ({z}): текст на китайском HSK {n} | Читай Китай',d='Текст на китайском «{t}» ({z}), HSK {n}: озвучка, пиньинь, перевод слов и предложений. {s}'),
vi=dict(free='Bài đọc miễn phí',ser='Loạt truyện',serp='Hai tập đầu miễn phí.',ep='Tập {}',inapp='Còn {} tập trong ứng dụng',play='Nghe',pause='Tạm dừng',speed='Tốc độ',py='Pinyin',tr='Bản dịch',mark='Đánh dấu đã đọc',marked='Đã đọc',prev='Bài trước',next='Bài sau',err='Không tải được bài nghe. Hãy kiểm tra kết nối rồi thử lại.',ttl='{t} ({z}): bài đọc tiếng Trung HSK {n} | Đọc Hoa',d='Đọc “{t}” ({z}) bằng tiếng Trung, HSK {n}, có bài nghe, pinyin, âm Hán Việt và bản dịch tiếng Việt. {s}'),
ko=dict(free='무료 글',ser='시리즈',serp='1~2화는 무료입니다.',ep='{}화',inapp='앱에 {}화가 더 있습니다',play='듣기',pause='일시 정지',speed='속도',py='병음',tr='번역',mark='읽음으로 표시',marked='읽음',prev='이전 글',next='다음 글',err='오디오를 불러오지 못했습니다. 연결을 확인하고 다시 시도해 주세요.',ttl='{t} ({z}): HSK {n}급 중국어 읽기 | 독서한어',d='중국어 글 ‘{t}’({z}), HSK {n}급. 듣기, 병음, 한자음, 단어 뜻, 한국어 번역이 함께 있습니다. {s}'))
_h=lambda p:hashlib.md5(p.read_bytes()).hexdigest()
def short(t): # episode title without "Series (n/m): "
  m=re.match(r'^.*?\(\d+/\d+\)\s*[:：]\s*(.+)$',t); return m.group(1) if m else t
# free episodes after the second one that also get a page (they have a video): edition -> series -> episodes
MOREP={'mr':{'firstaid':(3,4,5),'artfamily':(3,4,5)},'ck':{'firstaid':(3,4,5),'artfamily':(3,4,5)}}
# free standalone stories beyond the top five that also get a page (they have a video)
MORES={'mr':{3:['driving']}}
class Ed:
  def fe(s,sid): return (1,2)+MOREP.get(s.key,{}).get(sid,())
  def __init__(s,key,c):
    s.key,s.c,s.k,s.R=key,c,c['k'],H/c['repo']/'assets/content'
    s.T={t['id']:t for t in json.load(open(s.R/'index.json'))['texts']}
    s.eps={}
    for t in s.T.values():
      if t.get('series'): s.eps.setdefault(t['series'],{})[t['episode']]=t
    s.order=[x for x in json.load(open(s.R/'series.json'))['series'] if x['id'] in s.eps]
    s.lv={}
    for n in range(1,7):
      one=[i for i,t in s.T.items() if t['free'] and not t.get('series') and t['level']==n]
      one=list(dict.fromkeys([i for i in c['pick'][n] if i in one]+one)); ser=[x for x in s.order if x['level']==n]
      top=one[:5]
      for x in ser:
        if len(top)<5: top.append(s.eps[x['id']][1]['id'])
      seq=top+[s.eps[x['id']][e]['id'] for x in ser for e in s.fe(x['id'])]+MORES.get(key,{}).get(n,[]); seq=list(dict.fromkeys(seq))
      for i in seq: assert s.T[i]['free'] and s.T[i]['level']==n,(key,i)
      s.lv[n]=dict(top=top,ser=ser,seq=seq)
    s.ids={i for v in s.lv.values() for i in v['seq']}
  def path(s,i):
    n=s.T[i]['level']; return f'hsk-{n}.html' if s.lv[n]['seq'][0]==i else f'hsk-{n}/{i}.html'
  def url(s,i): return '/'+s.c['sub']+s.path(i)
  def img(s,i):
    a=s.R/f'images/{i}.jpg'; m=H/f'mandarin-reads/assets/content/images/{i}.jpg'
    sub='' if s.key=='mr' or (m.exists() and _h(m)==_h(a)) else s.c['sub']
    d=SITE/sub/'img/t'; d.mkdir(parents=True,exist_ok=True)
    if not (d/f'{i}-s.webp').exists():
      subprocess.run(['convert',str(a),'(','+clone','-resize','1000x433^','-gravity','center','-extent','1000x433','-quality','76','-strip','-write',str(d/f'{i}.webp'),'+delete',')','-resize','320x180^','-gravity','center','-extent','320x180','-quality','74','-strip',str(d/f'{i}-s.webp')],check=True)
    return f'/{sub}img/t/{i}'
  def text(s,i): return json.load(open(s.R/f'texts/{i}.json'))
  def starts(s,t):
    wt=t['word_timing']; o=0; j=0; out=[]
    for x in t['sentences']:
      for p in x['phrases']:
        for w in p['words']:
          while j<len(wt)-1 and wt[j][1]<=o: j+=1
          a,b,c,d=wt[j]
          if w.get('py'): out.append(round((c+(d-c)*max(0,min(1,(o-a)/max(1,b-a))))/10))
          o+=len(w['h'])
    return out,round(wt[-1][3]/10)
  def top(s,n,cur):
    o=''
    for i in s.lv[n]['top']:
      t=s.T[i]; o+=f'<a class="fs" data-id="{i}" href="{s.url(i)}"{" aria-current=page" if i==cur else ""}><img src="{s.img(i)}-s.webp" width="320" height="180" alt=""><b lang="zh-Hans">{esc(t["title_zh"])}</b><span>{esc(short(t["title_"+s.k]))}</span></a>'
    return o
  def side(s,n,cur,sname,play):
    u=U[s.key]; o=''
    for x in s.lv[n]['ser']:
      E=s.eps[x['id']]; op=' open' if s.T[cur].get('series')==x['id'] else ''; rest=len(E)-len(s.fe(x["id"]))
      ls=''.join(f'<a data-id="{E[e]["id"]}" href="{s.url(E[e]["id"])}"{" aria-current=page" if E[e]["id"]==cur else ""}><i>{u["ep"].format(e)}</i>{esc(short(E[e]["title_"+s.k]))}</a>' for e in s.fe(x['id']))
      more=u['inapp'].format(rest); more=f'<a class="ap" href="{play}">{more}</a>' if play else f'<span class="ap">{more}</span>'
      o+=f'<details name="ser" data-s="{x["id"]}"{op}><summary><img src="{s.img(E[1]["id"])}-s.webp" width="320" height="180" loading="lazy" alt=""><span><b lang="zh-Hans">{esc(x["title_zh"])}</b>{esc(sname(s.c,x))}</span></summary>{ls}{more}</details>'
    return f'<nav class="side" id="series" aria-label="{u["ser"]}"><h2>{u["ser"]}</h2><p>{u["serp"]}</p><div class="sl">{o}</div></nav>' if o else ''
  def reader(s,i,words,h):
    c,u,k=s.c,U[s.key],s.k; t=s.text(i); n=t['level']; seq=s.lv[n]['seq']; p=seq.index(i)
    st,end=s.starts(t); key=t.get('audio_key') or i
    nn=sum(1 for x in t['sentences'] for q in x['phrases'] for w in q['words'] if w.get('py') for ch in w['h'] if '一'<=ch<='鿿')
    par=''
    if t.get('series') or s.T[i].get('series'):
      sid=s.T[i]['series']; par=f'<p class="ser">{esc(next(x for x in s.order if x["id"]==sid)["title_zh"])} · {u["ep"].format(s.T[i]["episode"])}</p>'
    nav=(f'<a rel="prev" href="{s.url(seq[p-1])}">← {u["prev"]}</a>' if p else '<span></span>')+(f'<a rel="next" href="{s.url(seq[p+1])}">{u["next"]} →</a>' if p<len(seq)-1 else '<span></span>')
    nt=t.get('note_'+k); nt=f'<aside><h3>{c["note"]}</h3><p>{esc(nt)}</p></aside>' if nt else ''
    return f'''<article id="reader" data-id="{i}" data-a="{AUD[s.key]}{key}.m4a" data-e="{end}" data-w="{','.join(map(str,st))}"><img class="cover" src="{s.img(i)}.webp" width="1000" height="433" alt="">{par}<{h} class="tt" lang="zh-Hans">{esc(t['title_zh'])}</{h}><p class="sub">{esc(short(t['title_'+k]))} · {nn} {c['chars']}</p>{watch(s.key,i)}
'''+''.join(f'<div class="s"><p class="zh" lang="zh-Hans">{words(x,c)}</p><p class="en">{esc(x[k])}</p></div>' for x in t['sentences'])+f'''{nt}<p class="done"><button type="button" id="mark" aria-pressed="false" data-a="{u['mark']}" data-b="{u['marked']}">{u['mark']}</button></p><nav class="pn">{nav}</nav></article>'''
  def bar(s,i):
    u=U[s.key]; t=s.T[i]
    return f'''<div class="bar" id="bar"><div class="pg"><i></i></div><div class="w"><p class="bt"><b lang="zh-Hans">{esc(t['title_zh'])}</b><span>HSK {t['level']}</span></p><div class="bc"><button type="button" id="spd" aria-label="{u['speed']}">1×</button><button type="button" id="play" data-a="{u['play']}" data-b="{u['pause']}" aria-label="{u['play']}"><svg viewBox="0 0 24 24" aria-hidden="true"><path class="pl" d="M8 5v14l11-7z"/><path class="ps" d="M7 5h4v14H7zM13 5h4v14h-4z"/></svg></button><span id="tm">0:00</span></div><div class="br"><button type="button" id="py" aria-pressed="true">{u['py']}</button><button type="button" id="tr" aria-pressed="false">{u['tr']}</button></div></div><p class="er" role="alert" hidden>{u['err']}</p></div>'''

  def lib(s,n):
    ser={x['id']:[[t['id'],e,short(t['title_'+s.k])] for e,t in sorted(s.eps[x['id']].items()) if not t['free']] for x in s.lv[n]['ser']}
    return dict(s=ser,m=[[i,t['title_zh'],t['title_'+s.k]] for i,t in s.T.items() if t['level']==n and not t.get('series') and not t['free']])
