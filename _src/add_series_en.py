"""Adds a NEW series of the app to the English section, in place (no gen.py run needed).

  python3 _src/add_series_en.py <app assets/content folder> <series id>

Makes the pages of its free episodes 1-2, their pictures, the entry in the series menu of every page of the level, the list for
subscribers (lib/mr-N.json) and the sitemap lines. Can be run again. Then run courses_en.py <app repo>.
Texts without a recording (no word_timing) get data-e="1": site.js hides the player for them. After the recording is live, run
this script again: the pages then get the real timings.
"""
import sys, re, json, html, subprocess, datetime
from pathlib import Path
S = Path(__file__).resolve().parent.parent; C = Path(sys.argv[1]); sid = sys.argv[2]
esc = lambda s: html.escape(s, quote=True)
rd = lambda p: json.loads(Path(p).read_text(encoding='utf8'))
GATE = 'https://mandarin-reads-content-gate.oleks-sokolova.workers.dev/audio/'; B = 'https://mandarinreads.com/'
short = lambda t: (re.match(r'^.*?\(\d+/\d+\)\s*[:：]\s*(.+)$', t) or [0, t])[1]
ser = next(x for x in rd(C/'series.json')['series'] if x['id'] == sid); n = ser['level']
T = {t['id']: t for t in rd(C/'index.json')['texts']}
eps = sorted((t for t in T.values() if t.get('series') == sid), key=lambda t: t['episode'])
free = [t for t in eps if t['free']]; assert [t['episode'] for t in free] == [1, 2]
name = ser['title_en'].split(':')[0].strip()

def words(s): return ''.join(f'<ruby tabindex="0" data-g="{esc(w.get("gl", ""))}">{esc(w["h"])}<rt>{esc(w["py"])}</rt></ruby>' if w.get('py') else f'<span class="p">{esc(w["h"])}</span>' for p in s['phrases'] for w in p['words'])
def starts(t):
    wt = t.get('word_timing') or [[0, 1, 0, 0]]; o = j = 0; out = []
    for x in t['sentences']:
        for p in x['phrases']:
            for w in p['words']:
                while j < len(wt)-1 and wt[j][1] <= o: j += 1
                a, b, c, d = wt[j]
                if w.get('py'): out.append(round((c+(d-c)*max(0, min(1, (o-a)/max(1, b-a))))/10))
                o += len(w['h'])
    return ','.join(map(str, out)), round(wt[-1][3]/10) or 1

for t in free:
    i = t['id']; d = S/'img/t'
    subprocess.run(['convert', str(C/f'images/{i}.jpg'), '(', '+clone', '-resize', '1000x433^', '-gravity', 'center', '-extent', '1000x433', '-quality', '76', '-strip', '-write', str(d/f'{i}.webp'), '+delete', ')', '-resize', '320x180^', '-gravity', 'center', '-extent', '320x180', '-quality', '74', '-strip', str(d/f'{i}-s.webp')], check=True)

pages = [S/f'hsk-{n}.html', *sorted((S/f'hsk-{n}').glob('*.html'))]
play = re.search(r'<a class="ap" href="([^"]+)"', pages[0].read_text(encoding='utf8'))[1]
menu = (f'<details name="ser" data-s="{sid}"><summary><img src="/img/t/{free[0]["id"]}-s.webp" width="320" height="180" loading="lazy" alt=""><span><b lang="zh-Hans">{esc(ser["title_zh"])}</b>{esc(name)}</span></summary>'
        + ''.join(f'<a data-id="{t["id"]}" href="/hsk-{n}/{t["id"]}.html"><i>Episode {t["episode"]}</i>{esc(short(t["title_en"]))}</a>' for t in free)
        + f'<a class="ap" href="{play}">{len(eps)-2} more episodes in the app</a></details>')
last = None
for f in pages:
    s = f.read_text(encoding='utf8')
    if f.stem in {t['id'] for t in free}: continue
    s = re.sub(rf'<details name="ser" data-s="{sid}".*?</details>', '', s, flags=re.S)
    s, k = re.subn(r'(<nav class="side" id="series".*?)(</div></nav>)', lambda m: m[1]+menu+m[2], s, count=1, flags=re.S); assert k == 1, f
    s = re.sub(r'/site\.js\?v=\d+', '/site.js?v=57', s)
    nx = f'<a rel="next" href="/hsk-{n}/{free[0]["id"]}.html">Next →</a>'
    if '<a rel="next"' not in s: s = re.sub(r'(<nav class="pn">.*?)<span></span></nav>', lambda m: m[1]+nx+'</nav>', s, count=1); last = f
    elif nx in s: last = f
    f.write_text(s, encoding='utf8')
