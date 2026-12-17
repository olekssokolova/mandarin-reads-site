# Long articles for the site. Edit the text here, then run gen.py.
import html
e=lambda s:html.escape(s,quote=True)
G='https://play.google.com/store/apps/details?id='
def lk(*p): return ' · '.join(f'<a href="{e(u)}">{t}</a>' for t,u in p)

EN=dict(path='best-apps-to-learn-chinese.html',
 title='10 best apps to learn Chinese in 2027, compared by what they do best',
 desc='Ten apps for learning Chinese, sorted by job: full course, reading, dictionary, handwriting, speaking, flashcards. What is free, what it costs, and the weak side of each.',
 h1='10 best apps to learn Chinese in 2027',
 date='Updated 17 December 2026',
 lead='No single app teaches you all of Chinese. One is good at getting you started, another at reading, another at looking up the word on a menu. So this list is sorted by job. Find the thing you need now, pick that app, and add a second one later.',
 own='<b>Before you read:</b> we make one of these apps, MandarIN Reads (number 4). Nobody paid to be on this list, and there are no affiliate links. The apps are grouped by type, and their order is not a score.',
 th=('App','Best for','Free part','Price (US App Store, December 2026)'),
 forl='Good for',plus='What it does well',minus='The weak side',cost='Price',
 apps=[
 ('HelloChinese','a full course from zero',
  'Start here if you know no Chinese at all. Lessons are short and feel like a game: first pinyin, then words, grammar and simple conversations. You speak, and the app checks your pronunciation. You can also write characters on the screen with your finger.',
  'It teaches speaking, listening, reading and writing in one place, with videos of native speakers.',
  'The main course takes you to about HSK 3, and the free part is limited. After that you will need something else.',
  'Free to start. $11.99 a month, $25.99 for three months or $69.99 a year.','Limited lessons','$11.99 a month, $69.99 a year',
  [('Website','https://www.hellochinese.cc/en'),('Google Play',G+'com.hellochinese'),('App Store','https://apps.apple.com/us/app/id1001507516')]),
 ('Du Chinese','a big graded library',
  'Du Chinese has more than 3,000 lessons: stories, articles and whole courses, from beginner to advanced. A native speaker reads each lesson, and the text follows the voice. New lessons come out every weekday.',
  'The size of the library, the quality of the audio, and clear grammar notes. You can switch between simplified and traditional characters.',
  'Only a selection is free, and it is one of the more expensive subscriptions on this list.',
  'Free selection. $14.99 a month, $79.99 for six months or $119.99 a year.','A selection of stories','$14.99 a month, $119.99 a year',
  [('Website','https://www.duchinese.net'),('Google Play',G+'org.sinamon.duchinese'),('App Store','https://apps.apple.com/us/app/id1052961520')]),
 ('MandarIN Reads','graded stories in series','OWN',
  'A free part at every level: more than 170 texts, including the first two episodes of every series.',
  'It focuses on reading and listening. For speaking or writing by hand, add another app.',
  'Free texts. $5.99 a month or $39.99 a year.','170+ texts','$5.99 a month, $39.99 a year',
  [('Read in your browser','/'),('Google Play',G+'com.mandarinreads.app&referrer=utm_source%3Dwebsite%26utm_medium%3Dtop10'),('App Store','https://apps.apple.com/us/app/mandarin-reads/id6840886096')]),
 ('Pleco','looking up any word',
  'Pleco is the dictionary to keep on your phone whatever else you use. The free version covers about 130,000 words, and it has no ads. If you can’t type a character, draw it with your finger.',
  'You pay once for the extras you want. There is no subscription.',
  'Useful extras cost money: the camera lookup and the full flashcards are $9.99 each. Explanations are in English only.',
  'The dictionary is free. Bundles of extras cost $29.99 or $59.99, once.','The whole basic dictionary','One-time: $29.99 or $59.99',
  [('Website','https://www.pleco.com'),('Google Play',G+'com.pleco.chinesesystem'),('App Store','https://apps.apple.com/us/app/id341922306')]),
 ('Skritter','writing characters by hand',
  'You write each stroke on the screen, and Skritter shows at once if the order or shape is wrong. Characters come back for review when you are likely to forget them. There are more than 700 ready-made decks, including the old and the new HSK lists.',
  'It checks every stroke, which a paper notebook can’t do.',
  'Personal reviews and handwriting feedback need a subscription, and it isn’t cheap for an app that does one job.',
  'Free to install. From $9.99 a month, and yearly plans from $99.99.','Free to try','from $9.99 a month, from $99.99 a year',
  [('Website','https://skritter.com'),('Google Play',G+'com.inkren.skritter.chinese'),('App Store','https://apps.apple.com/us/app/id1370892114')]),
 ('SuperChinese','speaking with an AI partner',
  'SuperChinese is also a course, with more than 400 lessons of 10 to 15 minutes. What sets it apart is speaking: speech recognition scores how you say things, and a higher plan adds practice with an AI partner.',
  'You can practise speaking without feeling shy in front of a real person.',
  'The free plan limits the main course, and the AI partner is in the more expensive plan.',
  '$11.99 a month. Yearly plans are listed from $42.99 to $59.99, and the plan with the AI partner is $24.99 a month.','Limited lessons','$11.99 a month, from $42.99 a year',
  [('Website','https://www.superchinese.com'),('Google Play',G+'com.superchinese'),('App Store','https://apps.apple.com/us/app/superchinese-learn-chinese/id1462500984')]),
 ('The Chairman’s Bao','reading the news',
  'Real news, rewritten for learners. There are more than 10,000 lessons, and new ones appear every day, so you read about things that are happening now. Each lesson has audio, exercises and a tap dictionary.',
  'If stories bore you and current events don’t, this is your reading app.',
  'Only a sample lesson at each level is free. News is hard going for a complete beginner.',
  '$11 a month, $49.49 for six months or $88 a year.','One sample per level','$11 a month, $88 a year',
  [('Website','https://www.thechairmansbao.com'),('App Store','https://apps.apple.com/us/app/id1074317405')]),
 ('Duolingo','a daily habit',
  'You probably know the owl already. Its Chinese course is free, the lessons take a few minutes, and the app is very good at making you come back tomorrow.',
  'It is the easiest way to find out whether you enjoy Chinese at all.',
  'Reviewers say it explains tones and characters too little, and that the course ends <a href="https://goeastmandarin.com/can-you-learn-chinese-from-duolingo/">somewhere between HSK 3 and HSK 4</a>. Use it as a warm-up next to another app.',
  'Every course is free. Super Duolingo costs from $9.99 a month or $79.99 a year.','The whole course','from $9.99 a month, from $79.99 a year',
  [('Website','https://www.duolingo.com'),('App Store','https://apps.apple.com/us/app/duolingo-language-lessons/id570060128')]),
 ('Anki','flashcards you control',
  'Anki shows you a card just before you would forget it. You can make your own cards or download ready-made HSK decks. Many serious learners use it every day for years.',
  'It is free on a computer, the Android version (AnkiDroid) is free too, and you decide what goes on every card.',
  'It looks plain, and setting it up takes an evening. The iPhone app costs money.',
  'Free on computers and Android. The iPhone app is $24.99, once.','Everything, except on iPhone','iPhone only: $24.99 once',
  [('Website','https://apps.ankiweb.net'),('App Store','https://apps.apple.com/us/app/ankimobile-flashcards/id373493387')]),
 ('HelloTalk','talking to real people',
  'HelloTalk connects you with Chinese speakers who are learning your language. You write to each other, send voice messages, join voice rooms, and correct each other’s mistakes.',
  'It is real Chinese from real people, and you can do it for free.',
  'Partners vary: some want to practise, others just want to chat or flirt. Keep personal details to yourself. The app is rated 13+.',
  'Free. VIP is $12.99 a month or $79.99 a year.','Chatting with partners','$12.99 a month, $79.99 a year',
  [('Website','https://www.hellotalk.com'),('Google Play',G+'com.hellotalk'),('App Store','https://apps.apple.com/us/app/-/id557130558')]),
 ],
 ownt='This one is ours. It has more than 1,900 stories and articles from HSK 1 to HSK 6, many of them in series. You can open the translation of a word, a phrase or a whole sentence, and listen to one word or the whole text.',
 rest=[('Which one should you pick?',
  '<ul><li><b>Beginner (HSK 1–2):</b> HelloChinese, with Pleco for words you meet elsewhere. Add <a href="/hsk-1.html">MandarIN Reads stories for HSK 1</a> early on.</li><li><b>Intermediate and advanced (HSK 3–6):</b> read and listen a lot. Try Du Chinese, <a href="/hsk-3.html">MandarIN Reads</a> and The Chairman’s Bao, and compare.</li><li><b>Speaking, from about HSK 2:</b> SuperChinese on your own, then HelloTalk with real people.</li><li><b>Writing by hand, any level:</b> Skritter.</li><li><b>Without paying:</b> Duolingo for the first weeks, the free Pleco dictionary, Anki on a computer or Android, and free graded stories.</li></ul><p>You don’t need all ten. Two apps you open every day will teach you more than six you installed once. Take one for lessons and one for reading, and give each ten minutes a day.</p>'),
 ('How we made this list','<p>We compared what each app says it does, its prices and its user reviews, using the app stores and the official websites in December 2026. We did not run a test with learners, so we don’t give scores. Prices are from the US App Store; they change often, and your country may have different ones. If you spot a mistake, or you make one of these apps and something has changed, <a href="mailto:mandarinreads.support@gmail.com">write to us</a> and we will fix it.</p>'),
 ('Questions','<h3>What is the best free app to learn Chinese?</h3><p>It depends on the job. Duolingo has a free course, Pleco a free dictionary, and Anki is free on computers and Android. For reading, MandarIN Reads has more than 170 free texts, and you can open free stories at every level <a href="/">in your browser</a> without signing up.</p><h3>Can you learn Chinese with an app alone?</h3><p>You can learn to read, understand a lot and hold a simple conversation. To speak freely, you will also need to talk to people.</p><h3>Should I learn characters or just pinyin?</h3><p>Pinyin helps with pronunciation, but menus, messages and signs in China are in characters. Learn both from the start. Reading short stories helps, because you see the same characters again and again.</p>')],
 end='Try a story now',endp='Pick your level. The stories below are free and open in your browser.',foot='10 best apps to learn Chinese')

