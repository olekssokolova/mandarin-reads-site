#!/usr/bin/env python3
"""독서한어 is live on Google Play: give every ko/ page a Google Play button next to the App Store one.
   python3 _src/ko_android_live.py          dry run (counts)
   python3 _src/ko_android_live.py go       write
Run only once the app is public on Google Play (a Play link to an unreleased app shows 'not found')."""
import re,sys,glob,json
go='go' in sys.argv
PKG='com.dokseohaneo.dokseo_haneo'
AS='https://apps.apple.com/app/id6843564481'
play=lambda m:f'https://play.google.com/store/apps/details?id={PKG}&amp;referrer=utm_source%3Dwebsite%26utm_medium%3D{m}'
T={  # old -> new texts (also in _src/gen.py)
 '독서한어 iPhone 앱이 App Store에 나왔습니다. 앱에는':'독서한어 앱이 Google Play와 App Store에 나왔습니다. 앱에는',
 'iPhone 앱은 App Store에서 받을 수 있고, 무료 글은':'Android 앱은 Google Play에서, iPhone 앱은 App Store에서 받을 수 있고, 무료 글은',
 'iPhone 앱은 지금 App Store에서 받을 수 있습니다. 아래에서':'Android 앱은 Google Play, iPhone 앱은 App Store에서 받을 수 있습니다. 아래에서',
 'iPhone 앱은 App Store에서 받을 수 있습니다. Android 앱은 준비 중이며, Google Play에 공개되면 이 페이지에 다운로드 버튼이 생깁니다.':'Android 앱은 Google Play에서, iPhone 앱은 App Store에서 받을 수 있습니다. 이 페이지의 버튼을 누르면 바로 열립니다.',
 '계정이 없나요? 앱이 출시되면 앱에서 가입할 수 있어요.':'계정이 없나요? 앱에서 가입할 수 있어요.',
}
n=dict(pages=0,buttons=0,ap=0,texts=0,ld=0)
for f in sorted(glob.glob('ko/*.html')+glob.glob('ko/hsk-?/*.html')):
    h=x=open(f,encoding='utf8',newline='').read()
    m=re.search(r'ko/(hsk-(\d))',f); med=f'hsk{m.group(2)}' if m else ('home' if f.endswith('index.html') else 'site')
    old=f'<a class="btn" href="{AS}">App Store에서 받기</a><p class="soon">Android 버전은 곧 출시됩니다</p>'
    new=f'<a class="btn" href="{play(med)}">Google Play에서 받기</a><a class="btn" href="{AS}">App Store에서 받기</a>'
    n['buttons']+=x.count(old); x=x.replace(old,new)
    c=len(re.findall(r'<a class="ap" href="'+re.escape(AS)+'"',x)); n['ap']+=c
    x=x.replace(f'<a class="ap" href="{AS}"',f'<a class="ap" href="{play(med)}"')
    for a,b in T.items(): n['texts']+=x.count(a); x=x.replace(a,b)
    if '"operatingSystem": "iOS"' in x:
        x=x.replace('"operatingSystem": "iOS"','"operatingSystem": "Android, iOS"')
        x=x.replace(f'"installUrl": "{AS}"',f'"installUrl": "https://play.google.com/store/apps/details?id={PKG}"')
        x=x.replace(f'"sameAs": ["{AS}"',f'"sameAs": ["https://play.google.com/store/apps/details?id={PKG}", "{AS}"'); n['ld']+=1
    x=x.replace('"play": null',f'"play": "https://play.google.com/store/apps/details?id={PKG}&referrer=utm_source%3Dwebsite%26utm_medium%3Daccount"')
    if x!=h:
        n['pages']+=1
        if go: open(f,'w',encoding='utf8',newline='').write(x)
print(n, 'written' if go else '(dry run)')
