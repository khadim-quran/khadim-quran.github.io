#!/usr/bin/env python3
"""python3 _build/games/rel/build.py . [--check مجلد_كتب_الحديث]
يبني kids/rel-<لغة>.json من items.txt. ومع --check يقابل نص كل دليل بالمصحف وبصحيحي البخاري ومسلم."""
import json,re,sys,os
S=sys.argv[1];D=os.path.dirname(os.path.abspath(__file__));LG=['ar','en','ur','fr','id'];O={l:[] for l in LG}
SR={'ar':('سورة {} {}','صحيح البخاري {}','صحيح مسلم {}'),'en':('{} {}','Sahih al-Bukhari {}','Sahih Muslim {}'),'ur':('سورت {} {}','صحیح بخاری {}','صحیح مسلم {}'),'fr':('Sourate {} {}','Sahih al-Boukhari {}','Sahih Mouslim {}'),'id':('QS {} {}','Sahih al-Bukhari {}','Sahih Muslim {}')}
N=lambda s:re.sub(r' +',' ',re.sub(r'[^ء-ي ]','',re.sub(r'[أإآٱ]','ا',s.replace('ى','ي').replace('ة','ه').replace('ـٰ','').replace('ی','ي')))).strip()
rows=[]
for n,L in enumerate(open(D+'/items.txt',encoding='utf8')):
    L=L.rstrip('\n')
    if not L or L[0]=='#':continue
    p=L.split('|');assert len(p)==8,(n+1,len(p));q=[x.split(';') for x in p[3:]]
    # الفاصلة المنقوطة الفرنسية داخل النص غير مسموحة
    assert all(len(x)==4 and len(set(x[1:]))==3 and all(y.strip() for y in x) for x in q),(n+1,[len(x) for x in q]);rows.append((int(p[0]),p[1],p[2],q))
for v,r,pf,q in rows:
    k,x=r.split(' ')
    for i,l in enumerate(LG):
        o={'v':v,'q':[y.strip() for y in q[i]]}
        if k=='Q':o['s'],o['a']=map(int,x.split(':'))
        else:o['r']=SR[l][1 if k=='B' else 2].format(x)
        O[l].append(o)
for l in LG:json.dump({'f':SR[l][0],'q':O[l]},open(f'{S}/kids/rel-{l}.json','w',encoding='utf8'),ensure_ascii=False,separators=(',',':'))
print('rel',len(rows),[sum(r[0]==v for r in rows) for v in (1,2,3)])
if '--check' in sys.argv:
    H=sys.argv[sys.argv.index('--check')+1];T=json.load(open(S+'/kids/text.json',encoding='utf8'));bad=0
    bk={k:{} for k in 'BM'}
    for h in json.load(open(H+'/bukhari.json',encoding='utf8'))['hadiths']:bk['B'].setdefault(str(h['arabicnumber']).split('.')[0],[]).append(h['text'])
    for h in json.load(open(H+'/muslim.json',encoding='utf8'))['hadiths']:bk['M'].setdefault(str(h.get('arabicnumber') or '').split('.')[0],[]).append(h['text'])
    for v,r,pf,q in rows:
        k,x=r.split(' ');f=N(pf)
        if k=='Q':s,a=map(int,x.split(':'));t=[T[s-1][a-1]]
        else:t=bk[k].get(x,[])
        t=[N(y) for y in t]
        if not any(f in y for y in t):bad+=1;print('✗',r,f,'|',(t or ['—'])[0][:260])
    print('مقابلة:',len(rows)-bad,'/',len(rows))
