"""Аудиоуроки on the Russian section: ru/audiouroki.html, a section on the home page, a link in the menu,
and a button on each story that has a lesson.

  python3 _src/lessons_ru.py [lessons-ru.json]     (default: _src/lessons-ru.json; a file given is copied there)

The list and the recordings are published on the PC first: chitay-kitay/spotify/feed/publish_site_ru.py.
A lesson with "free": false is a PREMIUM lesson: its recording is only behind the app's content gate (publish_premium_ru.py).
The page shows it locked; after sign-in with an active subscription account.js puts the player there (.lk, data-lk).
Works on the built pages and replaces what it added before; gen.py calls it at the end too.
"""
import json, re, shutil, sys
from pathlib import Path
import spotify
from lessons import HP, SITE, esc, once, put

GATE = 'https://chitay-kitay-content-gate.oleks-sokolova.workers.dev/lessons/'
ACC_V = '56'  # raise it whenever account.js changes
is_free = lambda l: l.get('free', True)
AUDIO = 'https://podcast.mandarinreads.com/chitay-kitay-site/'
PATH = 'ru/audiouroki.html'
URL = 'https://mandarinreads.com/' + PATH
EN = 'https://mandarinreads.com/audio-lessons.html'
PLAY = 'https://play.google.com/store/apps/details?id=com.chitaykitay.chitay_kitay&amp;referrer=utm_source%3Dwebsite%26utm_medium%3Dlessons'
TITLE = 'Китайский на слух: бесплатные аудиоуроки HSK 1–6 с переводом | Читай Китай'
LK = ('<style>.lk{display:flex;flex-wrap:wrap;gap:10px 16px;align-items:center;justify-content:space-between;padding:12px 14px;border-radius:14px;background:#FFE3E7}'
      '.lk p{flex:1 1 200px;font-weight:600;line-height:1.4}.lk b{display:block;color:#9E0C24}</style>')  # a locked premium lesson; only this page needs it
DESC = ('Китайский на слух: бесплатные аудиоуроки по коротким историям от HSK 1 до HSK 6. Двое ведущих разбирают новые слова, '
        'каждое предложение с переводом и грамматику. Слушайте онлайн, без регистрации.')
mins = lambda l: max(1, round(l['seconds'] / 60))


def pic(l, small=False):
    n = f"/img/t/{l['id']}{'-s' if small else ''}.webp"
    return '/ru' + n if (SITE / ('ru' + n)).exists() else n


def story(l):
    p = f"ru/hsk-{l['level']}/{l['id']}.html"
    if (SITE / p).exists():
        return p
    first = f"ru/hsk-{l['level']}.html"
    return first if f'id="reader" data-id="{l["id"]}"' in (SITE / first).read_text() else None


def uroki(n):
    return 'урок' if n % 10 == 1 and n % 100 != 11 else 'урока' if n % 10 in (2, 3, 4) and n % 100 not in (12, 13, 14) else 'уроков'


def card(l):
    st = story(l)
    read = f'<a href="/{st}">Читать историю</a>' if st else ''
    if is_free(l):
        play = f'<audio controls preload="none" src="{AUDIO}{l["id"]}.mp3?v={l["v"]}" aria-label="Аудиоурок: {esc(l["title_ru"])}"></audio>'
    else:
        play = (f'<div class="lk" data-lk="{GATE}{l["id"]}.m4a?v={l["v"]}" data-t="Аудиоурок: {esc(l["title_ru"])}"><p><b>Урок Premium</b>'
                'Откроется здесь, если вы войдёте в аккаунт с подпиской.</p><button type="button" class="btn">Войти</button></div>')
    return (f'<li id="{l["id"]}"><img src="{pic(l)}" width="1000" height="433" loading="lazy" alt=""><div>'
            f'<p class="aln">HSK {l["level"]} · {mins(l)} мин</p>'
            f'<h3><span lang="zh-Hans">{esc(l["title_zh"])}</span>{esc(l["title_ru"])}</h3>'
            f'{play}<p class="alr">{read}</p></div></li>')


