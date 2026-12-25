Sources of mandarinreads.com. Run gen.py from a folder next to the app repositories; it writes the pages into this repository.

`sync_texts.py`: brings the English story pages and the story menus in line with the app's texts, in place (no gen.py run needed). Run it after every text correction in the app. After a story's NEW recording goes live, run it with `--recorded <id> ...`, otherwise the page still shows the old words and the old timings while it plays the new sound.

`courses_ru.py`: course blocks of the Russian section (ru/kursy.html, home section, menu link «Курсы»), from the app's courses.json. To publish the draft from branch `course`: bring over `_src/courses_ru.py`, `_src/courses-ru.json` and `ru/kursy.css`, then run the script on the up-to-date main version; do not merge the 170 built pages by hand.
