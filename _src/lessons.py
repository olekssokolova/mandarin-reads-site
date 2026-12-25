"""Audio lessons on the site (English section): audio-lessons.html, a big section on the home page,
a link in the menu, and a button on each story that has a lesson.

  python3 _src/lessons.py [path to the app's assets/content/lessons.json]

Works on the built pages, so it runs by itself after new lessons are published
(tools/lessons/publish_lessons.py in the app repo); gen.py calls it at the end too.
Running it again replaces what it added before.
"""
import html, json, re, sys
from pathlib import Path

SITE = Path(__file__).resolve().parents[1]
GATE = 'https://mandarin-reads-content-gate.oleks-sokolova.workers.dev/'
PLAY = 'https://play.google.com/store/apps/details?id=com.mandarinreads.app&amp;referrer=utm_source%3Dwebsite%26utm_medium%3Dlessons'
IOS = 'https://apps.apple.com/us/app/mandarin-reads/id6840886096'
URL = 'https://mandarinreads.com/audio-lessons.html'
PATH = 'audio-lessons.html'
CSS_V = '61'  # raise it whenever site.css changes; rules added to the end of site.css must ALSO go into _src/lessons.css, or this script removes them
esc = lambda s: html.escape(s, quote=True)
HP = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 3a9 9 0 0 0-9 9v7a2 2 0 0 0 2 2h4v-8H5v-1a7 7 0 0 1 14 0v1h-4v8h4a2 2 0 0 0 2-2v-7a9 9 0 0 0-9-9z"/></svg>'

TITLE = 'Free Chinese audio lessons for HSK 1 to 6: learn Mandarin on the go | MandarIN Reads'
DESC = ('Free Chinese audio lessons built on HSK 1 to HSK 6 stories. Two hosts go through the key words, every sentence '
        'and one grammar point. Listen online, no sign-up needed.')


def put(s, tag, new, where):
    """Insert new between <!--tag--> marks: replace what is there, or place it with where(s)."""
    block = f'<!--{tag}-->{new}<!--/{tag}-->'
    s, n = re.subn(f'<!--{tag}-->.*?<!--/{tag}-->', lambda m: block if new else '', s, flags=re.S)
    return s if n or not new else where(s, block)


def once(old, fmt):
    def f(s, b):
        assert old in s, old
        return s.replace(old, fmt.format(b=b, old=old), 1)
    return f


def story(l):  # the story's own page on the site
    p = f"hsk-{l['level']}/{l['text_id']}.html"
    if (SITE / p).exists():
        return p
    first = f"hsk-{l['level']}.html"
    return first if f'id="reader" data-id="{l["text_id"]}"' in (SITE / first).read_text() else None


def mins(l):
    return max(1, round(l['duration_s'] / 60))


def pic(l, small=False):
    return f"/img/t/{l['text_id']}{'-s' if small else ''}.webp"


def card(l):
    st = story(l)
    read = f'<a href="/{st}">Read the story</a>' if st else ''
    if l['free']:
        play = f'<audio controls preload="none" src="{GATE}{l["file"]}?v={l["v"]}" aria-label="Audio lesson {l["no"]}: {esc(l["title_en"])}"></audio>'
    else:
        play = '<p class="alk">Premium lesson: listen in the app.</p>'
    return (f'<li id="{l["text_id"]}"><img src="{pic(l)}" width="1000" height="433" loading="lazy" alt=""><div>'
            f'<p class="aln">Lesson {l["no"]} · HSK {l["level"]} · {mins(l)} min</p>'
            f'<h3><span lang="zh-Hans">{esc(l["title_zh"])}</span>{esc(l["title_en"])}</h3>{play}<p class="alr">{read}</p></div></li>')


