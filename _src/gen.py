import json,html,subprocess,os,shutil
from reader import Ed,U,short,AUD
from acct_text import A as AC,KEY
from sitepriv import SP
from videos import panel
import articles as AT
from pathlib import Path
H=Path('/home/claude'); esc=lambda s:html.escape(s,quote=True)
UP='/mnt/user-data/uploads/mandarin-reads/pics/appstore-screenshots/'
play=lambda i,c:f'https://play.google.com/store/apps/details?id={i}&amp;referrer=utm_source%3Dwebsite%26utm_medium%3D{c}'
S={
'mr':dict(repo='mandarin-reads',out='mandarin-reads-site',sub='',k='en',lang='en',base='https://mandarinreads.com/',
 app='MandarIN Reads',full='MandarIN Reads: Learn Chinese',pkg='com.mandarinreads.app',mail='mandarinreads.support@gmail.com',yt='https://www.youtube.com/@mandarinreads',
 logo='store_graphics/icon_512.png',
 title='MandarIN Reads: learn Chinese by reading graded stories, HSK 1 to 6',
 desc='MandarIN Reads is an app for Android and iPhone for learning Chinese by reading: nearly 2,000 graded stories for HSK 1 to 6 with pinyin, English translation and audio. Free to start.',
 h1='Learn Chinese by reading stories you can follow',
 lead='MandarIN Reads is an app for Android and iPhone with nearly 2,000 Chinese stories sorted by HSK level. Tap a word for its meaning, show or hide the pinyin, and listen as you read.',
 cta='Get it on Google Play',under='Free to download. Free stories at every HSK level.',
 try_h='Try a line',try_p='Tap any word.',
 shots_h='Inside the app',shots=[(UP+'1_home.png','Library with story series and texts for each HSK level'),(UP+'2_reader.png','Tap a word to see its pinyin, meaning and part of speech'),('/home/claude/sites/mr_phone.png','Dynasties of China: the Three Kingdoms, with pinyin and an English translation'),(UP+'3_review.png','Review the words you saved with flashcards')],crop=130,
 feat_h='How reading works here',
 feat=[('Choose your level','Stories run from HSK 1 to HSK 6. Start with a coffee order of 23 characters and work up to full-length articles.'),('Tap what you don’t know','Every word opens its pinyin, meaning and part of speech. Every sentence has an English translation you can open or leave closed.'),('Listen while you read','Each word lights up as it is spoken. Slow the audio down when you need to.'),('Keep the new words','Save words as you go and review them with flashcards. A reading streak tracks your days.')],
 ser_h='Stories worth finishing',ser_p='Many texts belong to a series, so there is always a next episode: a newcomer’s first weeks in Beijing, a tea master’s student, Grandpa’s tales of strange trades, Chinese fairy tales, Dream of the Red Chamber, plus science, history and modern slang.',
 lev_h='Read a free story now',lev_p='Five free stories for each level and the first two episodes of every series, with audio, pinyin and translation.',
 lev=lambda n:f'HSK {n} reading practice',ltitle=lambda n:f'HSK {n} reading practice: free Chinese stories with pinyin | MandarIN Reads',
 ldesc=lambda n,a,b:f'Free HSK {n} reading practice: “{a}”, “{b}” and more Chinese stories with audio, pinyin, word meanings and English translation.',
 lh1=lambda n:f'HSK {n} reading practice',llead='Read in Chinese first. Tap a word for its meaning, then open the translation to check yourself.',
 names=['First steps','Everyday life','Short stories','Longer stories','Real topics','Fluent reading'],
 pin='Hide pinyin',pin2='Show pinyin',tr='Show translation',tr2='Hide translation',chars='characters',note='Language note',more='Read more stories like these',morep='The app has many more stories at this level, every episode of each series, and flashcards for the words you save.',
 faq_h='Questions',faq=[('Is MandarIN Reads free?','The app is free to download. Five texts at every HSK level and the first two episodes of every series are free. A monthly or yearly subscription opens everything else.'),('Which level should I start with?','Open the first story in a level. If you understand most of it without tapping, go up one level. If you tap more than a few words in each sentence, go down one.'),('Can I read without pinyin?','Yes. You can hide the pinyin and still tap any word when you want to check it.'),('Which phones does it work on?','Android phones and tablets through Google Play, and iPhone through the App Store.'),('Is it an official HSK app?','No. MandarIN Reads is independent and is not connected with the organisers of the HSK exam. The levels are a guide to difficulty.')],
 other=('Учите китайский на русском?','Our Russian edition:','https://olekssokolova.github.io/chitay-kitay-pages/','Читай Китай'),
 ytl='Watch story videos on YouTube',priv='Privacy policy',dele='Delete your account',home='Home',contact='Contact',
 tryid=('driving',0),pick={1:('cafe','cat'),2:('trip','evcharge2'),3:('driving','cooking'),4:('midautumn','wechat'),5:('cooking5','pclexicon5'),6:('l6slang2','l6blogger1')}),
'ck':dict(repo='chitay-kitay',out='mandarin-reads-site/ru',sub='ru/',k='ru',lang='ru',base='https://mandarinreads.com/ru/',
 app='Читай Китай',full='Читай Китай: китайский по HSK',pkg='com.chitaykitay.chitay_kitay',mail='chitaykitay.support@gmail.com',yt='https://www.youtube.com/@chitaykitay',
 logo='store_graphics/icon_512.png',
 title='Читай Китай — приложение для изучения китайского через чтение, HSK 1–6',
 desc='«Читай Китай» (Chitay Kitay) — приложение для Android и iPhone: почти 1900 текстов на китайском по уровням HSK 1–6 с пиньинем, переводом на русский и озвучкой. Начать можно бесплатно.',
 h1='Учите китайский, читая понятные истории',
 lead='«Читай Китай» (Chitay Kitay) — приложение для Android и iPhone, в котором почти 1900 текстов на китайском по уровням HSK. Нажмите на слово, чтобы увидеть перевод, включите или скройте пиньинь и слушайте озвучку.',
 cta='Скачать в Google Play',under='Скачать можно бесплатно. Бесплатные тексты есть на каждом уровне HSK.',
 try_h='Попробуйте',try_p='Нажмите на любое слово.',
 shots_h='Как выглядит приложение',shots=[('@screenshot_3_library_hsk4.jpg','Библиотека: серии и тексты по уровням HSK'),('@screenshot_1_fengshui_gongfu.jpg','Текст с пиньинем и переводом предложений'),('@screenshot_2_huangdi_neijing.jpg','Рассказ о трактате «Хуанди Нэйцзин»'),('@screenshot_4_flashcards.jpg','Повторение слов по карточкам')],crop=None,
 feat_h='Как здесь учиться',
 feat=[('Выберите уровень','Тексты идут от HSK 1 до HSK 6: от заказа кофе в 23 иероглифа до больших статей.'),('Нажимайте на незнакомое','У каждого слова есть пиньинь и перевод. Перевод предложения можно открыть, а можно не подглядывать.'),('Слушайте и читайте','Слово подсвечивается, когда его произносят. Если диктор говорит быстро, замедлите звук.'),('Запоминайте слова','Сохраняйте новые слова и повторяйте их по карточкам.')],
 ser_h='Истории, которые хочется дочитать',ser_p='Многие тексты собраны в серии с продолжением: рассказы о чае, дедушкины рассказы о странных ремёслах, китайские сказки, «Сон в красном тереме», «Троецарствие», детективы, фантастика и юмор.',
 lev_h='Прочитайте текст прямо сейчас',lev_p='Бесплатные тексты для каждого уровня и первые два эпизода каждой серии: с озвучкой, пиньинем и переводом.',
 lev=lambda n:f'Тексты HSK {n}',ltitle=lambda n:f'Тексты на китайском HSK {n} с пиньинем и переводом | Читай Китай',
 ldesc=lambda n,a,b:f'Бесплатные тексты на китайском, HSK {n}: «{a.strip("«»")}», «{b.strip("«»")}» и другие. С озвучкой, пиньинем и переводом на русский.',
 lh1=lambda n:f'Тексты на китайском для HSK {n}',llead='Сначала прочитайте по-китайски. Нажмите на слово, чтобы увидеть перевод, а потом откройте перевод предложений и проверьте себя.',
 names=['Первые шаги','Повседневная жизнь','Короткие рассказы','Свободнее','Почти свободно','Свободное чтение'],
 pin='Скрыть пиньинь',pin2='Показать пиньинь',tr='Показать перевод',tr2='Скрыть перевод',chars='знаков',note='Комментарий',more='Читайте дальше в приложении',morep='Там много других текстов этого уровня, все эпизоды каждой серии и карточки для сохранённых слов.',
 faq_h='Вопросы и ответы',faq=[('Приложение бесплатное?','Скачать его можно бесплатно. Бесплатные тексты есть на каждом уровне HSK, и у каждой серии открыты первые два эпизода. Остальное открывает подписка.'),('С какого уровня начать?','Откройте первый текст уровня. Если почти всё понятно без подсказок, переходите на уровень выше. Если в каждом предложении много незнакомых слов, вернитесь на уровень ниже.'),('Можно ли читать без пиньиня?','Да. Пиньинь можно скрыть, а перевод слова всё равно откроется по нажатию.'),('На каких телефонах оно работает?','На телефонах и планшетах Android, через Google Play. Версия для iPhone готова и скоро появится в App Store.'),('Это официальное приложение HSK?','Нет. «Читай Китай» — независимое приложение, не связанное с организаторами экзамена HSK. Уровни показывают примерную сложность.')],
 other=('Learning in English?','The English edition:','https://mandarinreads.com/','MandarIN Reads'),
 ytl='Наши видео на YouTube',priv='Политика конфиденциальности',dele='Удаление аккаунта',home='Главная',contact='Связаться с нами',
 tryid=('campus',0),pick={1:('cafe','family'),2:('trip','hospital'),3:('campus','famoususy3'),4:('wechat','chengyu_spear4'),5:('cooking5','pclexicon5'),6:('l6slang1','l6colloc1')}),
}

