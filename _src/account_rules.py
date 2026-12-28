"""Account rules pages (one person per account, up to 3 devices), 28 Dec 2026.

Writes account-rules.html, ru/, vi/ and ko/account-rules.html from each section's website-privacy.html
(same header, footer and account box), and links them from the home and privacy pages' footers.
Run in place, again after gen.py:  python3 _src/account_rules.py
The link in the account box is in account.js (RULES).
"""
import re, json
from pathlib import Path
O = Path(__file__).resolve().parent.parent
DATE = '28.12.2026'
T = {
 '': ('Account rules', 'MandarIN Reads',
  'These rules cover your MandarIN Reads account in the app and on mandarinreads.com. They add to the terms of the store where you subscribed (Google Play or the App Store).',
  [('One account, one person', 'Your account and your Premium subscription are for you alone. Please don’t share your password or let other people use your account. Friends and family can create their own free accounts, and the free stories need no account at all.'),
   ('Up to 3 devices', 'You can use Premium on up to 3 of your own phones and tablets. This limit starts with an app update planned for early 2027; until then nothing changes. On a fourth device, the app will ask you to remove one of the others first. You can free a place the same way when you change your phone.'),
   ('Questions', 'Write to us: {m}')]),
 'ru/': ('Правила аккаунта', 'Читай Китай',
  'Эти правила касаются вашего аккаунта «Читай Китай» в приложении и на сайте mandarinreads.com/ru. Они дополняют условия магазина, в котором вы оформили подписку (Google Play или App Store).',
  [('Один аккаунт — один человек', 'Аккаунт и подписка предназначены только для вас. Пожалуйста, не сообщайте никому пароль и не давайте другим пользоваться вашим аккаунтом. Друзья и родные могут создать свои бесплатные аккаунты, а бесплатные тексты открыты и без аккаунта.'),
   ('До 3 устройств', 'Подпиской можно пользоваться на трёх ваших телефонах и планшетах. Ограничение начнёт действовать с обновлением приложения, которое запланировано на начало 2027 года; до этого ничего не меняется. На четвёртом устройстве приложение попросит сначала отключить одно из прежних. Так же можно освободить место, если вы сменили телефон.'),
   ('Вопросы', 'Напишите нам: {m}')]),
 'vi/': ('Quy định về tài khoản', 'Đọc Hoa',
  'Quy định này áp dụng cho tài khoản Đọc Hoa của bạn trong ứng dụng và trên trang mandarinreads.com/vi, bổ sung cho điều khoản của cửa hàng nơi bạn đăng ký gói (Google Play hoặc App Store).',
  [('Mỗi tài khoản dành cho một người', 'Tài khoản và gói Premium chỉ dành cho riêng bạn. Vui lòng không chia sẻ mật khẩu và không cho người khác dùng tài khoản của bạn. Bạn bè và người thân có thể tạo tài khoản miễn phí của riêng họ; các bài miễn phí không cần tài khoản.'),
   ('Tối đa 3 thiết bị', 'Bạn có thể dùng Premium trên tối đa 3 điện thoại và máy tính bảng của mình. Giới hạn này bắt đầu áp dụng từ một bản cập nhật ứng dụng dự kiến vào đầu năm 2027; trước đó không có gì thay đổi. Trên thiết bị thứ tư, ứng dụng sẽ yêu cầu bạn gỡ một thiết bị cũ trước. Khi đổi điện thoại, bạn cũng làm như vậy để có chỗ cho máy mới.'),
   ('Câu hỏi', 'Hãy viết cho chúng tôi: {m}')]),
 'ko/': ('계정 이용 규칙', '독서한어',
  '이 규칙은 앱과 웹사이트 mandarinreads.com/ko에서 사용하는 독서한어 계정에 적용되며, 구독한 스토어(Google Play 또는 App Store)의 약관을 보충합니다.',
  [('계정 하나에 한 사람', '계정과 프리미엄 구독은 본인만 이용할 수 있습니다. 비밀번호를 다른 사람에게 알려 주거나 다른 사람이 내 계정을 쓰게 하지 말아 주세요. 친구와 가족은 각자 무료 계정을 만들 수 있으며, 무료 글은 계정 없이도 읽을 수 있습니다.'),
   ('기기는 최대 3대', '본인의 휴대전화와 태블릿 최대 3대에서 프리미엄을 이용할 수 있습니다. 이 제한은 2027년 초로 예정된 앱 업데이트부터 적용되며, 그전까지는 달라지는 것이 없습니다. 네 번째 기기에서는 기존 기기 중 하나를 먼저 해제하라는 안내가 나옵니다. 휴대전화를 바꾼 경우에도 같은 방법으로 자리를 비울 수 있습니다.'),
   ('문의', '이메일로 문의해 주세요: {m}')]),
}
def one(pat, rep, t, n=1):
    t, k = re.subn(pat, lambda _: rep, t, flags=re.S)
    assert k >= 1 and (n is None or k == n), (pat, k)
    return t
