Sources of mandarinreads.com. Run gen.py from a folder next to the app repositories; it writes the pages into this repository.

`sync_texts.py`: brings the English story pages and the story menus in line with the app's texts, in place (no gen.py run needed). Run it after every text correction in the app. After a story's NEW recording goes live, run it with `--recorded <id> ...`, otherwise the page still shows the old words and the old timings while it plays the new sound.

`courses_vi.py`: course blocks of the Vietnamese section (vi/khoa-hoc.html, home section, menu link «Khóa học»), from Đọc Hoa's courses.json; twin of `courses_ru.py`. To publish the draft from branch `course-vi`: bring over `_src/courses_vi.py`, `_src/courses-vi.json` and `vi/khoa-hoc.css`, then run the script on the up-to-date main version; do not merge the built pages by hand.
