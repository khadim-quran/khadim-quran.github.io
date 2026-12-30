# -*- coding: utf-8 -*-
"""صور معاينة روابط اللغات s/img/l-*.jpg (1200×630). يدويًا عند إضافة لغة، والموقع مفتوح على 8200:  python3 _build/share/og_lang.py . خط-ديفاناجري.woff2"""
import sys,re,os,base64
from playwright.sync_api import sync_playwright
S=os.path.abspath(sys.argv[1]);D=os.path.dirname(os.path.abspath(__file__));H='http://localhost:8200/'
CSS=re.search(r"CSS='''(.*?)'''",open(D+'/og.py',encoding='utf-8').read(),re.S)[1]
DV=base64.b64encode(open(sys.argv[2],'rb').read()).decode()
L={'ar':('العربية','','القرآن الكريم وعلومه'),'en':('الإنجليزية','English','The Noble Quran with its meanings in English'),'fr':('الفرنسية','Français','Le Noble Coran et ses sens en français'),'id':('الإندونيسية','Bahasa Indonesia','Al-Qur’an dan maknanya dalam bahasa Indonesia'),'ur':('الأردية','اردو','قرآنِ کریم اور اردو میں اس کا مفہوم'),'ne':('النيبالية','नेपाली','पवित्र कुरआन, नेपाली अर्थसहित')}
with sync_playwright() as p:
    g=p.chromium.launch(executable_path='/usr/bin/google-chrome').new_page(viewport={'width':1200,'height':630})
    for k,(a,n,x) in L.items():
        r='rtl' if k in('ar','ur') else 'ltr';F={'ne':'DV','ur':'N'}.get(k,'M')
        g.goto(H+'privacy.html');g.set_content(f'<html lang="ar" dir="rtl"><base href="{H}"><style>{CSS}@font-face{{font-family:DV;src:url(data:font/woff2;base64,{DV})}}main{{justify-content:center;gap:60px}}.i img{{border-radius:60px;width:300px;height:300px}}.x{{text-align:center}}h1{{font-size:92px;line-height:1.35;margin:0}}h2{{font:700 84px/1.45 {F},M;color:#1f5d45}}p{{font-family:{F},M;font-size:33px;line-height:1.7}}.u h2{{font-size:70px;line-height:1.9}}.u p{{line-height:2.2}}.d p{{font-size:32px}}</style><body><main class="{"u" if k=="ur" else "d"}"><div class="i"><img src="icon-512.png"></div><div class="x"><h1>{a}</h1>{f"<h2 dir={r}>{n}</h2>" if n else ""}<p dir="{r}">{x}</p></div></main><footer><img src="seal-m.webp"><b>خادم القرآن الكريم</b><span dir="ltr">khadim-quran.github.io</span></footer>')
        g.evaluate("Promise.all([document.fonts.ready,...[...document.images].map(i=>i.decode().catch(()=>0))])");g.wait_for_timeout(200);g.screenshot(path=f'{S}/s/img/l-{k}.jpg',type='jpeg',quality=84)