for sub, (h, app, lead, secs) in T.items():
    src = (O / sub / 'website-privacy.html').read_text(encoding='utf8')
    old = re.search(r'<title>(.*?) \| ', src).group(1)
    mail = re.search(r'<div class="w priv">.*?(<a href="mailto:[^"]+">[^<]+</a>)', src, re.S).group(1)
    foot = f'<a href="/{sub}account-rules.html">{h}</a>'
    plain = re.sub('<!--ar-foot-->.*?<!--/ar-foot-->', '', src)
    t = plain.replace('website-privacy.html', 'account-rules.html')
    # the footer and the account box still point to the privacy page
    t = t.replace(f'"sp": "/{sub}account-rules.html"', f'"sp": "/{sub}website-privacy.html"')
    i = t.index('<footer>'); a, b = t[:i], t[i:]
    b = b.replace(f'href="/{sub}account-rules.html"', f'href="/{sub}website-privacy.html"')
    a = one(r'<title>.*?</title>', f'<title>{h} | {app}</title>', a)
    a = one(r'<meta name="description" content="[^"]*">', f'<meta name="description" content="{h}: {app}">', a)
    a = one(r'<meta property="og:title" content="[^"]*">', f'<meta property="og:title" content="{h} | {app}">', a)
    a = one(r'<meta property="og:description" content="[^"]*">', f'<meta property="og:description" content="{h}: {app}">', a)
    ld = json.dumps({'@context': 'https://schema.org', '@type': 'WebPage', 'name': h, 'url': f'https://mandarinreads.com/{sub}account-rules.html'}, ensure_ascii=False)
    a = one(r'<script type="application/ld\+json">.*?</script>', f'<script type="application/ld+json">{ld}</script>', a)
    body = f'<div class="w priv"><h1>{h}</h1><p>{lead}</p>' + ''.join(f'<h2>{x}</h2><p>{y.format(m=mail)}</p>' for x, y in secs) + f'<p class="small">{DATE}</p></div>'
    a = one(r'<div class="w priv">.*?</div>', body, a)
    assert old not in a, old
    if sub == 'ko/':  # the heading font is a subset without these syllables: one plain font for the whole page
        a = a.replace('</head>', '<style>.priv h1,.priv h2{font-family:inherit}</style>\n</head>', 1)
    (O / sub / 'account-rules.html').write_text(a + b, encoding='utf8')
    for f in ('index.html', 'website-privacy.html', 'account-rules.html'):
        p = O / sub / f
        t = re.sub('<!--ar-foot-->.*?<!--/ar-foot-->', '', p.read_text(encoding='utf8'))
        i = t.index('<footer>')
        m = re.search(rf'<a href="/{sub}website-privacy\.html">[^<]*</a>', t[i:])
        assert m, p
        e = i + m.end()
        p.write_text(t[:e] + f'<!--ar-foot-->{foot}<!--/ar-foot-->' + t[e:], encoding='utf8')
sm = O / 'sitemap.xml'
t = sm.read_text(encoding='utf8')
print('sitemap has website-privacy:', 'website-privacy' in t)
