"""Course blocks on the English section: courses.html, a section on the home page and a link in the menu.

  python3 _src/courses_en.py [path to the mandarin-reads repo]     (without a path: the saved _src/courses-en.json)

The courses come from the app (assets/content/courses.json, made by tools/courses/make_courses_json.py there).
Works on the built pages and replaces what it added before, so on a changed site just run it again.
Same layout as the Russian page (courses_ru.py, ru/kursy.html).
"""
import json, re, sys
from pathlib import Path
from lessons import IOS, SITE, esc, once, put, story

D = Path(__file__).parent / 'courses-en.json'
PATH = 'courses.html'; URL = 'https://mandarinreads.com/' + PATH
PLAY = 'https://play.google.com/store/apps/details?id=com.mandarinreads.app&amp;referrer=utm_source%3Dwebsite%26utm_medium%3Dcourses'
TITLE = 'Chinese courses built on stories: HSK 1 to 6, lesson by lesson | MandarIN Reads'
DESC = 'Learn Chinese with short stories: five courses of 40 lessons for HSK 1 to 4, and topics to choose from for HSK 5 and 6. Meet people, order food, get around, work, travel in China.'
CSS = '<link rel="stylesheet" href="/courses.css?v=2">'


def pl(n, one):
    return f'{n} {one}' + ('' if n == 1 else 's')


def short(t):  # an episode's own name, without its series
    return re.sub(r'^.*?\(\d+/\d+\)\s*:\s*', '', t)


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
            ms.append({'title_en': m['title_en'], 'texts': len(ids),
                       'lessons': [{'id': l['text_id'], 'zh': l['title_zh'], 'goal': l['goal_en'], 'level': T[l['text_id']]['level'], 'en': short(T[l['text_id']]['title_en'])} for l in m['lessons']],
                       'series': [{'zh': S[s]['title_zh'], 'en': S[s]['title_en'], 'level': S[s]['level'], 'n': len(eps[s]), 'first': min(eps[s], key=lambda i: T[i]['episode'])} for s in m['series']]})
        out.append({k: c[k] for k in ('id', 'hsk', 'title_en', 'subtitle_en', 'cover_id')} | {'modules': ms})
    D.write_text(json.dumps(out, ensure_ascii=False, indent=0) + '\n', encoding='utf-8')


def link(i, level):
    p = story({'text_id': i, 'level': level})
    return p and '/' + p


def name(c, i):
    return (f'Course {i} · ' if c['id'][0] == 'c' else '') + f'HSK {c["hsk"]}'


def tile(c, i, base=''):
    n = sum(len(m['lessons']) for m in c['modules']); t = sum(m['texts'] for m in c['modules'])
    return (f'<a class="kt" href="{base}#{c["id"]}"><img src="/img/t/{c["cover_id"]}-s.webp" width="320" height="180" alt=""><i>{name(c, i)}</i>'
            f'<b>{esc(c["title_en"])}</b><span>{esc(c["subtitle_en"])}</span><em>{pl(n, "lesson") if n else pl(t, "text")}</em></a>')


def course(c, i):
    no = 0; ms = ''
    for k, m in enumerate(c['modules']):
        li = ''
        for l in m['lessons']:
            no += 1; h = link(l['id'], l['level'])
            body = f'<b lang="zh-Hans">{esc(l["zh"])}</b>{esc(l["goal"])}<small>Story: {esc(l["en"])}</small>'
            li += f'<li value="{no}">' + (f'<a href="{h}">{body}<u>Read for free</u></a>' if h else f'<div>{body}</div>') + '</li>'
        sr = ''
        for s in m['series']:
            h = link(s['first'], s['level']); body = f'<b lang="zh-Hans">{esc(s["zh"])}</b>{esc(s["en"])}<small>{pl(s["n"], "episode")}</small>'
            sr += '<li>' + (f'<a href="{h}">{body}<u>Read episode 1 for free</u></a>' if h else f'<div>{body}</div>') + '</li>'
        n = len(m['lessons']); rest = m['texts'] - len({l['id'] for l in m['lessons']}) - sum(s['n'] for s in m['series'])
        cnt = ' · '.join(x for x in (n and pl(n, 'lesson'), pl(m['texts'], 'text')) if x)
        ms += (f'<details{" open" if not k else ""}><summary><b>{esc(m["title_en"])}</b><span>{cnt}</span></summary>'
               + (f'<ol>{li}</ol>' if li else '') + (('<h4>Series on this theme</h4>' if li else '') + f'<ul>{sr}</ul>' if sr else '')
               + (f'<p>{rest}{" more" if li or sr else ""} {"story" if rest == 1 else "stories"} on this theme in the app.</p>' if rest > 0 else '') + '</details>')
    return (f'<section class="kc" id="{c["id"]}"><div class="w"><div class="kh"><img src="/img/t/{c["cover_id"]}.webp" width="1000" height="433" loading="lazy" alt=""><div>'
            f'<p class="aln">{name(c, i)}</p><h2>{esc(c["title_en"])}</h2><p>{esc(c["subtitle_en"])}</p></div></div><div class="km">{ms}</div></div></section>')


