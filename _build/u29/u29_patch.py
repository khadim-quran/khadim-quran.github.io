# -*- coding: utf-8 -*-
"""طلبات 29 ديسمبر 2026: كلمة كلمة مع القارئ، والسحب، ومزامنة سجل الأخطاء. الشرح في _build/README.md (u29).
python3 _build/u29/u29_patch.py <مجلد الموقع>   (آمن لو اتكرر، ويشغّله finish.sh بعد باقي الأدوات وقبل adult_build)"""
import sys,re,hashlib,os
S=sys.argv[1];h=lambda f:hashlib.md5(open(f'{S}/{f}','rb').read()).hexdigest()[:8]
js=lambda f:f'<script src="{f}?v={h(f)}"></script>';css=lambda f:f'<link rel="stylesheet" href="{f}?v={h(f)}">'
def rd(p): return open(p,encoding='utf-8',newline='').read()
def wr(p,t): open(p,'w',encoding='utf-8',newline='').write(t)
for f in ['index','en','ur','kids','mushaf','mushaf-en','mushaf-ur','riwayat','riwayat-en','riwayat-ur']:
    p=f'{S}/{f}.html';t=rd(p);t=re.sub(r'<!--u29(\w)-->.*?<!--/u29\1-->','',t,flags=re.S)
    if ".concat('smch')" not in t:
        t,n=re.subn(r"(MK=xr\(\['hl','ul','mine','notes'[^\]]*\]\))",r"\1.concat('smch')",t);assert n==1,(f,'MK',n)
    if "k==='smch'" not in t:
        t,n=re.subn(r"k in r\.ms\?r\.ms\[k\]:k\.includes\('~'\)",r"\g<0>||k==='smch'",t);assert n==1,(f,'rm',n)
    head=js('tools/drag.js')
    k=t.index('</head>');t=t[:k]+'<!--u29h-->'+head+'<!--/u29h-->'+t[k:]
    if f in('mushaf','mushaf-en','mushaf-ur'):
        k=t.rindex('</body>');t=t[:k]+'<!--u29b-->'+css('mushaf/wt.css')+js('mushaf/wt.js')+'<!--/u29b-->'+t[k:]
    wr(p,t);print('u29 ok',f)