def build(lessons):
    lessons = sorted(lessons, key=lambda l: l['no'])
    n = len(lessons)
    get = f'<div class="get"><a class="btn" href="{PLAY}">Get it on Google Play</a><a class="btn" href="{IOS}">Get it on the App Store</a></div>'
    body = f'''<section class="alh"><div class="w"><p class="crumb"><a href="/">MandarIN Reads</a> / Audio lessons</p><h1>{HP}Chinese audio lessons</h1>
<p class="lead">Learn on the go. Two hosts, Xiaoyu from Chengdu and Ethan from Toronto, or Lin Na from Hangzhou and Ryan from Vancouver, take one story at a time: first the key words, then every sentence, one grammar point and a quick review. You hear the whole story twice.</p>
<p class="small">{n} lessons for HSK 1 to HSK 6, free to listen to. More are on the way.</p></div></section>
<section class="als"><div class="w"><ol class="all">{''.join(card(l) for l in lessons)}</ol></div></section>
<section class="tint"><div class="w"><h2>Take the lessons with you</h2><p class="read">From version 1.0.6 of the MandarIN Reads app, each lesson sits next to its story, with pinyin, word meanings and translation. You can save a lesson for offline and keep listening with your phone locked.</p>{get}
<p class="small">Music: “Imperial China Cinematic” by Shane Ivers, <a href="https://www.silvermansound.com">silvermansound.com</a>, <a href="https://creativecommons.org/licenses/by/4.0/">CC BY 4.0</a>, shortened. The hosts’ voices are computer-generated.</p></div></section>'''
    ld = {"@context": "https://schema.org", "@type": "ItemList", "name": "Chinese audio lessons", "url": URL,
          "itemListElement": [{"@type": "ListItem", "position": i, "item": {
              "@type": "LearningResource", "name": f"{l['title_en']} ({l['title_zh']})", "url": f"{URL}#{l['text_id']}",
              "learningResourceType": "Audio lesson", "educationalLevel": f"HSK {l['level']}", "inLanguage": ["zh-Hans", "en"],
              "timeRequired": f"PT{mins(l)}M", "isAccessibleForFree": l['free']}} for i, l in enumerate(lessons, 1)]}

    # The new page borrows head, scroll band, menu and footer from the home page.
    h = (SITE / 'index.html').read_text()
    ttl = re.search(r'<title>(.*?)</title>', h).group(1); dsc = re.search(r'<meta name="description" content="(.*?)">', h).group(1)
    p = put(h, 'al-home', '', None)
    p = re.sub(r'<main>.*?</main>', lambda m: f'<main>\n{body}\n</main>', p, flags=re.S)
    p = p.replace(ttl, TITLE).replace(dsc, DESC)
    p = re.sub(r'<link rel="alternate" [^>]*>\n', '', p)
    p = p.replace('<link rel="canonical" href="https://mandarinreads.com/">', f'<link rel="canonical" href="{URL}">')
    p = p.replace('<meta property="og:url" content="https://mandarinreads.com/">', f'<meta property="og:url" content="{URL}">')
    p = re.sub(r'<script type="application/ld\+json">.*?</script>', lambda m: '<script type="application/ld+json">' + json.dumps(ld, ensure_ascii=False).replace('<', '\\u003c') + '</script>', p, flags=re.S)
    (SITE / PATH).write_text(p)

    tiles = ''.join(f'<a class="alt" href="/{PATH}#{l["text_id"]}"><img src="{pic(l, True)}" width="320" height="180" loading="lazy" alt=""><b lang="zh-Hans">{esc(l["title_zh"])}</b><span>{esc(l["title_en"])}</span><i>{mins(l)} min</i></a>' for l in lessons[:5])
    home = (f'<section class="alhome"><div class="w"><div class="alx"><h2>{HP}Audio lessons: learn on the go</h2><a class="btn" href="/{PATH}">Listen to all {n} lessons</a></div>'
            f'<p>Two hosts talk a story through with you, word by word. Free, 8 to 30 minutes each.</p><div class="alts">{tiles}</div></div></section>')
    by = {l['text_id']: l for l in lessons}
    for f in [SITE / 'index.html', SITE / PATH] + sorted(SITE.glob('hsk-*.html')) + sorted(SITE.glob('hsk-*/*.html')) + [
            SITE / x for x in ('best-apps-to-learn-chinese.html', 'website-privacy.html')]:
        s = f.read_text(); cur = ' aria-current="page"' if f.name == PATH else ''
        s = put(s, 'al-nav', f'<a class="aln1" href="/{PATH}"{cur}>{HP}Audio lessons</a>', once('<nav aria-label="HSK">', '{old}{b}'))
        s = put(s, 'al-foot', f'<a href="/{PATH}">Audio lessons</a>', lambda s, b: re.sub(r'(<p class="links">)(?=<a href="/best|<a href="https://www.youtube)', lambda m: m.group(1) + b, s, count=1))
        s = re.sub(r'/site\.css\?v=\d+', f'/site.css?v={CSS_V}', s)
        if f.name == 'index.html':
            s = put(s, 'al-home', home, once('<section class="levels">', '{b}\n{old}'))
        m = re.search(r'id="reader" data-id="([\w-]+)"', s)
        if m:
            l = by.get(m.group(1))
            s = put(s, 'al-story', f'<p class="als1"><a class="btn" href="/{PATH}#{l["text_id"]}">{HP}Audio lesson · {mins(l)} min</a></p>' if l else '',
                    lambda s, b: re.sub(r'(<p class="sub">.*?</p>)', lambda k: k.group(1) + b, s, count=1))
        f.write_text(s)

    sm = SITE / 'sitemap.xml'; s = sm.read_text()
    if URL not in s:
        s = s.replace('</urlset>', f'<url><loc>{URL}</loc><lastmod>2026-12-21</lastmod></url>\n</urlset>')
    sm.write_text(s)
    css = (Path(__file__).parent / 'lessons.css').read_text()
    c = SITE / 'site.css'; c.write_text(re.sub(r'\n/\* audio lessons \*/.*', '', c.read_text(), flags=re.S).rstrip('\n') + '\n' + css)
    print(f'{n} lessons on the site')
    import spotify; spotify.apply()  # Spotify buttons and player


if __name__ == '__main__':
    src = Path(sys.argv[1]) if len(sys.argv) > 1 else Path('/home/claude/mandarin-reads/assets/content/lessons.json')
    build(json.loads(src.read_text(encoding='utf-8'))['lessons'])