S['mr'].update(tab='English',privu='/privacy.html',delu='/delete-account.html',saying='Read ten thousand scrolls, walk ten thousand miles.',seo_soon='')
S['ck'].update(tab='Русский',privu='https://olekssokolova.github.io/chitay-kitay-pages/privacy.html',delu='https://olekssokolova.github.io/chitay-kitay-pages/delete-account.html',saying='Прочитай десять тысяч свитков, пройди десять тысяч ли.')
S['vi']=dict(repo='doc-hoa',out='mandarin-reads-site/vi',sub='vi/',k='vi',lang='vi',base='https://mandarinreads.com/vi/',tab='Tiếng Việt',hv='hv',
 app='Đọc Hoa',full='Đọc Hoa',pkg='com.dochoa.doc_hoa',mail='mandarinreads.support@gmail.com',yt=None,logo='store_graphics/icon_512.png',
 privu='https://olekssokolova.github.io/doc-hoa-site/privacy.html',delu='https://olekssokolova.github.io/doc-hoa-site/delete-account.html',
 saying='Đọc vạn quyển sách, đi vạn dặm đường.',
 title='Đọc Hoa: học tiếng Trung qua đọc truyện, HSK 1 đến HSK 6',
 desc='Đọc Hoa là ứng dụng cho Android và iPhone giúp người Việt học tiếng Trung qua đọc: hơn 1.900 bài theo cấp độ HSK 1–6, có pinyin, âm Hán Việt, nghĩa tiếng Việt và bài nghe. Bắt đầu miễn phí.',
 h1='Học tiếng Trung bằng những câu chuyện vừa sức',
 lead='Đọc Hoa là ứng dụng cho Android và iPhone với hơn 1.900 bài đọc tiếng Trung xếp theo cấp độ HSK. Chạm vào một từ để xem pinyin, âm Hán Việt và nghĩa tiếng Việt, rồi vừa đọc vừa nghe.',
 cta='Tải trên Google Play',under='Tải miễn phí. Cấp độ HSK nào cũng có bài đọc miễn phí.',
 try_h='Thử một câu',try_p='Chạm vào từ bất kỳ.',
 shots_h='Bên trong ứng dụng',shots=[('/mnt/user-data/uploads/Downloads/doc-hoa/appstore-ios-1.0/1-thu-vien.png','Thư viện: loạt truyện và bài đọc theo cấp độ HSK'),('/mnt/user-data/uploads/Downloads/doc-hoa/appstore-ios-1.0/2-the-tu.png','Chạm vào từ để xem pinyin, âm Hán Việt và nghĩa'),('/home/claude/sites/vi_phone.png','Chuyện về trà: trà hoa nhài, kèm bản dịch tiếng Việt'),('/mnt/user-data/uploads/Downloads/doc-hoa/appstore-ios-1.0/4-on-tap.png','Ôn lại từ đã lưu bằng thẻ ghi nhớ')],crop=130,
 feat_h='Cách học với Đọc Hoa',
 feat=[('Chọn cấp độ của bạn','Bài đọc trải từ HSK 1 đến HSK 6: từ một lần gọi cà phê dài 23 chữ đến những bài dài trọn vẹn.'),('Tận dụng âm Hán Việt','Mỗi từ đều có âm Hán Việt, như 学生 là “học sinh”. Nhiều từ bạn đã biết sẵn mà không hay.'),('Vừa đọc vừa nghe','Từ đang được đọc sẽ sáng lên. Bạn có thể cho chậm lại khi cần.'),('Giữ lại từ mới','Lưu từ khi đọc rồi ôn bằng thẻ ghi nhớ. Chuỗi ngày đọc giúp bạn giữ thói quen.')],
 ser_h='Truyện dài tập để đọc tiếp',ser_p='Nhiều bài thuộc các loạt truyện nhiều tập: chuyện về trà, nghề xưa ông kể, Chuyện Liêu Trai, Tây du ký, Hồng lâu mộng, câu chuyện đằng sau thành ngữ, cùng khoa học, lịch sử và từ lóng mới.',
 lev_h='Đọc thử ngay bây giờ',lev_p='Năm bài miễn phí ở mỗi cấp độ và hai tập đầu của mỗi loạt truyện, có bài nghe, pinyin, âm Hán Việt và bản dịch.',
 lev=lambda n:f'Bài đọc HSK {n}',ltitle=lambda n:f'Bài đọc tiếng Trung HSK {n} có pinyin và dịch nghĩa | Đọc Hoa',
 ldesc=lambda n,a,b:f'Bài đọc tiếng Trung HSK {n} miễn phí: “{a}”, “{b}” và nhiều bài khác, có bài nghe, pinyin, âm Hán Việt và bản dịch tiếng Việt.',
 lh1=lambda n:f'Bài đọc tiếng Trung HSK {n}',llead='Hãy đọc tiếng Trung trước. Chạm vào từ để xem nghĩa, rồi mở bản dịch để tự kiểm tra.',
 names=['Bước đầu','Đời sống hằng ngày','Truyện ngắn','Truyện dài hơn','Chủ đề thực tế','Đọc trôi chảy'],
 pin='Ẩn pinyin',pin2='Hiện pinyin',tr='Hiện bản dịch',tr2='Ẩn bản dịch',chars='chữ',note='Ghi chú cho người Việt',more='Đọc tiếp trong ứng dụng',morep='Ứng dụng có nhiều bài khác cùng cấp độ, đủ các tập của từng loạt truyện và thẻ ghi nhớ cho những từ bạn lưu.',
 faq_h='Câu hỏi thường gặp',faq=[('Đọc Hoa có miễn phí không?','Ứng dụng tải miễn phí. Năm bài ở mỗi cấp độ HSK và hai tập đầu của mỗi loạt truyện đều miễn phí. Gói đăng ký theo tháng hoặc theo năm mở khóa phần còn lại.'),('Tôi nên bắt đầu từ cấp độ nào?','Mở bài đầu tiên của một cấp độ. Nếu hiểu gần hết mà không cần chạm vào từ, hãy lên một cấp. Nếu câu nào cũng có nhiều từ lạ, hãy xuống một cấp.'),('Âm Hán Việt giúp gì cho tôi?','Rất nhiều từ tiếng Việt có gốc Hán. Khi thấy âm Hán Việt, bạn dễ đoán nghĩa và nhớ từ tiếng Trung lâu hơn.'),('Ứng dụng chạy trên điện thoại nào?','Điện thoại và máy tính bảng Android (tải qua Google Play), iPhone và iPad (tải trên App Store).'),('Đây có phải ứng dụng chính thức của HSK không?','Không. Đọc Hoa là ứng dụng độc lập, không liên kết với đơn vị tổ chức kỳ thi HSK. Cấp độ chỉ để tham khảo độ khó.')],
 ytl=None,priv='Chính sách quyền riêng tư',dele='Xóa tài khoản',
 tryid=('campus',0),pick={1:('cafe','family'),2:('trip','hospital'),3:('driving','campus'),4:('wechat','chengyu_spear4'),5:('cooking5','pclexicon5'),6:('l6slang2','l6blogger1')})
