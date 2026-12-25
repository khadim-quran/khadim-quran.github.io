# -*- coding: utf-8 -*-
"""حجم الخط في الواجهة الرئيسية: يكبّر الأيقونات وحدها (‎.hxw‎ من «اقرأ واحفظ وراجع» إلى «الكتب»)، والترويسة وما سواها ثابت (طلب د. إسلام، 25 ديسمبر 2026).
الصفحات الداخلية تكبر كلها كما هي.   python3 _build/head/zoom_patch.py <مجلد الموقع>   (آمن لو اتكرر، ويشغّله finish.sh قبل adult_build)"""
import sys,re
S=sys.argv[1]
A="document.documentElement.style.setProperty('--fz',(b*l).toFixed(3));";B="document.documentElement.style.setProperty('--fzb',b);document.documentElement.style.setProperty('--fzl',l);"
CSS='''<style id="khzoom">#app.hx{zoom:var(--fzb,1)}#app.hx .hxw{zoom:var(--fzl,1)}
#app.hx .hbar.khh>.basm.khb{font-size:15px!important;line-height:1.4;margin:2px 0 0!important}
html.fzbig .hxd small{font-size:12.5px}html.fzbig .hxd{gap:7px}html.fzbig .hxd a{min-width:0}html.fzbig:not([lang=ar]):not([lang=ur]) body #app .hxd b{font-size:15px!important}html.fzbig:not([lang=ar]):not([lang=ur]) .hxd a{padding:10px 1px}html.fzbig .hxp .ch a{font-size:13.5px;padding:4px 2px}</style>'''
for f in('index','en','ur'):
    p=f'{S}/{f}.html';t=open(p,encoding='utf-8',newline='').read()
    t=re.sub(r'<style id="khzoom">.*?</style>','',t,flags=re.S).replace(B,'')
    assert t.count(A)==1,(f,t.count(A));t=t.replace(A,A+B)
    n=t.count('html.fzbig body .tools{');t=t.replace('html.fzbig body .tools{','html.fzbig body #app:not(.hx) .tools{').replace('html.fzbig body .thm{','html.fzbig body #app:not(.hx) .thm{').replace('html.fzbig body .act{','html.fzbig body #app:not(.hx) .act{')
    k=t.rindex('</body>');t=t[:k]+CSS+t[k:]
    open(p,'w',encoding='utf-8',newline='').write(t);print('zoom ok',f)