RU=dict(path='prilozheniya-dlya-izucheniya-kitayskogo.html',
 title='10 лучших приложений для изучения китайского в 2027 году: что выбрать',
 desc='Десять приложений для китайского: курс с нуля, чтение, словарь, подготовка к HSK, иероглифы от руки, общение. Где есть русский язык, что бесплатно и какие минусы.',
 h1='10 лучших приложений для изучения китайского в 2027 году',
 date='Обновлено 17 декабря 2026 года',
 lead='Одного приложения, которое научит всему китайскому, нет. Одно хорошо для старта, другое для чтения, третье выручает, когда нужно найти слово из меню. Поэтому здесь приложения разложены по задачам. И отдельно отмечено главное: где есть русский язык, а где без английского не обойтись.',
 own='<b>Сразу предупредим:</b> одно из приложений, «Читай Китай» (номер 4), сделали мы сами. За место в списке никто не платил, партнёрских ссылок здесь нет. Приложения сгруппированы по типам, порядок не означает оценку.',
 th=('Приложение','Для чего','Русский язык','Что бесплатно','Цена, декабрь 2026'),
 forl='Подойдёт',plus='Что хорошо',minus='Что не очень',cost='Цена',
 apps=[
 ('HelloChinese','курс с нуля',
  'С него удобно начинать, если вы не знаете ни одного иероглифа. Уроки короткие и похожи на игру: сначала пиньинь, потом слова, грамматика и простые диалоги. Приложение слушает, как вы говорите, и проверяет произношение. Иероглифы можно писать пальцем прямо на экране.',
  'Есть русский интерфейс, видео с носителями языка, а речь, чтение и письмо собраны в одном месте.',
  'Основной курс доводит примерно до HSK 3, а бесплатная часть ограничена.',
  'Начать можно бесплатно. В российском App Store Premium стоит 529 ₽ в месяц, 1150 ₽ за три месяца или 2990 ₽ в год.','Есть','Часть уроков',
  [('Сайт','https://www.hellochinese.cc/en'),('Google Play',G+'com.hellochinese'),('RuStore','https://www.rustore.ru/catalog/app/com.hellochinese'),('App Store','https://apps.apple.com/ru/app/id1001507516')]),
 ('Du Chinese','большая библиотека для чтения',
  'Больше трёх тысяч уроков: рассказы, статьи и целые курсы, от начального уровня до продвинутого. Каждый урок читает носитель языка, а текст следует за голосом. Новые уроки выходят каждый будний день.',
  'Очень большой выбор, хорошая озвучка и подробные объяснения грамматики.',
  'Переводы и объяснения только на английском. Бесплатна лишь часть рассказов.',
  'В российском App Store подписки стоят 1290, 6990 и 10 490 ₽: за месяц, полгода и год.','Нет','Подборка рассказов',
  [('Сайт','https://www.duchinese.net'),('Google Play',G+'org.sinamon.duchinese'),('App Store','https://apps.apple.com/ru/app/id1052961520')]),
 ('Читай Китай','истории с переводом на русский','OWN',
  'Весь перевод на русском. Больше 170 текстов бесплатны, в том числе две первые истории каждой серии.',
  'Оно для чтения и аудирования. Для разговора и письма от руки добавьте другое приложение.',
  'Есть бесплатные тексты. Подписка стоит 500 ₽ в месяц или 3340 ₽ в год.','Есть','Больше 170 текстов',
  [('Читать в браузере','/ru/'),('Google Play',G+'com.chitaykitay.chitay_kitay&referrer=utm_source%3Dwebsite%26utm_medium%3Dtop10')]),
 ('trainchinese','китайско-русский словарь',
  'Словарь, который работает без интернета. Начинаете печатать, и он предлагает варианты, даже если вы ошиблись. У слов есть озвучка, примеры и анимация: в каком порядке писать черты. Найденное слово можно сразу отправить в карточки.',
  'Переводит прямо на русский, а сам словарь бесплатный.',
  'Есть реклама, за большое число списков слов нужно платить, а внешний вид немного устарел.',
  'Словарь бесплатный. <a href="https://lifehacker.ru/prilozheniya-dlya-izucheniya-kitaiskogo-yazyka/">По данным Лайфхакера</a>, подписка стоит от $9,99 в месяц.','Есть','Словарь',
  [('Сайт','https://www.trainchinese.com'),('Google Play',G+'com.molatra.trainchinese.ru'),('App Store','https://apps.apple.com/app/id333830076')]),
 ('Skritter','иероглифы от руки',
  'Вы рисуете каждую черту, а приложение сразу показывает, где ошибка. Иероглиф возвращается на повторение, когда вы вот-вот его забудете. Готовых наборов больше семисот, в том числе для старого и нового HSK.',
  'Проверяет каждую черту. Тетрадь в клеточку так не умеет.',
  'Объяснения на английском, а проверка почерка и личный план повторений входят в подписку.',
  'В российском App Store месяц стоит от 899 до 1290 ₽, год от 7790 до 9990 ₽.','Нет','Можно попробовать',
  [('Сайт','https://skritter.com'),('Google Play',G+'com.inkren.skritter.chinese'),('App Store','https://apps.apple.com/ru/app/id1370892114')]),
 ('ChineseSkill','ещё один курс с нуля, на русском',
  'Похож на HelloChinese: больше 500 коротких уроков, проверка произношения, письмо пальцем. Есть режим без интернета. Недавно добавили адаптированные тексты с озвучкой.',
  'Русский интерфейс и цена: годовая подписка здесь дешевле, чем у HelloChinese.',
  'Курс рассчитан примерно до HSK 3–4. Вместе с HelloChinese он не нужен: попробуйте оба и оставьте один.',
  'Начать можно бесплатно. В российском App Store Premium стоит 499 ₽ в месяц, 999 ₽ за три месяца или 2490 ₽ в год.','Есть','Часть уроков',
  [('Сайт','https://www.chineseskill.com'),('App Store','https://apps.apple.com/ru/app/id777111034')]),
 ('LingoDeer','тем, кому важна грамматика',
  'Курс для тех, кто любит понимать правило, а не угадывать его. К урокам есть лекции по грамматике, и они переведены на русский.',
  'Объясняет, почему фраза построена именно так. По одной подписке открываются и другие языки.',
  'В отзывах пишут, что бесплатно доступен только первый раздел. Подписка одна из самых дорогих в этом списке.',
  'В российском App Store 1290 ₽ в месяц, 3190 ₽ за три месяца или 7990 ₽ в год.','Есть','Первый раздел, судя по отзывам',
  [('Сайт','https://www.lingodeer.com'),('App Store','https://apps.apple.com/ru/app/id1261193709')]),
 ('SuperTest','подготовка к экзамену HSK',
  'Раньше приложение называлось HSK Online. В нём тренируют именно экзамен: пробные варианты с HSK 1 по HSK 6, задания на аудирование, чтение и письмо, разбор ошибок.',
  'Заданий очень много, и к ответам есть подробные разборы.',
  'Учить язык с нуля по нему скучно: берите его за пару месяцев до экзамена. В RuStore у него пока всего несколько оценок, средняя 3,4.',
  'Подписка PLUS стоит 118 юаней в месяц или 488 юаней в год. Это 1460\xa0₽ и 6030\xa0₽ по курсу.','Есть','Часть заданий',
  [('RuStore','https://www.rustore.ru/catalog/app/com.hskonline'),('App Store','https://apps.apple.com/us/app/-/id1335503360')]),
 ('Tandem','общение с носителями',
  'Вы помогаете китайцу с русским, он вам с китайским. Можно переписываться, отправлять голосовые, созваниваться и исправлять ошибки друг друга.',
  'Живой язык, русский интерфейс, и многое доступно бесплатно.',
  'Собеседники попадаются разные: кто-то учится, а кто-то ищет знакомств. Личные данные лучше не сообщать. Возрастное ограничение 16+.',
  'Бесплатно. Pro Plus в российском App Store стоит 999\xa0₽ в месяц или 5990\xa0₽ в год.','Есть','Общение с собеседниками',
  [('App Store','https://apps.apple.com/ru/app/tandem-language-exchange/id959001619')]),
 ('Pleco','самый подробный словарь, если вы знаете английский',
  'Бесплатная версия знает около 130 тысяч слов и обходится без рекламы. Не получается набрать иероглиф? Нарисуйте его пальцем.',
  'Дополнения покупаются один раз, подписки нет.',
  'Только на английском. Камера и полные карточки платные.',
  'Словарь бесплатный. В российском App Store наборы дополнений стоят 2490 и 4990 ₽.','Нет','Словарь',
  [('Сайт','https://www.pleco.com'),('Google Play',G+'com.pleco.chinesesystem'),('RuStore','https://www.rustore.ru/catalog/app/com.pleco.chinesesystem'),('App Store','https://apps.apple.com/ru/app/id341922306')]),
 ],
 ownt='Это наше приложение. В нём почти 1900 историй и статей от HSK 1 до HSK 6, многие собраны в серии. Перевод открывается для слова, фразы или целого предложения, послушать можно отдельное слово или весь текст. Кроме пиньиня есть запись русскими буквами по системе Палладия. Приложение работает на Android, версия для iPhone вот-вот выйдет.',
 rest=[('Можно ли оплатить из России?',
  '<p>Скачать бесплатную версию обычно получается, а вот с оплатой сложнее. По <a href="https://dtf.ru/toprating/5296935-oplata-google-play-iz-rossii">сообщениям 2026 года</a>, обычные российские карты в Google Play не работают. Цена в рублях в App Store значит, что приложение там есть, но не обещает, что ваша карта подойдёт. Некоторые приложения есть в RuStore, например HelloChinese и Pleco. Оплату там мы не проверяли.</p><p>Поэтому сначала возьмите всё бесплатное: словарь trainchinese или Pleco, первые уроки HelloChinese и <a href="/ru/">истории на нашем сайте</a>. Они открываются в браузере, карта и регистрация для них не нужны.</p>'),
 ('Что выбрать',
  '<ul><li><b>Начальный уровень (HSK 1–2):</b> HelloChinese или ChineseSkill, а к ним словарь trainchinese. Читать тоже можно сразу: в «Читай Китай» есть <a href="/ru/hsk-1.html">бесплатные тексты HSK 1</a>.</li><li><b>Средний и продвинутый уровень (HSK 3–6):</b> больше читайте и слушайте. С хорошим английским попробуйте Du Chinese, с русским переводом <a href="/ru/hsk-3.html">«Читай Китай»</a>.</li><li><b>Подготовка к HSK:</b> SuperTest.</li><li><b>Грамматика:</b> LingoDeer.</li><li><b>Разговор, примерно с HSK 2:</b> Tandem.</li><li><b>Иероглифы от руки, любой уровень:</b> Skritter.</li></ul><p>Все десять не нужны. Возьмите одно приложение для уроков и одно для чтения и занимайтесь по десять минут в день. Это даст больше, чем шесть значков на экране, которые вы ни разу не открыли.</p>'),
 ('Как мы составляли список','<p>В декабре 2026 года мы сравнили страницы приложений в магазинах, официальные сайты, отзывы и русские обзоры. Сравнительных испытаний с учениками мы не проводили, поэтому баллов не ставим. Цены «Читай Китай» ($5,99 и $39,99), trainchinese и SuperTest пересчитаны в рубли по курсу середины декабря. Цены часто меняются, перед покупкой проверьте их в магазине. Нашли ошибку? <a href="mailto:chitaykitay.support@gmail.com">Напишите нам</a>, исправим.</p>'),
 ('Вопросы','<h3>Какое приложение для китайского самое хорошее из бесплатных?</h3><p>Для словаря trainchinese, для первых уроков HelloChinese. Для чтения в «Читай Китай» открыто больше 170 текстов, а часть историй можно читать <a href="/ru/">прямо на сайте</a>.</p><h3>Можно ли выучить китайский только по приложениям?</h3><p>Научиться читать, многое понимать и поддерживать простой разговор можно. Чтобы говорить свободно, нужны живые собеседники.</p><h3>Учить иероглифы или хватит пиньиня?</h3><p>Пиньинь помогает с произношением, но меню, сообщения и вывески в Китае написаны иероглифами. Учите и то и другое с самого начала. Короткие истории здесь помогают: одни и те же иероглифы встречаются снова и снова.</p>')],
 end='Прочитайте первую историю',endp='Выберите свой уровень. Истории бесплатные и открываются в браузере.',foot='10 приложений для изучения китайского')