KS='/home/claude/chinese-reader-ko/store_graphics/screenshots/'
S['ko']=dict(repo='chinese-reader-ko',out='mandarin-reads-site/ko',sub='ko/',k='ko',lang='ko',base='https://mandarinreads.com/ko/',tab='한국어',hv='hj',soon=False,
 app='독서한어',full='독서한어',pkg='com.dokseohaneo.dokseo_haneo',mail='dokseohaneo.support@gmail.com',yt=None,logo='store_graphics/icon_512.png',
 privu='https://olekssokolova.github.io/Korean-Mandarin/privacy.html',delu='https://olekssokolova.github.io/Korean-Mandarin/delete-account.html',
 saying='만 권의 책을 읽고 만 리 길을 걷는다.',
 title='독서한어: 읽으면서 배우는 중국어, HSK 1~6급',
 desc='독서한어는 한국인을 위한 중국어 읽기 앱입니다. HSK 1~6급 수준별 글을 병음, 한자음, 한국어 번역과 함께 읽습니다. Android 앱은 Google Play에서, iPhone 앱은 App Store에서 받을 수 있고, 무료 글은 지금 바로 읽어 볼 수 있습니다.',
 h1='읽으면서 배우는 중국어',
 lead='독서한어는 HSK 급수에 맞춘 중국어 이야기를 읽는 Android·iPhone 앱입니다. 단어를 누르면 병음과 한자음, 한국어 뜻이 바로 나오고, 글을 들으면서 읽을 수 있습니다.',
 cta='Google Play에서 받기',under='Android 앱은 Google Play, iPhone 앱은 App Store에서 받을 수 있습니다. 아래에서 무료 글을 먼저 읽어 보세요.',
 try_h='한 문장 읽어 보기',try_p='아무 단어나 눌러 보세요.',
 shots_h='앱 미리 보기',shots=[(KS+'dokseo2_1_library.png','HSK 급수별로 글을 고르는 서재'),(KS+'dokseo2_3_reader_honglou.png','병음과 한자음이 함께 나오는 「홍루몽」'),(KS+'dokseo2_4_word_popup.png','단어를 누르면 나오는 뜻과 한자음'),(KS+'dokseo2_5_review.png','저장한 단어를 카드로 복습')],crop=0,
 feat_h='이렇게 배웁니다',
 feat=[('내 급수에서 시작하기','23자짜리 커피 주문 대화부터 긴 글까지, HSK 1급에서 6급까지 이어집니다.'),('이미 아는 한자음 활용하기','단어마다 한자음이 붙어 있습니다. 学生은 학생, 图书馆은 도서관처럼 아는 단어를 금방 알아볼 수 있습니다.'),('들으면서 읽기','지금 읽어 주는 단어가 함께 표시됩니다. 빠르면 속도를 늦출 수 있습니다.'),('새 단어 남기기','읽다가 단어를 저장하고 카드로 복습합니다. 연속 독서 기록이 습관을 도와줍니다.')],
 ser_h='다음 화가 궁금한 시리즈',ser_p='많은 글이 여러 화로 이어집니다. 차 이야기, 할아버지가 들려주는 옛 직업 이야기, 중국 옛이야기, 「홍루몽」, 그리고 과학과 역사, 신조어까지 만날 수 있습니다.',
 lev_h='지금 바로 읽어 보기',lev_p='급수마다 무료 글 다섯 편과 시리즈의 1~2화를 듣기, 병음, 한자음, 번역과 함께 읽을 수 있습니다.',
 lev=lambda n:f'HSK {n}급 읽기',ltitle=lambda n:f'HSK {n}급 중국어 읽기 연습: 병음·한자음·번역 | 독서한어',
 ldesc=lambda n,a,b:f'HSK {n}급 무료 중국어 읽기 글 ‘{a}’, ‘{b}’ 등. 듣기, 병음, 한자음, 단어 뜻, 한국어 번역이 함께 있습니다.',
 lh1=lambda n:f'HSK {n}급 중국어 읽기 연습',llead='먼저 중국어로 읽어 보세요. 모르는 단어는 눌러서 뜻을 보고, 번역을 열어 확인하면 됩니다.',
 names=['첫걸음','일상생활','짧은 이야기','조금 더 긴 이야기','다양한 주제','유창하게 읽기'],
 pin='병음 숨기기',pin2='병음 보기',tr='번역 보기',tr2='번역 숨기기',chars='자',note='한국인 학습자를 위한 노트',more='앱에서 더 많은 글을 만나 보세요',morep='독서한어 앱이 Google Play와 App Store에 나왔습니다. 앱에는 급수마다 더 많은 글과 시리즈의 모든 화, 단어 카드가 있습니다.',
 faq_h='자주 묻는 질문',faq=[('어디에서 받을 수 있나요?','Android 앱은 Google Play에서, iPhone 앱은 App Store에서 받을 수 있습니다. 이 페이지의 버튼을 누르면 바로 열립니다.'),('무료인가요?','다운로드는 무료입니다. HSK 급수마다 글 다섯 편과 모든 시리즈의 1~2화를 무료로 읽을 수 있고, 나머지는 구독으로 이용합니다.'),('한자음이 왜 도움이 되나요?','한국어에는 한자어가 많아서, 한자음을 보면 중국어 단어의 뜻을 짐작하고 기억하기가 쉬워집니다.'),('어떤 급수부터 시작하면 좋을까요?','한 급수의 첫 글을 읽어 보세요. 단어를 거의 누르지 않고 이해된다면 한 급수 올리고, 문장마다 모르는 단어가 많다면 한 급수 내리세요.'),('HSK 공식 앱인가요?','아니요. 독서한어는 HSK 시험 주관 기관과 관계없는 독립 앱입니다. 급수는 난이도를 보여 주는 기준입니다.')],
 ytl=None,priv='개인정보처리방침',dele='계정 삭제',
 tryid=('campus',0),pick={1:('cafe','cat'),2:('trip','weatherapp2'),3:('famoususy3','campus'),4:('wechat','midautumn'),5:('cooking5','travel5'),6:('l6slang2','l6colloc1')})
