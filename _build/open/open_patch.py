# -*- coding: utf-8 -*-
"""فتح المصحف بلا «صفحة قديمة ثم الجديدة» (27 ديسمبر 2026، طلب د. إسلام).
كان المصحف يرسم آخر صفحة اتفتحت (page)، ثم بعد لحظة يقفز لموضع القراءة/الحفظ/المراجعة (trk) أو لآية الرابط (#سورة:آية).
الآن يُحسب موضع البداية قبل أول رسم، فتظهر الصفحة الصحيحة من أول مرة. مصحف الأطفال (?kd=) لا يتغير.
python3 _build/open/open_patch.py <مجلد الموقع>   (آمن لو اتكرر، ويشغّله finish.sh قبل adult_build)"""
import sys,re
S=sys.argv[1]
A="cur=Math.min(LS.g('page',2),NP)"
B=("cur=Math.min(/*op0*/(()=>{const p0=LS.g('page',2);try{if(/[?&]kd=/.test(location.search))return p0;"
   "const h=location.hash.match(/^#(\\d+):(\\d+)/);if(h){for(const p of Object.keys(D.pages))for(const l of D.pages[p])if(Array.isArray(l))for(const w of l)if(w&&w[1]==h[1]&&w[2]==h[2])return+p;return p0}"
   "const T=LS.g('trk',{}),u=new URLSearchParams(location.search).get('t'),c=['r','h','m'].includes(u)?u:'r';return T[c]&&T[c].p||p0}catch(e){return p0}})()/*op1*/,NP)")
for b in('mushaf','riwayat'):
    for l in('','-en','-ur'):
        p=f'{S}/{b}{l}.html';t=open(p,encoding='utf-8',newline='').read()
        t=re.sub(r'cur=Math\.min\(/\*op0\*/.*?/\*op1\*/,NP\)',A,t,flags=re.S)
        assert t.count(A)==1,(p,t.count(A))
        open(p,'w',encoding='utf-8',newline='').write(t.replace(A,B));print('open ok',b+l)
