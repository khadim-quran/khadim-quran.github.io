# -*- coding: utf-8 -*-
"""يبني tools/mt-<لغة>.json: التجميعات (groups.py) + ربط كل سؤال بالآيات التي فيه. الجديد في بنك الأسئلة يدخل وحده مع كل تشغيل.
python3 _build/mut/mut_build.py <مجلد الموقع>"""
import json,re,os,sys
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from groups import G,S
def us(o,r=None):
    r=[] if r is None else r
    if isinstance(o,dict):
        if o.get('u') and o['u'] not in r:r.append(o['u'])
        for v in o.values():us(v,r)
    elif isinstance(o,list):
        for v in o:us(v,r)
    return r
k=lambda u:f'{u//1000}:{u%1000}'
for lg,f in(('ar','index.html'),('en','en.html'),('ur','ur.html'),('fr','fr.html'),('id','id.html')):
    x=open(f'{S}/{f}',encoding='utf8').read();D=json.loads(re.search(r'<script id="data"[^>]*>(.*?)</script>',x,re.S)[1]);O=[]
    HS={i for v in(D['v'],D['ai']['v']) for g in v['h'][0]['g'] for i in g['ids']}  # أسئلة مجالس التسميع على الشيخ: تظهر أولًا في نافذة المتشابهات والبحث
    for q in D['q']+D['ai']['q']:
        A=us(q)
        if not A:continue
        M=us([q.get('stem'),q.get('cmp'),q.get('gap'),q.get('all')]);R=[u for u in us(q.get('rev') or []) if u not in M and not any(abs(u-m)<2 for m in M)]
        L=(M+R) if q['sec'] in 'clhgd' else []
        t=re.sub('[⟦⟧]','',q['q']);t=t if len(t)<150 else t[:148]+'…'
        O.append([q['id'],q['sec'],t,[k(u) for u in A],[k(u) for u in L] if len(L)>1 else 0]+[re.sub('[⟦⟧]','',(q.get('sh') or {}).get('x') or ''),1 if q['id'] in HS else 0])
    json.dump({'g':[{'t':g['t'].get(lg) or g['t'].get('en') or g['t']['ar'],'n':g['n'],'s':(g.get('src')or{}).get(lg)or(g.get('src')or{}).get('ar',''),'p':[[p['l'],[a[0]+(f'~{a[1]}~{a[2]}' if len(a)>2 else '') if isinstance(a,list) else a for a in p['a']]] for p in g['p']]} for g in G],'q':O},open(f'{S}/tools/mt-{lg}.json','w',encoding='utf8'),ensure_ascii=False,separators=(',',':'))
    print('mt',lg,len(O),'linked',sum(1 for o in O if o[4]),os.path.getsize(f'{S}/tools/mt-{lg}.json'))
for lg,f in(('ar','mushaf'),('en','mushaf-en'),('ur','mushaf-ur'),('fr','mushaf-fr'),('id','mushaf-id')):
    x=open(f'{S}/{f}.html',encoding='utf8').read();m=re.search(r'const NM=(\[".*?"\]|null)',x);n=json.loads(m[1]) or json.loads(re.search(r'"names":(\[.*?\])',x)[1]);assert len(n)==114
    json.dump(n,open(f'{S}/tools/names-{lg}.json','w',encoding='utf8'),ensure_ascii=False,separators=(',',':'))