assert last, 'no last page'
base = last.read_text(encoding='utf8'); lid = re.search(r'<article id="reader" data-id="([^"]+)"', base)[1]; print('template', last.name)
for q, t in enumerate(free):
    i = t['id']; x = rd(C/f'texts/{i}.json'); p = f'hsk-{n}/{i}.html'; en = short(t['title_en']); st, e = starts(x)
    nn = sum('一' <= c <= '鿿' for a in x['sentences'] for b in a['phrases'] for w in b['words'] if w.get('py') for c in w['h'])
    prev = f'/hsk-{n}/{lid}.html' if q == 0 else f'/hsk-{n}/{free[q-1]["id"]}.html'
    nxt = f'<a rel="next" href="/hsk-{n}/{free[q+1]["id"]}.html">Next →</a>' if q+1 < len(free) else '<span></span>'
    art = (f'<article id="reader" data-id="{i}" data-a="{GATE}{x.get("audio_key") or i}.m4a" data-e="{e}" data-w="{st}"><img class="cover" src="/img/t/{i}.webp" width="1000" height="433" alt="">'
           f'<p class="ser">{esc(ser["title_zh"])} · Episode {t["episode"]}</p><h1 class="tt" lang="zh-Hans">{esc(x["title_zh"])}</h1><p class="sub">{esc(en)} · {nn} characters</p>\n'
           + ''.join(f'<div class="s"><p class="zh" lang="zh-Hans">{words(a)}</p><p class="en">{esc(a["en"])}</p></div>' for a in x['sentences'])
           + f'<aside><h3>Language note</h3><p>{esc(x["note_en"])}</p></aside><p class="done"><button type="button" id="mark" aria-pressed="false" data-a="Mark as read" data-b="Read">Mark as read</button></p><nav class="pn"><a rel="prev" href="{prev}">← Previous</a>{nxt}</nav></article>')
    s = re.sub(r'<article id="reader".*?</article>', lambda m: art, base, count=1, flags=re.S)
    ttl = esc(f'{en} ({x["title_zh"]}): HSK {n} Chinese story | MandarIN Reads')
    dsc = esc(f'Read “{en}” ({x["title_zh"]}) in Chinese, HSK {n}, with '+('audio, ' if e > 1 else '')+f'pinyin, word meanings and English translation. {x["sentences"][0]["en"]}')
    s = re.sub(r'<title>.*?</title>', lambda m: f'<title>{ttl}</title>', s)
    s = re.sub(r'(<meta property="og:title" content=")[^"]*', lambda m: m[1]+ttl, s)
    s = re.sub(r'(<meta (?:name|property)="(?:og:)?description" content=")[^"]*', lambda m: m[1]+dsc, s)
    s = re.sub(r'(<link rel="canonical" href=")[^"]*', lambda m: m[1]+B+p, s)
    s = re.sub(r'(<meta property="og:url" content=")[^"]*', lambda m: m[1]+B+p, s)
    s = re.sub(r'(<link rel="alternate" [^>]*>\s*)+', lambda m: f'<link rel="alternate" hreflang="en" href="{B}{p}">\n<link rel="alternate" hreflang="x-default" href="{B}{p}">\n', s, count=1)
    ld = json.loads(re.search(r'<script type="application/ld\+json">(.*?)</script>', s, re.S)[1]); ld['name'] = x['title_zh']; ld['url'] = B+p
    s = re.sub(r'(<script type="application/ld\+json">).*?(</script>)', lambda m: m[1]+json.dumps(ld, ensure_ascii=False)+m[2], s, count=1, flags=re.S)
    def tabs(m):
        return re.sub(r'href="/((?:ru|vi|ko)/)?hsk-\d/[^"]+"', lambda h: f'href="/{h[1]}hsk-{n}.html"' if h[1] else f'href="/{p}"', m[0])
    s = re.sub(r'<nav class="tabs".*?</nav>', tabs, s, count=1, flags=re.S)
    s = re.sub(r'(<p class="bt"><b lang="zh-Hans">).*?(</b>)', lambda m: m[1]+esc(x['title_zh'])+m[2], s, count=1)
    side = re.search(r'<nav class="side".*?</nav>', s, re.S)[0]
    new = side.replace(' open>', '>').replace(' aria-current=page', '').replace(f'data-s="{sid}">', f'data-s="{sid}" open>').replace(f'<a data-id="{i}" href="/{p}">', f'<a data-id="{i}" href="/{p}" aria-current=page>')
    s = s.replace(side, new)
    f = S/p; f.write_text(s, encoding='utf8')
    left = [k for k in (lid, ) if s.replace(f'href="/hsk-{n}/{lid}.html"', '').replace(f'data-id="{lid}"', '').count(k)]
    print(p, len(s), 'template id left:', left)
l = S/f'lib/mr-{n}.json'; d = rd(l); d['s'][sid] = [[t['id'], t['episode'], short(t['title_en'])] for t in eps if not t['free']]
l.write_text(json.dumps(d, ensure_ascii=False, separators=(',', ':')), encoding='utf8')
m = S/'sitemap.xml'; s = m.read_text(encoding='utf8'); day = datetime.date.today().isoformat()
for t in free:
    u = f'{B}hsk-{n}/{t["id"]}.html'
    if u not in s: s = s.replace('</urlset>', f'<url><loc>{u}</loc><lastmod>{day}</lastmod></url>\n</urlset>')
m.write_text(s, encoding='utf8')
