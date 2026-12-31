# -*- coding: utf-8 -*-
"""قسم الاختبارات: يجمع exams/<id>.json في exams/list.json، ويحدّث بصمات الملفات في exam.html، ويكتب صفحة معاينة لكل اختبار s/x-<id>.html.
python3 _build/exam/exam_patch.py <site> [list]   (يشغّله finish.sh مرتين: list قبل الرئيسية، ثم كاملًا بعد share_patch)"""
import sys,re,json,glob,os,hashlib,html
S=sys.argv[1];U='https://khadimquran.com/'
L=[]
for f in sorted(glob.glob(S+'/exams/*.json')):
    n=os.path.basename(f)[:-5]
    if n in('list','config'):continue
    x=json.load(open(f,encoding='utf-8'));assert x['id']==n and re.fullmatch(r'[a-z0-9-]{3,50}',n),n
    for q in x['q']:
        assert q['k'] in 'emt' and q['t'] and q['p']>0,(n,q)
        assert 'm' not in q or q['k']!='e',n+': نموذج إجابة المقالي سري، مكانه الخادم لا الموقع'
        if q['k']!='e':assert 0<=q['c']<(2 if q['k']=='t' else len(q['o'])),(n,q)
    assert x['st']!='open' or x.get('pass') is not None,n+': لا يُفتح بلا درجة نجاح'
    x['og']=1;L.append(x)
json.dump(L,open(S+'/exams/list.json','w',encoding='utf-8'),ensure_ascii=False,separators=(',',':'))
if len(sys.argv)<3:
    h=lambda f:hashlib.md5(open(f'{S}/{f}','rb').read()).hexdigest()[:8]
    p=S+'/exam.html';t=open(p,encoding='utf-8').read();t=re.sub(r'(tools/[a-z]+\.(?:js|css))(\?v=\w+)?"',lambda m:f'{m[1]}?v={h(m[1])}"',t);open(p,'w',encoding='utf-8').write(t)
    for x in L:
        t=html.escape(x['t']);d='اختبار ودي للمذاكرة: '+str(len(x['q']))+' أسئلة، أجب بالكتابة أو بصوتك، واعرف درجتك وراجع أخطاءك';i='x-'+x['id'] if os.path.exists(f"{S}/s/img/x-{x['id']}.jpg") else None
        im=U+(f's/img/{i}.jpg' if i else 'og-v2.jpg');to='../exam.html#e='+x['id']
        open(f"{S}/s/x-{x['id']}.html",'w',encoding='utf-8').write(f'<!DOCTYPE html><html lang="ar" dir="rtl"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{t} · خَادِمُ الْقُرْآنِ الْكَرِيم</title><meta name="robots" content="noindex"><meta name="description" content="{d}"><meta property="og:type" content="article"><meta property="og:site_name" content="خَادِمُ الْقُرْآنِ الْكَرِيم"><meta property="og:title" content="{t}"><meta property="og:description" content="{d}"><meta property="og:image" content="{im}"><meta name="twitter:card" content="summary_large_image"><script>location.replace({json.dumps(to)})</script></head><body><p><a href="{to}">{t}</a></p></body></html>')
print('exams',len(L),[x['id']+':'+x['st'] for x in L])