SC='mandarin-reads'
STR='journey01 idioms01 destinations02 quarrel01 festivals01 futurevisions02 money01 mythancient01 sports01 animalminds02'.split()
GR='redchamber01 tales01 tea02 dramas01 classics02 eateries01 soundtales02 craft01 modernzen01'.split()
for k_ in S: S[k_]['strip'],S[k_]['grid']=STR,GR
S['ko']['strip']='classics02 destinations02 quarrel01 futurevisions02 mythancient01 animalminds02 recipes01 soundtales02 craft01 tales01'.split()
S['ko']['grid']='redchamber01 games02 tea02 dramas01 eateries01 modernzen01 riddles01 wenxin01 construction02'.split()
for k_,n_ in (('mr',3),('ck',2),('vi',3),('ko',2)): S[k_]['hero']=n_
def series(c):
  d=json.load(open(H/c['repo']/'assets/content/series.json'));d=d['series'] if isinstance(d,dict) and 'series' in d else d
  return {x['id']:x for x in (d if isinstance(d,list) else [dict(v,id=i) for i,v in d.items()])}
def sname(c,x):
  t=x['title_'+c['k']]
  return t if x['id']=='quarrel' else t.split(':')[0].strip()
APPLE={'mr':'https://apps.apple.com/us/app/mandarin-reads/id6840886096','ck':None,'vi':'https://apps.apple.com/vn/app/%C4%91%E1%BB%8Dc-hoa/id6840551376','ko':'https://apps.apple.com/app/id6843564481'}  # App Store link once approved
APT={'mr':('Coming soon on the App Store','Get it on the App Store'),'ck':('Скоро в App Store','Скачать в App Store'),'vi':('Sắp có trên App Store','Tải trên App Store'),'ko':('','App Store에서 받기')}
ORD=['mr','vi','ko','ck']
NAVN=dict(mr='HSK {}',ck='HSK {}',vi='HSK {}',ko='{}급')

