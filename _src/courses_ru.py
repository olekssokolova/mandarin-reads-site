"""Course blocks on the Russian section: ru/kursy.html, a section on the home page and a link in the menu.

  python3 _src/courses_ru.py [path to the chitay-kitay repo]     (without a path: the saved _src/courses-ru.json)

The courses come from the app (assets/content/courses.json, made by tools/courses/make_courses_json.py there).
Works on the built pages and replaces what it added before, so on a changed site just run it again.
"""
import json, re, sys
from pathlib import Path
from lessons import SITE, esc, once, put
from lessons_ru import story

D = Path(__file__).parent / 'courses-ru.json'
PATH = 'ru/kursy.html'; URL = 'https://mandarinreads.com/' + PATH
PLAY = 'https://play.google.com/store/apps/details?id=com.chitaykitay.chitay_kitay&amp;referrer=utm_source%3Dwebsite%26utm_medium%3Dcourses'
TITLE = 'Курсы китайского по рассказам: HSK 1–6, уроки по порядку | Читай Китай'
DESC = 'Курсы китайского языка по коротким рассказам: пять курсов по 40 уроков для HSK 1–4 и темы для HSK 5 и 6. Знакомство, еда, город, работа, поездка в Китай.'
CSS = '<link rel="stylesheet" href="/ru/kursy.css?v=2">'


def pl(n, a, b, c):
    return f'{n} ' + (a if n % 10 == 1 and n % 100 != 11 else b if n % 10 in (2, 3, 4) and n % 100 not in (12, 13, 14) else c)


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
            ms.append({'title_ru': m['title_ru'], 'texts': len(ids),
                       'lessons': [{'id': l['text_id'], 'zh': l['title_zh'], 'goal': l['goal_ru'], 'ru': T[l['text_id']]['title_ru']} for l in m['lessons']],
                       'series': [{'zh': S[s]['title_zh'], 'ru': S[s]['title_ru'], 'n': len(eps[s]), 'first': min(eps[s], key=lambda i: T[i]['episode'])} for s in m['series']]})
        out.append({k: c[k] for k in ('id', 'hsk', 'title_ru', 'subtitle_ru', 'cover_id')} | {'modules': ms})
    D.write_text(json.dumps(out, ensure_ascii=False, indent=0) + '\n', encoding='utf-8')


def link(i, level):
    p = story({'id': i, 'level': level})
    return p and '/' + p


def name(c, i):
    return (f'Курс {i} · ' if c['id'][0] == 'c' else '') + f'HSK {c["hsk"]}'


def tile(c, i, base=''):
    n = sum(len(m['lessons']) for m in c['modules']); t = sum(m['texts'] for m in c['modules'])
    return (f'<a class="kt" href="{base}#{c["id"]}"><img src="/img/t/{c["cover_id"]}-s.webp" width="320" height="180" alt=""><i>{name(c, i)}</i>'
            f'<b>{esc(c["title_ru"])}</b><span>{esc(c["subtitle_ru"])}</span><em>{pl(n, "урок", "урока", "уроков") if n else pl(t, "текст", "текста", "текстов")}</em></a>')


def course(c, i):
    no = 0; ms = ''
    for k, m in enumerate(c['modules']):
        li = ''
        for l in m['lessons']:
            no += 1; h = link(l['id'], c['hsk'])
            body = f'<b lang="zh-Hans">{esc(l["zh"])}</b>{esc(l["goal"])}<small>Рассказ: {esc(l["ru"])}</small>'
            li += f'<li value="{no}">' + (f'<a href="{h}">{body}<u>Читать бесплатно</u></a>' if h else f'<div>{body}</div>') + '</li>'
        sr = ''
        for s in m['series']:
            h = link(s['first'], c['hsk']); body = f'<b lang="zh-Hans">{esc(s["zh"])}</b>{esc(s["ru"])}<small>{pl(s["n"], "эпизод", "эпизода", "эпизодов")}</small>'
            sr += '<li>' + (f'<a href="{h}">{body}<u>Первый эпизод бесплатно</u></a>' if h else f'<div>{body}</div>') + '</li>'
        n = len(m['lessons']); rest = m['texts'] - len({l['id'] for l in m['lessons']}) - sum(s['n'] for s in m['series'])
        cnt = ' · '.join(x for x in (n and pl(n, 'урок', 'урока', 'уроков'), pl(m['texts'], 'текст', 'текста', 'текстов')) if x)
        ms += (f'<details{" open" if not k else ""}><summary><b>{esc(m["title_ru"])}</b><span>{cnt}</span></summary>'
               + (f'<ol>{li}</ol>' if li else '') + (('<h4>Серии на эту тему</h4>' if li else '') + f'<ul>{sr}</ul>' if sr else '')
               + (f'<p>{"Ещё в приложении" if li or sr else "В приложении"}: {pl(rest, "рассказ", "рассказа", "рассказов")} на эту тему.</p>' if rest > 0 else '') + '</details>')
    return (f'<section class="kc" id="{c["id"]}"><div class="w"><div class="kh"><img src="/img/t/{c["cover_id"]}.webp" width="1000" height="433" loading="lazy" alt=""><div>'
            f'<p class="aln">{name(c, i)}</p><h2>{esc(c["title_ru"])}</h2><p>{esc(c["subtitle_ru"])}</p></div></div><div class="km">{ms}</div></div></section>')


