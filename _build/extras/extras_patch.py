# -*- coding: utf-8 -*-
"""طلبات 30 ديسمبر 2026 (الدفعة الثانية): kh.js في كل صفحة، وفيه:
- الترحيب: بطاقة صغيرة تظهر مرة واحدة في عمر البرنامج (khadim-welcomed) وفي الرئيسية وحدها، ويفحص kh.js الشاشة بنفسه فلا يحتاج نداء من الصفحة. بطاقة «من كلام الشيخ» الكبيرة بقيت لمن يفتحها من زرها، ولا تظهر وحدها أبدًا.
- زر «؟»: في الشريط العلوي لكل شاشة، وكارته يظهر وحده أول زيارة للشاشة فقط (khadim-help). شاشة جديدة = سطر في T وسطر في where وAT. والجولة التعريفية صارت من الكارت أو القائمة فقط.
- عبارات الشيخ: khPr() تعطي العبارة التالية، وkhPrH() سطرًا جاهزًا.
python3 _build/extras/extras_patch.py <الموقع>   (من finish.sh قبل adult_build؛ آمن لو تكرر)"""
import sys,re,os,shutil,hashlib
S=sys.argv[1];H=os.path.dirname(os.path.abspath(__file__));shutil.copy(H+'/kh.js',S+'/tools/kh.js')
V=hashlib.md5(open(H+'/kh.js','rb').read()).hexdigest()[:8]
rd=lambda p:open(p,encoding='utf-8',newline='').read()
def wr(p,t):open(p,'w',encoding='utf-8',newline='').write(t)
def one(t,a,b,p):
    if b in t:return t
    assert t.count(a)==1,(p,t.count(a),a[:80]);return t.replace(a,b)
F=['index','en','ur','kids','book','exam','mushaf','mushaf-en','mushaf-ur','riwayat','riwayat-en','riwayat-ur','books/istifham']
for f in F:
    p=f'{S}/{f}.html';o=t=rd(p);t=re.sub(r'<!--khx-->.*?<!--/khx-->','',t,flags=re.S)
    if f in('index','en','ur'):
        t=t.replace("function showCard(force){if(!force){const f=()=>window.khWel?khWel():setTimeout(f,300);return f()}const st=cdState();","function showCard(force){if(!force)return;const st=cdState();")
        t=one(t,"function showCard(force){const st=cdState();if(st.off&&!force)return;","function showCard(force){if(!force)return;const st=cdState();",p)
        t=t.replace("""<label class="cdoff"><input type="checkbox"${st.off?' checked':''}> <span>${T.cdOff}</span></label>""",'')
        t=t.replace(" ov.querySelector('.cdoff:not(.cdsnd) input').onchange=e=>{const s=cdState();s.off=e.target.checked;cdSave(s);const h=document.querySelector('.cdauto input');if(h)h.checked=!s.off};\n",'')
        t=re.sub(r"const l=document\.createElement\('label'\);l\.className='cdauto';.*?ft\.parentNode\.insertBefore\(l,ft\)",'',t);assert 'cdauto\';' not in t and "querySelector('.cdauto" not in t
    k=t.rindex('</body>');u='../' if '/' in f else '';t=t[:k]+f'<!--khx--><script defer src="{u}tools/kh.js?v={V}"></script><!--/khx-->'+t[k:]
    if t!=o:wr(p,t)
p=S+'/sw.js';t=rd(p);t=re.sub(r"const C='khadim-v\d+'","const C='khadim-v12'",t)
if "'tools/kh.js'" not in t:t=t.replace("'tools/card.js',","'tools/card.js','tools/kh.js',",1)
wr(p,t);print('extras ok')