CSS=open('site.css').read()+AT.CSS; JS=open('site.js').read()
def sh(*a): subprocess.run(a,check=True)
def words(s,c):
  o=[]; hv=c.get('hv')
  for p in s['phrases']:
    for w in p['words']:
      if w.get('py'): o.append(f'<ruby tabindex="0" data-g="{esc((w.get(hv,"")+" · " if hv and w.get(hv) else "")+w.get("gl",""))}">{esc(w["h"])}<rt>{esc(w["py"])}</rt></ruby>')
      else: o.append(f'<span class="p">{esc(w["h"])}</span>')
  return ''.join(o)
def page(c,path,title,desc,body,ld,alts=None,tail=''):
  u=c['base']+path; key=next(a for a in S if S[a] is c); r='/'+c['sub']
  nav=''.join(f'<a href="{r}hsk-{n}.html"{" aria-current=page" if path.startswith(f"hsk-{n}") else ""}>{NAVN[key].format(n)}</a>' for n in range(1,7))
  al=alts or {a:path for a in S}
  alt=''.join(f'<link rel="alternate" hreflang="{S[a]["lang"]}" href="{S[a]["base"]}{p}">\n' for a,p in al.items())+f'<link rel="alternate" hreflang="x-default" href="{S["mr" if "mr" in al else key]["base"]}{al.get("mr",path)}">'
  lvp=path.split('/')[0].replace('.html','')+'.html' if path and path not in [x['path'] for x in AT.ART.values()] else ''
  art=f'<a href="{r}{AT.ART[key]["path"]}">{AT.ART[key]["foot"]}</a>' if key in AT.ART else ''
  tabs=''.join(f'<a class="t-{a}" lang="{x["lang"]}" href="/{x["sub"]}{al.get(a,lvp)}"{" aria-current=true" if a==key else ""}><img src="/{x["sub"]}img/icon.png" width="48" height="48" alt=""><span>{x["tab"]}</span></a>' for a,x in ((q,S[q]) for q in ORD))
  yt=f'<a href="{c["yt"]}">{c["ytl"]}</a>' if c['yt'] else ''
  gk={'mr':'en','ck':'ru'}.get(key,key); gw,gh=map(int,subprocess.check_output(['identify','-format','%w %h',f'g_{gk}.png']).split())
  mw,mh=map(int,subprocess.check_output(['identify','-format','%w %h','g_motto.png']).split())
  motto=f'<p class="silk l"><span class="au" style="--m:url(/img/gold/motto.webp?5)"><picture><source media="(min-width:641px) and (max-width:1100px)" srcset="/img/gold/motto2.webp?5"><img src="/img/gold/motto.webp?5" width="{mw}" height="{mh}" lang="zh-Hans" alt="读万卷书，行万里路"></picture></span></p>'
  mean=f'<p class="silk m"><span class="au"><img src="/img/gold/{gk}.webp?5" width="{gw}" height="{gh}" alt="{esc(c["saying"])}"></span></p>'
  others=''.join(f'<a lang="{x["lang"]}" href="/{x["sub"]}">{x["app"]} ({x["tab"]})</a>' for a,x in ((q,S[q]) for q in ORD) if a!=key)
  _ai=__import__('re').search(r'id(\d+)',APPLE.get(key) or '')
  banner=f'<meta name="apple-itunes-app" content="app-id={_ai.group(1)}">\n' if _ai else ''
  return f'''<!doctype html>
<html lang="{c['lang']}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<meta name="description" content="{esc(desc)}">
<link rel="canonical" href="{u}">
{alt}
<link rel="icon" href="{r}img/icon.png" type="image/png">
<link rel="apple-touch-icon" href="{r}img/icon.png">
<meta name="theme-color" content="#FBF1DE">
{banner}<meta property="og:type" content="website">
<meta property="og:site_name" content="{c['app']}">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(desc)}">
<meta property="og:url" content="{u}">
<meta property="og:image" content="{c['base']}img/{'og.jpg?5' if key=='mr' else 'feature.png'}">{'<meta property="og:image:width" content="1200">\n<meta property="og:image:height" content="630">\n<meta property="og:image:alt" content="MandarIN Reads: learn Chinese by reading, HSK 1 to 6">' if key=='mr' else ''}
<meta name="twitter:card" content="summary_large_image">
<link rel="stylesheet" href="/site.css?v=55">
<script type="application/ld+json">{json.dumps(ld,ensure_ascii=False)}</script>
</head>
<body class="{key}">
<div class="band"><img class="roll" src="/img/roll-l.webp" width="61" height="248" alt=""><img class="roll r" src="/img/roll-r.webp" width="61" height="248" alt=""><div class="strip-in">{motto}<nav class="tabs" aria-label="Language">{tabs}</nav>{mean}</div></div>
<header class="top"><div class="w"><a class="brand" href="{r}"><img src="{r}img/icon.png" width="38" height="38" alt="">{c['app']}</a><nav aria-label="HSK">{nav}</nav><button type="button" id="acct" class="acct" aria-haspopup="dialog"><svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="8" r="4.2"/><path d="M3.5 21c.6-5 4-7.5 8.500-7.500s7.900 2.500 8.500 7.500z"/></svg><span>{AC[key]['sin']}</span></button></div></header>
<main>
{body}
</main>
<footer><div class="w"><p class="links">{others}</p>
<p class="links">{art}{yt}<a href="{c['privu']}">{c['priv']}</a><a href="/{c['sub']}website-privacy.html">{SP[key][1]}</a><a href="{c['delu']}">{c['dele']}</a><a href="mailto:{c['mail']}">{c['mail']}</a></p></div></footer>
{tail}<div id="gloss" role="status" hidden></div>
<script type="application/json" id="acfg">{json.dumps(dict(ed=key,key=KEY[key],lang=c['lang'],priv=c['privu'],**{'del':c['delu']},sp='/'+c['sub']+'website-privacy.html',spt=SP[key][1],play=play(c['pkg'],'account').replace('&amp;','&') if c['pkg'] else None,t=AC[key]),ensure_ascii=False).replace('<','\\u003c')}</script>
<script src="/site.js?v=55"></script>
<script src="/account.js?v=55"></script>
</body>
</html>
'''
ED={a:Ed(a,c) for a,c in S.items()}; PAGES=[]
for key,c in S.items():
  ed=ED[key]; r='/'+c['sub']; R=H/c['repo']; O=H/c['out']; (O/'img').mkdir(parents=True,exist_ok=True); k=c['k']; T=lambda i:json.load(open(R/f'assets/content/texts/{i}.json'))
  sh('convert',str(R/c['logo']),'-resize','192x192',str(O/'img/icon.png')); sh('cp',str(R/'store_graphics/feature_graphic.png'),str(O/'img/feature.png'))
  if key=='mr': sh('cp',str(Path(__file__).resolve().parent/'og_mr.jpg'),str(O/'img/og.jpg'))
  shots=''
  for n,(f,alt) in enumerate(c['shots'],1):
    src=f if f[0]!='@' else str(R/'store_graphics'/f[1:])
    w,h=map(int,subprocess.check_output(['identify','-format','%w %h',src]).split())
    cr=0 if c['crop']==0 or '_phone' in src else round(h*(.05 if c['crop'] else .063)); hh=round(w*1.9)
    sh('convert',src,'-crop',f'{w}x{min(hh,h-cr)}+0+{cr}','+repage','-resize','600x','-quality','84','-strip',str(O/f'img/screen-{n}.jpg'))
    iw,ih=map(int,subprocess.check_output(['identify','-format','%w %h',str(O/f'img/screen-{n}.jpg')]).split())
    shots+=f'<figure><img src="{r}img/screen-{n}.jpg?3" width="{iw}" height="{ih}" loading="lazy" alt="{esc(alt)}"><figcaption>{alt}</figcaption></figure>'
  P=f"https://play.google.com/store/apps/details?id={c['pkg']}"
  g=[]
  if key=='mr': g.append({"@type":"WebSite","@id":c['base']+'#site',"name":c['app'],"url":c['base'],"inLanguage":["en","ru","vi","ko"]})
  g.append({"@type":"WebPage","@id":c['base']+'#page',"name":c['title'],"description":c['desc'],"url":c['base'],"inLanguage":c['lang'],"isPartOf":{"@id":S['mr']['base']+'#site'}})
  if not c['pkg'] and APPLE[key]: g.append({"@type":"MobileApplication","@id":c['base']+'#app',"name":c['full'],"operatingSystem":"iOS","applicationCategory":"EducationalApplication","inLanguage":[c['lang'],'zh-Hans'],"description":c['desc'],"url":c['base'],"installUrl":APPLE[key],"image":c['base']+'img/icon.png',"offers":{"@type":"Offer","price":"0","priceCurrency":"USD"},"sameAs":[APPLE[key]]+([c['yt']] if c['yt'] else [])})
  if c['pkg']: g.append({"@type":"MobileApplication","@id":c['base']+'#app',"name":c['full'],"alternateName":{'ck':['Читай Китай','Chitay Kitay'],'mr':['MandarIN Reads','Mandarin Reads'],'vi':['Doc Hoa'],'ko':['독서한어','DokseoHaneo']}[key],"operatingSystem":"Android, iOS" if APPLE[key] else "Android","applicationCategory":"EducationalApplication","inLanguage":[c['lang'],'zh-Hans'],"description":c['desc'],"url":c['base'],"installUrl":P,"image":c['base']+'img/icon.png',"offers":{"@type":"Offer","price":"0","priceCurrency":"USD"},"sameAs":[P]+([APPLE[key]] if APPLE[key] else [])+([c['yt']] if c['yt'] else [])})
  ld={"@context":"https://schema.org","@graph":g}
  ti,si=c['tryid']; tt=T(ti); s=tt['sentences'][si]
  cards=''
  for n in range(1,7):
    a,b=[T(i) for i in c['pick'][n]]
    cards+=f'<a class="lv" href="{r}hsk-{n}.html"><img src="{r}img/{c["pick"][n][0]}-s.jpg" width="560" height="280" loading="lazy" alt=""><b>{c["lev"](n)}</b><span>{c["names"][n-1]}</span><i lang="zh-Hans">{a["title_zh"]}</i><i lang="zh-Hans">{b["title_zh"]}</i></a>'
  ap=APPLE[key];apx=(f'<a class="btn" href="{ap}">{APT[key][1]}</a>' if ap else (f'<span class="soon ios">{APT[key][0]}</span>' if APT[key][0] else ''))
  btn=lambda m:'<div class="get">'+(f'<a class="btn" href="{play(c["pkg"],m)}">{c["cta"]}</a>'+apx if c['pkg'] else apx+f'<p class="soon">{c["cta"]}</p>')+'</div>'
  se=series(c); sid=lambda i:i[:-2]
  def cell(i,h=''):
    x=se[sid(i)]; return f'<figure{h}><img src="/img/s/{i}.jpg" width="600" height="338" loading="lazy" alt=""><figcaption><span lang="zh-Hans">{x["title_zh"]}</span>{esc(sname(c,x))}</figcaption></figure>'
  strip=''.join(cell(i) for i in c['strip'])+''.join(cell(i,' aria-hidden="true"') for i in c['strip'])
  grid=''.join(f'<li><a href="{ed.url(i)}"><img src="/img/s/{i}.jpg" width="600" height="338" loading="lazy" alt=""><div><h3>{esc(sname(c,se[sid(i)]))}</h3><p><span lang="zh-Hans">{se[sid(i)]["title_zh"]}</span> · HSK {se[sid(i)]["level"]}</p></div></a></li>' for i in c['grid'])
  bits=''.join(f'<img class="bit b{i}" src="/img/bits/{b}.webp" loading="lazy" alt="">' for i,b in enumerate(['leaf','curve','leaf','pair','leaf'],1)) if key=='mr' else ''
  hi=c['hero']; hw,hh2=map(int,subprocess.check_output(['identify','-format','%w %h',str(O/f'img/screen-{hi}.jpg')]).split())
  body=f'''<section class="hero{' hv' if panel(key,ed) else ''}"><div class="w"><div class="txt"><h1><span class="bn">{c['app']}:</span> {c['h1'][0].lower()+c['h1'][1:] if key!='mr' else c['h1'].lower().replace('chinese','Chinese')}</h1><p class="lead">{c['lead']}</p>{btn('hero')}<p class="small">{c['under']}</p></div>
<div class="phone"><img src="{r}img/screen-{hi}.jpg?3" width="{hw}" height="{hh2}" alt="{esc(c['shots'][hi-1][1])}"></div>{panel(key,ed)}</div></section>
<div class="strip" tabindex="0" role="region" aria-label="{esc(c['ser_h'])}"><div class="run">{strip}</div></div>
<section class="levels">{bits}<div class="w"><h2>{c['lev_h']}</h2><p>{c['lev_p']}</p><div class="lvs">{cards}</div></div></section>
<section class="tint"><div class="w how"><div><h2>{c['feat_h']}</h2><div class="feat">{''.join(f'<div><h3>{a}</h3><p>{b}</p></div>' for a,b in c['feat'])}</div></div>
<div class="try"><img src="{r}img/{ti}.jpg" width="1200" height="520" loading="lazy" alt=""><h2>{c['try_h']}</h2><p class="small">{c['try_p']}</p><p class="zh" lang="zh-Hans">{words(s,c)}</p><p class="en">{esc(s[k])}</p><p class="small"><a href="{ed.url(ti)}">{esc(tt['title_'+k])} · HSK {tt['level']}</a></p></div></div></section>
<section><div class="w"><h2>{c['ser_h']}</h2><p class="read">{c['ser_p']}</p><ul class="grid">{grid}</ul></div></section>
<section class="tint"><div class="w"><h2>{c['shots_h']}</h2><div class="shots">{shots}</div></div></section>
<section><div class="w"><h2>{c['faq_h']}</h2><dl class="faq">{''.join(f'<dt>{a}</dt><dd>{b}</dd>' for a,b in c['faq'])}</dl>{btn('faq')}</div></section>'''
  (O/'index.html').write_text(page(c,'',c['title'],c['desc'],body,ld))
  sp=SP[key]; f_=lambda s:s.format(p=c['privu'],d=c['delu'],m=c['mail'])
  (O/'website-privacy.html').write_text(page(c,'website-privacy.html',f"{sp[0]} | {c['app']}",sp[0]+': mandarinreads.com',f'<div class="w priv"><h1>{sp[0]}</h1><p>{f_(sp[2])}</p>'+''.join(f'<h2>{h}</h2><p>{f_(b)}</p>' for h,b in sp[3])+'<p class="small">16.12.2026</p></div>',{"@context":"https://schema.org","@type":"WebPage","name":sp[0],"url":c['base']+'website-privacy.html'}))
  for i in {c['pick'][n][0] for n in range(1,7)}|{ti}:
    img=R/f'assets/content/images/{i}.jpg'
    sh('convert',str(img),'-resize','1200x','-gravity','center','-crop','1200x520+0+0','+repage','-quality','82','-strip',str(O/f'img/{i}.jpg'))
    sh('convert',str(img),'-resize','560x280^','-gravity','center','-extent','560x280','-quality','80','-strip',str(O/f'img/{i}-s.jpg'))
  for n in range(1,7):
    lv=ed.lv[n]; shutil.rmtree(O/f'hsk-{n}',ignore_errors=True); (O/f'hsk-{n}').mkdir()
    pl=play(c['pkg'],f'hsk{n}') if c['pkg'] else APPLE[key]
    (H/'mandarin-reads-site/lib').mkdir(exist_ok=True); (H/f'mandarin-reads-site/lib/{key}-{n}.json').write_text(json.dumps(ed.lib(n),ensure_ascii=False,separators=(',',':')))
    rcfg='<script type="application/json" id="rcfg">'+json.dumps(dict(lib=f'/lib/{key}-{n}.json?v=55',gate=AUD[key][:-6],k=k,hv=c.get('hv') or '',ep=U[key]['ep'],chars=c['chars'],note=c['note']),ensure_ascii=False)+'</script>'
    for q,i in enumerate(lv['seq']):
      t=ed.text(i); first=q==0; tt2=short(t['title_'+k]); p=ed.path(i); u_=U[key]
      hd,h2=('h1','h2') if first else ('p','h1')
      body=('<div class="gut"></div><div class="gut r"></div>' if key=='mr' else '')+f'''<div class="w lvl"><p class="crumb"><a href="{r}">{c['app']}</a> / {c['lev'](n)}</p><{hd} class="lvt">{c['lh1'](n)}</{hd}><p class="lead">{c['llead']}</p>
<nav class="free" aria-label="{u_['free']}"><h2>{u_['free']}</h2><div class="fl">{ed.top(n,i)}</div></nav>
<div class="rd{'' if lv['ser'] else ' solo'}">{ed.reader(i,words,h2)}{ed.side(n,i,sname,pl)}</div>
<div class="end"><h2>{c['more']}</h2><p>{c['morep']}</p>{btn(f'hsk{n}')}</div></div>'''
      if first:
        a,b=[short(ed.T[x]['title_'+k]) for x in lv['seq'][:2]]; ttl,dsc,nm=c['ltitle'](n),c['ldesc'](n,a,b),c['lh1'](n); al=None
      else:
        ttl=u_['ttl'].format(t=tt2.strip('«»'),z=t['title_zh'],n=n); dsc=u_['d'].format(t=tt2.strip('«»'),z=t['title_zh'],n=n,s=t['sentences'][0][k]); nm=t['title_zh']
        al={a:e.path(i) for a,e in ED.items() if i in e.ids and '/' in e.path(i)}
      l={"@context":"https://schema.org","@type":"LearningResource","name":nm,"url":c['base']+p,"inLanguage":["zh-Hans",c['lang']],"educationalLevel":f"HSK {n}","learningResourceType":"Reading","isAccessibleForFree":True,"isPartOf":{"@id":S['mr']['base']+'#site'}}
      (O/p).write_text(page(c,p,ttl,dsc,body,l,al,ed.bar(i)+rcfg)); PAGES.append(c['base']+p)