def build(cs):
    main = [c for c in cs if c['id'][0] == 'c']; free = [c for c in cs if c not in main]
    tiles = lambda l, base='': ''.join(tile(c, cs.index(c) + 1, base) for c in l)
    body = f'''<section class="alh"><div class="w"><p class="crumb"><a href="/ru/">Читай Китай</a> / Курсы</p><h1>Курсы китайского по рассказам</h1>
<p class="lead">Все тексты приложения собраны в курсы. Каждый урок учит одному делу: поздороваться, заказать обед, снять квартиру, поспорить. Идите по порядку, а к каждой теме есть серии и другие рассказы.</p>
<h2 class="kg">Пять курсов по 40 уроков</h2><div class="kts">{tiles(main)}</div><h2 class="kg">Чтение по темам для HSK 5 и 6</h2><div class="kts">{tiles(free)}</div></div></section>
{''.join(course(c, i) for i, c in enumerate(cs, 1))}
<section class="tint"><div class="w"><h2>Все уроки в приложении</h2><p class="read">В «Читай Китай» рассказы идут с озвучкой, пиньинем и переводом каждого слова.</p><div class="get"><a class="btn" href="{PLAY}">Скачать в Google Play</a><span class="soon ios">Скоро в App Store</span></div></div></section>'''
    ld = {'@context': 'https://schema.org', '@type': 'ItemList', 'name': 'Курсы китайского по рассказам', 'url': URL, 'itemListElement': [
        {'@type': 'ListItem', 'position': i, 'url': f'{URL}#{c["id"]}', 'name': f'{c["title_ru"]} (HSK {c["hsk"]})'} for i, c in enumerate(cs, 1)]}
    home = SITE / 'ru/index.html'; h = home.read_text()
    ttl = re.search(r'<title>(.*?)</title>', h).group(1); dsc = re.search(r'<meta name="description" content="(.*?)">', h).group(1)
    p = re.sub(r'<main>.*?</main>', lambda m: f'<main>\n{body}\n</main>', h, flags=re.S).replace(ttl, TITLE).replace(dsc, DESC)
    p = re.sub(r'<link rel="alternate" [^>]*>\n', '', p).replace('href="https://mandarinreads.com/ru/">', f'href="{URL}">')
    p = p.replace('<meta property="og:url" content="https://mandarinreads.com/ru/">', f'<meta property="og:url" content="{URL}">')
    p = re.sub(r'<script type="application/ld\+json">.*?</script>', lambda m: '<script type="application/ld+json">' + json.dumps(ld, ensure_ascii=False) + '</script>', p, flags=re.S)
    p = put(p, 'kr-css', CSS, once('</head>', '{b}\n{old}'))
    assert f'<link rel="canonical" href="{URL}">' in p and ttl not in p
    (SITE / PATH).write_text(p)
    sec = (f'<section class="khome"><div class="w"><div class="alx"><h2>Курсы: от первых слов до больших споров</h2><a class="btn" href="/{PATH}">Все курсы</a></div>'
           f'<p>Пять курсов по 40 уроков и темы на выбор для HSK 5 и 6. Начните со своего уровня.</p><div class="kts">{tiles(cs, "/" + PATH)}</div></div></section>')
    n = 0
    for f in sorted((SITE / 'ru').rglob('*.html')):
        old = s = f.read_text(); cur = ' aria-current="page"' if f == SITE / PATH else ''
        if '<nav aria-label="HSK">' in s:
            s = put(s, 'kr-nav', f'<a class="aln1" href="/{PATH}"{cur}>Курсы</a>', once('<nav aria-label="HSK">', '{old}{b}')); n += 1
        if f == home:
            s = put(s, 'kr-css', CSS, once('</head>', '{b}\n{old}')); s = put(s, 'kr-home', sec, once('<!--al-home-->', '{b}\n{old}'))
        if s != old: f.write_text(s)
    sm = SITE / 'sitemap.xml'; s = sm.read_text()
    if URL not in s: sm.write_text(s.replace('</urlset>', f'<url><loc>{URL}</loc><lastmod>2026-12-25</lastmod></url>\n</urlset>'))
    print(len(cs), 'course blocks; menu link on', n, 'pages')


if __name__ == '__main__':
    if len(sys.argv) > 1: read_app(sys.argv[1])
    build(json.loads(D.read_text(encoding='utf-8')))
