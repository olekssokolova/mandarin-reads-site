import json,re
C='/home/claude/doc-hoa/assets/content/texts/'
FIX={'十二生肖里有老鼠，':'Trong mười hai con giáp Trung Quốc có chuột,'}
X=dict(
quarrel01=('HSK 4 · Lời khuyên tai hại','Cãi nhau bằng tiếng Trung','Bạn cãi nhau<br>có to tiếng không?',['THẬT TO!','3 câu!','1 câu','cả tòa nhà','Gâu! Gâu!','Tôi có lý!','nửa tiếng','kho hàng','để mai…']),
quarrel02=('HSK 4 · Lời khuyên tai hại','Làm sao để gây sự?','Bạn có quen ai<br>như Tiểu Bàn không?',['vùng Đông Bắc Trung Quốc','Nhìn chằm chằm!','Nhìn cái gì?','Nhìn mày đấy, thì sao!','nhìn','thì sao?','Chậm quá!','rảnh quá à?']),
firstaid01=('Truyện HSK 4','Số khẩn cấp ở Trung Quốc','Đố bạn:<br>119 là số gì?',['gọi điện thoại','Đến nhanh lên!','Ở nhà!','20 triệu dân','cứu hỏa','cấp cứu','công an','tai nạn giao thông','địa chỉ trước','chuyện gì xảy ra','Đừng cúp máy trước!']),
firstaid02=('Truyện HSK 4','Dầu bốc cháy? Đừng dùng nước!','Bếp nhà bạn<br>có nắp vung không?',['Phụt!','DỪNG LẠI!','Đừng dùng nước!','tắt rồi','Bắn tung tóe!','nắp vung','tắt bếp','không có nắp…']),
soundtales01=('Truyện dân gian · HSK 4','Lười đến mức không buồn ăn','Bạn lười<br>đến mức nào?',['Khò… khò…','chiếc bánh thật to','Ngày thứ 5','ục ục','Ơ?','xoay một cái là được','ÙNG ỤC!','mệt quá…','Ngày thứ 7','nổ đom đóm mắt ★ ★ ★']),
soundtales02=('Truyện dân gian · HSK 4','Vì sao mèo đuổi chuột?','Nhưng ở Việt Nam<br>có năm Mèo đấy!',['có chuột','không có mèo?!','Gọi tớ dậy nhé!','Cứ yên tâm!','Ò…','Vèo!','Phắt!','thứ nhất','thứ hai','Meo ao','Hết chỗ!','Con chuột khá lắm!']),
wakeup01=('Truyện HSK 4','Mỗi ngày một câu chuyện','Bạn sẽ đọc gì<br>cho em ấy nghe?',['em trai tôi','Bao giờ em tỉnh lại?','người thực vật','không phải cái cây','nghe được','Tỉnh dậy đi!','mỗi ngày một câu chuyện']),
wakeup02=('Truyện HSK 4','Ba cách chờ đợi','Điều gì cho bạn<br>hy vọng?',['A Triết = em trai tôi, đang hôn mê','chùa','mau tỉnh lại','châm cứu','không dám chắc','cũng là một vị thuốc','bà: lên chùa','bác sĩ: châm cứu','tôi: kể chuyện']),
animalminds01=('HSK 4 · Chuyện có thật','Con ngựa biết làm toán','Thú cưng của bạn<br>thông minh cỡ nào?',['','','bình phong','cộc cộc cộc cộc…','Nó nhìn mặt người!','ngẩng đầu','Dừng!','cũng là thông minh!','Ai đang nghiên cứu ai?']),
animalminds02=('HSK 4 · Chuyện có thật','Đàn sếu bay theo máy bay','Loài vật nào làm bạn<br>ngạc nhiên nhất?',['in dấu','Mẹ ơi!','Giáo sư Lorenz','bãi cỏ','sông','bơi','chỉ còn 20 con','không có bố mẹ','máy bay dạy bay','1.000 km về phía nam','Nhớ đường rồi!']),
sports01=('HSK 4 · Thể thao','Bóng đá ra đời ở đâu?','Bạn giải thích được<br>luật việt vị không?',['bí mật','hơn 2.000 năm trước','xúc cúc: “đá bóng”','Lâm Truy, Sơn Đông','11 mét','rất gần','rất xa!','việt vị','vẫn không hiểu…','Bóng là của bạn!']),
sports02=('HSK 4 · Thể thao','Đôi tay vẫn nhớ','Đôi tay bạn<br>còn nhớ điều gì?',['40 điểm!','Lại đây, tôi dạy cho!','','giỏ đựng đào','trèo thang','gập cổ tay xuống','hũ bánh quy','Vào rồi!','đôi tay vẫn nhớ']))
def vi(i,P):
  d=json.load(open(C+i+'.json'));M={''.join(w['h'] for w in p['words']):p['vi'] for s in d['sentences'] for p in s['phrases']};M.update(FIX)
  for p in P: p['en']=M[p.get('z') or ''.join(w['h'] for w in p['w'])]
