"""Course blocks on the Korean section: ko/courses.html, a section on the home page and a link in the menu.

  python3 _src/courses_ko.py [path to the chinese-reader-ko repo]     (without a path: the saved _src/courses-ko.json)

Same as courses_ru.py. The courses come from the app (assets/content/courses.json there, made by
tools/courses/make_courses_json.py). Works on the built pages and replaces what it added before, so on a
changed site just run it again. The store buttons are copied from ko/index.html.
"""
import json, re, sys
from pathlib import Path
from lessons import SITE, esc, once, put

D = Path(__file__).parent / 'courses-ko.json'
PATH = 'ko/courses.html'; URL = 'https://mandarinreads.com/' + PATH
TITLE = '이야기로 배우는 중국어 코스: HSK 1~6급 단계별 학습 | 독서한어'
DESC = '짧은 중국어 이야기로 배우는 단계별 코스. HSK 1~4급은 40과씩 다섯 코스, 5~6급은 주제별 읽기. 인사, 음식, 도시 생활, 일, 중국 여행까지 차례로 배워 보세요.'
CSS = '<link rel="stylesheet" href="/ko/courses.css?v=2">'


def read_app(repo):
    C = Path(repo) / 'assets/content'; j = lambda f: json.loads((C / f).read_text(encoding='utf-8'))
    T = {t['id']: t for t in j('index.json')['texts']}; S = {s['id']: s for s in j('series.json')['series']}
    eps = {}
    for t in T.values():
        if t.get('series'): eps.setdefault(t['series'], set()).add(t['id'])
    out = []
    for c in j('courses.json')['courses']:
        ms = []
        for m in c['modules']:
            ids = {l['text_id'] for l in m['lessons']} | set(m['more']) | {i for s in m['series'] for i in eps[s]}
            ms.append({'title_ko': m['title_ko'], 'texts': len(ids),
                       'lessons': [{'id': l['text_id'], 'zh': l['title_zh'], 'goal': l['goal_ko'], 'ko': T[l['text_id']]['title_ko'], 'level': T[l['text_id']]['level'], 'free': T[l['text_id']]['free']} for l in m['lessons']],
                       'series': [{'zh': S[s]['title_zh'], 'ko': S[s]['title_ko'], 'n': len(eps[s]), 'first': min(eps[s], key=lambda i: T[i]['episode'])} for s in m['series']]})
        out.append({k: c[k] for k in ('id', 'hsk', 'title_ko', 'subtitle_ko', 'cover_id')} | {'modules': ms})
    D.write_text(json.dumps(out, ensure_ascii=False, indent=0) + '\n', encoding='utf-8')


def link(i, level):
    """The story's own page on the site, if it is one of the free ones there."""
    p = f'ko/hsk-{level}/{i}.html'
    if (SITE / p).exists(): return '/' + p
    p = f'ko/hsk-{level}.html'
    return '/' + p if f'id="reader" data-id="{i}"' in (SITE / p).read_text() else None


def name(c, i):
    return (f'코스 {i} · ' if c['id'][0] == 'c' else '') + f'HSK {c["hsk"]}급'


def tile(c, i, base=''):
    n = sum(len(m['lessons']) for m in c['modules']); t = sum(m['texts'] for m in c['modules'])
    return (f'<a class="kt" href="{base}#{c["id"]}"><img src="/img/t/{c["cover_id"]}-s.webp" width="320" height="180" alt=""><i>{name(c, i)}</i>'
            f'<b>{esc(c["title_ko"])}</b><span>{esc(c["subtitle_ko"])}</span><em>{f"{n}과" if n else f"글 {t}편"}</em></a>')


def course(c, i):
    no = 0; ms = ''
    for k, m in enumerate(c['modules']):
        li = ''
        for l in m['lessons']:
            no += 1; h = link(l['id'], l['level'])
            body = f'<b lang="zh-Hans">{esc(l["zh"])}</b>{esc(l["goal"])}<small>이야기: {esc(l["ko"])}</small>' + ('' if h or not l.get('free') else '<small class="kf">앱에서 무료</small>')
            li += f'<li value="{no}">' + (f'<a href="{h}">{body}<u>무료로 읽기</u></a>' if h else f'<div>{body}</div>') + '</li>'
        sr = ''
        for s in m['series']:
            h = link(s['first'], c['hsk']); body = f'<b lang="zh-Hans">{esc(s["zh"])}</b>{esc(s["ko"])}<small>총 {s["n"]}화</small>'
            sr += '<li>' + (f'<a href="{h}">{body}<u>1화 무료로 읽기</u></a>' if h else f'<div>{body}</div>') + '</li>'
        n = len(m['lessons']); rest = m['texts'] - len({l['id'] for l in m['lessons']}) - sum(s['n'] for s in m['series'])
        cnt = ' · '.join(x for x in (n and f'{n}과', f"글 {m['texts']}편") if x)
        ms += (f'<details{" open" if not k else ""}><summary><b>{esc(m["title_ko"])}</b><span>{cnt}</span></summary>'
               + (f'<ol>{li}</ol>' if li else '') + (('<h4>이 주제의 시리즈</h4>' if li else '') + f'<ul>{sr}</ul>' if sr else '')
               + (f'<p>앱에서 이 주제의 {"다른 " if li or sr else ""}글 {rest}편을 읽을 수 있습니다.</p>' if rest > 0 else '') + '</details>')
    return (f'<section class="kc" id="{c["id"]}"><div class="w"><div class="kh"><img src="/img/t/{c["cover_id"]}.webp" width="1000" height="433" loading="lazy" alt=""><div>'
            f'<p class="aln">{name(c, i)}</p><h2>{esc(c["title_ko"])}</h2><p>{esc(c["subtitle_ko"])}</p></div></div><div class="km">{ms}</div></div></section>')


