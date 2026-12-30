# -*- coding: utf-8 -*-
"""أشكال الصفحة الأصلية (طلب د. إسلام، 30 ديسمبر 2026): إطار كتاب المتن على ورق بيج، وبلا إطار، وألوان طبعات المدينة 1405 و1421 و1440 والشمرلي وعناوين سورها.
python3 _build/looks/looks_patch.py <الموقع>   (من finish.sh قبل ink_patch؛ آمن لو تكرر)
looks.js يُحقن بعد تعريف الأشكال مباشرة في mushaf*.html وفي riwayat/img.js (ومنه المتون). الرسم أصلي بألوان المطبوع، يولّده gen.js:
NODE_PATH=... node _build/looks/gen.js <مجلد png> ثم التحويل إلى tools/looks/*.webp (جودة 82).
شكل المتون محفوظ وحده في khadim-mushaf-mpaper، والافتراضي kt، ومن شاء اختار غيره من «شكل الصفحة»."""
import sys,re,os
S=sys.argv[1];J=open(os.path.dirname(os.path.abspath(__file__))+'/looks.js',encoding='utf-8').read().strip();B='/*lk0*/\n'+J+'\n/*lk1*/'
def rd(p):return open(p,encoding='utf-8',newline='').read()
def one(t,a,b,p):
    if b in t:return t
    assert t.count(a)==1,(p,t.count(a),a[:70]);return t.replace(a,b)
p=S+'/riwayat/img.js';t=re.sub(r'\s*/\*lk0\*/.*?/\*lk1\*/\n?','',rd(p),flags=re.S);open(p,'w',encoding='utf-8',newline='').write(t.rstrip()+'\n'+B+'\n')
for f in('mushaf','mushaf-en','mushaf-ur','riwayat','riwayat-en','riwayat-ur'):
    p=f'{S}/{f}.html';t=rd(p)
    if f[0]=='m':
        t=re.sub(r'/\*lk0\*/.*?/\*lk1\*/\n','',t,flags=re.S);i=t.index("\nlet ET='';",t.index('PNM={'))+1;t=t[:i]+B+'\n'+t[i:]
    t=one(t,"Object.keys(PNM).map(k=>`<button data-pp","Object.keys(PNM).filter(LKF).map(k=>`<button data-pp",p)
    t=one(t,"""<span style="background:${k==='night'?'#141a17':'#fff'}"><img src="${IMG[k][0]}" alt=""></span><b>${PNM[k]}</b>""","${LKT(k)}<b>${PNM[k]}</b>",p)
    open(p,'w',encoding='utf-8',newline='').write(t)
print('looks ok')