PRICE={'HelloChinese': '529\xa0₽ в месяц, 2990\xa0₽ в год', 'Du Chinese': '1290\xa0₽ в месяц, 10\xa0490\xa0₽ в год', 'Читай Китай': '500\xa0₽ в месяц, 3340\xa0₽ в год', 'trainchinese': '830\xa0₽ в месяц, 4170\xa0₽ в год', 'Skritter': '899\xa0₽ в месяц, 7790\xa0₽ в год', 'ChineseSkill': '499\xa0₽ в месяц, 2490\xa0₽ в год', 'LingoDeer': '1290\xa0₽ в месяц, 7990\xa0₽ в год', 'SuperTest': '1460\xa0₽ в месяц, 6030\xa0₽ в год', 'Tandem': '999\xa0₽ в месяц, 5990\xa0₽ в год', 'Pleco': 'один раз: 2490 или 4990\xa0₽'}
GRP={'mr':[('Courses (from zero to about HSK 3)',['HelloChinese','Duolingo','SuperChinese']),('Reader apps (HSK 1–6)',['MandarIN Reads','Du Chinese','The Chairman’s Bao']),('Dictionary',['Pleco']),('Writing and remembering characters',['Skritter','Anki']),('Talking to people (from about HSK 2)',['HelloTalk'])],
 'ck':[('Курсы (с нуля примерно до HSK 3)',['HelloChinese','ChineseSkill','LingoDeer']),('Приложения для чтения (HSK 1–6)',['Читай Китай','Du Chinese']),('Словари',['trainchinese','Pleco']),('Иероглифы от руки',['Skritter']),('Подготовка к экзамену HSK',['SuperTest']),('Общение с носителями (примерно с HSK 2)',['Tandem'])]}
