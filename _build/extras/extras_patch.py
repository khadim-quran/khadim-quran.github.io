# -*- coding: utf-8 -*-
"""طلبات 30 ديسمبر 2026 (الدفعة الثانية): kh.js في كل صفحة، وفيه:
- الترحيب: بطاقة «من كلام الشيخ» بحجم أصغر، مرة واحدة كلما فُتح البرنامج من جديد وفي الرئيسية وحدها (khadim-open في sessionStorage)، ومن علّم «لا تُظهر» لا تظهر له. يفحص kh.js الشاشة بنفسه وينادي showCard('auto').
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
        # البطاقة ترجع وحدها عند فتح البرنامج، أصغر (sm)، ويناديها kh.js. وخيار «لا تُظهر» في البطاقة وفي آخر الرئيسية
        a="function showCard(force){if(!force)return;const st=cdState();const c=cdPick()";b="function showCard(force){if(!force)return;const st=cdState();if(st.off&&force==='auto')return;let c=cdPick();if(force==='auto')for(let i=0;i<20&&c&&(c.x+(c.tr||'')+(c.t||'')).length>110;i++)c=cdPick()";z="if(st.off&&force==='auto')return;const c=cdPick()"
        if z in t:t=t.replace(z,b[b.index("if(st.off"):])
        t=one(t,a,b,p)
        t=one(t,"ov.className='cdov';","ov.className='cdov'+(force==='auto'?' sm':'');",p)
        t=one(t,"""<div class="cdopts">${CD_SND""","""<div class="cdopts"><label class="cdoff"><input type="checkbox"${st.off?' checked':''}> <span>${T.cdOff}</span></label>${CD_SND""",p)
        t=one(t," const sb=ov.querySelector('.cdsnd input');"," ov.querySelector('.cdoff:not(.cdsnd) input').onchange=e=>{const s=cdState();s.off=e.target.checked;cdSave(s);const h=document.querySelector('.cdauto input');if(h)h.checked=!s.off};const sb=ov.querySelector('.cdsnd input');",p)
        t=one(t,"b.onclick=()=>showCard(true);ft.parentNode.insertBefore(b,ft);}}","b.onclick=()=>showCard(true);ft.parentNode.insertBefore(b,ft);const l=document.createElement('label');l.className='cdauto';l.innerHTML=`<input type=\"checkbox\"${cdState().off?'':' checked'}> <span>${T.cdAuto}</span>`;l.querySelector('input').onchange=e=>{const s=cdState();s.off=!e.target.checked;cdSave(s)};ft.parentNode.insertBefore(l,ft)}}",p)
    k=t.rindex('</body>');u='../' if '/' in f else '';t=t[:k]+f'<!--khx--><script defer src="{u}tools/kh.js?v={V}"></script><!--/khx-->'+t[k:]
    if t!=o:wr(p,t)
p=S+'/sw.js';t=rd(p);t=re.sub(r"const C='khadim-v\d+'","const C='khadim-v20'",t)
if "'tools/kh.js'" not in t:t=t.replace("'tools/card.js',","'tools/card.js','tools/kh.js',",1)
wr(p,t);print('extras ok')
