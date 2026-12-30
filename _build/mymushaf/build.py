# -*- coding: utf-8 -*-
"""«مصحفي المطبوع» (30 ديسمبر 2026): القارئ يختار الطبعة التي حفظ عليها، فيرى رقم صفحتها ويقفز إليها ويقرؤها ويسمّعها. في مصحف حفص.
البيانات pages.json: بداية كل صفحة في الهندي/الباكستاني 15 سطرًا (610) و16 سطرًا (548)، من بيانات Quran.com وQUL (‏CC BY 4.0)، و«~» = الصفحة تبدأ من وسط الآية.
أي مصحف آخر: عدد صفحاته، وأرقام بدايات السور من فهرسه، والباقي تقدير بطول الآيات (لا يبعد عن صفحة واحدة، قيس على الطبعتين).
python3 _build/mymushaf/build.py <مجلد الموقع>   (آمن لو اتكرر، داخل finish.sh قبل adult_build)"""
import sys,re,hashlib,shutil,os
S=sys.argv[1];D=os.path.dirname(os.path.abspath(__file__));shutil.copyfile(D+'/pages.json',S+'/tools/mymushaf.json')
h=lambda f:hashlib.md5(open(f'{S}/{f}','rb').read()).hexdigest()[:8]
V=f'<!--mym--><link rel="stylesheet" href="tools/mymushaf.css?v={h("tools/mymushaf.css")}"><script src="tools/mymushaf.js?v={h("tools/mymushaf.js")}"></script><!--/mym-->'
for l in('','-en','-ur'):
    p=f'{S}/mushaf{l}.html';t=open(p,encoding='utf-8',newline='').read();t=re.sub(r'<!--mym-->.*?<!--/mym-->','',t,flags=re.S);k=t.rindex('</body>')
    open(p,'w',encoding='utf-8',newline='').write(t[:k]+V+t[k:])
print('mymushaf ok')