ART={'mr':EN,'ck':RU}
START={}
RD=lambda t:' rdgrp' if t.startswith(('Reader','Приложения для чтения')) else ''
for k,a in ART.items():
  d={x[0]:x for x in a['apps']}; o=[n for _,g in GRP[k] for n in g]; assert sorted(o)==sorted(d)
  a['apps']=[d[n] for n in o]; START[k]={g[0]:t for t,g in GRP[k]}
def size(f):
  from PIL import Image
  return Image.open('/home/claude/mandarin-reads-site'+f).size
SLUG={'The Chairman’s Bao':'chairmansbao','Du Chinese':'duchinese'}
def icon(x,r,n): return f'<img class="ic" src="'+(f'{r}img/icon.png' if x[2]=='OWN' else f'/img/apps/{SLUG.get(x[0],x[0].lower())}-icon.webp')+f'" width="{n}" height="{n}" alt="">'
# the top 5 video at the start of each list: files in /video, 'yt' is the YouTube id ('' until published)
VID=dict(mr=dict(t='Top 5 apps to learn Chinese',d='Five of these apps compared in under four minutes, with prices.',up='2026-12-17',dur='PT3M47S',yt='GzybiFpMQX0',w='Watch on YouTube',lang='en',ln='English'),
 ck=dict(t='Топ-5 приложений для изучения китайского',d='Пять приложений из этого списка за четыре минуты: что умеют и сколько стоят.',up='2026-12-17',dur='PT3M43S',yt='',w='Смотреть на YouTube',lang='ru',ln='Русский'))
