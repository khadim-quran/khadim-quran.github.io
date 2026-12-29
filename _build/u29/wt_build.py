# -*- coding: utf-8 -*-
"""بداية كل كلمة في تلاوات القراء (بالمئة من الثانية) لكل آية، من بيانات quran-align (cpfair، رخصة CC BY 4.0).
python3 _build/u29/wt_build.py <مجلد quran-align> <مجلد الموقع>"""
import json,sys,re
A,S=sys.argv[1:3];TX=json.load(open(S+'/kids/text.json',encoding='utf-8'))
SPL={(2,181):3,(8,6):4,(13,37):8,(37,130):3}
for k,f in {'h':'Husary_64kbps','m':'Minshawy_Murattal_128kbps','b':'Abdul_Basit_Murattal_64kbps','hm':'Husary_Muallim_128kbps'}.items():
    D={(x['surah'],x['ayah']):x['segments'] for x in json.load(open(f'{A}/{f}.json'))};out=[];bad=0;few=0
    for s,Y in enumerate(TX,1):
        o=[]
        for a,t in enumerate(Y,1):
            n=len([w for w in t.split(' ') if re.search('[\u0621-\u064a\u0671]',w)])
            j=SPL.get((s,a));N=n+1 if j else n;g=D.get((s,a),[]);st=[None]*N;ok=bool(g)
            for x in g:
                i0,i1,b,e=x
                if i1>N: ok=False;break
                for q in range(i0,i1): 
                    if st[q] is None: st[q]=b+(e-b)*(q-i0)/(i1-i0)
            if not ok: o.append(0);bad+=1;continue
            if j: del st[j]
            if sum(v is None for v in st)>len(st)*.34: o.append(0);few+=1;continue
            nx=g[-1][3]
            for q in range(len(st)-1,-1,-1):
                if st[q] is None: st[q]=nx
                nx=st[q]
            c=[round(v/10) for v in st];o.append([c[0]]+[c[i]-c[i-1] for i in range(1,len(c))])
        out.append(o)
    json.dump(out,open(f'{S}/mushaf/wt/{k}.json','w'),separators=(',',':'));print(k,'no data',bad,'sparse',few)
open(S+'/mushaf/wt/SOURCE.txt','w').write('Word timings: quran-align by Colin Fair (github.com/cpfair/quran-align), CC BY 4.0. Converted to per-word start times.\n')
