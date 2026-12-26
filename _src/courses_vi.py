"""Course blocks on the Vietnamese section: vi/khoa-hoc.html, a section on the home page and a link in the menu.
Vietnamese twin of courses_ru.py.

  python3 _src/courses_vi.py [path to the doc-hoa repo]     (without a path: the saved _src/courses-vi.json)

The courses come from the app (assets/content/courses.json, made by tools/courses/make_courses_json.py there).
Works on the built pages and replaces what it added before, so on a changed site just run it again.
"""
import json, re, sys
from pathlib import Path
from lessons import SITE, esc, once, put

D = Path(__file__).parent / 'courses-vi.json'
PATH = 'vi/khoa-hoc.html'; URL = 'https://mandarinreads.com/' + PATH
PLAY = 'https://play.google.com/store/apps/details?id=com.dochoa.doc_hoa&amp;referrer=utm_source%3Dwebsite%26utm_medium%3Dcourses'
APPLE = 'https://apps.apple.com/vn/app/%C4%91%E1%BB%8Dc-hoa/id6840551376'
TITLE = 'Khóa học tiếng Trung qua truyện: HSK 1–6, học theo thứ tự | Đọc Hoa'
DESC = 'Khóa học tiếng Trung qua truyện ngắn: năm khóa, mỗi khóa 40 bài cho HSK 1–4 và các chủ đề cho HSK 5, 6. Làm quen, ăn uống, đi lại, công việc, du lịch Trung Quốc.'
CSS = '<link rel="stylesheet" href="/vi/khoa-hoc.css?v=2">'


def story(l):  # the story's own page on the site, or None (premium)
    p = f"vi/hsk-{l['level']}/{l['id']}.html"
    if (SITE / p).exists():
        return p
    first = f"vi/hsk-{l['level']}.html"
    return first if f'id="reader" data-id="{l["id"]}"' in (SITE / first).read_text() else None


def img(i, small=False):  # Đọc Hoa's own cover of a story, else the shared one
    own = f"vi/img/{i}{'-s' if small else ''}.jpg"
    return '/' + own if (SITE / own).exists() else f"/img/t/{i}{'-s' if small else ''}.webp"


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
            ms.append({'title_vi': m['title_vi'], 'texts': len(ids),
                       'lessons': [{'id': l['text_id'], 'zh': l['title_zh'], 'goal': l['goal_vi'], 'vi': T[l['text_id']]['title_vi'], 'free': T[l['text_id']]['free']} for l in m['lessons']],
                       'series': [{'zh': S[s]['title_zh'], 'vi': S[s]['title_vi'], 'n': len(eps[s]), 'first': min(eps[s], key=lambda i: T[i]['episode'])} for s in m['series']]})
        out.append({k: c[k] for k in ('id', 'hsk', 'title_vi', 'subtitle_vi', 'cover_id')} | {'modules': ms})
    D.write_text(json.dumps(out, ensure_ascii=False, indent=0) + '\n', encoding='utf-8')


def link(i, level):
    p = story({'id': i, 'level': level})
    return p and '/' + p


def name(c, i):
    return (f'Khóa {i} · ' if c['id'][0] == 'c' else '') + f'HSK {c["hsk"]}'


def tile(c, i, base=''):
    n = sum(len(m['lessons']) for m in c['modules']); t = sum(m['texts'] for m in c['modules'])
    return (f'<a class="kt" href="{base}#{c["id"]}"><img src="{img(c["cover_id"], True)}" width="320" height="180" alt=""><i>{name(c, i)}</i>'
            f'<b>{esc(c["title_vi"])}</b><span>{esc(c["subtitle_vi"])}</span><em>{n or t} {"bài học" if n else "bài đọc"}</em></a>')


def course(c, i):
    no = 0; ms = ''
    for k, m in enumerate(c['modules']):
        li = ''
        for l in m['lessons']:
            no += 1; h = link(l['id'], c['hsk'])
            body = f'<b lang="zh-Hans">{esc(l["zh"])}</b>{esc(l["goal"])}<small>Truyện: {esc(l["vi"])}</small>' + ('' if h or not l.get('free') else '<small class="kf">Miễn phí trong ứng dụng</small>')
            li += f'<li value="{no}">' + (f'<a href="{h}">{body}<u>Đọc miễn phí</u></a>' if h else f'<div>{body}</div>') + '</li>'
        sr = ''
        for s in m['series']:
            h = link(s['first'], c['hsk']); body = f'<b lang="zh-Hans">{esc(s["zh"])}</b>{esc(s["vi"])}<small>{s["n"]} tập</small>'
            sr += '<li>' + (f'<a href="{h}">{body}<u>Tập đầu miễn phí</u></a>' if h else f'<div>{body}</div>') + '</li>'
        n = len(m['lessons']); rest = m['texts'] - len({l['id'] for l in m['lessons']}) - sum(s['n'] for s in m['series'])
        cnt = ' · '.join(x for x in (n and f"{n} bài học", f"{m['texts']} bài đọc") if x)
        ms += (f'<details{" open" if not k else ""}><summary><b>{esc(m["title_vi"])}</b><span>{cnt}</span></summary>'
               + (f'<ol>{li}</ol>' if li else '') + (('<h4>Loạt truyện cùng chủ đề</h4>' if li else '') + f'<ul>{sr}</ul>' if sr else '')
               + (f'<p>{"Trong ứng dụng còn" if li or sr else "Trong ứng dụng có"} {rest} truyện cùng chủ đề.</p>' if rest > 0 else '') + '</details>')
    return (f'<section class="kc" id="{c["id"]}"><div class="w"><div class="kh"><img src="{img(c["cover_id"])}" width="1000" height="433" loading="lazy" alt=""><div>'
            f'<p class="aln">{name(c, i)}</p><h2>{esc(c["title_vi"])}</h2><p>{esc(c["subtitle_vi"])}</p></div></div><div class="km">{ms}</div></div></section>')


