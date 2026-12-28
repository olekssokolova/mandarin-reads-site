Sources of mandarinreads.com. Run gen.py from a folder next to the app repositories; it writes the pages into this repository.

`sync_texts.py`: brings the English story pages and the story menus in line with the app's texts, in place (no gen.py run needed). Run it after every text correction in the app. After a story's NEW recording goes live, run it with `--recorded <id> ...`, otherwise the page still shows the old words and the old timings while it plays the new sound.
A sentence is also listed as "waiting for a new recording" when only its pinyin or its word cut changed in the app and the Chinese characters are the same. Nothing is waiting then: check that the characters are the same, then name the story after `--recorded`, so the page takes the new pinyin, word cut and word timings. (26 Dec 2026: 25 sentences in 19 stories had kept old pinyin on the site this way.)

`courses_ru.py`: course blocks of the Russian section (ru/kursy.html, home section, menu link «Курсы»), from the app's courses.json. LIVE since 25 Dec 2026. Run it again after new Russian pages are built: `python3 _src/courses_ru.py <chitay-kitay repo>`.

`add_series_en.py`: adds a NEW app series to the English section in place (pages of episodes 1-2, menu, subscriber list, sitemap); run it again once the recordings are live, then run courses_en.py.

`courses_en.py`: course blocks of the English section (courses.html, home section, menu link "Courses"), from the app's courses.json. Run again on the current pages after the app's courses.json changes. Published 25 Dec 2026.

`courses_vi.py`: course blocks of the Vietnamese section (vi/khoa-hoc.html, home section, menu link «Khóa học»), from Đọc Hoa's courses.json; twin of `courses_ru.py`. LIVE since 26 Dec 2026. Run it again after new Vietnamese pages are built: `python3 _src/courses_vi.py <doc-hoa repo>`.

`courses_ko.py`: course blocks of the Korean section (ko/courses.html, home section, menu link «코스»), from 독서한어's courses.json. LIVE since 26 Dec 2026. Run it again after new Korean pages are built: `python3 _src/courses_ko.py <chinese-reader-ko repo>`. A course title with a new syllable needs it added to fonts/myeongjo-courses.woff2 and to `unicode-range` in ko/courses.css.

`account_rules.py`: writes account-rules.html in all four sections (one person per account, up to 3 devices) from each website-privacy.html and links it in the footers. Published 28 Dec 2026. Run it again after gen.py.
