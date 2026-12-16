import json,html,base64,io
from PIL import Image
from playwright.sync_api import sync_playwright
R='/home/claude/mandarin-reads/assets/content/'
t=json.load(open(R+'texts/dynasties09.json'));print(t['title_zh'],t['title_en'],t['level'])
ref=Image.open('/mnt/user-data/uploads/mandarin-reads/pics/appstore-screenshots/7_red_chamber.png').convert('RGB')
W,H=ref.size
top=ref.crop((0,131,W,320));bot=ref.crop((0,2316,W,2520))
c=Image.open(R+'images/dynasties09.jpg').convert('RGB');b=io.BytesIO();c.save(b,'JPEG',quality=94);im=base64.b64encode(b.getvalue()).decode()
bh=2291-top.height-bot.height
def ln(s): 
  o='';ws=[w for p in s['phrases'] for w in p['words']]
  for w in ws: o+=f'<ruby>{w["h"]}<rt>{w.get("py") or "&nbsp;"}</rt></ruby>'
  return f'<p class=z>{o}<span class=e>EN</span></p>'
S=t['sentences'][:4]
for s in S: print(''.join(w['h'] for p in s['phrases'] for w in p['words']),'|',s['en'])
h=f'''<meta charset=utf-8><style>@font-face{{font-family:O;src:url(x)}}body{{margin:0;width:603px;height:{bh/2}px;overflow:hidden;background:#F7F9F6;color:#15221E;font-family:"Noto Sans SC","Noto Sans CJK SC",Inter,sans-serif}}
img{{width:603px;height:236px;object-fit:cover;object-position:50% 35%;display:block}}h1{{font-size:40px;margin:12px 28px 0;letter-spacing:2px;font-weight:700;line-height:1.35}}.s{{margin:2px 28px 12px;color:#576B62;font:500 25px/34px Inter,"Noto Sans",sans-serif;letter-spacing:1px}}
.z{{margin:0 22px 0 34px;font-size:38px;font-weight:600;line-height:2.16}}ruby{{margin-right:8px;ruby-align:center}}rt{{font:600 21.5px/1 Inter,"Noto Sans",sans-serif;letter-spacing:.3px;padding-bottom:3px}}
.e{{display:inline-block;font:600 15px/1 Inter;border:1.6px solid #B9C7BF;border-radius:9px;padding:7px 10px;color:#576B62;vertical-align:8px;margin-left:12px}}
.t{{margin:2px 34px 24px 34px;border-left:3px solid #C4D1C9;padding-left:17px;color:#0F766E;font:600 28px/42px Inter,sans-serif;letter-spacing:.6px}}</style>
<img src="data:image/jpeg;base64,{im}"><h1>{t['title_zh']}</h1><p class=s>{html.escape(t['title_en'])} · HSK {t['level']}</p>{ln(S[0])}<p class=t>{html.escape(S[0]['en'])}</p>{''.join(ln(s) for s in S[1:])}'''
with sync_playwright() as p:
  g=p.chromium.launch().new_page(viewport={'width':603,'height':bh//2+1},device_scale_factor=2);g.set_content(h);g.wait_for_timeout(500);g.screenshot(path='mid.png')
m=Image.open('mid.png').convert('RGB').crop((0,0,W,bh))
o=Image.new('RGB',(W,2291));o.paste(top,(0,0));o.paste(m,(0,top.height));o.paste(bot,(0,top.height+bh));o.save('mr_phone.png');o.resize((603,1146)).save('ph.jpg')