def build(cs):
    main = [c for c in cs if c['id'][0] == 'c']; free = [c for c in cs if c not in main]
    tiles = lambda l, base='': ''.join(tile(c, cs.index(c) + 1, base) for c in l)
    body = f'''<section class="alh"><div class="w"><p class="crumb"><a href="/vi/">Đọc Hoa</a> / Khóa học</p><h1>Khóa học tiếng Trung qua truyện</h1>
<p class="lead">Mọi bài đọc trong ứng dụng được xếp thành khóa học. Mỗi bài dạy một việc: chào hỏi, gọi món, thuê nhà, tranh luận. Bạn cứ học theo thứ tự; chủ đề nào cũng có thêm loạt truyện hoặc truyện khác để đọc.</p>
<h2 class="kg">Năm khóa, mỗi khóa 40 bài</h2><div class="kts">{tiles(main)}</div><h2 class="kg">Đọc theo chủ đề cho HSK 5 và 6</h2><div class="kts">{tiles(free)}</div></div></section>
{''.join(course(c, i) for i, c in enumerate(cs, 1))}
<section class="tint"><div class="w"><h2>Học trọn khóa trong ứng dụng</h2><p class="read">Trong Đọc Hoa, truyện nào cũng có giọng đọc, pinyin, âm Hán Việt và nghĩa của từng từ.</p><div class="get"><a class="btn" href="{PLAY}">Tải trên Google Play</a><a class="btn" href="{APPLE}">Tải trên App Store</a></div></div></section>'''
    ld = {'@context': 'https://schema.org', '@type': 'ItemList', 'name': 'Khóa học tiếng Trung qua truyện', 'url': URL, 'itemListElement': [
        {'@type': 'ListItem', 'position': i, 'url': f'{URL}#{c["id"]}', 'name': f'{c["title_vi"]} (HSK {c["hsk"]})'} for i, c in enumerate(cs, 1)]}
    home = SITE / 'vi/index.html'; h = home.read_text()
    ttl = re.search(r'<title>(.*?)</title>', h).group(1); dsc = re.search(r'<meta name="description" content="(.*?)">', h).group(1)
    p = re.sub(r'<main>.*?</main>', lambda m: f'<main>\n{body}\n</main>', h, flags=re.S).replace(ttl, TITLE).replace(dsc, DESC)
    p = re.sub(r'<link rel="alternate" [^>]*>\n', '', p).replace('href="https://mandarinreads.com/vi/">', f'href="{URL}">')
    p = p.replace('<meta property="og:url" content="https://mandarinreads.com/vi/">', f'<meta property="og:url" content="{URL}">')
    p = re.sub(r'<script type="application/ld\+json">.*?</script>', lambda m: '<script type="application/ld+json">' + json.dumps(ld, ensure_ascii=False) + '</script>', p, flags=re.S)
    p = put(p, 'kv-css', CSS, once('</head>', '{b}\n{old}'))
    assert f'<link rel="canonical" href="{URL}">' in p and ttl not in p
    (SITE / PATH).write_text(p)
    sec = (f'<section class="khome"><div class="w"><div class="alx"><h2>Khóa học: từ câu chào đầu tiên đến những cuộc tranh luận</h2><a class="btn" href="/{PATH}">Xem các khóa học</a></div>'
           f'<p>Năm khóa, mỗi khóa 40 bài, và các chủ đề tự chọn cho HSK 5 và 6. Hãy bắt đầu từ cấp độ của bạn.</p><div class="kts">{tiles(cs, "/" + PATH)}</div></div></section>')
    n = 0
    for f in sorted((SITE / 'vi').rglob('*.html')):
        old = s = f.read_text(); cur = ' aria-current="page"' if f == SITE / PATH else ''
        if '<nav aria-label="HSK">' in s:
            s = put(s, 'kv-nav', f'<a class="aln1" href="/{PATH}"{cur}>Khóa học</a>', once('<nav aria-label="HSK">', '{old}{b}')); s = put(s, 'kv-css', CSS, once('</head>', '{b}\n{old}')); n += 1
        if f == home:
            s = put(s, 'kv-home', sec, once('<section class="levels">', '{b}\n{old}'))
        if s != old: f.write_text(s)
    sm = SITE / 'sitemap.xml'; s = sm.read_text()
    if URL not in s: sm.write_text(s.replace('</urlset>', f'<url><loc>{URL}</loc><lastmod>2026-12-25</lastmod></url>\n</urlset>'))
    print(len(cs), 'course blocks; menu link on', n, 'pages')


if __name__ == '__main__':
    if len(sys.argv) > 1: read_app(sys.argv[1])
    build(json.loads(D.read_text(encoding='utf-8')))