def build(ls):
    n = len(ls); nf = sum(map(is_free, ls)); np = n - nf
    page = sorted(ls, key=lambda l: l['level'])  # on the page from easy to hard; the home page shows the first five of the list
    prem = f' Ещё {np} {uroki(np)} по подписке Premium.' if np else ''
    body = LK + f'''<section class="alh"><div class="w"><p class="crumb"><a href="/ru/">Читай Китай</a> / Аудиоуроки</p><h1>{HP}Китайский на слух: аудиоуроки</h1>
<p class="lead">Сяоюй из Чэнду и Иван из Хабаровска берут одну короткую историю и разбирают её вместе с вами: сначала новые слова, потом каждое предложение с переводом, минутка грамматики и быстрое повторение. Весь рассказ звучит дважды.</p>
<p class="small">{n} {uroki(n)} от HSK 1 до HSK 6. {nf} из них можно слушать бесплатно.{prem} Скоро будут новые.</p></div></section>
<section class="als"><div class="w"><ol class="all">{''.join(card(l) for l in page)}</ol></div></section>
<section class="tint"><div class="w"><h2>Читайте и слушайте</h2><p class="read">Истории из уроков есть в приложении «Читай Китай»: с пиньинем, переводом слов и предложений и озвучкой.</p><div class="get"><a class="btn" href="{PLAY}">Скачать в Google Play</a><span class="soon ios">Скоро в App Store</span></div>
<p class="small">Музыка: “Imperial China Cinematic”, Shane Ivers, <a href="https://www.silvermansound.com">silvermansound.com</a>, <a href="https://creativecommons.org/licenses/by/4.0/">CC BY 4.0</a>, сокращена. Голоса ведущих созданы ИИ.</p></div></section>'''
    ld = {"@context": "https://schema.org", "@type": "ItemList", "name": "Аудиоуроки китайского", "url": URL,
          "itemListElement": [{"@type": "ListItem", "position": i, "item": {
              "@type": "LearningResource", "name": f"{l['title_ru']} ({l['title_zh']})", "url": f"{URL}#{l['id']}",
              "learningResourceType": "Audio lesson", "educationalLevel": f"HSK {l['level']}", "inLanguage": ["zh-Hans", "ru"],
              "timeRequired": f"PT{mins(l)}M", "isAccessibleForFree": is_free(l)}} for i, l in enumerate(page, 1)]}
    home = SITE / 'ru/index.html'; h = home.read_text()
    ttl = re.search(r'<title>(.*?)</title>', h).group(1); dsc = re.search(r'<meta name="description" content="(.*?)">', h).group(1)
    p = put(h, 'al-home', '', None)
    p = re.sub(r'<main>.*?</main>', lambda m: f'<main>\n{body}\n</main>', p, flags=re.S).replace(ttl, TITLE).replace(dsc, DESC)
    p = re.sub(r'<link rel="alternate" [^>]*>\n', '', p)
    p = p.replace('<link rel="canonical" href="https://mandarinreads.com/ru/">', f'<link rel="canonical" href="{URL}">')
    p = p.replace('<meta property="og:url" content="https://mandarinreads.com/ru/">', f'<meta property="og:url" content="{URL}">')
    p = re.sub(r'<script type="application/ld\+json">.*?</script>', lambda m: '<script type="application/ld+json">' + json.dumps(ld, ensure_ascii=False).replace('<', '\\u003c') + '</script>', p, flags=re.S)
    p = p.replace('<a class="t-mr" lang="en" href="/">', '<a class="t-mr" lang="en" href="/audio-lessons.html">')
    assert URL in p and ttl not in p
    p = re.sub(r'/account\.js\?v=\d+', f'/account.js?v={ACC_V}', p)
    (SITE / PATH).write_text(p)
    shutil.copy(SITE / '_src/account.js', SITE / 'account.js')

    tiles = ''.join(f'<a class="alt" href="/{PATH}#{l["id"]}"><img src="{pic(l, True)}" width="320" height="180" loading="lazy" alt=""><b lang="zh-Hans">{esc(l["title_zh"])}</b><span>{esc(l["title_ru"])}</span><i>{mins(l)} мин</i></a>' for l in ls[:5])
    sec = (f'<section class="alhome"><div class="w"><div class="alx"><h2>{HP}Аудиоуроки: китайский на слух</h2><a class="btn" href="/{PATH}">Все аудиоуроки</a></div>'
           f'<p>Двое ведущих разбирают историю вместе с вами, слово за словом. От 7 до 30 минут, почти все бесплатно.</p><div class="alts">{tiles}</div></div></section>')
    by = {l['id']: l for l in ls}; hit = set()
    for f in sorted((SITE / 'ru').rglob('*.html')):
        old = s = f.read_text(); cur = ' aria-current="page"' if f == SITE / PATH else ''
        if '<nav aria-label="HSK">' in s:
            s = put(s, 'al-nav', f'<a class="aln1" href="/{PATH}"{cur}>{HP}Аудиоуроки</a>', once('<nav aria-label="HSK">', '{old}{b}'))
        if f == home:
            s = put(s, 'al-home', sec, once('<section class="levels">', '{b}\n{old}'))
        m = re.search(r'id="reader" data-id="([\w-]+)"', s)
        if m:
            l = by.get(m.group(1))
            s = put(s, 'al-story', f'<p class="als1"><a class="btn" href="/{PATH}#{l["id"]}">{HP}Аудиоурок · {mins(l)} мин</a></p>' if l else '',
                    lambda s, b: re.sub(r'(<p class="sub">.*?</p>)', lambda k: k.group(1) + b, s, count=1))
            if l and '<!--al-story-->' in s: hit.add(l['id'])
        if s != old: f.write_text(s)
    assert hit == {l['id'] for l in ls if story(l)}, hit
    sm = SITE / 'sitemap.xml'; s = sm.read_text()
    if URL not in s:
        sm.write_text(s.replace('</urlset>', f'<url><loc>{URL}</loc><lastmod>2026-12-23</lastmod></url>\n</urlset>'))
    print(f'{n} Russian lessons on the site'); spotify.apply()


if __name__ == '__main__':
    D = Path(__file__).parent / 'lessons-ru.json'
    if len(sys.argv) > 1: D.write_text(Path(sys.argv[1]).read_text(encoding='utf-8'), encoding='utf-8')
    build(json.loads(D.read_text(encoding='utf-8'))['lessons'])
