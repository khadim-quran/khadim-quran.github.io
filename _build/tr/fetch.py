# -*- coding: utf-8 -*-
"""ترجمات المعاني داخل المصحف: تنزيل نص الترجمة من QuranEnc.com كما هو، ورقم النسخة وتاريخها من صفحة الترجمة هناك.
python3 _build/tr/fetch.py <الموقع> [رمز اللغة]     تنزيل أو تحديث        python3 _build/tr/fetch.py <الموقع> --check    هل صدرت نسخة أحدث؟
لغة جديدة = سطر في langs.json (id رمزها، key مفتاحها في QuranEnc، name اسمها بلغتها، ar بالعربية، by/byar/byen الناشر، dir، pdf اختياري) ثم هذا الأمر ثم finish.sh.
شروط QuranEnc: لا تعديل ولا زيادة ولا حذف في النص، وذكر الناشر والمصدر (QuranEnc.com)، وذكر رقم النسخة، وإبلاغهم بأي ملاحظة، والتحديث لآخر نسخة، ولا إعلانات معها.
الناتج mushaf/tr/<id>/<سورة>.json: قائمة، لكل آية نصها، أو [نصها، حاشيتها]."""
import sys,json,re,os,urllib.request
from concurrent.futures import ThreadPoolExecutor
S=sys.argv[1];H=os.path.dirname(os.path.abspath(__file__));P=H+'/langs.json';L=json.load(open(P,encoding='utf8'));C=[len(x) for x in json.load(open(S+'/kids/text.json',encoding='utf8'))]
def get(u):
    for i in range(4):
        try:return urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'Mozilla/5.0'}),timeout=40).read().decode('utf8')
        except Exception as e:x=e
    raise x
def ver(k):
    t=get('https://quranenc.com/en/browse/'+k);return re.search(r'"version":"([\d.]+)"',t)[1],re.search(r'"dateModified":"([\d-]+)"',t)[1]
for l in L:
    if sys.argv[2:] and sys.argv[2] not in(l['id'],'--check'):continue
    v,d=ver(l['key'])
    if '--check' in sys.argv:print(l['id'],l['v'],'الأحدث' if v==l['v'] else 'صدرت نسخة '+v);continue
    def one(s):
        r=json.loads(get(f"https://quranenc.com/api/v1/translation/sura/{l['key']}/{s}"))['result'];assert [(int(x['sura']),int(x['aya'])) for x in r]==[(s,a) for a in range(1,C[s-1]+1)],s
        assert all(x['translation'].strip() for x in r),s;return [[x['translation'],x['footnotes']] if x.get('footnotes') else x['translation'] for x in r]
    with ThreadPoolExecutor(6) as E:R=list(E.map(one,range(1,115)))
    os.makedirs(f"{S}/mushaf/tr/{l['id']}",exist_ok=True)
    for s,x in enumerate(R,1):json.dump(x,open(f"{S}/mushaf/tr/{l['id']}/{s}.json",'w',encoding='utf8'),ensure_ascii=False,separators=(',',':'))
    l['v'],l['d']=v,d;print(l['id'],v,d,sum(map(len,R)),'آية')
if '--check' not in sys.argv:open(P,'w',encoding='utf8').write('[\n '+',\n '.join(json.dumps(l,ensure_ascii=False,separators=(',',':')) for l in L)+'\n]\n')
