#!/bin/sh
# آخر خطوة قبل أي نشر، بعد أي بناء أو تعديل: اللغات الخمس، والعدّادات والجرس، ثم صفحات الفرنسية والإندونيسية.   sh _build/finish.sh .
set -e
S=${1:-.};D=$S/_build
node "$D/i18n/kids_i18n.js" "$S" --missing
python3 "$D/i18n/lessons_patch.py" "$S"
python3 "$D/ramadan/ramadan_build.py" "$S"
python3 "$D/seasons/seasons_build.py" "$S"
python3 "$D/live_patch.py" "$S"
python3 "$D/i18n/langs5.py" "$S"
python3 "$D/words/words_patch.py" "$S"
python3 "$D/card/card_patch.py" "$S"
python3 "$D/books/books_patch.py" "$S"
python3 "$D/head/head_patch.py" "$S"
python3 "$D/head/zoom_patch.py" "$S"
python3 "$D/home/home2_patch.py" "$S"
python3 "$D/news/news_patch.py" "$S"
python3 "$D/books/istifham/build.py" "$S"
python3 "$D/riwaya/dalil_patch.py" "$S"
python3 "$D/bar/bar_patch.py" "$S"
python3 "$D/tasmi/tasmi_patch.py" "$S"
python3 "$D/kq/kq_patch.py" "$S"
python3 "$D/flip/flip_patch.py" "$S"
python3 "$D/bgplay/bg_patch.py" "$S"
python3 "$D/mushaf2/patch.py" "$S"
python3 "$D/open/open_patch.py" "$S"
python3 "$D/open/ready_patch.py" "$S"
node "$D/i18n/adult_build.js" "$S"
python3 "$D/games/bank_build.py" "$S"
