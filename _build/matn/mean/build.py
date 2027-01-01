# -*- coding: utf-8 -*-
"""معاني كلمات المتون (فكرة الشيخ، 31 ديسمبر): من _build/matn/mean/<متن>.txt إلى matn/<متن>-mean.json {"بيت:كلمة": "المعنى"}.
python3 _build/matn/mean/build.py <الموقع> [متن ...]. العينة الأولى: books/durrah-meanings-sample.html (الصفحة الأولى من الدرة). تحت المراجعة حتى يعتمدها الشيخ."""
import sys,json,os,re
import numpy as np
from PIL import Image
S=sys.argv[1];H=os.path.dirname(os.path.abspath(__file__))
for m in sys.argv[2:] or ['durrah']:
    D=json.load(open(f'{S}/matn/{m}.json',encoding='utf8'));W={f'{w[1]}:{w[2]}':w[0].split('\xa0')[0] for p in D['p'] for l in p for w in l}
    st=lambda s:re.sub('[\u064b-\u0652\u0670\u0640]','',s).translate(str.maketrans('أإآى','اااي'))
    O={}
    for l in open(f'{H}/{m}.txt',encoding='utf8'):
        if l.startswith('#') or not l.strip():continue
        k,w,t=[x.strip() for x in l.split('|')];assert st(W[k])==st(w),(k,w,W[k]);O[k]=t
    # أماكن قص الصفحة بين الأبيات لعرض «إظهار المعاني»: أقل صف فيه حبر بين البيت والذي بعده (من صورة الصفحة نفسها)
    C=[]
    for i,g in enumerate(D['g'],1):
        a=np.asarray(Image.open(f'{S}/matn/{m}/d{i}.webp').convert('L'))<150;h=a.shape[0];L=g['l'];c=[]
        for j in range(len(L)-1):
            y0=L[j]+18;y1=min(L[j+1]-55,L[j]+95) if L[j+1]-L[j]>230 else L[j+1]-55
            if y1<=y0:y1=y0+1
            r=a[y0:y1].sum(1);c.append(int(y0+np.flatnonzero(r==r.min()).mean()))
        C.append(c)
    # الشرح الإجمالي لكل بيت (طلب الشيخ، 1 يناير): _build/matn/mean/<متن>-sharh.txt «البيت | المعنى»
    SB={};f=f'{H}/{m}-sharh.txt'
    if os.path.exists(f):
        for l in open(f,encoding='utf8'):
            if l.startswith('#') or not l.strip():continue
            k,t=[x.strip() for x in l.split('|',1)];SB[k]=t
    json.dump(dict(w=O,cut=C,**({'b':SB} if SB else {})),open(f'{S}/matn/{m}-mean.json','w',encoding='utf8'),ensure_ascii=False,separators=(',',':'));print(m,len(O),'معنى')
