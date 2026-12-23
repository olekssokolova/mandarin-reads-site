"""Spotify on the site: a button next to every pair of store links, and a player on the home page and the audio lessons page.

  python3 _src/spotify.py

Works on the built pages; lessons.py calls it at the end. Running it again replaces what it added before.
The player is only a picture until it is tapped (site.js, .spl): nothing is loaded from Spotify before that,
as the privacy page promises. Set live=True for the Russian show once open.spotify.com shows it.
"""
import re
from pathlib import Path

SITE = Path(__file__).resolve().parents[1]
CSS_V, JS_V = '58', '56'
SHOWS = {
    'mr': dict(id='6i1E32YKoNFbkqdgUf1OBL', live=True, pkg='com.mandarinreads.app', icon='/img/icon.png', btn='Listen on Spotify',
               h='Audio lessons on Spotify', p='Tap to open the player here', players=('index.html', 'audio-lessons.html'), privacy='website-privacy.html', date='23.12.2026',
               priv=('Spotify player', 'If you tap the Spotify player on our pages, it is loaded from Spotify, which then receives your IP address and may set its own cookies. Nothing is loaded from Spotify before you tap.'), before='Who runs the servers'),
    'ck': dict(id='12G7rwsWzr07n6qSK34ioj', live=True, pkg='com.chitaykitay.chitay_kitay', icon='/ru/img/icon.png', btn='Слушать в Spotify',
               h='Аудиоуроки в Spotify', p='Нажмите, чтобы открыть плеер здесь', players=('ru/index.html', 'ru/audiouroki.html'), privacy='ru/website-privacy.html', date='23.12.2026',
               priv=('Плеер Spotify', 'Если вы нажмёте на плеер Spotify на наших страницах, он загрузится с сайта Spotify. Тогда Spotify получит ваш IP-адрес и может сохранить свои cookie. До нажатия ничего с сайта Spotify не загружается.'), before='Где работает сайт'),
}


def pages(k):
    return sorted((SITE / 'ru').rglob('*.html')) if k == 'ck' else sorted(SITE.glob('*.html')) + sorted(SITE.glob('hsk-*/*.html'))


def apply():
    for k, c in SHOWS.items():
        n = m = 0
        for f in pages(k):
            old = s = f.read_text()
            s = re.sub(r'<!--(sp-\w+)-->.*?<!--/\1-->', '', s, flags=re.S)
            rel = f.relative_to(SITE).as_posix()
            if c['live']:
                b = f'<!--sp-btn--><a class="btn" href="https://open.spotify.com/show/{c["id"]}">{c["btn"]}</a><!--/sp-btn-->'
                s, a = re.subn(r'(<div class="get">(?:(?!</?div).)*?' + re.escape(c['pkg']) + r'(?:(?!</?div).)*?)</div>', lambda x: x.group(1) + b + '</div>', s, flags=re.S)
                n += a
                if rel in c['players']:
                    p = (f'<!--sp-play--><button type="button" class="spl" data-sp="{c["id"]}"><img src="{c["icon"]}" width="64" height="64" alt="">'
                         f'<span><b>{c["h"]}</b>{c["p"]}</span></button><!--/sp-play-->')
                    s, a = re.subn(r'(<!--/sp-btn--></div>(?:<p class="small">Free to|<p class="small">Скачать)?(?:(?<=Free to)[^<]*</p>|(?<=Скачать)[^<]*</p>)?)', lambda x: x.group(1) + p, s, count=1)
                    assert a == 1, rel
                    m += a
                if rel == c['privacy']:
                    s, a = re.subn(r'(<h2[^>]*>' + c['before'] + ')', lambda x: f'<!--sp-priv--><h2>{c["priv"][0]}</h2><p>{c["priv"][1]}</p><!--/sp-priv-->' + x.group(1), s, count=1)
                    assert a == 1, rel
                    s = re.sub(r'(<p class="small">)\d\d\.12\.2026', lambda x: x.group(1) + c['date'], s)
                s = re.sub(r'/site\.css\?v=\d+', f'/site.css?v={CSS_V}', s)
                s = re.sub(r'/site\.js\?v=\d+', f'/site.js?v={JS_V}', s)
            if s != old:
                f.write_text(s)
        print(k, n, 'buttons,', m, 'players')
    (SITE / 'site.js').write_text((SITE / '_src/site.js').read_text())
    s = SITE / 'site.css'
    s.write_text(re.sub(r'\n/\* audio lessons \*/.*', '', s.read_text(), flags=re.S).rstrip('\n') + '\n' + (SITE / '_src/lessons.css').read_text())


if __name__ == '__main__':
    apply()
