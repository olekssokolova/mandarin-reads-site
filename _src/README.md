Sources of mandarinreads.com. Run gen.py from a folder next to the app repositories; it writes the pages into this repository.

`sync_texts.py`: brings the English story pages and the story menus in line with the app's texts, in place (no gen.py run needed). Run it after every text correction in the app. After a story's NEW recording goes live, run it with `--recorded <id> ...`, otherwise the page still shows the old words and the old timings while it plays the new sound.

`courses_ko.py`: course blocks of the Korean section (ko/courses.html, home section, menu link «코스»), from 독서한어's courses.json. To publish the draft from branch `course-ko`: bring over `_src/courses_ko.py`, `_src/courses-ko.json`, `ko/courses.css` and `fonts/myeongjo-courses.woff2`, then run the script on the up-to-date main version; do not merge the built pages by hand. A course title with a new syllable needs it added to that font file and to `unicode-range` in ko/courses.css.
