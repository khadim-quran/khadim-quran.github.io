#!/bin/sh
# يركّب الرئيسية والورد وتنويع الأسئلة على آخر نسخة من الموقع: sh _build/games/run.sh .
set -e
S=${1:-.};D=$(dirname "$0")
python3 "$D/gate_patch.py" "$S"; python3 "$D/home_patch.py" "$S"; python3 "$D/wird_patch.py" "$S"; python3 "$D/bank_build.py" "$S"; python3 "$D/extra_patch.py" "$S"; python3 "$D/cup_patch.py" "$S"; python3 "$D/ride_patch.py" "$S"; python3 "$D/rel_patch.py" "$S"; python3 "$D/snake_patch.py" "$S"; python3 "$D/match_patch.py" "$S"; python3 "$D/bowl_patch.py" "$S"
python3 - "$S" "$D" <<'P'
import json,sys,glob
p=sys.argv[1]+'/_build/i18n/dict.json';o=open(p,encoding='utf8').read();D=json.loads(o)
for f in glob.glob(sys.argv[2]+'/*_dict.json'):D.update(json.load(open(f,encoding='utf8')))
open(p,'w',encoding='utf8').write(json.dumps(D,ensure_ascii=False,indent=0)+('\n' if o.endswith('\n') else ''))
P
sh "$S/_build/finish.sh" "$S"