def vid(key):
  v=VID[key]; b=f'/video/{key}/top5-apps'
  return f'<figure class="vf" id="video" style="scroll-margin-top:90px"><video controls preload="none" playsinline width="1280" height="720" poster="{b}.jpg" aria-label="{e(v["t"])}"><source src="{b}.mp4" type="video/mp4"><track kind="subtitles" src="{b}.vtt" srclang="{v["lang"]}" label="{v["ln"]}"></video><figcaption>{v["t"]}. {v["d"]}'+(f' <a href="https://youtu.be/{v["yt"]}">{v["w"]}</a>' if v['yt'] else '')+'</figcaption></figure>'
def vld(key):
  v=VID[key]; b=f'https://mandarinreads.com/video/{key}/top5-apps'
  return {"@type":"VideoObject","name":v['t'],"description":v['d'],"thumbnailUrl":b+'.jpg',"uploadDate":v['up']+'T10:40:00+08:00',"duration":v['dur'],"contentUrl":b+'.mp4',**({"embedUrl":f"https://www.youtube.com/embed/{v['yt']}"} if v['yt'] else {})}
def body(key,c):
  a=ART[key]; r='/'+c['sub']; ids=[x[0].lower().replace(' ','-').replace('’','') if key=='mr' else f'app-{n}' for n,x in enumerate(a['apps'],1)]
  cols=(lambda x:(x[1],x[6],x[7])) if key=='mr' else (lambda x:(x[1],x[6],x[7],PRICE[x[0]]))
  rows=''.join((f'<tr class="gr{RD(START[key][x[0]])}"><th scope="colgroup" colspan="{len(cols(x))+1}">{START[key][x[0]]}</th></tr>' if x[0] in START[key] else '')+f'<tr><th scope="row"><a href="#{i}">{icon(x,r,32)}{x[0]}</a></th>'+''.join(f'<td>{v}</td>' for v in cols(x))+'</tr>' for i,x in zip(ids,a['apps']))
  top=''.join(f'<a href="#{i}" title="{e(x[0])}">'+icon(x,r,64).replace('class="ic"','').replace('alt=""',f'alt="{e(x[0])}"')+'</a>' for i,x in zip(ids,a['apps']))
  o=f'<article class="w art"><p class="crumb"><a href="{r}">{c["app"]}</a> / {a["foot"]}</p><h1>{a["h1"]}</h1><p class="small">{a["date"]}</p><div class="row">{top}</div><p class="lead">{a["lead"]}</p><p class="own">{a["own"]}</p>'+vid(key)
  o+='<div class="tw" tabindex="0"><table><thead><tr>'+''.join(f'<th scope="col">{t}</th>' for t in a['th'])+f'</tr></thead><tbody>{rows}</tbody></table></div>'
  for n,(i,x) in enumerate(zip(ids,a['apps']),1):
    own=x[2]=='OWN'; b='/img/apps/'+{'The Chairman’s Bao':'chairmansbao','Du Chinese':'duchinese'}.get(x[0],x[0].lower())+('-ru' if x[0]=='HelloChinese' and key=='ck' else '')
    fs=[f'{r}img/screen-{q}.jpg' for q in (1,2)] if own else [f'{b}-{q}.webp' for q in (1,2)]
    cp=dict(mr='Screenshots',ck='Снимки экрана')[key]; src=x[0]+('' if own else ', Google Play')
    pic='<figure>'+''.join('<img src="%s" width="%d" height="%d" loading="lazy" alt="%s">'%(f,*size(f),e(f'{x[0]}: {x[1]}')) for f in fs)+f'<figcaption>{cp}: {src}</figcaption></figure>'
    if x[0] in START[key]: o+=f'<h2 class="grp{RD(START[key][x[0]])}">{START[key][x[0]]}</h2>'
    o+=f'<section id="{i}"><h3 class="an">{icon(x,r,52)}<span>{n}. {x[0]}: {x[1]}</span></h3>{pic}<p>{a["ownt"] if own else x[2]}</p><dl><dt>{a["plus"]}</dt><dd>{x[3]}</dd><dt>{a["minus"]}</dt><dd>{x[4]}</dd><dt>{a["cost"]}</dt><dd>{x[5]}</dd></dl><p class="gl">{lk(*x[8])}</p></section>'
  for h,t in a['rest']: o+=f'<section><h2>{h}</h2>{t}</section>'
  o+=f'<section class="pick"><h2>{a["end"]}</h2><p>{a["endp"]}</p><p>'+' '.join(f'<a class="btn" href="{r}hsk-{n}.html">HSK {n}</a>' for n in range(1,7))+'</p></section></article>'
  return o