def build(cs):
    home = SITE / 'ko/index.html'; h = home.read_text()
    get = re.search(r'<div class="get">.*?</div>', h, flags=re.S).group(0)
    main = [c for c in cs if c['id'][0] == 'c']; free = [c for c in cs if c not in main]
    tiles = lambda l, base='': ''.join(tile(c, cs.index(c) + 1, base) for c in l)
    body = f'''<section class="alh"><div class="w"><p class="crumb"><a href="/ko/">독서한어</a> / 코스</p><h1>이야기로 배우는 중국어 코스</h1>
<p class="lead">앱의 모든 글을 코스로 정리했습니다. 한 과에서 한 가지씩 배웁니다. 인사하기, 음식 주문하기, 집 구하기, 내 생각 말하기까지 순서대로 읽어 보세요. 주제마다 시리즈와 다른 이야기도 있습니다.</p>
<h2 class="kg">40과씩 다섯 코스</h2><div class="kts">{tiles(main)}</div><h2 class="kg">HSK 5~6급 주제별 읽기</h2><div class="kts">{tiles(free)}</div></div></section>
{''.join(course(c, i) for i, c in enumerate(cs, 1))}
<section class="tint"><div class="w"><h2>모든 과를 앱에서</h2><p class="read">독서한어에서는 모든 이야기를 병음, 한자음, 단어 뜻, 번역과 함께 듣고 읽을 수 있습니다.</p>{get}</div></section>'''
    ld = {'@context': 'https://schema.org', '@type': 'ItemList', 'name': '이야기로 배우는 중국어 코스', 'url': URL, 'itemListElement': [
        {'@type': 'ListItem', 'position': i, 'url': f'{URL}#{c["id"]}', 'name': f'{c["title_ko"]} (HSK {c["hsk"]})'} for i, c in enumerate(cs, 1)]}
    ttl = re.search(r'<title>(.*?)</title>', h).group(1); dsc = re.search(r'<meta name="description" content="(.*?)">', h).group(1)
    p = re.sub(r'<main>.*?</main>', lambda m: f'<main>\n{body}\n</main>', h, flags=re.S).replace(ttl, TITLE).replace(dsc, DESC)
    p = re.sub(r'<link rel="alternate" [^>]*>\n', '', p).replace('href="https://mandarinreads.com/ko/">', f'href="{URL}">')
    p = p.replace('<meta property="og:url" content="https://mandarinreads.com/ko/">', f'<meta property="og:url" content="{URL}">')
    p = re.sub(r'<script type="application/ld\+json">.*?</script>', lambda m: '<script type="application/ld+json">' + json.dumps(ld, ensure_ascii=False) + '</script>', p, flags=re.S)
    p = put(p, 'kc-css', CSS, once('</head>', '{b}\n{old}'))
    assert f'<link rel="canonical" href="{URL}">' in p and ttl not in p
    (SITE / PATH).write_text(p)
    sec = (f'<section class="khome"><div class="w"><div class="alx"><h2>코스: 첫 인사부터 깊은 토론까지</h2><a class="btn" href="/{PATH}">코스 모두 보기</a></div>'
           f'<p>40과씩 다섯 코스와 HSK 5~6급 주제별 읽기. 내 급수에서 시작해 보세요.</p><div class="kts">{tiles(cs, "/" + PATH)}</div></div></section>')
    n = 0
    for f in sorted((SITE / 'ko').rglob('*.html')):
        old = s = f.read_text(); cur = ' aria-current="page"' if f == SITE / PATH else ''
        if '<nav aria-label="HSK">' in s:
            s = put(s, 'kc-nav', f'<a class="aln1" href="/{PATH}"{cur}>코스</a>', once('<nav aria-label="HSK">', '{old}{b}'))
            s = put(s, 'kc-css', CSS, once('</head>', '{b}\n{old}')); n += 1
        if f == home:
            s = put(s, 'kc-home', sec, once('<section class="levels">', '{b}\n{old}'))
        if s != old: f.write_text(s)
    sm = SITE / 'sitemap.xml'; s = sm.read_text()
    if URL not in s: sm.write_text(s.replace('</urlset>', f'<url><loc>{URL}</loc><lastmod>2026-12-25</lastmod></url>\n</urlset>'))
    print(len(cs), 'course blocks; menu link on', n, 'pages')


if __name__ == '__main__':
    if len(sys.argv) > 1: read_app(sys.argv[1])
    build(json.loads(D.read_text(encoding='utf-8')))