def build(cs):
    main = [c for c in cs if c['id'][0] == 'c']; free = [c for c in cs if c not in main]
    tiles = lambda l, base='': ''.join(tile(c, cs.index(c) + 1, base) for c in l)
    body = f'''<div class="gut"></div><div class="gut r"></div><section class="alh korange"><div class="w"><p class="crumb"><a href="/">MandarIN Reads</a> / Courses</p><h1>Chinese courses built on stories</h1>
<p class="lead">All the stories in the app, arranged in courses. Each lesson teaches one thing: say hello, order a meal, rent an apartment, win an argument. Follow the lessons in order, then read the series and other stories on the same theme.</p>
<h2 class="kg">Five courses, 40 lessons each</h2><div class="kts">{tiles(main)}</div><h2 class="kg">Reading by topic for HSK 5 and 6</h2><div class="kts">{tiles(free)}</div></div></section>
{''.join(course(c, i) for i, c in enumerate(cs, 1))}
<section class="tint"><div class="w"><h2>Every lesson is in the app</h2><p class="read">In MandarIN Reads each story comes with audio, pinyin and the meaning of every word.</p><div class="get"><a class="btn" href="{PLAY}">Get it on Google Play</a><a class="btn" href="{IOS}">Get it on the App Store</a></div></div></section>'''
    ld = {'@context': 'https://schema.org', '@type': 'ItemList', 'name': 'Chinese courses built on stories', 'url': URL, 'itemListElement': [
        {'@type': 'ListItem', 'position': i, 'url': f'{URL}#{c["id"]}', 'name': f'{c["title_en"]} (HSK {c["hsk"]})'} for i, c in enumerate(cs, 1)]}
    home = SITE / 'index.html'; h = home.read_text()
    ttl = re.search(r'<title>(.*?)</title>', h).group(1); dsc = re.search(r'<meta name="description" content="(.*?)">', h).group(1)
    p = re.sub(r'<main>.*?</main>', lambda m: f'<main>\n{body}\n</main>', h, flags=re.S).replace(ttl, TITLE).replace(dsc, DESC)
    p = re.sub(r'<link rel="alternate" [^>]*>\n', '', p).replace('href="https://mandarinreads.com/">', f'href="{URL}">')
    p = p.replace('<meta property="og:url" content="https://mandarinreads.com/">', f'<meta property="og:url" content="{URL}">')
    p = re.sub(r'<script type="application/ld\+json">.*?</script>', lambda m: '<script type="application/ld+json">' + json.dumps(ld, ensure_ascii=False) + '</script>', p, flags=re.S)
    p = put(p, 'ke-css', CSS, once('</head>', '{b}\n{old}'))
    assert f'<link rel="canonical" href="{URL}">' in p and ttl not in p
    (SITE / PATH).write_text(p)
    sec = (f'<section class="khome"><div class="w"><div class="alx"><h2>Courses: from first words to real debates</h2><a class="btn" href="/{PATH}">See all courses</a></div>'
           f'<p>Five courses of 40 lessons, and topics to choose from for HSK 5 and 6. Start at your level.</p><div class="kts">{tiles(cs, "/" + PATH)}</div></div></section>')
    n = 0
    for f in sorted([*SITE.glob('*.html'), *SITE.glob('hsk-*/*.html')]):
        old = s = f.read_text(); cur = ' aria-current="page"' if f == SITE / PATH else ''
        if '<nav aria-label="HSK">' in s:
            s = put(s, 'ke-nav', f'<a class="aln1" href="/{PATH}"{cur}>Courses</a>', once('<nav aria-label="HSK">', '{old}{b}')); n += 1
        if f == home:
            s = put(s, 'ke-css', CSS, once('</head>', '{b}\n{old}')); s = put(s, 'ke-home', sec, once('<!--al-home-->', '{b}\n{old}'))
        if s != old: f.write_text(s)
    sm = SITE / 'sitemap.xml'; s = sm.read_text()
    if URL not in s: sm.write_text(s.replace('</urlset>', f'<url><loc>{URL}</loc><lastmod>2026-12-25</lastmod></url>\n</urlset>'))
    print(len(cs), 'course blocks; menu link on', n, 'pages')


if __name__ == '__main__':
    if len(sys.argv) > 1: read_app(sys.argv[1])
    build(json.loads(D.read_text(encoding='utf-8')))