def ld(key,c):
  a=ART[key]; u=c['base']+a['path']; org={"@type":"Organization","name":c['app'],"url":c['base']}
  return {"@context":"https://schema.org","@type":"Article","headline":a['h1'],"description":a['desc'],"url":u,"mainEntityOfPage":u,"inLanguage":c['lang'],"datePublished":"2026-12-17","dateModified":"2026-12-17","image":"https://mandarinreads.com/img/og.jpg" if key=="mr" else c['base']+'img/feature.png',"author":org,"publisher":org,"video":vld(key)}
CSS='''
.art figure.vf{float:none;width:100%;margin:0 0 26px;display:block}.art figure.vf video{width:100%;height:auto;aspect-ratio:16/9;border-radius:var(--r);display:block;background:#000}.art figure.vf figcaption{margin-top:8px;font-size:.95rem}
.art{max-width:880px;padding-top:24px;padding-bottom:56px}.art h1{font-size:clamp(1.8rem,4.4vw,2.6rem);line-height:1.18;margin:10px 0 0}.art h2{font-size:1.4rem;line-height:1.3;margin:0 0 10px}.art h3{margin:20px 0 4px;font-size:1.08rem}.art section{padding:0;margin:38px 0 0;scroll-margin-top:90px}.art p{margin:0 0 12px}.art .lead{margin:14px 0 18px;max-width:none}
.art .own{background:var(--tint);border-radius:var(--r);padding:14px 18px;margin:0 0 24px}.art dl{margin:14px 0 10px;display:grid;grid-template-columns:1fr;gap:2px}.art dt{font-weight:700}.art dd{margin:0 0 10px}.art .gl{font-weight:600}.art section{display:flow-root}.art figure{float:right;width:330px;margin:4px 0 14px 26px;display:flex;flex-wrap:wrap;gap:10px;align-items:flex-start}.art figure img{width:calc(50% - 5px);height:auto;border-radius:10px;border:1px solid var(--line);display:block}.art figcaption{flex-basis:100%;font-size:.86rem;color:var(--mut)}body.mr .art .own{background:#FFC72E}
.art ul{margin:0 0 14px;padding-left:22px}.art li{margin:6px 0}.tw{overflow-x:auto;border:1px solid var(--line);border-radius:var(--r);background:var(--card)}.tw table{border-collapse:collapse;width:100%;min-width:620px;font-size:.96rem;line-height:1.4}.tw th,.tw td{text-align:left;vertical-align:top;padding:10px 14px;border-top:1px solid var(--line)}.tw thead th{border-top:0}
.art .pick .btn{margin:0 6px 10px 0;padding:11px 18px}.art h2,.art h3.an{display:flex;align-items:center;gap:12px}
.art h3.an{font-size:1.4rem;line-height:1.3;margin:0 0 10px}
.art h2.grp{font-size:clamp(1.5rem,3.4vw,1.95rem);font-weight:800;margin:52px 0 -8px;padding:12px 18px;background:var(--tint);border-radius:var(--r)}
body.mr .art h2.grp{background:#FFE08A}
.art h2.grp.rd,body.mr .art h2.grp.rdgrp{background:#D62839;color:#fff}
.art .gr th{font-weight:800;font-size:1.02rem;background:var(--tint)}
body.mr .art .gr th{background:#FFEDB8}
.art .gr.rdgrp th,body.mr .art .gr.rdgrp th{background:#D62839;color:#fff}.art .ic{border-radius:22%;flex:none;display:block}.tw th a{display:flex;align-items:center;gap:9px}.tw td{vertical-align:middle}.tw tbody th{vertical-align:middle}.art .row{display:flex;flex-wrap:wrap;gap:12px;margin:0 0 20px}.art .row img{border-radius:22%;display:block}
@media(max-width:640px){.art .row{display:grid;grid-template-columns:repeat(5,1fr)}.art .row img{width:100%;height:auto}.art figure{float:none;width:100%;margin:6px 0 16px}}
'''