d=json.loads(open('data.js').read()[9:]);vi('cooking',d['ph']);open('data_vi.js','w').write('window.D='+json.dumps(d,ensure_ascii=False))
for i,(c,h,e,P) in X.items():
  d=json.load(open(f'v/{i}.json'));assert len(P)==len(d['pop']),(i,len(P),len(d['pop']));vi(i,d['ph'])
  for p,r in zip(d['pop'],P): p['en']=r
  d.update(chip=c,hook=h,end=e);json.dump(d,open(f'vi/{i}.json','w'),ensure_ascii=False)
FF=''.join(f"@font-face{{font-family:Out;font-weight:{w};src:url(vi/f/be-vietnam-pro-{s}-{w}-normal.woff2);unicode-range:{u}}}" for w in(500,700,800) for s,u in(('latin','U+0000-00FF,U+2000-206F,U+2605'),('latin-ext','U+0100-0101,U+0104-0127,U+012A-0167,U+016A-019F,U+01A2-01AE,U+01B1-02FF'),('vietnamese','U+0102-0103,U+0110-0111,U+0128-0129,U+0168-0169,U+01A0-01A1,U+01AF-01B0,U+0300-0301,U+0303-0304,U+0308-0309,U+0323,U+0329,U+1EA0-1EF9,U+20AB')))
def conv(src,dst,sub):
  t=open(src).read();t=re.sub(r'(@font-face\{[^}]*\}\s*)+',lambda m:FF,t,count=1)
  for a,b in sub: assert a in t,(src,a[:60]);t=t.replace(a,b)
  open(dst,'w').write(t)
col=[('#d91a3c','#1b7459'),('#ffc93c','#ffb3cf'),('#b3122f','#1b7459'),('color:#0f6b56','color:#b5205a'),('background:#fbf5ea','background:#eef8f2'),('ru/icon.png','vi/icon.png')]
foot='<div style="font:700 44px/56px Out;margin-top:34px">HSK 1–6 · mandarinreads.com/vi</div>'
conv('gen_ru.html','gen_vi.html',col+[("${/^(firstaid02|wakeup02)$/.test(d.id)?'Первая серия бесплатно':'Вся история бесплатно'}<br>в <span style=\"font-weight:800\">«Читай Китай»</span>",'Đọc truyện này miễn phí<br>trong <span style="font-weight:800">Đọc Hoa</span>'),('<div style="font:700 54px/66px Out;margin-top:26px">Напиши в комментариях</div>',''),('<div style="font:700 44px/56px Out;margin-top:34px">HSK 1–6 · в Google Play</div>',foot),("'Ая'","'Ạế'")])
conv('page_ru.html','page_vi.html',col[:1]+col[1:]+[('История HSK 3','Truyện HSK 3'),('<span>Соль или сахар?</span>','<span>Muối hay đường?</span>'),('data_ru.js','data_vi.js'),("'север'","'miền Bắc'"),("'юг'","'miền Nam'"),("'солёный'","'mặn'"),("'сладкий'","'ngọt'"),('Так соль<br>или сахар?','Vậy là muối<br>hay đường?'),('<div style="font:700 54px/66px Out;margin-top:26px">Напиши в комментариях</div>',''),('Вся история бесплатно<br>в <span style="font-weight:800">«Читай Китай»</span>','Đọc truyện này miễn phí<br>trong <span style="font-weight:800">Đọc Hoa</span>'),('<div style="font:700 44px/56px Out;margin-top:34px">HSK 1–6 · в Google Play</div>',foot)])
for f in('gen_vi.html','page_vi.html'): print(f,re.findall(r'[А-Яа-яё«»]+',open(f).read())[:20])