for a_,x_ in AT.ART.items():
  c=S[a_]; (H/c['out']/x_['path']).write_text(page(c,x_['path'],x_['title'],x_['desc'],AT.body(a_,c),AT.ld(a_,c),{b:y['path'] for b,y in AT.ART.items()})); PAGES.append(c['base']+x_['path'])
O=H/'mandarin-reads-site'
(O/'img/s').mkdir(exist_ok=True)
for i in sorted({i for c in S.values() for i in c['strip']+c['grid']}):
  sh('convert',str(H/f'mandarin-reads/assets/content/images/{i}.jpg'),'-resize','600x338^','-gravity','center','-extent','600x338','-quality','80','-strip',str(O/f'img/s/{i}.jpg'))
(O/'site.css').write_text(CSS); (O/'site.js').write_text(JS); (O/'account.js').write_text(open('account.js').read())
us=[c['base'] for c in S.values()]+PAGES
(O/'sitemap.xml').write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+''.join(f'<url><loc>{u}</loc><lastmod>2026-12-17</lastmod></url>\n' for u in us)+'</urlset>\n')

# Audio lessons (audio-lessons.html, home section, menu link): added to the finished pages.
import lessons; lessons.build(json.load(open(H/'mandarin-reads/assets/content/lessons.json'))['lessons'])
import lessons_ru; lessons_ru.build(json.load(open(H/'mandarin-reads-site/_src/lessons-ru.json'))['lessons'])
