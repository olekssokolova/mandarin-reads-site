"""독서한어 (ko/): bring the Korean story pages (ko/hsk-N.html, ko/hsk-N/*.html, lib/ko-N.json) in line with 독서한어's texts, in place.
Copy of sync_texts.py (English). Differences: folder ko/, menus lib/ko-N.json, fields ko / note_ko / title_ko,
word cards show the Hanja reading before the meaning ("hj · gl"), wording "한국인 학습자를 위한 노트" and "자".

  python3 sync_texts_ko.py <app assets/content folder>              dry run: shows what would change
  python3 sync_texts_ko.py <folder> go                              writes: Vietnamese, word cards, notes, punctuation, titles
  python3 sync_texts_ko.py <folder> go --recorded id1 id2 ...       these stories have their NEW recording live: also takes
                                                                 the new Chinese and the new sound timings
A sentence whose spoken words differ from the page stays as it is until its story is named after --recorded,
because the page must match the recording it plays. All such sentences are listed at the end.
"""
import sys,re,glob,json,html
from pathlib import Path
S=str(Path(__file__).resolve().parent.parent)+'/ko/'; L=str(Path(__file__).resolve().parent.parent)+'/lib/'; F=sys.argv[1].rstrip('/')+'/'
go='go' in sys.argv; REC=set(sys.argv[sys.argv.index('--recorded')+1:]) if '--recorded' in sys.argv else set()
esc=lambda s:html.escape(s,quote=True)
rd=lambda p:json.load(open(p,encoding='utf8'))
def short(t):
  m=re.match(r'^.*?\(\d+/\d+\)\s*[:：]\s*(.+)$',t); return m.group(1) if m else t
def words(s): return ''.join(f'<ruby tabindex="0" data-g="{esc((w["hj"]+" · " if w.get("hj") else "")+w.get("gl",""))}">{esc(w["h"])}<rt>{esc(w["py"])}</rt></ruby>' if w.get('py') else f'<span class="p">{esc(w["h"])}</span>' for p in s['phrases'] for w in p['words'])
def starts(t): # same as Ed.starts in reader.py
  wt=t['word_timing']; o=j=0; out=[]
  for x in t['sentences']:
    for p in x['phrases']:
      for w in p['words']:
        while j<len(wt)-1 and wt[j][1]<=o: j+=1
        a,b,c,d=wt[j]
        if w.get('py'): out.append(round((c+(d-c)*max(0,min(1,(o-a)/max(1,b-a))))/10))
        o+=len(w['h'])
  return ','.join(map(str,out)),round(wt[-1][3]/10)
SR=re.compile(r'<div class="s"><p class="zh" lang="zh-Hans">(.*?)</p><p class="en">(.*?)</p></div>',re.S)
spoken=lambda h:re.findall(r'<ruby [^>]*>(.*?)<rt>(.*?)</rt></ruby>',h)
def main():
  T={t['id']:t for t in rd(F+'index.json')['texts']}; wait={}; changed=[]; tdiff=[]
  n=dict(pages=0,sentences=0,cards=0,punctuation=0,notes=0)
  for f in sorted(glob.glob(S+'hsk-?.html')+glob.glob(S+'hsk-?/*.html')):
    h=x=open(f,encoding='utf8',newline='').read(); i=re.search(r'<article id="reader" data-id="([^"]+)"',h)[1]
    t=rd(F+f'texts/{i}.json'); n['pages']+=1; ms=list(SR.finditer(h))
    if len(ms)!=len(t['sentences']) and i not in REC: print('!! number of sentences differs',i); continue
    if i in REC:
      new=''.join(f'<div class="s"><p class="zh" lang="zh-Hans">{words(s)}</p><p class="en">{esc(s["ko"])}</p></div>' for s in t['sentences'])
      st,e=starts(t); x=x[:ms[0].start()]+new+x[ms[-1].end():]
      x=re.sub(r'data-e="\d+" data-w="[\d,]*"',f'data-e="{e}" data-w="{st}"',x,count=1)
      if t.get('audio_key'): x=re.sub(r'(data-a="[^"]*/audio/)[^"]*?(\.m4a")',lambda q:q[1]+t['audio_key']+q[2],x,count=1)
      nn=sum('一'<=c<='鿿' for s in t['sentences'] for q in s['phrases'] for w in q['words'] if w.get('py') for c in w['h'])
      x=re.sub(r'(<p class="sub">.*? · )\d+( 자)',lambda m:m[1]+str(nn)+m[2],x,count=1)
    else:
      for m,s in zip(ms,t['sentences']):
        w=words(s)
        if spoken(m[1])!=spoken(w): wait.setdefault(i,[]).append(s); continue
        new=f'<div class="s"><p class="zh" lang="zh-Hans">{w}</p><p class="en">{esc(s["ko"])}</p></div>'
        if new!=m[0]:
          assert h.count(m[0])==1,(i,m[2]); x=x.replace(m[0],new)
          n['sentences']+=m[2]!=esc(s['ko']); n['punctuation']+=re.findall(r'class="p">(.*?)<',m[1])!=re.findall(r'class="p">(.*?)<',w); n['cards']+=re.findall('data-g="(.*?)"',m[1])!=re.findall('data-g="(.*?)"',w)
    a,b=ms[0][2],SR.search(x)[2]
    if a!=b: x=re.sub(r'(<meta (?:name|property)="(?:og:)?description" content="[^"]*)'+re.escape(a),lambda q:q[1]+b,x)
    nm=re.search(r'(<aside><h3>한국인 학습자를 위한 노트</h3><p>)(.*?)(</p></aside>)',x,re.S); nt=esc(t.get('note_ko') or '')
    if nm and nt and nm[2]!=nt: x=x.replace(nm[0],nm[1]+nt+nm[3]); n['notes']+=1
    elif bool(nm)!=bool(nt): print('!! note only on one side',i)
    if f'<p class="sub">{esc(short(t["title_ko"]))} · ' not in x or f'lang="zh-Hans">{esc(t["title_zh"])}</h' not in x: tdiff.append(i)
    if x!=h:
      changed.append(i)
      if go: open(f,'w',encoding='utf8',newline='').write(x)
  for l in range(1,7):
    p=L+f'ko-{l}.json'; d=rd(p); o=json.dumps(d,ensure_ascii=False,separators=(',',':'))
    for v in d['s'].values():
      for q in v:
        if q[2]!=short(T[q[0]]['title_ko']): print('title',q[0],q[2],'->',short(T[q[0]]['title_ko'])); q[2]=short(T[q[0]]['title_ko'])
    for q in d['m']:
      if q[2]!=T[q[0]]['title_ko']: print('title',q[0],q[2],'->',T[q[0]]['title_ko']); q[2]=T[q[0]]['title_ko']
    s=json.dumps(d,ensure_ascii=False,separators=(',',':'))
    if go and s!=o: open(p,'w',encoding='utf8').write(s)
  print(n,'pages changed:',len(changed)); print(*changed)
  if tdiff: print('!! story title differs, change it by hand (it is also in the menus):',*tdiff)
  print('waiting for a new recording:',len(wait),'stories,',sum(map(len,wait.values())),'sentences:',*wait)
main()
